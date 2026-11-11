# Validation status

Date: 2026-11-08.
Environment: Windows x64, CPython 3.14.2, Git Bash.

## Selected baseline

- Original: `tmp/LongmanDictionaryOfContemporaryEnglish6thEnEn_20240202.mdx`.
- MD5: `01f052e6ce6c8a94b47f79550bb2411a`.
- Selection: `config/baseline.json`.
- The original MDX has not been modified. `dictionary/` has been imported; see the full-corpus results below.

## Checks completed after directory reorganization

| Check | Result |
| --- | --- |
| `python -m unittest discover -s tests -q` | 82 tests passed |
| Git Bash `python run.py --setup` after reorganization | Offline installation and pip check passed |
| Public `run.py` maintenance entry points | Split, merge, lookup, analysis, and error reporting passed |
| CLI negative tests | Correct script path and tool-specific ERROR diagnostics checked |
| `tests.full_validation` on a two-record fixture | Byte comparison and fault-injection checks passed |
| `python tests/smoke.py .` | MDX/MDD round-trip, duplicate keys, Unicode paths, binary resources, overwrite protection, and content mismatch detection passed |
| `.venv/Scripts/python.exe tests/reference.py` | Current CreationDate, preservation of other header fields, No/2 index encryption read-back, and unsupported-reference rejection passed |

The unit suite covers duplicate keys, record boundaries, meaningful whitespace, CRLF/LF, a missing final newline, malformed input, edit scope, and selected HTML diagnostics. Scope checks compare against the supplied baseline; allowing an ID does not permit structural regressions.

## Relevant earlier results

- Before the directory move, the selected 20240202 MDX's 52,746 records were rebuilt and passed full content read-back in reference mode.
- That full run preserved the old CreationDate. The later change to use the current date passed reference-mode regression tests. It was not followed by another full-corpus run.
- Matching header settings did not reproduce the original MDX's binary hash. This is not a current acceptance requirement.
- The two TXT exports previously compared differed only by the final CRLF. Removing those two bytes made their MD5 values equal. Split/merge must preserve whichever exact TXT is imported, including its final-newline convention.

## Not established

- A full current-corpus analysis report has not been generated.
- Reader display, navigation, audio, external resources, cross-record links, and definition accuracy have not been validated.
- No Git commit or push was performed.

The copied reports described a different TXT baseline. Their useful rules and test coverage are now consolidated into MAINTENANCE.md and this file. Obsolete paths, hashes, tool snapshots, and corpus statistics were removed rather than presented as current results.

## Initial import and full-corpus validation

The selected original MDX was exported with the locked toolchain. The export's final CRLF was retained.
The splitter imported 52,746 records into 565 fixed shards.
Reimport produced the same manifest and every shard byte for byte.
The pristine merge reproduced all 1,153,290,084 baseline TXT bytes.
Baseline TXT MD5: `b401466dbadde35d82f462b9018595c9`.
Baseline TXT SHA-256: `9ca11df5d8bdd47389a54f43ee42d33816cc96ce097fa96eea56318b0f48b6e6`.

Full scope checking found zero changed records. Temporary fault injection verified allowed edits, rejection of undeclared edits, rejection of new HTML diagnostics, and no published output after a failed pristine merge.
Original MDX MD5 was checked before and after the workflow and remained unchanged.
The machine-readable result and tool hashes are in [import-validation.json](import-validation.json).
Generated TXT and scratch outputs remain ignored. The editable dictionary files are intended for Git tracking; no commit or push is part of this import.

## Three-digit shard names and line-length inspection

- Renamed all 565 shards to part-001.txt through part-565.txt; updated only manifest file references.
- SHA-256 checks before and after each rename confirmed unchanged shard bytes.
- 82 unit/integration tests passed after the naming change.
- Repeated full-corpus validation passed: regenerated shards and manifest match, pristine merge is byte-identical to the accepted baseline, and all scope/HTML fault-injection checks passed.
- Baseline TXT hash and record/shard counts did not change. The current tool hashes are in import-validation.json.
- Body formatting was measured, not changed. See FORMATTING.md and line-lengths.json.

## Daily bugfix build workflow

