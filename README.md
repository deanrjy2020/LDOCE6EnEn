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
2. Verify according to risk: simple, unambiguous text corrections need corpus occurrence checks, context review, and an exact diff. Higher-risk changes need a focused regression test in tests/test_*.py, reused when available, with fail-before/pass-after verification.
3. Run:

```bash
python run.py --build
```

Build runs all test suites, merges the current shards into a TXT (kept next to the MDX), packs MDX, and reads it back to compare all records. It never reuses an old TXT and does not require an old TXT, --baseline, or --allow.
Header settings come from the tracked text file config/mdx-header.xml. The original MDX and merged TXT are not needed for daily builds. A missing header config is an error; --no-reference explicitly opts out. CreationDate uses the fixed date in version.txt (also with --no-reference).
Default output folder is `build/LDOCE6EnEn_vYYYY.MM.DD/`, using the version date in version.txt, for example `build/LDOCE6EnEn_v2026.11.10/`. It holds LDOCE6EnEn.mdx, the merged .txt with the same name, and the resources below. Existing files (MDX or TXT) are protected, including another build of the same version; choose a new --output, for example `python run.py --build --output build/fix-002/LDOCE6EnEn.mdx` (TXT: build/fix-002/LDOCE6EnEn.txt). Explicit --output paths are used as given.
After a successful build and resource copy, the command prints the MD5 of every file in the output directory, including nested resources, in `hash *path` format. Paths under the repository are relative to its root; external Windows paths use Git Bash drive syntax. MDD files are not copied automatically, but an MDD already in the output directory is included in the checksum listing.
Every --build also saves its complete stdout/stderr, including tests, packing and errors, to `build/log_vYYYY.MM.DD.txt` while displaying it in the terminal. For example: `build/log_v2026.11.10.txt`. A new attempt for the same version overwrites that version's log, even if the attempt fails. After printing MD5 values, --build compares every output file with the tracked root md5.txt. Changed, missing or extra files fail the command without changing md5.txt.
Merge is internal, not a CLI command. Tests and read-back cannot guarantee semantic correctness or reader rendering. The user checks affected entries in Eudic before accepting the fix; do not automatically attempt reader UI automation.

## Resources

dictionary/resources/ holds LDOCE6EnEn.css, .js and .jpg (cover). The CSS/JS filenames must match the references in the entry bodies. After a successful build, every file there is copied next to the MDX with the same name and relative path. A missing directory or a differing destination resource stops the build before merging. Identical resources can be reused. The MDD (audio, images) is not tracked by Git. Place LDOCE6EnEn.mdd next to LDOCE6EnEn.mdx when deploying. Its size and SHA-256 are recorded in config/mdd.json. Do not rename internal resource paths or extract the archive into Git. Keep a separate backup of the MDD.

## TODO

Work from top to bottom: confirmed content errors first, lookup/navigation next, formatting later. Items requiring additional evidence remain deferred even if they concern content. This list records work, not permission to change keys, manifests, or the MDD.

