"""Publish private advisor plans, list what they miss, and record answers byte for byte."""

import argparse
from collections import Counter
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
from tempfile import NamedTemporaryFile
import unicodedata

WRITE_GUARD = ".advisor-plan-write"

def git(directory, *args):
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    return subprocess.run(
        ["git", "-C", str(directory), *args], env=env, capture_output=True
    )

def checkout(path):
    directory = next(directory for directory in (path, *path.parents) if directory.is_dir())
    result = git(directory, "rev-parse", "--show-toplevel")
    if result.returncode == 0:
        if not result.stdout.endswith(b"\n") or len(result.stdout) == 1:
            raise OSError("cannot read checkout path")
        return Path(os.fsdecode(result.stdout[:-1])).resolve(strict=True)
    if git(directory, "rev-parse", "--is-inside-git-dir").stdout == b"true\n":
        raise OSError("Git administration directory")
    if any((parent / ".git").exists() for parent in (directory, *directory.parents)):
        raise OSError("cannot verify repository")
    return None

def enclosing_checkouts(path):
    roots = []
    while (root := checkout(path)) is not None:
        if root in roots:
            raise OSError("cannot verify enclosing repository")
        roots.append(root)
        if root == root.parent:
            break
        path = root.parent
    return roots

def ignored(root, path):
    return git(root, "check-ignore", "-q", "--", str(path)).returncode == 0

def untracked_and_ignored(root, path, *, directory=False):
    index = git(root, "--literal-pathspecs", "ls-files", "-z", "--error-unmatch", "--", str(path))
    # Missing directories can have indexed descendants, but directory-only ignore rules
    # can be confirmed only after mkdir. The writer rechecks before supplying any bytes.
    check_ignore = not directory or path.is_dir()
    if index.returncode != 1 or (check_ignore and not ignored(root, path)):
        return False
    # An indexed spelling can differ from the directory entry, or be absent on disk.
    entries = git(root, "ls-files", "--cached", "-z")
    key = folded(os.fsencode(path.relative_to(root).as_posix()))
    if entries.returncode != 0:
        return False
    indexed = {folded(name) for name in entries.stdout.split(b"\0")}
    return key not in indexed and (not directory or not any(
        name.startswith(key + b"/") for name in indexed
    ))


def check_tracker_directories(root, directory, repos):
    tracker = root / "work" / "plans"
    for parent in (directory, *directory.parents):
        if not parent.is_relative_to(tracker):
            break
        if any(
            not untracked_and_ignored(repo, parent, directory=True)
            for repo in repos if parent.is_relative_to(repo)
        ):
            raise OSError("tracker root and plan directories must be ignored and untracked")

def folded(name):
    return os.fsencode(unicodedata.normalize("NFD", os.fsdecode(name)).casefold())

def exact_path(candidate):
    expanded = candidate.expanduser()
    if ".." in expanded.parts:
        raise OSError("parent traversal")
    path = expanded.absolute()
    for entry in (*reversed(path.parents), path):
        if entry == entry.parent:
            continue
        try:
            mode = entry.lstat().st_mode
        except FileNotFoundError:
            break
        if stat.S_ISLNK(mode):
            raise OSError(f"{entry} is a symlink; use the real path {os.path.realpath(path)}")
        if os.fsencode(entry.name) not in os.listdir(os.fsencode(entry.parent)):
            raise OSError("filesystem alias")
    return path.resolve()

def verify_prior(path, digest):
    try:
        info = path.lstat()
    except FileNotFoundError:
        if digest is None:
            return
        raise
    if digest is None or not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise OSError("destination collision or alias")
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise OSError("plan changed since it was read")

class PlanRefused(RuntimeError):
    """A refusal that ends the command: `save` must not write the plan somewhere else instead."""


def verify_attachment_names(directory):
    if directory.is_dir():
        for entry in directory.iterdir():
            if entry.name.casefold() == WRITE_GUARD and not (
                entry.name == WRITE_GUARD and not entry.is_symlink() and entry.is_dir()
            ):
                raise OSError(f"Reserved attachment name: {entry.name}. Rename the attachment.")


def verify_private_paths(path, temporary=None, *, tracker_root=None, outside_git=False):
    if exact_path(path) != path:
        raise OSError("plan location changed")
    repos = enclosing_checkouts(path.parent)
    if outside_git and repos:
        raise OSError("private fallback must be outside Git")
    if tracker_root is not None and (not repos or repos[0] != tracker_root):
        raise OSError("tracker plan must be in the project's checkout")
    for root in repos:
        check_tracker_directories(root, path.parent, repos)
    if any(not untracked_and_ignored(repo, path) for repo in repos):
        raise OSError("plan path is not ignored and untracked")
    if temporary is not None and any(
        not untracked_and_ignored(repo, temporary) for repo in repos
    ):
        raise OSError("temporary plan path is not private")


