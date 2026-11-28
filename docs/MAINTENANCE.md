# Dictionary maintenance handoff

## Purpose and decisions

This is a personally maintained Longman 6 English dictionary. Most future work will be bugfixes. New entries and new features are uncommon. The main requirement is to make each fix reviewable and avoid introducing unrelated changes.

The original MDict TXT is about 1.15 GB. Splitting it makes Git diffs and targeted AI edits practical. Do not create one file per entry: the corpus has 52,746 records. Use numbered shards containing complete records, with an initial target of 2 MiB per shard. A single large record may exceed this target. The shard boundaries and record IDs are fixed after import. Do not automatically rebalance or rename shards during a build or bugfix.

The split source is the editable source of truth after import. The merged TXT is a generated artifact used by the existing MDX build workflow. Do not edit both independently. Do not rerun the historical bugfix generator over the maintained split source.

## Selected baseline and current state

The user selected `build/2024/LongmanDictionaryOfContemporaryEnglish6thEnEn.mdx` (the 20240202 release; keep a copy outside the repository).
Its MD5 is `01f052e6ce6c8a94b47f79550bb2411a`; see `config/baseline.json`.
The original MDX is read-only. `dictionary/` has been imported and passed full-corpus validation. See `docs/import-validation.json`.
Reports copied from the previous project used a different TXT baseline. Their reusable maintenance rules are incorporated here; their hashes, shard counts, and corpus statistics are not current-baseline results.
The accepted baseline TXT is recorded in `config/baseline.json`. Preserve its actual final newline. Do not recreate the import during routine body fixes.

## Source and build contract

The import format is exactly three physical lines per record:

```text
key
HTML body
</>
```

Input must decode as UTF-8. Preserve the original bytes, record order, duplicate keys, line endings, and whether the final footer has a newline. Invalid input must fail instead of being silently repaired or skipped.

The split directory contains `manifest.json` and numbered source shards such as `entries/part-001.txt`. The manifest has version 1, source metadata containing `sha256`, `bytes`, and `records`, and ordered chunks. Each chunk contains its file path and ordered record metadata. Each record has a permanent ID such as `r000001`, its original key, its original record SHA-256, and the three original line endings in `eol`.

Only HTML bodies are editable in this workflow. Keys, IDs, ordering, record counts, and manifest metadata remain fixed. Do not sort, deduplicate, or normalize the corpus. Distinct records can share the same key. The previous corpus analysis identified duplicate keys such as `expose`, `lame`, `pate`, and `rose`. Recheck their current records with `lookup` after import. Never use a mapping from key to a single body.

The source body spans multiple LF-terminated lines to make diffs useful. These LFs are source formatting. Build removes only those formatting LFs and restores the original record line endings. It must not trim text, collapse spaces, reindent HTML, change entities, or parse and serialize HTML. Do not use `strip()`, `prettify()`, or generic HTML formatting on the editable body. Preserve meaningful spaces next to inline elements. Disable automatic trailing-whitespace removal when editing source files.

The initial `split -> merge --pristine` must reproduce the input byte for byte. SHA-256 and byte counts provide the migration check. An expected text change will change the output hash; do not update baseline hashes merely to make a check pass.

## Pronunciation fields

Keep the book's pronunciation display as imported. That includes an empty `pron` span next to an `amevarpron` span containing only dots and stress marks. Retain the original `proncodes` markup, spaces, slash and `$` separators, and audio links.

This decision covers `Mad Magazine`, `People`, `Private Finance Initiative`, `Scottish Premier League`, `Suez Crisis`, `Time`, and `Underwriters' Laboratories`. For example, keep the string ` / $ ˈ. ˌ.../` in `Mad Magazine`. Keep the source for `Hegira calendar` as well. Exclude these forms from cleanup lists and preserve them when fixing other content in the same record.

## Derivative menu navigation

The `chwd` entry menu opens the embedded host block that contains the selected derivative. Its `entry://#...` link targets the block's opening anchor so the reader sees the host heading and the surrounding entry. The derivative's `runon` span appears later in that block.

- `Canadian (noun, adjective)` opens the `Canada` block at its heading.
- The two `Congolese (noun, adjective)` items open their respective blocks for the Republic of the Congo and the Democratic Republic of the Congo. The two destinations are intentional, even though the menu labels are identical.
- The two `-ically` items open the `-ic` and `-ical` blocks respectively.

During review, resolve the link in the same record and check that the destination is the opening of the correct host block. Preserve a valid host-block link even if the derivative appears below the landing point. Do not add an `_runon` anchor to make the link scroll further. For a genuine navigation fix, regression tests should check which host block the menu opens.

## Daily workflow (Git Bash)

The AI must complete these steps by default for an actual dictionary bugfix:

