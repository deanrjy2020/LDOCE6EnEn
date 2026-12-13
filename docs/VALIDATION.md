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

## Dated build directories and MD5 output (2026-11-10)

- Default --build output uses build/LDOCE6EnEn_vYYYY.MM.DD/LDOCE6EnEn.mdx, based on the local date at command start. Explicit --output is unchanged.
- After successful packing, read-back and resource copy, every output file is hashed as a binary stream and printed in md5sum format with Git Bash-compatible paths.
- 108 tests, smoke and reference suites passed. Focused checks cover zero-padded dates, date reevaluation, all final files including existing MDD/nested resources, and no checksum report after pack failure.
- Full --build succeeded for 52,746 records in build/LDOCE6EnEn_v2026.11.10/. All five printed MD5 lines exactly matched independent Git Bash md5sum -b output. A second default build rejected the existing output before tests or packing.
- The required tests.full_validation runner passed on all 52,746 records and 565 shards, including byte-exact roundtrip and scope/HTML fault injection (318.007 seconds). It used an isolated pre-rename Git snapshot under build/version-baseline-source/, plus a copy of the original exported TXT with its final CRLF restored and SHA-256 verified against config/baseline.json. The original files and live dictionary were not modified. Report: build/version-full-check/validation_report.json.
- No reader UI checks were performed; this change affects output paths and console checksums only. No commit or push.

## Last-build log (2026-11-10)

- --build tees all command and child-process stdout/stderr to build/log_v.YYYY.MM.DD.txt. Each attempt overwrites the same-day log and records the exit code.
- 109 tests, smoke and reference suites passed. The logging test covers Unicode child output, stderr, nonzero exit propagation and same-day overwrite.
- A real invalid --build returned code 2 and logged its argument error. The next full build succeeded for 52,746 records at build/LDOCE6EnEn_v2026.11.10_logcheck/LDOCE6EnEn.mdx and replaced that failure log. The complete captured console byte stream, including all five MD5 lines, matched the content within the saved log.
- The proposed root md5.txt comparison/update feature was removed at the user request. No md5.txt or update flag was retained. Existing MD5 printing remains unchanged.
- No dictionary source or packing logic changed in the logging addition. No reader UI check, commit or push.

## Fixed release date from version.txt (2026-11-10)

- Root version.txt is now the tracked source for the output directory version and MDX CreationDate. It starts at 2026.11.10; logs retain their actual run date. MDX packing without a reference also uses the fixed version. Builds never bump the version automatically.
- 115 tests, smoke and reference suites passed. New checks cover malformed/missing/impossible dates, early failure even with explicit --output, version reload, exact header/checksum preservation and identical bytes from different generated dates after pinning one version.
- A full build of all 52,746 records succeeded at build/LDOCE6EnEn_v2026.11.10_fixedversion/LDOCE6EnEn.mdx. CreationDate is 2026-11-10. MD5 is 6410bdcab6045eacce3f5f7a126591f7, identical to the retained earlier build of the same version.
- The historical full-validation fixture was no longer available. The full-corpus runner instead passed on an isolated fixture generated from the retained current-version TXT: 52,746 records and 562 temporary shards. This validates that TXT roundtrip and scope/HTML fault injection, not the removed original MDX. The maintained dictionary (565 shards and its original manifest) was not resplit or changed. Report: build/fixed-version-full-check-current/validation_report.json.
- No MD5 baseline comparison was reintroduced. Stable dates alone do not prove binary reproducibility across toolchain changes. No reader UI checks, commit or push.

## Accepted MD5 snapshot (2026-11-10)

- Root md5.txt now records the five previously verified current-version output hashes, using paths relative to the output directory. The retained artifacts were hashed again and matched the earlier accepted values before initialization.
- Normal --build compares hashes and the full file inventory after packing/read-back/resource copying. Missing/changed/extra files or an invalid snapshot fail without changing md5.txt. --build --update-md5 explicitly accepts new hashes only after the earlier build stages succeed; replacement of the snapshot is atomic.
- 123 tests, smoke and reference suites passed. Seven checksum tests cover initialization/update, successful compare, changed/missing/extra files, invalid snapshots, failed publication and preservation on failed packing. A separate real CLI fixture confirmed nonzero exit on mismatch, successful explicit update, and a subsequent matching build.
- The full dictionary packed and passed read-back, but the overall --build then failed during resource copy: dictionary/resources/mdd.txt disappeared during the running build. The user was editing a replacement readme.txt and explicitly requested that it not be accepted yet. md5.txt remained unchanged. The five files already generated were independently compared successfully against the snapshot; this does not claim successful deployment of the pending readme.txt.
- Full-corpus validation passed on a disposable fixture from the retained current-version TXT: 52,746 records and 562 temporary shards, with byte-exact roundtrip and scope/HTML fault injection. Report: build/md5-full-check/validation_report.json. The maintained dictionary was not resplit or changed.
- The user deferred readme.txt acceptance at this stage; it was subsequently accepted as recorded below. No reader UI check, commit or push.

## readme.txt accepted into MD5 snapshot (2026-11-10)

- At the user request, --build --update-md5 completed successfully using fresh output build/LDOCE6EnEn_v2026.11.10_readme/LDOCE6EnEn.mdx.
- 123 tests, smoke and reference suites passed, and full MDX read-back verified all 52,746 records before updating the snapshot.
- Root md5.txt now includes readme.txt. The five previously accepted hashes are unchanged. The deployed README matches dictionary/resources/readme.txt byte for byte.
- Independent Git Bash md5sum -c verification passed for all six output files. Version remains 2026.11.10. No commit or push.

## Version-matched build log (2026-11-11)

- Build logs now use build/log_vYYYY.MM.DD.txt with the release date from version.txt, matching the default output folder. The extra dot after v is removed. Repeated attempts for one version overwrite its log; headers retain actual run timestamps. This supersedes the earlier daily-log naming notes.
- Updated the existing logging test without adding tests. It failed against the old implementation and passed after the fix. All 123 unittest tests passed. Coverage retains child stdout/stderr, Unicode, exit codes and overwrite behavior.
- No dictionary content, version, checksum snapshot or packing logic changed. Full-corpus validation, MDX rebuilding and reader checks were not run for this log-filename-only change.

## TODO 1: complete the LLA tip example (2026-11-11)

- Selected baseline remains the 2024.02.02 MDX recorded in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Changed only the truncated example in r000657 advice, r000662 advise, r010091 counselling, r020065 guidance, r038114 recommendation and r047425 tip. Exact byte comparisons against Git confirmed only the six intended replacements across five shards. Manifest, keys, IDs and shard boundaries are unchanged.
- The focused content test failed for all six records before the fix and passed afterward, checking the complete example under tip and the neighboring tip on material. All 124 unittest tests, smoke and reference suites passed.
- --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_todo1/LDOCE6EnEn.mdx, including read-back of all 52,746 records. Only TXT and MDX hashes changed in md5.txt; resource hashes are unchanged.
- Per user request, version.txt remains 2026.11.10. The Chinese release note is under the next-version placeholder at release_notes.txt line 6; the published release notes are unchanged.
- Reader UI checks were not performed for this text-only correction. No commit or push.

## TODO 2: restore eight backslash symbols (2026-11-11)

- Selected baseline remains config/baseline.json's 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Fixed the main definition in r002946 backslash and seven Thesaurus copies across r001420 ampersand, r001556 angle brackets, r002434 asterisk, r002946 backslash, r037133 punctuation mark (two copies), and r042674 slash. Exact byte comparisons with HEAD confirmed only these eight insertions across six shards; keys, IDs, manifest, boundaries, markup and other characters remain unchanged.
- Two focused tests failed on pre-fix Git content and passed on fixed content. They check the literal symbol in the anchored main definition, both expandable and inline Thesaurus variants, and the neighboring slash definitions. All 126 unittest tests, smoke and reference suites passed.
- --build --update-md5 succeeded in fresh output build/LDOCE6EnEn_v2026.11.10_todo2/, including read-back of all 52,746 records. Only TXT and MDX hashes changed; all resource hashes stayed the same. Version remains 2026.11.10 as requested, with Chinese notes under next release.
- Reader UI verification could not be completed: the Windows computer-use window discovery timed out twice, including a fresh-session retry. Automated read-back confirms the symbols are preserved in MDX but does not verify reader rendering. No commit or push was performed by the agent.

## TODO 3: correct the LLA your news example (2026-11-11)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Corrected eight examples in r029675 moment, r032447 opportune, r032448 opportunely, r047324 time (two copies), r047345 timely, r047384 timing, and r051412 well-timed. Lookup also returned r047323 Time; that record and its shard remain unchanged.
- The focused test failed on pre-fix content and passed after correction. It checks the complete example under the intended timing expression, its definition and neighboring example, including both copies in time. Exact byte comparisons confirmed only the eight intended replacements across four shards. Full-corpus search found zero erroneous copies and eight corrected copies.
- All 127 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_todo3/LDOCE6EnEn.mdx, with all 52,746 records verified by read-back. Only TXT and MDX hashes changed; resource hashes are unchanged.
- Version remains 2026.11.10 as requested. Chinese release notes were added under next release. Keys, IDs, manifest and shard boundaries are unchanged. No reader UI check was performed for this text-only correction. No commit or push was performed by the agent.

## TODO 5: Pennsylvania Dutch duplicate removal (2026-11-11)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Under the user's explicit deletion exception, corrected the adjective in r034060 Pennsylvania Dutch and removed r034068 Pennysylvania Dutch. Their bodies matched after spelling correction.
- Exact byte and manifest comparisons confirmed only that correction and deletion. The removed record's original metadata moved to removed_records; all other metadata, IDs, order, 565 shard assignments and imported source metadata remain unchanged. The active count is 52,745. Full-corpus links, including URL-decoded references, contained no incoming references to the erroneous key.
- Added explicit removal support without renumbering IDs. Tests cover first/middle/last deletions, byte-exact surviving output, lookup exclusion, pristine rejection, removal scope checks, baseline metadata verification, and rejection of undeclared gaps, overlapping/duplicate IDs and reordering.
- The focused content test failed before the fix and passed afterward. All 130 unittest tests passed, followed by successful build tests, smoke and reference suites. --build --update-md5 succeeded in build/LDOCE6EnEn_v2026.11.10_todo5/; MDX read-back verified all 52,745 records. Only TXT and MDX hashes changed; resource hashes and version.txt are unchanged.
- The initially selected retained TXT disappeared before validation could read it. The full-corpus runner instead passed using an isolated fixture generated from the current source: 52,745 records, 562 temporary shards, byte-exact roundtrip and scope/HTML fault injection (172.388 seconds). Report: build/todo5-full-check-current/validation_report.json. This validates the current TXT, not a new validation of the original MDX. The maintained dictionary was not resplit.
- Chinese next-release notes and TODO 5 were updated. Reader UI verification was not performed; the previous Windows automation attempts failed to discover reader windows. Automated lookup and read-back do not establish reader rendering/navigation correctness.