- Public merge CLI removed. --build always merges the current shards internally and never reuses an old merged TXT.
- Daily build: all tests, fresh merge, pack, and content read-back. Old TXT baselines and allow lists are not required.
- Header settings come from config/mdx-header.xml. No original MDX is needed at build time; missing config fails explicitly.
- 87 unit/integration tests, smoke tests, and reference tests including XML header read-back passed.
- A full --build passed for all 52,746 records. Output: out/build-workflow-verified.mdx. CreationDate=2026-11-8, Encrypted=2, other header fields preserved.
- Full corpus split/merge and fault-injection regression validation also passed for this tool change. That developer check used the retained import TXT; it is not part of normal --build.
- See build-workflow-validation.json for the current tool hashes and results.
- Dictionary tracking was restored. No MDX file was added to Git. No reader UI checks, commit, or push were performed.

## Output layout, resources, and Windows rename retries (2026-11-08)

Environment: Windows x64, CPython 3.14.0, Git Bash. The Python check now requires only 3.14.x.

- `python -m unittest discover -s tests -q`: 97 tests passed (three consecutive runs).
- `python run.py --test`: unit, smoke, and reference suites passed; their temporary directories under build/tests/ are removed on success.
- A full `python run.py --build` to a fresh folder passed for all 52,746 records. The merged TXT was 1,153,290,084 bytes with MD5 `b401466dbadde35d82f462b9018595c9`, equal to the baseline TXT.
- css, js, and jpg were copied from dictionary/resources/ next to the MDX and compared byte for byte with the sources.
- The title in the MDX header is `LDOCE6 En-En`, from config/mdx-header.xml.
- The TXT unpacked from the original MDX lacks the final CRLF. With CRLF appended it matches the build output byte for byte.
- Transient `PermissionError` on rename/replace (Windows scanners) is retried by tools/fsutil.py; before this change `split_dictionary` failed in about half of the unit-test runs.

Not performed: reader display of the title, css, js, cover, navigation, and audio; the full-corpus split/merge validation (`tests.full_validation`) after the retry change; checking that the css and js match the original MDD.

## Short deployment filenames (2026-11-09)

- Default build output is build/LDOCE6EnEn/LDOCE6EnEn.mdx, with matching TXT, CSS, JS, JPG and external MDD names.
- 98 tests, smoke and reference suites passed as part of a complete --build. Read-back verified all 52,746 records.
- Independent raw MDX comparison against the selected original passed in record order, including duplicates and NUL terminators. Only the CSS and JS filename substitutions are allowed by that comparison.
- All 565 source shards were independently compared against Git HEAD. Exactly 52,746 CSS and 52,746 JS references changed; all other source bytes and the manifest are unchanged. This covers every record ID in the manifest.
- CSS, JS and JPG contents match their former tracked files byte for byte, both in source and deployment output.
- MDD was copied from build/LDOCE6EnEn_oldname/ into the new deployment directory. SHA-256 matches before and after copying; see config/mdd.json. Neither MDD nor generated output is tracked by Git.
- See filename-migration-validation.json for archive comparison results and the generated MDX SHA-256.
- Historical baseline paths and hashes are unchanged. The pristine-import full_validation runner was not rerun against intentionally edited shards; this change does not alter split/merge logic. The full build and independent whole-corpus comparisons above validate the migration.
- Not performed: reader checks for CSS, JavaScript interactions, cover, images and audio. No commit or push.

## I/O resilience and seeded properties (2026-11-10)

- Added tests/test_dictionary_resilience.py: four I/O test methods and one fixed-seed property test using 80 generated dictionaries and multiple shard thresholds.
- Injected partial-write ENOSPC, mid-stream read EIO, publish failure, and competing output creation. Checks verify preserved inputs, no incomplete published output, temporary-file cleanup, and successful retry after removing faults.
- Properties independently assemble UTF-8 input bytes, including duplicate keys, BOM, combining characters, whitespace, literal delimiters, mixed EOL and final-newline variants. Rebuilt bytes and per-record hashes must match those inputs.
- The first full run exposed an existing test that assumed exactly three rename attempts. Windows added a real retry after the two injected failures. The test now requires at least three attempts and retains its successful-publication and cleanup assertions.
- Final `python run.py --test` passed: 103 unittest tests, MDX/MDD smoke tests, and reference tests.
- `git diff --check` passed. Only tests and documentation changed; the maintained dictionary and tool implementation were not modified.
- No full-corpus rebuild or reader UI check was performed for this test-only change. These tests do not simulate process termination or power loss. No commit or push was performed.
