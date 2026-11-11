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
