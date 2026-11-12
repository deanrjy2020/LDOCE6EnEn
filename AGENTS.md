# Working instructions

Before starting a task, read `~/bin/dean-utils/backups/CLAUDE.md` and follow its applicable instructions. Resolve `~` against the user's home, not a hardcoded username. Then read `docs/MAINTENANCE.md` for dictionary work and `README.md` for the directory layout and Git Bash commands.

- The main requirement is to avoid regressions. Keep each bugfix narrowly scoped.
- `dictionary/` contains the imported editable source. Its initial import passed full-corpus validation; do not rerun split or rebalance its shards. The selected original MDX is recorded in `config/baseline.json`. Keep its manifest, keys, record IDs, ordering, and shard boundaries unchanged during body fixes.
- Preserve all body characters, including spaces and entities. Source body LFs are formatting only. Never run an HTML prettifier or whitespace normalizer.
- Use `lookup` to identify all records for a key. Duplicate keys are intentional.
- For every dictionary bugfix, carry out the default workflow autonomously: locate all affected records, edit only the relevant TXT bodies, verify according to the risk-based test policy below, run `python run.py --build`, and review the final Git diff for unrelated or missing edits. Do not stop after changing the TXT or merely suggest these checks to the user.
- Choose verification by risk. For an unambiguous, localized spelling or punctuation correction, inspect the intended phrase and neighboring content, check all corpus occurrences, and verify the exact diff; no new permanent test is required. For sense assignment, repeated-content synchronization, navigation, HTML structure, or tool logic changes, add or reuse a focused regression test.
- When a regression test is required, keep it in `tests/test_*.py` so future --build runs execute it. Confirm the same test fails on the pre-fix content and passes on the fixed content. Reuse an existing test when it already detects the bug; do not add duplicate tests merely because there is a new commit.
- A Git diff or exact-replacement check establishes change scope, not semantic correctness. Build read-back establishes that the MDX matches the source, not that the source is correct. For higher-risk changes, neither replaces a focused regression test. Simple text corrections may use the exact checks described above.
- Do not require per-commit expectation JSON, an old TXT, or a user-managed allow list for ordinary fixes. Unusual bulk migrations may use a focused, one-time exact-change check. Documentation-only changes do not need new regression tests.
- If a relevant reader check cannot be performed, report it explicitly. Do not claim that automated checks prove the absence of all bugs. Use a fresh --output when the default build output already exists.
- Structural checks do not prove that a definition or sense assignment is correct. Documentation-only and formatting-only documentation changes need no tests.
- Run `python -m unittest discover -s tests -v` after tool changes. Changes to split/build logic also require the full-corpus runner documented in `docs/MAINTENANCE.md`.
- Builds must use new output paths. Do not overwrite the original MDX recorded in `config/baseline.json`.
- The user performs Eudic/dictionary-reader checks. Do not automatically attempt reader UI automation unless explicitly requested. Complete automated checks and --build, provide the output path, and report reader verification as pending user review.
- Do not commit, push, or publish unless explicitly requested by the user.

- Keep the root Python entry point `run.py`. Implementation belongs in `tools/`, tests in `tests/`, and documentation in `docs/`.
- Use Git Bash paths in user-facing commands. Use `docs/VALIDATION.md` for the scope of completed checks. Results from another TXT baseline do not validate the selected MDX.

- `version.txt` is the tracked release/content date (YYYY.MM.DD). Update it only when the user explicitly requests a version bump. Content/resource fixes, release preparation, rebuilds, documentation/tests and tooling changes do not authorize a bump by themselves. Build directory versions and MDX CreationDate use this file; log filenames use the same version date; log headers retain the actual run timestamp. Never update version.txt automatically during a build.

- Normal --build verifies all output hashes against tracked root md5.txt. For an intentional, reviewed content/resource/version change, use --build --update-md5 with a fresh output path to accept new hashes only after tests and read-back pass. Review the md5.txt diff alongside the fix. Never update the snapshot just to silence an unexplained mismatch.