## TODO 8: disaster collocation separator (2026-11-11)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Lookup returned only r012605 disaster in part-135.txt. A full-corpus scan, ignoring source formatting LFs, found one erroneous complete/total/disaster and eight correctly spaced complete/total disaster occurrences.
- Replaced only the extra slash with a space in sense 2: something is a complete/total disaster. Context review confirmed the neighboring parade example. Exact byte comparison confirmed all other shard bytes unchanged; manifest, keys, IDs and shard boundaries are unchanged.
- Applied the newly accepted risk-based test policy: this unambiguous punctuation correction needs no new permanent regression test. Existing unit, smoke and reference suites passed in the build.
- --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_todo8/LDOCE6EnEn.mdx after restoring version.txt to 2026.11.10 at the user request. Read-back verified all 52,745 active records. The initial 2026.11.11 build is superseded; version bumps now require an explicit user request; only MDX and TXT hashes changed in md5.txt, with resource hashes unchanged.
- Reviewed the final diff and ran git diff --check. Reader UI verification was not performed for this text-only correction. No commit or push.

## TODO 11: thousandth single-copy preview (2026-11-12)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Only r047108 thousandth in part-507.txt was changed. All bytes outside this record match HEAD; keys, IDs, manifest and shard boundaries are unchanged. The other 40 exact-duplicate candidates remain untouched.
- Kept one complete thousand body, including the adjective and noun run-ons and anniversary example. Removed the duplicate body and, at the user's request, both derivative navigation buttons and their LDOCE6_thousandth_1/2 anchors. Full-corpus reference search found these navigation anchors only in the edited record and no entry://thousandth incoming links.
- The final focused regression test failed with the navigation present and passed after removal. It verifies one parent heading, no derivative navigation, unique anchors, both parts of speech, the example, and exact equality with the parent body after excluding its wrapper anchor. Earlier checks also failed on the original duplicate body.
- All 131 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded in build/LDOCE6EnEn_v2026.11.10_thousandth_no_nav/, with all 52,745 records verified by MDX read-back. Version remains 2026.11.10. Only MDX/TXT hashes changed; resources are unchanged. The earlier thousandth_preview output is superseded.
- Reader verification is pending user review. The earlier Computer Use attempt was denied access to Eudic; at the user's request, future reader checks are user-owned and no further UI automation was attempted. Reviewed final source/checksum diff and git diff --check. No commit or push.

## TODO 11: remaining 40 duplicate derivative records (2026-11-12)

- Reviewed the staged thousandth change against HEAD before proceeding: outside that record all bytes match; the retained copy equals either original copy after removing navigation. Only one exact duplicate, navigation bars and their two wrapper anchors were removed. All definitions, examples, resource paths and original content anchors remain.
- Applied the same change to the remaining 40 records in 39 shards. Including thousandth, the final HEAD-to-worktree review covers exactly 41 records in 40 shards. Every retained body is byte-identical to its original complete copy, excluding navigation and source formatting LFs; every other record is unchanged. Manifest, keys, record IDs, shard boundaries and version.txt are unchanged. Original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Changed record IDs: r004179, r005770, r010120, r010737, r012229, r014002, r014006, r015612, r015645, r015739, r018208, r018510, r019137, r022183, r022751, r023945, r024346, r024686, r028262, r028518, r029172, r029249, r030340, r034520, r035159, r035266, r035355, r035779, r036597, r036658, r036824, r039073, r040386, r041604, r044097, r045752, r046046, r047108, r048288, r048469, r051973. The corresponding headwords are listed in release_notes.txt. A one-time exact-change report is in build/derivative-dedup-exact-change-review.json.
- Lookup identified each target. Full-corpus href scanning, including URL-decoded fragments and links from other target records, found no cross-record references to removed navigation anchors.
- Extended the existing regression test to all 41 records, comparing each complete retained body with its parent record and checking one heading, no derivative navigation, unique anchors, and resolved local targets. Before the bulk fix, exactly the 40 unfixed cases failed; afterward all 41 passed. No separate duplicate test was added.
- All 131 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_derivatives_dedup/LDOCE6EnEn.mdx; read-back verified all 52,745 records. Only MDX/TXT hashes changed, with resource hashes unchanged. Final diff and whitespace checks passed.
- Eudic verification remains user-owned and pending; no reader automation was attempted. Existing staged changes were preserved; this extension was left unstaged. No commit or push.

## TODO 13: age collocation example (2026-11-12)

- Continued WIP commit c415085 without changing its five corrected shards or adding duplicate tests. Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a).
- Lookup confirmed r000794 age (2 copies, part-009.txt), r018888 get (1, part-206.txt), r026719 live (3, part-286.txt), r033596 particular (2, part-355.txt), and r037927 reach (2, part-403.txt). Full-corpus scanning with formatting LFs removed found zero erroneous phrases and ten corrected phrases.
- Exact byte comparison against the WIP parent confirmed that the five shards only replace `living to to the age of 80` with `living to the age of 80`. Neighboring examples, HTML, resource references and whitespace are preserved. Manifest, keys, IDs, ordering, shard boundaries and version.txt are unchanged.
- Reused AgeCollocationExampleTests. The same test failed for all five keys against actual pre-fix shards in an isolated fixture and passed against the maintained source. It verifies the complete example under the intended collocation and the preceding age-of-5 example. The first fixture attempt failed inventory validation before testing content; the complete fixture corrected that setup error.
- README now separates completed 13a from deferred 13b. Forum posts 83 and 5 were retrieved; source lookup for A confirmed the empty navigation label and amp/amps abbreviation. No navigation or CSS change was made.
- All 132 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_todo13_verified/LDOCE6EnEn.mdx; read-back verified all 52,745 active records. Only MDX/TXT hashes changed; resource hashes and version 2026.11.10 are unchanged.
- Final diff and git diff --check passed. Reader verification remains pending user review; no reader automation, commit or push was performed. Existing untracked patch and conversation files were left unchanged.

## TODO 13: chap repeated phrase (2026-11-12)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Lookup identified only r007313 chap in part-074.txt.
- Removed the second `before reaching` from the cheque-book example. Full-corpus scanning with formatting LFs removed found exactly one erroneous phrase before the edit and zero afterward. Reviewed the complete sentence and neighboring corpus examples; exact byte comparison against HEAD confirmed no other shard changes.
- This localized text correction uses context, corpus and exact-diff checks under the risk-based policy; no new permanent test is needed. Removed its summary and appendix rows from TODO13_REPEAT_AUDIT.md and reduced remaining counts. Manifest, keys, IDs, shard boundaries and version.txt remain unchanged.
- All 132 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_chap/LDOCE6EnEn.mdx; read-back verified all 52,745 active records. Only MDX/TXT hashes changed; resources and version 2026.11.10 are unchanged.
- Final diff and whitespace checks passed. Reader verification remains pending user review; no reader automation was attempted.

## TODO 13: coupon repeated phrase (2026-11-12)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Lookup identified only r010161 coupon in part-107.txt.
- Full-corpus search with formatting LFs removed confirmed one occurrence of about editorial about editorial subjects. Replaced it with about editorial subjects in the enquiries example. Exact comparison against HEAD confirms one body-line change only; all other dictionary bytes, resource references, manifest and version.txt are unchanged.
- This localized text correction uses context review, corpus search and exact-diff checks under the risk-based policy; no new permanent test was added. Removed the completed context from both TODO13_REPEAT_AUDIT.md tables and updated remaining counts.
- All 132 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_coupon/LDOCE6EnEn.mdx; read-back verified all 52,745 active records. Only MDX/TXT hashes changed; resources and version 2026.11.10 are unchanged. Final diff and whitespace checks passed.
- Eudic verification remains pending user review; no reader automation, commit or push was performed.

## TODO 13: unparalleled repeated article (2026-11-12)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Lookup identified only r049519 unparalleled in part-532.txt.
- Full-corpus search with formatting LFs removed confirmed one erroneous vegetarian-menu example. Changed There is an an unparalleled vegetarian menu. to There is an unparalleled vegetarian menu. Exact comparison against HEAD confirms only the three duplicated bytes an plus its following space were removed from one body line; all other dictionary bytes and version.txt are unchanged.
- This localized text correction uses context, corpus and exact-diff checks under the risk-based policy; no new permanent test was added. Removed its summary and appendix rows from TODO13_REPEAT_AUDIT.md and updated remaining counts.
- All 132 unittest tests, smoke and reference suites passed. --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_unparalleled/LDOCE6EnEn.mdx; read-back verified all 52,745 active records. Only MDX/TXT hashes changed; resources and version 2026.11.10 are unchanged. Final diff and whitespace checks passed.
- Eudic verification remains pending user review; no reader automation, commit or push was performed.

## TODO 13: high repeated adjective (2026-11-12)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Lookup identified only r021308 high in part-233.txt. Full-corpus search confirmed one matching high-performance example.
- Removed only the duplicated apparent and its following space. Exact byte comparison and diff review confirm one body-line correction; all surrounding content, markup, resource references, manifest and version 2026.11.10 are unchanged. The separate on/on issue in high remains pending.
- Used context, corpus and exact-diff checks under the risk-based policy; no new test was added. Removed the completed context from both audit tables. Remaining unique-record totals are unchanged because high still has another pending issue.
- All 132 unittest tests, smoke and reference suites passed. Build and MDX read-back verified all 52,745 records at build/LDOCE6EnEn_v2026.11.10_high/LDOCE6EnEn.mdx. The build had already started with --update-md5 before the user asked to defer checksum acceptance; its snapshot update was reverted to the previously tracked bytes. This output is not accepted into md5.txt.
- Final diff and whitespace checks passed. Eudic verification remains user-owned; no reader automation was attempted.

