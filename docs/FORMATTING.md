# Shard names and body-line formatting

## File names

Shards use `entries/part-001.txt` through `entries/part-565.txt`.
Three digits is the minimum padding width. If a future explicit import exceeds 999 shards, Python formatting naturally uses four digits; it does not truncate the number.
This rename changes paths and manifest file references only. Record IDs, keys, order, shard boundaries, body bytes, and original line endings are unchanged.

## Current formatting rule

The formatter inserts LF before these opening HTML tags:

- `div`, `ul`, `li`, `link`, `script`.
- `span` whose first class matches `entry`, `entryhead`, `sense`, `def`, `example`, `collocate`, `phrase`, `exponent`, `category`, `wswd`, `secheading`, or `popheader`.

The matcher recognizes the specific `span class="..."` form in the input. It does not parse and reserialize HTML.
It does not impose a line-length limit or reindent content. Tags such as `p`, headings, tables, and `span class="menuitem"` are not current break points.
The merger removes these formatting LFs and restores each original record's line endings. Spaces, entities, attributes, and text must remain byte-identical unless intentionally edited.

## Measured current corpus

Counts below cover body lines only, excluding headword and `</>` lines. Lengths are Unicode characters, including HTML markup, not bytes or rendered text width.

| Measure | Value |
| --- | --- |
| Body lines | 11,874,188 |
| Median | 67 chars |
| 95th percentile | 214 chars |
| 99th percentile | 352 chars |
| Above 500 chars | 68,931 lines |
| Above 1,000 chars | 9,785 lines |
| Above 5,000 chars | 38 lines |
| Above 10,000 chars | 3 lines |
| Maximum | 23,048 chars |

The three lines above 10,000 chars belong to `faq-about` in `entries/part-176.txt`. They contain repeated inline styles and multiple paragraphs/headings without matching break points. Large menus in entries such as `go` and `time` also remain on one line because `menuitem` is not a break point. These lengths are explained by the formatting rule, not evidence of missing record boundaries.

## Suggested readability policy, not yet applied

There is no MDX requirement for a maximum line length in this editable representation.
Use semantic boundaries first. A practical soft target is at most 500 chars; review lines above 1,000 chars. These are project readability recommendations, not format constraints or hard failures.
Potential additional break points are paragraphs, headings, table rows/cells, and menu items. Do not split blindly every N characters or run an HTML prettifier. Keep long attributes, URLs, and script/style text intact when no suitable boundary exists.
Any formatter change must preserve record/shard boundaries and pass full byte-exact split/merge validation before adoption. This task only renamed shards and measured lines; it did not reformat the body.

See [line-lengths.json](line-lengths.json) for exact locations and measured tag counts for the longest examples.