def write(path, payload, digest, *, tracker_root=None, outside_git=False):
    verify_private_paths(path, tracker_root=tracker_root, outside_git=outside_git)
    verify_attachment_names(path.parent)
    verify_prior(path, digest)
    if digest is not None:
        verify_no_answer_lost(path.read_bytes(), payload)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = path.parent / WRITE_GUARD if digest is not None else None
    if lock is not None:
        try:
            lock.mkdir(mode=0o700)
        except FileExistsError as error:
            raise PlanRefused("Plan directory has an active write guard. If an interrupted update left an empty "
                           f"{WRITE_GUARD} directory, remove it only once the writer has stopped") from error
    temporary = None
    try:
        with NamedTemporaryFile(dir=path.parent, suffix=path.suffix, delete=False) as file:
            temporary = Path(file.name)
            verify_private_paths(path, temporary, tracker_root=tracker_root, outside_git=outside_git)
            file.write(payload)
        if digest is not None:
            verify_prior(path, digest)
        verify_private_paths(path, temporary, tracker_root=tracker_root, outside_git=outside_git)
        if digest is None:
            path.hardlink_to(temporary)
        else:
            temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        if lock is not None:
            lock.rmdir()


def save(args):
    slug, requested, digest = args.slug, args.path, args.digest
    if (not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", slug)
            or (digest is not None and not re.fullmatch(r"[a-f0-9]{64}", digest))):
        print("in-session only")
        return
    location = Path.cwd().resolve()
    try:
        root = checkout(location)
    except OSError:
        root = None
    payload = sys.stdin.buffer.read()
    answers(payload)
    name = Path(slug) / "plan.md"
    candidates = []
    if requested is not None:
        explicit = requested if requested.name == "plan.md" or digest else requested / "plan.md"
        candidates.append((explicit, "explicit"))
    if root is not None:
        candidates.append((root / "work" / "plans" / name, "tracker"))
    workspace = root or location
    key = hashlib.sha256(os.fsencode(workspace)).hexdigest()[:12]
    label = re.sub(r"[^a-z0-9-]+", "-", workspace.name.lower()).strip("-")[:60] or "workspace"
    try:
        home = Path.home().resolve()
        candidates.append((home / ".agents" / "plans" / f"{label}-{key}" / name, "private"))
    except (OSError, RuntimeError):
        pass
    for candidate, kind in candidates:
        try:
            path = exact_path(candidate)
            if kind == "private" and not path.is_relative_to(home):
                continue
            write(path, payload, digest if kind == "explicit" else None,
                  tracker_root=root if kind == "tracker" else None, outside_git=kind == "private")
        except PlanRefused:
            raise
        except (OSError, RuntimeError, ValueError) as error:
            if kind == "explicit":
                print(f"Explicit plan path rejected: {error}. Trying fallback locations.", file=sys.stderr)
            continue
        sys.stdout.buffer.write(os.fsencode(path) + b"\n")
        return
    print("in-session only")

LEVELS = {"advisor-partner": ("normal", "guided", "hardcore", "extreme"), "advisor-associate": ("normal", "thorough")}
QUESTION_ID = r"[A-Z]{1,3}[0-9]+[a-z]?"
# The one line of `assets/plan.md` that is prose instead of a `<placeholder>`.
TEMPLATE_GOAL = "For whom, what bothers them now, how they will see that it worked. What is in, what is out."
NO_QUESTIONS = r"\bno (?:more|further) questions\b|\bstop asking\b|\b(?:don't|do not) ask\b"
LEFT_OPEN = {
    "outward steps": r"publi[sc]|releas|\bsen[dt]|\bpush|\bpost|outward|go(?:es)? out|deploy",
    "costs": r"\bcosts?\b|\bpay|\bpaid|\bmoney|\bspen[dt]|\bfree\b|\bbuy",
    "deletions": r"delet|eras|remov|overwrit",
    "merging": r"merg",
}


