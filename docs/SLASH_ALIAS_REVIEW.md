# Slash lookup corrections, 2026-11-27

The initial inventory contains 13,141 slash-bearing reference lines across Features 2-6. Of these, 357 phrasal-verb references have slashes only inside object spans such as `somebody/something`, which the existing specification removes before indexing. The remaining 12,784 references were audited for slash expansion. The repair changed alias expansion for 1,206 references, using 1,198 explicit phrase-grouping rules. Rules are keyed by the existing normalized source phrase. They do not rewrite the displayed phrase or its definition.

The applied changes removed 1,900 erroneous redirects and added 1,783 lookup aliases. Conflict handling moved 29 original reference lines out of unrelated cards and copied 125 existing reference lines into matching cards instead of creating colliding redirects. All 37,286 original reference lines remain byte-identical after accounting for each file's original LF/CRLF format. There are 37,411 reference lines after the copies.

| Source | Correct lookup phrases |
| --- | --- |
| bias against/towards/in favour of | bias against; bias towards; bias in favour of |
| clue to/about/as to | clue to; clue about; clue as to |
| answer the phone/a call/the door | answer the phone; answer a call; answer the door |
| a big/smash/number 1 hit | a big hit; a smash hit; a number 1 hit |
| 3 feet/1 cm/two inches thick | 3 feet thick; 1 cm thick; two inches thick |
| go up/come down in the world | go up in the world; come down in the world |

`away from`, for example, previously redirected to `a stone's throw from/away from`. Its own reference lines had consequently been merged into that idiom's card. Those independent references now have their own card. Valid multi-reference cards continue to merge normally.

## Reviewing individual changes

- `tools/slash_expansions.tsv` contains each reviewed source phrase and its grouping. `{a|b}` selects alternatives, parentheses mark optional text, and `!` marks a literal slash that must not generate alternatives, such as verse line separators. Shared words outside braces apply to every branch. Explicit phrases also handle a/an agreement and paired pronouns.
- The 2026-11-27 audit evidence files cited here in earlier versions of this
  document (`build/slash-review-20261127/applied.json`, `changes.txt`,
  `lookup-records.json`, `scope-summary.json`, `build.log`) were written to the
  untracked `build/` directory and were **not preserved in the repo**; they do
  not exist anywhere in the repo or workspace, and they cannot be regenerated
  as such — `tools/repair_slash_aliases.py` writes a single report JSON, not
  those five files, and the pre-repair state they recorded is gone. Do not
  treat those paths as retrievable evidence. The surviving tracked evidence
  for the slash repair is `tools/slash_expansions.tsv` (the 1,198 reviewed
  rules), `tools/repair_slash_aliases.py` (the audit tool), `features.txt`
  appendices, and `docs/VALIDATION.md`.

The audit tool defaults to a preview and writes proposed files under the report directory:

```bash
python tools/repair_slash_aliases.py --report build/slash-audit-new/report.json
```

`--apply` applies its reviewed changes. The completed repair was rerun in preview mode and produced zero file changes. Do not regenerate the base dictionary or normalize its HTML as part of this process.

Regression tests cover shared prefixes/suffixes, multiword alternatives, independent groups, paired pronouns, actual lookup paths, independent reference ownership and existing-card merging. Automated checks do not establish that every possible phrase interpretation or reader rendering is correct. Reader verification remains with the user. See `VALIDATION.md` for completed test/build results.
