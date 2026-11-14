# Repeated-text review

The reviewed correction queue was completed on 2026-11-13. Completed corrections and automated checks are recorded in [VALIDATION.md](VALIDATION.md) and release_notes.txt. Eudic verification remains pending user review. This does not establish that all corpus text is correct.

The original audit was performed on 2026-11-12 using [forum post 93](https://forum.freemdict.com/t/topic/24705/93). Its 357 historical regex strings were candidates, not 357 confirmed errors. Keep the deferred, valid and unmatched cases below as permanent review context; do not apply global repeated-word deletion.

Source checks on 2026-11-13: official LDOCE pages for signet, descendant and soppy returned HTTP 502. Searches found dictionary mirrors retaining the suspect wording in [signet](https://sta.findwords.info/term/signet), [right](https://cdn-3.findwords.info/term/right) and [soppy](https://cdn.findwords.info/term/soppy). These are not independent evidence for a correction. No reliable original quotation was established for these deferred cases.

## Hold for source evidence

These candidates require source evidence. Some are likely errors, but deletion alone is unsafe or the intended wording is not established.

| Candidate | Reason to defer | Source |
| --- | --- | --- |
| `ninety ninety` | The date and surrounding sentence are malformed; do not turn a possible spoken restart into an invented date. | [lock (r026831)](../dictionary/entries/part-287.txt#L14876) |
| `or she was in the or she was in the` | The whole sentence is corrupted, including `She got it her`; a local deletion does not recover it. | [bathtub (r003476)](../dictionary/entries/part-034.txt#L19139) |
| `this is this is` | May be a spoken restart in `It was like this is this is the look of puzzlement`. | [like (r026462)](../dictionary/entries/part-283.txt#L5288) |
| `embrace it embrace it` | Could require punctuation before the repeated imperative rather than deletion. | [right (r039232)](../dictionary/entries/part-420.txt#L3359) |
| `he was he was` | Could be a restart or a lost sentence boundary; compare the source. | [motorist (r030058)](../dictionary/entries/part-318.txt#L10873) |
| `of polling because of polling because` | Likely repeated phrase, but the sentence also lacks an article in `it is direct descendant`; verify the original quote. | [descendant (r012034)](../dictionary/entries/part-128.txt#L9013) |
| `not not` | A double negative or transcription error would change the meaning; verify the original quote. | [rule (r039878)](../dictionary/entries/part-426.txt#L16050) |
| `sugar sugar` | The band-name context suggests a duplicate, but source punctuation or a restart is not established. | [soppy (r043466)](../dictionary/entries/part-465.txt#L868) |
| `visions visions` | Could be elaboration after a missing comma or dash, not necessarily an unwanted repeated noun. | [beautiful (r003623)](../dictionary/entries/part-036.txt#L6684) |
| `i i` | `I I June` looks like an OCR date error, not a repeated pronoun; verify the intended date. | [signet (r042266)](../dictionary/entries/part-452.txt#L10836) |

## Keep valid repetitions

- Grammar: past perfect `had had`; conjunction plus demonstrative `that that person`; indirect object plus possessive `gave her her`; `All it is is`; `all there was was`; `one one micron deep` (one crack, one micron deep).
- Phrasal verb plus another phrase: `coming in in the fog`, `waited for for a long time`, `talking to to agree`, `going on on the school field`, and `the unit they are with with a shield`.
- Parallel possessives: `his and his colleagues' morale`. Do not delete `and his`.
- Emphasis, speech, songs and names: `very very`, `really really`, `wickedly wickedly`, `upper upper echelons`, `Hip, hip`, `Sing Sing`, `Baden Baden`, `Dee Dee`, and `A. A. Milne`.
- Alternative constructions: `would do anything/would give anything/would give your right arm`, `off/far off/far away`, and `not be in shape/be out of shape/be out of condition`.
- Example-text heading boundaries: `Antibodies Antibodies`, `Christmas Christmas`, `Information Information`, and similar title-plus-sentence combinations. These may warrant punctuation/layout review, but deleting one word would destroy the original heading or sentence.
- Lists: `Extra Large, Large`, `seat belt, belt`, and `men's singles, women's singles, women's doubles` describe different categories.

## Historical strings not found

A literal, case-insensitive source search found no current occurrence of these 19 historical word strings. Absence does not prove how or when they changed:

`a strip a strip`, `almighty almighty`, `brass brass`, `far far`, `fifty fifty`, `flat flat`, `girl girl`, `good good`, `good offices good offices`, `hot hot`, `ideas ideas`, `into into`, `mysterious mysterious`, `quiet quiet`, `right right`, `sb sb`, `somebody somebody`, `the red carpet the red carpet`, `your your`.

Other unmatched regex groups were shifted matches of valid repeated expressions, symbolic/number sequences, or substring artifacts such as `up up` inside `group up` or `up upon`. They are not blanket deletion targets.
