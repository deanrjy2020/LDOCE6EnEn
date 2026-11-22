# LLA review, 2026-11-21

Reviewed file: `dictionary/lla/extracted_lla.txt`. This is an audit with defined
coverage, not certification that every definition, example, proper name, or reader
interaction is correct.

## Confirmed corrections

| Context | Before | After | Source occurrences |
| --- | --- | --- | --- |
| Chess match example | Kadparov | Kasparov | 6 |
| Surprise appearance example | Schwazenneger | Schwarzenegger | 5 |
| Romanian ruler in examples | Ceaucescu | Ceausescu | 14 |
| Football betting example | Middlesborough | Middlesbrough | 10 |
| Definition of form | physical qualities that gives ... makes ... | physical qualities that give ... make ... | 6 |
| Embedded gloss in vice versa example | `) !` | `)!` | 7 |
| Embedded gloss in a minute example | `) ?` | `)?` | 8 |

Together, the corrections affect 47 records in 37 shards, with 56 source
occurrences and seven export fields. The spelling
corrections also cover matching corpus examples outside the LLA blocks. The
historical key `Ceaucescu, Nicolae` remains unchanged under the fixed-key contract.
No anchors, attributes, resources, record order, manifest metadata, or version date
were changed.

Name references: [Kasparov biography](https://www.kasparov.com/biography/),
[Schwarzenegger official site](https://www.schwarzenegger.com/home/),
[UN report using Ceausescu](https://digitallibrary.un.org/record/85553/files/E_CN.4_1990_28_Add.1-EN.pdf),
and [Middlesbrough FC](https://www.mfc.co.uk/).
These establish the spellings; identification of the intended person/team in the
dictionary examples also uses their immediate context. The plural antecedent
`qualities` requires `give` and `make` in its relative clause.

## Full-file screening

- 4,953 sections; 22,068 phrases; 20,681 definitions; 18,239 forms;
  59,050 examples; 3,318 glosses; 1,252 variant fields.
- Existing structural audit found no empty fields, numbering errors, leftover
  HTML/entities, unmatched parentheses, or consecutive spaces.
- English heuristic scan found no spaced contractions or spaces between letters
  and comma/semicolon/colon/question/exclamation punctuation. A broader scan found
  two spaces after closing parentheses, missed by that heuristic; these are now
  corrected. The other 59 flags involve ellipses, including spaced `. . .` forms.
- Reviewed all 21 article flags and six repeated-word flags. These include letter
  names, spoken abbreviations, alternative grammar patterns, and valid adjacent
  prepositions. No changes were justified by these flags.
- The sole odd double-quote count is the valid 14-inch notation at line 4788.
  The 1,799 broader quote-regex flags include apostrophes inside quoted speech;
  their count is not a count of quotation errors.
- Spellchecker returned 2,893 occurrences across 1,399 candidate words. The list
  contains British spellings, names, compounds, URLs, and contraction fragments.
  Candidate review identified the corrections above, but does not establish the
  identity or correctness of every rare proper name.
- Checked the short definitions, short phrases, `v` variant, letter sign-off, and
  empty `not know` candidate against their surrounding fields/source where needed.

## Unresolved or deliberately preserved

- Line 2286, `to not know a place, film or book etc`: `not know` has an empty
  content block in the source. The available local reference text extraction also
  has no examples or definition there. No missing prose was invented. The printed
  page has not been visually verified in this review.
- `Bloomsury House`, `Standord`, `Learer`, `Gillespi`, and `Minelli` remain
  unverified proper names. Similarity to a familiar name is insufficient evidence
  to rewrite them.
- `Middlesborough General` in the hospital example remains unverified. The
  football-club evidence does not establish the hospital's historical name.
- `newstand/newsstand` is explicitly presented as alternatives in both this
  export and the local reference text. No automatic deduplication or phrase/key
  change was made.
- Historical/example URLs were screened as text only, not certified as currently
  live links. Definitions and examples were not all independently checked against
  publisher originals. Actual reader rendering and TTS listening remain pending
  user review.

## Evidence

Diagnostic artifacts are under `build/lla-review-new/`: structural audit,
record/lookup inventory (`scope.json`), fail-before/pass-after regression logs,
source-section comparison, and build log. Permanent regression coverage is in
`tests/test_lla_deep_review.py` and `tests/test_lla_gloss_punctuation.py`.
Completed build/read-back results are recorded in
`docs/VALIDATION.md` after verification.