1. Locate all affected records, including duplicate keys, and edit only the relevant TXT bodies.
2. Choose verification by risk. For an unambiguous, localized spelling or punctuation correction, inspect the intended phrase and neighboring content, check all corpus occurrences, and verify the exact diff; no new permanent test is required. For sense assignment, repeated-content synchronization, navigation, HTML structure, or tool logic changes, add or reuse a focused regression test. When a regression test is required, keep it in tests/test_*.py and run the same test against pre-fix content and fixed content, and confirm fail-before/pass-after. Reuse existing coverage when it already detects this exact bug. Keep the test for future builds.
3. Run `python run.py --test --build` to test and package in one command. If the required tests already passed, use `python run.py --build` to package. Select a fresh --output if the default output already exists.
4. Review the final Git diff for both missing intended edits and unrelated changes. Keep keys, IDs, manifest metadata and shard boundaries unchanged.
5. The user performs Eudic/dictionary-reader checks. Do not attempt reader UI automation unless explicitly requested. Complete automated checks and --build, provide the output path, and report reader verification as pending user review.

Do not stop at a TXT edit or ask the user to perform automated checks that the AI can run. Do not introduce a new expectation JSON or validation framework for every commit. Bulk migrations may justify a focused, one-time exact-transformation check. Documentation-only edits do not need new regression tests.

The checks answer different questions: Git diff reviews scope; a regression test checks the reported bug; build read-back checks that packaging preserves the source. For higher-risk changes, a matching diff or successful read-back does not replace the regression test, and none of these alone proves there are no new bugs.
The build merges the live shards internally, packs MDX and verifies all records by read-back. `--test` runs the tests. With both flags, tests must pass before packing starts. Build uses the live shards as its input.
The tracked config/mdx-header.xml supplies header settings. The fixed release date in version.txt controls the build directory version and overrides MDX CreationDate; log filenames use the same version date; log headers retain the actual run timestamp. Update version.txt only when the user explicitly requests a version bump. Content/resource fixes, release preparation and other maintenance do not authorize a bump by themselves. Normal builds need neither original MDX nor an old TXT. Missing header config is an error unless --no-reference is explicit.

```bash
python run.py lookup dictionary get
python run.py --test --build
# Preserve earlier outputs with a new name:
python run.py --test --build --output build/fix-002/LDOCE6EnEn.mdx
```

Optional scope checks remain available for investigations, not as a build prerequisite. One-time import and analysis are internal utilities:

```bash
python tools/dictionary_tools.py split INPUT.txt NEW_DIRECTORY
python tools/analyze_dictionary.py --file INPUT.txt --output NEW_REPORT.json
```

Do not repeat import into dictionary/. After changing split/merge logic, run the full validator against a fresh output directory:

```bash
python -m tests.full_validation build/2024/LongmanDictionaryOfContemporaryEnglish6thEnEn.txt dictionary build/full-check-new
```

## Example of a narrow fix

This is an illustrative diff, not a change already applied to the corpus. It shows the complete four-line source record before and after one spelling correction:

```diff
--- a/dictionary/entries/part-001.txt
+++ b/dictionary/entries/part-001.txt
@@ -1,4 +1,4 @@
 example-key
-<span class="def">A  mispelled &amp; brief definition.</span> <i>Keep this space.</i>
+<span class="def">A  misspelled &amp; brief definition.</span> <i>Keep this space.</i>
 <span class="example">Keep <i>this</i> example.</span>
 </>
```

The double space after `A`, the literal `&amp;` entity, the space between `</span>` and `<i>`, and all surrounding tags remain unchanged. The key and footer remain unchanged. There is no manifest diff: the record ID, imported hash, original EOL metadata, and shard assignment remain the same. The imported hash intentionally remains the old hash, so optional baseline checks can still identify changed records.

## Verification policy

Keep checks focused on real maintenance risks:

1. Verify byte-exact round-trip on the full corpus when importing or changing split/build code. Synthetic tests should cover duplicate keys, record boundaries, line endings, a final footer without a newline, meaningful whitespace, malformed input, and refusal to overwrite outputs.
2. Review the Git diff before accepting a bugfix. Only intended records may change. Apply the risk-based test policy above and run --build. Previous-TXT scope checks are optional diagnostics, not daily prerequisites.
3. For higher-risk changes, add or extend a small regression test unless an existing test already detects the bug. Simple, unambiguous text corrections may use the exact checks in the daily workflow instead. Locate the intended headword, sense, or content class and assert the expected behavior and relevant neighboring content. The test should fail before the fix and pass afterward. Do not merely reproduce the replacement regex or assert that it ran N times.
4. For changes to layout, anchors, scripts, or sound references, leave actual dictionary-reader verification to the user. Do not automate Eudic unless explicitly requested. Ordinary wording fixes do not require screenshots of the whole dictionary.

Tag counts alone are not sufficient regression protection. Equal opening and closing counts do not prove correct nesting or that an example belongs to the intended sense. A failed automated check must return a nonzero exit code.

