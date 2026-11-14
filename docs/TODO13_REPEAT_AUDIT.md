# TODO 13: repeated-text audit

Audit date: 2026-11-12. Source: [forum post 93](https://forum.freemdict.com/t/topic/24705/93), retrieved through [topic page 5](https://forum.freemdict.com/t/topic/24705?page=5).

The forum lists 357 historical regex strings, not 357 confirmed errors. This review checks their types against the maintained source after the ten age corrections. Case variants and repeated copies are not separate editorial decisions. Counts below are current source occurrences, including copies in different records and multiple copies in one record.

## Incremental maintenance

- Treat this file as a remaining-work queue. Batch reviewed, unambiguous corrections together, including synchronized copies. Keep simple duplicate-text batches within 100 dictionary-body changes; use smaller batches for complex fixes. Keep each correction context-specific; split the batch into two changes if review reveals a problem.
- Complete the risk-based tests, fresh build and diff review for each fix. Remove the completed context from both the summary table and the appendix, and update remaining counts and record links. Keep completed-fix evidence in docs/VALIDATION.md and release_notes.txt, not in this queue.
- Do not delete unresolved candidates merely to finish the queue. Resolve them with evidence or record an explicit keep/defer decision in the appropriate permanent documentation. Once no work remains, remove this file.
- Source links and context tables below are the tracked details. Generated files under build/ are optional investigation artifacts, not prerequisites for future fixes. Re-run lookup and corpus searches before editing because source line numbers can move.

## Recommended scope

- 4 occurrences in 4 records: delete a duplicated word or phrase in the selected contexts, covering 3 normalized repetition types.
- 15 occurrences in 14 records: substitute the intended word, covering six context groups. Deleting one copy would leave a defective sentence.
- Together: 19 occurrences in 18 records. These are source-review recommendations, not applied fixes or publisher-verified corrections.
- Separately found: 17 occurrences of two additional clear repetition types not listed in post 93.
- Original baseline remains the 2024.02.02 MDX recorded in config/baseline.json. No dictionary body, manifest, key, ID, shard, version or checksum was changed by this audit. No build or reader check was run for this documentation-only review.
- The existing staged TODO 13 work was preserved. This audit does not establish that all other corpus text is correct. Do not globally replace any repeated word, including the types listed below.

## Delete only the reviewed duplicates

The table gives the complete recommended inventory by repetition type. Links identify each affected record and a representative source line. Some records have several affected copies; the count includes all copies.

| Repetition | Occurrences | Affected records |
| --- | ---: | --- |
| `a a` | 1 | [slight (r042755)](../dictionary/entries/part-457.txt#L14121) |
| `general, a general, a` | 2 | [concrete (r009198)](../dictionary/entries/part-095.txt#L14966), [concretely (r009200)](../dictionary/entries/part-095.txt#L15758) |
| `of of` | 1 | [holiday (r021595)](../dictionary/entries/part-236.txt#L9035) |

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

## Further clear findings outside the historical list

| Current text -> proposed text | Occurrences | Affected records |
| --- | ---: | --- |
| `a small area of land of land -> a small area of land` | 14 | [agricultural (r000870)](../dictionary/entries/part-009.txt#L15958), [agriculturalist (r000871)](../dictionary/entries/part-009.txt#L16148), [agriculture (r000872)](../dictionary/entries/part-009.txt#L16338), [allotment (r001168)](../dictionary/entries/part-012.txt#L5040), [farm (r016162)](../dictionary/entries/part-176.txt#L10115), [homestead (r021707)](../dictionary/entries/part-237.txt#L6579), [market garden (r028026)](../dictionary/entries/part-299.txt#L19948), [market gardener (r028027)](../dictionary/entries/part-299.txt#L20105), [orchard (r032517)](../dictionary/entries/part-344.txt#L4953), [plantation (r035074)](../dictionary/entries/part-371.txt#L2783), [ranch (r037756)](../dictionary/entries/part-401.txt#L10603), [smallholding (r042886)](../dictionary/entries/part-459.txt#L3663), [spread (r044081)](../dictionary/entries/part-472.txt#L820) |
| `used used by planes -> used by planes` | 3 | [aviation (r002769)](../dictionary/entries/part-027.txt#L11381), [fuel (r018127)](../dictionary/entries/part-198.txt#L3903) |

## Hold for source evidence

These are not included in the 474 recommendations. Some are likely errors, but deletion alone is unsafe or the intended wording is not established.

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

## Per-context review appendix

The following inventory lists the selected deletion contexts and their occurrence counts. Full source lines and record locations from the audit are also retained locally in build/forum93-reviewed-fixes.json. No automatic replacement rules were added.

| Type | Source context | Count | Example location |
| --- | --- | ---: | --- |
| `a a` | Thers's a a | 1 | [slight (r042755)](../dictionary/entries/part-457.txt#L14121) |
| `general, a general, a` | Mastic asphalt can be laid over any deck but, in general, a general, a | 2 | [concrete (r009198)](../dictionary/entries/part-095.txt#L14966) |
| `of of` | They have me the number of of Lomond Books to ring, when he | 1 | [holiday (r021595)](../dictionary/entries/part-236.txt#L9035) |