def scan(data):
    """Split a plan into lines and find its recorded answers as (first, end) line ranges, in any layout."""
    if b"\x00" in data:
        raise ValueError("NUL in plan")
    data.decode("utf-8")
    lines = re.findall(rb"[^\n]*\n|[^\n]+$", data)
    spans, index = [], 0
    while index < len(lines):
        fence = re.match(rb" {0,3}(`{3,}|~{3,})", lines[index])
        answer = re.match(rb"(~{4,})text\r?$", lines[index])
        end = None
        for later in range(index + 1, len(lines)) if fence else ():
            if answer:
                closes = lines[later].rstrip(b"\r\n") == answer[1]
            else:
                # Other fenced text never hides a recorded answer.
                if re.match(rb"~{4,}text\r?$", lines[later]):
                    break
                closes = re.match(rb" {0,3}" + fence[1] + fence[1][:1] + rb"*[ \t\r]*$", lines[later])
            if closes:
                end = later + 1
                break
        if answer and end is None:
            raise ValueError(f"Line {index + 1}: a recorded answer has no closing fence, so it cannot be read safely")
        if end is None:
            index += 1
        else:
            spans.append((index, end, bool(answer)))
            index = end
    return lines, spans


def outline(lines, spans):
    """Yield (index, heading level or 0, text) for every line outside fenced text."""
    hidden = {index for first, end, _ in spans for index in range(first, end)}
    for index, line in enumerate(lines):
        if index not in hidden:
            text = line.decode("utf-8").rstrip("\r\n")
            heading = re.match(r" {0,3}(#{1,6})[ \t]+(.*?)\s*$", text)
            yield (index, len(heading[1]), heading[2]) if heading else (index, 0, text)


def question_start(lines, spans, first):
    """The line of the heading that holds the question of the answer at `first`, or `first` when it has none."""
    floor = max((end for _, end, _ in spans if end <= first), default=0)
    for index in range(first - 1, floor - 1, -1):
        heading = re.match(rb" {0,3}(#{1,6})[ \t]", lines[index])
        if heading:
            return index if len(heading[1]) > 2 else first
    return first


def answers(data):
    """Every recorded answer together with its question, as bytes."""
    lines, spans = scan(data)
    return [b"".join(lines[question_start(lines, spans, first):end]).rstrip(b"\r\n")
            for first, end, answer in spans if answer]


def verify_no_answer_lost(old, new):
    try:
        lost = Counter(answers(old)) - Counter(answers(new))
    except ValueError as error:
        raise PlanRefused(f"{error}. Nothing was changed") from error
    if lost:
        raise PlanRefused("The update loses or changes a recorded answer or its question. Nothing was changed")


def notes(data):
    """What a reader of the plan would miss. Never a refusal."""
    lines, spans = scan(data)
    text = data.decode("utf-8")
    front = re.match(r"---\r?\n(.*?)\n---\r?\n", text, re.S)
    meta = dict(re.findall(r"^(\w+):[ \t]*(.*?)\s*$", front[1], re.M)) if front else {}
    skip = front[0].count("\n") if front else 0
    found, filled, section, asked = [], [], "", False
    for index, level, line in outline(lines, spans):
        if index < skip:
            continue
        if level:
            if level <= 2:
                section, asked = line.casefold(), False
            else:
                asked = bool(re.sub(r"^\W*" + QUESTION_ID + r"\b|<[^<>]*>|\W", "", line))
            continue
        line = re.sub(r"<!--.*?-->|<[^<>]*>", "", line.replace(TEMPLATE_GOAL, "")).strip()
        if re.search(r"\w", line):
            filled.append((section, line))
            if section.startswith("answer") and not asked:
                found.append("an answer without its question")
    blocks = [(question_start(lines, spans, first), first, end) for first, end, answer in spans if answer]
    for start, first, _ in blocks:
        if start == first or not re.sub(rb"^\W*(" + QUESTION_ID.encode() + rb"\b)?|\W", b"", lines[start]):
            found.append("an answer without its question")

    goal = [line for section, line in filled if re.search(r"goal|objective", section) or re.match(r"\W*goal\b.*:", line, re.I)]
    if not goal:
        found.append("no goal")
    if not (any(re.search(r"\b(?:done|success\w*|see[sn]?|shows?|worked)\b", line, re.I) for line in goal)
            or any(re.search(r"done|success", section) or re.match(r"\W*done\b.*:\s*\w", line, re.I)
                   or (re.match(r"\s*- \[[ xX]\].*:\s*\w", line) and not re.search(r"evidence:\s*(?:pending|none)\W*$", line))
                   for section, line in filled)):
        found.append('no "done" with a way to see it')
    if not any("next" in section or re.match(r"\W*next\b[^:]*:\s*\w", line, re.I) for section, line in filled):
        found.append("no next step")

    recorded = [b"".join(lines[start:end]).decode("utf-8") for start, _, end in blocks]
    said = [line for _, line in filled] + [b"".join(lines[first + 1:end - 1]).decode("utf-8") for _, first, end in blocks]
    if any(re.search(NO_QUESTIONS, part, re.I) for part in said):
        settled = [line for section, line in filled if "open question" not in section] + recorded
        pending = [line for section, line in filled if "open question" in section]
        for topic, words in LEFT_OPEN.items():
            if any(re.search(words, part, re.I) for part in pending) or not any(re.search(words, part, re.I) for part in settled):
                found.append(f"no more questions wanted, but the plan leaves {topic} open")

    level, allowed = meta.get("intensity", ""), LEVELS.get(meta.get("skill", ""))
    if allowed and level not in allowed and "<" not in level:
        found.append(f"level `{level}` is old and no longer offered" if level == "long"
                     else f"{meta['skill']} has no level `{level}`; it has {', '.join(allowed)}")
    return list(dict.fromkeys(found))