## TODO 13: opportunity repeated conjunction (2026-11-12)

- Selected original baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Lookup identified only r032452 opportunity in part-343.txt. Full-corpus search with formatting LFs removed found one matching example.
- Changed knowledge sharing as as well as information technologies to knowledge sharing as well as information technologies. Exact byte comparison against HEAD confirms only one duplicated as and its following space were removed from one body line; all other dictionary bytes, manifest and version 2026.11.10 are unchanged.
- Used context, corpus and exact-diff checks under the risk-based policy; no new permanent test was added. Removed the completed context from both audit tables and updated remaining counts.
- All 132 unittest tests, smoke and reference suites passed. Normal --build produced build/LDOCE6EnEn_v2026.11.10_opportunity/LDOCE6EnEn.mdx and read-back verified all 52,745 records. The command then returned nonzero at the MD5 comparison because MDX/TXT changed. This is not an overall successful --build: checksum acceptance is intentionally deferred at the user's request. md5.txt remains byte-identical to HEAD; resources are unchanged.
- Final diff and whitespace checks passed. Eudic verification remains pending user review; no reader automation, commit or push was performed.

## TODO 13: raise and forthright batch (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). This batch removes duplicated raises in 14 raise definitions and duplicated what in 16 forthright definitions: 30 body-line edits across 28 records and 19 shards.
- Raise records: r005023 boost, r013333 double, r023084 increase (2), r023085 increased, r023086 increasing, r024419 jack, r028347 maximization, r028348 maximize, r037220 push, r037245 put, r037337 quadruple, r037709 raise, r048309 triple.
- Forthright records: r004716 blunt, r004719 bluntness, r006415 candid, r006420 candidly, r012518 direct, r017607 forthright, r017763 frank, r017773 frankness, r021750 honest (2), r032365 open, r032816 outspoken, r032817 outspokenly, r032818 outspokenness, r044909 straight, r049788 upfront.
- Lookup checked all affected keys, including the separate Open record, which is unchanged. Full-corpus searches, including a scan with formatting LFs removed, found no remaining raises raises or what what. Exact byte comparison against HEAD confirmed only the two reviewed phrase corrections; manifest, keys, IDs, order, shard boundaries, resources and version 2026.11.10 are unchanged.
- RepeatedRaiseForthrightTests checks each corrected definition under its exponent with adjacent examples, including the separate inline forthright copy in honest. The final two tests fail against HEAD with 28 subtest failures and pass against the fixed source. Pre-fix verification used HEAD bodies in memory, without changing the working source.
- Updated the queue to allow roughly 20 to 40 body changes per batch at the user's request. Removed both completed contexts from both tables; 440 listed occurrences remain in 338 records, plus the separately listed 17 occurrences outside post 93.
- All 134 unittest tests, smoke and reference suites passed. Build with --update-md5 completed successfully at build/LDOCE6EnEn_v2026.11.10_repeat_batch01/LDOCE6EnEn.mdx; read-back verified all 52,745 records. MD5 changes are limited to MDX/TXT; resource hashes are unchanged.
- Final exact-diff and whitespace checks passed. Eudic verification remains pending user review. No reader automation, commit or push was performed.

## TODO 13: expanded repeated-word batch (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Added 52 corrections in 36 records to the previously reviewed 30 corrections. Combined scope: 82 body-line changes in 64 records.
- For course details details: r000621 advance, r004975 book (2), r004987 booking, r035047 plan (2), r035069 planning, r050955 warn, r050958 warning (2).
- showed us us any affection: r000712 affection, r010686 crush, r012236 devotion, r023367 infatuation, r027121 love (2), r033649 passion, r039542 romance.
- tried not not to look at her: r003857 bend (2), r005190 bow (4), r020818 head (2), r027148 low (4), r027158 lower (3), r027163 lowered, r027184 lowness, r052594 your.
- you can can trust: r012233 devoted, r012234 devotedly, r016021 faithful (2), r016023 faithfulness (2), r027204 loyal, r027207 loyally, r033757 patriotic, r033758 patriotism, r044507 staunch, r044508 staunchly, r044509 staunchness, r044521 steadfast, r044522 steadfastly, r044523 steadfastness.
- Lookup checked all affected keys, including the separate Passion record, which is unchanged. Exact byte comparison against HEAD confirms only the six reviewed phrase corrections across the combined batch. No manifest, key, ID, ordering, shard-boundary, resource or version changes. A full-corpus scan with formatting LFs removed found no remaining copies of the four erroneous phrases. The unresolved not/not quotation in rule is unchanged.
- RepeatedLoyalBookingAffectionHeadTests checks complete corrected definitions/examples and adjacent content in every affected record. All four tests failed before editing (36 subtest failures), then passed after editing. Existing tests retain coverage of the first two groups.
- Remaining queue: 388 listed occurrences in 303 records, plus 17 separately listed occurrences outside post 93. User approved larger batches of clear corrections when review remains manageable. Existing staged changes were preserved; new changes remain unstaged.
- All 138 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 completed successfully at build/LDOCE6EnEn_v2026.11.10_repeat_batch02/LDOCE6EnEn.mdx; read-back verified all 52,745 records. Reviewed MD5 changes affect only MDX/TXT, not resources.
- Final exact-diff and whitespace checks passed. Version remains 2026.11.10. Eudic verification remains pending user review; no reader automation, commit or push was performed.

## TODO 13: completed WIP repeated-word batch (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). Completed WIP 719f825, including its final 78 corrections in 58 records. Together with the preceding 82 corrections, the WIP changes 160 body lines in 121 records across 85 shards.
- Final-batch records: r001258 although, r001784 any, r002106 arise, r002323 ask, r003642 because, r006064 but, r006752 carry, r007775 choose, r007776 choosy, r008828 come, r009427 consequent, r010862 curtain, r011139 danger, r011141 dangerous, r012037 description, r012525 direction, r015430 every, r015675 experience, r017811 free, r018033 from, r018288 fussily, r018289 fussiness, r018291 fussy, r019926 ground, r021381 high-risk, r022050 however, r025546 lack, r025931 lay, r026362 lie, r030997 nevertheless, r032365 open, r032592 origin, r033596 particular, r034346 perspective, r034503 phase, r034712 picky, r036306 preview, r036559 product, r038921 result, r039338 risk, r039910 run, r041105 see, r041154 selective, r041155 selectively, r041156 selectivity, r041968 shop, r043352 solid, r043359 solidly, r043360 solidness, r043395 some, r043518 sound, r044592 stem, r046801 territory, r050429 view, r050813 walk, r051178 way, r051566 whereas, r051583 which.
- Reproduced the WIP failure: 139 unittest tests ran with one failing origin subtest. Its text-only expectation unintentionally matched both expandable and inline collocations. Added the collocation heading and source line boundary to distinguish the expandable copy; the separate inline assertion remains. Both retain their expected count of one. No dictionary text needed further changes.
- All seven batch regression tests fail against the parent commit a6ec1c5 bodies (127 subtest failures) and pass against the current bodies. This check substituted bodies in memory and did not modify the maintained source. Logs: build/wip-regression-before.log and build/wip-regression-after.log.
- Used lookup for all affected keys. A byte comparison against a6ec1c5 confirmed exactly 160 reviewed duplicate-text deletions, with unchanged HTML tags and all other source bytes. A full-corpus scan with formatting LFs removed found no remaining copies of the exact pre-fix contexts. The manifest, keys, IDs, ordering, shard boundaries, resources and version 2026.11.10 are unchanged. Optional detailed review output: build/wip-review.json.
- Completed release note 13 with the final 14 before/after contexts and their counts, alongside the preceding six contexts. Verified the remaining queue tables total 295 deletions in 234 records and 15 substitutions in 14 records, with 38 repetition types and six substitution groups. These remaining candidates are outside this WIP.
- All 139 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_repeat_batch03_completed/LDOCE6EnEn.mdx, with all 52,745 active records verified by read-back. The accepted MD5 changes affect only MDX/TXT; resource hashes are unchanged. The build console is saved in build/wip-build-console.log.
- Final diff and whitespace checks passed. Version remains 2026.11.10. Eudic verification remains pending user review; no reader automation was performed.

## TODO 13: 98 shared grammar and definition corrections (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). This batch removes 98 duplicated words in 73 records across 64 shards, within the user's limit of 100 simple body changes per batch.
- Corrected 51 duplicated to occurrences in five grammar labels, 31 duplicated of occurrences in five definition/label contexts, and 16 duplicated that occurrences in three definitions. Release note 14 lists all 13 before/after contexts and counts.
- Affected records: r002426 assure, r003742 begin, r003990 better, r004166 bill, r005374 break, r005400 breath, r006752 carry, r006902 catalogue, r007223 chain, r008324 clothes, r008828 come, r008907 commit, r010023 cost, r010075 cough, r010167 course, r010285 cracking, r013428 down, r013963 duty, r014147 eater, r014598 embark, r014599 embarkation, r015655 expectant, r015656 expectantly, r017384 foot, r017549 fork, r017637 forward, r018661 gear, r018888 get, r019024 give, r019971 grow, r020020 guarantee, r020227 habit, r021584 hold, r022722 impatient, r022723 impatiently, r024676 job, r025170 kick, r025307 kit, r025872 launch, r026776 loaded, r026987 look, r028483 meat, r028571 meet, r032699 ought to, r032933 overload, r033739 patient, r033740 patiently, r033803 pay, r035186 pledge, r036526 proceed, r036681 promise, r037506 quit, r038654 repair, r041445 sequence, r041481 series, r041525 set, r041534 settle, r042045 should, r044415 start, r044844 stop, r044982 stream, r045044 string, r045054 strip, r045163 stump, r045356 succession, r045856 swear, r045857 swearing, r046198 take, r048587 turn, r050699 vow, r050784 wait, r051315 weight, r052155 word.
- Used lookup for all 73 keys and inspected the selected contexts with their adjacent examples. The permanent RepeatedTextBatchFourTests checks each corrected context and neighboring example in every affected copy, including multiple copies within a record. The same test failed on the pre-fix source with 88 subtest failures and passed after the edits. Logs: build/batch04-before.log and build/batch04-after.log.
- Exact byte comparisons against parent 8c3a49c confirmed only 98 intended body-line changes, with unchanged HTML tags and all other source bytes. Full-corpus scans with formatting LFs removed found no remaining selected erroneous phrases. Manifest, keys, IDs, order, shard boundaries, resources and version 2026.11.10 are unchanged. Optional review inventory: build/batch04-review.json.
- Removed the 13 completed contexts from the queue appendix and updated the three affected summary rows. Verified remaining scope: 197 deletion occurrences in 164 records, plus 15 substitutions in 14 records; 212 occurrences in 177 distinct records combined. The 17 separately listed findings remain pending.
- All 140 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_repeat_batch04/LDOCE6EnEn.mdx, with all 52,745 active records verified by read-back. The accepted MD5 changes affect only MDX/TXT; resource hashes are unchanged. Build log: build/batch04-build-console.log.
- Final exact-diff and whitespace checks passed. Eudic verification remains pending user review; no reader automation was performed.

