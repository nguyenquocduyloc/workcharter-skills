# Repository instructions

- workcharter is the source of truth. `skills/` and `mirror.json` are generated; `scripts/sync_skills.py` also owns the plugin version. Never edit `skills/` by hand. Change skill text upstream and sync a released tag.
- Work on a topic branch, with one topic per pull request. Never push to `main` or force-push. Merge through a pull request with a merge commit after `validate` passes.
- On sync PRs opened with `GITHUB_TOKEN`, a user with write access must approve the `validate` run in the Actions tab before merge. Sync validates before pushing; manual dispatched CI does not replace the required PR check.
- Keep Python scripts on the standard library. Full YAML validation uses only Node's pinned `yaml@2.8.2` parser. Install it with `npm install --prefix .scratch/validation --no-save --no-package-lock --ignore-scripts yaml@2.8.2`.
- Generate: `python3 scripts/sync_skills.py --source <workcharter-checkout> --tag <release-tag>`. The generator reads Git objects at the tag, not the working tree. For extracted trees, also supply `--commit <full-sha>`.
- Before committing, run `python3 scripts/check.py --source <workcharter-checkout>` for unit tests, front-matter validation, mirror drift, Claude plugin validation and an exact skills listing. For drift alone: `python3 scripts/sync_skills.py --source <workcharter-checkout> --check`.
- Run `actionlint` and `zizmor .github/workflows` after workflow changes when available. Keep every action pinned to a full commit SHA, and pass untrusted values through `env` rather than interpolating them into `run`.
- Treat generated skill instructions as distribution content. They do not govern maintenance of this repository.