Source: [forum bug list and discussion](https://forum.freemdict.com/t/topic/24705). Source checks below were performed on 2026-11-11. Forum counts are historical unless explicitly marked as confirmed locally. Reader behavior and publisher wording have not been independently verified in this pass. The `get off` definition is already fixed; see [CONTENT_ISSUES.md](docs/CONTENT_ISSUES.md).

For each accepted fix, use `lookup` for every affected key, check repeated content across records, apply the risk-based test policy above, and complete the workflow in [MAINTENANCE.md](docs/MAINTENANCE.md). Preserve surrounding examples, attributes, anchors, whitespace, entities, and unrelated content. Update version.txt only when the user explicitly requests a version bump. Use a fresh build output with --update-md5 only for the reviewed change. Leave reader checks for layout, navigation, or audio changes to the user; do not automate Eudic unless explicitly requested.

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

- [x] 4. Correct the Etonian derivative and investigate its lookup key.
  - Corrected: r015321 Eton in part-166.txt and r022361 Etonian in part-243.txt displayed the derivative as `ian`. Both are now corrected to `—Etonian`.
  - Corrected key and anchor: r022361 key corrected from `ian` to `Etonian`, and anchor corrected from `LDOCE6_ian_1` to `LDOCE6_Etonian_1`. Shard position and record ID preserved.
  - Regression test: `EtonianDerivativeH01Tests` in `tests/test_dictionary_content.py`.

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

- [x] 8. Remove the extra separator in the disaster collocation.
  - Fixed: r012605 disaster, part-135.txt, now reads `something is a complete/total disaster`. A full-corpus scan found one occurrence of the erroneous phrase.
  - Preserved the slash between the alternative adjectives and the neighboring parade example. This simple punctuation correction uses context review and exact-change checks under the risk-based test policy, without a new permanent test.

- [ ] 9. Investigate afternoon collocation-label capitalization.
  - Forum candidate: the label should distinguish the headword from the uppercase grammatical category, `afternoon + NOUN`.
  - UNVERIFIED: current markup and the total number of similar cases have not been checked. Compare the screenshot, source classes, and reader output before choosing a text or CSS fix.
  - Keep any initial fix local. Do not normalize capitalization throughout the corpus.

- [x] 11. 派生词条重复内容已分类处理.
  - 已修正 41 条完全重复的记录: 每条保留一份完整 parent 正文, 删除重复副本及外层派生词跳转入口. 保留全部词性, 释义, 例句和资源路径, 不修改 manifest. 详见 release_notes.txt 和 docs/VALIDATION.md.
  - 其余 37 个候选经重新核对, 没有上述精确重复区块, 已归入 [Won't fix 第 4 项](#4-派生词及相关词条的组合展示), 保留现状. 本项完成的是分类与自动化修改; 修正后的 Eudic 显示仍待用户检查.

- [ ] 12. Investigate unwanted blank lines and thesaurus line breaks.
  - Forum candidates: action for unwanted blank lines; Billboard, ad, and hurricane for thesaurus material that does not start on the intended line. Historical references: posts 11 and 262; the blank-line report cites 155 cases.
  - UNVERIFIED: current counts and rendering causes are not established. Reproduce representative cases before collecting a corpus-wide candidate list.
  - Source body LFs are formatting only and disappear during merge. Adding or removing them is not a reader-layout fix. Inspect HTML/CSS and preserve meaningful spaces.

- [x] 13a. 修正 age collocation 例句的重复词.
  - 2026-11-12 修正 `living to to the age of 80` 为 `living to the age of 80`. 涉及 5 条记录共 10 处: r000794 age (2), r018888 get (1), r026719 live (3), r033596 particular (2), r037927 reach (2). 保留同一 collocation 下的相邻例句和其他内容.
  - [论坛 83 楼](https://forum.freemdict.com/t/topic/24705/83)所述是重复词错误, 不是 age 排版问题. 历史 300 多处是重复词候选数量, 未验证为当前错误总数, 不能全局删除相邻重复词.

  - Reviewed repeated-text corrections are complete. Deferred cases and valid repetitions are retained in [REPEATED_TEXT_REVIEW.md](docs/REPEATED_TEXT_REVIEW.md).

- [ ] 13b. entry-navigation 空标签暂缓处理.
  - [论坛 5 楼](https://forum.freemdict.com/t/topic/24705/5)的 A 导航第二项确实没有文字, 对应 amp/amps 缩写区块. 问题来自 source 中的空链接标签, 不是 CSS 隐藏词头. 本次不修改导航标签, 不给正文臆造词性.
  - UNVERIFIED: Eudic 显示由用户检查. has/stuck 与 gone/saw 的词性显示差异另行保留, 不自动补标签.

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

## Won't fix

记录已决定不修复的问题, 每个问题单独编号, 后续按同一格式追加. shard 路径均相对于 `dictionary/entries/`.

### 1. 两处 cross-reference 缺失链接

来源: 原 TODO 7, 2026-11-11 source audit. 内置 faq-index (`part-176.txt:5452`) 已记录这两处问题. 当前决定保留原状.

- `route` 中的 `paper route` 没有链接.
  - 位置: r039720 route, `part-425.txt:7733`.
  - 词典没有 `paper route` key. r033387 paper round (`part-353.txt`) 明确将其列为 American English variant, 可作为候选目标.
- `cousin` 中的 `second cousin` 没有链接.
  - 位置: r010197 cousin, `part-108.txt:14390`.
  - 未找到 `second cousin` key 或独立释义. `turn` 中只有例句, 不能替代释义. 不将其链接到 `first cousin`, 也不臆造目标.

对应的具体 forum report 未核实. UNVERIFIED: reader UI 行为尚未验证. 若以后重新处理, 必须验证所选目标并保留周围有效链接.

### 2. 六处 Thesaurus placeholder cross-reference

来源: 原 TODO 7, 2026-11-11 source audit. 六处 `see Thesaurus box on 000000` 当前均保留原状.

- 位置: honest (`part-237.txt:14440`), put (`part-396.txt:5331`), say (`part-432.txt:6273`), serious (`part-442.txt:17525`), strong (`part-484.txt:1458`), tell (`part-502.txt:7897`).
- 这六处都没有目标链接, 随附 JS 也不会生成链接. 各记录虽有相关 Thesaurus 内容和 tail-box anchor, 但不能据此确认原 placeholder 的预期目标.
- 候选 anchor 分别为 `honest_s13`, `put_s30`, `say_1_s93`, `serious_s12`, `strong_s30`, `tell_s57`, 均带前缀 `6504937708254a64972bf4d4ccdfcc9d_`. honest 的 box 包含相关的 `not hiding the truth or the facts` 部分.

官方在线页面未能获取. UNVERIFIED: reader UI 行为和原出版方的链接目标尚未验证. 若以后重新处理, 必须验证所选目标并保留周围有效链接, 尤其是 tell 已有的 explain/reveal 链接.

### 3. triumph 的 homograph 显示顺序

来源: 原 TODO 10, 2026-11-11 source 和 MDX 扫描. 决定不调整显示顺序, 保留现状.

- 位置: r048333 triumph, `part-522.txt`. 当前先显示 `triumph 2 verb`, 再显示 `triumph 1 noun`.
- 编号与原始 anchor 一致: verb 对应 `triumph_2`, noun 对应 `triumph_1`. 两个 navigation 标签均指向对应词性, 未发现缺失目标或重复 anchor. 这是区块排列问题, 不应直接交换编号.
- 当前 MDX 的 MD5 为 `47948828f15228e443a0dd2edd1a16f4`, 与已接受的 snapshot 一致. 扫描全部 52,745 条记录和 59,528 个主标题, 在 3,813 组同一 headword 的多编号标题中, 只有 triumph 出现编号逆序. source 扫描结果相同.
- 扫描范围是同一记录内同一 headword 的主标题编号顺序, 不能据此排除其他 layout 或 navigation 问题. r048332 Triumph 是独立的 trademark 记录, 不受影响.

UNVERIFIED: 未做实际 reader 检查, 官方页面和论坛截图未能获取. 本项不修改正文, anchors 或 manifest.

### 4. 派生词及相关词条的组合展示

来源: 原 TODO 11. 2026-11-12 重新通过 lookup 和 source 核对, 论坛原有 76 个候选中有 35 个不属于完全重复, 加上另列的 Christ 和 thought, 共 37 个. 以下清单是这批已核对候选的完整范围, 不是全库此类展示方式的总数.

决定保留现状, 不删除这些记录中的 parent 或相关词条区块. 它们与已修正的 41 条不同: 排除外层 navigation 和末尾 script 后, 同一记录内没有两个逐字相同的正文区块. 精简这些区块属于展示策略调整, 当前没有足够依据把它们作为同一种内容错误批量删除.

- Canadian 包含 Canada 介绍及 Canadian 的独立 adjective/noun 释义, 后两块都有独立发音.
- Congolese 包含两个不同国家的内容; -ically 包含 -ic 和 -ical; Christ/thought 各有不同用途的区块. 不能把全部 37 项统称为重复 parent 正文.
- 下表只概括主标题和词性, 不表示已验证每条释义, audio 或 navigation 都没有问题. 若以后发现具体正确性错误, 单独分析修复, 不套用统一删除规则.

| 词条 | 当前区块组成 |
| --- | --- |
| `agonizing` | `agonize` ( verb), `agonizing` ( adjective) |
| `booze` | `boozing` ( noun), `booze` ( noun), `booze` ( verb) |
| `Canadian` | `Canada`, `Canadian` ( adjective), `Canadian` ( noun) |
| `Cantonese` | `Canton`, `Cantonese` ( noun) |
| `chap` | `chap` ( noun), `chapped` ( adjective) |
| `Christ` | `Christ`, `Christ` ( interjection) |
| `Congolese` | `Congo, Republic of`, `Congo, the Democratic Republic of` |
| `Congregational` | `Congregational` ( adjective), `Congregationalism` ( noun) |
| `Dominican` | `Dominica`, `Dominican` ( noun) |
| `fiddling` | `fiddler` ( noun), `fiddling` ( adjective) |
| `first class` | `first class` ( noun), `first-class` ( adjective) |
| `Georgian` | `Georgia`, `Georgian` ( adjective) |
| `-ically` | `-ic` ( suffix), `-ical` ( suffix) |
| `jeering` | `jeer` ( verb), `jeering` ( adjective) |
| `laminate` | `laminate` ( noun), `laminated` ( adjective) |
| `Liberal Democrat` | `Liberal Democrat` ( noun), `Liberal Democrats` ( noun) |
| `Londoner` | `London`, `Londoner` ( noun) |
| `longing` | `longing` ( noun), `longingly` ( adverb) |
| `Methodism` | `Methodism` ( noun), `Methodist` ( noun) |
| `monster` | `monstering` ( noun), `monster` ( noun), `monster` ( adjective) |
| `offshore` | `offshore` ( adjective), `offshoring` ( noun) |
| `posture` | `posture` ( noun), `posturing` ( noun) |
| `second class` | `second class` ( noun), `second-class` ( adjective) |
| `sequence` | `sequence` ( noun), `sequencing` ( noun) |
| `sixteenth` | `sixteen` ( number), `sixteenth` ( noun) |
| `snorkel` | `snorkel` ( noun), `snorkelling` ( noun) |
| `streaming` | `stream` ( verb), `streaming` ( noun) |
| `Swiss` | `Switzerland`, `Swiss` ( adjective), `Swiss` ( noun) |
| `thatch` | `thatch` ( noun), `thatched` ( adjective) |
| `thought` | `thought`, `thought` ( noun) |
| `trouser` | `trouser` ( verb), `trousers` ( noun) |
| `twelfth` | `twelfth` ( noun), `twelve` ( number) |
| `umpteenth` | `umpteen` ( det), `umpteenth` ( adjective) |
| `Unionism` | `Unionism` ( noun), `Unionist` ( noun) |
| `Venetian` | `Venetian` ( noun), `Venice` |
| `wearable` | `wear` ( verb), `wearable` ( noun) |
| `wrinkly` | `wrinkle` ( noun), `wrinkly` ( noun) |

UNVERIFIED: 未做实际 Eudic 检查, 未逐项验证全部跨记录引用和发音. Reader 检查由用户完成. 本次仅整理文档, 不修改这 37 条正文或 manifest.

### 5. Hegira calendar 音标破损为占位符点号 (N012)

来源: CONTENT_AUDIT_PLAN.md N012, 对应历史队列 H16. 决定不修复, 保留原状.

- 位置: r021035 Hegira calendar, `part-231.txt:1699`.
- 当前原文音标: `ˌ... ˈ...,.ˌ.. ˈ...` (占位符点号, 全库唯一一处).
- 音频文件存在: `sound://hwd/bre/5/p028-000005954.mp3`.
- 不修复原因: 替换为正确 IPA 需要出版方原文作为依据. 主词条 Hegira 音标 `/ˈhedʒərə, hɪˈdʒaɪrə/` 可参考, 但 "Hegira calendar" 组合音标未能从可靠来源核实, 不在缺乏证据的情况下自行填写.

### 6. beautiful 词条中的 visions visions 句式 (N006)

来源: CONTENT_AUDIT_PLAN.md N006, 对应历史队列 H08. 决定不修改正文, 保留现状.

- 位置: `part-036.txt` (行 6684, 7484) 及 `part-558.txt` (行 1313), 共 3 处: `the most wonderful visions visions of a beautiful house...`.
- 不修复原因: 原句具有修辞复叠或标点脱落特征, 在未确定原作者原本标点设计之前不擅自删改单词. 备选方案记录如下:
  • 方案一：保留原意并修正标点（最自然、有文学感）"But before she died, she had the most wonderful visions—visions of a beautiful house, and of her deceased grandmother." (利用破折号引出具体内容，增强情感张力，适合故事或回忆录语境。)
  • 方案二：删去重复词（最简洁、标准）"But before she died, she had the most wonderful visions of a beautiful house and her deceased grandmother." (直接去掉多余的 "visions"，句式最紧凑清晰。)
  • 方案三：加强排比节奏（更具画面感）"But before she died, she had the most wonderful visions: a beautiful house, and her deceased grandmother." (用冒号总起，让幻象的具体画面更突出。)

### 7. bathtub 例句中的口语重复与残句 (N006)

来源: CONTENT_AUDIT_PLAN.md N006, 对应历史队列 H05. 决定不修复, 保留原状.

- 位置: r003444 bathtub, `part-034.txt:19139`: `She got it her or she was in the or she was in the bathtub.`.
- 不修复原因: 朗文官网在线页面存在完全一致的文本; 该例句本身包含口语残句与语病 (`She got it her...`), 属于录音语料直接转录, 保留原貌.

### 8. right 与 motorist 例句中的口语重复强调 (N006)

来源: CONTENT_AUDIT_PLAN.md N006, 对应历史队列 H07, H09. 决定不修复, 保留原状.

- 位置:
  - right: `part-420.txt:3359`, `part-544.txt:11797`: `Walk right at it and threaten to embrace it embrace it if you must.`.
  - motorist: `part-318.txt:10873`, `part-356.txt:11400`: `And there he was he was held up and shown to passing motorists.`.
- 不修复原因: 口语重复 (`embrace it embrace it`, `he was he was`) 属于口语强调或语流停顿/重启, 符合真实语料特征, 不作机械剔除.

### 9. homicide 简明释义标为 "murder" (N001)

来源: CONTENT_AUDIT_PLAN.md N001. 决定不修复, 保留原状.

- 涉及记录: 6 records, 共 7 处: `assault` (part-023.txt:9273), `crime` (part-111.txt:18093/19097), `homicide` (part-237.txt:9123), `mugging` (part-320.txt:14713), `murder` (part-321.txt:12765), `rape` (part-401.txt:20567).
- 当前原文: 在 `violent crimes` 学习分类中，`homicide` 简明释义为 `<span class="def">murder</span>` (带有 `law` 标签).
- 不修复原因: 属于学习型词典面向非母语学习者做简明同义词映射的编纂取舍，同类学习词典（如剑桥）亦有相同定义做法，且朗文正文在 LLA 区块已有完整的准确释义 `crime of killing someone`，非排版损坏，不自行改写。

### 10. bawl 等词条例句中的 "Stop, bawling," 标点 (N002)

来源: CONTENT_AUDIT_PLAN.md N002. 决定不修复, 保留原状.

- 涉及记录: 9 records, 共 10 处: `bawl` (part-035.txt:3086), `cry` (part-114.txt:16349/17610), `sniffle` (part-461.txt:2238), `snivel` (part-461.txt:4311), `sob` (part-462.txt:2853), `tear` (part-500.txt:17174), `water` (part-547.txt:5991), `weep` (part-549.txt:20572), `whimper` (part-552.txt:16906).
- 当前原文: `"Stop, bawling," Dad said crossly, "and come over here."`
- 不修复原因: 属于文学对话语境中的语气与口语停顿标点风格，缺乏出版方勘误依据证明其为排版错漏，不擅自修改对话语气标点。

### 11. constituent 等词条例句中 salt 成分事实性疑点 (N004)

来源: CONTENT_AUDIT_PLAN.md N004. 决定不修复, 保留原状.

- 涉及记录: 9 records, 共 10 处: `bit` (part-042.txt:20222), `component` (part-093.txt:7336), `constituent` (part-099.txt:8027), `ingredient` (part-253.txt:13054), `part` (part-355.txt:11512/13417), `piece` (part-367.txt:9450), `portion` (part-377.txt:20062), `section` (part-438.txt:11786), `segment` (part-439.txt:9185).
- 当前原文: `Magnesium and sodium are the main constituents of salt.`
- 不修复原因: 属于原书语料中的事实性常识疑点（可能泛指天然海盐/矿物盐成分），在缺乏出版方官方勘误或原书改版依据前，不自行改写例句科学内容。

### 12. lock 词条例句中的口语转录残句 (H04)

来源: CONTENT_AUDIT_PLAN.md H04. 决定不修复, 保留原状.

- 位置: `part-287.txt:14876`, `part-287.txt:16587` (2 处同源例句, 词条 `lock`).
- 当前原文: `But in September Ninety Ninety two of these the pins hadn't been locked back into place.`
- 不修复原因: 属于真实口语录音转录中的语流口误复叠与残句结构 (`two of these the pins`), 保留语料原貌, 不作主观裁剪.

### 13. like 词条例句中的口语停顿重复 (H06)

来源: CONTENT_AUDIT_PLAN.md H06. 决定不修复, 保留原状.

- 位置: `part-283.txt:5288` (词条 `like`).
- 当前原文: `It was like this is this is the look of puzzlement.`
- 不修复原因: 属于口语叙述中的语流停顿与句式重启 (`It was like, this is, this is...`), 符合口语真实语料特征, 保留现状.

### 14. rule 词条例句中的双重否定强调 (H10)

来源: CONTENT_AUDIT_PLAN.md H10. 决定不修复, 保留原状.

- 位置: `part-426.txt:16050, 17379`, `part-478.txt:16352, 16516` (共 4 处同源例句, 词条 `rule` 等).
- 当前原文: `...to the rules, and then suggested afterward it would not not.`
- 不修复原因: 句子具有双重否定含义（“建议之后不会不遵守规则”），删除一个 `not` 会完全逆转句意，属于合法口语语法现象，保留原状.

### 15. soppy 词条中的乐队名 (H11)

来源: CONTENT_AUDIT_PLAN.md H11. 决定不修复, 保留原状.

- 位置: `part-465.txt:868` (词条 `soppy`).
- 当前原文: `Really we think Bob Mould and Sugar Sugar are soppy and silly.`
- 不修复原因: 对应美国另类摇滚音乐人 Bob Mould 及其乐队 Sugar，语境属口语叠词或特定乐队昵称，非无意义拼写损坏，保留原状.

### 16. Mirror, The 词条释义机械重复冠词 the The (N013)

来源: S1 全库释义深度扫描 (CONTENT_AUDIT_PLAN.md N013). 决定不修复, 保留原状.

- 位置: `part-311.txt:21608` (词条 `Mirror, The`, r029324).
- 当前原文: `<span class="def">another name for the <span class="bookfilm">The Daily Mirror</span></span>`
- 不修复原因: 属于内嵌 `<span class="bookfilm">` 书报专名完整保留专有名词定冠词 `The Daily Mirror` 与外层引导词 `for the` 的结构重叠，为既有标记层级特征，决定不修改正文，保留原状.

### 17. human habitation 释义中的 live in or have lived in in the past (N014)

来源: S1 全库释义深度扫描 (CONTENT_AUDIT_PLAN.md N014). 决定不修复, 保留原状.

- 位置: 共 8 处: r002079 `area`, r020231 `habitation`, r022113 `human`, r023500 `inhabit`, r023501 `inhabitable`, r031908 `occupied`, r035638 `populate`, r038806 `residential`.
- 当前原文: `<span class="def"> use this about a place that humans live in or have lived in in the past</span>`
- 不修复原因: 语法结构为 `a place that [humans live in] or [have lived in] [in the past]`，前一个 `in` 属于短语动词 `live in` 的介词悬空，后一个 `in` 属于时间状语 `in the past`，两层语法结构各自完整合法，并非机械误重复，保留原状.

### 18. 字母词条 B 第 4 义项释义中的第一句前件描述 (N015)

来源: S1 全库释义深度扫描 (CONTENT_AUDIT_PLAN.md N015). 决定不修复, 保留原状.

- 位置: `part-028.txt:13013` (词条 `B`, r002845, sense 4).
- 当前原文: `<span class="def"> used to refer in a short way to one of two different things or people. You can call the first one A</span>: <span class="example">...the advantages and disadvantages of choosing product A or B</span>`
- 不修复原因: 朗文原版编纂者在解释词头 B 时，采取了以 A 作为前置参照的表述方式（隐含其后第二项即为 B），并非数据传输截断损坏；且无权威出版物原文明确依据之前不自行臆造改写，决定保留原状.

### 19. puree, puree 畸形词头保留原状

来源: report.md 第 4 项 (KEY CHANGE). 决定不修改 key, 保留原状.

- 位置: `part-395.txt:6365` (词条 `puree, puree`, r037174).
- 现状: 原词头为 `purée, puree` (动词词条), 在历史去重音折叠时变成了重复词头 `puree, puree`. `puree` (名词词条, r037173) 存在于 `part-395.txt:5582`.
- 不修复原因: 依据词典维护规范, 默认仅修改 HTML 正文, 保持原始 manifest, keys, record IDs 与分片边界不变. 修改 key 属于 KEY CHANGE, 破坏 baseline key 契约. 决定保留现状, 不作修改.

### 20. Zuni, Zuni 畸形词头保留原状

来源: report.md 第 4 项 (KEY CHANGE). 决定不修改 key, 保留原状.

- 位置: `part-565.txt:10578` (词条 `Zuni, Zuni`, r052741).
- 现状: 原词头为 `Zuni, Zuñi`, 去重音折叠后变为 `Zuni, Zuni`. 词典中已存在 `Zuni` (r052740, `part-565.txt:10567`), 且两记录正文内容一致.
- 不修复原因: 依据词典维护规范, 保持原始 manifest, keys, record IDs 不变. 修改 key 属于 KEY CHANGE, 破坏 baseline key 契约. 决定保留现状, 不作修改.

### 21. 词典正文与例句中标点符号前的空格 (Space before punctuation)

来源: report.md 第 5 项与第 6 项. 决定不批量修改, 保留原状.

- 规模: 词典正文共 14,354 处出现, 分布于 4,666 个词条 (1,924 组 distinct contexts); 语料库例句列表 (`<ul class="exas">`) 共 32 处.
  - 标点分布: `,` (13,318 处), `:` (877 处), `.` (110 处), `;` (25 处), `!` (13 处), `?` (11 处).
- 现状与成因: 空格多跟在原印刷版中加粗词条/短语之后（如 `quarrel , they argue`、`quiet , there is` 等）, 且在 HTML 中常跨节点分布（如 `</span> ,` 或 `quiet </span>,`）. 此外 `:` 等冒号排版包含 Thesaurus 既有结构体例, 语料库例句属原始引文数据.
- 不修复原因: 涉及超万处跨 HTML 标签节点的大规模文本修改, 风险极高且易误伤周围标签和既有排版结构. 决定保留原状 (Won't fix).

## Version date

`version.txt` is tracked in Git and contains one date, for example `2026.11.10`. It controls the output folder version and MDX CreationDate (`2026-11-10`). Log filenames use the same version date; log headers retain the actual run timestamp. Missing, malformed or impossible version dates fail the build, including builds with explicit --output.

Update version.txt only when the user explicitly requests a version bump, using the requested date. Content/resource fixes and release preparation do not authorize a bump by themselves. Builds never update it automatically. Multiple fixes may share the same version; use a fresh --output to preserve earlier builds. Stable CreationDate removes a time-dependent hash difference but does not alone prove byte-identical packing across toolchain changes.

## Accepted MD5 checksums

`md5.txt` stores the latest explicitly accepted build hashes. Names are relative to the output directory, so changing its versioned directory name does not cause a mismatch. Keep the MDX basename LDOCE6EnEn.mdx when selecting a different output directory. All files in that directory participate, including an MDD if present.

Ordinary `python run.py --build` compares against md5.txt after tests, packing, read-back and resource copying. A missing/invalid snapshot or any mismatch returns a nonzero exit code. Generated artifacts remain available for inspection; the previous snapshot is preserved.

For reviewed content/resource changes, keep version.txt unchanged unless the user explicitly requests a version bump, then explicitly accept the new hashes:

```bash
python run.py --build --update-md5
# If this version already has outputs, choose a fresh directory:
python run.py --build --update-md5 --output build/reviewed-fix/LDOCE6EnEn.mdx
```

This flag accepts new output hashes; use it only after reviewing the intended change. Tests and read-back still run and must pass. It never repairs a failed test or round-trip by changing the snapshot. Review md5.txt together with the source/version diff. Do not use --update-md5 merely to silence an unexplained mismatch. The root file can also be checked from an output directory using `md5sum -c /d/freemdict/LDOCE6EnEn/md5.txt`.
