# Jump-card and redirect integrity

This document records an earlier review and its verification. Use [features.txt](../features.txt) for current jump-card and redirect rules and approved exceptions.

The review of `fd9b20f` found six independent problems in Features 1-6.

1. Slash alternatives can contain several words. The reviewed rules for
   `ahead of/behind the curve` and `ahead of/behind time` retain each full
   alternative and its shared complement. Searches for `ahead of` still have
   their own ordinary preposition references.
2. A shared query does not imply shared senses. The independent `shoot at`
   and `close to` references belong to their own query cards. A query card
   can also show a source phrase when that phrase explicitly supports the
   query. The firearm sense consequently appears under `shoot at`, while the
   `shoot for/at` card retains its original phrasal-verb reference.
3. The configured MDX uses `StripKey=Yes`. A redirect key must be distinct
   from every normal key and every other redirect after case folding and
   removal of ASCII punctuation and spaces. Equivalent spellings with the
   same destination use one redirect, or use the existing normal entry.
   When an alias collides with an unrelated normal entry, preserve its distinct
   target using a normal card. Converted query cards live in
   `lookup_collisions.txt` or `spelling_variants.txt`, including `A-Z` and `-log`.
4. A successful MDX read-back can reproduce a dangling redirect. Build
   validates redirect ownership and requires a direct target in the manifest
   or the jump-card inventory before merging and packing.
5. A repeat preview previously attempted to add `talk to face to face`.
   The reviewed template records the supported alternatives and the test
   checks that the repair can be run again with no file changes.
6. The build previously accepted the checksum snapshot before copying the
   feature guide. It now preflights both document destinations, copies both
   documents, and includes them in output checksums. The accepted root
   snapshot is written after the output snapshot.

After generating Features 2-6, run the index repair in preview mode and
review its changes before applying them. A generator keeps independent
references at their canonical keys. The repair reconciles them with
existing redirects across features. Base shards and the manifest are
outside the scope of this repair.

```bash
python tools/repair_slash_aliases.py --report build/jump-index-review/report.json
python tools/repair_slash_aliases.py --apply --report build/jump-index-apply/report.json
python run.py --build --output build/jump-index-check/LDOCE6EnEn.mdx
```

The tests check query ownership, explicit slash branches, global redirect
integrity, repair idempotence, and checksum publication on build failure.
Normal cards with equivalent stripped keys can coexist. How a particular
reader presents them remains a reader check.

## Shared queries and spelling follow-up

Several source cards can support the same query. For reviewed slash aliases,
the repair now creates a query card
when one redirect would omit matching references. It copies only references
that support the query and keeps the source cards intact. For example,
`a little more` now links to the degree sense in `little` and the additional
amount sense in `more`. The repair converted 197 redirects into query cards.

The British spelling `carbonise` redirects to `carbonize`. Removing the old
`ise` card leaves the original suffix `-ise` as the only result for that
stripped key. Git checks out the redirect files and both build documents with LF
so the build hashes are independent of `core.autocrlf`.