`tools/dictionary_structure.py` compares diagnostic fingerprints and multiplicities per changed record against the supplied baseline. It covers selected nesting problems, duplicate anchors, and missing local `entry://#...` anchors. Fingerprints use tag/class context and nearby anchors rather than line offsets. Structurally indistinguishable regions can share a fingerprint. Do not regenerate a baseline just to silence a failure. A tolerant parser can repair invalid input, so successful parsing alone does not establish correctness.

## Implemented scope versus follow-up work

Implemented capabilities include split, merge, lookup, modification-scope checks, and structural diagnostic comparison when an explicit baseline is provided. Structural checks cover selected nesting problems, duplicate anchors, and missing local `entry://#...` anchors. They are conservative checks, not a complete HTML conformance validator or an audit of all external links and resources. Consult actual unit-test and full-validation output for verification results. This document does not assert that a command has passed before it has been run.

A comprehensive content regression suite is separate future work. Add cases for higher-risk fixes or gaps in existing coverage. Neither scope checks nor structural diagnostics prove that a new definition is correct or that no semantic or rendering bug exists.

The split/merge tools produce TXT. Use `run.py --pack` for MDX compilation, as described in [PACKAGING.md](PACKAGING.md). Automated round-trip checks do not replace dictionary-reader checks. Do not redesign the dictionary schema, deduplicate repeated learning content, add entries, or normalize all legacy HTML as part of an unrelated bugfix.

Before handing off a change, report the selected baseline, changed record IDs, checks actually run, their results, and any remaining manual reader check. Leave changes available for user review. Do not commit or push unless the user explicitly requests it.

## Verified implementation

See `VALIDATION.md` for current checks. Completed checks and unverified areas are recorded separately there.

Shard naming and body-line rules: [FORMATTING.md](FORMATTING.md).

## Focused test backlog

- [ ] Add or extend content regression tests for higher-risk dictionary fixes. Check the intended sense and relevant neighboring content; do not create placeholder tests for every entry.
- [ ] For a text-only bugfix, verify that relevant audio/image paths, anchors, and classes remain unchanged; an exact byte diff is sufficient for a simple correction. A general attribute-freezing framework is not required yet.
- [ ] When fixing navigation, cover cross-record references, including an unchanged record referring to a changed anchor in another record. Current structural checks resolve local anchors only.
- [ ] Before accepting layout, navigation, or audio changes, the user checks representative entries in the actual reader. Keep that verification pending until the user reports the result. Automated MDX read-back does not replace this check.

I/O failure injection and fixed-seed roundtrip properties are now in `tests/test_dictionary_resilience.py`. They use disposable small dictionaries, never mutate the maintained corpus, and are included in the normal unittest discovery used by --test. Faults cover partial writes, interrupted reads, publish failures and competing output creation; properties cover 80 generated dictionaries across multiple shard thresholds. Keep the independent hand-written fixtures and full-corpus checks as well. These tests do not establish semantic correctness or crash/power-loss durability.

Read-only content tests share `tools/content_test_source.py`: one validated manifest index, cached queried bodies, and at most 16 parsed shards. The cache exists only within the test process. Each --test starts a fresh process. Tests that mutate source files must use a fresh ContentSource instance or call source_for.cache_clear() before reading the edited source. Production lookup, merge, packaging and file-mutation tests do not use this cache. `run.py` reports the exit status of each test suite and prints the total time for each command to stderr. For `--test --build`, the total includes both testing and building.

Root md5.txt tracks accepted hashes for `LDOCE6EnEn*` output files. Ordinary --build fails on a changed hash or file inventory within that set. For an intentional reviewed fix, use --build --update-md5 and review the snapshot diff with the source. The snapshot updates only after a successful build and MDX read-back. Add --test to also require the tests to pass in the same command. Update version.txt only when the user explicitly requests a version bump. Keep the same MDX basename and use a fresh output directory.

## Explicit record deletion exception (2026-11-11)

The user authorized removal of r034068 Pennysylvania Dutch after confirming its body duplicates r034060 Pennsylvania Dutch after spelling correction. This is a specific exception to the body-only contract, not permission for automatic deduplication or further record deletion.

Removed records are absent from shard TXT and active chunk records. The optional manifest removed_records list keeps their original metadata in ID order so IDs are never reused or renumbered. The imported source count/hash/bytes remain historical; active records plus removed records must account for every original ID exactly once. Empty shards are still rejected. The maintained corpus now has 52,745 active records in the original 565 shards.

Normal build and lookup exclude removed records. Pristine merge still rejects any deletion. Optional check requires removed IDs in --allow, reports them separately, and verifies their original metadata when comparing against a pre-deletion baseline. This is not a per-fix expectation file or a new prerequisite for normal builds. A post-deletion TXT is not an imported-baseline substitute for that scope check.
