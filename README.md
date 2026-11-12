# LDOCE6EnEn

Windows + Git Bash 的朗文词典维护工具. 统一入口: `python run.py`.

## 目录

```text
run.py                  # 打包, 解包及 TXT 维护入口
AGENTS.md               # 本仓库工作规则
config/                 # 打包参数, 已选原版 MDX 信息
tools/                  # Python 实现, toolchain.json 及 requirements.lock
tests/                  # 单元, 集成及完整词典验证
docs/                   # 使用及维护说明
scripts/                # 旧 Git Bash 入口的兼容包装
vendor/wheels/          # 固定版本的离线依赖, 提交 Git
dictionary/             # 可编辑分片及 manifest, 已完成初次导入
tmp/                    # 本地原版 MDX 等, 不提交 Git
build/                  # 全部生成物: MDX, 合并 TXT, 测试临时文件 (build/tests/), 不提交 Git
```

## 常用命令

```bash
cd /c/code/LDOCE6EnEn
python run.py --setup
python run.py --test
python run.py --build                                 # tests -> merge -> pack -> read-back
```

打包保持自动回读校验和拒绝覆盖. 创建日期读取 root 下的 version.txt, 其他支持的头字段和索引加密模式沿用原版. 不保证原版 MD5 复现.

TXT 维护也通过同一入口:

```bash
python run.py check --help
python run.py lookup --help
```

原版 MDX 基准: MD5 `01f052e6ce6c8a94b47f79550bb2411a`, 见 [config/baseline.json](config/baseline.json). 已从选定的 MDX 导入 dictionary/, 并通过 full-corpus validation. 详细结果见 docs/import-validation.json.

说明: [打包解包](docs/PACKAGING.md) | [分片维护约定及完整流程](docs/MAINTENANCE.md) | [本次验证](docs/VALIDATION.md) | [shard 命名及行长规则](docs/FORMATTING.md).

## 测试

一键运行全部测试套件:

```bash
python run.py --test
```

也可分步执行独立套件:

```bash
python -m unittest discover -s tests -v
python tests/smoke.py .
.venv/Scripts/python.exe tests/reference.py
```

依赖版本固定, 初始化仅使用离线 wheel; 无需激活虚拟环境. 未执行 Git 提交或推送.

## Bugfix workflow

1. Edit the relevant TXT bodies in dictionary/entries/part-xxx.txt.
2. Add a regression test in tests/test_*.py. Confirm it fails before the fix and passes afterward.
3. Run:

```bash
python run.py --build
```

Build runs all test suites, merges the current shards into a TXT (kept next to the MDX), packs MDX, and reads it back to compare all records. It never reuses an old TXT and does not require an old TXT, --baseline, or --allow.
Header settings come from the tracked text file config/mdx-header.xml. The original MDX and merged TXT are not needed for daily builds. A missing header config is an error; --no-reference explicitly opts out. CreationDate uses the fixed date in version.txt (also with --no-reference).
Default output folder is `build/LDOCE6EnEn_vYYYY.MM.DD/`, using the version date in version.txt, for example `build/LDOCE6EnEn_v2026.11.10/`. It holds LDOCE6EnEn.mdx, the merged .txt with the same name, and the resources below. Existing files (MDX or TXT) are protected, including another build of the same version; choose a new --output, for example `python run.py --build --output build/fix-002/LDOCE6EnEn.mdx` (TXT: build/fix-002/LDOCE6EnEn.txt). Explicit --output paths are used as given.
After a successful build and resource copy, the command prints the MD5 of every file in the output directory, including nested resources, in `hash *path` format. Paths under the repository are relative to its root; external Windows paths use Git Bash drive syntax. MDD files are not copied automatically, but an MDD already in the output directory is included in the checksum listing.
Every --build also saves its complete stdout/stderr, including tests, packing and errors, to `build/log_vYYYY.MM.DD.txt` while displaying it in the terminal. For example: `build/log_v2026.11.10.txt`. A new attempt for the same version overwrites that version's log, even if the attempt fails. After printing MD5 values, --build compares every output file with the tracked root md5.txt. Changed, missing or extra files fail the command without changing md5.txt.
Merge is internal, not a CLI command. Tests and read-back cannot guarantee semantic correctness or reader rendering. Inspect the affected entries in the reader before accepting the fix.

## Resources