## TODO 13: 95 repeated words in examples and definitions (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX in config/baseline.json (MD5 01f052e6ce6c8a94b47f79550bb2411a). This batch removes 95 duplicated words in 76 records across 65 shards: the (43), is (19), for (12), and (9), been (5), are (3), and in (4). Only the reviewed contexts are changed; valid repetitions elsewhere are retained.
- Affected records: r000431 action, r001216 along, r002586 attraction, r004083 big, r004475 blaze, r004559 bloc, r004805 body, r005154 bounce, r005390 breakthrough, r006615 carcass, r007183 certain, r007223 chain, r008008 city, r008681 collar, r008860 command, r008993 comparison, r009233 condominium, r009519 consult, r009522 consultation, r009948 corpse, r010823 cure, r010903 cut, r011406 debate, r011635 definite, r012143 detail, r012518 direct, r016363 federal, r016811 first class, r016812 first-class, r017480 forehead, r019493 government, r023286 industry, r023329 inevitable, r024809 joy, r025766 lariat, r026095 legal, r026503 limit, r026540 line, r027022 lord, r027640 maintenance, r029231 Mingus, Charles, r029614 module, r030141 move, r030677 nationalization, r030678 nationalize, r030999 new, r031046 newness, r032096 oil, r033223 pal, r033803 pay, r034511 phenomenon, r035047 plan, r036527 proceeding, r036995 public, r037009 public house, r037081 pull-down menu, r037554 race, r037659 rage, r038543 remains, r039232 right, r039313 riot, r040827 script, r041376 sensational, r041380 sensationally, r043618 Soviet, r044295 stalemate, r044438 state, r046342 target, r046428 tax, r046551 technological, r046552 technologically, r048767 type, r050557 visual, r051600 whip, r052184 worker, r052251 worldwide.
- Used lookup for all 76 keys and reviewed complete sentences, definitions and adjacent examples. RepeatedTextBatchFiveTests checks corrected text and neighboring content in all selected copies. It distinguishes inline and expandable copies by source line boundaries. The same test failed before the edits with 84 subtest failures; verification logs are under build/batch05-before.log and build/batch05-after.log.
- The one-time review inventory is build/batch05-review.json. Changes are limited to removing one duplicated word and its space per selected body line. Manifest, keys, IDs, ordering, shard boundaries, resources and version 2026.11.10 are unchanged.
- Removed the completed seven repetition types from both queue tables. Remaining scope is 102 deletion occurrences in 91 records, plus 15 substitutions in 14 records; combined 117 occurrences in 104 records. The 17 separately listed findings remain pending. Release note 15 records all corrected contexts and counts.
- Regression passed after editing. Final exact-diff checks confirmed precisely 95 reviewed changes against parent 64675bd, with no remaining selected pre-fix contexts in a full-corpus scan. All 141 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_repeat_batch05/LDOCE6EnEn.mdx; read-back verified all 52,745 records. Only MDX/TXT hashes changed; resource hashes and version are unchanged. Build log: build/batch05-build-console.log. Eudic verification remains pending user review; no reader automation was performed.

## TODO 13: 98 additional duplicate deletions (2026-11-13)

- Baseline remains the selected 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a). Removed 98 reviewed duplicates in 88 records across 73 shards, within the 100-change limit. Preserved unrelated wording and markup, including other legacy errors in neighboring text.
- Affected records: r000296 accident, r001246 alter, r002763 average, r002899 back, r003433 basketball, r005422 breed, r005799 bug, r005811 build, r006498 capable, r006499 capably, r007885 church, r009632 contractor, r010831 curl, r010903 cut, r011511 decline, r011513 declining, r011930 depend, r013556 draw, r014711 employee, r015468 exacting, r018218 fundamentally, r018397 galling, r019112 glimpse, r020322 half, r021308 high, r021595 holiday, r022054 howler, r023729 installation, r024557 Jeep, r024598 jersey, r024676 job, r025299 kiss, r026025 leave, r026540 line, r026567 linger, r026569 lingering, r026570 lingeringly, r026939 long, r027495 Madonna, r027666 maker, r028010 mark, r029989 most, r030921 Neruda, Pablo, r031057 newscast, r031097 New Year resolution, r031176 night, r032415 operate, r032523 orchid, r033803 pay, r035554 pond, r035715 position, r036295 prevent, r036296 preventable, r036453 private, r036691 promotion, r036772 proposition, r036774 propositional, r037211 pursue, r037675 raid, r037780 rank, r037818 rare, r038029 rebound, r038362 refusal, r038363 refuse, r038369 regain, r038433 rehabilitate, r038434 rehabilitation, r038759 reputation, r038833 resolution, r039204 ride, r039429 Robinson, Gene, r040189 sallow, r040190 sallowness, r040482 say, r041281 self-serving, r041294 sell, r043761 species, r044659 stick, r044861 store, r047673 top, r047966 tragic, r048528 tuna, r048898 UN, r049664 unspecified, r051542 wheel, r052009 withdrawal, r052104 won't, r052426 xeriscape.
- Lookup checked all 88 keys. RepeatedTextBatchSixTests verifies complete corrected contexts and adjacent content, including repeated copies within one record. It failed before editing with 93 subtest failures. Before/after logs: build/batch06-before.log and build/batch06-after.log. Optional review inventory: build/batch06-review.json.
- Updated release note 16 and removed completed contexts from both queue tables. Remaining table scope: four deletion occurrences in four records and 15 substitutions in 14 records, totaling 19 occurrences in 18 records; 17 additional findings remain separately listed. Deferred the four deletion occurrences for separate context review.
- Regression passed after editing. Exact-diff checks against c201a0f confirmed precisely 98 reviewed edits with unchanged tags and all other source bytes; a full-corpus scan found no remaining selected errors. All 142 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_repeat_batch06/LDOCE6EnEn.mdx; read-back verified all 52,745 records. Only MDX/TXT hashes changed. Build log: build/batch06-build-console.log. Version remains 2026.11.10. Eudic verification is pending user review; no reader automation was performed.

## TODO 13: remaining simple repetitions (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a). Fixed 21 body lines in 19 records across 15 shards: general/a (2), land/of land (14), used/used (3), slight (1), and holiday (1). In slight, also corrected the unambiguous spelling Thers's to There's. In holiday, removed the duplicated of; the parent commit subsequently corrected have to gave and updated its regression test, so that wording is no longer deferred.
- Records: r000870 agricultural, r000871 agriculturalist, r000872 agriculture, r001168 allotment, r002769 aviation, r009198 concrete, r009200 concretely, r016162 farm, r018127 fuel, r021595 holiday, r021707 homestead, r028026 market garden, r028027 market gardener, r032517 orchard, r035074 plantation, r037756 ranch, r042755 slight, r042886 smallholding, r044081 spread.
- Lookup checked all 19 keys. RepeatedTextBatchSevenTests failed before editing with 20 subtest failures and passed afterward, checking corrected statements and neighboring examples. Logs: build/batch07-before.log and build/batch07-after.log. Exact comparison against 6b90325 confirms only the 21 intended line changes, with unchanged markup and other bytes. A full-corpus scan found no remaining exact pre-fix contexts. Optional inventory: build/batch07-review.json.
- Removed completed deletion and additional-finding tables from the queue. The remaining implementation queue contains only 15 substitutions in 14 records; deferred and valid repetitions are preserved separately. Release note 17 lists the changes. Manifest, IDs, order, resources and version 2026.11.10 remain unchanged.
- All 143 unittest tests, smoke and reference suites passed. Fresh --build --update-md5 succeeded at build/LDOCE6EnEn_v2026.11.10_repeat_batch07/LDOCE6EnEn.mdx; read-back verified all 52,745 records. Only MDX/TXT hashes changed, with unchanged resource hashes and version. Build log: build/batch07-build-console.log. Final diff/whitespace checks passed. Eudic verification remains pending user review.

## TODO 13: six malformed constructions and queue completion (2026-11-13)

- Selected baseline remains the 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a). Corrected 15 body lines in 14 records across 11 shards. These six contexts require substituting the intended conjunction, article, pronoun, preposition or noun; merely deleting a repeated word leaves defective grammar or changes the idiom. Complete sentences and neighboring examples were reviewed. Release note 18 lists each correction and count.
- Records: r002236 articulated, r008723 collision, r020920 heart, r023840 intensive, r023842 intensively, r024362 it, r027053 lorry, r030314 multi-storey, r036723 propaganda, r036724 propagandist, r036725 propagandize, r036769 propose, r038833 resolution, r046090 t.
- Lookup checked every affected key. RepeatedTextBatchEightTests failed before editing with 14 subtest failures and passed afterward. Logs: build/batch08-before.log and build/batch08-after.log. Exact comparisons against b2883d3 confirm precisely 15 intended line edits, unchanged tags and all other body bytes. A full-corpus scan found no remaining exact pre-fix contexts. Correct uses such as began an advertising campaign are unchanged. Optional inventory: build/batch08-review.json.
- Completed the reviewed implementation queue and replaced TODO13_REPEAT_AUDIT.md with REPEATED_TEXT_REVIEW.md, retaining 10 unresolved source-evidence deferrals, valid repetitions and historical unmatched strings. Updated README.md with the permanent review link. Source searches did not establish reliable corrections for the deferred quotations; official signet/descendant/soppy pages returned HTTP 502. No deferred body was guessed or normalized.
- Completed verification on 2026-11-14: all 144 unittest tests, smoke and reference suites passed. Normal --build succeeded at build/LDOCE6EnEn_v2026.11.10_wip_completed_20261114/LDOCE6EnEn.mdx; read-back verified all 52,745 records and all output hashes matched the tracked md5.txt without updating it. Build log: build/wip-completed-20261114.log. The current parent regression was reconfirmed with 14 expected subtest failures in build/wip-completed-20261114-before.log. Final diff and whitespace checks passed. Manifest, keys, IDs, order, resources and version 2026.11.10 are unchanged. Eudic verification remains pending user review.

