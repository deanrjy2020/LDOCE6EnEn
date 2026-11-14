# TODO 13: repeated-text audit

Audit date: 2026-11-12. Source: [forum post 93](https://forum.freemdict.com/t/topic/24705/93), retrieved through [topic page 5](https://forum.freemdict.com/t/topic/24705?page=5).

The forum lists 357 historical regex strings, not 357 confirmed errors. This review checks their types against the maintained source after the ten age corrections. Case variants and repeated copies are not separate editorial decisions. Counts below are current source occurrences, including copies in different records and multiple copies in one record.

## Incremental maintenance

- Treat this file as a remaining-work queue. Batch reviewed, unambiguous corrections together, including synchronized copies. Keep simple duplicate-text batches within 100 dictionary-body changes; use smaller batches for complex fixes. Keep each correction context-specific; split the batch into two changes if review reveals a problem.
- Complete the risk-based tests, fresh build and diff review for each fix. Remove the completed context from both the summary table and the appendix, and update remaining counts and record links. Keep completed-fix evidence in docs/VALIDATION.md and release_notes.txt, not in this queue.
- Do not delete unresolved candidates merely to finish the queue. Resolve them with evidence or record an explicit keep/defer decision in the appropriate permanent documentation. Once no work remains, remove this file.
- Source links and context tables below are the tracked details. Generated files under build/ are optional investigation artifacts, not prerequisites for future fixes. Re-run lookup and corpus searches before editing because source line numbers can move.

## Recommended scope

- 15 occurrences in 14 records: substitute the intended word, covering six context groups. Deleting one copy would leave a defective sentence.
- Original baseline remains the 2024.02.02 MDX recorded in config/baseline.json. No dictionary body, manifest, key, ID, shard, version or checksum was changed by this audit. No build or reader check was run for this documentation-only review.
- The existing staged TODO 13 work was preserved. This audit does not establish that all other corpus text is correct. Do not globally replace any repeated word, including the types listed below.

## Substitute, do not merely delete

These corrections follow the complete sentence and its grammar or idiom. They still require focused verification when implemented.

| Current text -> proposed text | Occurrences | Affected records |
| --- | ---: | --- |
| `an an advertising campaign -> and an advertising campaign` | 2 | [intensive (r023840)](../dictionary/entries/part-257.txt#L14196), [intensively (r023842)](../dictionary/entries/part-257.txt#L14755) |
| `involved in in collision -> involved in a collision` | 3 | [articulated (r002236)](../dictionary/entries/part-022.txt#L648), [collision (r008723)](../dictionary/entries/part-088.txt#L9811), [lorry (r027053)](../dictionary/entries/part-289.txt#L17252) |
| `Is is worth -> Is it worth` | 2 | [propose (r036769)](../dictionary/entries/part-390.txt#L11065), [resolution (r038833)](../dictionary/entries/part-414.txt#L17009) |
| `heart just wasn't it it -> heart just wasn't in it` | 4 | [heart (r020920)](../dictionary/entries/part-229.txt#L16297), [it (r024362)](../dictionary/entries/part-263.txt#L5687), [t (r046090)](../dictionary/entries/part-495.txt#L13953) |
| `is on on increase -> is on the increase` | 1 | [multi-storey (r030314)](../dictionary/entries/part-321.txt#L4979) |
| `At the same same -> At the same time` | 3 | [propaganda (r036723)](../dictionary/entries/part-389.txt#L21056), [propagandist (r036724)](../dictionary/entries/part-390.txt#L278), [propagandize (r036725)](../dictionary/entries/part-390.txt#L599) |

## Hold for source evidence

These candidates require source evidence. Some are likely errors, but deletion alone is unsafe or the intended wording is not established.

| Candidate | Reason to defer | Source |
| --- | --- | --- |
| `They have me the number` | The verb is defective, but the intended tense is not established. The adjacent duplicated `of` was corrected separately. | [holiday (r021595)](../dictionary/entries/part-236.txt#L9035) |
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
