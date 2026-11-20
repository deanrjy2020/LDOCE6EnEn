# Content findings

Audit date: 2026-11-10. Status: the `get off` definition below was fixed on 2026-11-10 (five records). No other dictionary body was changed.

## Fixed: incomplete LLA definition `get off`

Under the heading `to get off a bus, plane etc`, the exponent `get off` has a definition containing only `to`. The following examples describe leaving vehicles. This is incomplete content, not a formatting-only issue.

| Record ID | Key | Source shard |
| --- | --- | --- |
| r012712 | disembark | dictionary/entries/part-136.txt |
| r012713 | disembarkation | dictionary/entries/part-136.txt |
| r012811 | dismount | dictionary/entries/part-137.txt |
| r018888 | get | dictionary/entries/part-206.txt |
| r026025 | leave | dictionary/entries/part-278.txt |

Fix: the definition `to` became `to leave a bus, train, etc at the end of a journey` in exactly these five records. Regression test: `tests/test_dictionary_content.py` (`LlaGetOffHeadingTests`).

The historical `generate_ldoce6enen_bugfix.py` in the sibling `LongmanDictionaryOfContemporaryEnglish6thEnEn/src/` project records this as rule 70 and asserts exactly five replacements. It proposes:

```text
to leave a bus, train, etc at the end of a journey
```

This wording is from the existing maintenance script. It has not been independently checked against a publisher source during this audit. The wording has still not been checked against a publisher source.

When fixing: locate this exact heading and exponent in each listed record, add a focused fail-before/pass-after regression test, preserve examples and neighboring content, run the normal --build workflow, and review the diff. Do not replace every definition equal to `to`.

## Screening results and exclusions

A full-corpus scan screened plain-text def spans whose text was empty, `to`, `...`, `??`, or `?`. It found eight candidates: the five instances above and these three exclusions:

- International House of Pancakes: empty definition immediately followed by a cross-reference to IHOP. Not classified as missing content.
- Latter-Day Saints: empty definition immediately followed by a cross-reference to Mormon. Not classified as missing content.
- unto: `to` is a meaningful definition in its example context. Not classified as incomplete.

This targeted scan is not a comprehensive semantic audit. It does not cover every nested definition or verify the cross-reference targets in a reader. No new formatting issue was identified in this pass; the existing verb_form trailing-space TODO remains deferred.

Detailed local scan context: build/content-audit-20261110.json (ignored generated artifact). No build or reader check was run because this change records findings only.

## Possible AT&T truncation (needs evidence)

Audit date: 2026-11-19 (report.md item 8). Status: deferred pending source evidence.

The text `at AT&.` and `at AT.` appear to be `AT&T` with the final `T` truncated. UNVERIFIED: the original corpus text was not verified against external source publications.

- `Job creation in some areas, such as health care, is likely to be offset by big cutbacks at AT&.`
  - `health` (part-229.txt:5851, r021382)
- `The number fired and to be fired at Burlington Northern pales in comparison with the number to be let go at AT.`
  - `by` (part-061.txt:1536, r005886)
  - `by` (part-061.txt:3210, r005887)
  - `comparison` (part-091.txt:19448, r008620)
  - `pale` (part-352.txt:3086, r033166)

## Typo candidates pool (triage only)

Audit date: 2026-11-19 (report.md item 9). Status: candidate pool archived for future triage in `docs/typo_candidates.json`.

- Methodology: 4,492 rare words (frequency 1 or 2, at least 5 letters, not in american-english wordlist) with Levenshtein edit distance of 1 from a frequent word.
- Precision: low (estimated 10% to 20% from sampling). Most entries are proper nouns, named entities, or morphological fragments (e.g. `marck`, `clast`, `keynesean`).
- Guidance: Do not perform bulk or automatic replacements. Candidates should be inspected and verified one record at a time against authoritative dictionaries or corpora.
- Candidate list: [docs/typo_candidates.json](typo_candidates.json) (4,492 pairs of `[key, suggestion]`).