## Content test performance (2026-11-14)

- Shared a validated manifest index and cached queried bodies across read-only content tests. Parsed shard caching is limited to 16 shards. Caches live only in the test process; production lookup, merge, pack, read-back and mutation tests are unchanged. run.py now prints elapsed time and exit status for each test suite.
- Added two focused regression tests covering shared reads, duplicate keys within/across shards, case-insensitive matching, BOM, spaces/entities, independent returned lists, absent keys, and fresh fixtures observing edited files. The shared-read test failed against the old helper (four manifest reads instead of one) and passed after the change. Log: build/test-content-source-before.log.
- Same-machine python -m unittest discover -s tests -v: before, 144 tests passed in 274.137 s; after, all original tests plus two new tests passed in 36.023 s (about 7.6x faster, 87% less unittest time). Logs: build/test-speed-before.log and build/test-speed-after.log. These are single-run measurements, not a claim about total build speed or other machines.
- Normal --build passed at build/test-speed-20261114/LDOCE6EnEn.mdx. Build subprocess timings: unittest 39.760 s (146 tests), smoke 16.723 s, reference 16.040 s. Read-back verified all 52,745 records; every output MD5 matched tracked md5.txt without updating it. Log: build/test-speed-build.log.
- Selected baseline remains the 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a. No dictionary records, manifest, resources, version.txt or md5.txt changed. Split/merge/pack logic was not modified; the separate full-corpus migration runner was not rerun. Eudic verification remains pending user review. No reader automation or Git commit was performed.

## LLA TTS spelling and possessives (2026-11-19)

- Selected baseline: 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a.
- Fixed five reviewed error types in 41 records across 36 shards (47 occurrences), plus six examples in dictionary/lla/extracted_lla.txt. Changes: childrens' to children's, anyone elses to anyone else's, protest agains to protest against, motorcross to motocross, and gunmens' to gunmen's. The retail example uses the same corrected children's possessive.
- Changed record IDs: r009257, r009701, r011682, r011834, r013560, r014138, r015774, r018606, r019714, r019734, r020284, r022597, r025702, r026225, r027007, r028571, r028573, r029890, r030143, r031642, r033120, r033208, r033848, r033858, r034719, r035700, r035755, r036839, r038496, r038498, r038725, r038933, r039037, r039038, r042541, r045149, r045502, r047468, r049755, r050200, r050214.
- tests/test_lla_tts_spelling.py checks every affected LLA copy under its intended topic/phrase, neighboring examples, the maintained export, and related dictionary examples. The same three tests failed before the fix (47 failures) and passed after it. Logs: build/lla-tts-review/test-before.log and build/lla-tts-review/build.log.
- Exact byte comparison against HEAD, accounting for Git's LLA CRLF checkout, verified only the five substitutions in all 37 dictionary files. The original LLA bytes were verified against the prior audit SHA-256. No old forms remain in the shards. Manifest, keys, IDs, ordering, shard boundaries, version.txt and md5.txt are unchanged. Final git diff --check passed.
- All 192 unittest tests, smoke and reference suites passed. Fresh build output: build/lla-tts-five-fixes-20261119/LDOCE6EnEn.mdx. MDX read-back verified all 52,745 records. The build exited 1 only at the final MD5 check: MDX and TXT differ from the existing snapshot. Per user instruction, md5.txt was not updated; hash acceptance remains with the user.
- Re-extracted LLA from this build's merged TXT into build/lla-tts-review/regenerated_lla.txt; it is byte-for-byte identical to dictionary/lla/extracted_lla.txt (4,953 sections). No extraction, split, merge or packaging logic changed.
- Eudic and TTS listening checks remain pending user review. This change does not resolve the separately reported quotation issues or establish that all LLA content is bug free.

## LLA quotation boundaries, three batches (2026-11-20)

- Selected baseline remains the 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a. Fixed 60 reviewed LLA fields and 568 source occurrences in 404 records across 237 shards. Exact record IDs, keys, shards and batch membership are listed in LLA_QUOTATION_RECORDS.txt.
- Batch 1: 27 mismatched-quote sentences, 273 source occurrences in 133 shards. Batch 2: 26 further mismatched-quote sentences/definitions, 228 occurrences in 106 shards. Batch 3: seven dialogue boundary errors, 67 occurrences in 38 shards. Shard sets overlap. Each batch has a separate review diff at build/lla-tts-review/quotes-batchN.patch.
- tests/test_lla_quotations.py contains literal reviewed full-text expectations, checks all affected source keys and the intended topic/phrase in the export, and preserves inch notation and apostrophes. Cumulative tests failed before each batch (257, 226 and 63 subtest failures respectively), then passed after each fix. Logs: build/lla-tts-review/quotes-batchN-before.log and quotes-batchN-after.log.
- Each batch passed all 195 unittest tests plus smoke and reference suites. Each fresh MDX read-back verified all 52,745 records. Output directories: build/lla-quotes-batch1-20261119/, build/lla-quotes-batch2-20261119/, and build/lla-quotes-batch3-20261120/. Each contains LDOCE6EnEn.mdx and LDOCE6EnEn.txt. Each build exited 1 solely at the final MD5 snapshot comparison, with MDX/TXT changed and no missing/extra files. Per the user's instruction, md5.txt remains unchanged. Logs: build/lla-tts-review/quotes-batchN-build.log.
- Each batch preserved all HTML tags and every non-quote byte. Final line-by-line Git comparison verified that each changed line was a reviewed sentence with exactly its approved quote changes. Manifest, keys, IDs, ordering, shard boundaries, resources and version.txt remain unchanged. git diff --check passed.
- Re-extracting LLA from the final merged TXT produced build/lla-tts-review/quotes-regenerated_lla.txt, byte-for-byte identical to dictionary/lla/extracted_lla.txt (4,953 sections). Rescanning every field for odd double-quote counts leaves only the valid 14-inch notation at line 4788. This scan is not a proof that all possible quote errors or semantic defects are absent.
- Eudic rendering and TTS listening checks remain pending user review. No reader automation was performed. No extraction, split, merge or packaging code was changed.

## LLA PU-05 through PU-10 (2026-11-20)

- Baseline remains the selected 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a). Fixed six exported examples: the missing period after "the killing was an accident", and spaces before periods after Mozart, earlier, in film, intact and in pencil. Synchronized 46 source lines in 39 records across 29 shards; lookup checked all affected keys.
- Records: r000296 accident, r000297 accidental, r000299 accidentally, r000766 after, r000863 agree, r000867 agreement, r009099 compromise, r009169 concession, r009204 concur, r018033 from, r020362 halfway, r020488 handwriting, r022898 in, r022915 inadvertence, r022916 inadvertent, r022917 inadvertently, r028571 meet, r029455 mistake, r029456 mistaken, r029458 mistakenly, r031549 note, r031604 now, r032438 opinion, r033670 past, r036415 print, r037245 put, r040794 scrawl, r041721 share, r044415 start, r045286 subscribe, r046198 take, r046938 then, r046964 thereafter, r049386 unintentional, r049387 unintentionally, r050429 view, r052019 within, r052354 write, r052364 writing.
- tests/test_lla_punctuation.py checks full sentences in source copies and complete export fields. Both tests failed before editing (45 subtest failures), then passed. Logs and scope inventory: build/lla-punctuation-20261120/.
- All 200 unittest tests, smoke and reference suites passed. Fresh output: build/lla-punctuation-20261120/output/LDOCE6EnEn.mdx. Read-back verified all 52,745 records. Build exited 1 only at the final MD5 comparison (changed MDX/TXT); md5.txt was left unchanged per user instruction.
- Re-extracted all 4,953 LLA topics. Text matches the maintained export after universal-newline reading; generated CRLF versus maintained LF prevents byte equality. Exact source diff verified only the 46 intended punctuation changes, preserving tags, other text and line endings. Manifest, keys, IDs, order, shard boundaries, resources and version.txt are unchanged. git diff --check passed.
- Updated release note 17 and removed PU-05 through PU-10 from Won't Fix. Eudic and TTS listening checks remain pending user review; no reader automation was performed.

## Punctuation spacing, batch 1 (2026-11-20)

- Selected baseline remains the 2024.02.02 MDX (MD5 01f052e6ce6c8a94b47f79550bb2411a). Removed a single space before the final period in five reviewed sentences ending in send it in, incessant questions, cloth together, sense of direction, and dining and dancing. Synchronized 46 source lines in 31 shards and five LLA fields. Lookup checked all affected keys.
- Records: r001426 ample, r001431 amply, r002545 attach, r006030 businesslike, r006498 capable, r006499 capably, r009482 constant, r009605 continual, r009606 continually, r009610 continue, r010903 cut, r014313 effective, r014315 effectiveness, r014326 efficiency, r014327 efficient, r014328 efficiently, r014801 endless, r014802 endlessly, r014908 enough, r016213 fasten, r016912 fix, r020239 hack, r022985 incessant, r022986 incessantly, r029890 more, r030530 nagging, r030534 nail, r030993 never-ending, r034277 perpetual, r034278 perpetually, r034308 persistent, r034309 persistently, r034830 pin, r035196 plenty, r036563 productive, r036564 productively, r039910 run, r041881 ship, r042674 slash, r042790 slit, r043067 snip, r044225 stab, r049235 unending, r049589 unrelenting.
- tests/test_punctuation_space_batch01.py checks complete sentences and all source copies. Both tests failed before editing (49 subtest failures), then passed. Review inventory and logs: build/punctuation-space-batch01/.
- All 202 unittest tests, smoke and reference suites passed. Build output: build/punctuation-space-batch01/output/LDOCE6EnEn.mdx. Read-back verified all 52,745 records. Build exited 1 only at the final MD5 comparison (MDX/TXT changed); md5.txt remains unchanged per user instruction.
- Re-extracted 4,953 LLA topics match the maintained export with universal-newline reading (generated CRLF, maintained LF). Exact diff confirms only 46 source spaces and five export spaces removed. Tags, other text, source line endings, manifest, keys, IDs, ordering, shard boundaries, resources and version are preserved. git diff --check passed.
- Removed completed README TODO items and TODO 14/16; preserved the unresolved crumble report in the audio backlog. Hegira calendar remains in Won't Fix 5. Item 21 now records the authorized batch workflow. Reader/TTS checks remain pending user review. Stop after this batch's commit for review.