dictionary/resources/ holds LDOCE6EnEn.css, .js and .jpg (cover). The CSS/JS filenames must match the references in the entry bodies. After a successful build, every file there is copied next to the MDX with the same name and relative path. A missing directory or a differing destination resource stops the build before merging. Identical resources can be reused. The MDD (audio, images) is not tracked by Git. Place LDOCE6EnEn.mdd next to LDOCE6EnEn.mdx when deploying. Its size and SHA-256 are recorded in config/mdd.json. Do not rename internal resource paths or extract the archive into Git. Keep a separate backup of the MDD.

## TODO

Work from top to bottom: confirmed content errors first, lookup/navigation next, formatting later. Items requiring additional evidence remain deferred even if they concern content. This list records work, not permission to change keys, manifests, or the MDD.

Source: [forum bug list and discussion](https://forum.freemdict.com/t/topic/24705). Source checks below were performed on 2026-11-11. Forum counts are historical unless explicitly marked as confirmed locally. Reader behavior and publisher wording have not been independently verified in this pass. The `get off` definition is already fixed; see [CONTENT_ISSUES.md](docs/CONTENT_ISSUES.md).

For each accepted fix, use `lookup` for every affected key, check repeated content across records, add a focused fail-before/pass-after regression test, and complete the workflow in [MAINTENANCE.md](docs/MAINTENANCE.md). Preserve surrounding examples, attributes, anchors, whitespace, entities, and unrelated content. Update version.txt for accepted content/resource changes and use a fresh build output with --update-md5 only for the reviewed change. Inspect reader behavior for layout, navigation, or audio changes.

- [x] 1. Complete the truncated word in the LLA advice example.
  - Confirmed: `Here's a good ti if` should read `Here's a good tip: if`. The rest of the carpet/red-wine example remains unchanged.
  - Current scope: six occurrences in six records: r000657 advice and r000662 advise in part-007.txt; r010091 counselling in part-107.txt; r020065 guidance in part-219.txt; r038114 recommendation in part-406.txt; r047425 tip in part-512.txt. Shard paths are relative to dictionary/entries/.
  - Test the complete example under the intended LLA exponent and preserve the neighboring `tip on` material. Do not replace arbitrary occurrences of `ti`.

- [x] 2. Restore the missing symbol in the backslash definition.
  - Confirmed: r002946 backslash, part-029.txt, contains `a line () used in writing to separate words, numbers, or letters`. The parentheses should contain a literal backslash: `(\)`.
  - Fixed eight occurrences in six records: the main backslash definition plus seven Thesaurus copies in r001420 ampersand (part-014.txt), r001556 angle brackets (part-015.txt), r002434 asterisk (part-024.txt), r002946 backslash (part-029.txt), r037133 punctuation mark (two copies, part-394.txt), and r042674 slash (part-456.txt). This is a local source finding; no specific forum report was verified.
  - Test the literal symbol in the intended definition, including preservation through TXT/MDX packing. Check reader rendering; avoid escaping it into a different displayed sequence.

- [x] 3. Correct `you're news comes` in the repeated LLA example.
  - Additional local finding, confirmed: use possessive `your` in `your news comes`; leave the remaining sentence unchanged.
  - Current scope: eight occurrences in seven records: r029675 moment in part-314.txt; r032447 opportune and r032448 opportunely in part-343.txt; r047324 time (two occurrences), r047345 timely, and r047384 timing in part-511.txt; r051412 well-timed in part-551.txt.
  - Check both copies in time and assert the example belongs to the intended timing expression. Do not globally replace `you're`.

- [ ] 4. Correct the Etonian derivative and investigate its lookup key.
  - Confirmed: r015321 Eton in part-166.txt and r022361 ian in part-243.txt display the derivative as `ian`, although its pronunciation is for Etonian.
  - `lookup` finds `ian` but no `Etonian` key. Correcting display text alone will not establish lookup by the intended spelling.
  - Inventory body text, incoming references, and derivative navigation. Treat the body correction and key/alias design as separate acceptance criteria. Preserve both records and their IDs; do not rename a key or edit the manifest under the ordinary body-fix workflow.
  - Test both displayed derivatives, then verify lookup and navigation in the reader after a separately agreed key/alias solution.

- [x] 5. Correct Pennsylvania Dutch and remove its misspelled duplicate.
  - Corrected the adjective in r034060 Pennsylvania Dutch, part-361.txt.
  - At the user's explicit request, deleted r034068 Pennysylvania Dutch from the source and active manifest records. The two bodies were identical after spelling correction. No incoming references to the erroneous key were found.
  - The manifest retains the removed record's original metadata under removed_records. Other IDs, order, shard assignments and imported source metadata are unchanged. Active count is now 52,745.
  - Tests cover correct lookup, the adjective, preserved definition/audio/anchor, and absence of the erroneous key. Reader verification remains separate.

- [ ] 6. Investigate missing spelling-variant lookup paths.
  - Confirmed manifest results: no keys for judgement, judgemental, judgementally, judgmentally, or theater. Keys exist for judgment (r024840, part-266.txt), judgmental (r024841, part-266.txt), and theatre (r046914, part-505.txt).
  - A missing key is not proof that every reader fails to find the word. Inspect variant/run-on content and test each spelling in the actual reader first.
  - Identify the correct target record or sense for each missing lookup. Inventory further variants only after these reported cases are understood; do not import an external variant list blindly.
  - Any new aliases or keys need a separate design consistent with the fixed-manifest contract. Test target accuracy, duplicate preservation, and existing lookup behavior.

- [ ] 7. Investigate reported broken or placeholder cross-references.
  - Source audit completed on 2026-11-11; no dictionary changes made. The embedded faq-index (part-176.txt:5452) explicitly lists route/paper route and cousin/second cousin as the two unlinked references. A specific forum report was not verified.
  - Confirmed: r039720 route (part-425.txt:7733) displays paper route in spans without a link. No paper route key exists, but r033387 paper round (part-353.txt) explicitly includes paper route as its American English variant. Linking the existing label to paper round is supported by local content.
  - Confirmed: r010197 cousin (part-108.txt:14390) displays second cousin without a link. No second cousin key or standalone definition was found in the corpus; an example in turn is not a definition. Do not link it to first cousin or invent a target.
  - Confirmed: exactly six instances of the placeholder cross-reference "see Thesaurus box on 000000": honest (part-237.txt:14440), put (part-396.txt:5331), say (part-432.txt:6273), serious (part-442.txt:17525), strong (part-484.txt:1458), tell (part-502.txt:7897). None contains a destination link; the bundled JS does not create one.
  - Each of those six records contains relevant Thesaurus material and a tail-box anchor: honest_s13, put_s30, say_1_s93, serious_s12, strong_s30, tell_s57 (all prefixed with 6504937708254a64972bf4d4ccdfcc9d_). These are viable local navigation targets, not proof of the original placeholder's intended destination. The honest box includes the relevant "not hiding the truth or the facts" subsection.
  - Reader UI behavior and original-publisher destinations remain unverified. Official online pages could not be retrieved. A repair must test the chosen target and preserve surrounding valid references, especially tell's existing explain/reveal links.

- [ ] 8. Remove the extra separator in the disaster collocation.
  - Confirmed: r012605 disaster, part-135.txt, has `something is a complete/total/disaster`; the intended grouping is `something is a complete/total disaster`.
  - Preserve the slash separating the two alternative adjectives. Test the complete collocation and its neighboring example, rather than applying a global slash cleanup.

- [ ] 9. Investigate afternoon collocation-label capitalization.
  - Forum candidate: the label should distinguish the headword from the uppercase grammatical category, `afternoon + NOUN`.
  - UNVERIFIED: current markup and the total number of similar cases have not been checked. Compare the screenshot, source classes, and reader output before choosing a text or CSS fix.
  - Keep any initial fix local. Do not normalize capitalization throughout the corpus.

- [ ] 10. Investigate triumph homograph numbering/order.
  - Forum candidate: the displayed homograph numbers/order appear reversed.
  - UNVERIFIED: intended mapping of each number to its part of speech, anchor, and navigation target needs confirmation.
  - Inspect the reader before editing. Test that labels and destinations agree; do not reorder manifest records to repair display order.

- [ ] 11. Investigate repeated derivative presentation.
  - Forum examples: thousandth and Canadian; its historical list contains 76 candidates plus Christ/thought. This is not a confirmed current-corpus count.
  - Distinguish a copied parent entry, a derivative with multiple parts of speech, and an independent headword entry. Repeated material may be intentional and must not be deleted solely because it looks similar.
  - Start with the two examples, inspect navigation and reader output, then inventory the remaining forum candidates. Preserve meaningful senses and fixed record identities.

- [ ] 12. Investigate unwanted blank lines and thesaurus line breaks.
  - Forum candidates: action for unwanted blank lines; Billboard, ad, and hurricane for thesaurus material that does not start on the intended line. Historical references: posts 11 and 262; the blank-line report cites 155 cases.
  - UNVERIFIED: current counts and rendering causes are not established. Reproduce representative cases before collecting a corpus-wide candidate list.
  - Source body LFs are formatting only and disappear during merge. Adding or removing them is not a reader-layout fix. Inspect HTML/CSS and preserve meaningful spaces.

- [ ] 13. Investigate the age formatting report and entry-navigation labels.
  - Forum references: age screenshot and posts 83/93; the historical report suggests more than 300 similar cases. The exact defect and current scope still need screenshot/source comparison.
  - Separately inspect the navigation-button display discussed in post 5. Avoid combining a global CSS change with an unrelated content fix.
  - UNVERIFIED: neither issue has been reproduced in the reader. Inconsistent part-of-speech display for has/stuck versus gone/saw is reported as matching the source; do not automatically add labels.

- [ ] 14. Rule 69: investigate the leading slash immediately after `<span class="lexvar">`.
  - Historical local changelog: 3,358 replacements, not included in the 2024.02.02 release. Recount against the current corpus before applying.
  - Example: `<span class="lexvar">/center on</span>` becomes `<span class="lexvar">center on</span>`.
  - Deferred punctuation cleanup. Check surrounding separators and reader rendering before bulk repair; do not remove slashes elsewhere.

- [ ] 15. Investigate trailing space in `class="verb_form "`.
  - Examples: r000078 abase and r000079 abate. Most tense rows have the trailing space, while Future Simple uses `class="verb_form"`.
  - Defer this formatting-only cleanup. First count affected templates and determine whether the space causes any actual CSS/reader problem.
  - Any bulk repair needs a focused exact-change review and CSS impact checks. Do not normalize other attributes or body whitespace.

- [ ] 16. Resolve disputed content reports before proposing edits.
  - crumble: current text contains the one-quarter quantity in the goat's-cheese example. The forum reports a different quantity in audio; audio was not checked locally. Consult reliable text/audio evidence before deciding which is wrong. Do not change a valid quantity merely because audio is harder to edit.
  - fulfil: the forum questions `prophesy` in a noun position. Verify the exact current phrase and publisher evidence before accepting a correction.
  - Hegira calendar: the reported pronunciation/display issue requires comparison with the cited sources and screenshot. Do not guess a replacement transcription.
  - These items remain evidence-gathering tasks, not approved replacements.

- [ ] 17. Keep audio/MDD issues in a separate deferred backlog.
  - Forum examples include accurate, act, alacrity, administration, keep, and win, plus a historical list of missing-audio occurrences. Counts and recordings have not been rechecked against the selected MDD.
  - Distinguish a missing file, an incorrect sound reference, a recording error, and a text/audio disagreement. A body reference fix and an MDD replacement have different scopes.
  - Preserve the current MDD and its recorded hashes. Investigate provenance and verify playback before proposing resource changes; do not rewrite correct definitions or examples to match a faulty recording.

## Version date

`version.txt` is tracked in Git and contains one date, for example `2026.11.10`. It controls the output folder version and MDX CreationDate (`2026-11-10`). Log filenames use the same version date; log headers retain the actual run timestamp. Missing, malformed or impossible version dates fail the build, including builds with explicit --output.

When accepting dictionary content or resource changes for release, update version.txt to that content-change date and review it with the fix. Do not update it merely for a rebuild, a documentation/test change or an unrelated tooling change. Builds never update it automatically. Multiple fixes on one date share that version; use a fresh --output to preserve earlier builds. Stable CreationDate removes a time-dependent hash difference but does not alone prove byte-identical packing across toolchain changes.

## Accepted MD5 checksums

`md5.txt` stores the latest explicitly accepted build hashes. Names are relative to the output directory, so changing its versioned directory name does not cause a mismatch. Keep the MDX basename LDOCE6EnEn.mdx when selecting a different output directory. All files in that directory participate, including an MDD if present.

Ordinary `python run.py --build` compares against md5.txt after tests, packing, read-back and resource copying. A missing/invalid snapshot or any mismatch returns a nonzero exit code. Generated artifacts remain available for inspection; the previous snapshot is preserved.

For reviewed content/resource changes, update version.txt as appropriate, then explicitly accept the new hashes:

```bash
python run.py --build --update-md5
# If this version already has outputs, choose a fresh directory:
python run.py --build --update-md5 --output build/reviewed-fix/LDOCE6EnEn.mdx
```

This flag accepts new output hashes; use it only after reviewing the intended change. Tests and read-back still run and must pass. It never repairs a failed test or round-trip by changing the snapshot. Review md5.txt together with the source/version diff. Do not use --update-md5 merely to silence an unexplained mismatch. The root file can also be checked from an output directory using `md5sum -c /d/freemdict/LDOCE6EnEn/md5.txt`.