def plan_path(candidate):
    path = exact_path(candidate)
    if path.name != "plan.md":
        raise ValueError("Expected a dedicated directory containing plan.md")
    info = path.lstat()
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError("Plan must be a regular file without aliases")
    verify_attachment_names(path.parent)
    return path


def open_question(lines, spans, asked):
    """Return (heading line, first, end) of the one open question named by its id or wording."""
    items, section = [], ""
    rows = list(outline(lines, spans))
    for position, (index, level, line) in enumerate(rows):
        if level:
            section = line.casefold() if level <= 2 else section
            continue
        item = re.match(r"[-*] +(?!<)(\S.*)", line)
        if not item or "open question" not in section:
            continue
        end = index + 1
        for later, depth, more in rows[position + 1:]:
            if later != end or depth or not re.match(r"[ \t]+\S", more):
                break
            end += 1
        items.append((section, item[1], index, end))
    if re.fullmatch(QUESTION_ID, asked):
        matches = [item for item in items if re.match(r"(?:(?!" + QUESTION_ID + r")\W)*" + asked + r"\b", item[1])]
    else:
        wanted = " ".join(asked.split())
        matches = [item for item in items if wanted and wanted in " ".join(item[1].split())]
    if len(matches) != 1:
        raise ValueError(f"{'No' if not matches else 'More than one'} open question matches {asked!r} "
                         "under an `## Open questions` heading. Nothing was changed")
    return matches[0][1:]


def record(args):
    path = plan_path(args.path)
    verify_private_paths(path)
    original = path.read_bytes()
    lines, spans = scan(original)
    question, first, end = open_question(lines, spans, args.question)
    payload = sys.stdin.buffer.read()
    if not payload:
        raise ValueError("Expected answer bytes on stdin")
    longest_run = max((len(run) for run in re.findall(rb"~+", payload)), default=0)
    fence = b"~" * max(4, longest_run + 1)
    more = b"".join(lines[first + 1:end])
    if more and not more.endswith((b"\n", b"\r")):  # the last line of a file that ends without a line break
        more += b"\n"
    entry = (b"### " + question.encode("utf-8") + b"\n" + more + fence + b"text\n" + payload + b"\n" + fence + b"\n")
    headings = [(index, level, line.casefold()) for index, level, line in outline(lines, spans) if 0 < level <= 2]
    answered = next(((index, level) for index, level, title in headings if title.startswith("answer")), None)
    if answered:
        place = next((index for index, level, _ in headings if index > answered[0] and level <= answered[1]), len(lines))
        block = b"\n" + entry
    else:
        place = max(index for index, _, title in headings if index < first and "open question" in title)
        block = b"## Answers\n\n" + entry + b"\n"
    # Move only the matched question and keep every other byte.
    changes = sorted([(place, place, block), (first, end, b"")], reverse=True)
    for start, stop, new in changes:
        lines[start:stop] = [new]
    updated = b"".join(lines)
    if Counter(answers(updated)) != Counter(answers(original)) + Counter([entry.rstrip(b"\r\n")]):
        raise ValueError("The answer would not be readable at that place. Nothing was changed")
    write(path, updated, hashlib.sha256(original).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    save_command = commands.add_parser("save", help="publish plan Markdown supplied on stdin")
    save_command.add_argument("slug")
    save_command.add_argument("path", type=Path, nargs="?")
    save_command.add_argument("digest", nargs="?")
    check_command = commands.add_parser("check", help="list what a reader of the plan would miss")
    check_command.add_argument("path", type=Path)
    record_command = commands.add_parser("record", help="record an answer supplied on stdin")
    record_command.add_argument("path", type=Path)
    record_command.add_argument("question", help="the id of the open question, or words from it")
    args = parser.parse_args()
    try:
        if args.command == "save":
            save(args)
        elif args.command == "check":
            for note in notes(plan_path(args.path).read_bytes()):
                print(f"note: {note}", file=sys.stderr)
        else:
            record(args)
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