## Punctuation spacing, batch 2 (2026-11-20)

- Baseline remains the selected 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a. Removed the space before the final period in five sentences ending in from beginning to end, bumped into the door, word perfect, we're prepared, and treatment of Aids. Synchronized 49 source lines across 34 shards and five LLA fields. Lookup checked every affected key.
- Records: r000621 advance, r001448 amusing, r001449 amusingly, r003194 bang, r003411 bash, r003412 -basher, r005252 brace, r005888 bump, r008714 collide, r008828 come, r008853 comical, r008854 comically, r010276 crack, r010328 crash, r018239 funny, r018661 gear, r019213 go, r020881 headway, r020920 heart, r021418 hilarious, r021419 hilariously, r021502 hit, r021820 hoot, r022163 humorous, r022164 humorously, r025401 knock, r025416 know, r025859 laugh, r026435 light-hearted, r026436 light-heartedly, r026437 light-heartedness, r030141 move, r033698 pat, r036145 prepare, r036146 prepared, r036631 progress, r036935 psych, r037948 ready, r044553 steel, r045036 strike, r052031 wittily, r052032 wittiness, r052033 witty, r052163 word-perfect, r052173 work.
- Extended tests/test_punctuation_space_batch01.py with complete sentence expectations and affected source keys. Both tests failed before this fix (50 subtest failures), then passed. Logs and scope inventory: build/punctuation-space-batch02/.
- All 202 unittest tests, smoke and reference suites passed. Fresh output: build/punctuation-space-batch02/output/LDOCE6EnEn.mdx. Read-back verified all 52,745 records. Build exited 1 only at the final MD5 comparison (MDX/TXT changed); md5.txt remains unchanged per user instruction.
- All 4,953 regenerated LLA topics match after universal-newline reading (generated CRLF, maintained LF). Exact source diff verifies only 49 space deletions, with unchanged tags, neighboring text and line endings. Manifest, keys, IDs, order, boundaries, resources and version remain unchanged. git diff --check passed. Reader/TTS checks remain pending user review; stop after this commit.

## Punctuation spacing, batch 5 (2026-11-20)

- Fixed four reviewed LLA fields and 29 source lines in 19 shards. Lookup checked all affected keys. Scope and before/after logs: build/punctuation-space-batch05/.
- Existing punctuation regression tests failed before editing (28 subtest failures), then both passed. Exact diff verifies only the intended spaces removed; tags, other text and line endings are unchanged. git diff --check passed.
- The 22 previously selected LLA fields are now corrected. This does not establish completion of all corpus punctuation-spacing issues. Build, MDX read-back and reader checks are left to the user as explicitly requested; MD5 and version are unchanged.

## Punctuation spacing, batch 6 (2026-11-20)

- Removed comma-preceding spaces in four reviewed definitions (in the right ballpark, say yes, be carried, by mistake), synchronizing 28 source lines in 21 shards and four LLA fields. All affected keys checked with lookup; scope inventory: build/punctuation-space-batch06/scope.json.
- Reused punctuation regression tests: 31 subtest failures before editing, both tests pass afterward. Simplified the existing old-text exclusion assertion for both periods and commas. Exact diff preserves tags, other text and line endings; git diff --check passed.
- Build/read-back and reader verification remain with the user per explicit instruction. MD5, version and manifest unchanged.

## Remaining word-before-comma spaces (2026-11-20)

- User authorized one commit for the remaining comma-spacing batch. Removed 13,316 ASCII spaces on 13,061 source lines across 562 shards and 4,239 exact keys; synchronized 1,673 spaces in 1,639 LLA fields. The selected 2024.02.02 MDX baseline is unchanged. Lookup checked all affected keys, including duplicate results. Scope, record inventory and byte hashes: build/comma-spacing/.
- Changed visible word-following spaces before commas only; skipped script/style/comment lines. Reviewed definition, example, usage-label and display-heading contexts. Kept all HTML tags/attributes, entities, other spaces, line endings, keys, IDs, ordering and boundaries. Exact Git removed-line inventory matches the reviewed scope, every rewritten file matches its expected bytes, and export bytes match the specified transformation. git diff --check passed.
- New representative regression tests cover complete contexts and all their repeated copies plus export fields: 85 subtest failures before editing, then pass. Twelve related tests passed. Full unittest initially exposed one old expected comma space in LlaYourNewsTests (seven subtest failures); changed only that expected space while retaining every assertion. Final full run: all 204 tests passed. Logs: build/comma-spacing/before.log, after.log, all-tests.log and all-tests-final.log.
- MD5, version and manifest unchanged. No build, read-back or reader automation performed; packaging and reader verification remain with the user per explicit instruction. Other punctuation and unmatched spacing patterns are not claimed complete.

## LLA paired quote omissions, part-102 spend, and corpus quotation/encoding/possessive fixes (2026-11-20)

- Fixed 6 LLA sentences with paired "X' mismatches across 54 entries and synchronized extracted_lla.txt (6 fields).
- Corrected spend to spent in part-102.txt:7031 to align with other copies.
- Corrected corpus example errors outside LLA: 3 single "X' mismatches, 9 missing open quotes, 26 LaTeX `` quotes, 2 German/Swedish encoding errors (Dörrie, Björn Borg), and 11 possessive/contraction errors (women's, men's, children's ward, its modern, who's, didn't).
- Reused and extended tests/test_lla_quotations.py for the 6 LLA sentences; added CorpusPunctuationTypoTests to tests/test_dictionary_content.py covering all new fixes. All 210 unit tests, smoke tests and reference tests passed.
- Built fresh output at build/fix-quotes/LDOCE6EnEn.mdx, verified 52,745 records on read-back, and updated md5.txt. Reader verification remains pending user review.

## Period spacing fixes (2026-11-21)

- Fixed 11 'word .' (space-before-period) patterns in definitions and examples: in fact, back of his head, by telephone, other liquids, messy divorce, world development, protective headgear, perfectly possible, this scene was cut, "RoboCop", conductor (Maxwell Davies biography HTML span).
- Applied 72 replacements across 37 shards and 4 replacements in dictionary/lla/extracted_lla.txt (76 total). Post-fix grep confirms all old strings absent; new strings present in every expected location.
- Added tests/test_punctuation_space_batch02.py with 4 tests (old absent / new present, shards and LLA). All 4 tests pass. Full suite: 214 tests OK.
- Built fresh output at build/fix-dotspace/LDOCE6EnEn.mdx, updated md5.txt with --update-md5. Reader verification remains pending user review.

## Semicolon, exclamation and question spacing (2026-11-21)

- Removed 68 reviewed source spaces (18 before semicolons, 13 before exclamation marks, 37 before question marks) across 43 shards; synchronized five LLA fields. Current counts supersede the historical estimates. Lookup checked all affected keys. Scope and preserved exceptions: build/punctuation-three-20261121/.
- Preserved literal-symbol definitions, the are pronunciation separator and the uncertain doesn't ;like sentence. Exact diff verifies only approved ASCII spaces removed, with unchanged tags, other text and line endings. Manifest, IDs, keys, ordering, version and MD5 remain unchanged. git diff --check passed.
- Restored the user-renamed WIP test to tests/test_other_punctuation_spacing.py for discovery. Both regression tests failed before the fix (63 subtest failures). Final full unittest run: 216 tests passed. Logs: before.log and after.log in the scope directory.
- No packaging or reader automation performed; build/read-back and reader checks remain with the user as requested.

## LLA audit, batch 1 (2026-11-21)

- Selected baseline remains the 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a.
- Fixed nine missing spaces after punctuation and the malformed something something adjective pattern, restored to something adjective to match adjacent adjective thing and LLA corpus style.
- Synchronized 56 source occurrences in 48 records across 39 shards and 10 maintained export fields. Lookup checked every affected key. Manifest, keys, record IDs, ordering, shard boundaries, resources and version.txt are unchanged.
- Record IDs: r002211, r002232, r002239, r004451, r004751, r005061, r005069, r008911, r009610, r010454, r011209, r012847, r013556, r015985, r015989, r017242, r019956, r024376, r025036, r026025, r027238, r027960, r031559, r031599, r031607, r031793, r031986, r033324, r034300, r034301, r036222, r040568, r043329, r043406, r044603, r044659, r046499, r047020, r047891, r049072, r049410, r049476, r049477, r050028, r050030, r050813, r052199, r052369.
- tests/test_lla_spacing_and_pattern.py: three tests failed before the fix (67 subtest failures), then passed. Coverage includes the complete reviewed fields, every affected source key and the two examples belonging to something adjective.
- All 219 unittest tests, smoke and reference suites passed. Fresh build: build/lla-audit-20261121/output/LDOCE6EnEn.mdx. All 52,745 records passed MDX read-back; --update-md5 accepted the reviewed MDX/TXT hashes. Log: build/lla-audit-20261121/build.log.
- Full export scan covered 4,953 sections and 124,608 tagged fields. No empty/unknown fields or numbering defects were found. All sections match current source extraction; no differing repeated section content was found. These checks do not establish semantic correctness of every sentence.
- Exact first-batch index content is checked against HEAD plus only the ten reviewed substitutions; second-batch changes remain outside this commit. Reader rendering and TTS listening remain pending user review.
- git diff --cached --check reports three pre-existing trailing spaces on changed example lines (part-292.txt and part-531.txt); exact comparison confirms those spaces are preserved from HEAD as required, not introduced by this fix.

## LLA audit, batch 2 (2026-11-21)

