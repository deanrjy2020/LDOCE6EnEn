# Working instructions

Before starting a task, read `~/bin/dean-utils/backups/CLAUDE.md` and follow its applicable instructions. Resolve `~` against the user's home, not a hardcoded username. Then read `docs/MAINTENANCE.md` for dictionary work and `README.md` for the directory layout and Git Bash commands.

- The main requirement is to avoid regressions. Keep each bugfix narrowly scoped.
- `dictionary/` contains the imported editable source. Its initial import passed full-corpus validation; do not rerun split or rebalance its shards. The selected original MDX is recorded in `config/baseline.json`. Keep its manifest, keys, record IDs, ordering, and shard boundaries unchanged during body fixes.
- Preserve all body characters, including spaces and entities. Source body LFs are formatting only. Never run an HTML prettifier or whitespace normalizer.
- Use `lookup` to identify all records for a key. Duplicate keys are intentional.
- Daily bugfix workflow: edit shard bodies, add a regression test, then run `python run.py --build`. Do not require the user to manage a previous TXT or an allow list. Optional scope comparisons are diagnostic tools, not build prerequisites.
- For a real bug, add a focused regression test that fails before the fix and passes afterward. Structural checks do not prove that a definition or sense assignment is correct.
- Run `python -m unittest discover -s tests -v` after tool changes. Changes to split/build logic also require the full-corpus runner documented in `docs/MAINTENANCE.md`.
- Builds must use new output paths. Do not overwrite the original MDX recorded in `config/baseline.json`.
- Inspect relevant entries in the actual dictionary reader for changes to layout, navigation, or audio. State explicitly when this was not performed.
- Do not commit, push, or publish unless explicitly requested by the user.

- Keep the root Python entry point `run.py`. Implementation belongs in `tools/`, tests in `tests/`, and documentation in `docs/`.
- Use Git Bash paths in user-facing commands. Use `docs/VALIDATION.md` for the scope of completed checks. Results from another TXT baseline do not validate the selected MDX.
