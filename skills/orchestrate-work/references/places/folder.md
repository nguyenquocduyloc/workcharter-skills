# Place: a folder without Git

- **Unit:** one deliverable, a file or a folder of files. Where a rule says pull request, read deliverable. Sources are read-only. One builder writes one deliverable at a time; several builders at once each work in their own copy.
- **Version:** the SHA-256, always given with the name. For one file that is no link: `shasum -a 256 FILE`. For a folder: the SHA-256 of its manifest, made with the recipe below. Any edited file makes a new version. Where a rule says head or SHA, read this.
- **Kept copies:** before the build, copy what is there. Of large sources, note the SHA-256 instead. Copy each version that you send to review, with the same SHA-256. Keep copies and manifests in `<deliverable>.review/` beside the deliverable, each under a new name, not in a temporary folder.
- **Compare:** `diff` against the kept copy, new work against the brief and the sources.
- **Checks:** compute every figure again, trace every claim to its source, name contradictions between sources, test the limits in the brief, look at the finished form where layout matters, and show that the sources did not change.
- **Tier:** set it by the harm if the result is wrong. Normally Tier 1. Money, legal matters, health, personal data, rules for agents, graders or evaluators, and security code are Tier 2. Money means figures that somebody will decide or pay on. In doubt Tier 2, with the concrete risk as the reason. There is no Tier 0 here and no tool: say in one line why you chose it.
- **Tester and cold reader:** a report's figures and conclusions are its behaviour; a cold reader only when it tells somebody what to do, or at `polished`.
- **Units that depend on each other:** a unit right only on top of another always waits: deliver the first and report the second as blocked until the owner took over the first. Else build them side by side from the files as they were, put them together as step 2 says, and report the order.
- **Record:** `<deliverable>.review.md` beside the deliverable, never inside it. The reviewer writes its entry there, in place of the pull request text.
- **Hand back:** the path and always its SHA-256, with the rest of step 10.
- **Undo:** only while its SHA-256 is still the one handed back, else a later edit is lost: replace the deliverable with the kept copy, never copy over it, or remove the file when there was none before. Name the path of the copy.

## The version of a folder

Put the manifest outside the folder, with a new name each round: `folder_version FOLDER FOLDER.review/round-1.sha256`. The recipe does not see `.DS_Store`, `Thumbs.db`, empty folders and file permissions: name such a change in words. It stops at a link, a special file, or anything it cannot read: remove the cause or ask, and never name a version from a run that stopped. On Linux, write `sha256sum` for `shasum -a 256`.

```sh
folder_version() (
  stop() { echo "STOP: $1" >&2; exit 1; }
  [ -d "$1" ] && [ ! -L "${1%/}" ] || stop "$1 is not a folder"
  at=$(cd "$(dirname "$2")" && pwd -P) && out=$at/$(basename "$2") || stop "no place for the manifest"
  [ ! -e "$out" ] && [ ! -e "$out.part" ] || stop "$2 exists already: use a new name for each round"
  cd "$1" && here=$(pwd -P) || stop "cannot open $1"
  case $out in "$here"/*) stop "keep the manifest outside the folder" ;; esac
  odd=$(find . ! -type f ! -type d) || stop "a folder cannot be read"
  [ -z "$odd" ] || stop "a link or special file: $odd"
  find . -type f ! -name .DS_Store ! -name Thumbs.db -exec shasum -a 256 {} + > "$out.part" || stop "a file cannot be read"
  [ -s "$out.part" ] || stop "no files"
  ! grep -q '^\\' "$out.part" || stop "a file name with a backslash or line break"
  LC_ALL=C sort -k 2 "$out.part" > "$out" && rm "$out.part" || stop "cannot write the manifest"
  shasum -a 256 "$out"
)
```

## Gates this place lacks

| Gate | What happens |
|---|---|
| The `agent-review` status | Nobody posts one. The verdict stands in the record |
| CI | The checks above, run by the reviewer on the exact version. Say that there is no CI |
| The merge policy and the merge guard | Nothing is merged. The work stops at the hand-back. Sending, publishing or putting the result in place of something in use is the owner's step |
| The reviewed-files manifest | The version recipe's manifest, or the file's SHA-256, in the record |
| The landing procedure for a work item | Does not run. The reviewer writes the record and returns the verdict |
| The default branch as a trusted source | Only a trusted installation outside this folder counts for the skill's own files. Rules that stand in the folder and were there before the work are project rules; a file that this work changed is not |
| A reviewer or builder charter | The limits in the brief template hold on their own |
| New tests that fail on the base | Only for a script: run its tests against the kept copy. For a document, the checks above stand in |

Do not send the record or kept copies with the deliverable.