- Selected baseline remains the 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a.
- Fixed 14 malformed sentence endings (11 trailing commas to period, 1 trailing slash to period, 2 missing question marks) and 1 historical chronology error (Ramses II 13,000 BC to the 13th century BC, verified with UCL Petrie Museum chronology).
- Synchronized 104 source occurrences in 92 records across 66 shards and 15 maintained export fields. Lookup checked every affected key. Manifest, keys, record IDs, ordering, shard boundaries, resources and version.txt are unchanged.
- Record IDs: r001304, r001305, r002172, r005374, r005407, r006919, r007345, r008674, r008701, r008828, r009365, r011568, r012033, r012502, r012503, r012504, r014067, r014605, r015178, r015179, r016624, r017811, r017848, r019213, r019971, r020723, r020726, r020818, r020857, r020910, r021499, r022457, r022458, r022943, r022944, r022945, r023084, r023085, r023086, r024746, r024750, r025245, r025958, r025962, r025965, r026324, r026987, r027148, r027184, r027271, r027774, r030101, r032971, r033608, r033670, r033783, r033803, r033933, r034172, r034405, r036215, r036364, r037412, r038133, r038467, r038468, r038666, r038679, r038711, r038836, r038837, r038866, r039172, r039336, r039882, r039910, r040482, r041105, r042046, r042121, r042126, r042127, r042197, r042881, r042891, r045660, r047020, r047549, r050546, r050628, r052007, r052369.
- tests/test_lla_sentence_endings.py: regression tests cover all 15 reviewed cases across source copies and export fields.
- All 221 unittest tests, smoke and reference suites passed. Fresh build: build/lla-endings-20261121/output/LDOCE6EnEn.mdx. All 52,745 records passed MDX read-back; --update-md5 accepted the reviewed MDX/TXT hashes.
- Reader rendering and TTS listening remain pending user review.

## LLA and corpus review batch (2026-11-21)

- Selected baseline remains the 2024.02.02 MDX, MD5 01f052e6ce6c8a94b47f79550bb2411a.
- Fixed 5 reviewed defect categories across 100 source occurrences in 93 records and 80 shards (plus 1 LLA export field):
  1. Spurious semicolon in possessive example ("doesn't ;like" -> "doesn't like", 3 occurrences in part-378).
  2. Duplicated headword pattern in LLA ("strike somebody as strike adjective" -> "strike somebody as adjective", 9 occurrences across 8 shards and extracted_lla.txt).
  3. Double period in accident example ("accident.." -> "accident.", 5 occurrences across part-003 and part-248).
  4. Spaces before punctuation following date tags in encyclopedic entries ("(date) </span>[,.;]" -> "(date)</span>[,.;]", 82 occurrences: 62 comma, 18 period, 2 semicolon across 69 shards).
  5. Missing apostrophe in children's play area ("childrens play area" -> "children's play area", 1 occurrence in part-501).
- Note on previously resolved items: comma-space fixes (bug 4) were verified and included in batch 1 (a5542b4); "Bye love ! Take care." (bug 6) and "write eg;" (bug 7) were verified and included in 5de413f. The "write eg;" form without period is linguistically correct British English style contrasting with American "e.g.".
- Synchronized 93 records across 80 shards. Lookup checked every affected key. Manifest, keys, record IDs, ordering, shard boundaries, resources and version.txt are unchanged.
- Record IDs: r000299, r001069, r001899, r003818, r006016, r009816, r010000, r010564, r012243, r012491, r013840, r014504, r014546, r014940, r016449, r017314, r017760, r017771, r018939, r018965, r019865, r020176, r020374, r020515, r021037, r022448, r022603, r022915, r022916, r022917, r024733, r024737, r024782, r025225, r025885, r025988, r026272, r027061, r027369, r028126, r028153, r028223, r028745, r028808, r029163, r029200, r029856, r029881, r029891, r030157, r030631, r030884, r031270, r031492, r031493, r031911, r032445, r033035, r033095, r033834, r034470, r035478, r035729, r035730, r035731, r035890, r036612, r037078, r037791, r037868, r037956, r038746, r039452, r039961, r040037, r040144, r040662, r041141, r041299, r043472, r044091, r044904, r045036, r046619, r047023, r047096, r047763, r048641, r050983, r051836, r051845, r052170, r052340.
- tests/test_batch_fixes_20261121.py: regression tests cover all 5 edited defect categories across source copies and export fields.
- All 222 unittest tests, smoke and reference suites passed. Fresh build: build/batch-fixes-20261121/output/LDOCE6EnEn.mdx. All 52,745 records passed MDX read-back; --update-md5 accepted the reviewed MDX/TXT hashes.
- Reader rendering and TTS listening remain pending user review.

## 2026-11-21 Corpus Double Punctuation Errata (Double Commas and Double Periods)
- Scope: Corrected 73 occurrences of double commas (`,,` -> `,`, and trailing `,,.` -> `.`) and 403 occurrences of double periods (`..</li>` -> `.</li>`, `..</span>` -> `.</span>`, and intra-example sentence breaks `.. ` -> `. `) across 253 entry shards.
- Pronunciation transcriptions and ellipses (`...`) were strictly preserved.
- tests/test_double_punctuation_errata.py: regression tests verify absence of `,,` and tag-trailing `..` across all 564 entry shards, and test representative contexts.

## LLA deep review and embedded-gloss punctuation (2026-11-21)

- Selected baseline remains the 2024.02.02 MDX, MD5 `01f052e6ce6c8a94b47f79550bb2411a`.
- Fixed seven reviewed LLA fields: four proper-name spellings, plural agreement in the definition of form, and two terminal punctuation spaces after embedded glosses. Synchronized 56 source occurrences in 47 records across 37 shards. Details, references, and unresolved candidates: [LLA_REVIEW_20261121.md](LLA_REVIEW_20261121.md).
- Used lookup for all affected keys, including duplicate results. Record IDs: r002899, r003548, r003970, r004322, r005474, r009493, r012339, r015415, r015829, r017239, r017557, r018424, r018425, r018426, r018428, r018434, r019493, r024922, r026691, r026939, r027059, r027661, r028243, r029702, r032456, r032461, r032462, r035117, r035423, r038443, r038711, r039054, r041004, r041927, r045746, r045747, r045748, r046802, r047324, r047774, r047775, r048798, r048799, r050368, r051178, r051588, r051863.
- `tests/test_lla_deep_review.py` failed before the first fixes (43 subtest failures) and passed afterward. `tests/test_lla_gloss_punctuation.py` failed before the punctuation fixes (14 subtest failures) and passed afterward. All four focused tests passed on final source.
- Final build passed 234 unit tests, smoke and reference suites, and MDX read-back of all 52,745 active records. Output: `build/lla-deep-review-final-20261121/LDOCE6EnEn.mdx`. `--update-md5` accepted only the reviewed MDX/TXT hash changes; resource hashes are unchanged. MDX MD5: `8a0500193f26cc2dcca285e975287ce8`. Full log: `build/lla-review-new/build-final.log`.
- Compared all 32,623 source section occurrences: 4,953 unique sections, no differing repeated copies, and no missing/extra export sections. Independently re-extracted the final merged TXT; all 4,953 sections match the maintained export in order after universal-newline reading. Structural audit reports no empty fields, sequence errors, residual HTML/entities, or unbalanced parentheses.
- Exact byte checks and final diff review confirm only the intended dictionary replacements. All other export fields, field tags, topic order, source whitespace, tags, attributes, manifest, keys, IDs, shard boundaries, resources, and version.txt are unchanged. `git diff --check` passed. The misspelled historical key `Ceaucescu, Nicolae` is preserved under the fixed-key contract.
- Remaining uncertainty includes the empty `not know` block and unverified proper names listed in the review. This does not certify semantic correctness of every field or absence of all bugs. Eudic rendering and TTS listening remain pending user review. No commit or push performed.

## LLA full placeholder forms (2026-11-21)

- Expanded 80 sb and 12 sth tokens across 86 maintained export fields, preserving possessives and slash alternatives. Synchronized 647 source tokens (547 sb, 100 sth) across 381 records in 213 shards, restricted to LLA text nodes. Updated the single affected phrase in lla_plus_headings.txt so extraction retains its book order.
- Used lookup for every affected key, including duplicate results. Record IDs, keys, shards and counts are recorded in build/lla-abbreviations/scope.json. Manifest, dictionary keys, record IDs/order, source formatting, HTML attributes, non-LLA content, resources, version.txt and md5.txt are unchanged.
- Added tests/test_lla_abbreviations.py covering all 86 expanded fields, affected source copies, absence of abbreviated placeholders, and the full phrase ordering key. Updated the existing SP-04 regression expectation in tests/test_dictionary_content.py from of sb to of somebody.
- Exact diff review covered 688 changed dictionary lines and confirmed only the placeholder expansions. Existing trailing whitespace on 69 changed lines was preserved byte-for-byte; git diff --check reports these inherited spaces, which the body-preservation contract forbids trimming.
- Per explicit user instruction, no regression tests, fail-before/pass-after runs, build, or MDX read-back were executed for this change. Tests are added but unverified. MD5 acceptance is left to the user; reader/TTS verification is pending user review.

## LLA backticks, hyphen spaces, parenthesis spaces, and pronoun correction (2026-11-21)

