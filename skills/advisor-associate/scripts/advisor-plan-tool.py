"""Publish private advisor plans and check or record answers in format 1."""

import argparse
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
        if stat.S_ISLNK(mode) or os.fsencode(entry.name) not in os.listdir(os.fsencode(entry.parent)):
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

class PlanBusy(RuntimeError):
    pass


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
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = path.parent / WRITE_GUARD if digest is not None else None
    if lock is not None:
        try:
            lock.mkdir(mode=0o700)
        except FileExistsError as error:
            raise PlanBusy("Plan directory has an active write guard") from error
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
        except PlanBusy:
            raise
        except (OSError, RuntimeError, ValueError) as error:
            if kind == "explicit":
                print(f"Explicit plan path rejected: {error}. Trying fallback locations.", file=sys.stderr)
            continue
        sys.stdout.buffer.write(os.fsencode(path) + b"\n")
        return
    print("in-session only")

SECTIONS = (
    "Resume", "Objective and outcome", "Terms", "Decisions", "Advisor-decided", "Answers",
    "Open questions", "Todo", "In flight", "Cases and evidence",
    "Implementation", "Accepted defects",
)
FRONT = re.compile(
    r"---\nformat: 1\ntitle: \S[^\n]*\nstatus: (?:draft|confirmed|done)\n"
    r"mode: (?:advise|explain|brief|implement)\nskill: advisor-(associate|partner)\n"
    r"intensity: (normal|long|hardcore|extreme)\n---\n\n"
)
ANSWER = re.compile(
    rb"^(### (Q[1-9][0-9]*) [^\s\n][^\n]*)\n(~{4,})text\n(.*?)\n\3\n", re.M | re.S
)
ENTRY = {
    "Decisions": r"- (D[1-9][0-9]*) \S.*",
    "Advisor-decided": r"- (D[1-9][0-9]*) \S.*",
    "Open questions": r"- (Q[1-9][0-9]*) \S.*",
    "In flight": r"- (PR[1-9][0-9]*) \S.*",
    "Todo": r"- \[([ x])\] ([1-9][0-9]?|100)% (T[1-9][0-9]*) (\S.*?) — evidence: (.*)",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def entries(section):
    return [line for line in section.split("\n")
            if line.strip() and not re.fullmatch(r"<!-- .* -->", line)]


def parse(data):
    text = data.decode("utf-8")
    require("\x00" not in text, "NUL in plan")
    blocks = list(ANSWER.finditer(data))
    for block in blocks:
        require(bool(block[4]) and block[3] not in block[4], "Answer fence also occurs in its payload or payload is empty")
    # Decode the structure separately. The recorder keeps the original byte offsets.
    outline = ANSWER.sub(lambda block: b"\x00" + block[1] + b"\n", data).decode("utf-8")
    require("\r" not in outline, "Use LF for plan structure")
    require(not re.search(r"^ {0,3}(?:`{3,}|~{3,})", outline, re.M),
            "Answers require intact fenced blocks; other fenced content belongs in attachments")
    front = FRONT.match(outline)
    require(front is not None, "Invalid format-1 front matter")
    intensities = {"associate": ("normal", "long"), "partner": ("long", "hardcore", "extreme")}
    require(front[2] in intensities[front[1]], "Intensity does not belong to the selected advisor")
    headings = list(re.finditer(r"^ {0,3}## ([^\n]+)(?:\n|\Z)", outline, re.M))
    require(tuple(heading[1] for heading in headings) == SECTIONS
            and headings[0].start() == front.end() and all(h[0].startswith("## ") for h in headings), "Expected fixed sections with Resume first")
    sections = {}
    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(outline)
        sections[heading[1]] = outline[heading.end():end]
    resume = entries(sections["Resume"])
    labels = ("Phase and round", "Topic letters used", "Next question or step", "Blocker", "If/then")
    require(len(resume) == len(labels) and all(
        re.fullmatch(r"- " + re.escape(label) + r": \S.*", line)
        for label, line in zip(labels, resume)
    ), "Resume must contain its five labeled lines")

    require(entries(sections["Answers"]) == ["\x00" + block[1].decode("utf-8") for block in blocks],
            "Answers require intact fenced blocks under Answers")
    require(all(block[1].decode("utf-8").split(" ", 2)[2].strip() for block in blocks),
            "Answer question must contain text")
    seen = {block[2].decode("ascii") for block in blocks}
    require(len(seen) == len(blocks), "Duplicate record id")
    total = 0
    for section, pattern in ENTRY.items():
        for line in entries(sections[section]):
            match = re.fullmatch(pattern, line)
            require(match is not None, f"Invalid record in {section}")
            key = match[1]
            if section == "Todo":
                done, weight, key, _, evidence = match.groups()
                evidence = evidence.strip()
                require(done != "x" or (evidence.casefold() not in
                        ("", "pending", "none", "-", "—", "–")
                        and not evidence.startswith("<")), "Completed Todo needs evidence")
                total += int(weight)
            require(key not in seen, "Duplicate record id")
            seen.add(key)
    require(total == 100, "Todo weights must total 100")


def plan_path(candidate):
    path = exact_path(candidate)
    require(path.name == "plan.md", "Expected a dedicated directory containing plan.md")
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "Plan must be a regular file without aliases")
    verify_attachment_names(path.parent)
    return path


def record(args):
    path = plan_path(args.path)
    verify_private_paths(path)
    original = path.read_bytes()
    parse(original)
    question_id = args.question.encode("ascii")
    require(re.fullmatch(rb"Q[1-9][0-9]*", question_id), "Expected an open question id")
    payload = sys.stdin.buffer.read()
    require(bool(payload), "Expected answer bytes on stdin")
    longest_run = max((len(run) for run in re.findall(rb"~+", payload)), default=0)
    fence = b"~" * max(4, longest_run + 1)
    # Skip existing blocks when locating a section. Their payload may contain headings.
    outline = ANSWER.sub(lambda match: b" " * (match.end() - match.start() - 1) + b"\n", original)
    start = outline.index(b"\n## Open questions\n") + len(b"\n## Open questions\n")
    end = outline.index(b"\n## Todo\n", start) + 1
    questions = original[start:end]
    question = re.search(rb"^- (" + question_id + rb" [^\n]+)\n", questions, re.M)
    require(question is not None, "Question is not open")
    block = b"\n### " + question[1] + b"\n" + fence + b"text\n" + payload + b"\n" + fence + b"\n"
    # Insert before Open questions, remove only the matched open record, and retain all other bytes.
    heading = start - len(b"\n## Open questions\n")
    updated = (original[:heading] + block + original[heading:start]
               + questions[:question.start()] + questions[question.end():] + original[end:])
    parse(updated)
    write(path, updated, hashlib.sha256(original).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    save_command = commands.add_parser("save", help="publish plan Markdown supplied on stdin")
    save_command.add_argument("slug")
    save_command.add_argument("path", type=Path, nargs="?")
    save_command.add_argument("digest", nargs="?")
    check_command = commands.add_parser("check", help="validate the saved format-1 plan")
    check_command.add_argument("path", type=Path)
    record_command = commands.add_parser("record", help="record an answer supplied on stdin")
    record_command.add_argument("path", type=Path)
    record_command.add_argument("question")
    args = parser.parse_args()
    try:
        if args.command == "save":
            save(args)
        elif args.command == "check":
            parse(plan_path(args.path).read_bytes())
        else:
            record(args)
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