- Fixed 22 reviewed LLA items across 96 shards (170 source replacements) and 21 lines (22 replacements) in extracted_lla.txt:
  - 3 LaTeX backtick opening quotes: `a product...`, She's `Mrs' now, and `I hear...
  - 17 hyphen-spacing and score-spacing OCR line-wrap errors: 2- 0 defeat -> 2-0 defeat, 12 -2. -> 12-2., sixteen-year- old -> sixteen-year-old, rock- hard -> rock-hard, dimly- lit -> dimly-lit, drought- stricken -> drought-stricken, smashed- up -> smashed-up, pick-up, brightly-coloured, self-defeating, fair-minded, anti-nuclear, well-informed, second-in-command, old-fashioned, first-hand, and full-flavoured.
  - 1 parenthesis spacing issue: the man ( fiancé ) or woman ( fiancée ) -> the man (fiancé) or woman (fiancée).
  - 1 possessive pronoun error: Hobson's novel ... since it's release -> since its release.
- Added tests/test_lla_bugfixes_20261121.py confirming fail-before (3 failures) and pass-after (3 passing tests).
- All 12 LLA tests pass. Manifest, dictionary keys, record IDs/order, source formatting, HTML attributes, and resources are unchanged.

## TODO 6: spelling-variant lookup paths (2026-11-23)

- Implemented 1,069 spelling-variant lookup paths under `dictionary/entries-links/spelling_variant_links.txt` using standard MDX `@@@LINK=target` redirect syntax.
- Preserved the fixed-manifest contract: 565 base shards (`part-001.txt` through `part-565.txt`), `dictionary/manifest.json`, and `config/baseline.json` remain completely unmodified.
- Target accuracy: verified `theater` -> `theatre`, `judgement` -> `judgment`, `judgemental` -> `judgmental`, `breathalyse` -> `breathalyze`, `psychoanalyse` -> `psychoanalyze`, `blank check` -> `blank cheque`, `cell phone` -> `cellphone`, `labor camp` -> `labour camp`, `façade` -> `facade`, `résumé` -> `resume`.
- Confirmed `judgmentally` / `judgementally` do not exist in the source corpus and are not synthesized.
- Updated `tools/build_dictionary.py` to append files from `dictionary/entries-links/*.txt` to the merged stream prior to MDX packing.
- Added focused regression suite `tests/test_variants.py`: verifies all 1,069 targets exist in `manifest.json`, zero variant keys collide with manifest keys, no circular redirects or chains exist, and build append integration succeeds.
- Full build verified read-back of all 53,814 records (52,745 active base records + 1,069 variant links). Output: `build/LDOCE6EnEn_v2026.11.21_variants/LDOCE6EnEn.mdx`. `--update-md5` accepted new MDX and TXT hashes; all resource hashes and version date (2026.11.21) remain unchanged. Eudic verification remains pending user review.

## Features 2-6: jump-card & link-redirect indexes + sense-def enrichment (2026-11-26)

- Added standalone jump cards under `dictionary/entries-jumps/` and `@@@LINK=` redirects under `dictionary/entries-links/` for Phrasal Verbs, Lexical Units, Collocations, Preposition Collocations, and Propforms without modifying any base shard (`part-001.txt`..`part-565.txt`), `dictionary/manifest.json`, or `config/baseline.json`.
- Updated `tools/build_dictionary.py` (`_merge_jump_files`) to merge jump cards sharing a `casefold()` key across `entries-jumps/*.txt` and copy `features.txt` alongside `release_notes.txt`.
- Updated `dictionary/resources/LDOCE6EnEn.css` with `.phrvbref`, `.refline`, and `.phrvbref .propform,.phrvbref .propformprep{display:inline}` so `.propform` and `.propformprep` stay inline inside jump cards.
- Updated `tools/generate_collocations.py` (`_extract_enclosing_def`) to fall back to the direct `<span class="def">` of the enclosing `subsense`, `sense`, or `phrvbentry` (stopping at box boundaries) when no trailing `gloss`/`def` follows the span (`collocations.txt`: 6,667/6,667 reflines; `prep_collocations.txt`: 7,570/7,572; `propforms.txt`: 5,825/5,828).
- Regression suites: `tests/test_variants.py`, `tests/test_phrasal_verbs.py`, `tests/test_lexical_units.py`, `tests/test_collocations.py`, `tests/test_prep_collocations.py`, `tests/test_propforms.py`.

## Features 2-6: slash alias repair (2026-11-27)

- Inventoried 13,141 slash-bearing references, including 357 phrasal-verb object-only slash occurrences removed by existing normalization. Audited the remaining 12,784 references; corrected alias expansion for 1,206 references through 1,198 explicit grouping rules. See `SLASH_ALIAS_REVIEW.md`. (Note 2026-11-27: the numbered `build/slash-review-20261127/changes.txt` cited here was written to the untracked `build/` directory and is not preserved in the repo; the surviving tracked evidence is `tools/slash_expansions.tsv`, `tools/repair_slash_aliases.py`, and `features.txt` appendices.)
- Removed 1,900 erroneous redirects, added 1,783 aliases, moved 29 misassigned reference lines back to independent cards, and copied 125 existing reference lines to matching cards without redirect collisions. The one-time scope check preserves every original reference line and its multiplicity, with only the recorded copies added. All 32,698 redirects resolve without cycles or conflicts. A second repair preview produces zero file changes.
- Used lookup for all 834 affected host keys. (Note 2026-11-27: the `build/slash-review-20261127/lookup-records.json` cited here was written to the untracked `build/` directory and is not preserved in the repo.) No base record body or ID changed. The 565 original shards, manifest, baseline config, resources and version.txt remain unchanged. Selected original MDX remains the 20240202 baseline, MD5 `01f052e6ce6c8a94b47f79550bb2411a`.
- Confirmed the focused slash tests fail on the original generator/content and pass after repair. The added ownership and existing-card merge checks also fail before source edits and pass afterward. Updated the old `coax out from` expectation to the source's `coax from` branch, and preserved assertions for the five original merged cards while allowing valid additional merges. All 16 focused phrasal/slash tests pass.
- Final build ran `python -m unittest discover -s tests -v`: all 316 tests pass. Smoke and reference suites pass. `python run.py --build --update-md5 --output build/slash-fix-20261127/LDOCE6EnEn.mdx` passed full read-back of 119,778 records, including duplicates. (Note 2026-11-27: the `build/slash-review-20261127/build.log` cited here was written to the untracked `build/` directory and is not preserved in the repo.) MDX MD5: `3d3b43eaaf2e89982b37d8f747d20a8a`.
- Reviewed final source/tool/documentation diffs and passed `git diff --check`. Root md5.txt changes only the MDX/TXT hashes; all resource hashes are unchanged. No commit, push or version bump. Reader checks remain pending user review, especially `bias against`, `answer a call`, `cast about for`, and the independent `away from` card. Automated checks do not prove that every phrase interpretation or reader behavior is correct.

## Jump-index integrity follow-up

- Reviewed the six defects in `fd9b20f`. The causes, examples, and maintenance workflow are in [Jump-card and redirect integrity](JUMP_INDEX_INTEGRITY.md).
- Compared with the original index snapshot. The repair retained all 37,408 original reference lines, including their multiplicities, and produced 34,776 unique case-folded jump keys and 30,859 redirects. The only old redirect lookups absent under StripKey are the erroneous `ahead behind the curve` and `ahead behind time`. The redirect validator found no dangling targets or stripped-key collisions. A second repair preview proposed zero file changes.
- The focused regressions detect the original malformed aliases, mixed query ownership, redirect collisions, non-idempotent repair, and build publication problems. The focused run passed 88 tests. Fixture runs against the previous builder reproduced all three build test failures, including the redirect subcases.
- A fresh `--build --update-md5` passed 355 unit tests, smoke, and reference tests. MDX read-back verified 118,380 records. All 52,745 base records match the pre-fix build byte for byte. Independently verified all eight accepted output hashes, including features.txt and release_notes.txt. Output: `build/jump-review-fixes-fd9b20f/output/LDOCE6EnEn.mdx`.
- The full-corpus runner passed using the pristine import from `254508d` and the TXT unpacked from the selected original MDX. Its SHA-256 matched `config/baseline.json`. The runner verified shard reproduction, byte-exact round-trip, scope rejection, and HTML fault injection. Report: `build/jump-review-fixes-fd9b20f/full-validation/validation_report.json`.
- The selected 20240202 MDX is identified by MD5 `01f052e6ce6c8a94b47f79550bb2411a`. The repair touches only auxiliary indexes, build tools, tests, notes, and new accepted output hashes. Eudic verification remains pending user review.

## Shared lookup aliases and checkout line endings (2026-11-28)

- Replaced 197 redirects with query cards that aggregate matching senses. Verified that the 410 copied reference lines match their source lines and that a second repair preview proposes zero changes. The reviewed slash aliases without base-key conflicts all resolve to cards containing their corresponding references.
- Replaced the erroneous `ise` card with a `carbonise` redirect to `carbonize` (r006602). The native suffix `-ise` (r024316), the base shards and the manifest retain their original contents.
- The two added regressions fail on `9e6a66f` and pass with the repaired indexes. The phrasal-verb test checks the senses reached by `coax out of` and `coax from`. Git checkout filters with `core.autocrlf=true` retained LF for all six redirect files and both build documents.
- A fresh `--build --update-md5` passed 357 unit tests, smoke and reference tests. MDX read-back verified all 118,380 records. Output is `build/review-top3-fixed-20261128/LDOCE6EnEn.mdx`. MDX MD5 is `04e98b1f055dc0d812e3fa6bfe1b212e`. Eudic verification remains pending user review.

## Sentence-pattern lookup compatibility (2026-12-13)

- Added 34 redirects and 2 query cards. Added the disease-transmission reference to `transfer to`. All 8 added reference lines come from existing cards. Existing lookup routes and original dictionary records were preserved.
- Verified 86 distinct source targets from the reviewed sentence-pattern cards. The auxiliary indexes contain 36,701 source cards, 35,894 merged card keys, 39,899 reference lines, and 30,487 redirects. File order and the global redirect validator passed.
- The focused regression in `tests/test_jump_index_integrity.py` failed for four missing lookups before the fix and passed afterward. It checks the exact sense set reached by both old and new queries, including both `wait` senses and both `sign` senses.
- The combined test and build command was stopped at the user's request during unit tests. Full-suite results, the new MDX, and Eudic verification are pending.
- The follow-up adds three `something` alternatives for the existing `wait`, `for`, and `I'd hate` cards. The redirect validator passed for all 30,490 redirects, and the new keys retain their existing sense anchors. The expanded regression tests and build are pending user verification.
- The required short-query pass adds seven redirects, converts `be in power` from a redirect to a card with three senses, and adds one matching sense each to `retreat into` and `signal to do`. The full redirect validator passed for 30,496 redirects. The source has 36,702 cards, 35,895 merged card keys, and 39,904 reference lines. The regression tests and MDX build remain pending.
- `have to say`, `have something to say`, and `have sth to say` resolve to the same card at `say_1_s1`. The redirect validator passed for all 30,497 redirects. The updated regression cases and MDX build remain pending.
- Added 80 abbreviated aliases for existing placeholder queries. A full source comparison verified that all 191 full and abbreviated query pairs resolve to the same sense targets, and that all 30,577 redirects pass the redirect validator. The new regression test and MDX build remain pending.

## Wrong-sense cross-references (558d0e0)

- Corrected 36 cross-references in 28 records. Each reference now targets the anchor for the intended phrase and displays the sense number at that anchor. For example, `join/combine forces` targets `force` sense 9, `exhaust pipe` targets the noun `exhaust` sense 1, and `cut up rough` targets `cut up` sense 4.
- Source review checked all 36 target phrases and sense numbers. The regression tests in `tests/test_wrong_sense_links_20261127.py` check the source link, its displayed number, and the phrase at the target anchor.
- The local v2026.11.28 MDX contains the pre-fix cross-references. A fresh build of this checkout and Eudic verification remain pending.
