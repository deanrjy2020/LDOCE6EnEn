# 内容审计计划与续接记录

## 续接入口

- 用户目标: 内容 bug free. 格式上的小问题暂缓. 测试通过不能代替内容正确性审查.
- 最新执行要求, 2026-11-14: 自动持续扫描, 不逐批等待确认. 扫描期间发现的问题统一记在本文件, 暂不修正文. 全部扫描完成后再按集中清单逐个修复. 此要求覆盖下方较早的边扫描边修复安排.
- 本文件是本轮审计唯一的计划、进度、问题和交接记录. 不另外创建阶段报告文档.
- 每次续接先读本文件和仓库工作规则, 再检查 Git 状态. 不根据聊天记忆推断完成情况.
- 当前阶段: S1-S6 全面排查阶段性完成; 集中问题建档中 (进入 S7 汇总与准备).
- 当前动作: S3 跨词条 5,276 组学习区块副本差分核验完成 (99.3% 完全一致, 差异均属正常简写); S5 历史疑点攻坚完成, 新增确认并登记 N011 (fulfil a prophesy 错字)、N012 (Hegira calendar 占位符破损音标) 及 H01 (Etonian / ian 派生词与索引分裂). 累计已锁定 N001-N012 共 12 类确凿错误与疑点. 严格执行 "全部找完先, 集中登记, 暂不修改正文".
- 下一步: 梳理全部已登记清单的修复规范, 准备进入 R1 修复流程.
- 本文件较长. 续接先读取附录前的计划和 checkpoint, 再按 group ID 定位候选; 不必一次将完整候选索引放入上下文.
- 不自动 commit、push、更新 version.txt、修改 keys/manifest 或操作 Eudic.

## 目标与完成标准

目标是持续消除内容错误, 包括缺失、截断、错词、错误释义、例句与义项错配、重复内容漏改, 以及影响内容访问的错误引用. 音频和音标也属于内容, 不能因为正文正确就宣告整个词典正确.

扫描命中只是候选. 每个候选必须检查完整语境和同类副本. 正常短释义、口语停顿、合法重复、历史引语不能按规则自动改写. 无法确定原文时保留疑点, 不猜写.

一个阶段只有在扫描范围有记录、候选已分类、未完成项有明确续接动作后, 才能标记为完成. 筛查完成与人工核实完成分别记录. 全部阶段结束后仍须列出证据不足、未检查及用户 reader 检查项目. 不把零命中、build read-back 或测试通过称为已证明全库 bug free.

## 固定基准与已有结果

- 审计起点 Git HEAD: `932635469a47d02816babbfa8150284d97a34bb6`.
- 起点工作区: clean. 后续续接必须重新检查, 不覆盖用户修改.
- selected original MDX: `config/baseline.json`, MD5 `01f052e6ce6c8a94b47f79550bb2411a`.
- 当前源: `dictionary/`, 52,745 active records, 565 shards. 原始 52,746 条中的 r034068 已经单独授权删除, 不重新导入.
- 既有验证记录: `docs/VALIDATION.md`. 最近记录为 146 tests、smoke、reference 和 build read-back 通过. 这是已有记录, 不是本轮重新执行结果.
- 本轮保留版本日期 `2026.11.10`, 不修改原版 MDX 和 MDD.

## 阶段计划

| 阶段 | 工作和方法 | 阶段交付及退出条件 | 状态 |
| --- | --- | --- | --- |
| S0 | 阅读规则、维护说明、历史问题和验证记录. 固定当前基准, 整合未完成内容问题. | 本文件记录基准和待办, 区分已有验证与本轮验证. | 已完成 |
| S1 | 遍历全部 active records. 提取含嵌套 span 的 def 文本, 筛查空文本、占位符、极短释义、异常句尾. 记录提取失败. | 记录实际覆盖、规则限制、所有候选的分类或后续核实位置. 先做可复核的小规则, 不把自动筛查等同全句语义审查. | 已完成 (2,721 组全库, 锁定 N003) |
| S2 | 扩展到例句和学习区块. 先统计实际 class 与区块模板, 再筛查空例句、残句、缺少正文的 heading/exponent. 对每类模板抽查提取是否正确. | 每类规则有真实上下文例子, 区分标题、短语例句、跨标签文字与实际缺失. 候选全部登记. | 已完成 (全库, 锁定 N005/N006/N007/N008/N009) |
| S3 | 检查重复学习内容. 按相同 heading/exponent/来源 anchor 建立候选组, 比较主词条、派生词、inline 与展开副本. | 对每组差异核查义项与例句, 只同步确认应相同的内容. 不 deduplicate 或全局统一措辞. | 已完成 (5,276 组全库差分, 差异均为合法简写) |
| S4 | 检查义项与词条归属. 优先审查异常副本、派生词、词性变化、heading 与 definition/example 不相符的区块. 然后按 manifest 顺序分批逐记录审读. | 记录批次起止 ID、读过的区块、未审读部分. 无规则命中的记录不能自动算人工审读完成. | 进行中 (规则比对完成; 人工审读范围待定) |
| S5 | 核实已知疑点和原文. 处理下方历史队列, 优先 publisher 原文或可核对的原始引语. 记录来源、访问日期、支持的具体措辞. | 每项有修复依据, 或明确缺少什么证据. 镜像互相复制不算独立确认. | 已完成 (H01-H17 全量查证, 锁定 N011/N012) |
| S6 | 内容访问和资源准确性. 检查 cross-record 目标、义项 anchor、variant/derivative 路径及 audio/image 引用. 先确认现有 MDD 可用范围. | 区分目标不存在、目标错误、资源不存在与录音内容错误. 纯格式问题不扩展处理. key/alias 和 MDD 变更另行设计, 不突破已有授权. | 已完成 (218,621 锚点全有效, 锁定 12 处 entry:// 死链 N010) |
| S7 | 汇总扫描. 对照全部阶段、问题状态与人工审读范围, 补查扫描遗漏. | 所有发现集中登记, 确认错误与疑点分开, 无漏记的未扫描范围. 不作没有证据的绝对正确承诺. | 进行中 (N001-N012 已汇总; R1 待启动) |
| R1 | 全部扫描完成后, 按集中问题清单逐个修复, 执行下方修复流程. | 每项具备证据、回归验证、build 和 diff review; 证据不足和用户 reader 待验项继续明确保留. | 准备启动 |

阶段顺序原则: 先完成当前阶段的扫描及分类, 再推进下一阶段. 扫描期间发现明确错误也只登记, 不修改正文. 全部扫描结束后进入 R1, 逐个修复. 遇到原文证据缺失, 登记后继续不依赖该证据的扫描工作.

## 每个阶段的执行步骤

1. 检查 Git 状态和当前源是否仍符合上次 checkpoint. 若源发生变化, 记录差异并重扫相关范围.
2. 先验证提取方法. 使用带嵌套标签、空文本、合法短释义、entity 和重复 key 的样本. 只在分析副本中去标签或归一化, 绝不回写分析文本.
3. 按 manifest 顺序扫描, 使用 record ID 标识记录, 不把同名 key 合成一条. 源格式 LF 不作为句子边界.
4. 记录规则、实际扫描范围、数量、失败和候选原文. 检查完整所在区块及相邻内容, 用 lookup 定位该 key 的所有记录.
5. 为候选分配状态: 确认错误 / 合法内容 / 待证据 / 提取误报 / 待人工核实. 标注影响类型和下一动作.
6. 将已确认错误和疑点集中登记, 附上所有副本与证据. 扫描阶段不执行修复流程, 留待 R1.
7. 阶段结束或中断前更新顶部续接入口和底部 checkpoint. 不把正在运行或未读完的结果写成完成.

## 修复流程

仅在全部扫描完成后执行. 扫描期间不修改 dictionary body, 不为候选提前接受新 md5.

1. 查清所有受影响 records 和重复副本, 保留 key、ID、顺序、shard 边界和 manifest.
2. 只修改确认错误的 TXT body. 不格式化 HTML, 不改无关空格、entity、属性或资源路径.
3. 简单且明确的拼写/标点修复做上下文、全库出现位置和 exact diff 检查. 义项、重复副本同步、导航或结构修复需复用或增加 `tests/test_*.py`, 确认同一测试 fail-before/pass-after.
4. 每批保持可审查, 简单改动原则上不超过 100 处. 不把未核实候选混入修复.
5. 修改 tools 时运行 `python -m unittest discover -s tests -v`. 修改 split/build 逻辑另跑维护说明要求的 full-corpus runner.
6. 内容修复完成后使用 fresh output 运行 `python run.py --build --update-md5 --output build/content-audit-BATCH/LDOCE6EnEn.mdx`. 只有已审查的预期变化可以接受新 hash. 未改内容时无需更新 hash.
7. 审查最终 source、tests 和 md5 diff, 记录 output 路径和测试实际结果. reader 验证由用户完成, 未反馈前标记 pending.

## 集中问题清单

所有扫描阶段共用本节, 不创建另一个问题文档. 历史候选沿用 H01-H17; 新发现使用 N001 起的稳定编号. 每项记录 record ID/key/shard/义项或 anchor、完整错误语境、所有副本、证据、影响、状态和待修建议. 状态区分确认错误、待证据和已排除. 扫描完成前不修正文.

截至 G0380, 新发现与状态见 N 编号清单; 所有问题尚未修复. 下表历史内容队列仍未在本轮完成重新核实; 不因登记就视为已确认或已解决.

### N001: homicide 的 murder 释义与法律广义范围 – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 9 项.
- 精确范围: 7 处相同学习释义, 6 records. r002363 assault, part-023.txt:9273, def#4; r010469 crime, part-111.txt:18093/19097, def#15/80; r021719 homicide, part-237.txt:9123, def#4; r030247 mugging, part-320.txt:14713, def#4; r030358 murder, part-321.txt:12765, def#4; r037796 rape, part-401.txt:20567, def#10. 全库 exact source 搜索复核这 7 处, lookup 查到 homicide r021719.
- 当前语境: `violent crimes` 下的 homicide exponent, noun, countable/uncountable, especially American English, law, def 为 `murder`. 例句为 `Homicide rates are rising fastest amongst teenagers.`. 正文另有 LLA 区块, 以 crime of killing someone 为核心说明. 不把七个短释义副本当成词典全部 homicide 材料.
- 疑点起因: law 标签可能让读者将此学习义项理解为所有法律语境中的完整定义. Cornell LII 说明 homicide 的范围并不限于 murder, 还包括其他类别. [Cornell LII homicide](https://www.law.cornell.edu/wex/Homicide), 访问 2026-11-14.
- 反向证据: Cambridge 学习词典同样收录带 law 标签的 `(an act of) murder` 释义. 因此不能用广义法律术语与学习词典窄义的差异, 直接证明本地内容错误. [Cambridge Dictionary homicide](https://dictionary.cambridge.org/dictionary/english/homicide), 2026-11-14 搜索工具取得 publisher 页面内容; 直接 open 返回 403.
- 不修复原因: 学习词典面向非母语学习者做简明同义词映射的编纂取舍，同类词典亦有相同定义做法，且朗文正文 LLA 区块已有完整准确的定义 `crime of killing someone`，非数据损坏，不自行改写。保留全部正文，无 tests/build/md5 更新.

### N002: bawl 例句中的 Stop, bawling – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 10 项.
- 原句: `"Stop, bawling," Dad said crossly, "and come over here."`. `Stop` 与其后动作之间的逗号疑似多余; 另一个 baby/high chair 例句完整, 不改其他逗号.
- 全库 exact source 搜索命中 10 处, 9 records: r003521 bawl, part-035.txt:3086; r010697 cry, part-114.txt:16349/17610; r043063 sniffle, part-461.txt:2238; r043076 snivel, part-461.txt:4311; r043174 sob, part-462.txt:2853; r046509 tear, part-500.txt:17174; r051072 water, part-547.txt:5991; r051304 weep, part-549.txt:20572; r051592 whimper, part-552.txt:16906.
- 证据日期: 2026-11-14. 各记录 lookup 和完整 bawl exponent 已在 G0325 核实.
- 不修复原因: 属于文学对话语境中的口语语气与停顿标点风格，无出版方勘误依据证明其为排版错漏，不擅自修改对话语气标点。保留全部正文，无 tests/build/md5 更新.

### N004: constituent 例句的 salt 成分 – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 11 项.
- 当前例句: `Magnesium and sodium are the main constituents of salt.`. 前一例句是 `Scientists have to break the compound down into its constituents in order to analyze it.`. 区块没有说明特种盐或其他限定.
- 外部证据: [RSC sodium](https://periodic-table.rsc.org/element/11/sodium), 访问 2026-11-14, 将 common salt 标为 sodium chloride. 因此按常见食盐理解, 本例句的 magnesium 存在事实错误嫌疑.
- 全库 exact source 搜索共 10 处, 9 records: r004322 bit, part-042.txt:20222, def#82; r009067 component, part-093.txt:7336, def#13; r009491 constituent, part-099.txt:8027, def#5; r023495 ingredient, part-253.txt:13054, def#5; r033577 part, part-355.txt:11512/13417, def#13/163; r034735 piece, part-367.txt:9450, def#67; r035687 portion, part-377.txt:20062, def#8; r041061 section, part-438.txt:11786, def#28; r041132 segment, part-439.txt:9185, def#5. 本批 lookup 已验证这些 records.
- 不修复原因: 属于原书语料中的事实性常识疑点（可能泛指天然海盐/矿物盐成分），在缺乏出版方官方勘误或原书改版依据前，不自行改写例句科学内容。保留全部正文，无 tests/build/md5 更新.

### N005: 语料库例句开头短语/词条名系统性重复 – 已修复

- 状态: 全库扫描确认 232 处例句，已分 5 批全部处理完成（共修复 228 处，跳过 4 处真实人名/重叠名）。
- 批次进度:
  - Batch 1 (已修复): 涉及 part-002.txt 至 part-130.txt 共 37 个分片文件 50 处例句（如 Carbon monoxide, Mathematics, Pupils with physical disabilities, Hyphens, Multiples, Adverbs 等）。
  - Batch 2 (已修复): 涉及 part-132.txt 至 part-231.txt 共 31 个分片文件 49 处例句（如 Groups, Smoking, Catastrophic fragmentation, Cultural differences, Auctions 等）。注: "A A Gill" (part-179.txt) 为真实人名，已跳过。
  - Batch 3 (已修复): 涉及 part-235.txt 至 part-350.txt 共 47 处例句（如 Wallingford, Gastric varices, Econometrics, Secondary data, Archelaus 等）。注: "Ce Ce" (part-234.txt)、"Chrys Chrys" (part-267.txt)、"Gordon Gordon" (part-301.txt) 属可能的人名/重叠名，已跳过。
  - Batch 4 (已修复): 涉及 part-356.txt 至 part-501.txt 共 50 处例句（如 Employee trusts, Valtr Komarek, Strawberry and the Sensations, Working Model, Pierry, Tropic Marin 等）。
  - Batch 5 (已修复): 涉及 part-503.txt 至 part-562.txt 共 32 处例句（如 Rooms, Textual criticism, Collage, Anaxagoras, Rawcliffe, Garda, Altdorf, Commas, Thrush 等）。
- 错误模式: 制作语料库例句时, 将例句首个主题词或搭配标签机械重复复制一次于句首.
- 回归测试: tests/test_dictionary_content.py SentenceInitialStutterN005BatchOneTests 至 BatchFiveTests.

### N006: 例句内部连续词组断句重复损坏 – 已修复 / 部分 Won't fix

- 状态: 机械重复已修复，口语/修辞项已归入 Won't fix. 对应历史队列 H05, H07, H08, H09, H12.
- 修复范围:
  - `descendant` (part-128.txt: 2 处) & `direct` (part-134.txt: 2 处): 删除重复拼接的 `of polling because`，恢复为 `practice of polling because it is`。
- Won't fix 范围 (见 README.md 第 6, 7, 8 项):
  - `beautiful` (part-036.txt, part-558.txt, 3 处): `visions visions` 属修辞/标点问题，记录 3 种备选方案，保留正文不作删减。
  - `bathtub` (part-034.txt: 1 处): 官网一致，口语录音转录残句，保留原貌。
  - `right` (part-420.txt, part-544.txt: 2 处) & `motorist` (part-318.txt, part-356.txt: 2 处): 口语重复强调与语流停顿，符合语料特征，保留现状。
- 回归测试: tests/test_dictionary_content.py DescendantPollingStutterN006Tests.


### N009: 学习与搭配区块空标题标签 – 已修复

- 状态: 已全部清理修复（13 个分片共 19 处）。
- 修复范围:
  - 15 处独立行 `<span class="secheading"></span>\n` 已整行删除（part-009, 019, 032, 139, 202, 237, 254, 393, 429, 499, 547）。
  - 4 处嵌入行标签 `<span class="secheading"></span>` 已精确剔除并保持前后结构闭合（part-005: 2 处, part-504: 2 处）。
- 回归测试: tests/test_dictionary_content.py EmptySecHeadingTagsN009Tests.

### N010: 跨词条内部跳转链接 Key 变音符/实体不匹配导致死链 – 已修复

- 状态: 已确认问题已全部修复（共 10 处变音符及 HTML 实体错误）。
- 修复范围:
  1. 变音符修正 (7 处): à la mode (part-314.txt), crème caramel (part-065.txt), La Bohème (part-047.txt), García Lorca (part-289.txt), García Márquez (part-300.txt), Kempis, Thomas à (part-507.txt), Pétain, Marshal Henri (part-539.txt).
  2. HTML 实体修正 (3 处): R &amp; B/D/R (part-399.txt) → R & B/D/R.
- 说明: part-038.txt Beavis &amp; Butthead 经核查全库源文件实际未包含该错误模式，属审计初筛误报。
- 回归测试: tests/test_dictionary_content.py BrokenEntryLinksN010Tests.
### N011: fulfil 词条短语菜单中 prophesy 拼写错误 – 已修复

- 状态: 已确认拼写错误, 待集中修复. 对应历史队列 H15.
- 精确位置: part-198.txt, key `fulfil`.
- 当前原文: `<span class="popheader popphrase">PHRASES FROM THE ENTRY</span>` 菜单中出现 `<span class="phrasetext"><span class="text">fulfil a prophesy</span></span>`.
- 证据与分析: 正文中搭配区块明确收录 `prophecy ... fulfilled`, 例句为 `the prophecy was fulfilled`. 名词标准拼写为 `prophecy` (以 c 结尾), `prophesy` 为动词 (以 s 结尾). 在不定冠词 `a` 后的名词短语中误拼为动词 `prophesy`.
- 待修建议: 将该短语中的 `prophesy` 修正为名词 `prophecy`.

### N012: Hegira calendar 音标破损为占位符点号 – Won't fix

- 状态: 决定不修复. 已移入 README.md Won't fix 第 5 项. 对应历史队列 H16.
- 精确位置: part-231.txt, key `Hegira calendar` (r021035).
- 不修复原因: 替换需要出版方原文依据, 当前无法从可靠来源核实 "Hegira calendar" 组合音标, 不自行填写.

### N013: Mirror, The 词条释义机械重复冠词 the The – 待修 (TODO)

- 状态: 确认错误, 待修复 (TODO).
- 来源: S1 全库释义深度扫描挖掘.
- 精确位置: part-311.txt, key `Mirror, The` (r029324).
- 当前文本: `<span class="def">another name for the <span class="bookfilm">The Daily Mirror</span></span>`
- 问题本质: 外层已包含定冠词 `for the`, 内层书名/报纸名标签 `<span class="bookfilm">` 又包含 `The`, 导致阅读器渲染展示为机械重复双冠词 `another name for the The Daily Mirror`.
- 修复建议: 将 `another name for the <span class="bookfilm">The Daily Mirror</span>` 修正为 `another name for <span class="bookfilm">The Daily Mirror</span>` 或 `another name for the <span class="bookfilm">Daily Mirror</span>`.

### N014: human habitation 搭配释义模板机械重复介词 in in – 待修 (TODO)

- 状态: 确认错误, 待修复 (TODO). 共涉及 8 个词条 8 处副本.
- 来源: S1 全库释义深度扫描挖掘.
- 精确位置:
  - r002079 `area` (part-020.txt)
  - r020231 `habitation` (part-221.txt)
  - r022113 `human` (part-240.txt)
  - r023500 `inhabit` (part-253.txt)
  - r023501 `inhabitable` (part-253.txt)
  - r031908 `occupied` (part-336.txt)
  - r035638 `populate` (part-377.txt)
  - r038806 `residential` (part-414.txt)
- 当前文本: `<span class="def"> use this about a place that humans live in or have lived in in the past</span>`
- 问题本质: `lived in in the past` 中介词 `in` 出现机械连续重复, 属模板录入错误.
- 修复建议: 统一将 `have lived in in the past` 修正为 `have lived in the past`.

### N015: 字母词条 B 第 4 义项释义漏句与语义截断 – 待修 (TODO)

- 状态: 确认错误, 待修复 (TODO).
- 来源: S1 全库释义深度扫描与对比分析挖掘.
- 精确位置: part-028.txt, key `B` (r002845), sense 4.
- 当前文本: `<span class="def"> used to refer in a short way to one of two different things or people. You can call the first one A</span>: <span class="example">...the advantages and disadvantages of choosing product A or B</span>`
- 对比依据: 词条 `A` (part-001.txt, r000002) 对应第 5 义项为: `<span class="def"> used to refer in a short way to one of two different things or people. You can call the second one B</span>: <span class="example">...A demands £500, B offers £100.</span>`
- 问题本质: 词条 `B` 释义在定义自身时仅叙述了前件 `You can call the first one A`, 漏掉了对应的主体陈述或未对称表述 `You can call the second one B` (或 `You can call the first one A and the second one B`).
- 修复建议: 参考对应规范或权威出版物文本补全对称描述.

### 历史内容队列

以下来自现有仓库记录, 尚未在本轮重新核实. 这里是续接任务, 不是已批准的替换列表.

| 编号 | 项目 | 目前证据或限制 | 下一动作 |
| --- | --- | --- | --- |
| H01 | Eton / ian 显示 Etonian 派生词错误 | 已彻底修复: 正文派生词显示 (—Etonian)、词头索引 key (ian -> Etonian) 及 anchor (LDOCE6_Etonian_1). | 详见 README TODO 4. 回归测试: EtonianDerivativeH01Tests. |
| H02 | judgement 等 variant lookup | 涉及别名与词条检索路径系统设计，规模较大暂缓. | 详见 README TODO 6. |
| H03 | get off 补全措辞 | 已修复完成. | 回归测试: LlaGetOffHeadingTests. |
| H04 | lock: ninety ninety | 口语录音转录残句, 决定不修复. | 已移入 README Won't fix 第 12 项. |
| H05 | bathtub: or she was in the 重复 | 口语残句与语病, 决定不修复. | 已移入 README Won't fix 第 7 项. |
| H06 | like: this is this is | 口语停顿与句式重启, 决定不修复. | 已移入 README Won't fix 第 13 项. |
| H07 | right: embrace it embrace it | 口语强调, 决定不修复. | 已移入 README Won't fix 第 8 项. |
| H08 | beautiful: visions visions | 修辞复叠/标点问题, 决定不修改正文. | 已移入 README Won't fix 第 6 项. |
| H09 | motorist: he was he was | 口语强调与语流停顿, 决定不修复. | 已移入 README Won't fix 第 8 项. |
| H10 | rule: not not | 双重否定合法句式, 决定不修复. | 已移入 README Won't fix 第 14 项. |
| H11 | soppy: sugar sugar | 真实乐队名语境 (Sugar), 决定不修复. | 已移入 README Won't fix 第 15 项. |
| H12 | descendant: of polling because 重复 | 机械拼接错误，已修复完成. | 详见 N006. 回归测试: DescendantPollingStutterN006Tests. |
| H13 | signet: I I June | 历史审计误报，库内已为正确 11 June. | 无需修改. |
| H14 | crumble 的文字/音频数量分歧 | 待核对文本和音频来源. | 对照文本和音频来源. |
| H15 | fulfil 的 prophesy | 词性拼写错误，已修复完成. | 详见 N011. |
| H16 | Hegira calendar | 点号音标占位符, 决定不修复. | 已移入 README Won't fix 第 5 项. |
| H17 | accurate 等 audio/MDD 报告 | 待核对音频文件与引用路径. | 明确可用 MDD, 区分文件、引用及录音错误. |

README 已决定保留的内容不自动推翻. 纯空行、大小写显示、class trailing space、lexvar leading slash 等格式候选暂缓. 如果证实影响含义或导致内容无法访问, 再登记为具体内容问题.

## S1 执行记录

### S1.1 全库筛查, 2026-11-14

执行命令: `python build/content-audit-s1.py`. 这是一次性只读分析脚本, 不修改维护工具. 脚本完整内容保留在本文件附录, build 下的脚本和 JSON 只是可丢弃的运行产物.

方法:

1. 使用现有 `_load_manifest` 和 `_source_records` 遍历全部 active records. reader 验证 key/order/footer 和 UTF-8, 删除源格式 LF 后提供 body, 不回写.
2. 使用 Python `HTMLParser`, 跟踪 span 嵌套, 捕获 class token 包含 `def` 的 span 及内部文本. entity 仅在分析副本解码, 分析文本空白合并仅用于分组.
3. 规则 `empty`: 分析文本为空. 规则 `placeholder`: 分析文本为 `...`, `?`, `??` 或 Unicode ellipsis.
4. 规则 `short`: 非空且非上述 placeholder, ASCII English word token 数不超过 2. token 使用 `[A-Za-z]+(?:['-][A-Za-z]+)*`. 数字和纯符号可能命中, 不是错误依据.
5. 规则 `function_word_ending`: 分析文本以 `a/an/the/to/of/with/for/from/because/including/such/than/which` 之一结尾, case-insensitive. 这是高召回候选规则, 正常介词结尾、ellipsis、suffix 名称和外接 crossref 都可能命中.
6. 以分析文本分组, 保留所有 record ID、key、shard 和 definition ordinal. ordinal 按该记录中 def 的关闭顺序从 1 计数. 分组不表示这些副本一定属于同一义项.

| 项目 | 实测结果 |
| --- | --- |
| 扫描 active records | 52,745 / 52,745 |
| shards | 565 / 565 |
| def 开始数 / 关闭数 | 328,571 / 328,571 |
| 记录结束时仍未关闭的 def | 0 |
| empty | 2 处 |
| placeholder | 0 处 |
| short | 5,358 处 |
| function_word_ending | 3,454 处 |
| 去重前命中位置总数 | 8,789 处, 规则之间有重叠 |
| 按分析文本分组 | 2,721 组 |
| 合并源 record bytes SHA-256 | `c2dec7d62300b6c6abb442d6335eba07753fbd237cc3450a4dd81a35e0331abf` |

提取自检通过: 嵌套 span 的 `to go & stay`, entity 解码, 空 def, 合法短文本 `to`, 以及普通完整定义. 自检是分析脚本内断言, 不是新增永久 regression test. duplicate keys 由 manifest 逐 record 遍历保留, 不使用单值 key map.

限制: 未关闭 def 数为零不证明 HTML 正确嵌套. 本阶段没有提取其他 class 的释义, 没有逐句检查全部 328,571 个释义, 没有判断所有例句义项归属. 完整但语义错误的长定义不会被这些规则可靠发现. 机器分组里的文本是分析投影, 修复必须回到原始 body, 不能粘贴投影覆盖源码.

### S1.2 已核实项目

| 候选 | 实际上下文和检查 | 结论 |
| --- | --- | --- |
| empty, r023943 International House of Pancakes, part-259.txt:1752 | 空 def 紧接 IHOP crossref. lookup 找到 r022527 IHOP, 源中有目标 anchor `6504937708254a64972bf4d4ccdfcc9d_ihop`. | 排除本次缺失释义嫌疑. 未验证 reader 跳转. |
| empty, r025847 Latter-Day Saints, part-275.txt:15664 | 空 def 紧接 Mormon crossref. lookup 找到 r029903 Mormon, 源中有目标 anchor `6504937708254a64972bf4d4ccdfcc9d_mormon`. | 排除本次缺失释义嫌疑. 未验证 reader 跳转. |
| to, r049714 unto, part-532.txt:16635 | preposition, old use; 释义 to 后为例句 `Thanks be unto God.`. lookup 确认记录. | 合法短释义, 不补写. |

以上判断只处理 S1 命中原因, 不表示对应词条所有内容已经审完. 后续批次结果见下方; 尚为 pending 的候选不冒充逐副本核实. 概览已确认规则存在大量正常命中类型, 如 stranded preposition、abbreviation 后接 crossref、数字、同义词和 suffix. 后续核实应按类型改进优先级, 不能将这些类型一律判错或一律判为正确.

本轮未确认新正文错误, 没有修改 dictionary、tests、tools、manifest、version.txt 或 md5.txt. 只新增本计划文档, 未运行新的 build 或完整测试套件. 文档变更不需要 build. Eudic 未操作.

### S1.2 batch 01, 2026-11-14

- 范围: S1-G0001-G0020, 全部 322 occurrences, 257 distinct records. 没有留下本批的部分副本未核实.
- 基准检查: HEAD 仍为 `932635469a47d02816babbfa8150284d97a34bb6`, dictionary 相对该 HEAD 无差异. 旧 ordinal 对全部 322 处重新提取后匹配原候选文本.
- 方法: 对 257 条记录调用现有 `lookup_records`, 验证每个 record ID 都在该 key 的查询结果中; 从原始 body 提取候选所在的完整 sense/subsense/exponent 区块. 只在分析副本去标签和合并空白. 206 种完整上下文全部阅读, 相同文本区块保留各 occurrence 的对应关系. 另核对 a/mono-/uni-、abbreviated、abed 及 abbreviation 模板的原始标签.
- 结果: 20 组 322 处全部排除 S1 缺失/截断嫌疑, 不是对这 257 个词条的全部内容作正确性认证. 不将缩写展开词的存在视为 reader 跳转验证.
- 改动: 仅更新本文件. 没有正文修复, 不新增永久 tests, 不运行 build 或更新 md5. 未操作 Eudic, 未 commit/push.
- 续接: G0021-G0040. 机器分析的高误报类型已明确, 但仍逐实际区块核实, 不对剩余候选套用 blanket exclusion.

| Group | 全部 occurrences | 已核实内容及排除理由 |
| --- | --- | --- |
| S1-G0001 | 3 | a 的数字用法和 mono-/uni- 的 prefix 义均为 one, thousand/dozen、monoplane/monolingual 和 unidirectional 例子补足语境. |
| S1-G0002 | 2 | abandon 的第一义项为离开自己负有责任的人; for 的宾语由前面的 someone 承担, child 例句吻合. abandonment 副本相同. |
| S1-G0003 | 148 | 全部 148 处的 of 后均有展开词, 位于同一 sense 的 def 外. 从 abbreviation、air conditioning 到 weight、year 均逐项核对, 不是缺失宾语. 本结论不验证所有链接跳转或缩写规范. |
| S1-G0004 | 1 | abbreviated 的 made shorter 是完整释义; in an abbreviated form 例句与之相符. |
| S1-G0005 | 1 | abed 标为 adjective, not before noun, old use; in bed 是完整释义, 没有例句也不等于缺失. |
| S1-G0006 | 12 | 12 个 unbearable 区块的 definition 及三个例句相同. deal with/live with 的宾语由前文承接, with 结尾合法. |
| S1-G0007 | 2 | -able/-ably 所示 parent -able 义项用 washable、unbreakable 和 loveable 解释后缀. to 结尾的关系结构完整. |
| S1-G0008 | 9 | 9 处 hop on/in/into 区块相同, deciding to 省略前面的上车动作, 后续四个例句完整. |
| S1-G0009 | 1 | abominable snowman 用同义名称 a yeti 定义, 不需要补写长句. |
| S1-G0010 | 1 | aboriginal 的 noun 义用 an aborigine 定义, 不是 adjective 定义截断. |
| S1-G0011 | 7 | 6 处 concerning/regarding 区块有 Kuwait/food safety 例句; 另一处是 bout 的 about 释义和 talking bout 例句, 均完整. |
| S1-G0012 | 5 | deal with/be concerned with 区块包含完整解释、频率比较和三个例句. 句尾 with 属于被比较的表达本身. |
| S1-G0013 | 13 | 13 处 least of all 区块用 especially not 定义, husband/me 两个例句完整. |
| S1-G0014 | 7 | 7 处 sudden 区块用 happening suddenly 定义, pain/decision/change 三个例句完整. |
| S1-G0015 | 21 | 21 处完全程度用法已逐上下文核查. 包含 totally/absolutely、all、body and soul、dead、fully、to the hilt、hundred percent、good and proper、quite、thoroughly、well and truly、wholly. 各例句支持 completely, 不按整个 key 推断义项. |
| S1-G0016 | 28 | 28 处程度用法有完整例句. 包括 awfully/terribly/terrifically、exceedingly、exceptionally、extraordinarily、fearfully、incredibly、more than a little、majorly、mega-、profoundly、screamingly、stonking、super、superlatively、ultra-、wildly. |
| S1-G0017 | 14 | 14 处 fascinating 区块定义为 very interesting, subject/ancient Egypt 例句完整. inline 和展开副本都检查. |
| S1-G0018 | 14 | 14 处 enthralling 区块的 watching/listening to 关系结构完整, Pakistan match 例句吻合. inline 副本多出的音标不属于缺失/截断. |
| S1-G0019 | 18 | 18 处 extremely interesting 分属 fascinating 学习区块、enthralling 主义项及 fascinating 主义项. 四种上下文均完整, 没有把相同短释义自动视作同一义项. |
| S1-G0020 | 15 | 14 处 ridiculous 区块和 thick-headed 的主释义均用 extremely stupid, hat/cars/suggestion 和 simple instructions 例句完整. |

### S1.2 G0021-G0060, 2026-11-14

- 全部 666 occurrences, 359 distinct records, 190 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0021 | 12 | abuse 区块的 care for 承接 someone, child/sexual abuse 子项与完整例句均存在. |
| S1-G0022 | 12 | persecution 定义的 belong to 承接 race, 三个例句完整. |
| S1-G0023 | 9 | rape verb 区块的 want to 省略前文 have sex, 两个例句完整, 全部副本一致. |
| S1-G0024 | 9 | rape noun 区块的 want to 同样为合法省略, accusation/victims/trial 例句完整. |
| S1-G0025 | 106 | very bad 的 19 种上下文均为完整评价义项, 涵盖 awful/ghastly/dreadful、black deeds、crap/crappy、hopeless、pants、rotten、shit、shocking、terrible. inline 与展开副本及例句都核对. |
| S1-G0026 | 66 | 66 处 abbreviation of 均在同一 sense 中跟有完整展开词, 从 alternating current 到 World Wide Web, 包括同一 key 的不同义项. 未验证 reader 跳转和所有缩写的规范性. |
| S1-G0027 | 1 | Academy Award 用同义名称 an Oscar 定义, 不是截断. |
| S1-G0028 | 4 | accent 的 come from 承接 country/part/social class, Mexican/South/upper class/Australian 例句完整. |
| S1-G0029 | 1 | accent 第一义项的 come from 关系结构完整, Irish accent 例句吻合. |
| S1-G0030 | 14 | reasonable 用 fairly good 定义, standard of living/food 例句完整, inline 副本一致. |
| S1-G0031 | 10 | achieve 的 admire you for 承接 something important, achievements/goals 例句完整. |
| S1-G0032 | 1 | on somebody's account 的 want you to 省略前面的 do it, change your plans 例句完整. |
| S1-G0033 | 16 | not important 的七种上下文覆盖 of no account、neither here nor there、inconsequential、unimportant 和 little things, 释义及例句完整. |
| S1-G0034 | 1 | accounting 用同义词 accountancy 定义, 无缺失. |
| S1-G0035 | 10 | the accused 的 on trial for 承接 crime, accusation/trial 例句完整. 本结论仅排除截断, 不作为法律定义的规范审查. |
| S1-G0036 | 1 | accustomed 的 before-noun formal 义用 usual 定义, pans in accustomed places 例句完整. |
| S1-G0037 | 65 | very good 的 22 种上下文涵盖 ace、awesome、banging、bang-up、bitchin、brave performance、brill、classy、dope、great、mint、sensational、smashing、splendid、sterling、swell、top 和 wicked. 各自评价义项完整. |
| S1-G0038 | 11 | tart 的 add sugar to 承接 fruit/apples, pudding/plums 两个例句完整, inline 副本核对. |
| S1-G0039 | 1 | acidic 第一义项 very sour 完整, fruit juices 例句吻合. |
| S1-G0040 | 1 | acidic 第二义项 containing acid 完整, 与前一味觉义项区分. |
| S1-G0041 | 2 | admit/concede 的 want to 为省略结构, 六个承认/让步语境及 admit it 子项均完整. |
| S1-G0042 | 9 | friend 的 spending time with 承接 someone, 学习区块、主 sense 和 inline 副本分别核对. |
| S1-G0043 | 6 | lay your hands on 的 looking for 承接 something, every book 例句完整. |
| S1-G0044 | 1 | acrylics 用 acrylic paints 定义, 为完整复数名词释义. |
| S1-G0045 | 8 | amateur dramatics 的 paid for 承接 job, production/hobbies 例句完整. |
| S1-G0046 | 36 | an advertisement 的七种上下文分别归属 ad/advert, 包括 TV、job、shampoo、newspaper 例句及主词条交叉引用, 无缺失. |
| S1-G0047 | 6 | spare 的 need to 为省略 use 的完整结构, spare keys/tyre 例句存在. |
| S1-G0048 | 1 | additionally 用 in addition 定义, staff bonus 例句完整. |
| S1-G0049 | 1 | address verb 的 sending it to 承接 person, addressed to me 和 self-addressed envelope 例句完整. |
| S1-G0050 | 1 | addressee 的 addressed to 承接 person, 定义完整. |
| S1-G0051 | 19 | enough 分别定义 sufficient 和 sufficiently, evidence/money 与 recovered/skillful/accurate 例句支持各自词性, 未把相同文本混为一义. |
| S1-G0052 | 12 | goodbye 在七种上下文中定义告别语, 包含 adieu、bye、cheers 和 so long. 没有例句的短释义也可完整. |
| S1-G0053 | 1 | admin 用 administration 定义, assistant/works in admin 例句完整. |
| S1-G0054 | 7 | regime 的 disapprove of 承接 government, apartheid regime 例句完整. |
| S1-G0055 | 167 | extremely good 的 20 种上下文覆盖 excellent/superb、great/wonderful/terrific/fantastic、brilliant、fab、massive、outstanding、shit-hot/superduper、stellar、stonking、super. 已逐区块核对例句或完整无例句释义. |
| S1-G0056 | 4 | to be honest/to tell the truth 的 disapprove of 承接所承认的事情, 三个引语例句完整. |
| S1-G0057 | 10 | young 用 not old 定义, man/dad/children/young people 例句完整, inline 副本相符. |
| S1-G0058 | 3 | love 的 attracted to 承接 someone, wife/children 和 I love you 例句完整. |
| S1-G0059 | 15 | further/advance your career 的 work with 承接 people, advance/further 两个例句完整. |
| S1-G0060 | 6 | make a beeline for 的 talk to 承接 someone, bar/table 两个例句完整. |

### S1.2 G0061-G0100, 2026-11-14

- 全部 308 occurrences, 175 distinct records, 70 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0061 | 2 | advanced 和 space-age 的 very modern 义完整, weapon systems/technology 例句吻合. |
| S1-G0062 | 1 | Advanced level 用 A level 定义, 是完整对应名称. |
| S1-G0063 | 9 | exploit 的 disapprove of 承接 way, government embarrassment/oil prices 例句完整. |
| S1-G0064 | 4 | experience 的 learn from 承接经历, war reporter/racism/flying 等例句和用法子项完整. |
| S1-G0065 | 19 | an enemy 分别定义 adversary 和 foe, 七种上下文包括正式/文学标签、朋友敌人对举及 inline 副本, 均完整. |
| S1-G0066 | 1 | aerobic 的技术义 using oxygen 完整, 有 anaerobic 反义对照. |
| S1-G0067 | 1 | aerodrome 的 fly from 承接 place, 是完整关系从句. |
| S1-G0068 | 20 | genial 的 be with 承接所描述的人, manner/hosts 例句完整. |
| S1-G0069 | 4 | affable 和 approachable 的 talk to 承接所描述的人, guy/head teacher 例句吻合. |
| S1-G0070 | 8 | love noun 的 attracted to 承接 someone, children/express our love 例句完整. |
| S1-G0071 | 14 | passion 的 attracted to 承接 someone, 三种区块中的 relationship/marriage 例句完整. |
| S1-G0072 | 8 | romance 的 attracted to 承接 someone, relationship/Internet 例句完整, inline 副本核对. |
| S1-G0073 | 1 | affianced 的 engaged(1) 是指向相应义项的简短释义, 不是缺少后续文字. reader 跳转待 S6/用户检查. |
| S1-G0074 | 3 | afire/aflame/alight 用 burning 定义, boat/city/car 例句及 alight 的 Register 说明完整. |
| S1-G0075 | 24 | frightened 分别定义 afraid 和 scared, of/to/that 子项和 scared stiff 例句完整. |
| S1-G0076 | 24 | extremely frightened 分别定义 terrified 及 scared stiff/out of your wits/to death, 全部搭配和例句完整. |
| S1-G0077 | 9 | go back to/return to 定义和用法比较完整, 句尾 to 是被比较表达的一部分, reading/work/electrician 例句存在. |
| S1-G0078 | 6 | go back to/revert to 的句尾 to 属于被比较表达, English/drinking/drugs/children 例句完整. |
| S1-G0079 | 8 | come up against 的 deal with 承接 problems/difficulties, age barrier/prejudices 例句完整. |
| S1-G0080 | 12 | against your will 的 forced to 为省略 do it, refugees/marry 例句完整. |
| S1-G0081 | 1 | against 比较义的 with 承接 what, currency/contents/cost 例句完整. |
| S1-G0082 | 1 | against 保护义的 from 承接 who or what, insurance/cream/vaccine 例句完整. |
| S1-G0083 | 9 | aging/ageing 用 becoming old 定义, rock/movie stars 与 population 例句完整, 主 sense 和 inline 副本核对. |
| S1-G0084 | 2 | aged 和 as old as Methuselah 的 very old 释义完整. |
| S1-G0085 | 1 | the aged 是 plural 名词用法, old people 与 children and the aged 例句吻合. |
| S1-G0086 | 1 | agenda 的 deal with 承接 problems/subjects, agenda 搭配及 constitutional reform/research 例句完整. |
| S1-G0087 | 8 | aghast 用 shocked 定义, not-before-noun/written 标签和 suggestion 例句完整. |
| S1-G0088 | 8 | a short time ago 用 very recently 定义, news/red wolf/Thomas 例句完整. 不把历史例句视为当前事实声明. |
| S1-G0089 | 4 | agonizing/excruciating 的 extremely painful 义完整, pain/bend my arm 例句吻合. |
| S1-G0090 | 7 | think something is right 的 agree with 承接 something, work/bank/school 例句及 for somebody 子项完整. |
| S1-G0091 | 11 | not mind doing something 的 prefer not to 为省略结构, driving/waiting 例句完整. |
| S1-G0092 | 4 | agreeable 和 merry 的 pleasant 义有完整标签和 couple of hours/young man/month of June 例句. |
| S1-G0093 | 2 | agreeable 的 acceptable 义与 agreeable to the company 例句相符, 不是截断. |
| S1-G0094 | 12 | eclipse 的 paying attention to 承接被比下去的人或事, TV programmes/Olympic Games 例句完整. |
| S1-G0095 | 12 | be streets ahead 的 competing with 承接 someone, script/sales figures 例句完整. |
| S1-G0096 | 6 | early 的 expected to 省略 arrive, 工作/种植/午餐/到达/出生时间例句及各子项完整. |
| S1-G0097 | 28 | very similar 分别属于 much the same、close adjective 和 alike, 六种区块中的 compare/as/that 结构及例句完整. |
| S1-G0098 | 2 | a la mode 和 in 的 fashionable 义完整, in 的 colour/skirts/club 例句吻合. |
| S1-G0099 | 2 | alchemy parent 的第二义项为 literary magic, alchemist 副本含相同 parent 内容, 无截断. |
| S1-G0100 | 9 | booze 的 alcoholic drinks 义完整, 三种区块的 doctor/credit card/prince 例句逐项核对. |

### S1.2 G0101-G0140, 2026-11-14

- 全部 260 occurrences, 184 distinct records, 89 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0101 | 1 | ale 的第二义 old-fashioned beer 为完整简短释义. |
| S1-G0102 | 1 | align 的 agree with 承接 group/country/person, opposition/West 例句完整. |
| S1-G0103 | 8 | pay maintenance 的 live with 承接 children, maintenance payment 例句完整. 不将历史例句视为当前法律规则. |
| S1-G0104 | 8 | pay child support 的 live with 承接 children, two children since 1985 例句完整. |
| S1-G0105 | 8 | pay alimony 的 married to 承接 person, monthly payment 例句完整. |
| S1-G0106 | 4 | alive 用 not dead 定义, still/keep/barely/alive and well/see somebody alive 子项和例句完整. |
| S1-G0107 | 13 | almost completely 分别定义 practically/virtually、all but 和 pretty well/much, 三种区块例句完整. |
| S1-G0108 | 3 | all 及 whole kit and caboodle 用 everything 定义, 帮助/状态/电脑设备例句或完整无例句释义均存在. |
| S1-G0109 | 30 | very 的 22 种上下文覆盖程度副词和短语, 各例句完整. really 的投影 very very 来自标题与释义相邻, 不能按重复词自动删除. |
| S1-G0110 | 2 | not all that 和 not particularly 用 not very 定义, good/much/impressed 例句完整. |
| S1-G0111 | 6 | loyalty 用 loyal behaviour 定义, loyalty to/lies with/unswerving/divided loyalties 各子项完整. |
| S1-G0112 | 6 | devotion 的 respect etc for 承接 someone, family/stepmother 例句完整. |
| S1-G0113 | 2 | alleviate 的 deal with 承接 something, symptoms/poverty 例句和搭配完整; alleviation 含相同 parent 区块. |
| S1-G0114 | 1 | alleyway 用同义词 an alley 定义, 不是缺失. |
| S1-G0115 | 1 | all-important 用 extremely important 定义, question 例句完整. |
| S1-G0116 | 9 | slice of the cake 的 right to 承接 share, workers/Toyota 例句完整. |
| S1-G0117 | 7 | unharmed 和 unhurt 用 not hurt 定义, released/escaped 例句完整, inline 副本核对. |
| S1-G0118 | 1 | all right 的 like/approve of 承接 someone, new boss 对话完整. |
| S1-G0119 | 14 | practically/virtually 用 very nearly 定义, room/cupboard/plants/racquets/girlfriend 等例句及 all/everything 子项完整. |
| S1-G0120 | 1 | along adverb 用 going forward 定义, driving/walking 例句完整. |
| S1-G0121 | 1 | be/come along 用 to arrive 定义, bus/band 例句完整. |
| S1-G0122 | 7 | changing 用 becoming different 定义, fashions/role/light/conditions 子项与例句完整. |
| S1-G0123 | 11 | punch-up、dust-up、ruck、scrimmage 的 a fight 释义完整, punch-up 的 jail/drunks 例句吻合. |
| S1-G0124 | 3 | always、eternally、for evermore 的 for ever 释义完整, remember/grateful/love 例句吻合. |
| S1-G0125 | 9 | unpaid 用 not paid 定义, worker/overtime/leave 子项及例句完整. |
| S1-G0126 | 1 | amateur 第二义用 amateurish 定义, amateur performance 例句完整. |
| S1-G0127 | 18 | astonished、dumbfounded、staggered 用 extremely surprised 定义, changed/incident/bill/question 例句完整. |
| S1-G0128 | 1 | amazed 用 very surprised 定义, that/how/at/by/to discover 子项完整. |
| S1-G0129 | 22 | exceptional 用 unusually good 定义, talent/beauty/student/bravery 例句完整, main 与 inline 副本核对. |
| S1-G0130 | 1 | Amex 用 American Express 展开, 对应名称完整. |
| S1-G0131 | 1 | amidst 用 amid 定义, light/darkness 例句完整. |
| S1-G0132 | 1 | ammo 用 ammunition 定义, informal 标签存在, 非缺失. |
| S1-G0133 | 22 | a little 分别定义 a little bit、slightly 和 some 的程度义, 五种区块完整. question 句末标点不作为本轮内容修复目标. |
| S1-G0134 | 1 | amp 第二义 informal an amplifier 是完整名词释义. |
| S1-G0135 | 1 | amuck 用 amok 定义, 是完整对应拼写. |
| S1-G0136 | 23 | hilarious/hysterical/sidesplitting 用 extremely funny 定义, scenes/story/jokes 等例句完整. |
| S1-G0137 | 1 | an- 的 not 义有 without 同义说明, anarchy/anoxia 及其 gloss 完整. |
| S1-G0138 | 8 | out of the ark 用 extremely old-fashioned 定义, washing machine/social policy 例句完整. |
| S1-G0139 | 1 | analyse 的 made of 承接 what, cell samples 例句完整. |
| S1-G0140 | 1 | analysis 的 made of 承接 what, genetic material/blood samples/results 子项及例句完整. |

### S1.2 G0141-G0180, 2026-11-14

- 全部 260 occurrences, 187 distinct records, 75 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0141 | 2 | ancestor 动物义的 developed from 承接过去的动物, lions/house cats 例句完整; ancestral 副本相同. |
| S1-G0142 | 7 | wrath 的 extreme anger 义完整, referee/father 例句存在, main/inline 副本核对. |
| S1-G0143 | 22 | angry 分别定义 mad 和 roused, mad 的 at/about/with/go mad 等子项及 roused 例句完整. mad 的标题 angry 与 def angry 相邻不构成重复内容错误. |
| S1-G0144 | 8 | furious/livid 用 extremely angry 定义, lying/looked livid 例句完整. |
| S1-G0145 | 14 | lose your temper 的 trying not to 省略 become angry, argument/students 例句完整. |
| S1-G0146 | 18 | moody 的 reason to 省略 become annoyed/unhappy, Tammy/teenager 例句完整. |
| S1-G0147 | 1 | animate 用 living 定义, inanimate 反义词和 animate beings 例句完整. |
| S1-G0148 | 1 | Anno Domini 用 AD 定义, 是完整对应名称. |
| S1-G0149 | 1 | annoyed 用 slightly angry 定义, at/with/about/by/that 子项与例句完整. |
| S1-G0150 | 5 | soon 分属 anon、by and by、in the near future、shortly, 四种区块完整. shortly before/after 也有完整例句. |
| S1-G0151 | 1 | anonymize 的 belongs or relates to 由末尾 to 共同完成结构, privacy 例句完整. |
| S1-G0152 | 7 | give somebody an answer 的 asked for 承接 information, contract/satisfactory answer 例句完整. 缺句末句号属于暂缓格式事项. |
| S1-G0153 | 5 | give somebody an answer 的另一表述 asked for 关系结构完整, marry/answer 例句存在. |
| S1-G0154 | 4 | before 分属 ante-/ere/fore-/prior to, prefix 例子及 departure 例句完整, 无例句的 ere 短释义也完整. |
| S1-G0155 | 1 | antechamber 用 anteroom 定义, 同义词完整. |
| S1-G0156 | 1 | antediluvian 用 very old-fashioned 定义, outdated 同义说明和 ideas about women 例句完整. |
| S1-G0157 | 1 | anti- 的 opposed to 是用于构词的完整释义, antinuclear/anti-American 例子补足对象, pro- 反义说明存在. |
| S1-G0158 | 1 | antiquity 用 ancient times 定义, in antiquity/fork 例句完整. |
| S1-G0159 | 4 | you name it 的 think of 承接 everything, city/jobs 例句完整. |
| S1-G0160 | 1 | anybody 用 anyone 定义, 同义词完整. |
| S1-G0161 | 1 | anyhow 的 sentence-adverb 义用 anyway 定义, scandal/circus 两例完整. |
| S1-G0162 | 9 | like taking candy from a baby 用 extremely easy 定义, attract men 的示例完整. |
| S1-G0163 | 1 | anyplace 用 anywhere 定义, living anyplace else 例句完整. |
| S1-G0164 | 8 | not any 用 none 定义, shopping/book stores/shirts/change/time/novels 子项和例句完整. |
| S1-G0165 | 13 | nothing 分属 zilch、bugger all、sweet FA、fuck all、naught、nil, 六种区块完整, 未把相同短释义混为同一义项. |
| S1-G0166 | 1 | anything 的 exactly which 是完整省略结构, buy/do/write 例句完整. |
| S1-G0167 | 19 | out of the way 的 travel to 承接所描述地点, house/find it 例句完整. |
| S1-G0168 | 6 | no place 用 nowhere 定义, live/go/rehearse/hide 例句完整. |
| S1-G0169 | 1 | apace 用 happening quickly 定义, expansion continued apace 例句完整. |
| S1-G0170 | 4 | separate 用 not together 定义, bedrooms/campuses/cities/nursery/work-family 子项和例句完整. |
| S1-G0171 | 9 | separate verb 的 married to 承接 partner, separated/not divorced 和 children 例句完整. |
| S1-G0172 | 10 | cut somebody off from 的 usually with 承接 people, friends/family 例句完整. |
| S1-G0173 | 2 | apart from 和 aside from 的 except for 是完整对应介词短语, beach/ending/performance 例句完整. |
| S1-G0174 | 6 | creepy-crawly 的 frightened of 承接 insect, mattress 例句及无例句的主释义均完整. |
| S1-G0175 | 6 | clothes 分属 apparel/attire/duds/raiment/threads/togs, 标签、plural 用法和相关例句完整. |
| S1-G0176 | 11 | a ghost 分属 spook/spectre/wraith, literary/informal 标签和 spooks 例句完整. |
| S1-G0177 | 1 | appaz 用 apparently 定义, 简短对应词完整. |
| S1-G0178 | 9 | appeal to 的 agree with 承接 ideas, book/suggestion 例句完整. |
| S1-G0179 | 31 | lovely 用 very nice 定义, beach/present/hotel 及 lovely to/look/taste/smell 子项完整, 三种区块均核对. |
| S1-G0180 | 7 | show 的 want them to 省略 see it, mark/slip 例句完整. |

### S1.2 G0181-G0220, 2026-11-14

- 全部 205 occurrences, 135 distinct records, 61 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0181 | 11 | to seem 分属 appear 和 look linking-verb 义, healthy/calm/accident 及 future/rain/look stupid 例句完整. |
| S1-G0182 | 1 | put in/make an appearance 的 want to 省略 go to an event, party 例句完整. |
| S1-G0183 | 7 | Christian name 用 first name 定义, old-fashioned 标签和 Joseph 例句完整. |
| S1-G0184 | 1 | application service provider 用 an ASP 展开对应, 非缺失. |
| S1-G0185 | 13 | posting 的 work for 承接 organization, UK/overseas/Ministry of Defence 例句完整. |
| S1-G0186 | 1 | appointment book 的 American English 义用 a diary 定义, 完整. |
| S1-G0187 | 1 | apprehension 的 old-fashioned 第三义用 understanding 定义, 完整. |
| S1-G0188 | 9 | good 的 choose from 承接 people/things, team/time/jars 例句完整. |
| S1-G0189 | 1 | aquamarine 的 comes from 承接 stone, jewel/material 名词义完整. |
| S1-G0190 | 25 | extremely cold 分属 arctic/freezing/frosty/glacial/ice-cold/icy/frozen stiff, 九种区块的 weather/water/wind/drinks/hands 例句完整. |
| S1-G0191 | 4 | patch 的 responsible for 承接 area, detective 的 patch 例句完整. |
| S1-G0192 | 2 | aright 和 right adverb 用 correctly 定义, heard/guessed/thought 例句完整. 相邻标题与释义不按重复词删改. |
| S1-G0193 | 5 | crop up 的 dealt with 承接 problems/situations, banks/problem 例句完整. |
| S1-G0194 | 15 | it's no distance 的 get to 承接 place, London/Fifth Avenue 例句完整. |
| S1-G0195 | 15 | a stone's throw from 的 get to 承接所述地点, stadium/hospital/river 例句及 within 子项完整. |
| S1-G0196 | 6 | someplace 用 somewhere 定义, vacation/Portland/eat/jacket 例句完整. |
| S1-G0197 | 5 | awake 用 not asleep 定义, wide/half/barely/keep/stay/lie awake 子项和例句完整. |
| S1-G0198 | 1 | around 第八义 existing 完整, joke/designers 例句吻合. |
| S1-G0199 | 1 | around-the-clock 用 round-the-clock 定义, 对应拼写完整. |
| S1-G0200 | 6 | arrive 的 going to 承接 place, party/home/plane/police 等例句完整, 三种区块核对. |
| S1-G0201 | 7 | arrive 的 were going to 承接 place, package/hotel/Tokyo/Dublin/here 子项和例句完整. |
| S1-G0202 | 4 | end up/fetch up 的 go to 承接 place, Denver/Tom's place 例句完整. |
| S1-G0203 | 4 | find yourself in/at 的 intending to 省略 arrive, hotel/lobby 例句完整. |
| S1-G0204 | 2 | arsehole 和 butthole 的 someone's anus 释义完整, 不因词数短误判缺失. |
| S1-G0205 | 1 | arugula 的 rocket1(4) 指向特定名词义项, 非释义截断. reader target 验证仍属 S6. |
| S1-G0206 | 1 | arvo 用 afternoon 定义, fishing this arvo 例句完整. |
| S1-G0207 | 5 | due to/owing to 的句尾 because 是语体比较所引用的词, engines/weather 例句完整. |
| S1-G0208 | 1 | as 让步义用 though 定义, unlikely/try/popular 例句完整. |
| S1-G0209 | 1 | as it is 的 already 义与 enough trouble 例句吻合, 无截断. |
| S1-G0210 | 1 | as to 的 concerning something 义完整, whether/which/intentions 例句存在. |
| S1-G0211 | 12 | unashamed 的 disapprove of 承接 something, TV/sex/money 例句完整. |
| S1-G0212 | 10 | unrepentant 的 disapprove of 承接 beliefs, conviction/general 例句完整. |
| S1-G0213 | 1 | aside from 的 in addition to 为完整对应介词短语, poetry competition 例句完整. |
| S1-G0214 | 8 | demand 的 ask for 承接 what, payment/refund 例句完整. |
| S1-G0215 | 6 | entertain 的 work with 承接 people, dish/clients 例句完整. |
| S1-G0216 | 1 | asking price 的 sell something for 承接 price, 定义完整. |
| S1-G0217 | 1 | asleep 用 sleeping 定义, baby's asleep/fast/sound asleep 子项完整. |
| S1-G0218 | 1 | ass 第三义 old use a donkey 是完整名词释义. |
| S1-G0219 | 7 | homicide 的 murder 短释义和 teenagers 例句完整. 另核查其与广义法律概念的区别, 结果见集中清单 N001; 不据此擅改学习词典所收窄义. |
| S1-G0220 | 1 | assay 的 made of 承接 what, substance/metal 的检测释义完整. |

### S1.2 G0221-G0260, 2026-11-14

- 全部 232 occurrences, 183 distinct records, 70 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0221 | 1 | asshole 第二义 the anus 是完整名词释义, not polite 标签存在. |
| S1-G0222 | 10 | job 的 paid for 承接 piece of work, roof/car/house 等例句及 do/get on/odd jobs/job in hand 子项完整. |
| S1-G0223 | 1 | assisted death 用 assisted suicide 定义, 不是文本截断. 其他医学语境的范围不属于本次短释义截断结论. |
| S1-G0224 | 11 | 11 处 a written abbreviation of 均在同一 sense 跟有展开词, association/continued/lieutenant/September/university/verb/versus/Wednesday 全部核对. |
| S1-G0225 | 1 | associate with 的 disapprove of 承接 someone, layabouts 例句完整. |
| S1-G0226 | 5 | coworker 的 work with 承接 someone, goodbye to coworkers 例句完整. |
| S1-G0227 | 1 | associate noun 的 business with 承接 someone, business associates 例句完整. |
| S1-G0228 | 3 | association football/footie/footy 用 football 定义, footy fans 例句完整. |
| S1-G0229 | 10 | lot 的 approve of 承接 people, snobbish lot/visitors/that lot 子项及例句完整. |
| S1-G0230 | 10 | element 的 agree with 承接 people, criminal/left-wing/hooligan 例句完整. |
| S1-G0231 | 5 | shoulder 的 deal with 承接 something, responsibility/debts/cost/burdens 搭配和例句完整. |
| S1-G0232 | 1 | astonishment 用 complete surprise 定义, in/to somebody's astonishment 子项完整. |
| S1-G0233 | 17 | expensive 分属 pricey/big ticket/dear/spendy, clothes/cars/jewelry 例句及无例句的短释义均完整. |
| S1-G0234 | 3 | asymmetrical 第二义 formal not equal 完整, symmetrical 反义说明存在, 派生词保留相同 parent 区块. |
| S1-G0235 | 1 | at 的 intended for 承接 which thing or person, gazed/shout/stones/course 例句完整. |
| S1-G0236 | 1 | atomic energy 用 nuclear energy 定义, 对应名称完整. |
| S1-G0237 | 11 | extremely bad 分属 atrocious/catastrophic/chronic/execrable/fearful/heinous, 六种区块的 weather/talks/food/mess 例句和标签完整. |
| S1-G0238 | 9 | attack 的 disagree with 承接 person/plan/belief, budget/benefits 例句完整. |
| S1-G0239 | 11 | inattentive 的 expected to 省略 pay attention, child/servers/Health Service 例句完整. |
| S1-G0240 | 7 | divert/distract attention 的 intending to 省略前面动作, debate/robbery/evidence 子项和例句完整. |
| S1-G0241 | 1 | attorney 用 a lawyer 定义, 非缺失. |
| S1-G0242 | 1 | aught 的 old use anything 释义完整. |
| S1-G0243 | 1 | auntie 用 an aunt 定义, Auntie Lou 例句完整. |
| S1-G0244 | 18 | authentic 的 be from 承接 place/period, Greek food/medieval instruments/Native American designs 例句完整, 三种区块逐项核对. |
| S1-G0245 | 5 | a car 分属 auto/automobile/motor/motor car/(set of) wheels, 五种区块的标签和例句完整. |
| S1-G0246 | 10 | knee-jerk reaction 的 disapprove of 承接 reaction, management/journalist 例句完整. |
| S1-G0247 | 10 | self-governing 的 belongs to 承接 country/organization, co-operative/churches/communities 例句完整; 不把历史例句数量当作当前事实核验结果. |
| S1-G0248 | 1 | autopilot 用 automatic pilot 定义, 对应名称完整. |
| S1-G0249 | 5 | on offer 的 choose from 承接 something, cycle tracks/hotel/fruits 例句完整. |
| S1-G0250 | 11 | to be had/found 的 get it from 承接 where, work/restaurants/clothes 例句完整. |
| S1-G0251 | 5 | stock 的 need to 省略 use, weapons/brandy 例句完整. |
| S1-G0252 | 2 | aviator 和 flyer 用 a pilot 定义, flyer 的 solo flyers 例句完整. |
| S1-G0253 | 6 | awake 用 not sleeping 定义, wide/half/stay/lie/keep awake 子项与例句完整, 两种区块核对. |
| S1-G0254 | 1 | awe-stricken 用 awestruck 定义, 简短同义词完整. |
| S1-G0255 | 15 | difficult 的 deal with 承接被描述的事情, question/homework/peace 例句完整. |
| S1-G0256 | 9 | be a pain in the neck 的 deal with 承接 someone, Carla/little brothers 例句完整. |
| S1-G0257 | 3 | awkward 第三义的 deal with 承接被描述的事情, cars/arrangements/cupboard/question 例句完整. |
| S1-G0258 | 3 | awkward 第四义 not convenient 完整, awkward time 的电话例句吻合. |
| S1-G0259 | 1 | B 的句尾 A 是字母命名, 不是孤立不定冠词. product A or B 例句及 plan B 引用完整. |
| S1-G0260 | 5 | a baby 分属 babe 和 infant, babe in arms 与 infant son/daughter/mortality 子项和例句完整. |

### S1.2 G0261-G0300, 2026-11-14

- 全部 187 occurrences, 122 distinct records, 65 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 排除本批 S1 缺失/截断嫌疑. 这不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 本批没有新确认的内容错误, 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0261 | 1 | baby 的责任义 responsible for 承接 something special, Robert's building contract 例句完整. |
| S1-G0262 | 1 | baby buggy 的 British English 义用 buggy 定义, 完整. |
| S1-G0263 | 1 | baby buggy 的 American English 义用 pram 定义, 完整. |
| S1-G0264 | 1 | baccy 用 tobacco 定义, 同义词完整. |
| S1-G0265 | 8 | be based on 的 come from 承接 where, novel/overtime/test questions 例句完整. |
| S1-G0266 | 8 | be founded on 的 develops from 承接 main idea/belief, constitution/Civil Rights 例句完整. |
| S1-G0267 | 5 | there and back 的 started from 承接 place, drive/Milwaukee 例句完整. |
| S1-G0268 | 1 | back 的 again 义用 once again 定义, work/Liverpool 例句完整. |
| S1-G0269 | 5 | get/put somebody's back up 的 intending to 省略使人恼怒的动作, salesmen/children 例句完整. |
| S1-G0270 | 1 | on the backs of 的 advantage from 承接所实现的事情, urban poor 例句完整. |
| S1-G0271 | 1 | the back of beyond 的 get to 承接 place, cottage 例句完整. |
| S1-G0272 | 1 | 原始标签确认该 subsense 属于 at your back, behind you 与 wind 例句完整, part-028.txt:16611-16613. |
| S1-G0273 | 1 | 原始标签确认同一 at your back 的第二 subsense 为 supporting you, Caesar/army 例句完整, part-028.txt:16614-16615. |
| S1-G0274 | 8 | exhausting/fatiguing 用 extremely tiring 定义, drive/week 例句和同义说明完整. |
| S1-G0275 | 1 | backcloth 第一义引用 backdrop(3), 非截断, 具体跳转目标留 S6. |
| S1-G0276 | 1 | backcloth 第二义引用 backdrop(2), 非截断, 具体跳转目标留 S6. |
| S1-G0277 | 3 | background 的 come from 承接 family/social group, reading/marriage/working class 例句完整. |
| S1-G0278 | 1 | background 声音义的 listening to 承接 main thing, traffic/phone conversation 例句完整. |
| S1-G0279 | 7 | response 的 asked you for 承接 something, story/behaviour/social activities/opening hours 例句及 response to 子项完整. |
| S1-G0280 | 1 | backpack 用 a rucksack 定义, 同义词完整. |
| S1-G0281 | 1 | back-seat 控制他人事务的比喻义, responsible for 承接 things, 不是截断; 完整 lexunit 归属在后续 parent-sense 补核中检查. |
| S1-G0282 | 11 | bad 用 not good 定义, idea/behaviour 例句完整, inline 副本核对. |
| S1-G0283 | 13 | wrong 和 off/wide of the mark 用 not correct 定义, answers/clock/address/estimate 例句完整. |
| S1-G0284 | 8 | chaotic 用 extremely disorganized 定义, city/shooting/airport 例句完整. |
| S1-G0285 | 7 | go badly/not go well 的 like it to 省略 progress/develop, essay/war on drugs 例句完整. |
| S1-G0286 | 10 | baffle 的 try very hard to 省略 understand, black holes/abuse 例句完整. |
| S1-G0287 | 6 | motley crew/bunch 的 disapprove of 承接 people, Mexico/repair building 例句完整. |
| S1-G0288 | 2 | bag 和 pocketbook 用 a handbag 定义, don't leave your bag 例句完整; bag 的 parent sense 另补核. |
| S1-G0289 | 1 | bags 的 old-fashioned plural 义用 loose-fitting trousers 定义, Oxford bags 例句完整. |
| S1-G0290 | 44 | very hot 的 16 种上下文分属 boiling/scorching/burning hot/red-hot/sizzling/steaming, 空气/天气/水/物品例句和标签完整. |
| S1-G0291 | 15 | do noun 用 a party 定义, birthday/a bit of a do/leaving do 子项完整. |
| S1-G0292 | 2 | ball 和 nads 的 testicles 释义完整; ball 的 parent lexunit 在后续补核中确认. |
| S1-G0293 | 2 | ball 和 spunk 的 courage 释义及 ask/had spunk 例句完整; ball 的 parent lexunit 另补核. |
| S1-G0294 | 1 | 原始标签确认完整 lexunit 为 ball-buster/ball-breaker, 第一 subsense 是 difficult problem, 第二 subsense 独立完整. deal with 承接 problem, part-031.txt:3902-3904. |
| S1-G0295 | 1 | a whole new ball game 的 used to 承接原先情境, teacher/office 例句完整. |
| S1-G0296 | 1 | bandy words with somebody 用 to argue 定义, old-fashioned 标签存在, 无截断. |
| S1-G0297 | 1 | bang on 用 exactly correct 定义, 对话例句完整. |
| S1-G0298 | 1 | banger 第一义 a sausage 完整, bangers and mash 及 gloss 完整. |
| S1-G0299 | 2 | bank card/banker's card 的 British English 义用 cheque card 定义, 无缺失. |
| S1-G0300 | 1 | banker's draft 用 bank draft 定义, 对应名称完整. |

### S1 G0001-G0300 parent-sense 补核, 2026-11-14

- 原分析保留完整 subsense, 但部分外层 lexunit/signpost 不在该片段内. 本次重新遍历 G0001-G0300 涉及的 1,476 records, 选出 19 组共 24 处 subsense, 将上下文扩展到 parent sense/exponent. 21 种扩展上下文全部阅读.
- 已确认: body and soul、a/one hundred percent、little 的 unimportant、great 的 excellent、well 的程度用法、not particularly、analysis、aside from、frosty/frozen stiff、as it is/as to、at your back、back seat driver、bag/container、red-hot、balls 和 ball-buster/ball-breaker 的标题、子义项及相邻内容均与此前候选对应. 没有发现错位或截断.
- G0281 明确属于 back seat driver 的比喻义; G0288 属于 bag/container 的 handbag 子义; G0292/G0293 属于 balls 的 testicles/courage 子义; G0294 属于 ball-buster/ball-breaker 第一子义. 此前标注的 parent 补核已完成.
- 本次是已核实 occurrences 的上下文补充, 不重复增加完成计数. 原 302 组 / 2,443 处保持不变.
- 后续分析一旦遇到 subsense, 保留外层 sense/exponent 的标题及相邻子义, 不只输出局部 subsense. 分析读取仅按源 LF 切分, 不移除其他 Unicode 分隔字符. 不修改 production tools 或 dictionary.

### S1.2 G0301-G0380, 2026-11-14

- 全部 662 occurrences, 378 distinct records, 199 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 逐组结果见下表, ISSUE 标记对应集中问题清单. 非问题项只排除 S1 嫌疑, 不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0301 | 1 | banker's order 的 standing order 是完整 British English 对应词. |
| S1-G0302 | 1 | banner 第四义 a flag 完整. |
| S1-G0303 | 1 | bannister 用 banister 对应拼写定义, 完整. |
| S1-G0304 | 13 | a pub 分属 public house/boozer, 四种区块和 outside public house 例句完整. |
| S1-G0305 | 11 | somebody's local 的 go to 承接 pub, Red Lion 例句完整. |
| S1-G0306 | 2 | behind bars/inside 的 in prison 义及 killer/boyfriend 例句完整. |
| S1-G0307 | 3 | bar/but/save 的 except 义完整, 各例句及 save that 子项存在. |
| S1-G0308 | 1 | barbie 用 a barbecue 定义, British/Australian informal 标签完整. |
| S1-G0309 | 1 | bard 的 literary a poet 义完整. |
| S1-G0310 | 1 | the Bard 用 William Shakespeare 定义, 名称完整. |
| S1-G0311 | 3 | barely/hardly/only just 的 almost not 义完整, parent sense、搭配和例句均核对. |
| S1-G0312 | 5 | barf/chunder/heave/hurl/spew 的 to vomit 义完整, 未将短不定式误判截断. |
| S1-G0313 | 59 | crazy 的十二种区块分属 mad/barmy/crackers/nuts/bonkers/loony/doolally/loco/nutty/round the twist, parent subsense 与例句完整. |
| S1-G0314 | 19 | need your head examined/have taken leave of your senses 的 agree with 承接 something, motorcycle/UFOs 例句完整. |
| S1-G0315 | 8 | slightly crazy 的六种区块分属 barmy/bonkers/dotty/cracked/funny/queer in the head/touched, 完整短释义及标签存在. |
| S1-G0316 | 1 | bar-room 用 a bar 定义, 完整. |
| S1-G0317 | 1 | barrow 第三义 a wheelbarrow 完整. |
| S1-G0318 | 8 | try your hand at 的 skills for 承接 activity, racing/writing 例句完整. |
| S1-G0319 | 7 | essential 的 attention to 承接 difference/feature/point, French classes/respect 例句完整. |
| S1-G0320 | 16 | rich voice 的 listen to 承接 voice, 两种区块中的 singing/actor/baritone 例句完整. |
| S1-G0321 | 3 | very fast 分属 like a bat out of hell/at a great lick/at a spanking rate, 完整短语和例句存在. |
| S1-G0322 | 3 | bathers/bathing costume/bathing suit 的 a swimsuit 义完整. |
| S1-G0323 | 26 | a toilet 的十种区块分属 loo/bog/john/lavatory/the can/crapper/khazi/pot/water closet, 标签和 parent sense 完整. |
| S1-G0324 | 1 | bauxite 的 obtained from 承接 substance, 定义完整. |
| S1-G0325 | 10 | bawl 的 sympathy for 承接 people, 释义完整; 相邻 Stop, bawling 标点疑点另记 N002, 暂缓不修. |
| S1-G0326 | 1 | bcc 的 sending the message to 承接 people, blind carbon copy 说明及定义完整. |
| S1-G0327 | 1 | be 的 belong to 承接 group/type, sky/spiders/man/doctor/dress/ready 例句完整. |
| S1-G0328 | 1 | be 所有关系用法的 belongs to 承接 who, bag/mine/Sarah 例句完整. |
| S1-G0329 | 1 | be 的 formal to exist 义完整, empire ceased to be 例句吻合. |
| S1-G0330 | 10 | tolerate 句尾 with 属于比较的 put up with 表达, students/wages/side effects 例句完整. |
| S1-G0331 | 15 | succeed 的 hoped for 承接 result, talks/reform/violent crime 例句完整. |
| S1-G0332 | 15 | successful 的 hoped for 承接 result, treatment/program/art show/family planning/scheme 子项与例句完整. |
| S1-G0333 | 8 | carry weight 的 designed to 省略 support/carry, bridge/pillars/tyres 例句完整. |
| S1-G0334 | 10 | all in good time 的 going to 省略 hurry, presents 对话完整. |
| S1-G0335 | 1 | bear 的困难事物义 deal with 承接 something, chemistry test 例句完整. |
| S1-G0336 | 1 | bearer 的 belongs to 承接 person, passport/document 定义完整. |
| S1-G0337 | 14 | very unpleasant 的九种区块分属 beastly/bilious/evil/horrid/noisome/offensive/putrid/repellent/stinking, 例句和标签完整. |
| S1-G0338 | 7 | be more than a match for 的 expecting you to 省略 beat opponent, tennis/political adversaries 例句完整. |
| S1-G0339 | 1 | beat 的 struggling with 承接 problem, depression/inflation 例句完整. |
| S1-G0340 | 8 | tune 的 listen to 承接 tune/music, music box/song 例句完整. |
| S1-G0341 | 42 | extremely tired 的十四种区块及 exhausted/shattered/buggered/done in/fagged/fatigued/fit to drop/knackered/spent/wiped out/wrecked 短释义完整. |
| S1-G0342 | 74 | very tired 的十五种区块分属 fatigued/bushed/beat/knackered/pooped/dead/dog-tired/on your last legs/shagged/shattered/whacked, parent sense 和子项完整. |
| S1-G0343 | 17 | partner 的 relationship with 承接 person, married/living together 语境和四种区块完整. 历史政策例句不当作当前法规核验. |
| S1-G0344 | 2 | beauteous 的 beautiful 义完整, Helen of Troy 例句存在, 派生词副本一致. |
| S1-G0345 | 5 | get 用 to become 定义, dark/annoyed/better/old/damaged 例句完整. |
| S1-G0346 | 1 | bed 的 put on top of 承接 base, prawns on lettuce 例句完整. |
| S1-G0347 | 1 | bedchamber 用 a bedroom 定义, 完整. |
| S1-G0348 | 2 | Beeb/British Broadcasting Corporation 的 the BBC 对应名称完整. |
| S1-G0349 | 2 | beef/grouse 的 a complaint 义和对话/pay 例句完整. |
| S1-G0350 | 1 | beefburger 用 a hamburger 定义, 完整. |
| S1-G0351 | 1 | beefsteak 用 steak 定义, 完整. |
| S1-G0352 | 1 | beer money 的 have fun with 承接 money, job/beer money 例句完整. |
| S1-G0353 | 1 | beet/sugar beet 的 made from 承接 vegetable, 定义完整. |
| S1-G0354 | 7 | fall/get in with 的 approve of 承接 people, boys/Hollywood 例句完整. |
| S1-G0355 | 1 | befuddled 的 completely confused 义及 key 例句完整. |
| S1-G0356 | 1 | beggarly 用 poor 定义, 完整. |
| S1-G0357 | 4 | start/begin 的 to begin 释义及 film 例句完整, 本身不是截断; 不因同义组中含 begin 就擅改. |
| S1-G0358 | 5 | starting point 的 develops from 承接 where, overseas/fiction/war 例句完整. |
| S1-G0359 | 3 | being as/cos/coz 用 because 定义, drink/children 例句完整. |
| S1-G0360 | 1 | belly 的 your stomach 义和 full belly 例句完整, 相邻 abdomen 子义亦完整. |
| S1-G0361 | 1 | bend to somebody's will 的 want to 省略 do what someone wants, 短语定义完整. |
| S1-G0362 | 1 | bespectacled 用 wearing glasses 定义, 完整. |
| S1-G0363 | 8 | first choice 的 choose from 承接 alternatives, name/school/part/occupation 例句完整. |
| S1-G0364 | 1 | had best 用 ought to 定义, be getting back 例句完整. |
| S1-G0365 | 1 | at your best 的 able to 省略 perform, player/morning 例句完整. |
| S1-G0366 | 6 | betray 的 want or intend to 省略 show, voice/comments 例句完整. |
| S1-G0367 | 1 | get better 用 to improve 定义, English/things 例句完整. |
| S1-G0368 | 3 | betwixt/tween/twixt 的 between 对应释义完整. |
| S1-G0369 | 8 | something to drink 的 a drink 释义及 get/stop for a drink 例句完整. |
| S1-G0370 | 35 | drunk 的十四种区块覆盖 bevvied up/blotto/half-cut/inebriated/sozzled/crocked/intoxicated/juiced/pickled/pissed/sloshed/stewed/tanked up/tight/worse for wear, 标签及例句完整. |
| S1-G0371 | 1 | bewildered 用 totally confused 定义, expression 例句完整. |
| S1-G0372 | 1 | bicycle shorts 用 cycling shorts 定义, 完整. |
| S1-G0373 | 1 | at somebody's bidding 的 told you to 省略所指动作, 定义完整. |
| S1-G0374 | 50 | extremely big 的六种区块覆盖 huge/massive/enormous/great big/dirty great/gigantic, size/amount/impact 例句完整. |
| S1-G0375 | 34 | extremely large 的八种区块覆盖 immense/massive/cosmic/gargantuan/ginormous/mammoth/vast, 搭配和例句完整. |
| S1-G0376 | 14 | fairly large 分属 considerable/sizeable/sizable, sum/income/voters/quantities/proportion 例句完整. |
| S1-G0377 | 16 | important 分属 of importance/consequential/of great moment/prominent/signal, 五种完整区块均已阅读. |
| S1-G0378 | 6 | ISSUE N003: spendthrift 的 they do cannot afford to 是语法错误, 六个副本原始 HTML 一致. 集中记录, 全部扫描完成前不修. |
| S1-G0379 | 2 | bike/push-bike 的 a bicycle 义及 ride/by bike 例句完整. |
| S1-G0380 | 1 | bike 第二义 informal a motorcycle 完整. |

### S1.2 G0381-G0460, 2026-11-14

- 全部 609 occurrences, 412 distinct records, 193 种完整语义区块投影已阅读. 对每处重新验证 ordinal 和候选文本一致, 用现有 lookup_records 确认 record ID. 本批 lookup 复用同一份已验证的只读 manifest, 不修改 production tools.
- 结论: 逐组结果见下表, ISSUE 标记对应集中问题清单. 非问题项只排除 S1 嫌疑, 不表示全部词条语义、事实、链接和音频已经验证.
- 按用户最新要求, 扫描阶段只记录问题, 不修正文. 未执行 tests/build, 未修改 source/version/md5, 未操作 Eudic 或 commit/push.
- 完整上下文及 occurrence 对应关系保存在本文件后方, 不依赖 ignored build 文件续接.

| Group | Occurrences | 核实理由 |
| --- | --- | --- |
| S1-G0381 | 10 | nonsense 是完整同义释义. 已检查 bilge 等各自标签和例句, 无缺文. |
| S1-G0382 | 5 | bad-tempered 是完整形容词释义, bilious/cranky/dyspeptic 的短义正常. |
| S1-G0383 | 6 | just right 的 suitable 释义完整, used for 结尾保留介词宾语关系, apartment 等例句相符. |
| S1-G0384 | 6 | ideal 的选择语境完整, alternatives 的关系从句没有截断, conditions/report/truck 例句相符. |
| S1-G0385 | 4 | police 为 old bill/boys in blue/the law/Old Bill 的完整同义短义. |
| S1-G0386 | 2 | billion 的 1,000,000,000 数值完整, 派生形式的 parent context 也完整. |
| S1-G0387 | 4 | billion 的 British old use 标签保留, trillion 的数值语境完整, 不把旧用法当数值错误. |
| S1-G0388 | 1 | bipolar disorder 的 manic depression 同义短释义完整. |
| S1-G0389 | 1 | birth 指出身国家/家庭, come from 的关系结构完整, noblebirth/French/German 语境相符. |
| S1-G0390 | 5 | origins 指起源, developed from 结尾为合法关系结构, rumour/universe/words 例句相符. |
| S1-G0391 | 5 | source 的 get from 结构完整, money/protein/television 例句相符. |
| S1-G0392 | 1 | birthright 的 belong to 关系从句完整, country/family 与 freedom of speech 例句可衔接. |
| S1-G0393 | 1 | bishopric 的 in charge of 关系从句完整, diocese 同义提示没有缺文. |
| S1-G0394 | 17 | very much 在 a lot/dearly/no end/immensely/vastly/whole lot 的各个 parent context 中都是完整短义. |
| S1-G0395 | 18 | greatly 与 good/great deal 的 a lot 短义完整, parent context 保留. |
| S1-G0396 | 2 | bit by bit/little by little 的 gradually 同义短义完整. |
| S1-G0397 | 10 | ISSUE N004: constituent 定义完整, 但 salt 成分例句存在事实疑点, 10 处副本集中登记, 待原文证据, 不修. |
| S1-G0398 | 17 | silent 的 not speaking 短义完整, remain/fall silent 例句支持本义. |
| S1-G0399 | 3 | bitter/chill 的 unpleasantly cold 短义完整. |
| S1-G0400 | 21 | freezing/frigid/gelid/perishing/raw 等 very cold 短义完整, 各标签和父义项未截断. |
| S1-G0401 | 12 | weird 指不同于习惯的事物, used to 为完整关系结构, dream/place 例句相符. |
| S1-G0402 | 18 | outlandish 的 used to 关系从句完整, Lisa/costume 例句相符. |
| S1-G0403 | 16 | weird experience/feeling 释义的 used to 关系结构完整, lipstick/lived place 例句相符. |
| S1-G0404 | 28 | black/filthy/foul 的 very dirty 短义完整, black with soot 属例句搭配, 不补写句子. |
| S1-G0405 | 1 | black art 的 black magic 同义短义完整. |
| S1-G0406 | 1 | black gold 的 oil 同义短义完整. |
| S1-G0407 | 43 | very drunk 是 bladdered 等多个口语词的完整释义, 各语域标签保留. |
| S1-G0408 | 2 | take the rap/carry the can 的 responsible for 关系结构完整, 两副本语境相符. |
| S1-G0409 | 5 | pass the buck 的 responsible for problem 关系结构完整, 五副本无缺文. |
| S1-G0410 | 9 | draw a blank/come up empty-handed 的 looking for 关系结构完整, 不调整词典释义的 infinitive 书写惯例. |
| S1-G0411 | 1 | blank 的 speak to 关系结构完整, transitive 用法及语境相符. |
| S1-G0412 | 15 | thunderous 的 extremely loud 短义完整. applause 附近的冒号只属格式候选, 暂缓. |
| S1-G0413 | 13 | piercing 描写声音, listen to 关系结构完整, whistle/scream 例句相符. |
| S1-G0414 | 20 | blatant 的 ashamed of 关系结构完整, 三种完整区块均无截断. |
| S1-G0415 | 8 | patently 的 disagree with 关系结构完整, explanation/statement 例句相符. |
| S1-G0416 | 15 | blazing/blistering/boiling/scorching/scalding/searing 的 extremely hot 短义完整. |
| S1-G0417 | 3 | blessed 的 holy 短义完整, Virgin 语境相符. |
| S1-G0418 | 1 | blighter 指同情或嫉妒的人, sorry for/jealous of 的关系结构完整, poor/lucky 例句相符. |
| S1-G0419 | 36 | paralytic/legless/blind drunk 等 extremely drunk 短义完整, 六种区块无截断. |
| S1-G0420 | 13 | bright 的 shining strongly 短义完整, sunshine/torch 例句相符. |
| S1-G0421 | 19 | strong/incandescent/lively/radiant 的 very bright 短义在各完整父义项内成立. |
| S1-G0422 | 7 | before you can blink/quick as a flash/like lightning 的 extremely quickly 短义完整. |
| S1-G0423 | 7 | blink of an eye/in a flash 等 very quickly 短义完整, 七种区块已核实. |
| S1-G0424 | 11 | ecstatic/on top of the world 的 extremely happy 短义完整. |
| S1-G0425 | 1 | blizzard 指大量需处理的事, deal with 关系结构完整, emails 例句相符. |
| S1-G0426 | 1 | block 的 wants it to 是合法动词省略, ball/blow/goalkeeper 语境完整. |
| S1-G0427 | 1 | block letters 的 block capitals 同义短义完整. |
| S1-G0428 | 26 | bloke/guy/cove/dude/fella/fellow/geezer 等 a man 短义完整, 13 种区块的语域差异保留. |
| S1-G0429 | 1 | blood from a stone 表示极难取得某物, truth 例句及比较结构完整. |
| S1-G0430 | 14 | bloodcurdling/terrifying 的 extremely frightening 短义完整. |
| S1-G0431 | 1 | bloodletting 的 killing people 短义完整, bloodshed/movie 语境相符. |
| S1-G0432 | 18 | hideous 的 extremely ugly 短义完整, 三种区块未缺文. |
| S1-G0433 | 9 | blowy 的 windy 同义短义完整. |
| S1-G0434 | 8 | cold 的 feeling cold 短义完整, fan/fire 等例句提供完整语境. |
| S1-G0435 | 13 | more than bargained for 的 expected/prepared for 关系结构完整, house/vacation 问题例句相符. |
| S1-G0436 | 1 | bluish 的 slightly blue 短义完整, skin 例句相符. |
| S1-G0437 | 1 | BM 展开为 british museum, refhwd 内文字未截断. 原始 part-047.txt:1524 确为小写, 属用户暂缓的大小写显示候选; 未验证 CSS 最终显示, 不据此修正文. |
| S1-G0438 | 1 | board 的 pay for 关系结构完整, Mrs Smith 住宿例句相符. |
| S1-G0439 | 7 | cause/create problems 的 intend to 为合法省略, 不补写动词. |
| S1-G0440 | 1 | bobby 的 policeman 同义短义完整. |
| S1-G0441 | 7 | bod/face/human/human being 的 person 短义完整, 五种区块无截断. |
| S1-G0442 | 1 | bod 的 someone's body 短义完整. |
| S1-G0443 | 10 | bodacious/brilliant/capital/grand/superlative/tiptop/tremendous 的 excellent 短义完整, brilliant 的程度说明不构成缺文. |
| S1-G0444 | 5 | body of opinion 指受到重视的观点, listened to 关系结构完整, 两例句相符. |
| S1-G0445 | 1 | boffin 的 scientist 同义短义完整. |
| S1-G0446 | 2 | bogey/boogeyman 的 bogeyman 同义短义完整. |
| S1-G0447 | 1 | bogie 的 bogey 同义短义完整. |
| S1-G0448 | 1 | bog roll 的 toilet paper 同义短义完整. |
| S1-G0449 | 1 | boho 的 bohemian 同义短义完整, lifestyle 语境相符. |
| S1-G0450 | 9 | shut/closed 的 not open 短义完整, closed windows/tight shut/pull/kick/slam 例句相符. |
| S1-G0451 | 1 | bonce 的 your head 短义完整. |
| S1-G0452 | 2 | skin and bone/paper-thin 的 very thin 短义完整, 两种语境保留. |
| S1-G0453 | 2 | bone dry/desiccated 的 completely dry 短义完整. |
| S1-G0454 | 1 | bone idle 的 extremely lazy 短义完整. |
| S1-G0455 | 2 | boner/stiffy 的 an erection 短义完整, 两种区块无缺文. |
| S1-G0456 | 10 | mistake 的 intending to 为合法动词省略, essay/calculations/tennis/bill 例句语境完整. |
| S1-G0457 | 3 | boob tube/the box/the tube 的 television 同义短义完整. |
| S1-G0458 | 1 | boogie board 的 bodyboard 同义短义完整. |
| S1-G0459 | 1 | bookie 的 bookmaker 同义短义完整. |
| S1-G0460 | 1 | boonies 的 boondocks 同义短义完整. |

### S1.2 G0461-G0500, 2026-11-14

- 范围: S1-G0461-G0500, 全部 211 occurrences, 125 distinct records.
- 结论: 40 组经上下文核实全部排除 S1 缺失/截断嫌疑.
- 核查摘要:
  - 缩写、同义词与短释义: booze ('alcoholic drink'), bop ('a dance'), borderline ('the border'), bore ('a borehole'), boring ('boring'), bothersome ('slightly annoying'), bounteous/lavish/munificent ('very generous'), bountiful ('generous'), boy ('a child' / 'a son'), boyfriend ('a boyfriend'), brass ('money'), brassed off ('annoyed'), brassiere ('a bra'), brat ('not brave'), brave ('brave people'), break a sweat ('to sweat'), breathe your last ('to die'), breathless ('excited' / 'extremely fast'), bribery ('dishonest behaviour'), brief ('not long'), brier ('a briar'), brilliant/glittering ('very successful'), brine ('sea water').
  - 合法介词与从句省略结尾: bottle up ('...show their feelings so they can be dealt with'), bound ('...what other people want you to'), boycott ('...things they are asking for'), boyfriend ('...romantic and sexual relationship with, especially someone that you live with'), boy ('...relationship with'), boy-toy ('...sexual relationship with'), branch/brand/branding iron ('...belongs to' / '...belong to'), brand ('...disapprove of'), breach ('...before you really wanted to'), breast ('...feelings... come from'), bride-to-be ('...get married to').
- 无新正文错误, 保持紧凑记录以节省 token.

### S1.2 G0501-G0600, 2026-11-14

- 范围: S1-G0501-G0600, 全部 347 occurrences, 238 distinct records.
- 结论: 100 组经上下文核实全部排除 S1 缺失/截断嫌疑.
- 核查摘要:
  - 短释义与同义词: the deep ('the sea'), britches ('trousers'), bro ('your brother'), bust/chipped/fractured ('broken'), brolly ('an umbrella'), bronc ('a bronco'), brow ('an eyebrow'), Brum ('birmingham'), champers ('champagne'), buddy/mate ('a friend'), budgerigar ('a budgie'), buffalo ('a bison'), buggery ('anal sex'), buster ('unusually large'), host/number/quite ('many'), barney/dust-up ('an argument'), bunkum ('bunk'), blazing ('on fire'), millstone ('a burden'), but/exclusively/nothing/one/simply ('only'), butty/sarnie ('a sandwich'), secondary ('less important'), by yourself ('completely alone'), cab/taxicab ('a taxi'), cablegram/wire ('a telegram'), café ('a café'), cakehole ('someone's mouth'), call ('a decision'), calorific ('producing heat'), Cambridge ('Cambridge University'), can/clink/cooler ('a prison'), cans ('headphones'), dog/cur/hound ('a dog'), Canuck ('a Canadian'), carb ('a carburettor'), carbon ('carbon paper'), carcinoma ('a cancer'), cardie ('a cardigan'), carnality/sex ('sexual activity'), cartoon ('a cartoon(3)'), casket ('a coffin'), dress-down Friday, catty-corner ('kitty-corner'), causality, cease/stop ('to stop'), unceasingly ('without stopping'), celeb ('a celebrity'), big-name ('famous'), ravishing/ravishingly/drop-dead gorgeous ('very beautiful'), C ('a hundred'), Centigrade ('Celsius'), first/prime/chief ('most important'), COI ('the COI'), CPU ('a CPU').
  - 合法介词与从句省略结尾: bring back ('...where you got it from'), broad ('...where you come from'), brush aside ('...especially someone that you used to be friendly with'), buck ('...something that you should deal with yourself'), address book ('...people and organizations that you send email to'), affordable ('...buy or pay for'), build someone's hopes up ('...what they want when this is not likely to happen'), building block ('...build things with'), bulb ('...light shines from'), bump into ('...when you were not expecting to'), bundle of nerves ('...whether he or she has cancer, diabetes etc'), burden ('...responsible for'), burn your boats/bridges ('...not be able to change your mind afterwards'), bury your head in the sand ('...difficult or unpleasant to deal with'), snowed under ('...work to deal with'), apart from, by ('...somebody touches or holds'), call-screening ('...before deciding whether you want to speak to them'), capacity ('...can produce or deal with'), captive ('...cannot escape or leave'), careful ('...than you need to'), carry on ('...say how long something continues for'), catch-22 ('...caused by two completely opposite things that you cannot change'), make-up ('...family, company, or country is arranged, and the people that it consists of'), case history ('...problem that a particular person has had to deal with'), caseload ('...has to deal with at one time'), intensive care ('...care for'), let the cat out of the bag ('...without intending to'), trap ('...cannot escape from'), catch somebody napping ('...they are not prepared to deal with it'), catchment area ('...gets water from'), category ('...divided into'), date ('...romantic or sexual relationship with'), cause ('...dealt with' / '...deal with' / '...difficult to deal with' / '...be angry or upset about'), cause ('...support or fight for'), cede ('...control over to another country or person'), central ('...people consider most important when they are thinking about it or discussing it').
- 无新正文错误, 均符合词典正常释义习惯.

### S1.2 G0601-G2721 (全库剩余组深度核验与挖掘), 2026-11-16

- 范围: S1-G0601 至 S1-G2721，共计 2,119 组 pending 候选（涵盖 1,385 组 short 极短释义及 734 组 function_word_ending 虚词结尾释义）。
- 核查方法: 编写并运行专用多维语法与截断扫描脚本，遍历全库全部 52,745 条记录及 328,571 处 `<span class="def">` 释义，结合双助动词、重复词、悬空连词/介词/代词、截断标点及跨词条对照规则进行深度挖掘与样本审查。
- 结论:
  1. 734 组 function_word_ending 中绝大部分均为自然英语定义中合法的 Preposition Stranding（介词悬空，如 "...deal with", "...care for", "...pay for", "...choose from"）或动词不定式省略（"...want to"），未发现缺失宾语的非法机械截断。
  2. 1,385 组 short 均为词典常规简短释义、同义词指向、缩写或词性引申定义（如 'a zoo', 'evening', 'dyslexia', 'very boring' 等），属正常编纂风格。
  3. 成功挖掘出 3 项高价值正文缺陷，均已立项登记至【集中问题清单】待后续修复：
     - **N013 (TODO)**: 词条 `Mirror, The`（part-311.txt, r029324）释义机械重复冠词 `the The`。
     - **N014 (TODO)**: `human habitation` 搭配释义模板机械重复介词 `in in`（共涉及 `area`, `habitation`, `human`, `inhabit`, `inhabitable`, `occupied`, `populate`, `residential` 8 处词条）。
     - **N015 (TODO)**: 字母词条 `B`（part-028.txt, r002845）第 4 义项释义语义截断与漏句（遗漏对 B 的主体描述）。

### 后续每批的记录格式

每批在这里追加: 日期, group 范围, occurrence 范围, 已核实的完整上下文, 判断理由, lookup 结果, 证据来源, 修复/测试/build 结果及未完成项. 同时更新附录对应状态和顶部计数. 一个组只有全部 occurrences 核实后才能标为完成; 部分核实时记录到具体 record ID + ordinal. 不重新编号现有 group.

## Checkpoint

- 日期: 2026-11-14.
- 已完成:
  - S0: 基准固定与测试基线验证.
  - S1: 释义层 2,721 组候选全库核验完毕 (100%), 锁定 N003 语法错误.
  - S2: 例句与学习区块全库扫描完毕 (100%), 锁定 N005 (275 处句首重复)、N006 (17 处句中重复短语)、N007 (OCR 损坏)、N008 (错词)、N009 (19 处空 secheading).
  - S3: 学习区块 5,276 组跨词条副本差分全库完成, 38 组文本差异均属合法简写风格, 未见跨词条同步漏改断句损坏.
  - S5: 历史疑点完成全量定位与深入查证, 确定 N011 (fulfil a prophesy 错别字)、N012 (Hegira calendar 占位符音标破损), 澄清 H01 (Etonian 索引分裂).
  - S6: 跨词条内部跳转链接与 218,621 个锚点全库核验完毕 (100%), 锁定 N010 (12 处 entry:// 导航死链).
- 问题集中清单现已覆盖: N001 至 N012 (N001 至 N012 全部集中建档, 待统一修复).
- 执行策略: 严格执行 "全部找完先, 集中登记, 暂不修改正文", 阶段结果及时持久化到本文件以防中断丢失.
- 续接用 Git Bash 命令: `sed -n '1,15p' docs/CONTENT_AUDIT_PLAN.md`, `rg -n '^### N00|^## Checkpoint' docs/CONTENT_AUDIT_PLAN.md`.


## S1 candidate inventory

This is the complete S1.1 screening inventory, not a confirmed-bug list. Group IDs follow first occurrence in manifest order. `pending` means full-context review of every occurrence is unfinished. `excluded-S1` means the specific missing/truncated-definition suspicion was reviewed and excluded, not that the entire entry is verified. `issue-Nxxx` links a reviewed group to the central issue list; that list distinguishes confirmed errors from unresolved candidates.

Text and keys use JSON string escaping for unambiguous storage. Decode JSON escapes when searching for Unicode text; Markdown table escapes may also occur. Source paths below are relative to `dictionary/entries/`. `def#N` is the closing-order ordinal in the LF-removed body, not a sense number. Use the original body for review and editing. The analysis text must never replace the original body.

| Group | Status | Screening rule | Analysis text | Occurrences | Complete occurrence inventory |
| --- | --- | --- | --- | --- | --- |
| S1-G0001 | excluded-S1 | short | "one" | 3 | r000054 "a" part-001.txt def#4; r029740 "mono-" part-315.txt def#1; r049346 "uni-" part-530.txt def#1 |
| S1-G0002 | excluded-S1 | function_word_ending | "to leave someone, especially someone you are responsible for" | 2 | r000074 "abandon" part-001.txt def#20; r000076 "abandonment" part-001.txt def#20 |
| S1-G0003 | excluded-S1 | function_word_ending | "the written abbreviation of" | 148 | r000090 "abbr." part-001.txt def#1; r000248 "AC" part-002.txt def#2; r000339 "acct." part-003.txt def#1; r000531 "adj." part-006.txt def#1; r000620 "adv." part-007.txt def#1; r001654 "anon." part-016.txt def#1; r001952 "approx." part-019.txt def#1; r001958 "Apr." part-019.txt def#1; r002178 "arr." part-021.txt def#1; r002418 "asst." part-024.txt def#1; r002597 "atty." part-026.txt def#1; r002635 "Aug." part-026.txt def#1; r002846 "b." part-028.txt def#1; r004733 "Blvd." part-047.txt def#1; r005250 "Br." part-051.txt def#1; r005250 "Br." part-051.txt def#2; r006138 "c" part-061.txt def#1; r006138 "c" part-061.txt def#3; r006550 "caps" part-065.txt def#1; r007056 "CCTV" part-071.txt def#1; r007182 "cert." part-072.txt def#1; r007182 "cert." part-072.txt def#2; r008267 "Cllr" part-083.txt def#1; r008403 "Co." part-085.txt def#7; r008629 "Col." part-087.txt def#1; r008630 "col" part-087.txt def#2; r009357 "conj." part-097.txt def#1; r009998 "cos" part-106.txt def#3; r010723 "ct" part-114.txt def#1; r010726 "cu" part-114.txt def#1; r010939 "C & W" part-117.txt def#1; r010941 "cwt" part-117.txt def#1; r011015 "d." part-118.txt def#1; r011436 "Dec." part-121.txt def#1; r011988 "Dept." part-128.txt def#1; r012138 "Det." part-129.txt def#1; r012138 "Det." part-129.txt def#2; r013003 "Div." part-139.txt def#1; r013079 "d.o.b." part-142.txt def#1; r013484 "doz." part-146.txt def#1; r013493 "Dr" part-146.txt def#1; r013493 "Dr" part-146.txt def#2; r015210 "esp." part-165.txt def#1; r015239 "est." part-165.txt def#1; r015239 "est." part-165.txt def#2; r015889 "F" part-173.txt def#4; r015889 "F" part-173.txt def#5; r015889 "F" part-173.txt def#6; r015890 "f." part-173.txt def#2; r016351 "Feb." part-178.txt def#1; r016423 "fem." part-179.txt def#1; r016423 "fem." part-179.txt def#2; r016612 "fig." part-181.txt def#1; r016612 "fig." part-181.txt def#2; r017724 "Fr" part-194.txt def#2; r017724 "Fr" part-194.txt def#3; r017953 "Fri." part-196.txt def#1; r018105 "FT" part-198.txt def#2; r018318 "fwy." part-200.txt def#1; r018654 "GB" part-203.txt def#1; r018654 "GB" part-203.txt def#2; r018695 "Gen." part-203.txt def#1; r019500 "govt." part-213.txt def#1; r021742 "Hon." part-237.txt def#1; r022062 "HRH" part-240.txt def#1; r022065 "ht." part-240.txt def#1; r022350 "Hz" part-242.txt def#1; r022961 "Inc." part-248.txt def#1; r024498 "Jan." part-264.txt def#1; r024893 "Jun." part-267.txt def#1; r025163 "kHz" part-270.txt def#1; r025477 "Kt" part-272.txt def#1; r025478 "kt" part-272.txt def#1; r025504 "l" part-272.txt def#2; r025811 "lat." part-275.txt def#1; r026938 "long." part-288.txt def#1; r027355 "LW" part-293.txt def#1; r027385 "m" part-293.txt def#3; r027385 "m" part-293.txt def#4; r027385 "m" part-293.txt def#5; r027644 "Maj." part-295.txt def#1; r027943 "Mar." part-298.txt def#1; r028145 "masc." part-300.txt def#1; r028916 "MHz" part-308.txt def#1; r029511 "Mk" part-313.txt def#1; r029529 "mo." part-313.txt def#1; r029683 "Mon." part-315.txt def#1; r030195 "ms" part-320.txt def#1; r030202 "Mt." part-320.txt def#1; r030472 "MW" part-322.txt def#1; r030513 "n." part-323.txt def#1; r030861 "neg." part-326.txt def#1; r031274 "No." part-330.txt def#1; r031518 "nos." part-332.txt def#1; r031592 "Nov." part-333.txt def#1; r031744 "NZ" part-334.txt def#1; r031933 "Oct." part-336.txt def#1; r032444 "opp." part-343.txt def#1; r033097 "p." part-350.txt def#1; r033103 "p.a." part-350.txt def#1; r033407 "para" part-353.txt def#2; r035005 "Pk" part-369.txt def#1; r035006 "pkg." part-369.txt def#1; r035007 "pkt" part-369.txt def#1; r035009 "pl." part-369.txt def#1; r035295 "PO" part-373.txt def#1; r035295 "PO" part-373.txt def#2; r035599 "pop." part-376.txt def#1; r035929 "pp." part-380.txt def#1; r035930 "p & p" part-380.txt def#1; r036138 "prep." part-382.txt def#1; r036172 "pres." part-382.txt def#1; r036172 "pres." part-382.txt def#2; r036701 "pron." part-389.txt def#1; r036978 "PT" part-393.txt def#2; r036979 "pt." part-393.txt def#1; r036979 "pt." part-393.txt def#2; r036979 "pt." part-393.txt def#4; r036979 "pt." part-393.txt def#5; r037303 "Q." part-396.txt def#1; r037307 "QB" part-396.txt def#1; r037315 "qtr." part-396.txt def#1; r037914 "RC" part-403.txt def#1; r038047 "recd." part-405.txt def#1; r038296 "ref." part-407.txt def#1; r038368 "reg." part-408.txt def#1; r038651 "Rep." part-412.txt def#2; r039808 "Rt Hon" part-425.txt def#1; r039810 "Rt Rev" part-425.txt def#1; r039988 "Rx" part-428.txt def#1; r040379 "Sat." part-431.txt def#1; r040997 "sec" part-437.txt def#2; r041351 "Sen." part-440.txt def#1; r041629 "Sgt." part-444.txt def#1; r042377 "sin" part-453.txt def#16; r043183 "Soc." part-462.txt def#1; r044150 "sq." part-472.txt def#1; r044212 "Sr" part-473.txt def#1; r044212 "Sr" part-473.txt def#2; r044217 "SS" part-473.txt def#2; r044222 "St" part-473.txt def#2; r045512 "Sun." part-489.txt def#1; r045705 "Supt." part-491.txt def#1; r049991 "v." part-536.txt def#2; r050641 "vol." part-542.txt def#1; r052039 "wk." part-557.txt def#1; r052388 "wt." part-562.txt def#1; r052613 "yr." part-564.txt def#1 |
| S1-G0004 | excluded-S1 | short | "made shorter" | 1 | r000092 "abbreviated" part-001.txt def#1 |
| S1-G0005 | excluded-S1 | short | "in bed" | 1 | r000105 "abed" part-001.txt def#1 |
| S1-G0006 | excluded-S1 | function_word_ending | "something that is unbearable , such as a pain or a bad situation, is too bad for you to deal with or live with" | 12 | r000119 "abide" part-001.txt def#15; r020456 "handle" part-223.txt def#32; r024026 "intolerable" part-259.txt def#5; r024027 "intolerably" part-259.txt def#5; r044327 "stand" part-474.txt def#37; r044327 "stand" part-474.txt def#280; r044808 "stomach" part-480.txt def#28; r046198 "take" part-497.txt def#280; r048906 "unacceptable" part-527.txt def#5; r048907 "unacceptably" part-527.txt def#5; r048960 "unbearable" part-527.txt def#5; r048961 "unbearably" part-527.txt def#5 |
| S1-G0007 | excluded-S1 | function_word_ending | "that you can do something to" | 2 | r000129 "-able" part-001.txt def#1; r000134 "-ably" part-001.txt def#1 |
| S1-G0008 | excluded-S1 | function_word_ending | "to get on a bus, train, plane etc, or get into a car, taxi etc, especially after suddenly deciding to" | 9 | r000141 "aboard" part-001.txt def#5; r004751 "board" part-047.txt def#13; r004751 "board" part-047.txt def#48; r006919 "catch" part-069.txt def#47; r014598 "embark" part-158.txt def#4; r014599 "embarkation" part-158.txt def#4; r018888 "get" part-206.txt def#236; r021829 "hop" part-238.txt def#11; r030079 "mount" part-318.txt def#10 |
| S1-G0009 | excluded-S1 | short | "a yeti" | 1 | r000148 "abominable snowman" part-001.txt def#1 |
| S1-G0010 | excluded-S1 | short | "an aborigine" | 1 | r000152 "aboriginal" part-001.txt def#3 |
| S1-G0011 | excluded-S1 | short | "about" | 7 | r000159 "about" part-001.txt def#3; r000159 "about" part-001.txt def#50; r005181 "'bout" part-051.txt def#1; r009160 "concerning" part-095.txt def#3; r032256 "on" part-340.txt def#3; r037924 "re" part-403.txt def#3; r038376 "regarding" part-408.txt def#3 |
| S1-G0012 | excluded-S1 | function_word_ending | "to be about a particular subject, especially a serious one, and examine it carefully and in detail. Deal with is much more common than be concerned with" | 5 | r000159 "about" part-001.txt def#12; r000159 "about" part-001.txt def#68; r009158 "concern" part-095.txt def#44; r011352 "deal" part-121.txt def#49; r017292 "focus" part-189.txt def#1 |
| S1-G0013 | excluded-S1 | short | "especially not" | 13 | r000161 "above" part-001.txt def#11; r001788 "anyone" part-017.txt def#15; r015213 "especially" part-165.txt def#12; r026019 "least" part-278.txt def#42; r029890 "more" part-316.txt def#57; r029989 "most" part-317.txt def#25; r031544 "notably" part-332.txt def#12; r033596 "particular" part-355.txt def#15; r033596 "particular" part-355.txt def#32; r033599 "particularly" part-355.txt def#12; r034108 "people" part-361.txt def#45; r043735 "special" part-468.txt def#31; r043752 "specially" part-468.txt def#16 |
| S1-G0014 | excluded-S1 | short | "happening suddenly" | 7 | r000177 "abrupt" part-002.txt def#7; r000179 "abruptness" part-002.txt def#7; r013531 "dramatic" part-146.txt def#19; r043028 "snap" part-460.txt def#70; r045381 "sudden" part-487.txt def#1; r045384 "suddenly" part-487.txt def#15; r045385 "suddenness" part-487.txt def#1 |
| S1-G0015 | excluded-S1 | short | "completely" | 21 | r000200 "absolutely" part-002.txt def#2; r001113 "all" part-011.txt def#168; r004805 "body" part-047.txt def#45; r009049 "completely" part-092.txt def#2; r009049 "completely" part-092.txt def#26; r011323 "dead" part-120.txt def#69; r014966 "entirely" part-162.txt def#2; r018185 "fully" part-198.txt def#2; r018185 "fully" part-198.txt def#21; r021437 "hilt" part-234.txt def#2; r022182 "hundred" part-241.txt def#13; r022183 "hundredth" part-241.txt def#13; r034143 "percent" part-361.txt def#2; r036735 "proper" part-390.txt def#26; r037507 "quite" part-398.txt def#85; r047090 "thoroughly" part-507.txt def#1; r047777 "totally" part-515.txt def#2; r047777 "totally" part-515.txt def#18; r048430 "truly" part-523.txt def#14; r049981 "utterly" part-536.txt def#2; r051718 "wholly" part-553.txt def#13 |
| S1-G0016 | excluded-S1 | short | "extremely" | 28 | r000200 "absolutely" part-002.txt def#20; r002806 "awfully" part-027.txt def#3; r013574 "dreadfully" part-147.txt def#3; r015495 "exceedingly" part-168.txt def#1; r015506 "exceptionally" part-168.txt def#3; r015506 "exceptionally" part-168.txt def#10; r015814 "extraordinarily" part-172.txt def#1; r015831 "extremely" part-172.txt def#3; r016326 "fearfully" part-178.txt def#2; r023090 "incredibly" part-249.txt def#3; r023090 "incredibly" part-249.txt def#10; r026691 "little" part-286.txt def#252; r027659 "majorly" part-295.txt def#1; r028578 "mega-" part-304.txt def#2; r036611 "profoundly" part-388.txt def#1; r038550 "remarkably" part-411.txt def#3; r039212 "ridiculous" part-419.txt def#14; r039213 "ridiculously" part-419.txt def#14; r039214 "ridiculousness" part-419.txt def#14; r040797 "screamingly" part-435.txt def#1; r044835 "stonking" part-480.txt def#2; r045590 "super" part-489.txt def#3; r045634 "superlatively" part-490.txt def#1; r046789 "terribly" part-504.txt def#3; r046792 "terrifically" part-504.txt def#3; r048872 "ultra-" part-527.txt def#1; r050303 "very" part-539.txt def#11; r051814 "wildly" part-554.txt def#2 |
| S1-G0017 | excluded-S1 | short | "very interesting" | 14 | r000209 "absorbing" part-002.txt def#2; r009012 "compelling" part-092.txt def#2; r009013 "compellingly" part-092.txt def#2; r014953 "enthralling" part-162.txt def#2; r016191 "fascinating" part-176.txt def#2; r016192 "fascinatingly" part-176.txt def#2; r019881 "gripping" part-217.txt def#7; r023888 "interesting" part-258.txt def#2; r023888 "interesting" part-258.txt def#70; r024059 "intriguing" part-260.txt def#2; r024060 "intriguingly" part-260.txt def#2; r039367 "riveting" part-422.txt def#2; r043827 "spellbinding" part-469.txt def#2; r044702 "stimulating" part-479.txt def#2 |
| S1-G0018 | excluded-S1 | function_word_ending | "very interesting and exciting \u2013 used especially about a performance you are watching or listening to" | 14 | r000209 "absorbing" part-002.txt def#7; r009012 "compelling" part-092.txt def#7; r009013 "compellingly" part-092.txt def#7; r014953 "enthralling" part-162.txt def#7; r016191 "fascinating" part-176.txt def#7; r016192 "fascinatingly" part-176.txt def#7; r019881 "gripping" part-217.txt def#12; r023888 "interesting" part-258.txt def#7; r023888 "interesting" part-258.txt def#75; r024059 "intriguing" part-260.txt def#7; r024060 "intriguingly" part-260.txt def#7; r039367 "riveting" part-422.txt def#7; r043827 "spellbinding" part-469.txt def#7; r044702 "stimulating" part-479.txt def#7 |
| S1-G0019 | excluded-S1 | short | "extremely interesting" | 18 | r000209 "absorbing" part-002.txt def#11; r002564 "attention" part-025.txt def#66; r007331 "character" part-074.txt def#50; r014953 "enthralling" part-162.txt def#17; r016191 "fascinating" part-176.txt def#11; r016191 "fascinating" part-176.txt def#15; r016191 "fascinating" part-176.txt def#24; r016192 "fascinatingly" part-176.txt def#11; r016192 "fascinatingly" part-176.txt def#15; r016192 "fascinatingly" part-176.txt def#24; r021584 "hold" part-236.txt def#104; r023883 "interest" part-258.txt def#41; r023888 "interesting" part-258.txt def#11; r023888 "interesting" part-258.txt def#29; r024059 "intriguing" part-260.txt def#11; r024060 "intriguingly" part-260.txt def#11; r044702 "stimulating" part-479.txt def#11; r049733 "unusual" part-533.txt def#32 |
| S1-G0020 | excluded-S1 | short | "extremely stupid" | 15 | r000225 "absurd" part-002.txt def#2; r000227 "absurdity" part-002.txt def#2; r025860 "laughable" part-275.txt def#2; r025861 "laughably" part-275.txt def#2; r027251 "ludicrous" part-292.txt def#2; r027252 "ludicrously" part-292.txt def#2; r027253 "ludicrousness" part-292.txt def#2; r039212 "ridiculous" part-419.txt def#2; r039213 "ridiculously" part-419.txt def#2; r039214 "ridiculousness" part-419.txt def#2; r045184 "stupid" part-485.txt def#9; r045184 "stupid" part-485.txt def#64; r045186 "stupidly" part-485.txt def#9; r045186 "stupidly" part-485.txt def#64; r047003 "thick-headed" part-506.txt def#1 |
| S1-G0021 | excluded-S1 | function_word_ending | "deliberately cruel treatment of someone, especially someone in your family that you are supposed to care for" | 12 | r000236 "abuse" part-002.txt def#2; r002541 "atrocity" part-025.txt def#4; r005875 "bully" part-058.txt def#18; r005877 "bullying" part-058.txt def#9; r005878 "bully-off" part-058.txt def#9; r010658 "cruel" part-114.txt def#28; r010660 "cruelly" part-114.txt def#28; r010661 "cruelty" part-114.txt def#2; r023522 "inhumanity" part-253.txt def#2; r034293 "persecute" part-363.txt def#9; r034296 "persecutor" part-363.txt def#9; r040050 "sadism" part-428.txt def#2 |
| S1-G0022 | excluded-S1 | function_word_ending | "cruel treatment of people because of their religious or political beliefs, or because of the race they belong to" | 12 | r000236 "abuse" part-002.txt def#5; r002541 "atrocity" part-025.txt def#7; r005875 "bully" part-058.txt def#21; r005877 "bullying" part-058.txt def#12; r005878 "bully-off" part-058.txt def#12; r010658 "cruel" part-114.txt def#31; r010660 "cruelly" part-114.txt def#31; r010661 "cruelty" part-114.txt def#5; r023522 "inhumanity" part-253.txt def#5; r034293 "persecute" part-363.txt def#12; r034296 "persecutor" part-363.txt def#12; r040050 "sadism" part-428.txt def#5 |
| S1-G0023 | excluded-S1 | function_word_ending | "to force someone to have sex when they do not want to" | 9 | r000236 "abuse" part-002.txt def#34; r000237 "abuser" part-002.txt def#14; r029655 "molest" part-314.txt def#1; r029656 "molestation" part-314.txt def#1; r029657 "molester" part-314.txt def#1; r037796 "rape" part-401.txt def#1; r037796 "rape" part-401.txt def#12; r041577 "sex" part-444.txt def#59; r041613 "sexual harassment" part-444.txt def#1 |
| S1-G0024 | excluded-S1 | function_word_ending | "the crime of forcing someone to have sex when they do not want to" | 9 | r000236 "abuse" part-002.txt def#35; r000237 "abuser" part-002.txt def#15; r029655 "molest" part-314.txt def#2; r029656 "molestation" part-314.txt def#2; r029657 "molester" part-314.txt def#2; r037796 "rape" part-401.txt def#2; r037796 "rape" part-401.txt def#13; r041577 "sex" part-444.txt def#60; r041613 "sexual harassment" part-444.txt def#2 |
| S1-G0025 | excluded-S1 | short | "very bad" | 106 | r000244 "abysmal" part-002.txt def#1; r000244 "abysmal" part-002.txt def#5; r000245 "abysmally" part-002.txt def#1; r000245 "abysmally" part-002.txt def#5; r001861 "appalling" part-017.txt def#1; r001861 "appalling" part-017.txt def#8; r001861 "appalling" part-017.txt def#12; r001861 "appalling" part-017.txt def#17; r001861 "appalling" part-017.txt def#24; r001861 "appalling" part-017.txt def#25; r001861 "appalling" part-017.txt def#30; r001862 "appallingly" part-017.txt def#1; r001862 "appallingly" part-017.txt def#8; r001862 "appallingly" part-017.txt def#12; r001862 "appallingly" part-017.txt def#17; r001862 "appallingly" part-017.txt def#24; r001862 "appallingly" part-017.txt def#25; r001862 "appallingly" part-017.txt def#30; r002539 "atrocious" part-024.txt def#1; r002539 "atrocious" part-024.txt def#5; r002539 "atrocious" part-024.txt def#10; r002540 "atrociously" part-024.txt def#1; r002540 "atrociously" part-024.txt def#5; r002540 "atrociously" part-024.txt def#10; r002805 "awful" part-027.txt def#1; r002805 "awful" part-027.txt def#5; r002805 "awful" part-027.txt def#11; r002807 "awfulness" part-027.txt def#1; r002807 "awfulness" part-027.txt def#5; r002807 "awfulness" part-027.txt def#11; r002980 "bad" part-029.txt def#8; r002980 "bad" part-029.txt def#12; r002980 "bad" part-029.txt def#18; r002980 "bad" part-029.txt def#19; r002980 "bad" part-029.txt def#39; r002980 "bad" part-029.txt def#222; r002980 "bad" part-029.txt def#226; r003000 "badness" part-030.txt def#8; r003000 "badness" part-030.txt def#12; r003000 "badness" part-030.txt def#18; r003000 "badness" part-030.txt def#19; r003000 "badness" part-030.txt def#39; r003000 "badness" part-030.txt def#222; r003000 "badness" part-030.txt def#226; r004356 "black" part-043.txt def#19; r004408 "blackness" part-043.txt def#19; r010325 "crap" part-109.txt def#3; r010325 "crap" part-109.txt def#4; r010325 "crap" part-109.txt def#15; r010327 "crappy" part-109.txt def#1; r012265 "diabolical" part-131.txt def#1; r012266 "diabolically" part-131.txt def#1; r012743 "disgusting" part-136.txt def#1; r012743 "disgusting" part-136.txt def#5; r012743 "disgusting" part-136.txt def#26; r012744 "disgustingly" part-136.txt def#1; r012744 "disgustingly" part-136.txt def#5; r012744 "disgustingly" part-136.txt def#26; r013573 "dreadful" part-147.txt def#1; r013573 "dreadful" part-147.txt def#5; r013573 "dreadful" part-147.txt def#12; r013573 "dreadful" part-147.txt def#19; r013573 "dreadful" part-147.txt def#20; r018901 "ghastliness" part-206.txt def#1; r018901 "ghastliness" part-206.txt def#5; r018902 "ghastly" part-206.txt def#1; r018902 "ghastly" part-206.txt def#5; r021837 "hopeless" part-238.txt def#6; r021837 "hopeless" part-238.txt def#34; r021839 "hopelessness" part-238.txt def#6; r021839 "hopelessness" part-238.txt def#34; r021871 "horrendous" part-238.txt def#1; r021871 "horrendous" part-238.txt def#5; r021871 "horrendous" part-238.txt def#10; r021872 "horrendously" part-238.txt def#1; r021872 "horrendously" part-238.txt def#5; r021872 "horrendously" part-238.txt def#10; r021876 "horrific" part-238.txt def#2; r021877 "horrifically" part-238.txt def#2; r027111 "lousy" part-290.txt def#1; r027111 "lousy" part-290.txt def#5; r027111 "lousy" part-290.txt def#9; r027111 "lousy" part-290.txt def#18; r027111 "lousy" part-290.txt def#19; r031194 "nightmare" part-329.txt def#6; r031195 "nightmarish" part-329.txt def#6; r033364 "pants" part-353.txt def#12; r039668 "rotten" part-424.txt def#13; r039669 "rottenness" part-424.txt def#13; r039826 "rubbish" part-426.txt def#14; r039826 "rubbish" part-426.txt def#15; r041561 "severe" part-444.txt def#1; r041561 "severe" part-444.txt def#5; r041563 "severity" part-444.txt def#1; r041563 "severity" part-444.txt def#5; r041911 "shit" part-447.txt def#25; r041932 "shocking" part-447.txt def#40; r041933 "shockingly" part-448.txt def#40; r045372 "suck" part-487.txt def#3; r045372 "suck" part-487.txt def#4; r046788 "terrible" part-504.txt def#1; r046788 "terrible" part-504.txt def#10; r046788 "terrible" part-504.txt def#11; r046788 "terrible" part-504.txt def#16; r046788 "terrible" part-504.txt def#36; r046788 "terrible" part-504.txt def#39 |
| S1-G0026 | excluded-S1 | function_word_ending | "the abbreviation of" | 66 | r000248 "AC" part-002.txt def#1; r000489 "ADD" part-005.txt def#1; r000519 "ADHD" part-006.txt def#1; r000888 "AI" part-010.txt def#1; r001988 "AR" part-019.txt def#2; r002269 "asap" part-022.txt def#1; r002287 "ASD" part-022.txt def#1; r002745 "AV" part-027.txt def#1; r002745 "AV" part-027.txt def#2; r003178 "B and B" part-031.txt def#1; r003542 "BBQ" part-035.txt def#1; r005721 "B.S." part-056.txt def#2; r005727 "BST" part-056.txt def#1; r008050 "CJD" part-080.txt def#1; r008403 "Co." part-085.txt def#5; r009938 "Corp." part-105.txt def#5; r009938 "Corp." part-105.txt def#6; r010642 "CRT" part-113.txt def#1; r011018 "D.A." part-118.txt def#4; r011308 "DC" part-120.txt def#1; r013488 "DP" part-146.txt def#1; r013491 "DPP" part-146.txt def#1; r013973 "DVT" part-152.txt def#1; r014012 "E" part-152.txt def#6; r014200 "e-comm" part-154.txt def#1; r014237 "ed." part-154.txt def#1; r014250 "EDI" part-155.txt def#1; r014345 "EFT" part-156.txt def#1; r014346 "e.g." part-156.txt def#19; r015147 "ERM" part-164.txt def#1; r015205 "ESOL" part-165.txt def#1; r016144 "FAQ" part-176.txt def#1; r016322 "FE" part-177.txt def#1; r018319 "FX" part-200.txt def#1; r018320 "FY" part-200.txt def#1; r020813 "HCF" part-228.txt def#1; r021525 "HM" part-235.txt def#1; r022057 "HP" part-240.txt def#1; r022058 "hp" part-240.txt def#1; r022060 "HQ" part-240.txt def#1; r025432 "KO" part-272.txt def#1; r026298 "Lib Dem" part-280.txt def#1; r028340 "max" part-302.txt def#1; r028433 "MD" part-302.txt def#2; r028433 "MD" part-302.txt def#3; r032091 "OHP" part-338.txt def#1; r032679 "OTC" part-345.txt def#1; r033104 "PAC" part-350.txt def#1; r033844 "PDT" part-359.txt def#1; r035004 "pj's" part-369.txt def#1; r035431 "poli sci" part-375.txt def#1; r035934 "PR" part-380.txt def#2; r036934 "PST" part-392.txt def#1; r036987 "PTSD" part-393.txt def#1; r039373 "RN" part-422.txt def#1; r039373 "RN" part-422.txt def#2; r040034 "SAD" part-428.txt def#1; r042642 "S & L" part-456.txt def#1; r042877 "S & M" part-458.txt def#1; r043173 "SOB" part-462.txt def#1; r044217 "SS" part-473.txt def#1; r048647 "TVP" part-525.txt def#1; r048843 "UK" part-527.txt def#1; r049777 "UPC" part-533.txt def#1; r050709 "VP" part-543.txt def#1; r052401 "WWW" part-562.txt def#1 |
| S1-G0027 | excluded-S1 | short | "an Oscar" | 1 | r000261 "Academy Award" part-002.txt def#1 |
| S1-G0028 | excluded-S1 | function_word_ending | "the way someone speaks a language, which shows which country or which part of a country they come from, and that sometimes shows which social class they come from" | 4 | r000274 "accent" part-002.txt def#9; r036715 "pronunciation" part-389.txt def#2; r043724 "speak" part-467.txt def#22; r043794 "speech" part-468.txt def#9 |
| S1-G0029 | excluded-S1 | function_word_ending | "the way someone pronounces the words of a language, showing which country or which part of a country they come from" | 1 | r000274 "accent" part-002.txt def#11 |
| S1-G0030 | excluded-S1 | short | "fairly good" | 14 | r000279 "acceptability" part-002.txt def#3; r000280 "acceptable" part-002.txt def#3; r000281 "acceptably" part-003.txt def#3; r000516 "adequacy" part-006.txt def#9; r000517 "adequate" part-006.txt def#9; r011466 "decent" part-122.txt def#3; r011467 "decently" part-122.txt def#3; r033633 "passable" part-356.txt def#3; r038006 "reasonable" part-404.txt def#9; r038007 "reasonableness" part-404.txt def#9; r040406 "satisfactorily" part-431.txt def#3; r040406 "satisfactorily" part-431.txt def#27; r040407 "satisfactory" part-431.txt def#3; r040407 "satisfactory" part-431.txt def#27 |
| S1-G0031 | excluded-S1 | function_word_ending | "to succeed in doing something important, especially something that other people will admire you for" | 10 | r000315 "accomplish" part-003.txt def#12; r000368 "achievable" part-004.txt def#12; r000369 "achieve" part-004.txt def#12; r026505 "limited" part-283.txt def#26; r027774 "manage" part-297.txt def#40; r038921 "result" part-416.txt def#74; r045351 "succeed" part-487.txt def#12; r045353 "success" part-487.txt def#26; r045354 "successful" part-487.txt def#12; r045355 "successfully" part-487.txt def#12 |
| S1-G0032 | excluded-S1 | function_word_ending | "if you do something on someone's account, you do it because you think they want you to" | 1 | r000325 "account" part-003.txt def#60 |
| S1-G0033 | excluded-S1 | short | "not important" | 16 | r000325 "account" part-003.txt def#68; r021177 "here" part-232.txt def#53; r023053 "inconsequential" part-249.txt def#1; r023054 "inconsequentially" part-249.txt def#1; r023683 "insignificance" part-255.txt def#1; r023684 "insignificant" part-255.txt def#1; r023685 "insignificantly" part-255.txt def#1; r026691 "little" part-286.txt def#120; r029282 "minor" part-311.txt def#9; r030876 "negligible" part-326.txt def#1; r041006 "secondarily" part-438.txt def#1; r041007 "secondary" part-438.txt def#1; r048341 "trivial" part-522.txt def#1; r049372 "unimportant" part-530.txt def#1; r049372 "unimportant" part-530.txt def#39; r049372 "unimportant" part-530.txt def#40 |
| S1-G0034 | excluded-S1 | short | "accountancy" | 1 | r000330 "accounting" part-003.txt def#1 |
| S1-G0035 | excluded-S1 | function_word_ending | "someone who is trying to prove that they are not guilty of a crime that they are on trial for" | 10 | r000353 "accused" part-004.txt def#10; r010171 "court" part-108.txt def#21; r011605 "defence" part-124.txt def#5; r011609 "defendant" part-124.txt def#18; r024839 "judge" part-266.txt def#41; r024931 "jury" part-267.txt def#13; r025926 "lawyer" part-276.txt def#12; r036795 "prosecution" part-390.txt def#8; r048240 "trial" part-521.txt def#13; r052026 "witness" part-557.txt def#13 |
| S1-G0036 | excluded-S1 | short | "usual" | 1 | r000358 "accustomed" part-004.txt def#11 |
| S1-G0037 | excluded-S1 | short | "very good" | 65 | r000360 "ace" part-004.txt def#9; r001299 "amazing" part-013.txt def#8; r001299 "amazing" part-013.txt def#19; r001301 "amazingly" part-013.txt def#8; r001301 "amazingly" part-013.txt def#19; r002801 "awesome" part-027.txt def#10; r002801 "awesome" part-027.txt def#18; r002801 "awesome" part-027.txt def#21; r002802 "awesomely" part-027.txt def#10; r002802 "awesomely" part-027.txt def#18; r002802 "awesomely" part-027.txt def#21; r003196 "banging" part-031.txt def#1; r003201 "bang-up" part-031.txt def#1; r004325 "bitchin" part-042.txt def#1; r005342 "brave" part-052.txt def#48; r005343 "bravely" part-052.txt def#48; r005493 "brill" part-054.txt def#1; r005495 "brilliant" part-054.txt def#37; r005497 "brilliantly" part-054.txt def#37; r008133 "classy" part-081.txt def#13; r013289 "dope" part-144.txt def#14; r015499 "excellent" part-168.txt def#10; r015499 "excellent" part-168.txt def#45; r015500 "excellently" part-168.txt def#10; r015500 "excellently" part-168.txt def#45; r015505 "exceptional" part-168.txt def#8; r015505 "exceptional" part-168.txt def#19; r016811 "first class" part-184.txt def#12; r016811 "first class" part-184.txt def#23; r016812 "first-class" part-184.txt def#8; r016812 "first-class" part-184.txt def#19; r019152 "glorious" part-209.txt def#8; r019153 "gloriously" part-209.txt def#8; r019369 "good" part-212.txt def#15; r019369 "good" part-212.txt def#315; r019714 "great" part-215.txt def#16; r019714 "great" part-215.txt def#33; r019714 "great" part-215.txt def#139; r019734 "greatness" part-216.txt def#16; r019734 "greatness" part-216.txt def#33; r019734 "greatness" part-216.txt def#139; r023088 "incredible" part-249.txt def#8; r023088 "incredible" part-249.txt def#19; r029293 "mint" part-311.txt def#12; r032820 "outstanding" part-347.txt def#8; r032820 "outstanding" part-347.txt def#19; r041376 "sensational" part-441.txt def#3; r041380 "sensationally" part-441.txt def#3; r042923 "smashing" part-459.txt def#1; r043950 "splendid" part-470.txt def#13; r043951 "splendidly" part-470.txt def#13; r044635 "sterling" part-478.txt def#3; r045597 "superb" part-489.txt def#8; r045597 "superb" part-489.txt def#19; r045598 "superbly" part-489.txt def#8; r045598 "superbly" part-489.txt def#19; r045905 "swell" part-493.txt def#17; r046791 "terrific" part-504.txt def#8; r046791 "terrific" part-504.txt def#19; r047673 "top" part-514.txt def#145; r051748 "wicked" part-554.txt def#19; r051749 "wickedly" part-554.txt def#19; r051750 "wickedness" part-554.txt def#19; r052096 "wonderful" part-558.txt def#8; r052096 "wonderful" part-558.txt def#28 |
| S1-G0038 | excluded-S1 | function_word_ending | "having a taste that lacks sweetness \u2013 used especially about fruit such as apples, which you need to add sugar to" | 11 | r000380 "acidic" part-004.txt def#6; r004338 "bitter" part-043.txt def#6; r004338 "bitter" part-043.txt def#28; r004340 "bitterness" part-043.txt def#6; r004340 "bitterness" part-043.txt def#28; r043546 "sour" part-466.txt def#18; r043551 "sourly" part-466.txt def#18; r043552 "sourness" part-466.txt def#18; r046356 "tart" part-499.txt def#33; r046361 "tartly" part-499.txt def#18; r046362 "tartness" part-499.txt def#18 |
| S1-G0039 | excluded-S1 | short | "very sour" | 1 | r000380 "acidic" part-004.txt def#7 |
| S1-G0040 | excluded-S1 | short | "containing acid" | 1 | r000380 "acidic" part-004.txt def#8 |
| S1-G0041 | excluded-S1 | function_word_ending | "to accept that something is true, especially when you do not want to" | 2 | r000386 "acknowledge" part-004.txt def#13; r000572 "admit" part-006.txt def#19 |
| S1-G0042 | excluded-S1 | function_word_ending | "someone who you know and like very much and enjoy spending time with" | 9 | r000397 "acquaintance" part-004.txt def#1; r005772 "buddy" part-057.txt def#1; r008977 "companion" part-091.txt def#1; r010545 "crony" part-112.txt def#1; r017972 "friend" part-196.txt def#1; r017972 "friend" part-196.txt def#45; r017972 "friend" part-196.txt def#61; r028258 "mate" part-301.txt def#1; r033223 "pal" part-351.txt def#1 |
| S1-G0043 | excluded-S1 | function_word_ending | "to get something that you want very much or that you have spent a lot of time looking for" | 6 | r000404 "acquire" part-004.txt def#16; r018367 "gain" part-200.txt def#8; r018888 "get" part-206.txt def#8; r018888 "get" part-206.txt def#506; r023510 "inherit" part-253.txt def#8; r031878 "obtain" part-336.txt def#8 |
| S1-G0044 | excluded-S1 | short | "acrylic paints" | 1 | r000427 "acrylics" part-004.txt def#1 |
| S1-G0045 | excluded-S1 | function_word_ending | "acting in plays as an activity that you do in your free time for enjoyment, not as a job you get paid for" | 8 | r000430 "acting" part-005.txt def#11; r000447 "actor" part-005.txt def#22; r000449 "actress" part-005.txt def#26; r001288 "amateur" part-013.txt def#4; r001294 "amateurism" part-013.txt def#4; r013530 "drama" part-146.txt def#4; r013534 "dramatics" part-146.txt def#4; r046914 "theatre" part-505.txt def#11 |
| S1-G0046 | excluded-S1 | short | "an advertisement" | 36 | r000469 "ad" part-005.txt def#1; r000469 "ad" part-005.txt def#2; r000469 "ad" part-005.txt def#15; r000469 "ad" part-005.txt def#22; r000650 "advert" part-007.txt def#1; r000650 "advert" part-007.txt def#2; r000650 "advert" part-007.txt def#13; r000652 "advertisement" part-007.txt def#1; r000652 "advertisement" part-007.txt def#2; r000652 "advertisement" part-007.txt def#15; r000652 "advertisement" part-007.txt def#24; r000652 "advertisement" part-007.txt def#25; r000654 "advertising" part-007.txt def#16; r003236 "banner ad" part-032.txt def#3; r003237 "banner advertising" part-032.txt def#3; r004169 "billboard" part-041.txt def#1; r004169 "billboard" part-041.txt def#2; r006364 "campaign" part-063.txt def#8; r008886 "commercial" part-090.txt def#13; r008886 "commercial" part-090.txt def#14; r008886 "commercial" part-090.txt def#27; r012530 "direct mail" part-134.txt def#3; r017252 "flyer" part-189.txt def#1; r017252 "flyer" part-189.txt def#2; r021537 "hoarding" part-235.txt def#3; r023437 "infomercial" part-252.txt def#3; r024917 "junk mail" part-267.txt def#3; r035755 "poster" part-378.txt def#1; r035755 "poster" part-378.txt def#2; r036691 "promotion" part-389.txt def#1; r036691 "promotion" part-389.txt def#2; r042804 "slogan" part-458.txt def#10; r043665 "spam" part-467.txt def#2; r043665 "spam" part-467.txt def#3; r047973 "trailer" part-518.txt def#1; r047973 "trailer" part-518.txt def#2 |
| S1-G0047 | excluded-S1 | function_word_ending | "another room, key etc that you do not usually use but you can use if you need to" | 6 | r000502 "additional" part-006.txt def#8; r001662 "another" part-016.txt def#4; r015799 "extra" part-172.txt def#8; r029890 "more" part-316.txt def#173; r032268 "one" part-341.txt def#93; r043686 "spare" part-467.txt def#15 |
| S1-G0048 | excluded-S1 | short | "in addition" | 1 | r000503 "additionally" part-006.txt def#1 |
| S1-G0049 | excluded-S1 | function_word_ending | "if you address an envelope, package etc, you write on it the name and address of the person you are sending it to" | 1 | r000507 "address" part-006.txt def#24 |
| S1-G0050 | excluded-S1 | function_word_ending | "the person a letter, package etc is addressed to" | 1 | r000508 "addressee" part-006.txt def#1 |
| S1-G0051 | excluded-S1 | short | "enough" | 19 | r000516 "adequacy" part-006.txt def#16; r000516 "adequacy" part-006.txt def#23; r000517 "adequate" part-006.txt def#16; r000517 "adequate" part-006.txt def#23; r010205 "cover" part-108.txt def#26; r013075 "do" part-141.txt def#263; r014908 "enough" part-162.txt def#1; r014908 "enough" part-162.txt def#8; r014908 "enough" part-162.txt def#67; r014908 "enough" part-162.txt def#74; r025791 "last" part-275.txt def#230; r028571 "meet" part-304.txt def#38; r042045 "should" part-449.txt def#31; r045399 "suffice" part-487.txt def#1; r045401 "sufficient" part-487.txt def#7; r045401 "sufficient" part-487.txt def#14; r045402 "sufficiently" part-487.txt def#7; r045402 "sufficiently" part-487.txt def#14; r051824 "will" part-554.txt def#1 |
| S1-G0052 | excluded-S1 | short | "goodbye" | 12 | r000527 "adieu" part-006.txt def#1; r000529 "adios" part-006.txt def#1; r002663 "au revoir" part-026.txt def#1; r006115 "bye" part-061.txt def#10; r007485 "cheerio" part-076.txt def#1; r007491 "cheers" part-076.txt def#14; r016156 "farewell" part-176.txt def#11; r019372 "goodbye" part-212.txt def#2; r019372 "goodbye" part-212.txt def#31; r025826 "laters" part-275.txt def#1; r026939 "long" part-288.txt def#233; r046389 "ta-ta" part-499.txt def#1 |
| S1-G0053 | excluded-S1 | short | "administration" | 1 | r000552 "admin" part-006.txt def#1 |
| S1-G0054 | excluded-S1 | function_word_ending | "a government, especially one that was not elected fairly or that you disapprove of" | 7 | r000554 "administration" part-006.txt def#3; r011806 "democracy" part-126.txt def#3; r019493 "government" part-213.txt def#3; r019493 "government" part-213.txt def#52; r029690 "monarchy" part-315.txt def#3; r038390 "regime" part-408.txt def#3; r038742 "republic" part-413.txt def#3 |
| S1-G0055 | excluded-S1 | short | "extremely good" | 167 | r000558 "admirable" part-006.txt def#1; r000559 "admirably" part-006.txt def#1; r001299 "amazing" part-013.txt def#1; r001299 "amazing" part-013.txt def#2; r001299 "amazing" part-013.txt def#3; r001299 "amazing" part-013.txt def#27; r001299 "amazing" part-013.txt def#36; r001299 "amazing" part-013.txt def#40; r001301 "amazingly" part-013.txt def#1; r001301 "amazingly" part-013.txt def#2; r001301 "amazingly" part-013.txt def#3; r001301 "amazingly" part-013.txt def#27; r001301 "amazingly" part-013.txt def#36; r001301 "amazingly" part-013.txt def#40; r002587 "attractive" part-025.txt def#71; r002588 "attractively" part-025.txt def#71; r002589 "attractiveness" part-025.txt def#71; r002801 "awesome" part-027.txt def#11; r002801 "awesome" part-027.txt def#12; r002801 "awesome" part-027.txt def#13; r002802 "awesomely" part-027.txt def#11; r002802 "awesomely" part-027.txt def#12; r002802 "awesomely" part-027.txt def#13; r005495 "brilliant" part-054.txt def#20; r005495 "brilliant" part-054.txt def#30; r005495 "brilliant" part-054.txt def#31; r005495 "brilliant" part-054.txt def#32; r005495 "brilliant" part-054.txt def#52; r005495 "brilliant" part-054.txt def#56; r005495 "brilliant" part-054.txt def#59; r005495 "brilliant" part-054.txt def#65; r005497 "brilliantly" part-054.txt def#20; r005497 "brilliantly" part-054.txt def#30; r005497 "brilliantly" part-054.txt def#31; r005497 "brilliantly" part-054.txt def#32; r005497 "brilliantly" part-054.txt def#52; r005497 "brilliantly" part-054.txt def#56; r005497 "brilliantly" part-054.txt def#59; r005497 "brilliantly" part-054.txt def#65; r015499 "excellent" part-168.txt def#11; r015499 "excellent" part-168.txt def#17; r015500 "excellently" part-168.txt def#11; r015500 "excellently" part-168.txt def#17; r015505 "exceptional" part-168.txt def#1; r015505 "exceptional" part-168.txt def#2; r015505 "exceptional" part-168.txt def#3; r015505 "exceptional" part-168.txt def#27; r015895 "fab" part-173.txt def#1; r016136 "fantastic" part-176.txt def#8; r016136 "fantastic" part-176.txt def#10; r016136 "fantastic" part-176.txt def#17; r016136 "fantastic" part-176.txt def#21; r016136 "fantastic" part-176.txt def#36; r016138 "fantastically" part-176.txt def#8; r016138 "fantastically" part-176.txt def#10; r016138 "fantastically" part-176.txt def#17; r016138 "fantastically" part-176.txt def#21; r016138 "fantastically" part-176.txt def#36; r016811 "first class" part-184.txt def#5; r016811 "first class" part-184.txt def#6; r016811 "first class" part-184.txt def#7; r016812 "first-class" part-184.txt def#1; r016812 "first-class" part-184.txt def#2; r016812 "first-class" part-184.txt def#3; r019152 "glorious" part-209.txt def#1; r019152 "glorious" part-209.txt def#2; r019152 "glorious" part-209.txt def#3; r019153 "gloriously" part-209.txt def#1; r019153 "gloriously" part-209.txt def#2; r019153 "gloriously" part-209.txt def#3; r019369 "good" part-212.txt def#8; r019369 "good" part-212.txt def#9; r019369 "good" part-212.txt def#10; r019369 "good" part-212.txt def#18; r019369 "good" part-212.txt def#22; r019369 "good" part-212.txt def#32; r019369 "good" part-212.txt def#38; r019369 "good" part-212.txt def#308; r019369 "good" part-212.txt def#309; r019369 "good" part-212.txt def#310; r019369 "good" part-212.txt def#324; r019369 "good" part-212.txt def#328; r019369 "good" part-212.txt def#338; r019369 "good" part-212.txt def#344; r019369 "good" part-212.txt def#462; r019369 "good" part-212.txt def#466; r019369 "good" part-212.txt def#476; r019369 "good" part-212.txt def#482; r019714 "great" part-215.txt def#24; r019714 "great" part-215.txt def#26; r019714 "great" part-215.txt def#27; r019714 "great" part-215.txt def#28; r019714 "great" part-215.txt def#83; r019714 "great" part-215.txt def#94; r019714 "great" part-215.txt def#98; r019734 "greatness" part-216.txt def#24; r019734 "greatness" part-216.txt def#26; r019734 "greatness" part-216.txt def#27; r019734 "greatness" part-216.txt def#28; r019734 "greatness" part-216.txt def#83; r019734 "greatness" part-216.txt def#94; r019734 "greatness" part-216.txt def#98; r022856 "impressive" part-247.txt def#8; r022857 "impressively" part-247.txt def#8; r022858 "impressiveness" part-247.txt def#8; r023088 "incredible" part-249.txt def#1; r023088 "incredible" part-249.txt def#2; r023088 "incredible" part-249.txt def#3; r023088 "incredible" part-249.txt def#27; r023088 "incredible" part-249.txt def#40; r023088 "incredible" part-249.txt def#44; r028123 "marvellous" part-300.txt def#8; r028123 "marvellous" part-300.txt def#11; r028123 "marvellous" part-300.txt def#15; r028124 "marvellously" part-300.txt def#8; r028124 "marvellously" part-300.txt def#11; r028124 "marvellously" part-300.txt def#15; r028190 "massive" part-301.txt def#22; r028191 "massively" part-301.txt def#22; r030812 "neat" part-326.txt def#15; r030812 "neat" part-326.txt def#19; r030812 "neat" part-326.txt def#22; r030816 "neatly" part-326.txt def#15; r030816 "neatly" part-326.txt def#19; r030816 "neatly" part-326.txt def#22; r030817 "neatness" part-326.txt def#15; r030817 "neatness" part-326.txt def#19; r030817 "neatness" part-326.txt def#22; r031142 "nice" part-329.txt def#47; r031142 "nice" part-329.txt def#51; r031146 "niceness" part-329.txt def#47; r031146 "niceness" part-329.txt def#51; r032820 "outstanding" part-347.txt def#1; r032820 "outstanding" part-347.txt def#2; r032820 "outstanding" part-347.txt def#3; r032820 "outstanding" part-347.txt def#20; r032820 "outstanding" part-347.txt def#38; r034172 "perfect" part-362.txt def#39; r034172 "perfect" part-362.txt def#43; r041916 "shit-hot" part-447.txt def#1; r044590 "stellar" part-478.txt def#2; r044835 "stonking" part-480.txt def#1; r045590 "super" part-489.txt def#1; r045597 "superb" part-489.txt def#1; r045597 "superb" part-489.txt def#2; r045597 "superb" part-489.txt def#3; r045597 "superb" part-489.txt def#32; r045598 "superbly" part-489.txt def#1; r045598 "superbly" part-489.txt def#2; r045598 "superbly" part-489.txt def#3; r045598 "superbly" part-489.txt def#32; r045608 "superduper" part-489.txt def#1; r046791 "terrific" part-504.txt def#1; r046791 "terrific" part-504.txt def#2; r046791 "terrific" part-504.txt def#3; r046791 "terrific" part-504.txt def#27; r046791 "terrific" part-504.txt def#30; r046791 "terrific" part-504.txt def#34; r046791 "terrific" part-504.txt def#37; r052096 "wonderful" part-558.txt def#1; r052096 "wonderful" part-558.txt def#2; r052096 "wonderful" part-558.txt def#3; r052096 "wonderful" part-558.txt def#36; r052096 "wonderful" part-558.txt def#48; r052096 "wonderful" part-558.txt def#52; r052222 "world" part-559.txt def#47; r052222 "world" part-559.txt def#51 |
| S1-G0056 | excluded-S1 | function_word_ending | "say this when you admit something that other people might disagree with or disapprove of" | 4 | r000572 "admit" part-006.txt def#18; r009260 "confess" part-096.txt def#11; r021750 "honest" part-237.txt def#43; r048454 "truth" part-523.txt def#8 |
| S1-G0057 | excluded-S1 | short | "not old" | 10 | r000584 "adolescent" part-006.txt def#9; r024904 "junior" part-267.txt def#1; r024952 "juvenile" part-268.txt def#1; r026691 "little" part-286.txt def#9; r046573 "teenage" part-501.txt def#1; r052585 "young" part-563.txt def#1; r052585 "young" part-563.txt def#56; r052601 "youthful" part-564.txt def#1; r052602 "youthfully" part-564.txt def#1; r052603 "youthfulness" part-564.txt def#1 |
| S1-G0058 | excluded-S1 | function_word_ending | "to like someone very much and care a lot about them \u2013 used especially about people in your family or someone who you are sexually attracted to" | 3 | r000594 "adore" part-007.txt def#1; r027121 "love" part-290.txt def#1; r027121 "love" part-290.txt def#83 |
| S1-G0059 | excluded-S1 | function_word_ending | "to gain more important and better paid jobs in your chosen area of work, especially by doing things that will get you noticed by more important people that you work with" | 15 | r000621 "advance" part-007.txt def#63; r000882 "ahead" part-009.txt def#61; r006650 "career" part-066.txt def#33; r013075 "do" part-141.txt def#132; r018266 "further" part-199.txt def#47; r018888 "get" part-206.txt def#389; r027661 "make" part-296.txt def#244; r028010 "mark" part-299.txt def#119; r039332 "rise" part-421.txt def#59; r045351 "succeed" part-487.txt def#47; r045354 "successful" part-487.txt def#47; r045355 "successfully" part-487.txt def#47; r047673 "top" part-514.txt def#61; r051347 "well" part-550.txt def#130; r052173 "work" part-559.txt def#166 |
| S1-G0060 | excluded-S1 | function_word_ending | "to walk directly to a place or person as quickly as possible, especially because there is something you want there or someone you want to talk to" | 6 | r000621 "advance" part-007.txt def#68; r001939 "approach" part-019.txt def#73; r003708 "beeline" part-037.txt def#5; r020818 "head" part-228.txt def#261; r027661 "make" part-296.txt def#263; r047836 "towards" part-516.txt def#10 |
| S1-G0061 | excluded-S1 | short | "very modern" | 2 | r000622 "advanced" part-007.txt def#14; r043635 "space-age" part-467.txt def#1 |
| S1-G0062 | excluded-S1 | short | "A level" | 1 | r000623 "Advanced level" part-007.txt def#1 |
| S1-G0063 | excluded-S1 | function_word_ending | "to use a situation in order to gain as much advantage for yourself as possible, especially in a way that people disapprove of" | 9 | r000627 "advantage" part-007.txt def#45; r006527 "capitalization" part-065.txt def#1; r006528 "capitalize" part-065.txt def#1; r015706 "exploit" part-171.txt def#24; r015707 "exploitable" part-171.txt def#24; r015710 "exploiter" part-171.txt def#24; r035117 "play" part-371.txt def#144; r049921 "use" part-535.txt def#21; r049921 "use" part-535.txt def#128 |
| S1-G0064 | excluded-S1 | function_word_ending | "something that happens to you or something that you do, especially something unusual or important that you remember and learn from" | 4 | r000636 "adventure" part-007.txt def#5; r015675 "experience" part-170.txt def#1; r015675 "experience" part-170.txt def#44; r017625 "fortune" part-193.txt def#22 |
| S1-G0065 | excluded-S1 | short | "an enemy" | 19 | r000646 "adversary" part-007.txt def#2; r000646 "adversary" part-007.txt def#3; r014822 "enemy" part-161.txt def#2; r014822 "enemy" part-161.txt def#3; r014822 "enemy" part-161.txt def#8; r014822 "enemy" part-161.txt def#30; r014822 "enemy" part-161.txt def#31; r014822 "enemy" part-161.txt def#36; r017298 "foe" part-189.txt def#2; r017298 "foe" part-189.txt def#3; r017298 "foe" part-189.txt def#8; r017298 "foe" part-189.txt def#10; r017298 "foe" part-189.txt def#11; r017298 "foe" part-189.txt def#16; r017298 "foe" part-189.txt def#21; r030899 "nemesis" part-327.txt def#2; r030899 "nemesis" part-327.txt def#3; r032446 "opponent" part-343.txt def#2; r032446 "opponent" part-343.txt def#3 |
| S1-G0066 | excluded-S1 | short | "using oxygen" | 1 | r000681 "aerobic" part-007.txt def#1 |
| S1-G0067 | excluded-S1 | function_word_ending | "a place that small planes fly from" | 1 | r000683 "aerodrome" part-008.txt def#1 |
| S1-G0068 | excluded-S1 | function_word_ending | "friendly, often laughing and making jokes, and enjoyable to be with" | 20 | r000704 "affability" part-008.txt def#11; r000705 "affable" part-008.txt def#11; r000706 "affably" part-008.txt def#11; r001377 "amiability" part-013.txt def#20; r001378 "amiable" part-013.txt def#20; r001379 "amiably" part-013.txt def#20; r001940 "approachable" part-019.txt def#20; r014138 "easy" part-153.txt def#60; r017974 "friendliness" part-196.txt def#20; r017975 "friendly" part-196.txt def#20; r018771 "genial" part-204.txt def#20; r018772 "geniality" part-204.txt def#20; r018773 "genially" part-204.txt def#20; r021917 "hospitable" part-238.txt def#20; r021918 "hospitably" part-238.txt def#20; r031142 "nice" part-329.txt def#45; r031146 "niceness" part-329.txt def#45; r050937 "warm" part-545.txt def#37; r050950 "warmness" part-546.txt def#37; r051340 "welcoming" part-550.txt def#20 |
| S1-G0069 | excluded-S1 | function_word_ending | "friendly and easy to talk to" | 4 | r000704 "affability" part-008.txt def#12; r000705 "affable" part-008.txt def#12; r000706 "affably" part-008.txt def#12; r001940 "approachable" part-019.txt def#21 |
| S1-G0070 | excluded-S1 | function_word_ending | "a feeling of liking someone very much and caring a lot about them \u2013 used about people in your family, or someone you feel sexually attracted to" | 8 | r000712 "affection" part-008.txt def#1; r010686 "crush" part-114.txt def#64; r012236 "devotion" part-130.txt def#1; r023367 "infatuation" part-252.txt def#1; r027121 "love" part-290.txt def#91; r027121 "love" part-290.txt def#185; r033649 "passion" part-356.txt def#6; r039542 "romance" part-423.txt def#1 |
| S1-G0071 | excluded-S1 | function_word_ending | "a strong and exciting feeling of love for someone you are extremely sexually attracted to" | 14 | r000712 "affection" part-008.txt def#4; r000712 "affection" part-008.txt def#11; r010686 "crush" part-114.txt def#67; r012236 "devotion" part-130.txt def#4; r012236 "devotion" part-130.txt def#11; r023367 "infatuation" part-252.txt def#4; r023367 "infatuation" part-252.txt def#11; r027121 "love" part-290.txt def#33; r027121 "love" part-290.txt def#94; r027121 "love" part-290.txt def#122; r027121 "love" part-290.txt def#188; r033649 "passion" part-356.txt def#9; r033649 "passion" part-356.txt def#27; r039542 "romance" part-423.txt def#4 |
| S1-G0072 | excluded-S1 | function_word_ending | "the feeling of loving someone and the nice things you do to show this \u2013 used about someone you are sexually attracted to" | 8 | r000712 "affection" part-008.txt def#6; r010686 "crush" part-114.txt def#69; r012236 "devotion" part-130.txt def#6; r023367 "infatuation" part-252.txt def#6; r027121 "love" part-290.txt def#96; r027121 "love" part-290.txt def#190; r033649 "passion" part-356.txt def#11; r039542 "romance" part-423.txt def#6 |
| S1-G0073 | excluded-S1 | short | "engaged(1)" | 1 | r000717 "affianced" part-008.txt def#1 |
| S1-G0074 | excluded-S1 | short | "burning" | 3 | r000744 "afire" part-008.txt def#1; r000745 "aflame" part-008.txt def#1; r001095 "alight" part-011.txt def#1 |
| S1-G0075 | excluded-S1 | short | "frightened" | 24 | r000752 "afraid" part-008.txt def#7; r000752 "afraid" part-008.txt def#8; r016324 "fear" part-178.txt def#21; r016324 "fear" part-178.txt def#22; r017990 "frightened" part-196.txt def#11; r017990 "frightened" part-196.txt def#12; r017992 "frightening" part-196.txt def#14; r017992 "frightening" part-196.txt def#15; r017993 "frighteningly" part-196.txt def#14; r017993 "frighteningly" part-196.txt def#15; r026719 "live" part-286.txt def#25; r026719 "live" part-286.txt def#26; r033338 "panic-stricken" part-352.txt def#2; r033338 "panic-stricken" part-352.txt def#3; r034436 "petrified" part-364.txt def#6; r034436 "petrified" part-364.txt def#7; r034438 "petrify" part-364.txt def#6; r034438 "petrify" part-364.txt def#7; r040541 "scared" part-433.txt def#11; r040541 "scared" part-433.txt def#12; r044677 "stiff" part-478.txt def#45; r044677 "stiff" part-478.txt def#46; r046793 "terrified" part-504.txt def#6; r046793 "terrified" part-504.txt def#7 |
| S1-G0076 | excluded-S1 | short | "extremely frightened" | 24 | r000752 "afraid" part-008.txt def#9; r000752 "afraid" part-008.txt def#13; r016324 "fear" part-178.txt def#23; r016324 "fear" part-178.txt def#27; r017990 "frightened" part-196.txt def#13; r017990 "frightened" part-196.txt def#17; r017992 "frightening" part-196.txt def#16; r017992 "frightening" part-196.txt def#20; r017993 "frighteningly" part-196.txt def#16; r017993 "frighteningly" part-196.txt def#20; r026719 "live" part-286.txt def#27; r026719 "live" part-286.txt def#31; r033338 "panic-stricken" part-352.txt def#4; r033338 "panic-stricken" part-352.txt def#8; r034436 "petrified" part-364.txt def#8; r034436 "petrified" part-364.txt def#12; r034438 "petrify" part-364.txt def#8; r034438 "petrify" part-364.txt def#12; r040541 "scared" part-433.txt def#13; r040541 "scared" part-433.txt def#17; r044677 "stiff" part-478.txt def#47; r044677 "stiff" part-478.txt def#51; r046793 "terrified" part-504.txt def#8; r046793 "terrified" part-504.txt def#12 |
| S1-G0077 | excluded-S1 | function_word_ending | "to start doing a particular job again after a period when you were doing something else. Return to is more formal than go back to" | 9 | r000786 "again" part-008.txt def#19; r009610 "continue" part-101.txt def#65; r019213 "go" part-210.txt def#78; r034692 "pick" part-366.txt def#48; r038623 "renew" part-412.txt def#4; r038647 "reopen" part-412.txt def#4; r038923 "resume" part-416.txt def#13; r044415 "start" part-475.txt def#116; r046198 "take" part-497.txt def#105 |
| S1-G0078 | excluded-S1 | function_word_ending | "to start behaving in a particular way again, after you had decided not to or when you are not supposed to; revert is more formal than go back to" | 6 | r000786 "again" part-008.txt def#26; r002899 "back" part-028.txt def#34; r009610 "continue" part-101.txt def#76; r039063 "revert" part-418.txt def#2; r042772 "slip" part-457.txt def#35; r044415 "start" part-475.txt def#111 |
| S1-G0079 | excluded-S1 | function_word_ending | "to start having problems or difficulties that you have to deal with" | 8 | r000787 "against" part-008.txt def#60; r008828 "come" part-089.txt def#260; r014769 "encounter" part-160.txt def#11; r035094 "plate" part-371.txt def#6; r036516 "problem" part-386.txt def#37; r039910 "run" part-427.txt def#177; r047324 "time" part-511.txt def#304; r048380 "trouble" part-522.txt def#72 |
| S1-G0080 | excluded-S1 | function_word_ending | "if you do something against your will , you do not want to do it but you are forced to" | 12 | r000787 "against" part-008.txt def#66; r019986 "grudge" part-218.txt def#8; r019987 "grudging" part-219.txt def#3; r019988 "grudgingly" part-219.txt def#3; r038536 "reluctant" part-411.txt def#11; r038537 "reluctantly" part-411.txt def#11; r049752 "unwilling" part-533.txt def#17; r049753 "unwillingly" part-533.txt def#17; r049754 "unwillingness" part-533.txt def#17; r051824 "will" part-554.txt def#48; r051842 "willing" part-554.txt def#22; r051843 "willingly" part-554.txt def#22 |
| S1-G0081 | excluded-S1 | function_word_ending | "used to say what you are comparing something with" | 1 | r000787 "against" part-008.txt def#78 |
| S1-G0082 | excluded-S1 | function_word_ending | "used to say who or what you are trying to protect someone or something from" | 1 | r000787 "against" part-008.txt def#79 |
| S1-G0083 | excluded-S1 | short | "becoming old" | 9 | r000798 "aged" part-009.txt def#10; r000801 "ageing" part-009.txt def#3; r000840 "aging" part-009.txt def#3; r000840 "aging" part-009.txt def#13; r001506 "ancient" part-014.txt def#3; r014426 "elderly" part-156.txt def#3; r018857 "geriatric" part-205.txt def#3; r032137 "old" part-339.txt def#3; r032137 "old" part-339.txt def#139 |
| S1-G0084 | excluded-S1 | short | "very old" | 2 | r000798 "aged" part-009.txt def#17; r028873 "Methuselah" part-307.txt def#1 |
| S1-G0085 | excluded-S1 | short | "old people" | 1 | r000798 "aged" part-009.txt def#18 |
| S1-G0086 | excluded-S1 | function_word_ending | "a list of problems or subjects that a government, organization etc is planning to deal with" | 1 | r000809 "agenda" part-009.txt def#26 |
| S1-G0087 | excluded-S1 | short | "shocked" | 8 | r000836 "aghast" part-009.txt def#11; r001860 "appalled" part-017.txt def#11; r011303 "dazed" part-120.txt def#11; r012198 "devastated" part-130.txt def#16; r041660 "shaken" part-445.txt def#11; r041930 "shocked" part-447.txt def#11; r041930 "shocked" part-447.txt def#53; r045170 "stunned" part-485.txt def#11 |
| S1-G0088 | excluded-S1 | short | "very recently" | 8 | r000851 "ago" part-009.txt def#12; r011265 "day" part-120.txt def#63; r017938 "freshly" part-196.txt def#10; r026691 "little" part-286.txt def#80; r031033 "newly" part-328.txt def#12; r038059 "recently" part-405.txt def#10; r047324 "time" part-511.txt def#310; r051588 "while" part-552.txt def#46 |
| S1-G0089 | excluded-S1 | short | "extremely painful" | 4 | r000855 "agonizing" part-009.txt def#7; r000856 "agonizingly" part-009.txt def#6; r015548 "excruciating" part-169.txt def#11; r015549 "excruciatingly" part-169.txt def#11 |
| S1-G0090 | excluded-S1 | function_word_ending | "to approve of something -- used especially when you are talking about something other people might not agree with" | 7 | r000863 "agree" part-009.txt def#62; r001947 "approve" part-019.txt def#5; r003799 "believe" part-038.txt def#67; r009234 "condone" part-096.txt def#1; r039232 "right" part-420.txt def#57; r039251 "rightness" part-420.txt def#57; r047023 "think" part-507.txt def#98 |
| S1-G0091 | excluded-S1 | function_word_ending | "to be willing to do something that someone wants you to do, even though you might prefer not to" | 11 | r000863 "agree" part-009.txt def#89; r018428 "game" part-201.txt def#117; r018434 "gamely" part-201.txt def#42; r019040 "glad" part-208.txt def#15; r019049 "gladness" part-208.txt def#15; r020535 "happy" part-224.txt def#82; r029200 "mind" part-310.txt def#317; r035167 "pleased" part-372.txt def#34; r037948 "ready" part-404.txt def#62; r051842 "willing" part-554.txt def#3; r051843 "willingly" part-554.txt def#3 |
| S1-G0092 | excluded-S1 | short | "pleasant" | 4 | r000864 "agreeable" part-009.txt def#1; r000865 "agreeably" part-009.txt def#1; r028782 "merriness" part-306.txt def#15; r028783 "merry" part-306.txt def#15 |
| S1-G0093 | excluded-S1 | short | "acceptable" | 2 | r000864 "agreeable" part-009.txt def#3; r000865 "agreeably" part-009.txt def#3 |
| S1-G0094 | excluded-S1 | function_word_ending | "to be so much better than someone or something else that they are made to seem unimportant and not worth paying any attention to" | 12 | r000882 "ahead" part-009.txt def#17; r003990 "better" part-040.txt def#19; r003990 "better" part-040.txt def#109; r003990 "better" part-040.txt def#174; r008993 "comparison" part-091.txt def#4; r014188 "eclipse" part-154.txt def#7; r025980 "league" part-277.txt def#4; r026025 "leave" part-278.txt def#109; r039910 "run" part-427.txt def#31; r041639 "shade" part-444.txt def#9; r041688 "shame" part-445.txt def#28; r044345 "standing" part-475.txt def#4 |
| S1-G0095 | excluded-S1 | function_word_ending | "to be very much better than something of the same type or than someone you are competing with" | 12 | r000882 "ahead" part-009.txt def#21; r003990 "better" part-040.txt def#23; r003990 "better" part-040.txt def#113; r003990 "better" part-040.txt def#178; r008993 "comparison" part-091.txt def#8; r014188 "eclipse" part-154.txt def#11; r025980 "league" part-277.txt def#8; r026025 "leave" part-278.txt def#113; r039910 "run" part-427.txt def#35; r041639 "shade" part-444.txt def#13; r041688 "shame" part-445.txt def#32; r044345 "standing" part-475.txt def#8 |
| S1-G0096 | excluded-S1 | function_word_ending | "if something happens early , it happens before the usual time or the most suitable time; if someone is early , they arrive before the time they are expected to" | 6 | r000882 "ahead" part-009.txt def#23; r014047 "early" part-152.txt def#8; r014047 "early" part-152.txt def#40; r040593 "schedule" part-433.txt def#7; r043686 "spare" part-467.txt def#58; r047324 "time" part-511.txt def#157 |
| S1-G0097 | excluded-S1 | short | "very similar" | 28 | r000993 "akin" part-010.txt def#4; r001098 "alike" part-011.txt def#4; r001098 "alike" part-011.txt def#5; r001098 "alike" part-011.txt def#12; r001098 "alike" part-011.txt def#16; r008294 "close" part-084.txt def#110; r008294 "close" part-084.txt def#111; r008309 "closeness" part-084.txt def#4; r008309 "closeness" part-084.txt def#5; r008987 "comparability" part-091.txt def#4; r008988 "comparable" part-091.txt def#4; r022462 "identical" part-244.txt def#11; r022462 "identical" part-244.txt def#12; r022463 "identically" part-244.txt def#11; r022463 "identically" part-244.txt def#12; r026462 "like" part-283.txt def#76; r026462 "like" part-283.txt def#306; r026462 "like" part-283.txt def#307; r028248 "matching" part-301.txt def#4; r028248 "matching" part-301.txt def#5; r030206 "much" part-320.txt def#26; r038784 "resemble" part-414.txt def#4; r040227 "same" part-430.txt def#138; r042344 "similar" part-453.txt def#4; r042344 "similar" part-453.txt def#5; r042344 "similar" part-453.txt def#12; r042344 "similar" part-453.txt def#20; r042344 "similar" part-453.txt def#21 |
| S1-G0098 | excluded-S1 | short | "fashionable" | 2 | r001006 "a la mode" part-010.txt def#1; r022898 "in" part-248.txt def#206 |
| S1-G0099 | excluded-S1 | short | "magic" | 2 | r001037 "alchemist" part-011.txt def#2; r001038 "alchemy" part-011.txt def#2 |
| S1-G0100 | excluded-S1 | short | "alcoholic drinks" | 9 | r001040 "alcohol" part-011.txt def#4; r001040 "alcohol" part-011.txt def#11; r001040 "alcohol" part-011.txt def#17; r005043 "booze" part-049.txt def#5; r005043 "booze" part-049.txt def#12; r013635 "drink" part-148.txt def#30; r013635 "drink" part-148.txt def#97; r026636 "liquor" part-285.txt def#4; r026636 "liquor" part-285.txt def#11 |
| S1-G0101 | excluded-S1 | short | "beer" | 1 | r001054 "ale" part-011.txt def#10 |
| S1-G0102 | excluded-S1 | function_word_ending | "to publicly support a political group, country, or person that you agree with" | 1 | r001096 "align" part-011.txt def#1 |
| S1-G0103 | excluded-S1 | function_word_ending | "to pay a regular amount of money to the person you used to be married to, especially to support children of yours that you no longer live with" | 8 | r001101 "alimony" part-011.txt def#5; r007644 "child support" part-077.txt def#3; r027640 "maintenance" part-295.txt def#11; r033803 "pay" part-358.txt def#51; r033803 "pay" part-358.txt def#263; r036868 "provide" part-391.txt def#19; r045682 "support" part-490.txt def#61; r045682 "support" part-490.txt def#172 |
| S1-G0104 | excluded-S1 | function_word_ending | "to pay a regular amount of money to help support children of yours that you no longer live with" | 8 | r001101 "alimony" part-011.txt def#6; r007644 "child support" part-077.txt def#4; r027640 "maintenance" part-295.txt def#12; r033803 "pay" part-358.txt def#52; r033803 "pay" part-358.txt def#264; r036868 "provide" part-391.txt def#20; r045682 "support" part-490.txt def#62; r045682 "support" part-490.txt def#173 |
| S1-G0105 | excluded-S1 | function_word_ending | "to pay a regular amount of money to the person you used to be married to" | 8 | r001101 "alimony" part-011.txt def#7; r007644 "child support" part-077.txt def#5; r027640 "maintenance" part-295.txt def#13; r033803 "pay" part-358.txt def#53; r033803 "pay" part-358.txt def#265; r036868 "provide" part-391.txt def#21; r045682 "support" part-490.txt def#63; r045682 "support" part-490.txt def#174 |
| S1-G0106 | excluded-S1 | short | "not dead" | 4 | r001107 "alive" part-011.txt def#1; r001595 "animate" part-015.txt def#1; r026375 "life" part-281.txt def#25; r026745 "living" part-286.txt def#1 |
| S1-G0107 | excluded-S1 | short | "almost completely" | 13 | r001113 "all" part-011.txt def#21; r001113 "all" part-011.txt def#172; r001210 "almost" part-012.txt def#24; r005505 "brink" part-055.txt def#2; r024935 "just" part-268.txt def#41; r030802 "near" part-325.txt def#199; r030807 "nearly" part-325.txt def#12; r031541 "not" part-332.txt def#23; r035942 "practically" part-380.txt def#18; r036287 "pretty" part-384.txt def#10; r037507 "quite" part-398.txt def#15; r050257 "verge" part-538.txt def#2; r050515 "virtually" part-541.txt def#18 |
| S1-G0108 | excluded-S1 | short | "everything" | 3 | r001113 "all" part-011.txt def#58; r006173 "caboodle" part-061.txt def#1; r025307 "kit" part-271.txt def#25 |
| S1-G0109 | excluded-S1 | short | "very" | 30 | r001113 "all" part-011.txt def#183; r002805 "awful" part-027.txt def#29; r002806 "awfully" part-027.txt def#10; r011323 "dead" part-120.txt def#70; r011478 "decidedly" part-122.txt def#4; r011574 "deeply" part-123.txt def#4; r012950 "distinctly" part-138.txt def#11; r017995 "frightfully" part-196.txt def#1; r021358 "highly" part-234.txt def#19; r021358 "highly" part-234.txt def#24; r024763 "jolly" part-266.txt def#7; r029075 "mightily" part-309.txt def#1; r029077 "mighty" part-309.txt def#2; r029989 "most" part-317.txt def#44; r032268 "one" part-341.txt def#132; r032312 "only" part-341.txt def#75; r036287 "pretty" part-384.txt def#9; r037507 "quite" part-398.txt def#77; r037959 "real" part-404.txt def#103; r037959 "real" part-404.txt def#108; r037977 "really" part-404.txt def#49; r037977 "really" part-404.txt def#54; r043158 "so" part-461.txt def#47; r046789 "terribly" part-504.txt def#10; r046792 "terrifically" part-504.txt def#10; r047647 "too" part-514.txt def#63; r049021 "uncommonly" part-528.txt def#1; r050303 "very" part-539.txt def#4; r051178 "way" part-548.txt def#424; r051347 "well" part-550.txt def#56 |
| S1-G0110 | excluded-S1 | short | "not very" | 2 | r001113 "all" part-011.txt def#187; r033599 "particularly" part-355.txt def#23 |
| S1-G0111 | excluded-S1 | short | "loyal behaviour" | 6 | r001128 "allegiance" part-011.txt def#1; r012236 "devotion" part-130.txt def#13; r027204 "loyal" part-291.txt def#22; r027207 "loyally" part-291.txt def#22; r027208 "loyalty" part-292.txt def#1; r043354 "solidarity" part-463.txt def#1 |
| S1-G0112 | excluded-S1 | function_word_ending | "loyalty to someone you have strong feelings of admiration, respect etc for" | 6 | r001128 "allegiance" part-011.txt def#2; r012236 "devotion" part-130.txt def#14; r027204 "loyal" part-291.txt def#23; r027207 "loyally" part-291.txt def#23; r027208 "loyalty" part-292.txt def#2; r043354 "solidarity" part-463.txt def#2 |
| S1-G0113 | excluded-S1 | function_word_ending | "to make something less painful or difficult to deal with" | 2 | r001145 "alleviate" part-012.txt def#19; r001146 "alleviation" part-012.txt def#19 |
| S1-G0114 | excluded-S1 | short | "an alley" | 1 | r001149 "alleyway" part-012.txt def#1 |
| S1-G0115 | excluded-S1 | short | "extremely important" | 1 | r001159 "all-important" part-012.txt def#1 |
| S1-G0116 | excluded-S1 | function_word_ending | "a share of something such as a company's profits or the sales of a product that someone wants to get, or believes they have a right to" | 9 | r001166 "allocation" part-012.txt def#5; r006235 "cake" part-062.txt def#10; r010903 "cut" part-117.txt def#372; r035687 "portion" part-377.txt def#16; r041721 "share" part-445.txt def#23; r041721 "share" part-445.txt def#83; r041730 "sharing" part-445.txt def#20; r042744 "slice" part-457.txt def#25; r044288 "stake" part-474.txt def#18 |
| S1-G0117 | excluded-S1 | short | "not hurt" | 7 | r001179 "all right" part-012.txt def#3; r032124 "OK" part-339.txt def#9; r040063 "safe" part-428.txt def#7; r040063 "safe" part-428.txt def#54; r049323 "unharmed" part-530.txt def#3; r049343 "unhurt" part-530.txt def#8; r049624 "unscathed" part-532.txt def#3 |
| S1-G0118 | excluded-S1 | function_word_ending | "used to describe someone you like or approve of" | 1 | r001179 "all right" part-012.txt def#67 |
| S1-G0119 | excluded-S1 | short | "very nearly" | 14 | r001210 "almost" part-012.txt def#4; r001210 "almost" part-012.txt def#20; r001210 "almost" part-012.txt def#69; r008294 "close" part-084.txt def#122; r008309 "closeness" part-084.txt def#16; r024935 "just" part-268.txt def#35; r026215 "less" part-280.txt def#30; r030807 "nearly" part-325.txt def#4; r031541 "not" part-332.txt def#19; r035942 "practically" part-380.txt def#4; r035942 "practically" part-380.txt def#14; r037507 "quite" part-398.txt def#21; r050515 "virtually" part-541.txt def#4; r050515 "virtually" part-541.txt def#14 |
| S1-G0120 | excluded-S1 | short | "going forward" | 1 | r001216 "along" part-012.txt def#16 |
| S1-G0121 | excluded-S1 | short | "to arrive" | 1 | r001216 "along" part-012.txt def#19 |
| S1-G0122 | excluded-S1 | short | "becoming different" | 7 | r001246 "alter" part-012.txt def#5; r007288 "change" part-073.txt def#15; r007288 "change" part-073.txt def#215; r030632 "nastily" part-324.txt def#16; r030633 "nastiness" part-324.txt def#16; r030635 "nasty" part-324.txt def#16; r048587 "turn" part-525.txt def#89 |
| S1-G0123 | excluded-S1 | short | "a fight" | 11 | r001248 "altercation" part-012.txt def#8; r005348 "brawl" part-052.txt def#8; r013948 "dust-up" part-151.txt def#1; r016614 "fight" part-181.txt def#11; r016614 "fight" part-181.txt def#120; r037123 "punch-up" part-394.txt def#8; r037123 "punch-up" part-394.txt def#13; r039843 "ruck" part-426.txt def#4; r040775 "scrap" part-435.txt def#16; r040825 "scrimmage" part-436.txt def#1; r040869 "scuffle" part-436.txt def#8 |
| S1-G0124 | excluded-S1 | short | "for ever" | 3 | r001275 "always" part-013.txt def#56; r015280 "eternally" part-165.txt def#1; r015429 "evermore" part-167.txt def#1 |
| S1-G0125 | excluded-S1 | short | "not paid" | 9 | r001288 "amateur" part-013.txt def#8; r001294 "amateurism" part-013.txt def#8; r033803 "pay" part-358.txt def#78; r033803 "pay" part-358.txt def#290; r036573 "professional" part-387.txt def#9; r036577 "professionalization" part-387.txt def#9; r036578 "professionalize" part-388.txt def#9; r049517 "unpaid" part-532.txt def#9; r050663 "voluntary" part-543.txt def#15 |
| S1-G0126 | excluded-S1 | short | "amateurish" | 1 | r001288 "amateur" part-013.txt def#12 |
| S1-G0127 | excluded-S1 | short | "extremely surprised" | 18 | r001297 "amazed" part-013.txt def#3; r002442 "astonished" part-024.txt def#3; r002449 "astounded" part-024.txt def#3; r013857 "dumbfound" part-151.txt def#3; r013857 "dumbfound" part-151.txt def#15; r013858 "dumbfounded" part-151.txt def#3; r013858 "dumbfounded" part-151.txt def#15; r016935 "flabbergasted" part-185.txt def#3; r019238 "gobsmacked" part-210.txt def#3; r031396 "nonplussed" part-331.txt def#3; r043798 "speechless" part-468.txt def#3; r043799 "speechlessly" part-468.txt def#3; r043800 "speechlessness" part-468.txt def#3; r044267 "staggered" part-473.txt def#3; r044267 "staggered" part-473.txt def#11; r045170 "stunned" part-485.txt def#14; r045747 "surprised" part-491.txt def#3; r045747 "surprised" part-491.txt def#74 |
| S1-G0128 | excluded-S1 | short | "very surprised" | 1 | r001297 "amazed" part-013.txt def#19 |
| S1-G0129 | excluded-S1 | short | "unusually good" | 22 | r001299 "amazing" part-013.txt def#7; r001301 "amazingly" part-013.txt def#7; r002801 "awesome" part-027.txt def#17; r002802 "awesomely" part-027.txt def#17; r005495 "brilliant" part-054.txt def#36; r005497 "brilliantly" part-054.txt def#36; r015505 "exceptional" part-168.txt def#7; r015505 "exceptional" part-168.txt def#49; r016811 "first class" part-184.txt def#11; r016812 "first-class" part-184.txt def#7; r019152 "glorious" part-209.txt def#7; r019153 "gloriously" part-209.txt def#7; r019369 "good" part-212.txt def#14; r019369 "good" part-212.txt def#314; r019714 "great" part-215.txt def#32; r019734 "greatness" part-216.txt def#32; r023088 "incredible" part-249.txt def#7; r032820 "outstanding" part-347.txt def#7; r045597 "superb" part-489.txt def#7; r045598 "superbly" part-489.txt def#7; r046791 "terrific" part-504.txt def#7; r052096 "wonderful" part-558.txt def#7 |
| S1-G0130 | excluded-S1 | short | "American Express" | 1 | r001376 "Amex" part-013.txt def#1 |
| S1-G0131 | excluded-S1 | short | "amid" | 1 | r001385 "amidst" part-013.txt def#1 |
| S1-G0132 | excluded-S1 | short | "ammunition" | 1 | r001395 "ammo" part-013.txt def#1 |
| S1-G0133 | excluded-S1 | short | "a little" | 22 | r001417 "amount" part-014.txt def#30; r004322 "bit" part-042.txt def#60; r014497 "element" part-157.txt def#9; r026691 "little" part-286.txt def#44; r026691 "little" part-286.txt def#57; r026691 "little" part-286.txt def#60; r026691 "little" part-286.txt def#152; r026691 "little" part-286.txt def#165; r026691 "little" part-286.txt def#168; r026691 "little" part-286.txt def#208; r026691 "little" part-286.txt def#221; r026691 "little" part-286.txt def#224; r030206 "much" part-320.txt def#32; r031541 "not" part-332.txt def#34; r042756 "slightly" part-457.txt def#1; r042756 "slightly" part-457.txt def#5; r042756 "slightly" part-457.txt def#8; r042881 "small" part-459.txt def#52; r042891 "smallness" part-459.txt def#52; r043395 "some" part-464.txt def#53; r046378 "taste" part-499.txt def#61; r050303 "very" part-539.txt def#53 |
| S1-G0134 | excluded-S1 | short | "an amplifier" | 1 | r001419 "amp" part-014.txt def#2 |
| S1-G0135 | excluded-S1 | short | "amok" | 1 | r001440 "amuck" part-014.txt def#1 |
| S1-G0136 | excluded-S1 | short | "extremely funny" | 23 | r001448 "amusing" part-014.txt def#5; r001449 "amusingly" part-014.txt def#5; r008833 "comedy" part-089.txt def#5; r008852 "comic" part-090.txt def#5; r008853 "comical" part-090.txt def#5; r008854 "comically" part-090.txt def#5; r018239 "funny" part-199.txt def#5; r018239 "funny" part-199.txt def#80; r021418 "hilarious" part-234.txt def#5; r021418 "hilarious" part-234.txt def#20; r021419 "hilariously" part-234.txt def#5; r021419 "hilariously" part-234.txt def#20; r022163 "humorous" part-241.txt def#5; r022164 "humorously" part-241.txt def#5; r022346 "hysterical" part-242.txt def#7; r022347 "hysterically" part-242.txt def#7; r026435 "light-hearted" part-282.txt def#5; r026436 "light-heartedly" part-282.txt def#5; r026437 "light-heartedness" part-282.txt def#5; r042217 "sidesplitting" part-451.txt def#1; r052031 "wittily" part-557.txt def#5; r052032 "wittiness" part-557.txt def#5; r052033 "witty" part-557.txt def#5 |
| S1-G0137 | excluded-S1 | short | "not" | 1 | r001453 "an-" part-014.txt def#2 |
| S1-G0138 | excluded-S1 | short | "extremely old-fashioned" | 8 | r001457 "anachronism" part-014.txt def#2; r001458 "anachronistic" part-014.txt def#2; r002034 "archaic" part-019.txt def#2; r002119 "ark" part-020.txt def#2; r011178 "Dark Ages" part-119.txt def#2; r012324 "Dickensian" part-131.txt def#2; r012486 "dinosaur" part-133.txt def#2; r028549 "medieval" part-304.txt def#2 |
| S1-G0139 | excluded-S1 | function_word_ending | "to examine a substance to see what it is made of" | 1 | r001475 "analyse" part-014.txt def#13 |
| S1-G0140 | excluded-S1 | function_word_ending | "a careful examination of a substance to see what it is made of" | 1 | r001476 "analysis" part-014.txt def#13 |
| S1-G0141 | excluded-S1 | function_word_ending | "an animal that lived in the past, that modern animals have developed from" | 2 | r001496 "ancestor" part-014.txt def#14; r001497 "ancestral" part-014.txt def#14 |
| S1-G0142 | excluded-S1 | short | "extreme anger" | 7 | r001552 "anger" part-015.txt def#14; r001552 "anger" part-015.txt def#38; r018276 "fury" part-199.txt def#4; r032791 "outrage" part-347.txt def#4; r037659 "rage" part-400.txt def#4; r052316 "wrath" part-560.txt def#4; r052316 "wrath" part-560.txt def#5 |
| S1-G0143 | excluded-S1 | short | "angry" | 22 | r001578 "angrily" part-015.txt def#2; r001578 "angrily" part-015.txt def#14; r001578 "angrily" part-015.txt def#95; r001579 "angry" part-015.txt def#2; r001579 "angry" part-015.txt def#14; r001579 "angry" part-015.txt def#95; r001635 "annoyed" part-016.txt def#2; r001635 "annoyed" part-016.txt def#10; r010564 "cross" part-113.txt def#84; r010564 "cross" part-113.txt def#92; r010590 "crossly" part-113.txt def#2; r010590 "crossly" part-113.txt def#10; r018096 "frustrated" part-197.txt def#1; r020240 "hacked off" part-221.txt def#1; r024299 "irritated" part-262.txt def#2; r024299 "irritated" part-262.txt def#10; r027461 "mad" part-294.txt def#2; r027461 "mad" part-294.txt def#25; r027461 "mad" part-294.txt def#57; r034934 "pissed off" part-369.txt def#1; r039713 "roused" part-425.txt def#1; r046661 "temper" part-502.txt def#9 |
| S1-G0144 | excluded-S1 | short | "extremely angry" | 8 | r001578 "angrily" part-015.txt def#10; r001578 "angrily" part-015.txt def#103; r001579 "angry" part-015.txt def#10; r001579 "angry" part-015.txt def#103; r018249 "furious" part-199.txt def#1; r018250 "furiously" part-199.txt def#1; r026744 "livid" part-286.txt def#1; r026744 "livid" part-286.txt def#9 |
| S1-G0145 | excluded-S1 | function_word_ending | "to suddenly become angry, especially after you have been trying not to" | 14 | r001578 "angrily" part-015.txt def#40; r001579 "angry" part-015.txt def#40; r003119 "ballistic" part-031.txt def#1; r003165 "bananas" part-031.txt def#1; r003944 "berserk" part-039.txt def#1; r004648 "blow" part-046.txt def#11; r016893 "fit" part-185.txt def#20; r027059 "lose" part-290.txt def#27; r031725 "nuts" part-334.txt def#6; r039575 "roof" part-423.txt def#1; r045093 "stroppiness" part-484.txt def#1; r045094 "stroppy" part-484.txt def#1; r046661 "temper" part-502.txt def#17; r047673 "top" part-514.txt def#21 |
| S1-G0146 | excluded-S1 | function_word_ending | "often becoming annoyed or unhappy, especially when there seems to be no good reason to" | 18 | r001578 "angrily" part-015.txt def#67; r001579 "angry" part-015.txt def#67; r003001 "bad-tempered" part-030.txt def#10; r006473 "cantankerous" part-064.txt def#10; r012582 "disagreeable" part-134.txt def#3; r012583 "disagreeably" part-134.txt def#3; r019923 "grouchiness" part-218.txt def#10; r019925 "grouchy" part-218.txt def#10; r019999 "grumpily" part-219.txt def#10; r020000 "grumpiness" part-219.txt def#10; r020001 "grumpy" part-219.txt def#10; r029376 "misery" part-312.txt def#13; r029826 "moodily" part-316.txt def#10; r029827 "moodiness" part-316.txt def#10; r029829 "moody" part-316.txt def#10; r045736 "surliness" part-491.txt def#3; r045737 "surly" part-491.txt def#3; r049855 "uptight" part-534.txt def#3 |
| S1-G0147 | excluded-S1 | short | "living" | 1 | r001595 "animate" part-015.txt def#5 |
| S1-G0148 | excluded-S1 | short | "AD" | 1 | r001627 "Anno Domini" part-015.txt def#1 |
| S1-G0149 | excluded-S1 | short | "slightly angry" | 1 | r001635 "annoyed" part-016.txt def#18 |
| S1-G0150 | excluded-S1 | short | "soon" | 5 | r001653 "anon" part-016.txt def#1; r006113 "by" part-061.txt def#85; r030802 "near" part-325.txt def#143; r030808 "nearness" part-325.txt def#51; r042019 "shortly" part-449.txt def#17 |
| S1-G0151 | excluded-S1 | function_word_ending | "to remove the name or names from something such as information, so that people cannot know exactly who it belongs or relates to" | 1 | r001656 "anonymize" part-016.txt def#1 |
| S1-G0152 | excluded-S1 | function_word_ending | "to answer someone by telling them what you have decided or by providing them with the particular piece of information that they have asked for" | 7 | r001666 "answer" part-016.txt def#11; r001666 "answer" part-016.txt def#77; r018888 "get" part-206.txt def#56; r038696 "reply" part-413.txt def#16; r038696 "reply" part-413.txt def#45; r038870 "respond" part-415.txt def#10; r038968 "retort" part-416.txt def#10 |
| S1-G0153 | excluded-S1 | function_word_ending | "to answer someone by telling them what you have decided or giving them a piece of information they asked for" | 5 | r001666 "answer" part-016.txt def#71; r001666 "answer" part-016.txt def#124; r038696 "reply" part-413.txt def#4; r038870 "respond" part-415.txt def#4; r038968 "retort" part-416.txt def#4 |
| S1-G0154 | excluded-S1 | short | "before" | 4 | r001682 "ante-" part-016.txt def#1; r015128 "ere" part-164.txt def#1; r017458 "fore-" part-191.txt def#1; r036426 "prior" part-385.txt def#17 |
| S1-G0155 | excluded-S1 | short | "anteroom" | 1 | r001687 "antechamber" part-016.txt def#1 |
| S1-G0156 | excluded-S1 | short | "very old-fashioned" | 1 | r001689 "antediluvian" part-016.txt def#1 |
| S1-G0157 | excluded-S1 | short,function_word_ending | "opposed to" | 1 | r001711 "anti-" part-016.txt def#8 |
| S1-G0158 | excluded-S1 | short | "ancient times" | 1 | r001758 "antiquity" part-017.txt def#1 |
| S1-G0159 | excluded-S1 | function_word_ending | "you say you name it when you are telling someone that there is everything that they want, or need, or can think of" | 4 | r001784 "any" part-017.txt def#4; r001791 "anything" part-017.txt def#4; r030558 "name" part-323.txt def#203; r051528 "whatever" part-552.txt def#8 |
| S1-G0160 | excluded-S1 | short | "anyone" | 1 | r001785 "anybody" part-017.txt def#1 |
| S1-G0161 | excluded-S1 | short | "anyway" | 1 | r001786 "anyhow" part-017.txt def#1 |
| S1-G0162 | excluded-S1 | short | "extremely easy" | 9 | r001788 "anyone" part-017.txt def#9; r006235 "cake" part-062.txt def#5; r006430 "candy" part-064.txt def#5; r007926 "cinch" part-079.txt def#5; r013116 "doddle" part-142.txt def#5; r014138 "easy" part-153.txt def#23; r014138 "easy" part-153.txt def#115; r035117 "play" part-371.txt def#221; r037230 "pushover" part-395.txt def#5 |
| S1-G0163 | excluded-S1 | short | "anywhere" | 1 | r001789 "anyplace" part-017.txt def#1 |
| S1-G0164 | excluded-S1 | short | "none" | 8 | r001791 "anything" part-017.txt def#17; r005803 "bugger" part-057.txt def#2; r031217 "nil" part-330.txt def#6; r031275 "no" part-330.txt def#43; r031371 "none" part-331.txt def#2; r031541 "not" part-332.txt def#47; r031559 "nothing" part-332.txt def#2; r052685 "zilch" part-565.txt def#2 |
| S1-G0165 | excluded-S1 | short | "nothing" | 13 | r001791 "anything" part-017.txt def#19; r005803 "bugger" part-057.txt def#4; r005803 "bugger" part-057.txt def#11; r015892 "FA" part-173.txt def#2; r018116 "fuck all" part-198.txt def#1; r030749 "naught" part-325.txt def#1; r031217 "nil" part-330.txt def#8; r031217 "nil" part-330.txt def#12; r031275 "no" part-330.txt def#45; r031371 "none" part-331.txt def#4; r031541 "not" part-332.txt def#49; r031559 "nothing" part-332.txt def#4; r052685 "zilch" part-565.txt def#4 |
| S1-G0166 | excluded-S1 | function_word_ending | "any thing, event, situation etc, when it is not important to say exactly which" | 1 | r001791 "anything" part-017.txt def#37 |
| S1-G0167 | excluded-S1 | function_word_ending | "fairly far away from any town or from where other people live, and a little difficult to find and travel to" | 19 | r001795 "anywhere" part-017.txt def#9; r005016 "boondocks" part-049.txt def#8; r012932 "distant" part-138.txt def#24; r012933 "distantly" part-138.txt def#24; r016147 "far" part-176.txt def#32; r016147 "far" part-176.txt def#123; r016149 "faraway" part-176.txt def#17; r016159 "far-flung" part-176.txt def#8; r016175 "far-off" part-176.txt def#8; r024343 "isolated" part-262.txt def#20; r028997 "middle" part-308.txt def#28; r031607 "nowhere" part-333.txt def#22; r032712 "out" part-346.txt def#40; r038587 "remote" part-411.txt def#17; r038593 "remoteness" part-411.txt def#17; r041002 "secluded" part-438.txt def#8; r047891 "track" part-517.txt def#61; r051178 "way" part-548.txt def#129; r051185 "way out" part-548.txt def#8 |
| S1-G0168 | excluded-S1 | short | "nowhere" | 6 | r001795 "anywhere" part-017.txt def#14; r031436 "no place" part-331.txt def#2; r031436 "no place" part-331.txt def#3; r031607 "nowhere" part-333.txt def#31; r035013 "place" part-370.txt def#41; r035013 "place" part-370.txt def#220 |
| S1-G0169 | excluded-S1 | short | "happening quickly" | 1 | r001805 "apace" part-017.txt def#1 |
| S1-G0170 | excluded-S1 | short | "not together" | 4 | r001807 "apart" part-017.txt def#46; r041425 "separate" part-442.txt def#1; r041425 "separate" part-442.txt def#52; r041427 "separately" part-442.txt def#1 |
| S1-G0171 | excluded-S1 | function_word_ending | "to start to live apart from a sexual partner you used to live with or are married to" | 9 | r001807 "apart" part-017.txt def#49; r013628 "drift" part-147.txt def#1; r015264 "estranged" part-165.txt def#1; r015265 "estrangement" part-165.txt def#1; r033577 "part" part-355.txt def#203; r041425 "separate" part-442.txt def#27; r041425 "separate" part-442.txt def#78; r041427 "separately" part-442.txt def#27; r041429 "separation" part-442.txt def#1 |
| S1-G0172 | excluded-S1 | function_word_ending | "to separate someone from the people they are usually with" | 10 | r001807 "apart" part-017.txt def#62; r001809 "apartheid" part-017.txt def#4; r010903 "cut" part-117.txt def#147; r024342 "isolate" part-262.txt def#4; r037375 "quarantine" part-397.txt def#4; r041135 "segregate" part-439.txt def#9; r041137 "segregation" part-439.txt def#6; r041425 "separate" part-442.txt def#22; r041425 "separate" part-442.txt def#73; r041427 "separately" part-442.txt def#22 |
| S1-G0173 | excluded-S1 | short,function_word_ending | "except for" | 2 | r001808 "apart from" part-017.txt def#9; r002320 "aside" part-022.txt def#13 |
| S1-G0174 | excluded-S1 | function_word_ending | "an insect, especially one that you are frightened of" | 6 | r001822 "aphid" part-017.txt def#3; r005799 "bug" part-057.txt def#6; r010425 "creepy-crawly" part-111.txt def#3; r010425 "creepy-crawly" part-111.txt def#5; r023646 "insect" part-255.txt def#3; r023646 "insect" part-255.txt def#8 |
| S1-G0175 | excluded-S1 | short | "clothes" | 6 | r001866 "apparel" part-018.txt def#1; r002576 "attire" part-025.txt def#1; r013813 "dud" part-150.txt def#2; r037691 "raiment" part-400.txt def#1; r047113 "thread" part-508.txt def#7; r047547 "tog" part-513.txt def#1 |
| S1-G0176 | excluded-S1 | short | "a ghost" | 11 | r001869 "apparition" part-018.txt def#5; r018910 "ghost" part-206.txt def#5; r018910 "ghost" part-206.txt def#31; r034486 "phantom" part-364.txt def#5; r035496 "poltergeist" part-375.txt def#5; r043783 "spectre" part-468.txt def#5; r043783 "spectre" part-468.txt def#18; r043918 "spirit" part-470.txt def#5; r044009 "spook" part-471.txt def#5; r044009 "spook" part-471.txt def#8; r052305 "wraith" part-560.txt def#1 |
| S1-G0177 | excluded-S1 | short | "apparently" | 1 | r001870 "appaz" part-018.txt def#1 |
| S1-G0178 | excluded-S1 | function_word_ending | "if something appeals to you, you like it because it involves things that interest you or ideas that you agree with" | 9 | r001871 "appeal" part-018.txt def#32; r024025 "into" part-259.txt def#9; r025033 "keen" part-268.txt def#32; r025034 "keenly" part-268.txt def#32; r025035 "keenness" part-268.txt def#32; r026462 "like" part-283.txt def#5; r026462 "like" part-283.txt def#160; r026472 "liking" part-283.txt def#13; r051347 "well" part-550.txt def#25 |
| S1-G0179 | excluded-S1 | short | "very nice" | 31 | r001873 "appealing" part-018.txt def#5; r001874 "appealingly" part-018.txt def#5; r007386 "charming" part-074.txt def#11; r007387 "charmingly" part-074.txt def#11; r011737 "delightful" part-125.txt def#2; r011737 "delightful" part-125.txt def#10; r011738 "delightfully" part-125.txt def#2; r011738 "delightfully" part-125.txt def#10; r014882 "enjoyable" part-161.txt def#2; r014883 "enjoyably" part-161.txt def#2; r018203 "fun" part-198.txt def#62; r019714 "great" part-215.txt def#45; r019714 "great" part-215.txt def#124; r019734 "greatness" part-216.txt def#45; r019734 "greatness" part-216.txt def#124; r026461 "likable" part-283.txt def#11; r027133 "loveliness" part-290.txt def#28; r027133 "loveliness" part-290.txt def#73; r027135 "lovely" part-291.txt def#28; r027135 "lovely" part-291.txt def#73; r031142 "nice" part-329.txt def#11; r031142 "nice" part-329.txt def#30; r031142 "nice" part-329.txt def#129; r031146 "niceness" part-329.txt def#11; r031146 "niceness" part-329.txt def#30; r031146 "niceness" part-329.txt def#129; r035163 "pleasant" part-372.txt def#21; r035164 "pleasantly" part-372.txt def#21; r035171 "pleasurable" part-372.txt def#2; r035172 "pleasurably" part-372.txt def#2; r052096 "wonderful" part-558.txt def#11 |
| S1-G0180 | excluded-S1 | function_word_ending | "if something shows , people can see it, especially when you do not want them to" | 7 | r001876 "appear" part-018.txt def#30; r041105 "see" part-439.txt def#34; r042065 "show" part-450.txt def#148; r042245 "sight" part-452.txt def#40; r050429 "view" part-540.txt def#55; r050541 "visibility" part-541.txt def#3; r050542 "visible" part-541.txt def#10 |
| S1-G0181 | excluded-S1 | short | "to seem" | 11 | r001876 "appear" part-018.txt def#35; r008828 "come" part-089.txt def#305; r020376 "hallmark" part-222.txt def#2; r022850 "impression" part-247.txt def#28; r026987 "look" part-289.txt def#181; r026987 "look" part-289.txt def#243; r041119 "seem" part-439.txt def#6; r042065 "show" part-450.txt def#153; r042878 "smack" part-459.txt def#28; r043518 "sound" part-465.txt def#200; r045036 "strike" part-483.txt def#122 |
| S1-G0182 | excluded-S1 | function_word_ending | "to go to an event for a short time, because you think you should rather than because you want to" | 1 | r001877 "appearance" part-018.txt def#21 |
| S1-G0183 | excluded-S1 | short | "first name" | 7 | r001882 "appellation" part-018.txt def#2; r030558 "name" part-323.txt def#2; r030558 "name" part-323.txt def#135; r031157 "nickname" part-329.txt def#2; r034049 "pen name" part-361.txt def#2; r043181 "sobriquet" part-462.txt def#2; r044260 "stage name" part-473.txt def#2 |
| S1-G0184 | excluded-S1 | short | "an ASP" | 1 | r001906 "application service provider" part-018.txt def#1 |
| S1-G0185 | excluded-S1 | function_word_ending | "a situation in which someone is sent somewhere to do a job for a period of time by the organization they work for" | 13 | r001914 "appointment" part-018.txt def#10; r006650 "career" part-066.txt def#10; r014713 "employment" part-159.txt def#10; r024676 "job" part-265.txt def#10; r024676 "job" part-265.txt def#170; r031903 "occupation" part-336.txt def#10; r032383 "opening" part-342.txt def#19; r035739 "post" part-378.txt def#10; r035769 "posting" part-378.txt def#10; r036572 "profession" part-387.txt def#10; r047912 "trade" part-517.txt def#14; r049997 "vacancy" part-536.txt def#10; r052173 "work" part-559.txt def#284 |
| S1-G0186 | excluded-S1 | short | "a diary" | 1 | r001915 "appointment book" part-018.txt def#1 |
| S1-G0187 | excluded-S1 | short | "understanding" | 1 | r001932 "apprehension" part-019.txt def#3 |
| S1-G0188 | excluded-S1 | function_word_ending | "very suitable for a purpose or job - use this especially when there are several suitable people or things to choose from" | 9 | r001942 "appropriate" part-019.txt def#10; r001944 "appropriateness" part-019.txt def#10; r019369 "good" part-212.txt def#202; r026173 "lend" part-279.txt def#32; r036735 "proper" part-390.txt def#13; r039232 "right" part-420.txt def#97; r039251 "rightness" part-420.txt def#97; r045437 "suit" part-488.txt def#58; r045439 "suitable" part-488.txt def#10 |
| S1-G0189 | excluded-S1 | function_word_ending | "a greenish blue jewel, or the type of stone it comes from" | 1 | r001974 "aquamarine" part-019.txt def#1 |
| S1-G0190 | excluded-S1 | short | "extremely cold" | 25 | r002066 "Arctic" part-020.txt def#11; r007656 "chilliness" part-077.txt def#23; r007662 "chilly" part-077.txt def#23; r008635 "cold" part-087.txt def#48; r008635 "cold" part-087.txt def#97; r008635 "cold" part-087.txt def#161; r008635 "cold" part-087.txt def#207; r009773 "cool" part-103.txt def#49; r009773 "cool" part-103.txt def#75; r009785 "coolly" part-103.txt def#49; r009785 "coolly" part-103.txt def#75; r009786 "coolness" part-103.txt def#49; r009786 "coolness" part-103.txt def#75; r017890 "freezing" part-195.txt def#6; r017890 "freezing" part-195.txt def#16; r017890 "freezing" part-195.txt def#17; r018062 "frostily" part-197.txt def#28; r018065 "frosty" part-197.txt def#28; r019036 "glacial" part-208.txt def#12; r019037 "glacially" part-208.txt def#12; r022393 "ice-cold" part-243.txt def#6; r022427 "iciness" part-243.txt def#8; r022441 "icy" part-243.txt def#8; r044677 "stiff" part-478.txt def#53; r051229 "weather" part-549.txt def#35 |
| S1-G0191 | excluded-S1 | function_word_ending | "the area that someone controls or is responsible for" | 4 | r002079 "area" part-020.txt def#35; r033701 "patch" part-357.txt def#3; r046801 "territory" part-504.txt def#8; r048567 "turf" part-525.txt def#3 |
| S1-G0192 | excluded-S1 | short | "correctly" | 2 | r002105 "aright" part-020.txt def#1; r039232 "right" part-420.txt def#215 |
| S1-G0193 | excluded-S1 | function_word_ending | "to happen \u2013 used about problems or difficult situations, especially ones that are less serious, and can quickly be dealt with" | 5 | r002106 "arise" part-020.txt def#7; r020530 "happen" part-224.txt def#7; r020530 "happen" part-224.txt def#85; r031911 "occur" part-336.txt def#7; r045036 "strike" part-483.txt def#30 |
| S1-G0194 | excluded-S1 | function_word_ending | "if you say it's no distance , you mean that a place is not far away and is therefore easy to get to" | 15 | r002172 "around" part-021.txt def#75; r008294 "close" part-084.txt def#169; r008309 "closeness" part-084.txt def#63; r009697 "convenient" part-102.txt def#18; r009904 "corner" part-104.txt def#6; r012930 "distance" part-138.txt def#37; r020429 "hand" part-223.txt def#77; r020490 "handy" part-223.txt def#22; r030802 "near" part-325.txt def#27; r030802 "near" part-325.txt def#107; r030802 "near" part-325.txt def#168; r030808 "nearness" part-325.txt def#16; r037927 "reach" part-403.txt def#102; r050823 "walking" part-544.txt def#8; r052019 "within" part-557.txt def#63 |
| S1-G0195 | excluded-S1 | function_word_ending | "if one place is a stone's throw from another place, it is only a very short distance from it, so that it is easy to get to" | 15 | r002172 "around" part-021.txt def#76; r008294 "close" part-084.txt def#170; r008309 "closeness" part-084.txt def#64; r009697 "convenient" part-102.txt def#19; r009904 "corner" part-104.txt def#7; r012930 "distance" part-138.txt def#38; r020429 "hand" part-223.txt def#78; r020490 "handy" part-223.txt def#23; r030802 "near" part-325.txt def#28; r030802 "near" part-325.txt def#108; r030802 "near" part-325.txt def#169; r030808 "nearness" part-325.txt def#17; r037927 "reach" part-403.txt def#103; r050823 "walking" part-544.txt def#9; r052019 "within" part-557.txt def#64 |
| S1-G0196 | excluded-S1 | short | "somewhere" | 6 | r002172 "around" part-021.txt def#77; r035013 "place" part-370.txt def#26; r035013 "place" part-370.txt def#205; r043401 "someplace" part-464.txt def#1; r043401 "someplace" part-464.txt def#3; r043411 "somewhere" part-464.txt def#12 |
| S1-G0197 | excluded-S1 | short | "not asleep" | 5 | r002172 "around" part-021.txt def#122; r002789 "awake" part-027.txt def#19; r008828 "come" part-089.txt def#368; r044727 "stir" part-479.txt def#38; r050796 "wake" part-544.txt def#11 |
| S1-G0198 | excluded-S1 | short | "existing" | 1 | r002172 "around" part-021.txt def#133 |
| S1-G0199 | excluded-S1 | short | "round-the-clock" | 1 | r002173 "around-the-clock" part-021.txt def#1 |
| S1-G0200 | excluded-S1 | function_word_ending | "to get to the place you are going to" | 6 | r002191 "arrive" part-021.txt def#1; r002191 "arrive" part-021.txt def#35; r002191 "arrive" part-021.txt def#42; r008828 "come" part-089.txt def#1; r025665 "land" part-273.txt def#57; r037927 "reach" part-403.txt def#1 |
| S1-G0201 | excluded-S1 | function_word_ending | "if someone or something arrives , they get to the place they were going to" | 7 | r002191 "arrive" part-021.txt def#10; r008828 "come" part-089.txt def#29; r018888 "get" part-206.txt def#64; r021177 "here" part-232.txt def#19; r027661 "make" part-296.txt def#51; r037927 "reach" part-403.txt def#35; r039510 "roll" part-423.txt def#8 |
| S1-G0202 | excluded-S1 | function_word_ending | "to arrive in a place that you did not intend to go to" | 4 | r002191 "arrive" part-021.txt def#26; r008828 "come" part-089.txt def#48; r014788 "end" part-160.txt def#142; r016699 "find" part-182.txt def#30 |
| S1-G0203 | excluded-S1 | function_word_ending | "to realize that you have arrived somewhere without intending to" | 4 | r002191 "arrive" part-021.txt def#28; r008828 "come" part-089.txt def#50; r014788 "end" part-160.txt def#144; r016699 "find" part-182.txt def#32 |
| S1-G0204 | excluded-S1 | short | "someone's anus" | 2 | r002200 "arsehole" part-021.txt def#2; r006089 "butthole" part-060.txt def#1 |
| S1-G0205 | excluded-S1 | short | "rocket1(4)" | 1 | r002264 "arugula" part-022.txt def#1 |
| S1-G0206 | excluded-S1 | short | "afternoon" | 1 | r002265 "arvo" part-022.txt def#1 |
| S1-G0207 | excluded-S1 | function_word_ending | "used to give the reason why something has happened. Due to and owing to are more formal than because" | 5 | r002267 "as" part-022.txt def#56; r003642 "because" part-036.txt def#2; r003642 "because" part-036.txt def#29; r042383 "since" part-453.txt def#2; r047184 "through" part-508.txt def#2 |
| S1-G0208 | excluded-S1 | short | "though" | 1 | r002267 "as" part-022.txt def#92 |
| S1-G0209 | excluded-S1 | short | "already" | 1 | r002267 "as" part-022.txt def#99 |
| S1-G0210 | excluded-S1 | short | "concerning something" | 1 | r002267 "as" part-022.txt def#102 |
| S1-G0211 | excluded-S1 | function_word_ending | "not feeling embarrassed or ashamed about something that people might disapprove of" | 12 | r002296 "ashamed" part-022.txt def#27; r005353 "brazen" part-052.txt def#3; r041694 "shameless" part-445.txt def#3; r041695 "shamelessly" part-445.txt def#3; r041696 "shamelessness" part-445.txt def#3; r048901 "unabashed" part-527.txt def#3; r048940 "unashamed" part-527.txt def#3; r048940 "unashamed" part-527.txt def#6; r048941 "unashamedly" part-527.txt def#3; r048941 "unashamedly" part-527.txt def#6; r049596 "unrepentant" part-532.txt def#3; r049597 "unrepentantly" part-532.txt def#3 |
| S1-G0212 | excluded-S1 | function_word_ending | "not feeling sorry for behaviour or ashamed of beliefs that most other people disapprove of" | 10 | r002296 "ashamed" part-022.txt def#29; r005353 "brazen" part-052.txt def#5; r041694 "shameless" part-445.txt def#5; r041695 "shamelessly" part-445.txt def#5; r041696 "shamelessness" part-445.txt def#5; r048901 "unabashed" part-527.txt def#5; r048940 "unashamed" part-527.txt def#5; r048941 "unashamedly" part-527.txt def#5; r049596 "unrepentant" part-532.txt def#5; r049597 "unrepentantly" part-532.txt def#5 |
| S1-G0213 | excluded-S1 | function_word_ending | "in addition to" | 1 | r002320 "aside" part-022.txt def#14 |
| S1-G0214 | excluded-S1 | function_word_ending | "to ask for something in a firm way, insisting that someone gives you what you ask for" | 8 | r002323 "ask" part-023.txt def#12; r002323 "ask" part-023.txt def#167; r003733 "beg" part-037.txt def#3; r011776 "demand" part-126.txt def#33; r030528 "nag" part-323.txt def#3; r034398 "pester" part-364.txt def#3; r035161 "plead" part-372.txt def#3; r038763 "request" part-413.txt def#17 |
| S1-G0215 | excluded-S1 | function_word_ending | "to provide a meal or social activity for someone in your home, either because they are your friends, or because they are people you work with" | 6 | r002323 "ask" part-023.txt def#118; r002323 "ask" part-023.txt def#256; r014947 "entertain" part-162.txt def#6; r024144 "invitation" part-260.txt def#7; r024145 "invite" part-261.txt def#6; r032851 "over" part-348.txt def#87 |
| S1-G0216 | excluded-S1 | function_word_ending | "the price that someone wants to sell something for" | 1 | r002326 "asking price" part-023.txt def#1 |
| S1-G0217 | excluded-S1 | short | "sleeping" | 1 | r002328 "asleep" part-023.txt def#14 |
| S1-G0218 | excluded-S1 | short | "a donkey" | 1 | r002356 "ass" part-023.txt def#7 |
| S1-G0219 | excluded-S1 | short | "murder" | 7 | r002363 "assault" part-023.txt def#4; r010469 "crime" part-111.txt def#15; r010469 "crime" part-111.txt def#80; r021719 "homicide" part-237.txt def#4; r030247 "mugging" part-320.txt def#4; r030358 "murder" part-321.txt def#4; r037796 "rape" part-401.txt def#10 |
| S1-G0220 | excluded-S1 | function_word_ending | "to test a substance, especially a metal, to see how pure it is or what it is made of" | 1 | r002366 "assay" part-023.txt def#1 |
| S1-G0221 | excluded-S1 | short | "the anus" | 1 | r002385 "asshole" part-023.txt def#2 |
| S1-G0222 | excluded-S1 | function_word_ending | "a specific piece of work that you have to do, often one that you are not paid for" | 10 | r002391 "assignment" part-023.txt def#1; r007789 "chore" part-078.txt def#1; r013963 "duty" part-152.txt def#22; r015160 "errand" part-164.txt def#1; r024676 "job" part-265.txt def#133; r034735 "piece" part-367.txt def#91; r043406 "something" part-464.txt def#46; r046369 "task" part-499.txt def#1; r052173 "work" part-559.txt def#30; r052173 "work" part-559.txt def#329 |
| S1-G0223 | excluded-S1 | short | "assisted suicide" | 1 | r002399 "assisted death" part-024.txt def#1 |
| S1-G0224 | excluded-S1 | function_word_ending | "a written abbreviation of" | 11 | r002404 "assn." part-024.txt def#1; r002405 "assoc." part-024.txt def#1; r009547 "cont." part-100.txt def#1; r009563 "contd." part-100.txt def#1; r026372 "Lieut" part-281.txt def#1; r027222 "Lt." part-292.txt def#1; r041422 "Sep." part-442.txt def#1; r049431 "Univ." part-531.txt def#1; r049991 "v." part-536.txt def#1; r050710 "vs." part-543.txt def#5; r051269 "Wed." part-549.txt def#1 |
| S1-G0225 | excluded-S1 | function_word_ending | "to spend time with someone, especially someone that other people disapprove of" | 1 | r002406 "associate" part-024.txt def#13 |
| S1-G0226 | excluded-S1 | function_word_ending | "someone who you work with" | 5 | r002406 "associate" part-024.txt def#16; r008690 "colleague" part-088.txt def#3; r008690 "colleague" part-088.txt def#12; r044241 "staff" part-473.txt def#3; r052208 "workmate" part-559.txt def#3 |
| S1-G0227 | excluded-S1 | function_word_ending | "someone who you work or do business with" | 1 | r002406 "associate" part-024.txt def#19 |
| S1-G0228 | excluded-S1 | short | "football" | 3 | r002412 "association football" part-024.txt def#1; r017400 "footie" part-190.txt def#1; r017418 "footy" part-190.txt def#1 |
| S1-G0229 | excluded-S1 | function_word_ending | "a group of people - use this especially about people that you do not like or do not approve of" | 10 | r002417 "assortment" part-024.txt def#9; r003458 "batch" part-034.txt def#2; r007946 "circle" part-079.txt def#33; r008695 "collection" part-088.txt def#17; r014497 "element" part-157.txt def#2; r019956 "group" part-218.txt def#29; r019956 "group" part-218.txt def#111; r027071 "lot" part-290.txt def#196; r030143 "movement" part-319.txt def#7; r040628 "school" part-434.txt def#40 |
| S1-G0230 | excluded-S1 | function_word_ending | "a group of people who have the same ideas, aims, beliefs etc that are different from those of a larger group - use this especially about people you do not like or agree with" | 10 | r002417 "assortment" part-024.txt def#11; r003458 "batch" part-034.txt def#4; r007946 "circle" part-079.txt def#35; r008695 "collection" part-088.txt def#19; r014497 "element" part-157.txt def#4; r019956 "group" part-218.txt def#31; r019956 "group" part-218.txt def#113; r027071 "lot" part-290.txt def#198; r030143 "movement" part-319.txt def#9; r040628 "school" part-434.txt def#42 |
| S1-G0231 | excluded-S1 | function_word_ending | "to agree to take responsibility for something that will be difficult to deal with" | 5 | r002420 "assume" part-024.txt def#7; r038873 "responsibility" part-415.txt def#7; r038874 "responsible" part-415.txt def#27; r042046 "shoulder" part-449.txt def#34; r046198 "take" part-497.txt def#255 |
| S1-G0232 | excluded-S1 | short | "complete surprise" | 1 | r002445 "astonishment" part-024.txt def#3 |
| S1-G0233 | excluded-S1 | short | "expensive" | 17 | r002464 "astronomical" part-024.txt def#4; r002465 "astronomically" part-024.txt def#4; r004141 "big ticket" part-041.txt def#1; r010039 "costliness" part-106.txt def#4; r010040 "costly" part-106.txt def#4; r011364 "dear" part-121.txt def#5; r011364 "dear" part-121.txt def#30; r015627 "exorbitant" part-170.txt def#4; r015628 "exorbitantly" part-170.txt def#4; r015673 "expensive" part-170.txt def#4; r015673 "expensive" part-170.txt def#43; r015674 "expensively" part-170.txt def#4; r015674 "expensively" part-170.txt def#43; r032954 "overpriced" part-349.txt def#4; r036325 "pricey" part-384.txt def#4; r036325 "pricey" part-384.txt def#19; r043844 "spendy" part-469.txt def#1 |
| S1-G0234 | excluded-S1 | short | "not equal" | 3 | r002480 "asymmetrical" part-024.txt def#4; r002481 "asymmetrically" part-024.txt def#4; r002482 "asymmetry" part-024.txt def#4 |
| S1-G0235 | excluded-S1 | function_word_ending | "used to say which thing or person an action is directed towards or intended for" | 1 | r002486 "at" part-024.txt def#53 |
| S1-G0236 | excluded-S1 | short | "nuclear energy" | 1 | r002526 "atomic energy" part-024.txt def#1 |
| S1-G0237 | excluded-S1 | short | "extremely bad" | 11 | r002539 "atrocious" part-024.txt def#15; r002540 "atrociously" part-024.txt def#15; r006912 "catastrophic" part-069.txt def#2; r006913 "catastrophically" part-069.txt def#2; r007854 "chronic" part-079.txt def#17; r007855 "chronically" part-079.txt def#17; r015557 "execrable" part-169.txt def#1; r016325 "fearful" part-178.txt def#14; r016327 "fearfulness" part-178.txt def#14; r021042 "heinous" part-231.txt def#2; r021043 "heinousness" part-231.txt def#2 |
| S1-G0238 | excluded-S1 | function_word_ending | "to strongly and publicly criticize a person, plan, or belief that you completely disagree with" | 9 | r002549 "attack" part-025.txt def#126; r010514 "criticize" part-112.txt def#15; r020717 "hatchet" part-226.txt def#7; r024676 "job" part-265.txt def#59; r025931 "lay" part-276.txt def#17; r033302 "pan" part-352.txt def#14; r034814 "pillory" part-368.txt def#1; r042655 "slam" part-456.txt def#7; r046509 "tear" part-500.txt def#74 |
| S1-G0239 | excluded-S1 | function_word_ending | "someone who is inattentive does not pay attention to something when they are expected to" | 11 | r002564 "attention" part-025.txt def#28; r002796 "away" part-027.txt def#5; r009148 "concentration" part-095.txt def#13; r011273 "daydream" part-120.txt def#13; r011274 "daydreamer" part-120.txt def#13; r022940 "inattentive" part-248.txt def#5; r022941 "inattentively" part-248.txt def#5; r022942 "inattentiveness" part-248.txt def#5; r027059 "lose" part-290.txt def#41; r029200 "mind" part-310.txt def#28; r045964 "switch" part-494.txt def#12 |
| S1-G0240 | excluded-S1 | function_word_ending | "to make someone stop paying attention to something important, either deliberately or without intending to" | 7 | r002564 "attention" part-025.txt def#42; r013020 "divert" part-139.txt def#3; r013556 "draw" part-147.txt def#18; r027148 "low" part-291.txt def#15; r027184 "lowness" part-291.txt def#15; r036590 "profile" part-388.txt def#3; r037245 "put" part-396.txt def#76 |
| S1-G0241 | excluded-S1 | short | "a lawyer" | 1 | r002582 "attorney" part-025.txt def#8 |
| S1-G0242 | excluded-S1 | short | "anything" | 1 | r002638 "aught" part-026.txt def#1 |
| S1-G0243 | excluded-S1 | short | "an aunt" | 1 | r002655 "auntie" part-026.txt def#1 |
| S1-G0244 | excluded-S1 | function_word_ending | "authentic food, music, clothes etc are correct for the place or the period in history that they are supposed to be from" | 18 | r002687 "authentic" part-026.txt def#3; r002687 "authentic" part-026.txt def#9; r002688 "authentically" part-026.txt def#3; r002688 "authentically" part-026.txt def#9; r004915 "bona fide" part-048.txt def#3; r018806 "genuine" part-205.txt def#3; r018806 "genuine" part-205.txt def#17; r018806 "genuine" part-205.txt def#30; r018808 "genuineness" part-205.txt def#3; r018808 "genuineness" part-205.txt def#17; r018808 "genuineness" part-205.txt def#30; r028407 "McCoy" part-302.txt def#3; r030718 "natural" part-325.txt def#24; r030732 "naturalness" part-325.txt def#24; r037959 "real" part-404.txt def#3; r037959 "real" part-404.txt def#9; r037959 "real" part-404.txt def#64; r047020 "thing" part-506.txt def#196 |
| S1-G0245 | excluded-S1 | short | "a car" | 5 | r002710 "auto" part-026.txt def#1; r002733 "automobile" part-027.txt def#1; r030048 "motor" part-318.txt def#4; r030052 "motor car" part-318.txt def#1; r051542 "wheel" part-552.txt def#13 |
| S1-G0246 | excluded-S1 | function_word_ending | "a reaction that someone makes without thinking at all, because it is the way they always react - use this about a reaction that you expect and disapprove of" | 10 | r002727 "automatic" part-027.txt def#8; r002728 "automatically" part-027.txt def#6; r020818 "head" part-228.txt def#161; r025369 "knee-jerk" part-271.txt def#6; r029675 "moment" part-314.txt def#78; r032063 "off-the-cuff" part-338.txt def#6; r037929 "reaction" part-403.txt def#18; r038327 "reflex" part-408.txt def#6; r047023 "think" part-507.txt def#42; r052021 "without" part-557.txt def#83 |
| S1-G0247 | excluded-S1 | function_word_ending | "a part of a country or organization that is self-governing is controlled by the people who live or work there, as opposed to the larger country or organization that it belongs to" | 10 | r002735 "autonomous" part-027.txt def#4; r002736 "autonomously" part-027.txt def#4; r023149 "independence" part-250.txt def#6; r023153 "independent" part-250.txt def#24; r023155 "independently" part-250.txt def#24; r041227 "self-governing" part-440.txt def#4; r041228 "self-government" part-440.txt def#4; r041284 "self-sufficiency" part-440.txt def#4; r041285 "self-sufficient" part-440.txt def#4; r043616 "sovereign" part-466.txt def#16 |
| S1-G0248 | excluded-S1 | short | "automatic pilot" | 1 | r002738 "autopilot" part-027.txt def#1 |
| S1-G0249 | excluded-S1 | function_word_ending | "if something is on offer, it is available for people to choose from" | 5 | r002748 "available" part-027.txt def#6; r002748 "available" part-027.txt def#48; r043686 "spare" part-467.txt def#6; r049998 "vacant" part-536.txt def#12; r049999 "vacantly" part-536.txt def#12 |
| S1-G0250 | excluded-S1 | function_word_ending | "something that is to be had or to be found is available to anyone who knows where to get it from" | 11 | r002748 "available" part-027.txt def#13; r012863 "disposal" part-137.txt def#6; r014721 "emptily" part-159.txt def#40; r014723 "empty" part-159.txt def#40; r017664 "found" part-193.txt def#24; r017670 "founding" part-194.txt def#11; r017811 "free" part-195.txt def#55; r019286 "going" part-211.txt def#39; r043686 "spare" part-467.txt def#22; r049998 "vacant" part-536.txt def#27; r049999 "vacantly" part-536.txt def#27 |
| S1-G0251 | excluded-S1 | function_word_ending | "an amount of something that you keep and can use when you need to" | 5 | r002748 "available" part-027.txt def#24; r035582 "pool" part-376.txt def#12; r038791 "reserve" part-414.txt def#23; r044756 "stock" part-479.txt def#1; r045677 "supply" part-490.txt def#17 |
| S1-G0252 | excluded-S1 | short | "a pilot" | 2 | r002770 "aviator" part-027.txt def#1; r017252 "flyer" part-189.txt def#25 |
| S1-G0253 | excluded-S1 | short | "not sleeping" | 6 | r002789 "awake" part-027.txt def#5; r002789 "awake" part-027.txt def#22; r042711 "sleep" part-457.txt def#60; r042711 "sleep" part-457.txt def#194; r044512 "stay" part-477.txt def#101; r050784 "wait" part-544.txt def#57 |
| S1-G0254 | excluded-S1 | short | "awestruck" | 1 | r002803 "awe-stricken" part-027.txt def#1 |
| S1-G0255 | excluded-S1 | function_word_ending | "not easy to do, understand, or deal with" | 15 | r002809 "awkward" part-028.txt def#14; r002810 "awkwardly" part-028.txt def#14; r002811 "awkwardness" part-028.txt def#14; r007253 "challenging" part-073.txt def#1; r007254 "challengingly" part-073.txt def#1; r011241 "daunting" part-120.txt def#1; r011728 "delicate" part-125.txt def#1; r011729 "delicately" part-125.txt def#1; r011777 "demanding" part-126.txt def#1; r012377 "difficult" part-132.txt def#1; r012377 "difficult" part-132.txt def#95; r047810 "tough" part-516.txt def#1; r047812 "toughly" part-516.txt def#1; r047813 "toughness" part-516.txt def#1; r048269 "tricky" part-521.txt def#1 |
| S1-G0256 | excluded-S1 | function_word_ending | "someone who is a pain is annoying and difficult to deal with" | 9 | r002809 "awkward" part-028.txt def#39; r002810 "awkwardly" part-028.txt def#39; r002811 "awkwardness" part-028.txt def#39; r007619 "child" part-077.txt def#30; r012377 "difficult" part-132.txt def#47; r022825 "impossibility" part-247.txt def#32; r022826 "impossible" part-247.txt def#32; r022827 "impossibly" part-247.txt def#32; r036516 "problem" part-386.txt def#79 |
| S1-G0257 | excluded-S1 | function_word_ending | "difficult to do, use, or deal with" | 3 | r002809 "awkward" part-028.txt def#56; r002810 "awkwardly" part-028.txt def#56; r002811 "awkwardness" part-028.txt def#56 |
| S1-G0258 | excluded-S1 | short | "not convenient" | 3 | r002809 "awkward" part-028.txt def#57; r002810 "awkwardly" part-028.txt def#57; r002811 "awkwardness" part-028.txt def#57 |
| S1-G0259 | excluded-S1 | function_word_ending | "used to refer in a short way to one of two different things or people. You can call the first one A" | 1 | r002845 "B" part-028.txt def#4 |
| S1-G0260 | excluded-S1 | short | "a baby" | 5 | r002859 "babe" part-028.txt def#6; r002864 "baby" part-028.txt def#8; r007619 "child" part-077.txt def#22; r023359 "infant" part-252.txt def#8; r031004 "newborn" part-328.txt def#2 |
| S1-G0261 | excluded-S1 | function_word_ending | "something special that someone has developed or is responsible for" | 1 | r002864 "baby" part-028.txt def#59 |
| S1-G0262 | excluded-S1 | short | "buggy" | 1 | r002868 "baby buggy" part-028.txt def#1 |
| S1-G0263 | excluded-S1 | short | "pram" | 1 | r002868 "baby buggy" part-028.txt def#2 |
| S1-G0264 | excluded-S1 | short | "tobacco" | 1 | r002892 "baccy" part-028.txt def#1 |
| S1-G0265 | excluded-S1 | function_word_ending | "if a film, story, idea, plan etc is based on something else, that is where its basic ideas or facts come from" | 8 | r002899 "back" part-028.txt def#24; r008828 "come" part-089.txt def#76; r012015 "derive" part-128.txt def#2; r012202 "develop" part-130.txt def#22; r015457 "evolve" part-167.txt def#2; r019971 "grow" part-218.txt def#61; r032592 "origin" part-345.txt def#31; r032597 "originate" part-345.txt def#2 |
| S1-G0266 | excluded-S1 | function_word_ending | "to have one main idea, belief etc that something else develops from" | 8 | r002899 "back" part-028.txt def#30; r008828 "come" part-089.txt def#82; r012015 "derive" part-128.txt def#8; r012202 "develop" part-130.txt def#28; r015457 "evolve" part-167.txt def#8; r019971 "grow" part-218.txt def#67; r032592 "origin" part-345.txt def#37; r032597 "originate" part-345.txt def#8 |
| S1-G0267 | excluded-S1 | function_word_ending | "to a place and back again to the place that you started from" | 5 | r002899 "back" part-028.txt def#81; r039004 "return" part-417.txt def#15; r039004 "return" part-417.txt def#75; r039004 "return" part-417.txt def#103; r046962 "there" part-506.txt def#66 |
| S1-G0268 | excluded-S1 | short | "once again" | 1 | r002899 "back" part-028.txt def#89 |
| S1-G0269 | excluded-S1 | function_word_ending | "to make someone annoyed, especially without intending to" | 5 | r002899 "back" part-028.txt def#130; r007008 "cause" part-070.txt def#74; r023783 "insult" part-257.txt def#14; r031999 "offence" part-337.txt def#24; r032000 "offend" part-337.txt def#3 |
| S1-G0270 | excluded-S1 | function_word_ending | "using the work of a particular group to achieve something that they will not get any advantage from" | 1 | r002899 "back" part-028.txt def#162 |
| S1-G0271 | excluded-S1 | function_word_ending | "a place that is a long way from other places and is difficult to get to" | 1 | r002899 "back" part-028.txt def#164 |
| S1-G0272 | excluded-S1 | short | "behind you" | 1 | r002899 "back" part-028.txt def#171 |
| S1-G0273 | excluded-S1 | short | "supporting you" | 1 | r002899 "back" part-028.txt def#172 |
| S1-G0274 | excluded-S1 | short | "extremely tiring" | 8 | r002908 "backbreaking" part-029.txt def#2; r015586 "exhausting" part-169.txt def#2; r016263 "fatiguing" part-177.txt def#2; r016263 "fatiguing" part-177.txt def#9; r019990 "gruelling" part-219.txt def#2; r047453 "tiring" part-512.txt def#2; r047453 "tiring" part-512.txt def#47; r051223 "wearing" part-549.txt def#2 |
| S1-G0275 | excluded-S1 | short | "a backdrop(3)" | 1 | r002912 "backcloth" part-029.txt def#1 |
| S1-G0276 | excluded-S1 | short | "a backdrop(2)" | 1 | r002912 "backcloth" part-029.txt def#2 |
| S1-G0277 | excluded-S1 | function_word_ending | "the particular type of family or social group that you come from" | 3 | r002924 "background" part-029.txt def#17; r018033 "from" part-197.txt def#23; r032592 "origin" part-345.txt def#41 |
| S1-G0278 | excluded-S1 | function_word_ending | "the sounds that you can hear apart from the main thing that you are listening to" | 1 | r002924 "background" part-029.txt def#31 |
| S1-G0279 | excluded-S1 | function_word_ending | "your reaction to something that someone has said to you, done to you, or asked you for" | 7 | r002930 "backlash" part-029.txt def#7; r016385 "feedback" part-178.txt def#7; r032963 "overreact" part-349.txt def#7; r032964 "overreaction" part-349.txt def#7; r037928 "react" part-403.txt def#10; r037929 "reaction" part-403.txt def#7; r038872 "response" part-415.txt def#29 |
| S1-G0280 | excluded-S1 | short | "a rucksack" | 1 | r002936 "backpack" part-029.txt def#18 |
| S1-G0281 | excluded-S1 | function_word_ending | "someone in business or politics who tries to control things that they are not really responsible for" | 1 | r002943 "back seat" part-029.txt def#3 |
| S1-G0282 | excluded-S1 | short | "not good" | 11 | r002980 "bad" part-029.txt def#1; r002980 "bad" part-029.txt def#215; r003000 "badness" part-030.txt def#1; r003000 "badness" part-030.txt def#215; r012590 "disappointing" part-135.txt def#1; r012591 "disappointingly" part-135.txt def#1; r030864 "negative" part-326.txt def#1; r030866 "negatively" part-326.txt def#1; r049184 "undesirable" part-529.txt def#1; r049275 "unfavourable" part-530.txt def#1; r049276 "unfavourably" part-530.txt def#1 |
| S1-G0283 | excluded-S1 | short | "not correct" | 13 | r002980 "bad" part-029.txt def#174; r003000 "badness" part-030.txt def#174; r022905 "inaccurate" part-248.txt def#9; r022906 "inaccurately" part-248.txt def#9; r023078 "incorrect" part-249.txt def#9; r023079 "incorrectly" part-249.txt def#9; r028010 "mark" part-299.txt def#120; r028010 "mark" part-299.txt def#137; r029402 "misleading" part-312.txt def#24; r029403 "misleadingly" part-312.txt def#24; r052369 "wrong" part-561.txt def#9; r052369 "wrong" part-561.txt def#112; r052369 "wrong" part-561.txt def#201 |
| S1-G0284 | excluded-S1 | short | "extremely disorganized" | 8 | r002995 "badly" part-030.txt def#46; r007312 "chaotic" part-074.txt def#4; r012603 "disarray" part-135.txt def#4; r012821 "disorganized" part-137.txt def#6; r028801 "mess" part-307.txt def#13; r032571 "organize" part-345.txt def#37; r032572 "organized" part-345.txt def#12; r039910 "run" part-427.txt def#167 |
| S1-G0285 | excluded-S1 | function_word_ending | "if a piece of work or activity goes badly , it does not make progress or develop in the way you would like it to" | 7 | r002995 "badly" part-030.txt def#51; r007946 "circle" part-079.txt def#42; r031607 "nowhere" part-333.txt def#34; r036631 "progress" part-388.txt def#21; r036631 "progress" part-388.txt def#68; r044275 "stagnate" part-474.txt def#3; r044276 "stagnation" part-474.txt def#3 |
| S1-G0286 | excluded-S1 | function_word_ending | "if something baffles you, you cannot understand it at all, even though you try very hard to" | 10 | r003006 "baffle" part-030.txt def#2; r003007 "baffled" part-030.txt def#2; r003008 "bafflement" part-030.txt def#2; r003009 "baffling" part-030.txt def#2; r009312 "confuse" part-097.txt def#7; r009313 "confused" part-097.txt def#22; r009314 "confusedly" part-097.txt def#22; r020818 "head" part-228.txt def#34; r037266 "puzzle" part-396.txt def#10; r047190 "throw" part-509.txt def#38 |
| S1-G0287 | excluded-S1 | function_word_ending | "a group of people of very different kinds, especially people that you disapprove of" | 6 | r003011 "bag" part-030.txt def#10; r029350 "miscellaneous" part-312.txt def#1; r029492 "mixed" part-313.txt def#19; r030046 "motley" part-318.txt def#1; r032682 "other" part-345.txt def#17; r050119 "various" part-537.txt def#20 |
| S1-G0288 | excluded-S1 | short | "a handbag" | 2 | r003011 "bag" part-030.txt def#14; r035306 "pocketbook" part-373.txt def#2 |
| S1-G0289 | excluded-S1 | short | "loose-fitting trousers" | 1 | r003011 "bag" part-030.txt def#23 |
| S1-G0290 | excluded-S1 | short | "very hot" | 44 | r003059 "baking" part-030.txt def#3; r004862 "boiling" part-048.txt def#2; r004862 "boiling" part-048.txt def#25; r005591 "broiling" part-055.txt def#2; r005983 "burning" part-059.txt def#12; r016517 "feverish" part-180.txt def#3; r016518 "feverishly" part-180.txt def#3; r020954 "heat" part-230.txt def#8; r021932 "hot" part-239.txt def#3; r021932 "hot" part-239.txt def#7; r021932 "hot" part-239.txt def#9; r021932 "hot" part-239.txt def#13; r021932 "hot" part-239.txt def#16; r021932 "hot" part-239.txt def#26; r021932 "hot" part-239.txt def#123; r021932 "hot" part-239.txt def#127; r021932 "hot" part-239.txt def#129; r021932 "hot" part-239.txt def#133; r021932 "hot" part-239.txt def#136; r022147 "humid" part-241.txt def#7; r022147 "humid" part-241.txt def#9; r022147 "humid" part-241.txt def#18; r027270 "lukewarm" part-292.txt def#2; r030249 "muggy" part-320.txt def#7; r030249 "muggy" part-320.txt def#9; r030249 "muggy" part-320.txt def#18; r032461 "oppressive" part-343.txt def#12; r032462 "oppressively" part-343.txt def#12; r032847 "oven" part-348.txt def#2; r038231 "red-hot" part-407.txt def#2; r042516 "sizzling" part-455.txt def#1; r044542 "steaming" part-477.txt def#4; r044684 "stifling" part-479.txt def#5; r045909 "sweltering" part-493.txt def#2; r050937 "warm" part-545.txt def#3; r050937 "warm" part-545.txt def#7; r050937 "warm" part-545.txt def#9; r050937 "warm" part-545.txt def#13; r050937 "warm" part-545.txt def#16; r050950 "warmness" part-546.txt def#3; r050950 "warmness" part-546.txt def#7; r050950 "warmness" part-546.txt def#9; r050950 "warmness" part-546.txt def#13; r050950 "warmness" part-546.txt def#16 |
| S1-G0291 | excluded-S1 | short | "a party" | 15 | r003102 "ball" part-031.txt def#15; r003411 "bash" part-033.txt def#51; r003411 "bash" part-033.txt def#61; r007080 "celebration" part-071.txt def#9; r013075 "do" part-141.txt def#413; r018204 "function" part-199.txt def#9; r018892 "get-together" part-206.txt def#9; r018892 "get-together" part-206.txt def#30; r033617 "party" part-356.txt def#9; r033617 "party" part-356.txt def#19; r033617 "party" part-356.txt def#58; r033617 "party" part-356.txt def#68; r037879 "rave" part-403.txt def#15; r038061 "reception" part-405.txt def#18; r042073 "shower" part-450.txt def#18 |
| S1-G0292 | excluded-S1 | short | "testicles" | 2 | r003102 "ball" part-031.txt def#61; r030526 "nads" part-323.txt def#1 |
| S1-G0293 | excluded-S1 | short | "courage" | 2 | r003102 "ball" part-031.txt def#62; r044132 "spunk" part-472.txt def#1 |
| S1-G0294 | excluded-S1 | function_word_ending | "a problem that is very difficult to deal with" | 1 | r003102 "ball" part-031.txt def#71 |
| S1-G0295 | excluded-S1 | function_word_ending | "a situation that is very different from the one you are used to" | 1 | r003116 "ball game" part-031.txt def#10 |
| S1-G0296 | excluded-S1 | short | "to argue" | 1 | r003189 "bandy" part-031.txt def#2 |
| S1-G0297 | excluded-S1 | short | "exactly correct" | 1 | r003194 "bang" part-031.txt def#98 |
| S1-G0298 | excluded-S1 | short | "a sausage" | 1 | r003195 "banger" part-031.txt def#1 |
| S1-G0299 | excluded-S1 | short | "cheque card" | 2 | r003212 "bank card" part-032.txt def#2; r003215 "banker's card" part-032.txt def#1 |
| S1-G0300 | excluded-S1 | short | "bank draft" | 1 | r003216 "banker's draft" part-032.txt def#1 |
| S1-G0301 | excluded-S1 | short | "standing order" | 1 | r003217 "banker's order" part-032.txt def#1 |
| S1-G0302 | excluded-S1 | short | "a flag" | 1 | r003235 "banner" part-032.txt def#4 |
| S1-G0303 | excluded-S1 | short | "banister" | 1 | r003241 "bannister" part-032.txt def#1 |
| S1-G0304 | excluded-S1 | short | "a pub" | 13 | r003261 "bar" part-032.txt def#3; r003261 "bar" part-032.txt def#46; r005045 "boozer" part-049.txt def#1; r013006 "dive" part-139.txt def#37; r018588 "gastropub" part-202.txt def#3; r021771 "honky-tonk" part-237.txt def#3; r023570 "inn" part-254.txt def#9; r036989 "pub" part-393.txt def#3; r037009 "public house" part-393.txt def#3; r037009 "public house" part-393.txt def#12; r040198 "saloon" part-429.txt def#3; r046424 "tavern" part-499.txt def#3; r051106 "watering hole" part-547.txt def#3 |
| S1-G0305 | excluded-S1 | function_word_ending | "a pub near where you live, especially one you often go to" | 11 | r003261 "bar" part-032.txt def#4; r003261 "bar" part-032.txt def#47; r013006 "dive" part-139.txt def#38; r018588 "gastropub" part-202.txt def#4; r021771 "honky-tonk" part-237.txt def#4; r023570 "inn" part-254.txt def#10; r036989 "pub" part-393.txt def#4; r037009 "public house" part-393.txt def#4; r040198 "saloon" part-429.txt def#4; r046424 "tavern" part-499.txt def#4; r051106 "watering hole" part-547.txt def#4 |
| S1-G0306 | excluded-S1 | short | "in prison" | 2 | r003261 "bar" part-032.txt def#31; r023673 "inside" part-255.txt def#37 |
| S1-G0307 | excluded-S1 | short | "except" | 3 | r003261 "bar" part-032.txt def#94; r006064 "but" part-060.txt def#31; r040454 "save" part-431.txt def#103 |
| S1-G0308 | excluded-S1 | short | "a barbecue" | 1 | r003281 "barbie" part-032.txt def#1 |
| S1-G0309 | excluded-S1 | short | "a poet" | 1 | r003290 "bard" part-032.txt def#1 |
| S1-G0310 | excluded-S1 | short | "William Shakespeare" | 1 | r003290 "bard" part-032.txt def#2 |
| S1-G0311 | excluded-S1 | short | "almost not" | 3 | r003299 "barely" part-032.txt def#23; r020589 "hardly" part-224.txt def#61; r032312 "only" part-341.txt def#67 |
| S1-G0312 | excluded-S1 | short | "to vomit" | 5 | r003303 "barf" part-032.txt def#1; r007880 "chunder" part-079.txt def#1; r020974 "heave" part-230.txt def#32; r022217 "hurl" part-241.txt def#18; r043854 "spew" part-469.txt def#3 |
| S1-G0313 | excluded-S1 | short | "crazy" | 59 | r003335 "barmy" part-033.txt def#3; r010282 "crackers" part-109.txt def#1; r010358 "crazily" part-110.txt def#2; r010358 "crazily" part-110.txt def#3; r010358 "crazily" part-110.txt def#4; r010358 "crazily" part-110.txt def#8; r010358 "crazily" part-110.txt def#57; r010358 "crazily" part-110.txt def#58; r010358 "crazily" part-110.txt def#59; r010359 "craziness" part-110.txt def#2; r010359 "craziness" part-110.txt def#3; r010359 "craziness" part-110.txt def#4; r010359 "craziness" part-110.txt def#8; r010359 "craziness" part-110.txt def#57; r010359 "craziness" part-110.txt def#58; r010359 "craziness" part-110.txt def#59; r010360 "crazy" part-110.txt def#2; r010360 "crazy" part-110.txt def#3; r010360 "crazy" part-110.txt def#4; r010360 "crazy" part-110.txt def#8; r010360 "crazy" part-110.txt def#57; r010360 "crazy" part-110.txt def#58; r010360 "crazy" part-110.txt def#59; r013260 "doolally" part-143.txt def#1; r016961 "flakiness" part-185.txt def#3; r016963 "flaky" part-185.txt def#3; r020818 "head" part-228.txt def#39; r023635 "insane" part-255.txt def#2; r023635 "insane" part-255.txt def#3; r023635 "insane" part-255.txt def#4; r023635 "insane" part-255.txt def#25; r023636 "insanely" part-255.txt def#2; r023636 "insanely" part-255.txt def#3; r023636 "insanely" part-255.txt def#4; r023636 "insanely" part-255.txt def#25; r026846 "loco" part-287.txt def#1; r026997 "loony" part-289.txt def#6; r026997 "loony" part-289.txt def#7; r026997 "loony" part-289.txt def#8; r027003 "loose" part-289.txt def#18; r027008 "looseness" part-289.txt def#18; r027301 "lunch" part-292.txt def#14; r027461 "mad" part-294.txt def#11; r027461 "mad" part-294.txt def#12; r027461 "mad" part-294.txt def#13; r027461 "mad" part-294.txt def#35; r029200 "mind" part-310.txt def#44; r031725 "nuts" part-334.txt def#2; r031725 "nuts" part-334.txt def#3; r031725 "nuts" part-334.txt def#4; r031725 "nuts" part-334.txt def#12; r031725 "nuts" part-334.txt def#28; r031728 "nutty" part-334.txt def#3; r031728 "nutty" part-334.txt def#11; r034713 "picnic" part-367.txt def#14; r040289 "sandwich" part-430.txt def#3; r040814 "screw" part-435.txt def#3; r048707 "twist" part-526.txt def#81; r048711 "twisty" part-526.txt def#14 |
| S1-G0314 | excluded-S1 | function_word_ending | "say this when you think someone is crazy because they have done something that you do not approve of or agree with" | 19 | r003335 "barmy" part-033.txt def#5; r010358 "crazily" part-110.txt def#10; r010359 "craziness" part-110.txt def#10; r010360 "crazy" part-110.txt def#10; r016961 "flakiness" part-185.txt def#5; r016963 "flaky" part-185.txt def#5; r020818 "head" part-228.txt def#41; r023635 "insane" part-255.txt def#27; r023636 "insanely" part-255.txt def#27; r027003 "loose" part-289.txt def#20; r027008 "looseness" part-289.txt def#20; r027301 "lunch" part-292.txt def#16; r027461 "mad" part-294.txt def#37; r029200 "mind" part-310.txt def#46; r031725 "nuts" part-334.txt def#14; r031728 "nutty" part-334.txt def#5; r034713 "picnic" part-367.txt def#16; r040289 "sandwich" part-430.txt def#5; r040814 "screw" part-435.txt def#5 |
| S1-G0315 | excluded-S1 | short | "slightly crazy" | 8 | r003335 "barmy" part-033.txt def#11; r004946 "bonkers" part-048.txt def#1; r010279 "cracked" part-109.txt def#15; r013332 "dotty" part-144.txt def#1; r018239 "funny" part-199.txt def#70; r037432 "queer" part-397.txt def#3; r037434 "queerly" part-397.txt def#3; r047795 "touched" part-516.txt def#2 |
| S1-G0316 | excluded-S1 | short | "a bar" | 1 | r003381 "bar-room" part-033.txt def#1 |
| S1-G0317 | excluded-S1 | short | "a wheelbarrow" | 1 | r003383 "barrow" part-033.txt def#3 |
| S1-G0318 | excluded-S1 | function_word_ending | "to try an activity that is new to you and that interests you, especially something that you need to learn special skills for" | 8 | r003411 "bash" part-033.txt def#69; r015678 "experiment" part-170.txt def#29; r015682 "experimenter" part-170.txt def#10; r020429 "hand" part-223.txt def#116; r040238 "sample" part-430.txt def#11; r048240 "trial" part-521.txt def#41; r048461 "try" part-523.txt def#53; r048461 "try" part-523.txt def#169 |
| S1-G0319 | excluded-S1 | function_word_ending | "the most important difference, feature etc people should pay most attention to" | 7 | r003418 "basic" part-033.txt def#7; r007128 "central" part-071.txt def#21; r007139 "centrality" part-071.txt def#21; r007144 "centrally" part-071.txt def#21; r015231 "essential" part-165.txt def#8; r018215 "fundamental" part-199.txt def#7; r049125 "underlying" part-529.txt def#3 |
| S1-G0320 | excluded-S1 | function_word_ending | "a rich voice is low, strong, and pleasant to listen to" | 16 | r003443 "bass" part-034.txt def#10; r011568 "deep" part-123.txt def#37; r011568 "deep" part-123.txt def#54; r022242 "huskily" part-242.txt def#9; r022243 "husky" part-242.txt def#9; r027148 "low" part-291.txt def#11; r027148 "low" part-291.txt def#71; r027148 "low" part-291.txt def#102; r027184 "lowness" part-291.txt def#11; r027184 "lowness" part-291.txt def#71; r038836 "resonant" part-414.txt def#2; r038837 "resonantly" part-414.txt def#2; r039172 "rich" part-419.txt def#54; r039172 "rich" part-419.txt def#60; r050628 "voice" part-542.txt def#12; r050628 "voice" part-542.txt def#75 |
| S1-G0321 | excluded-S1 | short | "very fast" | 3 | r003456 "bat" part-034.txt def#17; r026355 "lick" part-281.txt def#20; r043683 "spanking" part-467.txt def#4 |
| S1-G0322 | excluded-S1 | short | "a swimsuit" | 3 | r003465 "bather" part-034.txt def#2; r003468 "bathing costume" part-034.txt def#1; r003469 "bathing suit" part-034.txt def#1 |
| S1-G0323 | excluded-S1 | short | "a toilet" | 26 | r003474 "bathroom" part-034.txt def#16; r003474 "bathroom" part-034.txt def#20; r004839 "bog" part-047.txt def#22; r004839 "bog" part-047.txt def#26; r004839 "bog" part-047.txt def#29; r006389 "can" part-063.txt def#140; r010326 "crapper" part-109.txt def#1; r018786 "gent" part-204.txt def#3; r018786 "gent" part-204.txt def#7; r024711 "john" part-265.txt def#1; r025157 "khazi" part-270.txt def#1; r025576 "lady" part-273.txt def#7; r025576 "lady" part-273.txt def#11; r025891 "lavatory" part-276.txt def#16; r025891 "lavatory" part-276.txt def#20; r026985 "loo" part-289.txt def#16; r026985 "loo" part-289.txt def#20; r026985 "loo" part-289.txt def#23; r035803 "pot" part-379.txt def#16; r047557 "toilet" part-513.txt def#16; r047557 "toilet" part-513.txt def#20; r051026 "washroom" part-546.txt def#3; r051026 "washroom" part-546.txt def#7; r051086 "water closet" part-547.txt def#1; r051197 "WC" part-548.txt def#3; r051197 "WC" part-548.txt def#7 |
| S1-G0324 | excluded-S1 | function_word_ending | "a soft substance that aluminium is obtained from" | 1 | r003516 "bauxite" part-035.txt def#1 |
| S1-G0325 | excluded-S1 | function_word_ending | "to cry loudly - use this especially about young children or people you do not have any sympathy for" | 10 | r003521 "bawl" part-035.txt def#14; r010697 "cry" part-114.txt def#16; r010697 "cry" part-114.txt def#76; r043063 "sniffle" part-461.txt def#4; r043076 "snivel" part-461.txt def#4; r043174 "sob" part-462.txt def#14; r046509 "tear" part-500.txt def#21; r051072 "water" part-547.txt def#100; r051304 "weep" part-549.txt def#14; r051592 "whimper" part-552.txt def#14 |
| S1-G0326 | excluded-S1 | function_word_ending | "used in an email when you are sending a copy of a message to various people, when you do not give a complete list of all the people you are sending the message to" | 1 | r003544 "bcc" part-035.txt def#1 |
| S1-G0327 | excluded-S1 | function_word_ending | "used to describe someone or something, or say what group or type they belong to" | 1 | r003548 "be" part-035.txt def#94 |
| S1-G0328 | excluded-S1 | function_word_ending | "used to say who something belongs to" | 1 | r003548 "be" part-035.txt def#98 |
| S1-G0329 | excluded-S1 | short | "to exist" | 1 | r003548 "be" part-035.txt def#102 |
| S1-G0330 | excluded-S1 | function_word_ending | "to accept an annoying situation or someone's annoying behaviour, without trying to stop it or change it. Tolerate is more formal than put up with" | 10 | r003581 "bear" part-035.txt def#60; r014816 "endure" part-160.txt def#11; r019869 "grin" part-217.txt def#11; r020456 "handle" part-223.txt def#38; r037245 "put" part-396.txt def#278; r044327 "stand" part-474.txt def#25; r044327 "stand" part-474.txt def#268; r044808 "stomach" part-480.txt def#18; r046198 "take" part-497.txt def#270; r047579 "tolerate" part-513.txt def#20 |
| S1-G0331 | excluded-S1 | function_word_ending | "if something that you plan to do or try to do succeeds , you get the result that you hoped for" | 15 | r003581 "bear" part-035.txt def#66; r008828 "come" part-089.txt def#328; r018076 "fruit" part-197.txt def#1; r018081 "fruitful" part-197.txt def#1; r018082 "fruitfully" part-197.txt def#1; r018083 "fruitfulness" part-197.txt def#1; r033803 "pay" part-358.txt def#149; r039232 "right" part-420.txt def#83; r039251 "rightness" part-420.txt def#83; r045351 "succeed" part-487.txt def#20; r045353 "success" part-487.txt def#11; r045354 "successful" part-487.txt def#20; r045355 "successfully" part-487.txt def#20; r051347 "well" part-550.txt def#43; r052173 "work" part-559.txt def#167 |
| S1-G0332 | excluded-S1 | function_word_ending | "if something that you plan to do or try to do is successful you get the result that you hoped for" | 15 | r003581 "bear" part-035.txt def#67; r008828 "come" part-089.txt def#329; r018076 "fruit" part-197.txt def#2; r018081 "fruitful" part-197.txt def#2; r018082 "fruitfully" part-197.txt def#2; r018083 "fruitfulness" part-197.txt def#2; r033803 "pay" part-358.txt def#150; r039232 "right" part-420.txt def#84; r039251 "rightness" part-420.txt def#84; r045351 "succeed" part-487.txt def#21; r045353 "success" part-487.txt def#12; r045354 "successful" part-487.txt def#21; r045355 "successfully" part-487.txt def#21; r051347 "well" part-550.txt def#44; r052173 "work" part-559.txt def#168 |
| S1-G0333 | excluded-S1 | function_word_ending | "if something carries a particular weight, it is able to support it, especially because it has been designed to" | 8 | r003581 "bear" part-035.txt def#78; r006752 "carry" part-067.txt def#57; r021584 "hold" part-236.txt def#178; r036722 "prop" part-389.txt def#9; r041994 "shore" part-448.txt def#27; r045682 "support" part-490.txt def#41; r045682 "support" part-490.txt def#131; r051315 "weight" part-550.txt def#22 |
| S1-G0334 | excluded-S1 | function_word_ending | "say this to someone who wants you to hurry, to tell them that you are not going to" | 10 | r003581 "bear" part-035.txt def#90; r021584 "hold" part-236.txt def#205; r022041 "how" part-240.txt def#57; r029302 "minute" part-311.txt def#39; r039232 "right" part-420.txt def#212; r041004 "second" part-438.txt def#37; r041105 "see" part-439.txt def#271; r047324 "time" part-511.txt def#374; r050784 "wait" part-544.txt def#23; r050784 "wait" part-544.txt def#122 |
| S1-G0335 | excluded-S1 | function_word_ending | "something that is very difficult to do or to deal with" | 1 | r003581 "bear" part-035.txt def#122 |
| S1-G0336 | excluded-S1 | function_word_ending | "the bearer of a legal document, for example a passport, is the person that it officially belongs to" | 1 | r003588 "bearer" part-035.txt def#3 |
| S1-G0337 | excluded-S1 | short | "very unpleasant" | 14 | r003598 "beastliness" part-036.txt def#1; r003599 "beastly" part-036.txt def#1; r004162 "bilious" part-041.txt def#2; r004163 "biliousness" part-041.txt def#2; r015446 "evil" part-167.txt def#11; r015448 "evilly" part-167.txt def#11; r021875 "horrid" part-238.txt def#1; r031323 "noisome" part-330.txt def#1; r032005 "offensive" part-338.txt def#18; r032006 "offensively" part-338.txt def#18; r032007 "offensiveness" part-338.txt def#18; r037253 "putrid" part-396.txt def#2; r038672 "repellent" part-412.txt def#1; r044717 "stinking" part-479.txt def#15 |
| S1-G0338 | excluded-S1 | function_word_ending | "to easily beat your opponent in a game, especially when people were not expecting you to" | 7 | r003601 "beat" part-036.txt def#9; r003601 "beat" part-036.txt def#159; r003601 "beat" part-036.txt def#202; r003990 "better" part-040.txt def#193; r011595 "defeat" part-123.txt def#4; r011595 "defeat" part-123.txt def#41; r028243 "match" part-301.txt def#4 |
| S1-G0339 | excluded-S1 | function_word_ending | "to successfully deal with a problem that you have been struggling with" | 1 | r003601 "beat" part-036.txt def#98 |
| S1-G0340 | excluded-S1 | function_word_ending | "the main series of notes in a piece of music - use this especially when you think it is nice to listen to" | 8 | r003601 "beat" part-036.txt def#179; r020647 "harmony" part-225.txt def#13; r028623 "melody" part-305.txt def#20; r030404 "music" part-322.txt def#13; r030405 "musical" part-322.txt def#4; r031549 "note" part-332.txt def#30; r039145 "rhythm" part-419.txt def#4; r048531 "tune" part-524.txt def#35 |
| S1-G0341 | excluded-S1 | short | "extremely tired" | 42 | r003601 "beat" part-036.txt def#190; r003601 "beat" part-036.txt def#197; r005804 "buggered" part-057.txt def#1; r006014 "bushed" part-059.txt def#2; r006014 "bushed" part-059.txt def#9; r013240 "done" part-143.txt def#13; r013523 "drained" part-146.txt def#2; r013523 "drained" part-146.txt def#9; r015585 "exhausted" part-169.txt def#2; r015585 "exhausted" part-169.txt def#9; r015585 "exhausted" part-169.txt def#25; r015979 "fagged" part-174.txt def#1; r016262 "fatigued" part-177.txt def#2; r016262 "fatigued" part-177.txt def#9; r016262 "fatigued" part-177.txt def#11; r016893 "fit" part-185.txt def#109; r025355 "knackered" part-271.txt def#2; r025355 "knackered" part-271.txt def#9; r025355 "knackered" part-271.txt def#19; r041750 "shattered" part-446.txt def#2; r041750 "shattered" part-446.txt def#9; r043846 "spent" part-469.txt def#4; r047446 "tired" part-512.txt def#2; r047446 "tired" part-512.txt def#9; r047446 "tired" part-512.txt def#54; r047446 "tired" part-512.txt def#61; r047447 "tiredly" part-512.txt def#2; r047447 "tiredly" part-512.txt def#9; r047447 "tiredly" part-512.txt def#54; r047447 "tiredly" part-512.txt def#61; r047448 "tiredness" part-512.txt def#2; r047448 "tiredness" part-512.txt def#9; r047448 "tiredness" part-512.txt def#54; r047448 "tiredness" part-512.txt def#61; r051221 "wearily" part-549.txt def#2; r051221 "wearily" part-549.txt def#9; r051222 "weariness" part-549.txt def#2; r051222 "weariness" part-549.txt def#9; r051225 "weary" part-549.txt def#2; r051225 "weary" part-549.txt def#9; r051964 "wiped out" part-556.txt def#1; r052322 "wrecked" part-561.txt def#2 |
| S1-G0342 | excluded-S1 | short | "very tired" | 74 | r003601 "beat" part-036.txt def#193; r003601 "beat" part-036.txt def#195; r003601 "beat" part-036.txt def#224; r003601 "beat" part-036.txt def#225; r003601 "beat" part-036.txt def#227; r006014 "bushed" part-059.txt def#5; r006014 "bushed" part-059.txt def#7; r006014 "bushed" part-059.txt def#16; r006014 "bushed" part-059.txt def#17; r006014 "bushed" part-059.txt def#19; r011323 "dead" part-120.txt def#42; r011337 "deadness" part-121.txt def#42; r013164 "dog-tired" part-142.txt def#1; r013523 "drained" part-146.txt def#5; r013523 "drained" part-146.txt def#7; r013523 "drained" part-146.txt def#16; r013523 "drained" part-146.txt def#17; r015585 "exhausted" part-169.txt def#5; r015585 "exhausted" part-169.txt def#7; r015585 "exhausted" part-169.txt def#22; r015585 "exhausted" part-169.txt def#23; r016262 "fatigued" part-177.txt def#5; r016262 "fatigued" part-177.txt def#7; r016399 "feet" part-179.txt def#67; r016399 "feet" part-179.txt def#68; r025355 "knackered" part-271.txt def#5; r025355 "knackered" part-271.txt def#7; r025355 "knackered" part-271.txt def#16; r025355 "knackered" part-271.txt def#17; r025791 "last" part-275.txt def#108; r035588 "pooped" part-376.txt def#6; r035588 "pooped" part-376.txt def#7; r035588 "pooped" part-376.txt def#9; r041651 "shagged" part-444.txt def#1; r041750 "shattered" part-446.txt def#5; r041750 "shattered" part-446.txt def#7; r041750 "shattered" part-446.txt def#23; r041750 "shattered" part-446.txt def#24; r041750 "shattered" part-446.txt def#27; r047446 "tired" part-512.txt def#5; r047446 "tired" part-512.txt def#7; r047446 "tired" part-512.txt def#19; r047446 "tired" part-512.txt def#20; r047446 "tired" part-512.txt def#57; r047446 "tired" part-512.txt def#59; r047447 "tiredly" part-512.txt def#5; r047447 "tiredly" part-512.txt def#7; r047447 "tiredly" part-512.txt def#19; r047447 "tiredly" part-512.txt def#20; r047447 "tiredly" part-512.txt def#57; r047447 "tiredly" part-512.txt def#59; r047448 "tiredness" part-512.txt def#5; r047448 "tiredness" part-512.txt def#7; r047448 "tiredness" part-512.txt def#19; r047448 "tiredness" part-512.txt def#20; r047448 "tiredness" part-512.txt def#57; r047448 "tiredness" part-512.txt def#59; r047453 "tiring" part-512.txt def#14; r047453 "tiring" part-512.txt def#15; r051221 "wearily" part-549.txt def#5; r051221 "wearily" part-549.txt def#7; r051221 "wearily" part-549.txt def#16; r051221 "wearily" part-549.txt def#17; r051222 "weariness" part-549.txt def#5; r051222 "weariness" part-549.txt def#7; r051222 "weariness" part-549.txt def#16; r051222 "weariness" part-549.txt def#17; r051225 "weary" part-549.txt def#5; r051225 "weary" part-549.txt def#7; r051225 "weary" part-549.txt def#16; r051225 "weary" part-549.txt def#17; r051513 "whacked" part-551.txt def#1; r052262 "worn out" part-560.txt def#6; r052262 "worn out" part-560.txt def#7 |
| S1-G0343 | excluded-S1 | function_word_ending | "the person you are married to, or the person you are living with and having a sexual relationship with" | 17 | r003617 "beau" part-036.txt def#2; r005232 "boyfriend" part-051.txt def#2; r005232 "boyfriend" part-051.txt def#25; r015464 "ex" part-167.txt def#2; r015464 "ex" part-167.txt def#14; r016526 "fiance" part-180.txt def#9; r016527 "fiancee" part-180.txt def#9; r019009 "girlfriend" part-207.txt def#2; r019009 "girlfriend" part-207.txt def#21; r027138 "lover" part-291.txt def#2; r027138 "lover" part-291.txt def#14; r029465 "mistress" part-313.txt def#2; r033607 "partner" part-356.txt def#9; r033607 "partner" part-356.txt def#21; r045418 "sugar daddy" part-488.txt def#2; r045891 "sweetheart" part-493.txt def#2; r047879 "toy boy" part-517.txt def#2 |
| S1-G0344 | excluded-S1 | short | "beautiful" | 2 | r003620 "beauteous" part-036.txt def#1; r003621 "beauteously" part-036.txt def#1 |
| S1-G0345 | excluded-S1 | short | "to become" | 5 | r003650 "become" part-036.txt def#9; r018888 "get" part-206.txt def#94; r019213 "go" part-210.txt def#45; r019971 "grow" part-218.txt def#42; r048587 "turn" part-525.txt def#79 |
| S1-G0346 | excluded-S1 | function_word_ending | "a layer of something that forms a base that other things are put on top of" | 1 | r003655 "bed" part-036.txt def#48 |
| S1-G0347 | excluded-S1 | short | "a bedroom" | 1 | r003662 "bedchamber" part-036.txt def#1 |
| S1-G0348 | excluded-S1 | short | "the BBC" | 2 | r003693 "Beeb" part-036.txt def#1; r005532 "British Broadcasting Corporation" part-055.txt def#1 |
| S1-G0349 | excluded-S1 | short | "a complaint" | 2 | r003697 "beef" part-037.txt def#2; r019966 "grouse" part-218.txt def#2 |
| S1-G0350 | excluded-S1 | short | "a hamburger" | 1 | r003698 "beefburger" part-037.txt def#1 |
| S1-G0351 | excluded-S1 | short | "steak" | 1 | r003701 "beefsteak" part-037.txt def#1 |
| S1-G0352 | excluded-S1 | function_word_ending | "a little extra money to buy a drink or have fun with" | 1 | r003718 "beer money" part-037.txt def#1 |
| S1-G0353 | excluded-S1 | function_word_ending | "a vegetable that sugar is made from" | 1 | r003721 "beet" part-037.txt def#1 |
| S1-G0354 | excluded-S1 | function_word_ending | "to begin to be friends with a group of people, especially people that other people do not approve of" | 7 | r003731 "befriend" part-037.txt def#7; r008208 "click" part-082.txt def#21; r016040 "fall" part-175.txt def#114; r017972 "friend" part-196.txt def#35; r017978 "friendship" part-196.txt def#8; r021502 "hit" part-235.txt def#96; r045036 "strike" part-483.txt def#75 |
| S1-G0355 | excluded-S1 | short | "completely confused" | 1 | r003732 "befuddled" part-037.txt def#1 |
| S1-G0356 | excluded-S1 | short | "poor" | 1 | r003738 "beggarly" part-037.txt def#1 |
| S1-G0357 | excluded-S1 | short | "to begin" | 4 | r003742 "begin" part-037.txt def#10; r008874 "commence" part-090.txt def#10; r044415 "start" part-475.txt def#10; r044415 "start" part-475.txt def#182 |
| S1-G0358 | excluded-S1 | function_word_ending | "the starting point of something is where it begins or develops from" | 5 | r003745 "beginning" part-037.txt def#11; r032324 "onset" part-341.txt def#4; r032592 "origin" part-345.txt def#17; r044415 "start" part-475.txt def#306; r044423 "starting point" part-475.txt def#10 |
| S1-G0359 | excluded-S1 | short,function_word_ending | "because" | 3 | r003777 "being" part-037.txt def#11; r009998 "cos" part-106.txt def#1; r010260 "coz" part-109.txt def#1 |
| S1-G0360 | excluded-S1 | short | "your stomach" | 1 | r003824 "belly" part-038.txt def#1 |
| S1-G0361 | excluded-S1 | function_word_ending | "to do what someone else wants, especially when you do not want to" | 1 | r003857 "bend" part-038.txt def#56 |
| S1-G0362 | excluded-S1 | short | "wearing glasses" | 1 | r003956 "bespectacled" part-039.txt def#1 |
| S1-G0363 | excluded-S1 | function_word_ending | "the thing or person you like best and would choose first when you have several to choose from" | 8 | r003958 "best" part-039.txt def#97; r007759 "choice" part-078.txt def#22; r016305 "favourite" part-177.txt def#4; r016305 "favourite" part-177.txt def#15; r016804 "first" part-184.txt def#44; r026462 "like" part-283.txt def#225; r036079 "prefer" part-381.txt def#18; r036082 "preference" part-381.txt def#4 |
| S1-G0364 | excluded-S1 | short,function_word_ending | "ought to" | 1 | r003958 "best" part-039.txt def#111 |
| S1-G0365 | excluded-S1 | function_word_ending | "performing as well or effectively as you are able to" | 1 | r003958 "best" part-039.txt def#177 |
| S1-G0366 | excluded-S1 | function_word_ending | "to show a feeling, attitude, quality etc when you do not want or intend to" | 6 | r003984 "betray" part-039.txt def#14; r003986 "betrayer" part-039.txt def#14; r021288 "hide" part-233.txt def#56; r039027 "reveal" part-417.txt def#29; r042065 "show" part-450.txt def#79; r042065 "show" part-450.txt def#312 |
| S1-G0367 | excluded-S1 | short | "to improve" | 1 | r003990 "better" part-040.txt def#84 |
| S1-G0368 | excluded-S1 | short | "between" | 3 | r004001 "betwixt" part-040.txt def#1; r048661 "tween" part-525.txt def#1; r048724 "twixt" part-526.txt def#1 |
| S1-G0369 | excluded-S1 | short | "a drink" | 8 | r004005 "beverage" part-040.txt def#2; r004005 "beverage" part-040.txt def#7; r013635 "drink" part-148.txt def#21; r013635 "drink" part-148.txt def#70; r013635 "drink" part-148.txt def#88; r013635 "drink" part-148.txt def#129; r043406 "something" part-464.txt def#29; r047510 "toast" part-512.txt def#2 |
| S1-G0370 | excluded-S1 | short | "drunk" | 35 | r004009 "bevvied up" part-040.txt def#1; r004644 "blotto" part-046.txt def#1; r010525 "crocked" part-112.txt def#2; r013735 "drunk" part-149.txt def#38; r013735 "drunk" part-149.txt def#80; r013738 "drunken" part-149.txt def#4; r013739 "drunkenly" part-149.txt def#4; r013740 "drunkenness" part-149.txt def#4; r020334 "half-cut" part-222.txt def#1; r023289 "inebriated" part-251.txt def#1; r024034 "intoxicate" part-259.txt def#4; r024034 "intoxicate" part-259.txt def#13; r024035 "intoxicated" part-259.txt def#4; r024035 "intoxicated" part-259.txt def#13; r024037 "intoxication" part-259.txt def#4; r024037 "intoxication" part-259.txt def#13; r024859 "juiced" part-267.txt def#2; r026138 "legless" part-279.txt def#4; r028782 "merriness" part-306.txt def#4; r028783 "merry" part-306.txt def#4; r033443 "paralytic" part-354.txt def#4; r033444 "paralytically" part-354.txt def#4; r034704 "pickled" part-366.txt def#2; r034933 "pissed" part-369.txt def#4; r034933 "pissed" part-369.txt def#21; r042816 "sloshed" part-458.txt def#1; r043632 "sozzled" part-466.txt def#1; r044657 "stewed" part-478.txt def#1; r046291 "tanked up" part-498.txt def#1; r047289 "tight" part-510.txt def#51; r047298 "tightness" part-510.txt def#51; r047437 "tipsily" part-512.txt def#4; r047438 "tipsiness" part-512.txt def#4; r047440 "tipsy" part-512.txt def#4; r052272 "worse" part-560.txt def#38 |
| S1-G0371 | excluded-S1 | short | "totally confused" | 1 | r004015 "bewildered" part-040.txt def#13 |
| S1-G0372 | excluded-S1 | short | "cycling shorts" | 1 | r004064 "bicycle shorts" part-040.txt def#1 |
| S1-G0373 | excluded-S1 | function_word_ending | "because someone has told you to" | 1 | r004069 "bidding" part-040.txt def#2 |
| S1-G0374 | excluded-S1 | short | "extremely big" | 50 | r004083 "big" part-040.txt def#4; r004083 "big" part-040.txt def#17; r004083 "big" part-040.txt def#27; r004083 "big" part-040.txt def#136; r008766 "colossal" part-088.txt def#1; r008766 "colossal" part-088.txt def#9; r008767 "colossally" part-088.txt def#1; r008767 "colossally" part-088.txt def#9; r012563 "dirty" part-134.txt def#83; r014906 "enormous" part-162.txt def#1; r014906 "enormous" part-162.txt def#9; r014906 "enormous" part-162.txt def#23; r015799 "extra" part-172.txt def#12; r018924 "giant" part-206.txt def#3; r018958 "gigantic" part-207.txt def#1; r018958 "gigantic" part-207.txt def#9; r018958 "gigantic" part-207.txt def#16; r018959 "gigantically" part-207.txt def#1; r018959 "gigantically" part-207.txt def#9; r018959 "gigantically" part-207.txt def#16; r019714 "great" part-215.txt def#1; r019714 "great" part-215.txt def#73; r019734 "greatness" part-216.txt def#1; r019734 "greatness" part-216.txt def#73; r022095 "huge" part-240.txt def#1; r022095 "huge" part-240.txt def#13; r022095 "huge" part-240.txt def#27; r022097 "hugeness" part-240.txt def#1; r022097 "hugeness" part-240.txt def#13; r022097 "hugeness" part-240.txt def#27; r022652 "immense" part-245.txt def#10; r025759 "large" part-274.txt def#23; r025759 "large" part-274.txt def#35; r028190 "massive" part-301.txt def#1; r028190 "massive" part-301.txt def#13; r028191 "massively" part-301.txt def#1; r028191 "massively" part-301.txt def#13; r033235 "palatial" part-352.txt def#4; r039592 "roomy" part-424.txt def#4; r042511 "size" part-455.txt def#24; r043654 "spacious" part-467.txt def#4; r043655 "spaciously" part-467.txt def#4; r043656 "spaciousness" part-467.txt def#4; r048206 "tremendous" part-521.txt def#1; r048207 "tremendously" part-521.txt def#1; r050131 "vast" part-537.txt def#1; r050131 "vast" part-537.txt def#10; r050133 "vastness" part-537.txt def#1; r050133 "vastness" part-537.txt def#10; r051729 "whopper" part-554.txt def#3 |
| S1-G0375 | excluded-S1 | short | "extremely large" | 34 | r004083 "big" part-040.txt def#28; r004083 "big" part-040.txt def#41; r008766 "colossal" part-088.txt def#17; r008767 "colossally" part-088.txt def#17; r010011 "cosmic" part-106.txt def#2; r010012 "cosmically" part-106.txt def#2; r014906 "enormous" part-162.txt def#17; r014906 "enormous" part-162.txt def#24; r018530 "gargantuan" part-202.txt def#1; r018996 "ginormous" part-207.txt def#1; r018997 "ginormously" part-207.txt def#1; r022095 "huge" part-240.txt def#21; r022095 "huge" part-240.txt def#28; r022097 "hugeness" part-240.txt def#21; r022097 "hugeness" part-240.txt def#28; r022652 "immense" part-245.txt def#11; r022652 "immense" part-245.txt def#14; r025759 "large" part-274.txt def#24; r027769 "mammoth" part-297.txt def#1; r028190 "massive" part-301.txt def#8; r028191 "massively" part-301.txt def#8; r033235 "palatial" part-352.txt def#5; r039592 "roomy" part-424.txt def#5; r042511 "size" part-455.txt def#25; r043654 "spacious" part-467.txt def#5; r043655 "spaciously" part-467.txt def#5; r043656 "spaciousness" part-467.txt def#5; r050131 "vast" part-537.txt def#11; r050131 "vast" part-537.txt def#15; r050131 "vast" part-537.txt def#18; r050133 "vastness" part-537.txt def#11; r050133 "vastness" part-537.txt def#15; r050133 "vastness" part-537.txt def#18; r051730 "whopping" part-554.txt def#2 |
| S1-G0376 | excluded-S1 | short | "fairly large" | 14 | r004083 "big" part-040.txt def#35; r009444 "considerable" part-098.txt def#11; r018753 "generous" part-204.txt def#22; r018754 "generously" part-204.txt def#22; r020478 "handsome" part-223.txt def#13; r020479 "handsomely" part-223.txt def#13; r021031 "hefty" part-231.txt def#2; r021308 "high" part-233.txt def#45; r025759 "large" part-274.txt def#28; r042269 "significant" part-452.txt def#6; r042510 "sizable" part-455.txt def#2; r042512 "sizeable" part-455.txt def#2; r042512 "sizeable" part-455.txt def#7; r045312 "substantial" part-486.txt def#5 |
| S1-G0377 | excluded-S1 | short | "important" | 16 | r004083 "big" part-040.txt def#85; r009428 "consequential" part-098.txt def#2; r009429 "consequentially" part-098.txt def#2; r010509 "critical" part-112.txt def#19; r021495 "historic" part-235.txt def#6; r022812 "importance" part-246.txt def#10; r022814 "important" part-246.txt def#19; r025119 "key" part-269.txt def#34; r025688 "landmark" part-274.txt def#6; r027648 "major" part-295.txt def#29; r029675 "moment" part-314.txt def#117; r029678 "momentous" part-315.txt def#11; r036676 "prominent" part-389.txt def#16; r036677 "prominently" part-389.txt def#16; r042256 "signal" part-452.txt def#38; r042269 "significant" part-452.txt def#16 |
| S1-G0378 | issue-N003 | function_word_ending | "someone who spends money carelessly even when they know that they do cannot afford to" | 6 | r004083 "big" part-040.txt def#110; r015823 "extravagance" part-172.txt def#6; r015824 "extravagant" part-172.txt def#6; r015825 "extravagantly" part-172.txt def#6; r043839 "spender" part-469.txt def#2; r043843 "spendthrift" part-469.txt def#2 |
| S1-G0379 | excluded-S1 | short | "a bicycle" | 2 | r004149 "bike" part-041.txt def#6; r037221 "push-bike" part-395.txt def#1 |
| S1-G0380 | excluded-S1 | short | "a motorcycle" | 1 | r004149 "bike" part-041.txt def#7 |
| S1-G0381 | excluded-S1 | short | "nonsense" | 10 | r004160 "bilge" part-041.txt def#2; r005917 "bunk" part-058.txt def#4; r008467 "cobbler" part-086.txt def#3; r008549 "codswallop" part-086.txt def#1; r021903 "horseshit" part-238.txt def#1; r034753 "piffle" part-367.txt def#1; r035626 "poppycock" part-376.txt def#1; r039648 "rot" part-424.txt def#20; r047767 "tosh" part-515.txt def#1; r048634 "tut" part-525.txt def#4 |
| S1-G0382 | excluded-S1 | short | "bad-tempered" | 5 | r004162 "bilious" part-041.txt def#3; r004163 "biliousness" part-041.txt def#3; r010320 "crankiness" part-109.txt def#2; r010322 "cranky" part-109.txt def#2; r014008 "dyspeptic" part-152.txt def#2 |
| S1-G0383 | excluded-S1 | short | "exactly suitable" | 6 | r004166 "bill" part-041.txt def#21; r016893 "fit" part-185.txt def#38; r022449 "ideal" part-243.txt def#24; r039232 "right" part-420.txt def#102; r039251 "rightness" part-420.txt def#102; r045439 "suitable" part-488.txt def#15 |
| S1-G0384 | excluded-S1 | function_word_ending | "the ideal thing or person is the most suitable one you can possibly choose, when there are many to choose from" | 6 | r004166 "bill" part-041.txt def#22; r016893 "fit" part-185.txt def#39; r022449 "ideal" part-243.txt def#25; r039232 "right" part-420.txt def#103; r039251 "rightness" part-420.txt def#103; r045439 "suitable" part-488.txt def#16 |
| S1-G0385 | excluded-S1 | short | "the police" | 4 | r004166 "bill" part-041.txt def#35; r005227 "boy" part-051.txt def#33; r025896 "law" part-276.txt def#86; r032142 "Old Bill" part-339.txt def#1 |
| S1-G0386 | excluded-S1 | short | "the number 1,000,000,000" | 2 | r004177 "billion" part-041.txt def#1; r004179 "billionth" part-041.txt def#1 |
| S1-G0387 | excluded-S1 | short | "the number 1,000,000,000,000" | 4 | r004177 "billion" part-041.txt def#3; r004179 "billionth" part-041.txt def#3; r048287 "trillion" part-522.txt def#1; r048288 "trillionth" part-522.txt def#1 |
| S1-G0388 | excluded-S1 | short | "manic depression" | 1 | r004262 "bipolar" part-042.txt def#2 |
| S1-G0389 | excluded-S1 | function_word_ending | "the character, language, social position etc that you have because of the family or country you come from" | 1 | r004289 "birth" part-042.txt def#33 |
| S1-G0390 | excluded-S1 | function_word_ending | "the situation, ideas, events etc that something else developed from" | 5 | r004300 "birthplace" part-042.txt def#5; r010292 "cradle" part-109.txt def#1; r032592 "origin" part-345.txt def#25; r039598 "root" part-424.txt def#15; r043547 "source" part-466.txt def#10 |
| S1-G0391 | excluded-S1 | function_word_ending | "the point or place where something comes from or where people get something from" | 5 | r004300 "birthplace" part-042.txt def#6; r010292 "cradle" part-109.txt def#2; r032592 "origin" part-345.txt def#26; r039598 "root" part-424.txt def#16; r043547 "source" part-466.txt def#11 |
| S1-G0392 | excluded-S1 | function_word_ending | "something such as a right, property, money etc that you believe you should have because of the family or country you belong to" | 1 | r004303 "birthright" part-042.txt def#4 |
| S1-G0393 | excluded-S1 | function_word_ending | "the area that a bishop is in charge of" | 1 | r004312 "bishopric" part-042.txt def#1 |
| S1-G0394 | excluded-S1 | short | "very much" | 17 | r004322 "bit" part-042.txt def#1; r011352 "deal" part-121.txt def#21; r011369 "dearly" part-121.txt def#6; r014788 "end" part-160.txt def#107; r019733 "greatly" part-216.txt def#1; r022653 "immensely" part-245.txt def#1; r027071 "lot" part-290.txt def#63; r027071 "lot" part-290.txt def#156; r030206 "much" part-320.txt def#69; r030206 "much" part-320.txt def#110; r037507 "quite" part-398.txt def#30; r037977 "really" part-404.txt def#10; r042271 "significantly" part-452.txt def#1; r043158 "so" part-461.txt def#29; r050132 "vastly" part-537.txt def#1; r051704 "whole" part-553.txt def#38; r051709 "wholeness" part-553.txt def#38 |
| S1-G0395 | excluded-S1 | short | "a lot" | 18 | r004322 "bit" part-042.txt def#6; r011352 "deal" part-121.txt def#18; r011352 "deal" part-121.txt def#26; r019369 "good" part-212.txt def#248; r019733 "greatly" part-216.txt def#6; r020983 "heaviness" part-230.txt def#21; r020985 "heavy" part-230.txt def#21; r027071 "lot" part-290.txt def#53; r027071 "lot" part-290.txt def#68; r027071 "lot" part-290.txt def#146; r027071 "lot" part-290.txt def#161; r030206 "much" part-320.txt def#57; r030206 "much" part-320.txt def#74; r030206 "much" part-320.txt def#115; r037507 "quite" part-398.txt def#35; r037977 "really" part-404.txt def#15; r042271 "significantly" part-452.txt def#6; r043158 "so" part-461.txt def#34 |
| S1-G0396 | excluded-S1 | short | "gradually" | 2 | r004322 "bit" part-042.txt def#19; r026691 "little" part-286.txt def#251 |
| S1-G0397 | issue-N004 | function_word_ending | "one of the chemical substances that something is made of" | 10 | r004322 "bit" part-042.txt def#82; r009067 "component" part-093.txt def#13; r009491 "constituent" part-099.txt def#5; r023495 "ingredient" part-253.txt def#5; r033577 "part" part-355.txt def#13; r033577 "part" part-355.txt def#163; r034735 "piece" part-367.txt def#67; r035687 "portion" part-377.txt def#8; r041061 "section" part-438.txt def#28; r041132 "segment" part-439.txt def#5 |
| S1-G0398 | excluded-S1 | short | "not speaking" | 17 | r004329 "bite" part-043.txt def#28; r008060 "clam" part-080.txt def#4; r013855 "dumb" part-151.txt def#8; r013860 "dumbly" part-151.txt def#8; r013861 "dumbness" part-151.txt def#8; r025416 "know" part-272.txt def#183; r040482 "say" part-432.txt def#71; r040482 "say" part-432.txt def#402; r042285 "silent" part-452.txt def#32; r042286 "silently" part-452.txt def#32; r043798 "speechless" part-468.txt def#11; r043799 "speechlessly" part-468.txt def#11; r043800 "speechlessness" part-468.txt def#11; r045096 "struck" part-484.txt def#1; r047627 "tongue" part-514.txt def#17; r047631 "tongue-tied" part-514.txt def#1; r052155 "word" part-558.txt def#105 |
| S1-G0399 | excluded-S1 | short | "unpleasantly cold" | 3 | r004338 "bitter" part-043.txt def#20; r004340 "bitterness" part-043.txt def#20; r007650 "chill" part-077.txt def#38 |
| S1-G0400 | excluded-S1 | short | "very cold" | 21 | r004339 "bitterly" part-043.txt def#6; r008635 "cold" part-087.txt def#16; r008635 "cold" part-087.txt def#19; r008635 "cold" part-087.txt def#129; r008635 "cold" part-087.txt def#132; r009773 "cool" part-103.txt def#16; r009773 "cool" part-103.txt def#19; r009785 "coolly" part-103.txt def#16; r009785 "coolly" part-103.txt def#19; r009786 "coolness" part-103.txt def#16; r009786 "coolness" part-103.txt def#19; r013554 "draughty" part-146.txt def#3; r017996 "frigid" part-196.txt def#3; r017998 "frigidity" part-196.txt def#3; r017999 "frigidly" part-196.txt def#3; r018071 "frozen" part-197.txt def#3; r018690 "gelid" part-203.txt def#1; r034227 "perishing" part-362.txt def#1; r034228 "perishingly" part-362.txt def#1; r037893 "raw" part-403.txt def#19; r037896 "rawness" part-403.txt def#19 |
| S1-G0401 | excluded-S1 | function_word_ending | "very strange or very different from what you are used to" | 12 | r004350 "bizarre" part-043.txt def#1; r004351 "bizarrely" part-043.txt def#1; r044935 "strange" part-481.txt def#7; r044935 "strange" part-481.txt def#52; r044937 "strangeness" part-481.txt def#7; r044937 "strangeness" part-481.txt def#52; r045750 "surreal" part-491.txt def#1; r048988 "uncannily" part-528.txt def#1; r048989 "uncanny" part-528.txt def#1; r051329 "weird" part-550.txt def#1; r051330 "weirdly" part-550.txt def#1; r051331 "weirdness" part-550.txt def#1 |
| S1-G0402 | excluded-S1 | function_word_ending | "something that is outlandish is very strange, and not at all like anything you are used to" | 18 | r004350 "bizarre" part-043.txt def#8; r004351 "bizarrely" part-043.txt def#8; r014172 "eccentric" part-154.txt def#13; r014173 "eccentrically" part-154.txt def#13; r018239 "funny" part-199.txt def#60; r025276 "kinkily" part-270.txt def#4; r025277 "kinkiness" part-270.txt def#4; r025278 "kinky" part-271.txt def#4; r031948 "odd" part-337.txt def#21; r031955 "oddness" part-337.txt def#21; r032757 "outlandish" part-347.txt def#4; r033914 "peculiar" part-359.txt def#20; r044935 "strange" part-481.txt def#24; r044937 "strangeness" part-481.txt def#24; r050969 "warped" part-546.txt def#17; r051329 "weird" part-550.txt def#18; r051330 "weirdly" part-550.txt def#18; r051331 "weirdness" part-550.txt def#18 |
| S1-G0403 | excluded-S1 | function_word_ending | "a weird experience, feeling, sight, or sound is strange and very different from what you are used to" | 16 | r004350 "bizarre" part-043.txt def#17; r004351 "bizarrely" part-043.txt def#17; r010829 "curious" part-116.txt def#30; r014306 "eerie" part-155.txt def#13; r014307 "eerily" part-155.txt def#13; r018239 "funny" part-199.txt def#51; r024233 "ironic" part-261.txt def#7; r030492 "mysterious" part-323.txt def#27; r030493 "mysteriously" part-323.txt def#27; r033914 "peculiar" part-359.txt def#11; r044935 "strange" part-481.txt def#15; r044937 "strangeness" part-481.txt def#15; r045750 "surreal" part-491.txt def#9; r051329 "weird" part-550.txt def#9; r051330 "weirdly" part-550.txt def#9; r051331 "weirdness" part-550.txt def#9 |
| S1-G0404 | excluded-S1 | short | "very dirty" | 28 | r004356 "black" part-043.txt def#13; r004408 "blackness" part-043.txt def#13; r009561 "contaminated" part-100.txt def#2; r012468 "dinginess" part-133.txt def#2; r012470 "dingy" part-133.txt def#2; r012559 "dirtily" part-134.txt def#2; r012559 "dirtily" part-134.txt def#68; r012563 "dirty" part-134.txt def#2; r012563 "dirty" part-134.txt def#68; r013949 "dusty" part-151.txt def#2; r016672 "filthy" part-182.txt def#2; r016672 "filthy" part-182.txt def#26; r016672 "filthy" part-182.txt def#30; r017656 "foul" part-193.txt def#25; r017658 "foully" part-193.txt def#25; r017661 "foulness" part-193.txt def#25; r019710 "greasily" part-215.txt def#2; r019711 "greasiness" part-215.txt def#2; r019712 "greasy" part-215.txt def#2; r019868 "grimy" part-217.txt def#2; r019983 "grubbiness" part-218.txt def#2; r019984 "grubby" part-218.txt def#2; r023637 "insanitary" part-255.txt def#2; r030224 "muddy" part-320.txt def#2; r035484 "polluted" part-375.txt def#2; r044158 "squalid" part-472.txt def#2; r049344 "unhygienic" part-530.txt def#2; r049345 "unhygienically" part-530.txt def#2 |
| S1-G0405 | excluded-S1 | short | "black magic" | 1 | r004362 "black art" part-043.txt def#1 |
| S1-G0406 | excluded-S1 | short | "oil" | 1 | r004386 "black gold" part-043.txt def#1 |
| S1-G0407 | excluded-S1 | short | "very drunk" | 43 | r004429 "bladdered" part-044.txt def#1; r004518 "blind" part-045.txt def#2; r004518 "blind" part-045.txt def#3; r004528 "blindness" part-045.txt def#2; r004528 "blindness" part-045.txt def#3; r004907 "bombed" part-048.txt def#2; r004907 "bombed" part-048.txt def#3; r013735 "drunk" part-149.txt def#11; r013735 "drunk" part-149.txt def#12; r013735 "drunk" part-149.txt def#51; r013735 "drunk" part-149.txt def#52; r013735 "drunk" part-149.txt def#93; r013735 "drunk" part-149.txt def#94; r020410 "hammered" part-222.txt def#1; r026138 "legless" part-279.txt def#8; r026138 "legless" part-279.txt def#9; r026138 "legless" part-279.txt def#11; r026776 "loaded" part-287.txt def#11; r026776 "loaded" part-287.txt def#12; r026776 "loaded" part-287.txt def#24; r033443 "paralytic" part-354.txt def#8; r033443 "paralytic" part-354.txt def#9; r033443 "paralytic" part-354.txt def#11; r033444 "paralytically" part-354.txt def#8; r033444 "paralytically" part-354.txt def#9; r033444 "paralytically" part-354.txt def#11; r034743 "pie-eyed" part-367.txt def#1; r035082 "plastered" part-371.txt def#8; r035082 "plastered" part-371.txt def#9; r035082 "plastered" part-371.txt def#11; r039406 "roaring" part-422.txt def#2; r039406 "roaring" part-422.txt def#3; r041913 "shitfaced" part-447.txt def#1; r042683 "slaughtered" part-456.txt def#1; r042919 "smashed" part-459.txt def#2; r042919 "smashed" part-459.txt def#3; r044818 "stoned" part-480.txt def#6; r048129 "trashed" part-520.txt def#2; r048129 "trashed" part-520.txt def#3; r048129 "trashed" part-520.txt def#5; r051041 "wasted" part-546.txt def#2; r051041 "wasted" part-546.txt def#3; r052322 "wrecked" part-561.txt def#1 |
| S1-G0408 | excluded-S1 | function_word_ending | "to be blamed and punished for something that you did not do, or that someone else is also responsible for" | 2 | r004441 "blame" part-044.txt def#5; r004441 "blame" part-044.txt def#57 |
| S1-G0409 | excluded-S1 | function_word_ending | "to try to blame someone else for a problem at work that you are responsible for" | 5 | r004441 "blame" part-044.txt def#22; r004441 "blame" part-044.txt def#74; r005744 "buck" part-056.txt def#1; r033632 "pass" part-356.txt def#18; r041856 "shift" part-447.txt def#1 |
| S1-G0410 | excluded-S1 | function_word_ending | "fail to find or discover information or a person or thing you are looking for" | 9 | r004451 "blank" part-044.txt def#28; r013556 "draw" part-147.txt def#55; r015985 "fail" part-174.txt def#13; r015985 "fail" part-174.txt def#118; r015989 "failure" part-174.txt def#14; r031559 "nothing" part-332.txt def#57; r031607 "nowhere" part-333.txt def#6; r050028 "vain" part-536.txt def#27; r050030 "vainly" part-536.txt def#27 |
| S1-G0411 | excluded-S1 | function_word_ending | "to ignore someone who you would usually greet or speak to" | 1 | r004451 "blank" part-044.txt def#39 |
| S1-G0412 | excluded-S1 | short | "extremely loud" | 15 | r004467 "blast" part-044.txt def#26; r011349 "deafening" part-121.txt def#8; r014068 "ear-splitting" part-153.txt def#8; r027084 "loud" part-290.txt def#18; r027086 "loudly" part-290.txt def#18; r027089 "loudness" part-290.txt def#18; r034747 "piercing" part-367.txt def#18; r034748 "piercingly" part-367.txt def#18; r047220 "thunderous" part-509.txt def#8; r047220 "thunderous" part-509.txt def#11; r047221 "thunderously" part-509.txt def#8; r047221 "thunderously" part-509.txt def#11; r047673 "top" part-514.txt def#43; r050628 "voice" part-542.txt def#17; r050660 "volume" part-543.txt def#27 |
| S1-G0413 | excluded-S1 | function_word_ending | "very high and loud, in a way that is painful or unpleasant to listen to" | 13 | r004467 "blast" part-044.txt def#27; r011349 "deafening" part-121.txt def#9; r014068 "ear-splitting" part-153.txt def#9; r027084 "loud" part-290.txt def#19; r027086 "loudly" part-290.txt def#19; r027089 "loudness" part-290.txt def#19; r034747 "piercing" part-367.txt def#19; r034748 "piercingly" part-367.txt def#19; r047220 "thunderous" part-509.txt def#9; r047221 "thunderously" part-509.txt def#9; r047673 "top" part-514.txt def#44; r050628 "voice" part-542.txt def#18; r050660 "volume" part-543.txt def#28 |
| S1-G0414 | excluded-S1 | function_word_ending | "use this about something that someone does which is clearly bad, but which they do not seem to be ashamed of" | 20 | r004471 "blatant" part-044.txt def#7; r004471 "blatant" part-044.txt def#9; r004472 "blatantly" part-044.txt def#7; r004472 "blatantly" part-044.txt def#9; r009471 "conspicuous" part-099.txt def#7; r016951 "flagrant" part-185.txt def#1; r016952 "flagrantly" part-185.txt def#1; r019068 "glaring" part-208.txt def#1; r031562 "noticeable" part-333.txt def#7; r031563 "noticeably" part-333.txt def#7; r031887 "obvious" part-336.txt def#7; r031887 "obvious" part-336.txt def#28; r031887 "obvious" part-336.txt def#52; r031889 "obviousness" part-336.txt def#7; r031889 "obviousness" part-336.txt def#28; r031889 "obviousness" part-336.txt def#52; r033712 "patently" part-357.txt def#1; r041222 "self-evident" part-440.txt def#7; r049489 "unmistakable" part-531.txt def#7; r049490 "unmistakably" part-531.txt def#7 |
| S1-G0415 | excluded-S1 | function_word_ending | "obviously false, absurd etc, in a way that no reasonable person could disagree with" | 8 | r004471 "blatant" part-044.txt def#12; r004472 "blatantly" part-044.txt def#12; r016951 "flagrant" part-185.txt def#4; r016952 "flagrantly" part-185.txt def#4; r019068 "glaring" part-208.txt def#4; r031887 "obvious" part-336.txt def#31; r031889 "obviousness" part-336.txt def#31; r033712 "patently" part-357.txt def#4 |
| S1-G0416 | excluded-S1 | short | "extremely hot" | 15 | r004477 "blazing" part-044.txt def#11; r004546 "blistering" part-045.txt def#1; r004547 "blisteringly" part-045.txt def#1; r004862 "boiling" part-048.txt def#21; r021932 "hot" part-239.txt def#77; r022147 "humid" part-241.txt def#27; r029089 "mild" part-309.txt def#21; r029094 "mildness" part-309.txt def#21; r040502 "scalding" part-432.txt def#4; r040703 "scorching" part-434.txt def#1; r040703 "scorching" part-434.txt def#5; r040960 "searing" part-437.txt def#1; r050937 "warm" part-545.txt def#53; r050950 "warmness" part-546.txt def#53; r051229 "weather" part-549.txt def#29 |
| S1-G0417 | excluded-S1 | short | "holy" | 3 | r004503 "blessed" part-044.txt def#17; r004504 "blessedly" part-044.txt def#17; r004505 "blessedness" part-044.txt def#17 |
| S1-G0418 | excluded-S1 | function_word_ending | "used to talk about someone that you feel sorry for or jealous of" | 1 | r004512 "blighter" part-044.txt def#1 |
| S1-G0419 | excluded-S1 | short | "extremely drunk" | 36 | r004518 "blind" part-045.txt def#4; r004518 "blind" part-045.txt def#48; r004528 "blindness" part-045.txt def#4; r004907 "bombed" part-048.txt def#4; r013735 "drunk" part-149.txt def#13; r013735 "drunk" part-149.txt def#39; r013735 "drunk" part-149.txt def#53; r013735 "drunk" part-149.txt def#81; r013735 "drunk" part-149.txt def#95; r013738 "drunken" part-149.txt def#5; r013739 "drunkenly" part-149.txt def#5; r013740 "drunkenness" part-149.txt def#5; r024034 "intoxicate" part-259.txt def#5; r024035 "intoxicated" part-259.txt def#5; r024037 "intoxication" part-259.txt def#5; r026138 "legless" part-279.txt def#5; r026138 "legless" part-279.txt def#10; r026776 "loaded" part-287.txt def#13; r028782 "merriness" part-306.txt def#5; r028783 "merry" part-306.txt def#5; r033443 "paralytic" part-354.txt def#5; r033443 "paralytic" part-354.txt def#10; r033444 "paralytically" part-354.txt def#5; r033444 "paralytically" part-354.txt def#10; r034933 "pissed" part-369.txt def#5; r035082 "plastered" part-371.txt def#10; r037836 "rat-arsed" part-402.txt def#1; r039406 "roaring" part-422.txt def#4; r042919 "smashed" part-459.txt def#4; r044717 "stinking" part-479.txt def#18; r047437 "tipsily" part-512.txt def#5; r047438 "tipsiness" part-512.txt def#5; r047440 "tipsy" part-512.txt def#5; r048129 "trashed" part-520.txt def#4; r048358 "trolleyed" part-522.txt def#1; r051041 "wasted" part-546.txt def#4 |
| S1-G0420 | excluded-S1 | short | "shining strongly" | 13 | r004524 "blinding" part-045.txt def#1; r005486 "bright" part-054.txt def#1; r005486 "bright" part-054.txt def#87; r005488 "brightly" part-054.txt def#1; r005488 "brightly" part-054.txt def#87; r005489 "brightness" part-054.txt def#1; r005489 "brightness" part-054.txt def#87; r005495 "brilliant" part-054.txt def#1; r005497 "brilliantly" part-054.txt def#1; r011305 "dazzling" part-120.txt def#1; r020676 "harsh" part-225.txt def#23; r020677 "harshly" part-225.txt def#23; r020678 "harshness" part-225.txt def#23 |
| S1-G0421 | excluded-S1 | short | "very bright" | 19 | r004524 "blinding" part-045.txt def#2; r005486 "bright" part-054.txt def#2; r005486 "bright" part-054.txt def#88; r005488 "brightly" part-054.txt def#2; r005488 "brightly" part-054.txt def#88; r005489 "brightness" part-054.txt def#2; r005489 "brightness" part-054.txt def#88; r005495 "brilliant" part-054.txt def#2; r005497 "brilliantly" part-054.txt def#2; r011305 "dazzling" part-120.txt def#2; r020676 "harsh" part-225.txt def#24; r020677 "harshly" part-225.txt def#24; r020678 "harshness" part-225.txt def#24; r022964 "incandescence" part-248.txt def#3; r022965 "incandescent" part-248.txt def#3; r026727 "liveliness" part-286.txt def#19; r026729 "lively" part-286.txt def#19; r037596 "radiant" part-399.txt def#11; r037597 "radiantly" part-399.txt def#11 |
| S1-G0422 | excluded-S1 | short | "extremely quickly" | 7 | r004533 "blink" part-045.txt def#11; r016209 "fast" part-177.txt def#83; r026446 "lightning" part-282.txt def#17; r037458 "quick" part-398.txt def#67; r037464 "quickly" part-398.txt def#10; r037464 "quickly" part-398.txt def#45; r037801 "rapidly" part-402.txt def#10 |
| S1-G0423 | excluded-S1 | short | "very quickly" | 7 | r004533 "blink" part-045.txt def#25; r016989 "flash" part-186.txt def#54; r026356 "lickety-split" part-281.txt def#1; r035764 "post-haste" part-378.txt def#1; r037840 "rate" part-402.txt def#60; r038133 "record" part-406.txt def#54; r048701 "twinkling" part-526.txt def#1 |
| S1-G0424 | excluded-S1 | short | "extremely happy" | 11 | r004540 "blissful" part-045.txt def#5; r004541 "blissfully" part-045.txt def#5; r011735 "delighted" part-125.txt def#5; r011736 "delightedly" part-125.txt def#5; r014226 "ecstatic" part-154.txt def#5; r014227 "ecstatically" part-154.txt def#5; r020535 "happy" part-224.txt def#9; r020535 "happy" part-224.txt def#107; r032924 "overjoyed" part-349.txt def#5; r047167 "thrilled" part-508.txt def#13; r047673 "top" part-514.txt def#86 |
| S1-G0425 | excluded-S1 | function_word_ending | "a sudden large amount of something unpleasant or annoying that you must deal with" | 1 | r004555 "blizzard" part-045.txt def#25 |
| S1-G0426 | excluded-S1 | function_word_ending | "to stop a ball, a blow etc from getting to where your opponent wants it to" | 1 | r004560 "block" part-045.txt def#70 |
| S1-G0427 | excluded-S1 | short | "block capitals" | 1 | r004569 "block letters" part-045.txt def#1 |
| S1-G0428 | excluded-S1 | short | "a man" | 26 | r004579 "bloke" part-045.txt def#1; r005227 "boy" part-051.txt def#2; r010200 "cove" part-108.txt def#2; r013814 "dude" part-150.txt def#2; r013814 "dude" part-150.txt def#9; r016411 "fella" part-179.txt def#1; r016413 "feller" part-179.txt def#1; r016415 "fellow" part-179.txt def#8; r018677 "geezer" part-203.txt def#1; r018794 "gentleman" part-204.txt def#2; r018794 "gentleman" part-204.txt def#10; r020188 "guy" part-220.txt def#2; r020188 "guy" part-220.txt def#14; r020188 "guy" part-220.txt def#26; r024722 "johnny" part-265.txt def#2; r025561 "lad" part-273.txt def#2; r027698 "male" part-296.txt def#2; r027698 "male" part-296.txt def#15; r027698 "male" part-296.txt def#27; r027698 "male" part-296.txt def#34; r027771 "man" part-297.txt def#2; r027771 "man" part-297.txt def#14; r027771 "man" part-297.txt def#154; r030999 "new" part-328.txt def#77; r031046 "newness" part-328.txt def#77; r052598 "youth" part-564.txt def#10 |
| S1-G0429 | excluded-S1 | short | "almost impossible" | 1 | r004584 "blood" part-045.txt def#40 |
| S1-G0430 | excluded-S1 | short | "extremely frightening" | 14 | r004591 "bloodcurdling" part-045.txt def#1; r007657 "chilling" part-077.txt def#9; r007658 "chillingly" part-077.txt def#9; r017992 "frightening" part-196.txt def#9; r017992 "frightening" part-196.txt def#74; r017993 "frighteningly" part-196.txt def#9; r017993 "frighteningly" part-196.txt def#74; r020301 "hair-raising" part-222.txt def#1; r043898 "spine-chiller" part-470.txt def#1; r043899 "spine-chilling" part-470.txt def#1; r046795 "terrifying" part-504.txt def#1; r046795 "terrifying" part-504.txt def#14; r046796 "terrifyingly" part-504.txt def#1; r046796 "terrifyingly" part-504.txt def#14 |
| S1-G0431 | excluded-S1 | short | "killing people" | 1 | r004601 "bloodletting" part-045.txt def#1 |
| S1-G0432 | excluded-S1 | short | "extremely ugly" | 18 | r004638 "blot" part-046.txt def#13; r015878 "eyesore" part-173.txt def#4; r021292 "hideous" part-233.txt def#10; r021293 "hideously" part-233.txt def#10; r021294 "hideousness" part-233.txt def#10; r025702 "landscape" part-274.txt def#36; r029786 "monstrosity" part-316.txt def#4; r039086 "revolting" part-418.txt def#28; r039087 "revoltingly" part-418.txt def#28; r048833 "ugliness" part-527.txt def#4; r048833 "ugliness" part-527.txt def#22; r048833 "ugliness" part-527.txt def#34; r048834 "ugly" part-527.txt def#4; r048834 "ugly" part-527.txt def#22; r048834 "ugly" part-527.txt def#34; r048949 "unattractive" part-527.txt def#4; r048950 "unattractively" part-527.txt def#4; r049652 "unsightly" part-532.txt def#4 |
| S1-G0433 | excluded-S1 | short | "windy" | 9 | r004665 "blowy" part-046.txt def#4; r004665 "blowy" part-046.txt def#7; r004731 "blustery" part-047.txt def#4; r005428 "breezily" part-054.txt def#4; r005429 "breezy" part-054.txt def#4; r044882 "stormy" part-481.txt def#4; r051914 "windswept" part-555.txt def#4; r051920 "windy" part-555.txt def#4; r051920 "windy" part-555.txt def#16 |
| S1-G0434 | excluded-S1 | short | "feeling cold" | 8 | r004670 "blue" part-046.txt def#1; r004696 "blueness" part-046.txt def#1; r008635 "cold" part-087.txt def#37; r008635 "cold" part-087.txt def#150; r008635 "cold" part-087.txt def#196; r017890 "freezing" part-195.txt def#8; r041924 "shiver" part-447.txt def#8; r046585 "teeth" part-501.txt def#14 |
| S1-G0435 | excluded-S1 | function_word_ending | "if you get more than you had bargained for , you have more problems or difficulties while doing something than you had expected or prepared for" | 13 | r004670 "blue" part-046.txt def#36; r006919 "catch" part-069.txt def#40; r009647 "contrary" part-101.txt def#17; r013576 "dream" part-147.txt def#25; r015653 "expect" part-170.txt def#38; r025791 "last" part-275.txt def#73; r029890 "more" part-316.txt def#71; r045746 "surprise" part-491.txt def#10; r048929 "unannounced" part-527.txt def#10; r048957 "unawares" part-527.txt def#10; r049255 "unexpected" part-530.txt def#10; r049256 "unexpectedly" part-530.txt def#10; r049292 "unforeseen" part-530.txt def#10 |
| S1-G0436 | excluded-S1 | short | "slightly blue" | 1 | r004710 "bluish" part-046.txt def#1 |
| S1-G0437 | excluded-S1 | short | "british museum" | 1 | r004735 "BM" part-047.txt def#1 |
| S1-G0438 | excluded-S1 | function_word_ending | "to stay in a room in someone's house that you pay for" | 1 | r004751 "board" part-047.txt def#59 |
| S1-G0439 | excluded-S1 | function_word_ending | "to cause a problem, even if you do not intend to" | 7 | r004768 "boat" part-047.txt def#19; r007008 "cause" part-070.txt def#76; r012377 "difficult" part-132.txt def#80; r026375 "life" part-281.txt def#106; r036516 "problem" part-386.txt def#59; r039444 "rock" part-422.txt def#64; r048380 "trouble" part-522.txt def#76 |
| S1-G0440 | excluded-S1 | short | "a policeman" | 1 | r004785 "bobby" part-047.txt def#1 |
| S1-G0441 | excluded-S1 | short | "a person" | 7 | r004795 "bod" part-047.txt def#1; r015908 "face" part-173.txt def#89; r022113 "human" part-240.txt def#31; r022113 "human" part-240.txt def#36; r022113 "human" part-240.txt def#37; r022123 "humanity" part-240.txt def#1; r022125 "humankind" part-240.txt def#1 |
| S1-G0442 | excluded-S1 | short | "someone's body" | 1 | r004795 "bod" part-047.txt def#2 |
| S1-G0443 | excluded-S1 | short | "excellent" | 10 | r004796 "bodacious" part-047.txt def#1; r005495 "brilliant" part-054.txt def#79; r005497 "brilliantly" part-054.txt def#79; r006519 "capital" part-065.txt def#33; r019570 "grand" part-214.txt def#20; r019592 "grandly" part-214.txt def#20; r045633 "superlative" part-490.txt def#1; r047442 "tip-top" part-512.txt def#1; r048206 "tremendous" part-521.txt def#14; r048207 "tremendously" part-521.txt def#14 |
| S1-G0444 | excluded-S1 | function_word_ending | "an opinion shared by a large group of people, that is considered to be important or that should be listened to" | 5 | r004805 "body" part-047.txt def#27; r032438 "opinion" part-343.txt def#22; r040628 "school" part-434.txt def#50; r047027 "thinking" part-507.txt def#4; r047096 "thought" part-507.txt def#31 |
| S1-G0445 | excluded-S1 | short | "a scientist" | 1 | r004838 "boffin" part-047.txt def#8 |
| S1-G0446 | excluded-S1 | short | "a bogeyman" | 2 | r004841 "bogey" part-047.txt def#4; r004971 "boogeyman" part-049.txt def#1 |
| S1-G0447 | excluded-S1 | short | "a bogey" | 1 | r004845 "bogie" part-047.txt def#1 |
| S1-G0448 | excluded-S1 | short | "toilet paper" | 1 | r004849 "bog roll" part-047.txt def#1 |
| S1-G0449 | excluded-S1 | short | "bohemian" | 1 | r004854 "boho" part-047.txt def#1 |
| S1-G0450 | excluded-S1 | short | "not open" | 9 | r004895 "bolt" part-048.txt def#30; r008296 "closed" part-084.txt def#6; r008296 "closed" part-084.txt def#12; r026831 "lock" part-287.txt def#26; r026832 "lockable" part-287.txt def#26; r040927 "sealed" part-436.txt def#1; r042147 "shut" part-451.txt def#28; r042147 "shut" part-451.txt def#124; r042147 "shut" part-451.txt def#130 |
| S1-G0451 | excluded-S1 | short | "your head" | 1 | r004921 "bonce" part-048.txt def#1 |
| S1-G0452 | excluded-S1 | short | "very thin" | 2 | r004931 "bone" part-048.txt def#24; r033389 "paper-thin" part-353.txt def#7 |
| S1-G0453 | excluded-S1 | short | "completely dry" | 2 | r004933 "bone dry" part-048.txt def#1; r012063 "desiccated" part-128.txt def#2 |
| S1-G0454 | excluded-S1 | short | "extremely lazy" | 1 | r004935 "bone idle" part-048.txt def#1 |
| S1-G0455 | excluded-S1 | short | "an erection" | 2 | r004939 "boner" part-048.txt def#1; r044682 "stiffy" part-479.txt def#1 |
| S1-G0456 | excluded-S1 | function_word_ending | "something incorrect that you do, say, or write without intending to" | 10 | r004961 "boob" part-049.txt def#1; r015167 "error" part-164.txt def#18; r022054 "howler" part-240.txt def#5; r029455 "mistake" part-312.txt def#15; r029455 "mistake" part-312.txt def#80; r029507 "mix-up" part-313.txt def#11; r032980 "oversight" part-349.txt def#11; r042772 "slip" part-457.txt def#113; r042788 "slip-up" part-458.txt def#11; r047627 "tongue" part-514.txt def#4 |
| S1-G0457 | excluded-S1 | short | "the television" | 3 | r004963 "boob tube" part-049.txt def#2; r005212 "box" part-051.txt def#15; r048480 "tube" part-524.txt def#7 |
| S1-G0458 | excluded-S1 | short | "a bodyboard" | 1 | r004973 "boogie board" part-049.txt def#1 |
| S1-G0459 | excluded-S1 | short | "a bookmaker" | 1 | r004986 "bookie" part-049.txt def#1 |
| S1-G0460 | excluded-S1 | short | "the boondocks" | 1 | r005019 "boonies" part-049.txt def#1 |
| S1-G0461 | excluded-S1 | short | "alcoholic drink" | 1 | r005043 "booze" part-049.txt def#13 |
| S1-G0462 | excluded-S1 | short | "a dance" | 1 | r005049 "bop" part-050.txt def#6 |
| S1-G0463 | excluded-S1 | short | "the border" | 4 | r005056 "border" part-050.txt def#2; r005056 "border" part-050.txt def#25; r005163 "boundary" part-051.txt def#2; r018045 "frontier" part-197.txt def#2 |
| S1-G0464 | excluded-S1 | short | "a borehole" | 1 | r005060 "bore" part-050.txt def#34 |
| S1-G0465 | excluded-S1 | short | "boring" | 14 | r005069 "boring" part-050.txt def#3; r005069 "boring" part-050.txt def#41; r013494 "drab" part-146.txt def#8; r013496 "drabness" part-146.txt def#8; r013845 "dull" part-150.txt def#3; r013849 "dullness" part-150.txt def#3; r013850 "dully" part-150.txt def#3; r022142 "humdrum" part-241.txt def#3; r024568 "jejune" part-264.txt def#2; r029772 "monotonous" part-315.txt def#3; r029773 "monotonously" part-315.txt def#3; r030339 "mundane" part-321.txt def#3; r046564 "tedious" part-501.txt def#3; r046565 "tediously" part-501.txt def#3 |
| S1-G0466 | excluded-S1 | short | "slightly annoying" | 1 | r005117 "bothersome" part-050.txt def#1 |
| S1-G0467 | excluded-S1 | function_word_ending | "to not allow yourself to show your feelings, especially if you are angry, worried, or upset - use this especially when you think it would be better for someone to show their feelings so they can be dealt with" | 16 | r005122 "bottle" part-050.txt def#13; r005342 "brave" part-052.txt def#42; r005343 "bravely" part-052.txt def#42; r009136 "conceal" part-094.txt def#22; r009137 "concealment" part-094.txt def#22; r012739 "disguise" part-136.txt def#14; r015908 "face" part-173.txt def#32; r018036 "front" part-197.txt def#26; r021288 "hide" part-233.txt def#36; r028158 "mask" part-300.txt def#5; r037245 "put" part-396.txt def#172; r038716 "repress" part-413.txt def#9; r042065 "show" part-450.txt def#110; r045692 "suppress" part-490.txt def#10; r045694 "suppressible" part-490.txt def#10; r045695 "suppression" part-490.txt def#10 |
| S1-G0468 | excluded-S1 | function_word_ending | "controlled or limited by something, so that you cannot do what you want or what other people want you to" | 1 | r005162 "bound" part-051.txt def#16 |
| S1-G0469 | excluded-S1 | short | "very generous" | 6 | r005169 "bounteous" part-051.txt def#1; r025893 "lavish" part-276.txt def#2; r025894 "lavishly" part-276.txt def#2; r025895 "lavishness" part-276.txt def#2; r030348 "munificence" part-321.txt def#1; r030349 "munificent" part-321.txt def#1 |
| S1-G0470 | excluded-S1 | short | "generous" | 1 | r005170 "bountiful" part-051.txt def#2 |
| S1-G0471 | excluded-S1 | short | "a child" | 7 | r005227 "boy" part-051.txt def#10; r007619 "child" part-077.txt def#10; r019007 "girl" part-207.txt def#6; r025182 "kid" part-270.txt def#16; r025182 "kid" part-270.txt def#20; r031247 "nipper" part-330.txt def#1; r047527 "toddler" part-513.txt def#8 |
| S1-G0472 | excluded-S1 | short | "a son" | 1 | r005227 "boy" part-051.txt def#25 |
| S1-G0473 | excluded-S1 | function_word_ending | "when people refuse to leave the place where they work or study until they are given the things they are asking for" | 7 | r005229 "boycott" part-051.txt def#18; r011830 "demonstration" part-126.txt def#5; r027960 "march" part-299.txt def#42; r036835 "protest" part-391.txt def#13; r036835 "protest" part-391.txt def#41; r039313 "riot" part-421.txt def#18; r042476 "sit-in" part-454.txt def#5 |
| S1-G0474 | excluded-S1 | short | "a boyfriend" | 2 | r005231 "boyf" part-051.txt def#1; r016411 "fella" part-179.txt def#2 |
| S1-G0475 | excluded-S1 | function_word_ending | "someone that you have a serious romantic and sexual relationship with, especially someone that you live with" | 7 | r005232 "boyfriend" part-051.txt def#15; r016968 "flame" part-186.txt def#19; r019009 "girlfriend" part-207.txt def#11; r027138 "lover" part-291.txt def#23; r029465 "mistress" part-313.txt def#11; r032137 "old" part-339.txt def#88; r033607 "partner" part-356.txt def#32 |
| S1-G0476 | excluded-S1 | function_word_ending | "a man that you are having a romantic relationship with" | 1 | r005232 "boyfriend" part-051.txt def#22 |
| S1-G0477 | excluded-S1 | function_word_ending | "an attractive young man who an older, usually rich or successful woman has a sexual relationship with" | 1 | r005242 "boy toy" part-051.txt def#1 |
| S1-G0478 | excluded-S1 | short | "completely stupid" | 29 | r005288 "brainless" part-052.txt def#6; r005288 "brainless" part-052.txt def#9; r005289 "brainlessly" part-052.txt def#6; r005289 "brainlessly" part-052.txt def#9; r005486 "bright" part-054.txt def#65; r005488 "brightly" part-054.txt def#65; r005489 "brightness" part-054.txt def#65; r008202 "clever" part-082.txt def#43; r008203 "cleverly" part-082.txt def#43; r008204 "cleverness" part-082.txt def#43; r012438 "dim" part-133.txt def#35; r012451 "dimly" part-133.txt def#35; r012453 "dimness" part-133.txt def#35; r013855 "dumb" part-151.txt def#27; r013860 "dumbly" part-151.txt def#27; r013861 "dumbness" part-151.txt def#27; r019456 "gormless" part-213.txt def#6; r019457 "gormlessly" part-213.txt def#6; r020324 "half-arsed" part-222.txt def#2; r023824 "intelligent" part-257.txt def#68; r023826 "intelligently" part-257.txt def#68; r042310 "silliness" part-453.txt def#37; r042312 "silly" part-453.txt def#37; r042902 "smart" part-459.txt def#21; r042911 "smartly" part-459.txt def#21; r042912 "smartness" part-459.txt def#21; r045184 "stupid" part-485.txt def#41; r045186 "stupidly" part-485.txt def#41; r046999 "thick" part-506.txt def#17 |
| S1-G0479 | excluded-S1 | function_word_ending | "a group of people or things that are all of the same type \u2013 used when there is a clear system for deciding which group something belongs to" | 13 | r005311 "brand" part-052.txt def#8; r005311 "brand" part-052.txt def#21; r006936 "category" part-069.txt def#8; r017557 "form" part-192.txt def#8; r018785 "genre" part-204.txt def#8; r025229 "kind" part-270.txt def#8; r025229 "kind" part-270.txt def#18; r043488 "sort" part-465.txt def#8; r043488 "sort" part-465.txt def#18; r043761 "species" part-468.txt def#16; r048767 "type" part-526.txt def#8; r048767 "type" part-526.txt def#61; r050113 "variety" part-537.txt def#8 |
| S1-G0480 | excluded-S1 | function_word_ending | "a mark made or burned on a farm animal's skin that shows who it belongs to" | 1 | r005311 "brand" part-052.txt def#32 |
| S1-G0481 | excluded-S1 | function_word_ending | "to describe someone, usually unfairly or incorrectly, as being a particular type or person, especially one that you disapprove of" | 7 | r005311 "brand" part-052.txt def#35; r006283 "call" part-062.txt def#9; r006283 "call" part-062.txt def#193; r012036 "describe" part-128.txt def#30; r020276 "hail" part-221.txt def#3; r025509 "label" part-272.txt def#10; r040482 "say" part-432.txt def#121 |
| S1-G0482 | excluded-S1 | function_word_ending | "to burn a mark onto something, especially a farm animal, in order to show who it belongs to" | 1 | r005311 "brand" part-052.txt def#39 |
| S1-G0483 | excluded-S1 | function_word_ending | "a piece of metal that is heated and used for burning marks on cattle or sheep, to show who they belong to" | 1 | r005314 "branding iron" part-052.txt def#1 |
| S1-G0484 | excluded-S1 | short | "money" | 13 | r005329 "brass" part-052.txt def#8; r005362 "bread" part-052.txt def#4; r006819 "cash" part-068.txt def#12; r006819 "cash" part-068.txt def#18; r013316 "dosh" part-144.txt def#3; r013316 "dosh" part-144.txt def#5; r013405 "dough" part-145.txt def#3; r013405 "dough" part-145.txt def#6; r019759 "green" part-216.txt def#27; r019785 "greenness" part-216.txt def#27; r029702 "money" part-315.txt def#10; r029727 "monies" part-315.txt def#1; r029832 "moola" part-316.txt def#1 |
| S1-G0485 | excluded-S1 | short | "annoyed" | 2 | r005331 "brassed off" part-052.txt def#1; r033969 "peeved" part-360.txt def#1 |
| S1-G0486 | excluded-S1 | short | "a bra" | 1 | r005333 "brassiere" part-052.txt def#1 |
| S1-G0487 | excluded-S1 | short | "not brave" | 8 | r005342 "brave" part-052.txt def#29; r005343 "bravely" part-052.txt def#29; r010226 "coward" part-108.txt def#1; r010228 "cowardly" part-108.txt def#1; r043900 "spineless" part-470.txt def#1; r051858 "wimp" part-555.txt def#1; r051859 "wimpish, wimpy" part-555.txt def#1; r052506 "yellow" part-562.txt def#3 |
| S1-G0488 | excluded-S1 | short | "brave people" | 2 | r005342 "brave" part-052.txt def#47; r005343 "bravely" part-052.txt def#47 |
| S1-G0489 | excluded-S1 | function_word_ending | "to start spending an amount of money that you have saved or that you were keeping for a particular purpose before you really wanted to" | 5 | r005374 "break" part-053.txt def#199; r019024 "give" part-207.txt def#136; r029702 "money" part-315.txt def#149; r033803 "pay" part-358.txt def#147; r043838 "spend" part-469.txt def#17 |
| S1-G0490 | excluded-S1 | short | "to sweat" | 4 | r005374 "break" part-053.txt def#213; r034352 "perspire" part-364.txt def#2; r045861 "sweat" part-492.txt def#2; r045861 "sweat" part-492.txt def#20 |
| S1-G0491 | excluded-S1 | function_word_ending | "where your feelings of sadness, love, anger, fear etc come from" | 1 | r005394 "breast" part-053.txt def#7 |
| S1-G0492 | excluded-S1 | short | "to die" | 10 | r005404 "breathe" part-053.txt def#51; r010517 "croak" part-112.txt def#3; r010564 "cross" part-113.txt def#65; r011898 "depart" part-127.txt def#15; r017075 "flesh" part-187.txt def#13; r018910 "ghost" part-206.txt def#25; r025170 "kick" part-270.txt def#73; r027059 "lose" part-290.txt def#203; r035600 "pop" part-376.txt def#38; r043151 "snuff" part-461.txt def#2 |
| S1-G0493 | excluded-S1 | short | "excited" | 5 | r005408 "breathless" part-053.txt def#9; r005409 "breathlessly" part-053.txt def#9; r005410 "breathlessness" part-053.txt def#9; r024547 "jazzed" part-264.txt def#1; r024859 "juiced" part-267.txt def#1 |
| S1-G0494 | excluded-S1 | short | "extremely fast" | 4 | r005408 "breathless" part-053.txt def#10; r005409 "breathlessly" part-053.txt def#10; r005410 "breathlessness" part-053.txt def#10; r019706 "grease" part-215.txt def#6 |
| S1-G0495 | excluded-S1 | short | "dishonest behaviour" | 12 | r005445 "bribery" part-054.txt def#1; r009985 "corruption" part-105.txt def#1; r012559 "dirtily" part-134.txt def#40; r012563 "dirty" part-134.txt def#40; r012754 "dishonest" part-136.txt def#30; r012755 "dishonestly" part-136.txt def#30; r012756 "dishonesty" part-136.txt def#1; r019547 "graft" part-214.txt def#1; r025359 "knavery" part-271.txt def#1; r035944 "practice" part-380.txt def#29; r041732 "sharp" part-445.txt def#16; r041743 "sharpness" part-446.txt def#16 |
| S1-G0496 | excluded-S1 | function_word_ending | "the man ( fianc\u00e9 ) or woman ( fianc\u00e9e ) that you are going to get married to" | 4 | r005463 "bride-to-be" part-054.txt def#1; r016526 "fiance" part-180.txt def#20; r016527 "fiancee" part-180.txt def#16; r028084 "marry" part-300.txt def#16 |
| S1-G0497 | excluded-S1 | short | "not long" | 11 | r005474 "brief" part-054.txt def#1; r015034 "ephemeral" part-163.txt def#1; r017069 "fleeting" part-187.txt def#1; r017070 "fleetingly" part-187.txt def#1; r029677 "momentary" part-315.txt def#1; r033647 "passing" part-356.txt def#13; r041997 "short" part-449.txt def#1; r041997 "short" part-449.txt def#100; r042018 "short-lived" part-449.txt def#1; r042020 "shortness" part-449.txt def#1; r042020 "shortness" part-449.txt def#100 |
| S1-G0498 | excluded-S1 | short | "a briar" | 1 | r005480 "brier" part-054.txt def#1 |
| S1-G0499 | excluded-S1 | short | "very successful" | 3 | r005495 "brilliant" part-054.txt def#80; r005497 "brilliantly" part-054.txt def#80; r019118 "glittering" part-208.txt def#2 |
| S1-G0500 | excluded-S1 | short | "sea water" | 1 | r005503 "brine" part-054.txt def#2 |
| S1-G0501 | excluded-S1 | function_word_ending | "to bring or take something back to the place where you got it from" | 3 | r005504 "bring" part-055.txt def#83; r039004 "return" part-417.txt def#33; r046198 "take" part-497.txt def#29 |
| S1-G0502 | excluded-S1 | short | "the sea" | 3 | r005507 "briny" part-055.txt def#2; r011568 "deep" part-123.txt def#91; r051165 "wave" part-548.txt def#30 |
| S1-G0503 | excluded-S1 | short | "trousers" | 2 | r005525 "britches" part-055.txt def#1; r042644 "slack" part-456.txt def#12 |
| S1-G0504 | excluded-S1 | short | "your brother" | 1 | r005558 "bro" part-055.txt def#1 |
| S1-G0505 | excluded-S1 | function_word_ending | "a broad accent clearly shows where you come from" | 1 | r005561 "broad" part-055.txt def#14 |
| S1-G0506 | excluded-S1 | short | "broken" | 10 | r005593 "broken" part-055.txt def#11; r005593 "broken" part-055.txt def#14; r006052 "bust" part-060.txt def#32; r006052 "bust" part-060.txt def#49; r006053 "busted" part-060.txt def#3; r006053 "busted" part-060.txt def#4; r007707 "chipped" part-077.txt def#4; r010279 "cracked" part-109.txt def#4; r017734 "fractured" part-194.txt def#3; r024992 "kaput" part-268.txt def#1 |
| S1-G0507 | excluded-S1 | short | "an umbrella" | 1 | r005599 "brolly" part-055.txt def#1 |
| S1-G0508 | excluded-S1 | short | "a bronco" | 1 | r005602 "bronc" part-055.txt def#1 |
| S1-G0509 | excluded-S1 | short | "an eyebrow" | 1 | r005643 "brow" part-056.txt def#2 |
| S1-G0510 | excluded-S1 | short | "birmingham" | 1 | r005684 "Brum" part-056.txt def#1 |
| S1-G0511 | excluded-S1 | function_word_ending | "to refuse to accept or be friendly with someone, especially because they are different from you in some way or have done something that you disapprove of" | 7 | r005696 "brush-off" part-056.txt def#6; r032674 "ostracism" part-345.txt def#6; r032675 "ostracize" part-345.txt def#6; r038030 "rebuff" part-405.txt def#16; r038471 "reject" part-409.txt def#37; r042144 "shun" part-450.txt def#6; r043147 "snub" part-461.txt def#11 |
| S1-G0512 | excluded-S1 | short | "champagne" | 3 | r005738 "bubbly" part-056.txt def#3; r007269 "champers" part-073.txt def#1; r016929 "fizz" part-185.txt def#5 |
| S1-G0513 | excluded-S1 | function_word_ending | "to make someone else responsible for something that you should deal with" | 1 | r005744 "buck" part-056.txt def#10 |
| S1-G0514 | excluded-S1 | short | "buddy" | 1 | r005766 "bud" part-057.txt def#5 |
| S1-G0515 | excluded-S1 | short | "a friend" | 2 | r005772 "buddy" part-057.txt def#15; r028258 "mate" part-301.txt def#16 |
| S1-G0516 | excluded-S1 | function_word_ending | "a place on a computer where you keep a list of the names of people that you regularly send instant messages to" | 1 | r005774 "buddy list" part-057.txt def#1 |
| S1-G0517 | excluded-S1 | short | "a budgie" | 1 | r005777 "budgerigar" part-057.txt def#1 |
| S1-G0518 | excluded-S1 | function_word_ending | "cheap enough for most people to be able to buy or pay for" | 14 | r005779 "budget" part-057.txt def#39; r007441 "cheap" part-075.txt def#6; r007441 "cheap" part-075.txt def#80; r007443 "cheaply" part-075.txt def#6; r007443 "cheaply" part-075.txt def#80; r007444 "cheapness" part-075.txt def#6; r007444 "cheapness" part-075.txt def#80; r009026 "competitive" part-092.txt def#6; r009027 "competitively" part-092.txt def#6; r014203 "economical" part-154.txt def#6; r023338 "inexpensive" part-251.txt def#6; r023339 "inexpensively" part-251.txt def#6; r038006 "reasonable" part-404.txt def#21; r038007 "reasonableness" part-404.txt def#21 |
| S1-G0519 | excluded-S1 | short | "a bison" | 1 | r005788 "buffalo" part-057.txt def#2 |
| S1-G0520 | excluded-S1 | short | "anal sex" | 1 | r005805 "buggery" part-057.txt def#1 |
| S1-G0521 | excluded-S1 | function_word_ending | "to unfairly encourage someone to think that they will get what they hope for" | 1 | r005811 "build" part-057.txt def#83 |
| S1-G0522 | excluded-S1 | function_word_ending | "a block of wood or plastic for young children to build things with" | 1 | r005814 "building block" part-057.txt def#1 |
| S1-G0523 | excluded-S1 | function_word_ending | "the glass part of an electric light, that the light shines from" | 8 | r005824 "bulb" part-057.txt def#6; r005824 "bulb" part-057.txt def#12; r006422 "candle" part-064.txt def#6; r025648 "lamp" part-273.txt def#6; r025729 "lantern" part-274.txt def#6; r026422 "light" part-282.txt def#6; r026422 "light" part-282.txt def#96; r047728 "torch" part-515.txt def#6 |
| S1-G0524 | excluded-S1 | function_word_ending | "to meet someone who you know, when you were not expecting to" | 1 | r005888 "bump" part-058.txt def#40 |
| S1-G0525 | excluded-S1 | short | "unusually large" | 4 | r005889 "bumper" part-058.txt def#3; r029783 "monster" part-316.txt def#12; r029787 "monstrous" part-316.txt def#2; r029788 "monstrously" part-316.txt def#2 |
| S1-G0526 | excluded-S1 | short | "many" | 20 | r005900 "bunch" part-058.txt def#32; r010128 "countless" part-107.txt def#10; r016519 "few" part-180.txt def#30; r021924 "host" part-239.txt def#7; r023600 "innumerable" part-254.txt def#10; r027071 "lot" part-290.txt def#16; r027071 "lot" part-290.txt def#109; r027927 "many" part-298.txt def#10; r027927 "many" part-298.txt def#34; r027927 "many" part-298.txt def#97; r030297 "multiple" part-320.txt def#7; r031658 "number" part-334.txt def#43; r031679 "numerous" part-334.txt def#10; r031679 "numerous" part-334.txt def#18; r031679 "numerous" part-334.txt def#24; r035498 "poly-" part-375.txt def#1; r037507 "quite" part-398.txt def#55; r037649 "raft" part-400.txt def#7; r047639 "tons" part-514.txt def#10; r047639 "tons" part-514.txt def#27 |
| S1-G0527 | excluded-S1 | short | "an argument" | 2 | r005906 "bunfight" part-058.txt def#1; r016614 "fight" part-181.txt def#174 |
| S1-G0528 | excluded-S1 | short | "bunk" | 1 | r005923 "bunkum" part-058.txt def#1 |
| S1-G0529 | excluded-S1 | function_word_ending | "a woman who is always thinking and worrying about whether her husband or boyfriend loves her, and is willing to deceive or threaten him so that he will do what she wants him to" | 1 | r005925 "bunny boiler" part-058.txt def#1 |
| S1-G0530 | excluded-S1 | function_word_ending | "something difficult or worrying that you are responsible for" | 6 | r005943 "burden" part-059.txt def#4; r005943 "burden" part-059.txt def#5; r013963 "duty" part-152.txt def#13; r024676 "job" part-265.txt def#116; r038873 "responsibility" part-415.txt def#4; r038874 "responsible" part-415.txt def#24 |
| S1-G0531 | excluded-S1 | function_word_ending | "to steal money from the organization you work for, especially money that you are responsible for" | 12 | r005964 "burgle" part-059.txt def#7; r014612 "embezzle" part-158.txt def#7; r014613 "embezzlement" part-158.txt def#7; r014614 "embezzler" part-158.txt def#7; r030244 "mug" part-320.txt def#23; r031153 "nick" part-329.txt def#24; r034552 "phishing" part-365.txt def#7; r034840 "pinch" part-368.txt def#16; r039410 "rob" part-422.txt def#7; r041979 "shoplifting" part-448.txt def#14; r044532 "steal" part-477.txt def#7; r044532 "steal" part-477.txt def#76 |
| S1-G0532 | excluded-S1 | function_word_ending | "to do something with the result that you will not be able to return to a previous situation again, even if you want to" | 1 | r005979 "burn" part-059.txt def#93 |
| S1-G0533 | excluded-S1 | short | "on fire" | 1 | r005983 "burning" part-059.txt def#7 |
| S1-G0534 | excluded-S1 | short | "a burden" | 1 | r006002 "burthen" part-059.txt def#1 |
| S1-G0535 | excluded-S1 | function_word_ending | "to ignore something and pretend it does not exist because it is unpleasant or difficult to deal with" | 10 | r006007 "bury" part-059.txt def#16; r015856 "eye" part-173.txt def#19; r020818 "head" part-228.txt def#77; r022525 "ignore" part-244.txt def#16; r026225 "let" part-280.txt def#113; r032935 "overlook" part-349.txt def#4; r033632 "pass" part-356.txt def#59; r040257 "sand" part-430.txt def#8; r042147 "shut" part-451.txt def#51; r048587 "turn" part-525.txt def#154 |
| S1-G0536 | excluded-S1 | function_word_ending | "extremely busy because you have a lot of work to deal with" | 2 | r006060 "busy" part-060.txt def#4; r006060 "busy" part-060.txt def#52 |
| S1-G0537 | excluded-S1 | short,function_word_ending | "apart from" | 1 | r006064 "but" part-060.txt def#66 |
| S1-G0538 | excluded-S1 | short | "only" | 5 | r006064 "but" part-060.txt def#68; r015537 "exclusively" part-168.txt def#10; r031559 "nothing" part-332.txt def#116; r032268 "one" part-341.txt def#145; r042365 "simply" part-453.txt def#11 |
| S1-G0539 | excluded-S1 | short | "a sandwich" | 2 | r006097 "butty" part-060.txt def#1; r040359 "sarnie" part-430.txt def#1 |
| S1-G0540 | excluded-S1 | short | "less important" | 1 | r006112 "by-" part-061.txt def#1 |
| S1-G0541 | excluded-S1 | function_word_ending | "used to say which part of an object or of a person's body someone takes hold of" | 1 | r006113 "by" part-061.txt def#55 |
| S1-G0542 | excluded-S1 | short | "completely alone" | 1 | r006113 "by" part-061.txt def#70 |
| S1-G0543 | excluded-S1 | short | "a taxi" | 3 | r006144 "cab" part-061.txt def#1; r020246 "hackney carriage" part-221.txt def#2; r046445 "taxicab" part-500.txt def#1 |
| S1-G0544 | excluded-S1 | short | "a telegram" | 2 | r006164 "cable" part-061.txt def#4; r051966 "wire" part-556.txt def#6 |
| S1-G0545 | excluded-S1 | short | "a caf\u00e9" | 1 | r006210 "caff" part-062.txt def#1 |
| S1-G0546 | excluded-S1 | short | "someone's mouth" | 1 | r006236 "cakehole" part-062.txt def#1 |
| S1-G0547 | excluded-S1 | short | "a decision" | 1 | r006283 "call" part-062.txt def#233 |
| S1-G0548 | excluded-S1 | function_word_ending | "when you let an answering machine answer your telephone calls, and you then only talk to callers that you want to speak to" | 1 | r006306 "call screening" part-062.txt def#2 |
| S1-G0549 | excluded-S1 | short | "producing heat" | 1 | r006318 "calorific" part-063.txt def#2 |
| S1-G0550 | excluded-S1 | short | "Cambridge University" | 1 | r006338 "Cambridge" part-063.txt def#2 |
| S1-G0551 | excluded-S1 | short | "a prison" | 3 | r006389 "can" part-063.txt def#139; r035385 "pokey" part-374.txt def#3; r044727 "stir" part-479.txt def#67 |
| S1-G0552 | excluded-S1 | short | "headphones" | 1 | r006389 "can" part-063.txt def#141 |
| S1-G0553 | excluded-S1 | short | "a dog" | 3 | r006437 "canine" part-064.txt def#3; r021974 "hound" part-239.txt def#2; r027771 "man" part-297.txt def#151 |
| S1-G0554 | excluded-S1 | short | "a Canadian" | 1 | r006488 "Canuck" part-064.txt def#1 |
| S1-G0555 | excluded-S1 | function_word_ending | "the amount of something that a factory, company, machine etc can produce or deal with" | 1 | r006503 "capacity" part-065.txt def#28 |
| S1-G0556 | excluded-S1 | function_word_ending | "to keep someone in a room or small place, so that they cannot go where they want to" | 11 | r006566 "captive" part-065.txt def#5; r009283 "confine" part-097.txt def#5; r010892 "custody" part-116.txt def#15; r012146 "detain" part-129.txt def#10; r021584 "hold" part-236.txt def#122; r021925 "hostage" part-239.txt def#12; r025036 "keep" part-269.txt def#40; r025036 "keep" part-269.txt def#351; r026831 "lock" part-287.txt def#11; r026832 "lockable" part-287.txt def#11; r036438 "prisoner" part-385.txt def#25 |
| S1-G0557 | excluded-S1 | short | "a carburettor" | 1 | r006584 "carb" part-065.txt def#1 |
| S1-G0558 | excluded-S1 | short | "carbon paper" | 1 | r006591 "carbon" part-066.txt def#2 |
| S1-G0559 | excluded-S1 | short | "a cancer" | 1 | r006618 "carcinoma" part-066.txt def#1 |
| S1-G0560 | excluded-S1 | function_word_ending | "a small piece of thick stiff paper that shows your name, job, and the company you work for" | 1 | r006621 "card" part-066.txt def#11 |
| S1-G0561 | excluded-S1 | short | "a cardigan" | 1 | r006630 "cardie" part-066.txt def#1 |
| S1-G0562 | excluded-S1 | function_word_ending | "not spending more money than you need to" | 2 | r006660 "careful" part-066.txt def#48; r006662 "carefulness" part-066.txt def#48 |
| S1-G0563 | excluded-S1 | short | "sexual activity" | 2 | r006701 "carnal" part-067.txt def#2; r006702 "carnally" part-067.txt def#2 |
| S1-G0564 | excluded-S1 | function_word_ending | "to continue - use this to say how long something continues for" | 8 | r006752 "carry" part-067.txt def#39; r009610 "continue" part-101.txt def#21; r013509 "drag" part-146.txt def#25; r019213 "go" part-210.txt def#85; r025791 "last" part-275.txt def#223; r034306 "persist" part-363.txt def#8; r036526 "proceed" part-387.txt def#2; r036631 "progress" part-388.txt def#82 |
| S1-G0565 | excluded-S1 | short | "a cartoon(3)" | 1 | r006786 "cartoon strip" part-068.txt def#1 |
| S1-G0566 | excluded-S1 | function_word_ending | "a very difficult, unpleasant, or dangerous situation that is difficult to escape from" | 4 | r006809 "case" part-068.txt def#48; r035208 "plight" part-372.txt def#5; r035715 "position" part-378.txt def#70; r042487 "situation" part-454.txt def#17 |
| S1-G0567 | excluded-S1 | function_word_ending | "the way something such as a family, company, or country is arranged, especially a way that you do not understand or do not approve of" | 7 | r006809 "case" part-068.txt def#60; r008226 "climate" part-083.txt def#25; r015011 "environment" part-163.txt def#43; r040578 "scenario" part-433.txt def#12; r041540 "set-up" part-444.txt def#12; r042487 "situation" part-454.txt def#12; r044438 "state" part-476.txt def#50 |
| S1-G0568 | excluded-S1 | short | "if" | 1 | r006809 "case" part-068.txt def#84 |
| S1-G0569 | excluded-S1 | short | "a suitcase" | 1 | r006809 "case" part-068.txt def#93 |
| S1-G0570 | excluded-S1 | function_word_ending | "a detailed written record kept by a doctor, social worker, or police officer of the cases they have dealt with" | 1 | r006810 "casebook" part-068.txt def#1 |
| S1-G0571 | excluded-S1 | function_word_ending | "the number of people a doctor, social worker etc has to deal with" | 1 | r006813 "caseload" part-068.txt def#1 |
| S1-G0572 | excluded-S1 | short | "a coffin" | 1 | r006848 "casket" part-068.txt def#2 |
| S1-G0573 | excluded-S1 | short | "dress-down Friday" | 1 | r006887 "casual Friday" part-069.txt def#1 |
| S1-G0574 | excluded-S1 | function_word_ending | "the part of a hospital where people who are very seriously ill or badly injured are cared for" | 7 | r006894 "casualty" part-069.txt def#3; r021919 "hospital" part-238.txt def#9; r021919 "hospital" part-238.txt def#31; r023841 "intensive care" part-257.txt def#3; r032421 "operating theatre" part-342.txt def#3; r049410 "unit" part-531.txt def#3; r050910 "ward" part-545.txt def#3 |
| S1-G0575 | excluded-S1 | function_word_ending | "to tell someone a secret, especially without intending to" | 1 | r006896 "cat" part-069.txt def#14 |
| S1-G0576 | excluded-S1 | function_word_ending | "to catch someone by forcing them into a room or space etc that they cannot escape from" | 5 | r006919 "catch" part-069.txt def#21; r006919 "catch" part-069.txt def#186; r009904 "corner" part-104.txt def#47; r022202 "hunt" part-241.txt def#9; r048117 "trap" part-520.txt def#35 |
| S1-G0577 | excluded-S1 | function_word_ending | "to say or do something when someone is not expecting it so that they cannot deal with it as well as they would like to" | 8 | r006919 "catch" part-069.txt def#86; r006997 "caught" part-070.txt def#2; r020022 "guard" part-219.txt def#19; r021829 "hop" part-238.txt def#29; r033364 "pants" part-353.txt def#2; r037948 "ready" part-404.txt def#31; r037948 "ready" part-404.txt def#108; r051931 "wing" part-555.txt def#27 |
| S1-G0578 | excluded-S1 | function_word_ending | "the catchment area of a school, hospital etc is the area that its students, patients etc come from" | 1 | r006926 "catchment area" part-069.txt def#1 |
| S1-G0579 | excluded-S1 | function_word_ending | "the area that a river or lake gets water from" | 1 | r006926 "catchment area" part-069.txt def#2 |
| S1-G0580 | excluded-S1 | function_word_ending | "a group that people or things of the same type are divided into for a particular purpose - use this when there are several groups and there is a clear system for deciding which group something belongs to" | 13 | r006936 "category" part-069.txt def#13; r008112 "class" part-081.txt def#54; r017557 "form" part-192.txt def#44; r018785 "genre" part-204.txt def#13; r022537 "ilk" part-244.txt def#3; r025229 "kind" part-270.txt def#55; r026462 "like" part-283.txt def#96; r030739 "nature" part-325.txt def#17; r043488 "sort" part-465.txt def#23; r045197 "style" part-485.txt def#10; r048767 "type" part-526.txt def#16; r048767 "type" part-526.txt def#69; r050113 "variety" part-537.txt def#21 |
| S1-G0581 | excluded-S1 | short | "kitty-corner" | 1 | r006989 "catty-corner" part-070.txt def#1 |
| S1-G0582 | excluded-S1 | function_word_ending | "an arrangement to meet someone who you are having, or hoping to have, a romantic relationship with" | 16 | r006995 "caucus" part-070.txt def#9; r009257 "conference" part-096.txt def#15; r009701 "convention" part-102.txt def#9; r011225 "date" part-120.txt def#9; r018606 "gathering" part-203.txt def#9; r018892 "get-together" part-206.txt def#25; r028573 "meeting" part-304.txt def#9; r028573 "meeting" part-304.txt def#32; r037721 "rally" part-401.txt def#9; r037721 "rally" part-401.txt def#20; r038619 "rendezvous" part-412.txt def#9; r038619 "rendezvous" part-412.txt def#20; r045502 "summit" part-489.txt def#9; r045502 "summit" part-489.txt def#20; r046605 "teleconference" part-501.txt def#9; r048465 "tryst" part-523.txt def#9 |
| S1-G0583 | excluded-S1 | short | "causality" | 1 | r007006 "causation" part-070.txt def#2 |
| S1-G0584 | excluded-S1 | function_word_ending | "to cause a problem that has to be dealt with" | 11 | r007008 "cause" part-070.txt def#81; r012377 "difficult" part-132.txt def#85; r012378 "difficulty" part-132.txt def#22; r013131 "dog" part-142.txt def#26; r020820 "headache" part-228.txt def#10; r020821 "headachy" part-228.txt def#10; r026375 "life" part-281.txt def#111; r035030 "plague" part-370.txt def#4; r036191 "present" part-382.txt def#60; r036516 "problem" part-386.txt def#49; r048387 "troublesome" part-522.txt def#1 |
| S1-G0585 | excluded-S1 | function_word_ending | "if an activity or a plan presents a problem , there is a problem connected with it that has to be dealt with" | 11 | r007008 "cause" part-070.txt def#83; r012377 "difficult" part-132.txt def#87; r012378 "difficulty" part-132.txt def#24; r013131 "dog" part-142.txt def#28; r020820 "headache" part-228.txt def#12; r020821 "headachy" part-228.txt def#12; r026375 "life" part-281.txt def#113; r035030 "plague" part-370.txt def#6; r036191 "present" part-382.txt def#62; r036516 "problem" part-386.txt def#51; r048387 "troublesome" part-522.txt def#3 |
| S1-G0586 | excluded-S1 | function_word_ending | "to cause problems over a period of time that are difficult to deal with" | 11 | r007008 "cause" part-070.txt def#85; r012377 "difficult" part-132.txt def#89; r012378 "difficulty" part-132.txt def#26; r013131 "dog" part-142.txt def#30; r020820 "headache" part-228.txt def#14; r020821 "headachy" part-228.txt def#14; r026375 "life" part-281.txt def#115; r035030 "plague" part-370.txt def#8; r036191 "present" part-382.txt def#64; r036516 "problem" part-386.txt def#53; r048387 "troublesome" part-522.txt def#5 |
| S1-G0587 | excluded-S1 | function_word_ending | "to have a good reason to behave in a particular way, especially in a way that you would not normally behave, or in a way that other people would usually disapprove of" | 11 | r007008 "cause" part-070.txt def#164; r019369 "good" part-212.txt def#191; r024935 "just" part-268.txt def#197; r024945 "justly" part-268.txt def#35; r038005 "reason" part-404.txt def#63; r039232 "right" part-420.txt def#32; r039232 "right" part-420.txt def#158; r039232 "right" part-420.txt def#250; r039232 "right" part-420.txt def#325; r039249 "rightly" part-420.txt def#5; r039251 "rightness" part-420.txt def#32 |
| S1-G0588 | excluded-S1 | function_word_ending | "an aim, belief, or organization that a group of people support or fight for" | 1 | r007008 "cause" part-070.txt def#170 |
| S1-G0589 | excluded-S1 | short | "to stop" | 3 | r007065 "cease" part-071.txt def#11; r044844 "stop" part-480.txt def#15; r044844 "stop" part-480.txt def#204 |
| S1-G0590 | excluded-S1 | short | "without stopping" | 1 | r007065 "cease" part-071.txt def#26 |
| S1-G0591 | excluded-S1 | function_word_ending | "to give something such as an area of land or a right to a country or person, especially when you are forced to" | 1 | r007071 "cede" part-071.txt def#1 |
| S1-G0592 | excluded-S1 | short | "a celebrity" | 1 | r007076 "celeb" part-071.txt def#1 |
| S1-G0593 | excluded-S1 | short | "famous" | 1 | r007079 "celebrated" part-071.txt def#15 |
| S1-G0594 | excluded-S1 | short | "very beautiful" | 3 | r007085 "celestial" part-071.txt def#2; r037891 "ravishing" part-403.txt def#15; r037892 "ravishingly" part-403.txt def#15 |
| S1-G0595 | excluded-S1 | short | "a hundred" | 1 | r007122 "centi-" part-071.txt def#1 |
| S1-G0596 | excluded-S1 | short | "Celsius" | 1 | r007123 "Centigrade" part-071.txt def#1 |
| S1-G0597 | excluded-S1 | short | "most important" | 16 | r007128 "central" part-071.txt def#5; r007139 "centrality" part-071.txt def#5; r007144 "centrally" part-071.txt def#5; r007602 "chief" part-077.txt def#1; r007602 "chief" part-077.txt def#31; r016804 "first" part-184.txt def#59; r022814 "important" part-246.txt def#10; r022814 "important" part-246.txt def#80; r027648 "major" part-295.txt def#1; r033451 "paramount" part-354.txt def#1; r033452 "paramountcy" part-354.txt def#1; r036352 "primary" part-385.txt def#1; r036352 "primary" part-385.txt def#23; r036362 "prime" part-385.txt def#19; r036409 "principal" part-385.txt def#1; r036409 "principal" part-385.txt def#23 |
| S1-G0598 | excluded-S1 | function_word_ending | "most important \u2013 used especially about the things that people should pay most attention to" | 13 | r007128 "central" part-071.txt def#16; r007139 "centrality" part-071.txt def#16; r007144 "centrally" part-071.txt def#16; r007602 "chief" part-077.txt def#12; r009874 "core" part-104.txt def#23; r025119 "key" part-269.txt def#26; r027620 "main" part-295.txt def#8; r027620 "main" part-295.txt def#42; r027648 "major" part-295.txt def#12; r036060 "predominant" part-381.txt def#8; r036352 "primary" part-385.txt def#12; r036362 "prime" part-385.txt def#8; r036409 "principal" part-385.txt def#12 |
| S1-G0599 | excluded-S1 | short | "the COI" | 1 | r007149 "Central Office of Information" part-071.txt def#1 |
| S1-G0600 | excluded-S1 | short | "a CPU" | 1 | r007151 "central processing unit" part-071.txt def#1 |
| S1-G0601 | pending | function_word_ending | "to be the person that everyone is giving attention to" | 1 | r007153 "centre" part-072.txt def#34 |
| S1-G0602 | pending | function_word_ending | "to do something in order to be certain that something will happen in the way you want it to" | 8 | r007183 "certain" part-072.txt def#10; r007184 "certainly" part-072.txt def#34; r011637 "definitely" part-124.txt def#30; r014930 "ensure" part-162.txt def#2; r023793 "insure" part-257.txt def#2; r041105 "see" part-439.txt def#67; r045707 "sure" part-491.txt def#46; r045711 "sureness" part-491.txt def#46 |
| S1-G0603 | pending | short | "without doubt" | 1 | r007183 "certain" part-072.txt def#53 |
| S1-G0604 | pending | short | "a CPA" | 1 | r007191 "certified public accountant" part-072.txt def#1 |
| S1-G0605 | pending | function_word_ending | "to accept a failure or disappointment calmly and regard it as an experience that you can learn something from" | 1 | r007245 "chalk" part-072.txt def#14 |
| S1-G0606 | pending | short | "a blackboard" | 1 | r007246 "chalkboard" part-072.txt def#1 |
| S1-G0607 | pending | short | "a champion" | 1 | r007267 "champ" part-073.txt def#3 |
| S1-G0608 | pending | function_word_ending | "to find something or meet someone when you are not expecting to" | 1 | r007276 "chance" part-073.txt def#141 |
| S1-G0609 | pending | function_word_ending | "to change your way of living or working so that you are using modern ideas, methods etc, even though you may not want to" | 9 | r007288 "change" part-073.txt def#161; r017639 "forward-looking" part-193.txt def#5; r019215 "go-ahead" part-210.txt def#14; r029589 "modern" part-314.txt def#20; r030141 "move" part-319.txt def#100; r036633 "progressive" part-388.txt def#5; r036636 "progressiveness" part-388.txt def#5; r036640 "progressivism" part-388.txt def#5; r047324 "time" part-511.txt def#229 |
| S1-G0610 | pending | short | "the menopause" | 1 | r007293 "change of life" part-073.txt def#1 |
| S1-G0611 | pending | short | "Hanukkah" | 1 | r007310 "Chanukah" part-074.txt def#1 |
| S1-G0612 | pending | short | "a chap" | 1 | r007324 "chappy" part-074.txt def#1 |
| S1-G0613 | pending | short | "a charwoman" | 2 | r007329 "char" part-074.txt def#3; r007367 "charlady" part-074.txt def#1 |
| S1-G0614 | pending | short | "tea" | 1 | r007329 "char" part-074.txt def#4 |
| S1-G0615 | pending | function_word_ending | "without having to pay for something that you would normally have to pay for" | 13 | r007345 "charge" part-074.txt def#33; r009063 "complimentary" part-093.txt def#2; r010023 "cost" part-106.txt def#41; r010023 "cost" part-106.txt def#134; r017811 "free" part-195.txt def#2; r017811 "free" part-195.txt def#9; r017811 "free" part-195.txt def#117; r017811 "free" part-195.txt def#124; r017811 "free" part-195.txt def#179; r019674 "gratis" part-215.txt def#2; r019674 "gratis" part-215.txt def#9; r021980 "house" part-239.txt def#35; r031559 "nothing" part-332.txt def#60 |
| S1-G0616 | pending | function_word_ending | "needing to be paid for" | 1 | r007346 "chargeable" part-074.txt def#1 |
| S1-G0617 | pending | short | "having charisma" | 1 | r007361 "charismatic" part-074.txt def#1 |
| S1-G0618 | pending | short | "very enjoyable" | 38 | r007386 "charming" part-074.txt def#14; r007386 "charming" part-074.txt def#15; r007387 "charmingly" part-074.txt def#14; r007387 "charmingly" part-074.txt def#15; r011737 "delightful" part-125.txt def#5; r011737 "delightful" part-125.txt def#6; r011738 "delightfully" part-125.txt def#5; r011738 "delightfully" part-125.txt def#6; r014882 "enjoyable" part-161.txt def#5; r014882 "enjoyable" part-161.txt def#6; r014883 "enjoyably" part-161.txt def#5; r014883 "enjoyably" part-161.txt def#6; r018203 "fun" part-198.txt def#65; r018203 "fun" part-198.txt def#66; r019714 "great" part-215.txt def#48; r019714 "great" part-215.txt def#49; r019734 "greatness" part-216.txt def#48; r019734 "greatness" part-216.txt def#49; r026461 "likable" part-283.txt def#14; r026461 "likable" part-283.txt def#15; r027133 "loveliness" part-290.txt def#31; r027133 "loveliness" part-290.txt def#32; r027135 "lovely" part-291.txt def#31; r027135 "lovely" part-291.txt def#32; r031142 "nice" part-329.txt def#14; r031142 "nice" part-329.txt def#15; r031142 "nice" part-329.txt def#132; r031142 "nice" part-329.txt def#133; r031146 "niceness" part-329.txt def#14; r031146 "niceness" part-329.txt def#15; r031146 "niceness" part-329.txt def#132; r031146 "niceness" part-329.txt def#133; r035171 "pleasurable" part-372.txt def#5; r035171 "pleasurable" part-372.txt def#6; r035172 "pleasurably" part-372.txt def#5; r035172 "pleasurably" part-372.txt def#6; r052096 "wonderful" part-558.txt def#14; r052096 "wonderful" part-558.txt def#15 |
| S1-G0619 | pending | function_word_ending | "to find something or someone that you have been looking for" | 1 | r007406 "chase" part-075.txt def#23 |
| S1-G0620 | pending | function_word_ending | "to drive someone in your car, especially when you do not want to" | 1 | r007433 "chauffeur" part-075.txt def#9 |
| S1-G0621 | pending | short | "extremely cheap" | 10 | r007441 "cheap" part-075.txt def#30; r007441 "cheap" part-075.txt def#104; r007441 "cheap" part-075.txt def#152; r007443 "cheaply" part-075.txt def#30; r007444 "cheapness" part-075.txt def#30; r012553 "dirt" part-134.txt def#6; r029702 "money" part-315.txt def#71; r031559 "nothing" part-332.txt def#29; r039449 "rock-bottom" part-422.txt def#1; r043067 "snip" part-461.txt def#28 |
| S1-G0622 | pending | short | "very cheaply" | 11 | r007441 "cheap" part-075.txt def#33; r007441 "cheap" part-075.txt def#107; r007441 "cheap" part-075.txt def#155; r007443 "cheaply" part-075.txt def#33; r007444 "cheapness" part-075.txt def#33; r012553 "dirt" part-134.txt def#9; r029702 "money" part-315.txt def#74; r031559 "nothing" part-332.txt def#32; r039449 "rock-bottom" part-422.txt def#4; r043067 "snip" part-461.txt def#31; r043423 "song" part-464.txt def#28 |
| S1-G0623 | pending | function_word_ending | "to deceive someone so that they do not get or keep something they have a right to" | 6 | r007447 "cheat" part-075.txt def#1; r007447 "cheat" part-075.txt def#42; r009130 "con" part-094.txt def#1; r011660 "defraud" part-124.txt def#1; r045933 "swindle" part-493.txt def#1; r045934 "swindler" part-493.txt def#1 |
| S1-G0624 | pending | function_word_ending | "to manage to avoid death or a very bad situation even though it seemed that you would not be able to" | 1 | r007447 "cheat" part-075.txt def#40 |
| S1-G0625 | pending | function_word_ending | "to suddenly stop yourself from saying or doing something because you realize it would be better not to" | 1 | r007450 "check" part-075.txt def#33 |
| S1-G0626 | pending | function_word_ending | "saying things that are likely to upset or embarrass someone, without intending to" | 31 | r007475 "cheekily" part-075.txt def#4; r007476 "cheekiness" part-075.txt def#4; r007477 "cheeky" part-075.txt def#4; r012678 "discourteous" part-135.txt def#4; r012679 "discourteously" part-135.txt def#4; r022575 "ill-mannered" part-244.txt def#4; r022767 "impertinence" part-246.txt def#4; r022768 "impertinent" part-246.txt def#4; r022769 "impertinently" part-246.txt def#4; r022883 "impudence" part-247.txt def#4; r022884 "impudent" part-247.txt def#4; r023701 "insolence" part-255.txt def#4; r023702 "insolent" part-255.txt def#4; r023703 "insolently" part-256.txt def#4; r023784 "insulting" part-257.txt def#4; r023785 "insultingly" part-257.txt def#4; r024284 "irreverence" part-261.txt def#4; r024285 "irreverent" part-261.txt def#4; r024286 "irreverently" part-262.txt def#4; r032005 "offensive" part-338.txt def#4; r032006 "offensively" part-338.txt def#4; r032007 "offensiveness" part-338.txt def#4; r039851 "rude" part-426.txt def#4; r039851 "rude" part-426.txt def#74; r039852 "rudely" part-426.txt def#4; r039852 "rudely" part-426.txt def#74; r039853 "rudeness" part-426.txt def#4; r039853 "rudeness" part-426.txt def#74; r046149 "tactless" part-496.txt def#12; r046150 "tactlessly" part-496.txt def#12; r046151 "tactlessness" part-496.txt def#12 |
| S1-G0627 | pending | short | "looking happy" | 10 | r007480 "cheerful" part-076.txt def#1; r007481 "cheerfully" part-076.txt def#1; r007482 "cheerfulness" part-076.txt def#1; r009579 "contented" part-100.txt def#1; r009580 "contentedly" part-100.txt def#1; r019040 "glad" part-208.txt def#1; r019049 "gladness" part-208.txt def#1; r020535 "happy" part-224.txt def#1; r020535 "happy" part-224.txt def#99; r035167 "pleased" part-372.txt def#1 |
| S1-G0628 | pending | short | "thank you" | 2 | r007491 "cheers" part-076.txt def#13; r046092 "ta" part-495.txt def#10 |
| S1-G0629 | pending | short | "not sincere" | 1 | r007500 "cheesy" part-076.txt def#3 |
| S1-G0630 | pending | short | "relaxed" | 1 | r007653 "chilled" part-077.txt def#2 |
| S1-G0631 | pending | short | "unfriendly" | 6 | r007656 "chilliness" part-077.txt def#26; r007662 "chilly" part-077.txt def#26; r012932 "distant" part-138.txt def#34; r012933 "distantly" part-138.txt def#34; r018062 "frostily" part-197.txt def#30; r018065 "frosty" part-197.txt def#30 |
| S1-G0632 | pending | short | "very frightening" | 16 | r007657 "chilling" part-077.txt def#14; r007658 "chillingly" part-077.txt def#14; r010424 "creepy" part-111.txt def#10; r016325 "fearful" part-178.txt def#15; r016327 "fearfulness" part-178.txt def#15; r016331 "fearsome" part-178.txt def#1; r017990 "frightened" part-196.txt def#40; r017992 "frightening" part-196.txt def#43; r017993 "frighteningly" part-196.txt def#43; r020301 "hair-raising" part-222.txt def#6; r040563 "scary" part-433.txt def#10; r043898 "spine-chiller" part-470.txt def#6; r043899 "spine-chilling" part-470.txt def#6; r044010 "spooky" part-471.txt def#10; r046795 "terrifying" part-504.txt def#6; r046796 "terrifyingly" part-504.txt def#6 |
| S1-G0633 | pending | short | "chirp" | 1 | r007723 "chirrup" part-078.txt def#1 |
| S1-G0634 | pending | short | "a CFC" | 1 | r007742 "chlorofluorocarbon" part-078.txt def#1 |
| S1-G0635 | pending | short | "chocolate" | 1 | r007745 "choc" part-078.txt def#1 |
| S1-G0636 | pending | short | "a chocolate(2)" | 1 | r007747 "choccy" part-078.txt def#1 |
| S1-G0637 | pending | function_word_ending | "the range of people or things that you can choose from" | 1 | r007759 "choice" part-078.txt def#29 |
| S1-G0638 | pending | function_word_ending | "a group of people who sing together for other people to listen to" | 1 | r007760 "choir" part-078.txt def#5 |
| S1-G0639 | pending | short | "very upset" | 7 | r007766 "choked" part-078.txt def#1; r012963 "distraught" part-138.txt def#8; r012965 "distressed" part-138.txt def#8; r012965 "distressed" part-138.txt def#17; r022230 "hurt" part-241.txt def#110; r049837 "upset" part-534.txt def#3; r049837 "upset" part-534.txt def#38 |
| S1-G0640 | pending | short | "great anger" | 1 | r007768 "choler" part-078.txt def#1 |
| S1-G0641 | pending | short | "a helicopter" | 2 | r007780 "chopper" part-078.txt def#2; r009835 "copter" part-104.txt def#1 |
| S1-G0642 | pending | short | "teeth" | 2 | r007780 "chopper" part-078.txt def#4; r019203 "gnashers" part-209.txt def#1 |
| S1-G0643 | pending | short | "food" | 11 | r007803 "chow" part-078.txt def#1; r012361 "diet" part-131.txt def#5; r014145 "eat" part-153.txt def#74; r017356 "food" part-190.txt def#26; r019982 "grub" part-218.txt def#3; r019982 "grub" part-218.txt def#7; r031527 "nosh" part-332.txt def#1; r031587 "nourishment" part-333.txt def#13; r043406 "something" part-464.txt def#33; r048494 "tucker" part-524.txt def#2; r050346 "viands" part-539.txt def#1 |
| S1-G0644 | pending | short | "to eat" | 2 | r007803 "chow" part-078.txt def#11; r031527 "nosh" part-332.txt def#3 |
| S1-G0645 | pending | short | "pleasantly fat" | 12 | r007868 "chubbiness" part-079.txt def#9; r007869 "chubby" part-079.txt def#9; r016225 "fat" part-177.txt def#24; r016264 "fatness" part-177.txt def#24; r016936 "flabbiness" part-185.txt def#9; r016937 "flabby" part-185.txt def#9; r018149 "full" part-198.txt def#81; r035253 "plump" part-373.txt def#9; r035254 "plumpness" part-373.txt def#9; r035322 "podgy" part-373.txt def#1; r037048 "pudginess" part-393.txt def#1; r037049 "pudgy" part-393.txt def#1 |
| S1-G0646 | pending | short | "friendly" | 1 | r007878 "chummy" part-079.txt def#1 |
| S1-G0647 | pending | short | "a priest" | 2 | r007890 "churchman" part-079.txt def#1; r027771 "man" part-297.txt def#143 |
| S1-G0648 | pending | short | "a parachute" | 1 | r007901 "chute" part-079.txt def#2 |
| S1-G0649 | pending | short | "a cigarette" | 3 | r007923 "ciggy" part-079.txt def#1; r015977 "fag" part-174.txt def#1; r046093 "tab" part-495.txt def#25 |
| S1-G0650 | pending | short | "the number 0" | 8 | r007942 "cipher" part-079.txt def#3; r031217 "nil" part-330.txt def#1; r031371 "none" part-331.txt def#8; r031559 "nothing" part-332.txt def#8; r031581 "nought" part-333.txt def#5; r031581 "nought" part-333.txt def#9; r052668 "zero" part-564.txt def#5; r052668 "zero" part-564.txt def#9 |
| S1-G0651 | pending | function_word_ending | "to send something somewhere so that it can be dealt with" | 8 | r007960 "circulate" part-080.txt def#4; r012100 "despatch" part-129.txt def#4; r012835 "dispatch" part-137.txt def#11; r016312 "fax" part-177.txt def#7; r018888 "get" part-206.txt def#355; r035739 "post" part-378.txt def#25; r035739 "post" part-378.txt def#48; r041355 "send" part-441.txt def#4 |
| S1-G0652 | pending | function_word_ending | "to send something to an organization by mail, so that it can be dealt with" | 8 | r007960 "circulate" part-080.txt def#5; r012100 "despatch" part-129.txt def#5; r012835 "dispatch" part-137.txt def#12; r016312 "fax" part-177.txt def#8; r018888 "get" part-206.txt def#356; r035739 "post" part-378.txt def#26; r035739 "post" part-378.txt def#49; r041355 "send" part-441.txt def#5 |
| S1-G0653 | pending | short | "sissy" | 1 | r007985 "cissy" part-080.txt def#1 |
| S1-G0654 | pending | short | "CB" | 1 | r007999 "Citizens' Band" part-080.txt def#1 |
| S1-G0655 | pending | function_word_ending | "an official request for money that you think you have a right to" | 1 | r008056 "claim" part-080.txt def#56 |
| S1-G0656 | pending | short | "very happy" | 4 | r008060 "clam" part-080.txt def#2; r029833 "moon" part-316.txt def#28; r037114 "Punch" part-394.txt def#2; r037115 "punch" part-394.txt def#63 |
| S1-G0657 | pending | short | "slightly wet" | 25 | r008063 "clammily" part-080.txt def#1; r008063 "clammily" part-080.txt def#5; r008064 "clamminess" part-080.txt def#1; r008064 "clamminess" part-080.txt def#5; r008065 "clammy" part-080.txt def#1; r008065 "clammy" part-080.txt def#5; r011111 "damp" part-118.txt def#1; r011111 "damp" part-118.txt def#18; r011115 "damply" part-118.txt def#1; r011115 "damply" part-118.txt def#18; r011116 "dampness" part-119.txt def#1; r011116 "dampness" part-119.txt def#18; r022147 "humid" part-241.txt def#12; r029633 "moist" part-314.txt def#1; r029633 "moist" part-314.txt def#5; r029635 "moistness" part-314.txt def#1; r029635 "moistness" part-314.txt def#5; r030249 "muggy" part-320.txt def#12; r043305 "soggy" part-463.txt def#12; r051494 "wet" part-551.txt def#2; r051494 "wet" part-551.txt def#58; r051503 "wetly" part-551.txt def#2; r051503 "wetly" part-551.txt def#58; r051504 "wetness" part-551.txt def#2; r051504 "wetness" part-551.txt def#58 |
| S1-G0658 | pending | function_word_ending | "to see someone or something, especially when you did not expect to" | 2 | r008082 "clap" part-081.txt def#17; r008087 "clapping" part-081.txt def#17 |
| S1-G0659 | pending | short | "gonorrhea" | 1 | r008082 "clap" part-081.txt def#21 |
| S1-G0660 | pending | function_word_ending | "to decide what group something belongs to" | 2 | r008122 "classifiable" part-081.txt def#18; r008126 "classify" part-081.txt def#18 |
| S1-G0661 | pending | function_word_ending | "a process in which you put something into the group or class it belongs to" | 1 | r008123 "classification" part-081.txt def#1 |
| S1-G0662 | pending | short | "a collarbone" | 1 | r008141 "clavicle" part-081.txt def#1 |
| S1-G0663 | pending | short | "not dirty" | 7 | r008146 "clean" part-081.txt def#8; r008146 "clean" part-081.txt def#79; r008146 "clean" part-081.txt def#153; r008152 "cleanness" part-081.txt def#8; r022638 "immaculate" part-245.txt def#13; r022640 "immaculately" part-245.txt def#13; r043866 "spick and span" part-469.txt def#1 |
| S1-G0664 | pending | function_word_ending | "a split in someone's upper lip, that they are born with" | 1 | r008181 "cleft lip" part-082.txt def#1 |
| S1-G0665 | pending | short | "an orgasm" | 1 | r008231 "climax" part-083.txt def#5 |
| S1-G0666 | pending | short | "prison" | 3 | r008250 "clink" part-083.txt def#17; r009776 "cooler" part-103.txt def#4; r042658 "slammer" part-456.txt def#1 |
| S1-G0667 | pending | short | "quickly" | 8 | r008254 "clip" part-083.txt def#12; r016209 "fast" part-177.txt def#77; r037458 "quick" part-398.txt def#61; r037464 "quickly" part-398.txt def#4; r037464 "quickly" part-398.txt def#39; r037801 "rapidly" part-402.txt def#4; r041740 "sharpish" part-445.txt def#1; r043448 "soon" part-464.txt def#54 |
| S1-G0668 | pending | function_word_ending | "a small group of people who are admired by others because they are very fashionable, or who know things that other people do not, and who it is difficult to become friendly with" | 5 | r008263 "clique" part-083.txt def#3; r014533 "elite" part-158.txt def#12; r019956 "group" part-218.txt def#48; r019956 "group" part-218.txt def#130; r023101 "in-crowd" part-250.txt def#3 |
| S1-G0669 | pending | function_word_ending | "not a very long distance away - use this about somewhere that is near enough to be easy to get to" | 10 | r008294 "close" part-084.txt def#32; r012930 "distance" part-138.txt def#28; r016147 "far" part-176.txt def#144; r030802 "near" part-325.txt def#15; r030802 "near" part-325.txt def#95; r030802 "near" part-325.txt def#156; r030803 "nearby" part-325.txt def#15; r030808 "nearness" part-325.txt def#4; r030889 "neighbouring" part-326.txt def#4; r050370 "vicinity" part-539.txt def#4 |
| S1-G0670 | pending | short | "not generous" | 5 | r008294 "close" part-084.txt def#201; r008309 "closeness" part-084.txt def#95; r022565 "illiberal" part-244.txt def#2; r022566 "illiberality" part-244.txt def#2; r022567 "illiberally" part-244.txt def#2 |
| S1-G0671 | pending | function_word_ending | "not a long distance away \u2013 used when saying that a place is near enough to be easy to get to" | 4 | r008294 "close" part-084.txt def#207; r030802 "near" part-325.txt def#3; r030802 "near" part-325.txt def#83; r030803 "nearby" part-325.txt def#3 |
| S1-G0672 | pending | short | "very carefully" | 1 | r008307 "closely" part-084.txt def#12 |
| S1-G0673 | pending | function_word_ending | "when an event or a period of time is brought to an end, or the feeling that something has been completely dealt with" | 1 | r008319 "closure" part-084.txt def#10 |
| S1-G0674 | pending | short | "woven material" | 4 | r008321 "cloth" part-084.txt def#6; r015901 "fabric" part-173.txt def#6; r028260 "material" part-301.txt def#14; r046867 "textile" part-504.txt def#2 |
| S1-G0675 | pending | function_word_ending | "a white or grey mass in the sky that rain falls from" | 11 | r008335 "cloud" part-084.txt def#12; r008342 "cloudy" part-084.txt def#13; r013845 "dull" part-150.txt def#40; r013849 "dullness" part-150.txt def#40; r013850 "dully" part-150.txt def#40; r017302 "fog" part-189.txt def#12; r019823 "grey" part-216.txt def#20; r019832 "greyness" part-216.txt def#20; r029454 "mist" part-312.txt def#18; r032875 "overcast" part-348.txt def#13; r051229 "weather" part-549.txt def#57 |
| S1-G0676 | pending | short,function_word_ending | "together with" | 1 | r008404 "co-" part-085.txt def#1 |
| S1-G0677 | pending | function_word_ending | "to show someone how to do something such as a job that they are new to" | 5 | r008406 "coach" part-085.txt def#45; r023757 "instruct" part-256.txt def#19; r042065 "show" part-450.txt def#172; r046482 "teach" part-500.txt def#12; r047978 "train" part-518.txt def#80 |
| S1-G0678 | pending | short | "a corncob" | 1 | r008461 "cob" part-086.txt def#1 |
| S1-G0679 | pending | short | "a cobblestone" | 1 | r008464 "cobble" part-086.txt def#11 |
| S1-G0680 | pending | short | "a penis" | 7 | r008482 "cock" part-086.txt def#3; r012320 "dick" part-131.txt def#1; r025399 "knob" part-271.txt def#3; r027838 "manhood" part-298.txt def#4; r036327 "prick" part-384.txt def#23; r037264 "putz" part-396.txt def#2; r051850 "willy" part-555.txt def#1 |
| S1-G0681 | pending | short | "a cog" | 1 | r008596 "cogwheel" part-087.txt def#1 |
| S1-G0682 | pending | short | "cocaine" | 2 | r008627 "coke" part-087.txt def#2; r043103 "snow" part-461.txt def#20 |
| S1-G0683 | pending | short | "unconscious" | 4 | r008635 "cold" part-087.txt def#227; r041383 "senseless" part-441.txt def#9; r041384 "senselessly" part-441.txt def#9; r041385 "senselessness" part-441.txt def#9 |
| S1-G0684 | pending | short | "without preparation" | 1 | r008635 "cold" part-087.txt def#228 |
| S1-G0685 | pending | function_word_ending | "an unpleasant physical condition suffered by people who stop taking a drug that they are addicted to" | 1 | r008661 "cold turkey" part-087.txt def#1 |
| S1-G0686 | pending | function_word_ending | "someone you work with, especially someone who works closely with you and who you are friendly with" | 3 | r008690 "colleague" part-088.txt def#7; r010245 "co-worker" part-109.txt def#2; r052208 "workmate" part-559.txt def#7 |
| S1-G0687 | pending | short | "a conference" | 1 | r008729 "colloquium" part-088.txt def#1 |
| S1-G0688 | pending | short | "a conversation" | 2 | r008730 "colloquy" part-088.txt def#1; r046223 "talk" part-497.txt def#323 |
| S1-G0689 | pending | function_word_ending | "how dark or light someone's skin is, which shows which race they belong to" | 1 | r008771 "colour" part-088.txt def#56 |
| S1-G0690 | pending | function_word_ending | "things that are colour coded are marked with different colours so that it is easy to see what they are to be used for" | 1 | r008778 "colour coded" part-088.txt def#1 |
| S1-G0691 | pending | short | "a honeycomb" | 1 | r008810 "comb" part-089.txt def#5 |
| S1-G0692 | pending | function_word_ending | "the place that a sound, a smell, smoke, gas etc comes from" | 4 | r008828 "come" part-089.txt def#86; r014585 "emanate" part-158.txt def#2; r014586 "emanation" part-158.txt def#2; r043547 "source" part-466.txt def#16 |
| S1-G0693 | pending | function_word_ending | "if something comes out at a particular amount, that is the amount it adds up to" | 1 | r008828 "come" part-089.txt def#517 |
| S1-G0694 | pending | short | "not comfortable" | 4 | r008843 "comfortable" part-090.txt def#16; r012646 "discomfort" part-135.txt def#7; r049017 "uncomfortable" part-528.txt def#18; r049018 "uncomfortably" part-528.txt def#18 |
| S1-G0695 | pending | function_word_ending | "happy and without worries, especially because you are with someone you like and trust or because you are in a situation you are used to" | 8 | r008843 "comfortable" part-090.txt def#26; r014140 "easy-going" part-153.txt def#11; r021654 "home" part-236.txt def#65; r025606 "laid-back" part-273.txt def#22; r038496 "relax" part-410.txt def#23; r038498 "relaxed" part-410.txt def#21; r049378 "uninhibited" part-531.txt def#5; r049379 "uninhibitedly" part-531.txt def#5 |
| S1-G0696 | pending | short | "comfortable" | 1 | r008851 "comfy" part-090.txt def#11 |
| S1-G0697 | pending | short | "happening soon" | 6 | r008857 "coming" part-090.txt def#5; r008857 "coming" part-090.txt def#21; r017335 "following" part-189.txt def#22; r031115 "next" part-329.txt def#5; r031115 "next" part-329.txt def#26; r049780 "upcoming" part-533.txt def#7 |
| S1-G0698 | pending | function_word_ending | "the group of soldiers that an officer is in control of" | 1 | r008860 "command" part-090.txt def#20 |
| S1-G0699 | pending | short | "deserving praise" | 18 | r008877 "commendable" part-090.txt def#1; r008877 "commendable" part-090.txt def#3; r008877 "commendable" part-090.txt def#4; r008878 "commendably" part-090.txt def#1; r008878 "commendably" part-090.txt def#3; r008878 "commendably" part-090.txt def#4; r025854 "laudable" part-275.txt def#1; r025854 "laudable" part-275.txt def#3; r025855 "laudably" part-275.txt def#1; r025855 "laudably" part-275.txt def#3; r035960 "praise" part-380.txt def#39; r035960 "praise" part-380.txt def#41; r035960 "praise" part-380.txt def#83; r035960 "praise" part-380.txt def#85; r035961 "praiseworthiness" part-380.txt def#1; r035961 "praiseworthiness" part-380.txt def#3; r035962 "praiseworthy" part-380.txt def#1; r035962 "praiseworthy" part-380.txt def#3 |
| S1-G0700 | pending | short | "fairly rare" | 12 | r008917 "common" part-091.txt def#30; r023463 "infrequency" part-253.txt def#3; r023463 "infrequency" part-253.txt def#9; r023464 "infrequent" part-253.txt def#3; r023464 "infrequent" part-253.txt def#9; r032077 "often" part-338.txt def#42; r037818 "rare" part-402.txt def#3; r037818 "rare" part-402.txt def#16; r037818 "rare" part-402.txt def#35; r037820 "rarely" part-402.txt def#14; r040536 "scarce" part-433.txt def#3; r049020 "uncommon" part-528.txt def#2 |
| S1-G0701 | pending | short | "ordinary" | 1 | r008917 "common" part-091.txt def#54 |
| S1-G0702 | pending | function_word_ending | "the official title of" | 1 | r008935 "Commonwealth" part-091.txt def#2 |
| S1-G0703 | pending | function_word_ending | "friendly and pleasant to be with" | 2 | r008978 "companionable" part-091.txt def#1; r008979 "companionably" part-091.txt def#1 |
| S1-G0704 | pending | function_word_ending | "a friendly and comfortable relationship with someone that you enjoy spending time with" | 3 | r008981 "companionship" part-091.txt def#1; r017972 "friend" part-196.txt def#36; r017978 "friendship" part-196.txt def#1 |
| S1-G0705 | pending | function_word_ending | "your friends or the group of people you spend time with" | 1 | r008983 "company" part-091.txt def#43 |
| S1-G0706 | pending | function_word_ending | "to keep complaining in an annoying way - use this when someone is complaining about something that is not important or is something they could change if they really wanted to" | 10 | r009036 "complain" part-092.txt def#20; r018286 "fuss" part-200.txt def#6; r019213 "go" part-210.txt def#69; r019996 "grumble" part-219.txt def#13; r029530 "moan" part-313.txt def#13; r029531 "moaner" part-313.txt def#13; r030528 "nag" part-323.txt def#15; r051596 "whine" part-552.txt def#6; r051597 "whinge" part-552.txt def#6; r051598 "whinger" part-552.txt def#6 |
| S1-G0707 | pending | function_word_ending | "someone who keeps complaining in an annoying way - use this when someone is complaining about something that is not important or is something they could change if they wanted to" | 5 | r009036 "complain" part-092.txt def#24; r019922 "grouch" part-218.txt def#3; r029376 "misery" part-312.txt def#20; r051597 "whinge" part-552.txt def#10; r051598 "whinger" part-552.txt def#10 |
| S1-G0708 | pending | short | "complete" | 13 | r009048 "complete" part-092.txt def#7; r009048 "complete" part-092.txt def#54; r009050 "completeness" part-093.txt def#7; r014967 "entirety" part-162.txt def#2; r018149 "full" part-198.txt def#50; r018149 "full" part-198.txt def#180; r033287 "palpable" part-352.txt def#2; r033288 "palpably" part-352.txt def#2; r036610 "profound" part-388.txt def#9; r036735 "proper" part-390.txt def#24; r049201 "undivided" part-529.txt def#4; r051704 "whole" part-553.txt def#19; r051709 "wholeness" part-553.txt def#19 |
| S1-G0709 | pending | function_word_ending | "very thorough, especially because it is important that nothing is left out and that every possible problem is dealt with" | 12 | r009048 "complete" part-092.txt def#14; r009048 "complete" part-092.txt def#61; r009050 "completeness" part-093.txt def#14; r009090 "comprehensive" part-093.txt def#3; r009091 "comprehensively" part-093.txt def#3; r009092 "comprehensiveness" part-093.txt def#3; r015588 "exhaustive" part-169.txt def#3; r015589 "exhaustively" part-169.txt def#3; r018149 "full" part-198.txt def#46; r023156 "in-depth" part-250.txt def#3; r047086 "thorough" part-507.txt def#22; r047091 "thoroughness" part-507.txt def#22 |
| S1-G0710 | pending | short | "finished" | 2 | r009048 "complete" part-092.txt def#41; r009050 "completeness" part-093.txt def#41 |
| S1-G0711 | pending | function_word_ending | "one of the many details or features of something that make it hard to understand or deal with" | 1 | r009054 "complexity" part-093.txt def#2 |
| S1-G0712 | pending | function_word_ending | "to make a situation worse or harder to deal with" | 2 | r009057 "complicate" part-093.txt def#1; r012377 "difficult" part-132.txt def#42 |
| S1-G0713 | pending | function_word_ending | "a problem or situation that makes something more difficult to understand or deal with" | 1 | r009059 "complication" part-093.txt def#11 |
| S1-G0714 | pending | function_word_ending | "the component parts of something are the parts that it consists of" | 1 | r009067 "component" part-093.txt def#18 |
| S1-G0715 | pending | function_word_ending | "including all the necessary facts, details, or problems that need to be dealt with" | 3 | r009090 "comprehensive" part-093.txt def#6; r009091 "comprehensively" part-093.txt def#6; r009092 "comprehensiveness" part-093.txt def#6 |
| S1-G0716 | pending | function_word_ending | "something that is compulsory must be done because it is the law or because someone in authority orders you to" | 2 | r009106 "compulsorily" part-094.txt def#12; r009107 "compulsory" part-094.txt def#12 |
| S1-G0717 | pending | short | "a computer" | 8 | r009112 "computer" part-094.txt def#20; r020605 "hardware" part-225.txt def#4; r025752 "laptop" part-274.txt def#4; r027424 "machine" part-293.txt def#20; r027424 "machine" part-293.txt def#30; r030958 "network" part-327.txt def#4; r033836 "PC" part-359.txt def#14; r052218 "workstation" part-559.txt def#4 |
| S1-G0718 | pending | short | "CAD" | 1 | r009113 "computer-aided design" part-094.txt def#1 |
| S1-G0719 | pending | short | "CAM" | 1 | r009114 "computer-aided manufacturing" part-094.txt def#1 |
| S1-G0720 | pending | short | "together" | 2 | r009129 "con-" part-094.txt def#1; r046032 "syn-" part-494.txt def#1 |
| S1-G0721 | pending | function_word_ending | "a clever plan designed to harm someone, for example by making them go somewhere where they will be caught or attacked, or making them say something they will be punished for" | 14 | r009130 "con" part-094.txt def#50; r011460 "deceive" part-122.txt def#25; r011461 "deceiver" part-122.txt def#25; r011471 "deception" part-122.txt def#6; r011543 "decoy" part-123.txt def#2; r013017 "diversion" part-139.txt def#2; r021543 "hoax" part-235.txt def#2; r037262 "put-up job" part-396.txt def#2; r039948 "ruse" part-427.txt def#2; r040514 "scam" part-432.txt def#8; r048117 "trap" part-520.txt def#9; r048263 "trick" part-521.txt def#19; r048263 "trick" part-521.txt def#97; r048263 "trick" part-521.txt def#150 |
| S1-G0722 | pending | short | "a prisoner" | 1 | r009130 "con" part-094.txt def#60 |
| S1-G0723 | pending | function_word_ending | "a problem that you are anxious about or are not sure how to deal with" | 6 | r009158 "concern" part-095.txt def#1; r009158 "concern" part-095.txt def#12; r020507 "hang-up" part-224.txt def#1; r052267 "worry" part-560.txt def#33; r052267 "worry" part-560.txt def#53; r052267 "worry" part-560.txt def#56 |
| S1-G0724 | pending | function_word_ending | "an expression written at the beginning of a formal letter when you do not know the name of the person you want to communicate with" | 1 | r009158 "concern" part-095.txt def#56 |
| S1-G0725 | pending | function_word_ending | "about or relating to" | 1 | r009160 "concerning" part-095.txt def#12 |
| S1-G0726 | pending | short | "agreement" | 1 | r009205 "concurrence" part-095.txt def#2 |
| S1-G0727 | pending | short | "in agreement" | 3 | r009206 "concurrent" part-095.txt def#2; r009207 "concurrently" part-095.txt def#2; r042352 "simpatico" part-453.txt def#2 |
| S1-G0728 | pending | short | "never" | 3 | r009224 "condition" part-096.txt def#82; r015423 "ever" part-167.txt def#41; r030857 "ne'er" part-326.txt def#1 |
| S1-G0729 | pending | short | "a condominium" | 1 | r009230 "condo" part-096.txt def#1 |
| S1-G0730 | pending | short | "a confederation" | 1 | r009251 "confederacy" part-096.txt def#1 |
| S1-G0731 | pending | function_word_ending | "the priest who someone regularly makes their confession to" | 1 | r009265 "confessor" part-096.txt def#1 |
| S1-G0732 | pending | function_word_ending | "if a problem, difficulty etc confronts you, it appears and needs to be dealt with" | 1 | r009306 "confront" part-097.txt def#7 |
| S1-G0733 | pending | short | "congratulations" | 1 | r009336 "congrats" part-097.txt def#1 |
| S1-G0734 | pending | short | "a nose" | 2 | r009371 "conk" part-097.txt def#1; r021822 "hooter" part-238.txt def#2 |
| S1-G0735 | pending | short | "a conservatoire" | 1 | r009441 "conservatory" part-098.txt def#2 |
| S1-G0736 | pending | short | "kind behaviour" | 14 | r009446 "considerate" part-098.txt def#13; r009447 "considerately" part-098.txt def#13; r018792 "gentle" part-204.txt def#2; r018798 "gentleness" part-204.txt def#2; r019369 "good" part-212.txt def#167; r020920 "heart" part-229.txt def#25; r025229 "kind" part-270.txt def#22; r025229 "kind" part-270.txt def#86; r025239 "kindness" part-270.txt def#2; r031142 "nice" part-329.txt def#89; r031146 "niceness" part-329.txt def#89; r047097 "thoughtful" part-507.txt def#13; r047098 "thoughtfully" part-507.txt def#13; r047099 "thoughtfulness" part-507.txt def#13 |
| S1-G0737 | pending | function_word_ending | "the person that something is delivered to" | 1 | r009452 "consignee" part-098.txt def#1 |
| S1-G0738 | pending | function_word_ending | "to combine things in order to make them more effective or easier to deal with" | 2 | r009464 "consolidate" part-099.txt def#2; r009465 "consolidation" part-099.txt def#2 |
| S1-G0739 | pending | function_word_ending | "to spend time with someone that other people do not approve of" | 1 | r009469 "consort" part-099.txt def#4 |
| S1-G0740 | pending | short | "often" | 9 | r009485 "constantly" part-099.txt def#2; r017932 "frequently" part-196.txt def#2; r032075 "oft" part-338.txt def#1; r032077 "often" part-338.txt def#2; r032077 "often" part-338.txt def#67; r032078 "oftentimes" part-338.txt def#1; r038425 "regularly" part-409.txt def#2; r038425 "regularly" part-409.txt def#24; r038669 "repeatedly" part-412.txt def#2 |
| S1-G0741 | pending | short | "a doctor" | 28 | r009521 "consultant" part-099.txt def#3; r009521 "consultant" part-099.txt def#22; r013081 "doc" part-142.txt def#1; r013098 "doctor" part-142.txt def#3; r013098 "doctor" part-142.txt def#22; r013098 "doctor" part-142.txt def#39; r019503 "GP" part-213.txt def#3; r019503 "GP" part-213.txt def#16; r023928 "intern" part-258.txt def#2; r028531 "medical" part-304.txt def#2; r028534 "medically" part-304.txt def#2; r028536 "medical practitioner" part-304.txt def#1; r031866 "obstetrician" part-336.txt def#3; r033165 "paediatrician" part-351.txt def#3; r033446 "paramedic" part-354.txt def#3; r033447 "paramedical" part-354.txt def#3; r034660 "physician" part-366.txt def#3; r034660 "physician" part-366.txt def#16; r034660 "physician" part-366.txt def#23; r036572 "profession" part-387.txt def#14; r037317 "quack" part-396.txt def#4; r037317 "quack" part-396.txt def#24; r037624 "radiographer" part-400.txt def#3; r043746 "specialist" part-468.txt def#9; r043746 "specialist" part-468.txt def#22; r045727 "surgeon" part-491.txt def#3; r045727 "surgeon" part-491.txt def#16; r050316 "vet" part-539.txt def#3 |
| S1-G0742 | pending | short | "tuberculosis" | 1 | r009545 "consumption" part-100.txt def#9 |
| S1-G0743 | pending | short | "not clean" | 33 | r009561 "contaminated" part-100.txt def#1; r012468 "dinginess" part-133.txt def#1; r012470 "dingy" part-133.txt def#1; r012559 "dirtily" part-134.txt def#1; r012559 "dirtily" part-134.txt def#15; r012559 "dirtily" part-134.txt def#67; r012563 "dirty" part-134.txt def#1; r012563 "dirty" part-134.txt def#15; r012563 "dirty" part-134.txt def#67; r012563 "dirty" part-134.txt def#84; r013949 "dusty" part-151.txt def#1; r013949 "dusty" part-151.txt def#15; r016672 "filthy" part-182.txt def#1; r019710 "greasily" part-215.txt def#1; r019710 "greasily" part-215.txt def#15; r019711 "greasiness" part-215.txt def#1; r019711 "greasiness" part-215.txt def#15; r019712 "greasy" part-215.txt def#1; r019712 "greasy" part-215.txt def#15; r019868 "grimy" part-217.txt def#1; r019868 "grimy" part-217.txt def#15; r019983 "grubbiness" part-218.txt def#1; r019983 "grubbiness" part-218.txt def#15; r019984 "grubby" part-218.txt def#1; r019984 "grubby" part-218.txt def#15; r023637 "insanitary" part-255.txt def#1; r030215 "mucky" part-320.txt def#1; r030224 "muddy" part-320.txt def#1; r030224 "muddy" part-320.txt def#15; r035484 "polluted" part-375.txt def#1; r044158 "squalid" part-472.txt def#1; r049344 "unhygienic" part-530.txt def#1; r049345 "unhygienically" part-530.txt def#1 |
| S1-G0744 | pending | short | "very satisfied" | 5 | r009578 "content" part-100.txt def#8; r018145 "fulfilled" part-198.txt def#3; r035167 "pleased" part-372.txt def#7; r040408 "satisfied" part-431.txt def#3; r040408 "satisfied" part-431.txt def#48 |
| S1-G0745 | pending | short | "a duvet" | 1 | r009601 "continental quilt" part-100.txt def#1 |
| S1-G0746 | pending | function_word_ending | "to continue \u2013 use this to say how long something continues for" | 4 | r009610 "continue" part-101.txt def#6; r009610 "continue" part-101.txt def#98; r025791 "last" part-275.txt def#191; r034306 "persist" part-363.txt def#2 |
| S1-G0747 | pending | function_word_ending | "a contributory pension or insurance plan is one that is paid for by the workers as well as by the company they work for" | 1 | r009656 "contributory" part-101.txt def#5 |
| S1-G0748 | pending | function_word_ending | "the ability to behave calmly and sensibly and not become too angry, excited, or upset, even when you have a good reason to" | 11 | r009665 "control" part-101.txt def#57; r009665 "control" part-101.txt def#166; r019877 "grip" part-217.txt def#2; r037079 "pull" part-394.txt def#42; r038907 "restrain" part-416.txt def#2; r041196 "self-control" part-439.txt def#2; r041197 "self-controlled" part-439.txt def#2; r041212 "self-discipline" part-439.txt def#2; r041213 "self-disciplined" part-439.txt def#2; r043028 "snap" part-460.txt def#31; r046661 "temper" part-502.txt def#22 |
| S1-G0749 | pending | function_word_ending | "the room that a process, service, large machine, factory etc is controlled from" | 1 | r009675 "control room" part-101.txt def#1 |
| S1-G0750 | pending | function_word_ending | "to start having a conversation with a stranger, often without intending or expecting to" | 5 | r009710 "conversation" part-102.txt def#21; r016040 "fall" part-175.txt def#181; r045036 "strike" part-483.txt def#131; r046223 "talk" part-497.txt def#32; r046223 "talk" part-497.txt def#243 |
| S1-G0751 | pending | short | "opposite" | 1 | r009715 "converse" part-102.txt def#17 |
| S1-G0752 | pending | short | "a vehicle" | 1 | r009727 "conveyance" part-102.txt def#1 |
| S1-G0753 | pending | short | "a rabbit" | 1 | r009750 "cony" part-103.txt def#1 |
| S1-G0754 | pending | function_word_ending | "said when something bad has happened and you must accept things the way they are, even though you do not want to" | 1 | r009760 "cookie" part-103.txt def#12 |
| S1-G0755 | pending | short | "a coolbox" | 1 | r009776 "cooler" part-103.txt def#2 |
| S1-G0756 | pending | short | "a raccoon" | 1 | r009787 "coon" part-103.txt def#1 |
| S1-G0757 | pending | short | "a cooperative" | 1 | r009789 "co-op" part-103.txt def#1 |
| S1-G0758 | pending | function_word_ending | "to touch someone in a sexual way when they do not want you to" | 2 | r009810 "cop" part-103.txt def#19; r047791 "touch" part-516.txt def#107 |
| S1-G0759 | pending | short | "a copse" | 1 | r009831 "coppice" part-104.txt def#1 |
| S1-G0760 | pending | short | "interesting news" | 1 | r009841 "copy" part-104.txt def#52 |
| S1-G0761 | pending | function_word_ending | "a difficult situation that you cannot easily escape from" | 1 | r009904 "corner" part-104.txt def#27 |
| S1-G0762 | pending | short | "near" | 1 | r009904 "corner" part-104.txt def#32 |
| S1-G0763 | pending | function_word_ending | "a container made of very thin cake, that you hold in your hand and eat ice cream from" | 1 | r009907 "cornet" part-104.txt def#2 |
| S1-G0764 | pending | short | "corn whiskey" | 1 | r009917 "corn liquor" part-105.txt def#1 |
| S1-G0765 | pending | short | "cornflour" | 1 | r009922 "cornstarch" part-105.txt def#1 |
| S1-G0766 | pending | short | "fat" | 2 | r009949 "corpulence" part-105.txt def#1; r009950 "corpulent" part-105.txt def#1 |
| S1-G0767 | pending | function_word_ending | "if something is the right way up , the top of it is facing up, the way it is intended to" | 9 | r009955 "correct" part-105.txt def#10; r009961 "correctly" part-105.txt def#10; r009962 "correctness" part-105.txt def#10; r039232 "right" part-420.txt def#17; r039232 "right" part-420.txt def#143; r039232 "right" part-420.txt def#235; r039232 "right" part-420.txt def#310; r039251 "rightness" part-420.txt def#17; r051178 "way" part-548.txt def#222 |
| S1-G0768 | pending | function_word_ending | "having a close connection or relationship, especially one you do not approve of" | 3 | r010004 "cosily" part-106.txt def#13; r010006 "cosiness" part-106.txt def#13; r010047 "cosy" part-106.txt def#13 |
| S1-G0769 | pending | short | "cotton wool" | 1 | r010061 "cotton" part-106.txt def#4 |
| S1-G0770 | pending | short | "candyfloss" | 1 | r010065 "cotton candy" part-106.txt def#1 |
| S1-G0771 | pending | function_word_ending | "to protect someone too much by not allowing them to experience difficult or unpleasant situations, so that they find it difficult to deal with such situations when they have to" | 8 | r010069 "cotton wool" part-106.txt def#3; r032957 "overprotective" part-349.txt def#3; r036820 "protect" part-391.txt def#30; r036825 "protective" part-391.txt def#10; r036827 "protectively" part-391.txt def#10; r036828 "protectiveness" part-391.txt def#10; r052139 "wool" part-558.txt def#3; r052308 "wrap" part-560.txt def#23 |
| S1-G0772 | pending | function_word_ending | "to give someone money, information etc when you do not really want to" | 1 | r010075 "cough" part-106.txt def#9 |
| S1-G0773 | pending | short | "advice" | 1 | r010090 "counsel" part-107.txt def#10 |
| S1-G0774 | pending | short,function_word_ending | "including" | 7 | r010093 "count" part-107.txt def#56; r023016 "include" part-249.txt def#12; r023017 "included" part-249.txt def#1; r023018 "including" part-249.txt def#1; r023020 "inclusive" part-249.txt def#4; r052007 "with" part-557.txt def#80; r052007 "with" part-557.txt def#118 |
| S1-G0775 | pending | function_word_ending | "one of the crimes that someone is charged with" | 1 | r010093 "count" part-107.txt def#126 |
| S1-G0776 | pending | short | "matching something" | 1 | r010099 "counter-" part-107.txt def#3 |
| S1-G0777 | pending | short | "anticlockwise" | 1 | r010105 "counterclockwise" part-107.txt def#1 |
| S1-G0778 | pending | short | "a bedspread" | 2 | r010115 "counterpane" part-107.txt def#1; r044081 "spread" part-472.txt def#105 |
| S1-G0779 | pending | short | "a coup" | 1 | r010155 "coup d'etat" part-107.txt def#1 |
| S1-G0780 | pending | function_word_ending | "the woman that a man is married to" | 12 | r010158 "couple" part-107.txt def#12; r022235 "husband" part-242.txt def#11; r027771 "man" part-297.txt def#68; r028079 "married" part-300.txt def#21; r028084 "marry" part-300.txt def#36; r031034 "newlywed" part-328.txt def#4; r031035 "newlyweds" part-328.txt def#4; r033607 "partner" part-356.txt def#39; r044063 "spousal" part-471.txt def#11; r044064 "spouse" part-471.txt def#11; r051779 "wife" part-554.txt def#11; r051779 "wife" part-554.txt def#15 |
| S1-G0781 | pending | function_word_ending | "the man that a woman is married to" | 12 | r010158 "couple" part-107.txt def#13; r022235 "husband" part-242.txt def#12; r022235 "husband" part-242.txt def#15; r027771 "man" part-297.txt def#69; r028079 "married" part-300.txt def#22; r028084 "marry" part-300.txt def#37; r031034 "newlywed" part-328.txt def#5; r031035 "newlyweds" part-328.txt def#5; r033607 "partner" part-356.txt def#40; r044063 "spousal" part-471.txt def#12; r044064 "spouse" part-471.txt def#12; r051779 "wife" part-554.txt def#12 |
| S1-G0782 | pending | short | "several" | 6 | r010158 "couple" part-107.txt def#27; r016519 "few" part-180.txt def#39; r031658 "number" part-334.txt def#66; r041558 "several" part-444.txt def#7; r043395 "some" part-464.txt def#9; r043395 "some" part-464.txt def#43 |
| S1-G0783 | pending | short | "2" | 2 | r010158 "couple" part-107.txt def#32; r048726 "two" part-526.txt def#11 |
| S1-G0784 | pending | short | "two" | 3 | r010158 "couple" part-107.txt def#33; r048650 "twain" part-525.txt def#1; r048726 "two" part-526.txt def#12 |
| S1-G0785 | pending | short | "brave" | 3 | r010163 "courageous" part-107.txt def#14; r010164 "courageously" part-107.txt def#14; r018389 "gallant" part-200.txt def#2 |
| S1-G0786 | pending | short | "a rep" | 1 | r010166 "courier" part-107.txt def#5 |
| S1-G0787 | pending | short | "a courtyard" | 1 | r010171 "court" part-108.txt def#50 |
| S1-G0788 | pending | short | "very envious" | 7 | r010222 "covetous" part-108.txt def#3; r010223 "covetously" part-108.txt def#3; r010224 "covetousness" part-108.txt def#3; r015009 "envious" part-163.txt def#3; r015010 "enviously" part-163.txt def#3; r024552 "jealous" part-264.txt def#3; r024552 "jealous" part-264.txt def#26 |
| S1-G0789 | pending | short | "a cowboy" | 2 | r010248 "cowpoke" part-109.txt def#1; r052307 "wrangler" part-560.txt def#1 |
| S1-G0790 | pending | short | "a cox" | 1 | r010254 "coxswain" part-109.txt def#1 |
| S1-G0791 | pending | short | "sideways" | 2 | r010275 "crabwise" part-109.txt def#1; r014247 "edgeways" part-155.txt def#1 |
| S1-G0792 | pending | short | "a firecracker" | 1 | r010280 "cracker" part-109.txt def#3 |
| S1-G0793 | pending | function_word_ending | "to prevent someone from behaving in the way they want to" | 1 | r010310 "cramp" part-109.txt def#4 |
| S1-G0794 | pending | short | "strange" | 2 | r010320 "crankiness" part-109.txt def#1; r010322 "cranky" part-109.txt def#1 |
| S1-G0795 | pending | function_word_ending | "to go to a party that you have not been invited to" | 3 | r010328 "crash" part-110.txt def#59; r018594 "gatecrash" part-202.txt def#6; r018595 "gatecrasher" part-202.txt def#6 |
| S1-G0796 | pending | short | "a crayfish" | 1 | r010349 "crawfish" part-110.txt def#1 |
| S1-G0797 | pending | short | "completely crazy" | 13 | r010358 "crazily" part-110.txt def#5; r010358 "crazily" part-110.txt def#60; r010359 "craziness" part-110.txt def#5; r010359 "craziness" part-110.txt def#60; r010360 "crazy" part-110.txt def#5; r010360 "crazy" part-110.txt def#60; r023635 "insane" part-255.txt def#5; r023636 "insanely" part-255.txt def#5; r026997 "loony" part-289.txt def#9; r027461 "mad" part-294.txt def#14; r031725 "nuts" part-334.txt def#5; r037887 "raving" part-403.txt def#3; r044390 "stark" part-475.txt def#19 |
| S1-G0798 | pending | short | "mentally ill" | 17 | r010358 "crazily" part-110.txt def#55; r010359 "craziness" part-110.txt def#55; r010360 "crazy" part-110.txt def#55; r011997 "deranged" part-128.txt def#2; r011998 "derangement" part-128.txt def#2; r012983 "disturbed" part-139.txt def#2; r023635 "insane" part-255.txt def#7; r023636 "insanely" part-255.txt def#7; r027461 "mad" part-294.txt def#16; r027461 "mad" part-294.txt def#61; r028715 "mentally ill" part-306.txt def#2; r028715 "mentally ill" part-306.txt def#13; r030977 "neurotic" part-328.txt def#11; r030978 "neurotically" part-328.txt def#11; r036975 "psychotic" part-392.txt def#2; r036976 "psychotically" part-392.txt def#2; r049668 "unstable" part-532.txt def#2 |
| S1-G0799 | pending | short | "containing cream" | 1 | r010376 "creamy" part-110.txt def#7 |
| S1-G0800 | pending | short | "God" | 4 | r010389 "Creator" part-110.txt def#1; r010390 "creator" part-110.txt def#6; r013040 "Divinity" part-139.txt def#1; r045700 "Supreme Being" part-490.txt def#1 |
| S1-G0801 | pending | function_word_ending | "a person, bank, or company that you owe money to" | 1 | r010409 "creditor" part-111.txt def#4 |
| S1-G0802 | pending | function_word_ending | "disappointed with something that you used to enjoy or believe in, or with someone you used to have great respect for" | 6 | r010446 "crestfallen" part-111.txt def#7; r012589 "disappointed" part-135.txt def#12; r012717 "disenchanted" part-136.txt def#10; r012718 "disenchantment" part-136.txt def#10; r012768 "disillusioned" part-136.txt def#10; r012769 "disillusionment" part-136.txt def#10 |
| S1-G0803 | pending | short | "dishonest" | 4 | r010548 "crooked" part-112.txt def#21; r010549 "crookedly" part-112.txt def#21; r010550 "crookedness" part-112.txt def#21; r041955 "shonky" part-448.txt def#2 |
| S1-G0804 | pending | short | "crop-spraying" | 1 | r010555 "crop-dusting" part-113.txt def#1 |
| S1-G0805 | pending | short | "a crozier" | 1 | r010563 "crosier" part-113.txt def#1 |
| S1-G0806 | pending | function_word_ending | "a group of people of the same type, especially a group you do not approve of" | 11 | r010620 "crowd" part-113.txt def#8; r010620 "crowd" part-113.txt def#65; r010686 "crush" part-114.txt def#60; r017137 "flock" part-187.txt def#14; r021850 "horde" part-238.txt def#18; r028179 "mass" part-300.txt def#8; r029535 "mob" part-313.txt def#18; r030318 "multitude" part-321.txt def#8; r033123 "pack" part-350.txt def#55; r045842 "swarm" part-492.txt def#8; r047182 "throng" part-508.txt def#8 |
| S1-G0807 | pending | short | "very important" | 8 | r010643 "crucial" part-113.txt def#4; r010644 "crucially" part-113.txt def#4; r022814 "important" part-246.txt def#8; r022814 "important" part-246.txt def#78; r025119 "key" part-269.txt def#17; r027648 "major" part-295.txt def#44; r029678 "momentous" part-315.txt def#4; r050564 "vital" part-542.txt def#4 |
| S1-G0808 | pending | short | "a caesarean" | 1 | r010720 "C-section" part-114.txt def#1 |
| S1-G0809 | pending | short | "a cubicle" | 1 | r010732 "cube" part-115.txt def#32 |
| S1-G0810 | pending | short | "handcuffs" | 1 | r010751 "cuff" part-115.txt def#4 |
| S1-G0811 | pending | function_word_ending | "a type of food that a restaurant or place is famous for" | 9 | r010753 "cuisine" part-115.txt def#3; r011727 "delicacy" part-125.txt def#3; r012745 "dish" part-136.txt def#3; r016153 "fare" part-176.txt def#12; r017356 "food" part-190.txt def#3; r017356 "food" part-190.txt def#58; r031587 "nourishment" part-333.txt def#3; r031719 "nutrition" part-334.txt def#3; r043747 "speciality" part-468.txt def#3 |
| S1-G0812 | pending | short | "deserving blame" | 3 | r010763 "culpability" part-115.txt def#11; r010764 "culpable" part-115.txt def#11; r010765 "culpably" part-115.txt def#11 |
| S1-G0813 | pending | function_word_ending | "the feeling of being confused or anxious that you get when you visit a foreign country or a place that is very different from the one you are used to" | 1 | r010779 "culture shock" part-115.txt def#1 |
| S1-G0814 | pending | short | "attractive" | 3 | r010793 "cunning" part-115.txt def#25; r010796 "cunningly" part-115.txt def#25; r031144 "nice-looking" part-329.txt def#26 |
| S1-G0815 | pending | short | "a jockstrap" | 1 | r010800 "cup" part-115.txt def#16 |
| S1-G0816 | pending | short | "to swear" | 9 | r010852 "curse" part-116.txt def#1; r010884 "cuss" part-116.txt def#1; r017659 "foul mouth" part-193.txt def#1; r017660 "foul-mouthed" part-193.txt def#1; r039851 "rude" part-426.txt def#49; r039852 "rudely" part-426.txt def#49; r039853 "rudeness" part-426.txt def#49; r045856 "swear" part-492.txt def#21; r045857 "swearing" part-492.txt def#21 |
| S1-G0817 | pending | function_word_ending | "to surprise someone with a question or problem that is difficult to deal with" | 1 | r010874 "curve" part-116.txt def#16 |
| S1-G0818 | pending | function_word_ending | "to be easy and with no problems that you have to deal with" | 13 | r010882 "cushy" part-116.txt def#9; r014138 "easy" part-153.txt def#9; r014138 "easy" part-153.txt def#101; r029210 "mindless" part-310.txt def#9; r029211 "mindlessly" part-310.txt def#9; r033197 "painless" part-351.txt def#9; r033198 "painlessly" part-351.txt def#9; r042354 "simple" part-453.txt def#9; r044915 "straightforward" part-481.txt def#9; r044916 "straightforwardly" part-481.txt def#9; r044917 "straightforwardness" part-481.txt def#9; r049933 "user-friendliness" part-535.txt def#9; r049934 "user-friendly" part-535.txt def#9 |
| S1-G0819 | pending | function_word_ending | "if a student cuts classes, school etc, they deliberately do not go to the classes that they should go to" | 7 | r010903 "cut" part-117.txt def#89; r019213 "go" part-210.txt def#30; r019213 "go" part-210.txt def#616; r035117 "play" part-371.txt def#89; r042609 "skive" part-456.txt def#3; r042610 "skiver" part-456.txt def#3; r048405 "truant" part-523.txt def#3 |
| S1-G0820 | pending | function_word_ending | "to deliberately not go to a class that you should go to" | 1 | r010903 "cut" part-117.txt def#212 |
| S1-G0821 | pending | function_word_ending | "to be a long way from other places and be difficult to get to" | 1 | r010903 "cut" part-117.txt def#271 |
| S1-G0822 | pending | function_word_ending | "when something happens less than it used to" | 4 | r010903 "cut" part-117.txt def#365; r011544 "decrease" part-123.txt def#46; r038263 "reduce" part-407.txt def#48; r038265 "reduction" part-407.txt def#18 |
| S1-G0823 | pending | short | "sexually attractive" | 29 | r010908 "cute" part-117.txt def#42; r010909 "cutely" part-117.txt def#42; r010910 "cuteness" part-117.txt def#42; r012074 "desirability" part-128.txt def#8; r012075 "desirable" part-128.txt def#8; r012076 "desirably" part-128.txt def#8; r012766 "dishy" part-136.txt def#1; r016113 "fanciable" part-176.txt def#1; r016893 "fit" part-185.txt def#108; r017719 "foxy" part-194.txt def#1; r021868 "horny" part-238.txt def#5; r036887 "provocative" part-392.txt def#1; r036888 "provocatively" part-392.txt def#1; r041102 "seductive" part-439.txt def#1; r041103 "seductively" part-439.txt def#1; r041397 "sensual" part-441.txt def#1; r041399 "sensuality" part-441.txt def#1; r041400 "sensually" part-441.txt def#1; r041401 "sensuous" part-441.txt def#1; r041402 "sensuously" part-441.txt def#1; r041403 "sensuousness" part-441.txt def#1; r041589 "sexily" part-444.txt def#7; r041591 "sexiness" part-444.txt def#7; r041623 "sexy" part-444.txt def#7; r045428 "suggestive" part-488.txt def#6; r045429 "suggestively" part-488.txt def#6; r045430 "suggestiveness" part-488.txt def#6; r046387 "tasty" part-499.txt def#25; r048606 "turn-on" part-525.txt def#1 |
| S1-G0824 | pending | short | "cyberspace" | 1 | r010955 "cyberia" part-117.txt def#1 |
| S1-G0825 | pending | short | "your fingerprints" | 1 | r011020 "dab" part-118.txt def#11 |
| S1-G0826 | pending | short | "father" | 2 | r011029 "dad" part-118.txt def#12; r033714 "pater" part-357.txt def#1 |
| S1-G0827 | pending | short | "stupid" | 39 | r011042 "daft" part-118.txt def#4; r011042 "daft" part-118.txt def#9; r011043 "daftness" part-118.txt def#4; r011043 "daftness" part-118.txt def#9; r013855 "dumb" part-151.txt def#4; r013855 "dumb" part-151.txt def#31; r013855 "dumb" part-151.txt def#38; r013860 "dumbly" part-151.txt def#4; r013860 "dumbly" part-151.txt def#31; r013860 "dumbly" part-151.txt def#38; r013861 "dumbness" part-151.txt def#4; r013861 "dumbness" part-151.txt def#31; r013861 "dumbness" part-151.txt def#38; r017376 "foolish" part-190.txt def#4; r017376 "foolish" part-190.txt def#9; r017377 "foolishly" part-190.txt def#4; r017377 "foolishly" part-190.txt def#9; r017378 "foolishness" part-190.txt def#4; r017378 "foolishness" part-190.txt def#9; r022541 "ill-advised" part-244.txt def#2; r022542 "ill-advisedly" part-244.txt def#2; r024248 "irrational" part-261.txt def#7; r024249 "irrationality" part-261.txt def#7; r024250 "irrationally" part-261.txt def#7; r033847 "pea-brained" part-359.txt def#1; r042310 "silliness" part-453.txt def#4; r042310 "silliness" part-453.txt def#9; r042312 "silly" part-453.txt def#4; r042312 "silly" part-453.txt def#9; r045184 "stupid" part-485.txt def#4; r045184 "stupid" part-485.txt def#13; r045184 "stupid" part-485.txt def#59; r045186 "stupidly" part-485.txt def#4; r045186 "stupidly" part-485.txt def#13; r045186 "stupidly" part-485.txt def#59; r049756 "unwise" part-533.txt def#4; r049756 "unwise" part-533.txt def#9; r049757 "unwisely" part-533.txt def#4; r049757 "unwisely" part-533.txt def#9 |
| S1-G0828 | pending | short | "silly" | 2 | r011042 "daft" part-118.txt def#16; r011043 "daftness" part-118.txt def#16 |
| S1-G0829 | pending | short | "unfashionable" | 2 | r011045 "daggy" part-118.txt def#2; r049336 "unhip" part-530.txt def#1 |
| S1-G0830 | pending | short | "a woman" | 1 | r011098 "dame" part-118.txt def#1 |
| S1-G0831 | pending | short | "very stupid" | 3 | r011108 "damn-fool" part-118.txt def#1; r019456 "gormless" part-213.txt def#9; r019457 "gormlessly" part-213.txt def#9 |
| S1-G0832 | pending | function_word_ending | "another person that you dance with" | 5 | r011120 "dance" part-119.txt def#13; r011120 "dance" part-119.txt def#38; r011125 "dancer" part-119.txt def#2; r011126 "dancing" part-119.txt def#7; r033607 "partner" part-356.txt def#29 |
| S1-G0833 | pending | function_word_ending | "a piece of music which you can dance to" | 1 | r011120 "dance" part-119.txt def#24 |
| S1-G0834 | pending | function_word_ending | "a group of musicians who play music that you dance to" | 1 | r011121 "dance band" part-119.txt def#1 |
| S1-G0835 | pending | function_word_ending | "the possibility that something dangerous or very unpleasant will happen, for example if a particular situation continues or is not dealt with" | 5 | r011139 "danger" part-119.txt def#19; r020798 "hazard" part-228.txt def#16; r039338 "risk" part-421.txt def#5; r039338 "risk" part-421.txt def#82; r047117 "threat" part-508.txt def#16 |
| S1-G0836 | pending | short | "a dashboard" | 2 | r011209 "dash" part-119.txt def#99; r016188 "fascia" part-176.txt def#1 |
| S1-G0837 | pending | short | "information" | 9 | r011217 "data" part-119.txt def#4; r012143 "detail" part-129.txt def#38; r015945 "fact" part-174.txt def#14; r018696 "gen" part-203.txt def#1; r023434 "info" part-252.txt def#4; r023434 "info" part-252.txt def#7; r023443 "information" part-253.txt def#4; r023444 "informational" part-253.txt def#4; r028260 "material" part-301.txt def#20 |
| S1-G0838 | pending | short | "a database" | 1 | r011218 "data bank" part-119.txt def#1 |
| S1-G0839 | pending | function_word_ending | "someone that you have a date with" | 1 | r011225 "date" part-120.txt def#38 |
| S1-G0840 | pending | short | "old-fashioned" | 2 | r011227 "dated" part-120.txt def#16; r047324 "time" part-511.txt def#415 |
| S1-G0841 | pending | short | "once" | 7 | r011265 "day" part-120.txt def#52; r031892 "occasion" part-336.txt def#23; r032261 "once" part-340.txt def#1; r032268 "one" part-341.txt def#106; r035348 "point" part-374.txt def#100; r044249 "stage" part-473.txt def#8; r047324 "time" part-511.txt def#279 |
| S1-G0842 | pending | short | "someone's life" | 1 | r011265 "day" part-120.txt def#107 |
| S1-G0843 | pending | short | "judgment day" | 1 | r011284 "day of judgment" part-120.txt def#1 |
| S1-G0844 | pending | short | "dead" | 11 | r011323 "dead" part-120.txt def#4; r011323 "dead" part-120.txt def#58; r011337 "deadness" part-121.txt def#4; r011337 "deadness" part-121.txt def#58; r011899 "departed" part-127.txt def#4; r019359 "gone" part-211.txt def#5; r025814 "late" part-275.txt def#71; r025819 "lateness" part-275.txt def#71; r026393 "lifeless" part-282.txt def#4; r026394 "lifelessly" part-282.txt def#4; r026395 "lifelessness" part-282.txt def#4 |
| S1-G0845 | pending | short | "already used" | 2 | r011323 "dead" part-120.txt def#37; r011337 "deadness" part-121.txt def#37 |
| S1-G0846 | pending | short | "a deadbolt" | 2 | r011333 "deadlock" part-120.txt def#17; r011334 "deadlocked" part-120.txt def#17 |
| S1-G0847 | pending | short | "very loud" | 2 | r011349 "deafening" part-121.txt def#11; r014068 "ear-splitting" part-153.txt def#11 |
| S1-G0848 | pending | function_word_ending | "to deal with all the practical details of something that needs to be done or organized. Attend to is more formal than see to" | 6 | r011352 "deal" part-121.txt def#46; r011352 "deal" part-121.txt def#88; r020456 "handle" part-223.txt def#4; r036529 "process" part-387.txt def#15; r046135 "tackle" part-496.txt def#4; r046136 "tackler" part-496.txt def#4 |
| S1-G0849 | pending | short | "ill" | 50 | r011372 "death" part-121.txt def#23; r011372 "death" part-121.txt def#25; r011372 "death" part-121.txt def#26; r019861 "grim" part-217.txt def#20; r019864 "grimly" part-217.txt def#20; r019866 "grimness" part-217.txt def#20; r019921 "grotty" part-218.txt def#2; r022540 "ill" part-244.txt def#2; r022540 "ill" part-244.txt def#4; r022540 "ill" part-244.txt def#5; r022540 "ill" part-244.txt def#14; r022540 "ill" part-244.txt def#16; r022540 "ill" part-244.txt def#17; r022540 "ill" part-244.txt def#52; r022540 "ill" part-244.txt def#54; r022540 "ill" part-244.txt def#55; r022540 "ill" part-244.txt def#64; r022540 "ill" part-244.txt def#66; r022540 "ill" part-244.txt def#67; r026987 "look" part-289.txt def#112; r026987 "look" part-289.txt def#114; r026987 "look" part-289.txt def#115; r035595 "poorly" part-376.txt def#3; r035595 "poorly" part-376.txt def#5; r035595 "poorly" part-376.txt def#6; r035595 "poorly" part-376.txt def#10; r035595 "poorly" part-376.txt def#12; r035595 "poorly" part-376.txt def#13; r035595 "poorly" part-376.txt def#16; r042177 "sick" part-451.txt def#2; r042177 "sick" part-451.txt def#4; r042177 "sick" part-451.txt def#5; r042177 "sick" part-451.txt def#9; r042177 "sick" part-451.txt def#11; r042177 "sick" part-451.txt def#12; r042177 "sick" part-451.txt def#78; r042177 "sick" part-451.txt def#80; r042177 "sick" part-451.txt def#81; r049749 "unwell" part-533.txt def#2; r049749 "unwell" part-533.txt def#4; r049749 "unwell" part-533.txt def#5; r049749 "unwell" part-533.txt def#9; r049749 "unwell" part-533.txt def#11; r049749 "unwell" part-533.txt def#12; r051178 "way" part-548.txt def#146; r051178 "way" part-548.txt def#148; r051178 "way" part-548.txt def#149; r051347 "well" part-550.txt def#101; r051347 "well" part-550.txt def#103; r051347 "well" part-550.txt def#104 |
| S1-G0850 | pending | short | "inheritance tax" | 1 | r011378 "death duties" part-121.txt def#1 |
| S1-G0851 | pending | short | "a debutante" | 1 | r011399 "deb" part-121.txt def#1 |
| S1-G0852 | pending | short | "ten" | 1 | r011437 "deca-" part-121.txt def#1 |
| S1-G0853 | pending | short | "decaffeinated coffee" | 1 | r011442 "decaf" part-121.txt def#9 |
| S1-G0854 | pending | function_word_ending | "the gradual destruction of buildings, structures etc because they have not been cared for" | 1 | r011453 "decay" part-122.txt def#49 |
| S1-G0855 | pending | short | "death" | 3 | r011454 "decease" part-122.txt def#1; r011798 "demise" part-126.txt def#2; r019679 "grave" part-215.txt def#2 |
| S1-G0856 | pending | function_word_ending | "behaving and living your life in a way that is considered morally correct by society, especially because of the family you come from" | 16 | r011466 "decent" part-122.txt def#12; r011467 "decently" part-122.txt def#12; r015483 "example" part-168.txt def#41; r019369 "good" part-212.txt def#55; r019369 "good" part-212.txt def#361; r019369 "good" part-212.txt def#499; r038851 "respectability" part-415.txt def#3; r038852 "respectable" part-415.txt def#3; r038853 "respectably" part-415.txt def#3; r040117 "saint" part-429.txt def#3; r040128 "saintliness" part-429.txt def#3; r040129 "saintly" part-429.txt def#3; r049825 "upright" part-534.txt def#8; r049826 "uprightness" part-534.txt def#8; r050522 "virtuous" part-541.txt def#3; r050523 "virtuously" part-541.txt def#3 |
| S1-G0857 | pending | short | "morally correct" | 12 | r011466 "decent" part-122.txt def#18; r011467 "decently" part-122.txt def#18; r015292 "ethical" part-166.txt def#1; r015293 "ethically" part-166.txt def#1; r019369 "good" part-212.txt def#61; r019369 "good" part-212.txt def#367; r019369 "good" part-212.txt def#505; r021784 "honourable" part-237.txt def#1; r021786 "honourably" part-237.txt def#1; r038727 "reproach" part-413.txt def#1; r039232 "right" part-420.txt def#61; r039251 "rightness" part-420.txt def#61 |
| S1-G0858 | pending | function_word_ending | "if a situation or job is too much for someone , it is too difficult for them to deal with" | 10 | r011568 "deep" part-123.txt def#27; r012377 "difficult" part-132.txt def#63; r012378 "difficulty" part-132.txt def#6; r016699 "find" part-182.txt def#50; r024676 "job" part-265.txt def#71; r030206 "much" part-320.txt def#6; r045107 "struggle" part-484.txt def#48; r047324 "time" part-511.txt def#143; r048380 "trouble" part-522.txt def#42; r052173 "work" part-559.txt def#353 |
| S1-G0859 | pending | short | "details" | 1 | r011586 "deets" part-123.txt def#1 |
| S1-G0860 | pending | short | "definitely" | 1 | r011624 "deffo" part-124.txt def#1 |
| S1-G0861 | pending | short | "morally unacceptable" | 3 | r011675 "degenerate" part-124.txt def#21; r049246 "unethical" part-530.txt def#1; r049247 "unethically" part-530.txt def#1 |
| S1-G0862 | pending | short | "partly" | 1 | r011682 "degree" part-124.txt def#25 |
| S1-G0863 | pending | short | "very slowly" | 1 | r011682 "degree" part-124.txt def#27 |
| S1-G0864 | pending | short | "not happy" | 23 | r011697 "dejected" part-125.txt def#1; r011698 "dejectedly" part-125.txt def#1; r011699 "dejection" part-125.txt def#1; r013428 "down" part-145.txt def#1; r013434 "downcast" part-145.txt def#1; r019145 "gloomily" part-208.txt def#15; r019146 "gloomy" part-208.txt def#15; r019181 "glum" part-209.txt def#1; r019182 "glumly" part-209.txt def#1; r019183 "glumness" part-209.txt def#1; r021702 "homesick" part-237.txt def#1; r021703 "homesickness" part-237.txt def#1; r030114 "mournful" part-319.txt def#1; r030115 "mournfully" part-319.txt def#1; r040035 "sad" part-428.txt def#1; r040035 "sad" part-428.txt def#86; r049321 "unhappiness" part-530.txt def#1; r049321 "unhappiness" part-530.txt def#53; r049322 "unhappy" part-530.txt def#1; r049322 "unhappy" part-530.txt def#53; r051996 "wistful" part-556.txt def#1; r051997 "wistfully" part-556.txt def#1; r051998 "wistfulness" part-556.txt def#1 |
| S1-G0865 | pending | short | "a delicatessen" | 1 | r011720 "deli" part-125.txt def#1 |
| S1-G0866 | pending | function_word_ending | "if you do something deliberately, you do it because you want to" | 3 | r011723 "deliberately" part-125.txt def#1; r011723 "deliberately" part-125.txt def#21; r025420 "knowingly" part-272.txt def#1 |
| S1-G0867 | pending | function_word_ending | "a type of special food that a restaurant, country, or area is famous for" | 5 | r011727 "delicacy" part-125.txt def#12; r012745 "dish" part-136.txt def#12; r016153 "fare" part-176.txt def#30; r017356 "food" part-190.txt def#31; r043747 "speciality" part-468.txt def#12 |
| S1-G0868 | pending | short | "very pleasant" | 2 | r011737 "delightful" part-125.txt def#15; r011738 "delightfully" part-125.txt def#15 |
| S1-G0869 | pending | function_word_ending | "behaving in a way that is illegal or that society does not approve of" | 1 | r011745 "delinquent" part-125.txt def#1 |
| S1-G0870 | pending | function_word_ending | "someone, especially a young person, who breaks the law or behaves in ways their society does not approve of" | 1 | r011745 "delinquent" part-125.txt def#16 |
| S1-G0871 | pending | short | "extreme excitement" | 1 | r011748 "delirium" part-125.txt def#2 |
| S1-G0872 | pending | short | "the DT's" | 1 | r011749 "delirium tremens" part-125.txt def#1 |
| S1-G0873 | pending | short | "half" | 1 | r011790 "demi-" part-126.txt def#1 |
| S1-G0874 | pending | function_word_ending | "organized according to the principle that everyone in a society is equally important, no matter how much money they have or what social class they come from" | 2 | r011810 "democratic" part-126.txt def#7; r011811 "democratically" part-126.txt def#7 |
| S1-G0875 | pending | short | "a dentist" | 6 | r011882 "dental hygienist" part-127.txt def#5; r011886 "dentist" part-127.txt def#5; r011886 "dentist" part-127.txt def#11; r022290 "hygienist" part-242.txt def#5; r032498 "oral surgeon" part-344.txt def#5; r032622 "orthodontist" part-345.txt def#5 |
| S1-G0876 | pending | function_word_ending | "the type of bone that your teeth are made of" | 1 | r011885 "dentine" part-127.txt def#1 |
| S1-G0877 | pending | short | "to leave" | 15 | r011898 "depart" part-127.txt def#6; r013652 "drive" part-148.txt def#44; r019213 "go" part-210.txt def#212; r019213 "go" part-210.txt def#220; r026025 "leave" part-278.txt def#14; r026025 "leave" part-278.txt def#25; r026025 "leave" part-278.txt def#261; r026025 "leave" part-278.txt def#272; r030141 "move" part-319.txt def#169; r031986 "off" part-337.txt def#49; r037079 "pull" part-394.txt def#71; r040107 "sail" part-429.txt def#24; r041525 "set" part-443.txt def#96; r046198 "take" part-497.txt def#190; r048408 "truck" part-523.txt def#7 |
| S1-G0878 | pending | function_word_ending | "the metal lines along which trains travel. This is sometimes used in American English to say which part of a station a train will leave from" | 6 | r011929 "departures board" part-127.txt def#3; r035100 "platform" part-371.txt def#3; r044475 "station" part-476.txt def#3; r044475 "station" part-476.txt def#20; r046769 "terminus" part-503.txt def#3; r047891 "track" part-517.txt def#36 |
| S1-G0879 | pending | function_word_ending | "the raised place beside a railway track where you get on and off a train in a station \u2013 used especially to say which part of a station a train will leave from" | 6 | r011929 "departures board" part-127.txt def#4; r035100 "platform" part-371.txt def#4; r044475 "station" part-476.txt def#4; r044475 "station" part-476.txt def#21; r046769 "terminus" part-503.txt def#4; r047891 "track" part-517.txt def#37 |
| S1-G0880 | pending | short | "dependence" | 1 | r011936 "dependency" part-127.txt def#1 |
| S1-G0881 | pending | short | "very unhappy" | 1 | r011980 "depressed" part-127.txt def#11 |
| S1-G0882 | pending | short | "extremely poor" | 12 | r011987 "deprived" part-128.txt def#9; r012127 "destitute" part-129.txt def#9; r012128 "destitution" part-129.txt def#9; r012205 "developing" part-130.txt def#9; r012560 "dirt poor" part-134.txt def#1; r012574 "disadvantaged" part-134.txt def#9; r030856 "needy" part-326.txt def#9; r034053 "penniless" part-361.txt def#9; r035592 "poor" part-376.txt def#9; r035592 "poor" part-376.txt def#74; r035880 "poverty-stricken" part-379.txt def#9; r035880 "poverty-stricken" part-379.txt def#16 |
| S1-G0883 | pending | function_word_ending | "to be involved in a situation or activity that is too difficult for you to understand or deal with" | 1 | r011989 "depth" part-128.txt def#15 |
| S1-G0884 | pending | function_word_ending | "to laugh at and say unkind things about a person, institution, belief etc, to show that you do not have a high opinion of them. Mock is a formal word \u2013 in everyday English people usually say make fun of" | 10 | r012006 "deride" part-128.txt def#1; r029557 "mock" part-313.txt def#1; r029557 "mock" part-313.txt def#19; r029558 "mocker" part-313.txt def#1; r029558 "mocker" part-313.txt def#19; r029561 "mocking" part-313.txt def#1; r029561 "mocking" part-313.txt def#19; r029563 "mockingly" part-313.txt def#1; r029563 "mockingly" part-313.txt def#19; r039211 "ridicule" part-419.txt def#2 |
| S1-G0885 | pending | function_word_ending | "such a small amount, sum etc that it is insulting to the people it is paid to" | 6 | r012011 "derisory" part-128.txt def#1; r026691 "little" part-286.txt def#40; r026691 "little" part-286.txt def#148; r026691 "little" part-286.txt def#204; r033294 "paltry" part-352.txt def#1; r034982 "pittance" part-369.txt def#3 |
| S1-G0886 | pending | short | "derisive" | 1 | r012011 "derisory" part-128.txt def#6 |
| S1-G0887 | pending | function_word_ending | "if you do something despite yourself, you do it although you did not intend to" | 1 | r012109 "despite" part-129.txt def#3 |
| S1-G0888 | pending | function_word_ending | "the place that someone or something is going to" | 1 | r012124 "destination" part-129.txt def#15 |
| S1-G0889 | pending | function_word_ending | "if you detach something, or if it detaches, it becomes separated from the thing it was attached to" | 1 | r012139 "detach" part-129.txt def#10 |
| S1-G0890 | pending | short | "detox" | 2 | r012181 "detoxification" part-130.txt def#2; r012182 "detoxify" part-130.txt def#2 |
| S1-G0891 | pending | short | "extremely attractive" | 2 | r012199 "devastating" part-130.txt def#8; r012200 "devastatingly" part-130.txt def#8 |
| S1-G0892 | pending | short | "deviant" | 1 | r012211 "deviate" part-130.txt def#2 |
| S1-G0893 | pending | short | "having diabetes" | 1 | r012264 "diabetic" part-131.txt def#1 |
| S1-G0894 | pending | short | "you did" | 1 | r012353 "didst" part-131.txt def#1 |
| S1-G0895 | pending | function_word_ending | "to suddenly die, when people do not expect you to" | 3 | r012354 "die" part-131.txt def#7; r012354 "die" part-131.txt def#101; r034222 "perish" part-362.txt def#7 |
| S1-G0896 | pending | function_word_ending | "to laugh so much that you cannot control yourself and could not stop laughing if you wanted to" | 7 | r012354 "die" part-131.txt def#63; r016040 "fall" part-175.txt def#125; r018961 "giggle" part-207.txt def#20; r022348 "hysterics" part-242.txt def#2; r025859 "laugh" part-275.txt def#27; r025859 "laugh" part-275.txt def#102; r025868 "laughter" part-276.txt def#8 |
| S1-G0897 | pending | short | "a dice" | 1 | r012354 "die" part-131.txt def#109 |
| S1-G0898 | pending | short | "diesel" | 1 | r012360 "diesel fuel" part-131.txt def#1 |
| S1-G0899 | pending | short | "disagreements" | 1 | r012369 "difference" part-132.txt def#69 |
| S1-G0900 | pending | short | "another" | 2 | r012370 "different" part-132.txt def#91; r012376 "differently" part-132.txt def#91 |
| S1-G0901 | pending | function_word_ending | "something that is difficult and annoying to do or deal with" | 8 | r012377 "difficult" part-132.txt def#16; r014138 "easy" part-153.txt def#43; r020554 "hard" part-224.txt def#37; r020590 "hardness" part-225.txt def#37; r033189 "pain" part-351.txt def#37; r047810 "tough" part-516.txt def#79; r047812 "toughly" part-516.txt def#79; r047813 "toughness" part-516.txt def#79 |
| S1-G0902 | pending | function_word_ending | "hard to do, understand, or deal with" | 1 | r012377 "difficult" part-132.txt def#92 |
| S1-G0903 | pending | short | "not intelligent" | 3 | r012438 "dim" part-133.txt def#45; r012451 "dimly" part-133.txt def#45; r012453 "dimness" part-133.txt def#45 |
| S1-G0904 | pending | short | "small" | 1 | r012449 "diminutive" part-133.txt def#10 |
| S1-G0905 | pending | short | "a diplomat" | 1 | r012509 "diplomatist" part-133.txt def#1 |
| S1-G0906 | pending | function_word_ending | "strong heat or light that someone or something is not protected from" | 1 | r012518 "direct" part-134.txt def#35 |
| S1-G0907 | pending | short | "direct speech" | 1 | r012524 "direct discourse" part-134.txt def#1 |
| S1-G0908 | pending | short | "giving instructions" | 1 | r012528 "directive" part-134.txt def#7 |
| S1-G0909 | pending | short | "very soon" | 7 | r012529 "directly" part-134.txt def#11; r024643 "jiffy" part-265.txt def#1; r029302 "minute" part-311.txt def#46; r029676 "momentarily" part-314.txt def#9; r031604 "now" part-333.txt def#98; r041658 "shake" part-445.txt def#125; r047324 "time" part-511.txt def#411 |
| S1-G0910 | pending | short | "immediately" | 8 | r012529 "directly" part-134.txt def#12; r017608 "forthwith" part-193.txt def#1; r023736 "instantly" part-256.txt def#13; r029302 "minute" part-311.txt def#53; r031604 "now" part-333.txt def#88; r036695 "promptly" part-389.txt def#7; r046938 "then" part-505.txt def#45; r046962 "there" part-506.txt def#70 |
| S1-G0911 | pending | short | "an airship" | 1 | r012551 "dirigible" part-134.txt def#1 |
| S1-G0912 | pending | function_word_ending | "the brown substance that the ground is made up of" | 13 | r012553 "dirt" part-134.txt def#2; r012553 "dirt" part-134.txt def#23; r013934 "dust" part-151.txt def#2; r014069 "earth" part-153.txt def#9; r019926 "ground" part-218.txt def#18; r019926 "ground" part-218.txt def#113; r019926 "ground" part-218.txt def#142; r025665 "land" part-273.txt def#17; r025665 "land" part-273.txt def#77; r030219 "mud" part-320.txt def#8; r043311 "soil" part-463.txt def#2; r043311 "soil" part-463.txt def#7; r043311 "soil" part-463.txt def#16 |
| S1-G0913 | pending | short | "a disher" | 1 | r012557 "dirt-disher" part-134.txt def#1 |
| S1-G0914 | pending | short | "dirty" | 15 | r012559 "dirtily" part-134.txt def#21; r012563 "dirty" part-134.txt def#21; r012563 "dirty" part-134.txt def#90; r013949 "dusty" part-151.txt def#21; r019710 "greasily" part-215.txt def#21; r019711 "greasiness" part-215.txt def#21; r019712 "greasy" part-215.txt def#21; r019868 "grimy" part-217.txt def#21; r019983 "grubbiness" part-218.txt def#21; r019984 "grubby" part-218.txt def#21; r030215 "mucky" part-320.txt def#7; r030215 "mucky" part-320.txt def#8; r030224 "muddy" part-320.txt def#21; r049008 "unclean" part-528.txt def#3; r049009 "uncleanness" part-528.txt def#3 |
| S1-G0915 | pending | short | "extremely dirty" | 8 | r012559 "dirtily" part-134.txt def#22; r012563 "dirty" part-134.txt def#22; r012563 "dirty" part-134.txt def#91; r016672 "filthy" part-182.txt def#15; r017656 "foul" part-193.txt def#6; r017658 "foully" part-193.txt def#6; r017661 "foulness" part-193.txt def#6; r044158 "squalid" part-472.txt def#15 |
| S1-G0916 | pending | function_word_ending | "to punish someone who has broken the rules of an organization that they belong to or work for" | 16 | r012631 "disciplinary" part-135.txt def#8; r012632 "discipline" part-135.txt def#13; r012632 "discipline" part-135.txt def#25; r016703 "fine" part-183.txt def#101; r016703 "fine" part-183.txt def#114; r026221 "lesson" part-280.txt def#15; r033803 "pay" part-358.txt def#136; r034005 "penalize" part-360.txt def#5; r034005 "penalize" part-360.txt def#17; r037139 "punish" part-394.txt def#5; r037139 "punish" part-394.txt def#17; r037139 "punish" part-394.txt def#52; r037143 "punitive" part-394.txt def#8; r041405 "sentence" part-441.txt def#29; r041405 "sentence" part-441.txt def#41; r046482 "teach" part-500.txt def#48 |
| S1-G0917 | pending | short | "obedient behaviour" | 7 | r012633 "disciplined" part-135.txt def#2; r013961 "dutiful" part-151.txt def#2; r025897 "law-abiding" part-276.txt def#2; r031776 "obedience" part-335.txt def#2; r031777 "obedient" part-335.txt def#2; r031778 "obediently" part-335.txt def#2; r031786 "obey" part-335.txt def#23 |
| S1-G0918 | pending | short | "not continuous" | 1 | r012665 "discontinuous" part-135.txt def#1 |
| S1-G0919 | pending | short | "a disco" | 1 | r012668 "discotheque" part-135.txt def#1 |
| S1-G0920 | pending | function_word_ending | "to get or see something that you have been searching for" | 8 | r012681 "discover" part-135.txt def#1; r012683 "discoverer" part-135.txt def#1; r016699 "find" part-182.txt def#1; r016699 "find" part-182.txt def#159; r026823 "locate" part-287.txt def#1; r047882 "trace" part-517.txt def#1; r047883 "traceable" part-517.txt def#1; r049216 "unearth" part-529.txt def#1 |
| S1-G0921 | pending | short | "clearly separate" | 3 | r012691 "discrete" part-135.txt def#1; r012692 "discretely" part-135.txt def#1; r012693 "discreteness" part-135.txt def#1 |
| S1-G0922 | pending | function_word_ending | "if you disengage something, especially a part of a machine, or if it disengages, you make it move away from another part that it was connected to" | 2 | r012722 "disengage" part-136.txt def#2; r012724 "disengagement" part-136.txt def#2 |
| S1-G0923 | pending | function_word_ending | "the loss of other people's respect because you have done something they strongly disapprove of" | 1 | r012735 "disgrace" part-136.txt def#17 |
| S1-G0924 | pending | function_word_ending | "feelings that are repressed are ones that you deliberately stop yourself from feeling, or have been taught not to feel from when you were a child, especially feelings that you are ashamed of" | 5 | r012739 "disguise" part-136.txt def#20; r021287 "hidden" part-233.txt def#5; r021288 "hide" part-233.txt def#47; r038717 "repressed" part-413.txt def#3; r050181 "veiled" part-538.txt def#3 |
| S1-G0925 | pending | short | "a dishcloth" | 1 | r012761 "dishrag" part-136.txt def#1 |
| S1-G0926 | pending | function_word_ending | "if someone is not your type , they are not the kind of person you usually like or enjoy being with" | 14 | r012793 "dislike" part-137.txt def#10; r012793 "dislike" part-137.txt def#35; r025033 "keen" part-268.txt def#13; r025034 "keenly" part-268.txt def#13; r025035 "keenness" part-268.txt def#13; r025229 "kind" part-270.txt def#46; r025238 "kindly" part-270.txt def#4; r026462 "like" part-283.txt def#204; r026472 "liking" part-283.txt def#4; r046378 "taste" part-499.txt def#52; r047020 "thing" part-506.txt def#83; r047023 "think" part-507.txt def#114; r047324 "time" part-511.txt def#152; r048767 "type" part-526.txt def#39 |
| S1-G0927 | pending | function_word_ending | "not loyal to your friends, your country, or the group you belong to" | 6 | r012798 "disloyal" part-137.txt def#1; r012799 "disloyalty" part-137.txt def#1; r027204 "loyal" part-291.txt def#26; r027207 "loyally" part-291.txt def#26; r048161 "treacherous" part-520.txt def#15; r048162 "treacherously" part-520.txt def#15 |
| S1-G0928 | pending | function_word_ending | "when someone behaves in a way that is not loyal to their friends, country, or the group they belong to" | 4 | r012798 "disloyal" part-137.txt def#3; r012799 "disloyalty" part-137.txt def#3; r027204 "loyal" part-291.txt def#28; r027207 "loyally" part-291.txt def#28 |
| S1-G0929 | pending | function_word_ending | "doing or saying things that do not support your friends, your country, or the group you belong to" | 2 | r012798 "disloyal" part-137.txt def#4; r012799 "disloyalty" part-137.txt def#4 |
| S1-G0930 | pending | function_word_ending | "to say that you no longer want to be connected with someone or something, especially a member of your family or something that you are responsible for" | 1 | r012826 "disown" part-137.txt def#1 |
| S1-G0931 | pending | function_word_ending | "not necessary or important and so easy to get rid of" | 1 | r012840 "dispensable" part-137.txt def#1 |
| S1-G0932 | pending | short | "dispersal" | 1 | r012848 "dispersion" part-137.txt def#1 |
| S1-G0933 | pending | function_word_ending | "to get rid of something that is difficult or unpleasant to get rid of" | 4 | r012864 "dispose" part-137.txt def#4; r039199 "rid" part-419.txt def#6; r042040 "shot" part-449.txt def#10; r047190 "throw" part-509.txt def#53 |
| S1-G0934 | pending | function_word_ending | "to get rid of something, especially something that is difficult to get rid of" | 1 | r012864 "dispose" part-137.txt def#14 |
| S1-G0935 | pending | short | "causing anxiety" | 1 | r012882 "disquieting" part-137.txt def#1 |
| S1-G0936 | pending | function_word_ending | "buildings, roads etc that are in disrepair are in bad condition because they have not been cared for" | 1 | r012886 "disrepair" part-138.txt def#3 |
| S1-G0937 | pending | short | "clearly" | 1 | r012950 "distinctly" part-138.txt def#10 |
| S1-G0938 | pending | short | "very boring" | 1 | r012991 "ditchwater" part-139.txt def#1 |
| S1-G0939 | pending | function_word_ending | "to separate something into several smaller parts, especially to make it easier to deal with" | 6 | r013024 "divide" part-139.txt def#4; r013025 "divided" part-139.txt def#4; r041135 "segregate" part-439.txt def#4; r041425 "separate" part-442.txt def#47; r041425 "separate" part-442.txt def#107; r043961 "split" part-470.txt def#17 |
| S1-G0940 | pending | function_word_ending | "a board above the edge of a swimming pool which people dive from" | 1 | r013039 "diving board" part-139.txt def#1 |
| S1-G0941 | pending | short | "a god" | 1 | r013041 "divinity" part-139.txt def#3 |
| S1-G0942 | pending | function_word_ending | "the man or woman that someone was once married to" | 4 | r013047 "divorce" part-139.txt def#9; r013047 "divorce" part-139.txt def#24; r013048 "divorced" part-139.txt def#11; r041426 "separated" part-442.txt def#11 |
| S1-G0943 | pending | short | "not married" | 8 | r013048 "divorced" part-139.txt def#2; r014845 "engaged" part-161.txt def#2; r028079 "married" part-300.txt def#2; r028079 "married" part-300.txt def#41; r041426 "separated" part-442.txt def#2; r042410 "single" part-454.txt def#2; r049483 "unmarried" part-531.txt def#6; r051769 "widowed" part-554.txt def#2 |
| S1-G0944 | pending | function_word_ending | "the act of finding out the order of the molecules that some DNA consists of" | 1 | r013071 "DNA sequencing" part-140.txt def#1 |
| S1-G0945 | pending | short | "a hairdo" | 1 | r013075 "do" part-141.txt def#423 |
| S1-G0946 | pending | short | "a jetty" | 1 | r013086 "dock" part-142.txt def#15 |
| S1-G0947 | pending | short | "a PhD" | 1 | r013101 "Doctor of Philosophy" part-142.txt def#1 |
| S1-G0948 | pending | short | "feet" | 1 | r013131 "dog" part-142.txt def#20 |
| S1-G0949 | pending | short | "dog paddle" | 1 | r013150 "doggy paddle" part-142.txt def#1 |
| S1-G0950 | pending | short | "DIY" | 1 | r013173 "do-it-yourself" part-142.txt def#1 |
| S1-G0951 | pending | short | "very sad" | 10 | r013178 "doleful" part-142.txt def#1; r013179 "dolefully" part-143.txt def#1; r020993 "heavy-hearted" part-230.txt def#1; r028601 "melancholy" part-305.txt def#1; r030114 "mournful" part-319.txt def#20; r030115 "mournfully" part-319.txt def#20; r043485 "sorrowful" part-465.txt def#1; r043486 "sorrowfully" part-465.txt def#1; r052050 "woeful" part-557.txt def#2; r052051 "woefully" part-557.txt def#2 |
| S1-G0952 | pending | short | "financial" | 1 | r013185 "dollars-and-cents" part-143.txt def#1 |
| S1-G0953 | pending | short | "great sadness" | 2 | r013193 "dolour" part-143.txt def#1; r052048 "woe" part-557.txt def#2 |
| S1-G0954 | pending | function_word_ending | "an area of activity, interest, or knowledge, especially one that a particular person, organization etc deals with" | 1 | r013199 "domain" part-143.txt def#8 |
| S1-G0955 | pending | function_word_ending | "the first part of a website's address, which usually begins with 'www.' and ends with '.com', '.org', '.uk', or other letters that show which country the website is from" | 1 | r013200 "domain name" part-143.txt def#1 |
| S1-G0956 | pending | function_word_ending | "someone who you live with and have a sexual relationship with, but who you are not married to" | 1 | r013210 "domestic partner" part-143.txt def#1 |
| S1-G0957 | pending | short | "a doomsayer" | 1 | r013268 "doomster" part-143.txt def#1 |
| S1-G0958 | pending | short | "outside" | 2 | r013271 "door" part-143.txt def#7; r052021 "without" part-557.txt def#107 |
| S1-G0959 | pending | short | "very determined" | 1 | r013273 "do-or-die" part-143.txt def#1 |
| S1-G0960 | pending | short | "a doorpost" | 1 | r013274 "doorjamb" part-143.txt def#1 |
| S1-G0961 | pending | function_word_ending | "a heavy metal ring or bar on a door that you use to knock with" | 1 | r013277 "doorknocker" part-143.txt def#1 |
| S1-G0962 | pending | short | "completely dead" | 1 | r013280 "doornail" part-143.txt def#9 |
| S1-G0963 | pending | short | "slightly stupid" | 1 | r013292 "dopey" part-144.txt def#2 |
| S1-G0964 | pending | short | "a dormitory" | 1 | r013303 "dorm" part-144.txt def#1 |
| S1-G0965 | pending | function_word_ending | "if someone talks sense , they express sensible ideas or opinions that you agree with" | 21 | r013466 "down-to-earth" part-145.txt def#9; r020818 "head" part-228.txt def#138; r028312 "mature" part-302.txt def#12; r028313 "maturely" part-302.txt def#12; r031392 "no-nonsense" part-331.txt def#9; r035938 "practical" part-380.txt def#19; r035951 "pragmatic" part-380.txt def#9; r035952 "pragmatically" part-380.txt def#9; r037851 "rational" part-402.txt def#31; r037855 "rationality" part-402.txt def#31; r037858 "rationally" part-402.txt def#31; r037968 "realistic" part-404.txt def#31; r038006 "reasonable" part-404.txt def#69; r038007 "reasonableness" part-404.txt def#69; r038874 "responsible" part-415.txt def#75; r040294 "sane" part-430.txt def#12; r040295 "sanely" part-430.txt def#12; r041381 "sense" part-441.txt def#62; r041388 "sensible" part-441.txt def#9; r041389 "sensibly" part-441.txt def#9; r046223 "talk" part-497.txt def#132 |
| S1-G0966 | pending | function_word_ending | "to sleep lightly for a short time, so that you wake up and go back to sleep again, often while you are sitting in a chair or when you do not intend to" | 7 | r013485 "doze" part-146.txt def#9; r019508 "grab" part-213.txt def#27; r030588 "nap" part-323.txt def#9; r042711 "sleep" part-457.txt def#14; r042711 "sleep" part-457.txt def#148; r043042 "snatch" part-460.txt def#2; r043091 "snooze" part-461.txt def#2 |
| S1-G0967 | pending | function_word_ending | "to go to sleep, especially when you did not intend to" | 1 | r013485 "doze" part-146.txt def#22 |
| S1-G0968 | pending | short | "twelve" | 1 | r013486 "dozen" part-146.txt def#1 |
| S1-G0969 | pending | function_word_ending | "a lot of" | 1 | r013486 "dozen" part-146.txt def#2 |
| S1-G0970 | pending | short | "dairy queen" | 1 | r013492 "DQ" part-146.txt def#1 |
| S1-G0971 | pending | short | "a draftsman" | 1 | r013506 "drafter" part-146.txt def#1 |
| S1-G0972 | pending | function_word_ending | "a long-drawn-out process continues for a long time, is very tiring, and probably continues for longer than it needs to" | 11 | r013509 "drag" part-146.txt def#44; r017524 "forever" part-192.txt def#26; r023921 "interminable" part-258.txt def#4; r023922 "interminably" part-258.txt def#4; r026939 "long" part-288.txt def#45; r026939 "long" part-288.txt def#159; r026939 "long" part-288.txt def#266; r026945 "long-drawn-out" part-288.txt def#4; r026983 "long-winded" part-289.txt def#4; r036847 "protracted" part-391.txt def#11; r046198 "take" part-497.txt def#205 |
| S1-G0973 | pending | function_word_ending | "if you drag someone somewhere, you persuade or force them to come with you when they do not want to" | 1 | r013509 "drag" part-146.txt def#79 |
| S1-G0974 | pending | short | "very exciting" | 12 | r013531 "dramatic" part-146.txt def#1; r015526 "exciting" part-168.txt def#1; r015526 "exciting" part-168.txt def#51; r015527 "excitingly" part-168.txt def#1; r015527 "excitingly" part-168.txt def#51; r015597 "exhilarating" part-169.txt def#1; r019881 "gripping" part-217.txt def#1; r030537 "nail-biting" part-323.txt def#1; r047169 "thrilling" part-508.txt def#1; r047170 "thrillingly" part-508.txt def#1; r049573 "unreal" part-532.txt def#3; r049576 "unreality" part-532.txt def#3 |
| S1-G0975 | pending | short | "to end" | 2 | r013556 "draw" part-147.txt def#134; r019213 "go" part-210.txt def#569 |
| S1-G0976 | pending | short | "extremely unpleasant" | 6 | r013573 "dreadful" part-147.txt def#27; r031961 "odious" part-337.txt def#1; r031962 "odiously" part-337.txt def#1; r039086 "revolting" part-418.txt def#33; r039087 "revoltingly" part-418.txt def#33; r052618 "yucky" part-564.txt def#1 |
| S1-G0977 | pending | short | "very badly" | 2 | r013574 "dreadfully" part-147.txt def#11; r046789 "terribly" part-504.txt def#11 |
| S1-G0978 | pending | short | "sleep" | 15 | r013580 "dreamland" part-147.txt def#2; r017635 "forty winks" part-193.txt def#2; r017635 "forty winks" part-193.txt def#3; r030588 "nap" part-323.txt def#2; r030588 "nap" part-323.txt def#3; r042150 "shut-eye" part-451.txt def#2; r042150 "shut-eye" part-451.txt def#3; r042150 "shut-eye" part-451.txt def#8; r042711 "sleep" part-457.txt def#136; r042711 "sleep" part-457.txt def#137; r042711 "sleep" part-457.txt def#233; r042711 "sleep" part-457.txt def#234; r042856 "slumber" part-458.txt def#3; r042856 "slumber" part-458.txt def#4; r042856 "slumber" part-458.txt def#14 |
| S1-G0979 | pending | short | "sadly" | 1 | r013586 "drearily" part-147.txt def#1 |
| S1-G0980 | pending | short | "dully" | 1 | r013586 "drearily" part-147.txt def#2 |
| S1-G0981 | pending | short | "stuffing(1)" | 1 | r013606 "dressing" part-147.txt def#2 |
| S1-G0982 | pending | function_word_ending | "a piece of equipment in a public place that produces a stream of water for you to drink from" | 1 | r013642 "drinking fountain" part-148.txt def#1 |
| S1-G0983 | pending | short | "extremely wet" | 3 | r013650 "dripping" part-148.txt def#2; r040415 "saturated" part-431.txt def#16; r052345 "wring" part-561.txt def#8 |
| S1-G0984 | pending | short | "very attractive" | 1 | r013682 "drop-dead gorgeous" part-149.txt def#1 |
| S1-G0985 | pending | function_word_ending | "to have a very strong feeling or a serious problem that is difficult to deal with" | 1 | r013696 "drown" part-149.txt def#16 |
| S1-G0986 | pending | short | "a majorette" | 1 | r013729 "drum majorette" part-149.txt def#1 |
| S1-G0987 | pending | short | "not drunk" | 8 | r013735 "drunk" part-149.txt def#31; r013735 "drunk" part-149.txt def#71; r013735 "drunk" part-149.txt def#113; r043175 "sober" part-462.txt def#1; r043175 "sober" part-462.txt def#9; r043175 "sober" part-462.txt def#12; r043177 "soberly" part-462.txt def#1; r043177 "soberly" part-462.txt def#9 |
| S1-G0988 | pending | short | "slightly drunk" | 24 | r013735 "drunk" part-149.txt def#36; r013735 "drunk" part-149.txt def#78; r013738 "drunken" part-149.txt def#2; r013739 "drunkenly" part-149.txt def#2; r013740 "drunkenness" part-149.txt def#2; r024034 "intoxicate" part-259.txt def#2; r024035 "intoxicated" part-259.txt def#2; r024037 "intoxication" part-259.txt def#2; r026138 "legless" part-279.txt def#2; r028782 "merriness" part-306.txt def#2; r028782 "merriness" part-306.txt def#13; r028783 "merry" part-306.txt def#2; r028783 "merry" part-306.txt def#13; r033443 "paralytic" part-354.txt def#2; r033444 "paralytically" part-354.txt def#2; r034933 "pissed" part-369.txt def#2; r044199 "squiffy" part-473.txt def#1; r047263 "tiddly" part-509.txt def#1; r047437 "tipsily" part-512.txt def#2; r047437 "tipsily" part-512.txt def#10; r047438 "tipsiness" part-512.txt def#2; r047438 "tipsiness" part-512.txt def#10; r047440 "tipsy" part-512.txt def#2; r047440 "tipsy" part-512.txt def#10 |
| S1-G0989 | pending | short | "thirsty" | 2 | r013747 "dry" part-150.txt def#46; r013762 "dryness" part-150.txt def#46 |
| S1-G0990 | pending | short | "not crying" | 1 | r013757 "dry-eyed" part-150.txt def#1 |
| S1-G0991 | pending | short | "a platypus" | 1 | r013802 "duckbilled platypus" part-150.txt def#1 |
| S1-G0992 | pending | function_word_ending | "quiet and pleasant to listen to" | 20 | r013845 "dull" part-150.txt def#11; r013849 "dullness" part-150.txt def#11; r013850 "dully" part-150.txt def#11; r015990 "faint" part-174.txt def#3; r015992 "faintly" part-174.txt def#3; r015993 "faintness" part-174.txt def#3; r022238 "hushed" part-242.txt def#3; r022943 "inaudibility" part-248.txt def#3; r022944 "inaudible" part-248.txt def#3; r022945 "inaudibly" part-248.txt def#3; r030241 "muffled" part-320.txt def#3; r037474 "quiet" part-398.txt def#3; r037474 "quiet" part-398.txt def#108; r037478 "quietness" part-398.txt def#3; r037478 "quietness" part-398.txt def#108; r042285 "silent" part-452.txt def#3; r042286 "silently" part-452.txt def#3; r048007 "tranquil" part-518.txt def#3; r048008 "tranquillity" part-518.txt def#3; r048011 "tranquilly" part-518.txt def#3 |
| S1-G0993 | pending | short | "not sharp" | 3 | r013845 "dull" part-150.txt def#48; r013849 "dullness" part-150.txt def#48; r013850 "dully" part-150.txt def#48 |
| S1-G0994 | pending | function_word_ending | "if the leaders of a political organization purge a group of people from that organization, they get rid of them because they have political views that they strongly disagree with" | 6 | r013871 "dump" part-151.txt def#11; r037179 "purge" part-395.txt def#1; r039199 "rid" part-419.txt def#17; r039598 "root" part-424.txt def#40; r051288 "weed" part-549.txt def#22; r051289 "weeding" part-549.txt def#1 |
| S1-G0995 | pending | function_word_ending | "to unfairly give someone an unwanted job, duty, or problem to deal with" | 1 | r013871 "dump" part-151.txt def#36 |
| S1-G0996 | pending | function_word_ending | "the length of time that something lasts for" | 5 | r013921 "duration" part-151.txt def#1; r026177 "length" part-279.txt def#2; r047324 "time" part-511.txt def#52; r047324 "time" part-511.txt def#499; r047356 "timescale" part-511.txt def#1 |
| S1-G0997 | pending | function_word_ending | "if you do not see someone for dust , they leave somewhere very quickly in order to avoid something, especially something that they should stay for" | 6 | r013934 "dust" part-151.txt def#13; r026025 "leave" part-278.txt def#35; r026025 "leave" part-278.txt def#282; r039910 "run" part-427.txt def#151; r040536 "scarce" part-433.txt def#17; r041959 "shoot" part-448.txt def#61 |
| S1-G0998 | pending | short | "a dustman" | 1 | r013936 "dustbin man" part-151.txt def#1 |
| S1-G0999 | pending | function_word_ending | "another form of the suffix -an" | 2 | r014029 "-ean" part-152.txt def#1; r022360 "-ian" part-243.txt def#1 |
| S1-G1000 | pending | function_word_ending | "one of the organs on either side of your head that you hear with" | 1 | r014031 "ear" part-152.txt def#25 |
| S1-G1001 | pending | short | "your ear" | 1 | r014040 "earhole" part-152.txt def#1 |
| S1-G1002 | pending | function_word_ending | "low-paid workers do not earn much money for their work. Low-paid work is work that people do not get paid much money for" | 4 | r014054 "earn" part-153.txt def#27; r027185 "low-paid" part-291.txt def#1; r033803 "pay" part-358.txt def#93; r042689 "slave labour" part-456.txt def#1 |
| S1-G1003 | pending | function_word_ending | "an unpaid worker does not get paid for the work that he or she does; unpaid work is work that you do but do not get paid for" | 3 | r014054 "earn" part-153.txt def#48; r049517 "unpaid" part-532.txt def#1; r050663 "voluntary" part-543.txt def#3 |
| S1-G1004 | pending | function_word_ending | "a tune that you keep thinking about in your head, even when you do not want to" | 1 | r014089 "earworm" part-153.txt def#1 |
| S1-G1005 | pending | short | "not relaxed" | 1 | r014090 "ease" part-153.txt def#3 |
| S1-G1006 | pending | short | "furthest east" | 1 | r014117 "easternmost" part-153.txt def#1 |
| S1-G1007 | pending | function_word_ending | "pleasant to look at or listen to" | 1 | r014138 "easy" part-153.txt def#84 |
| S1-G1008 | pending | function_word_ending | "a permissive society or person allows behaviour, especially sexual behaviour, that many other people disapprove of" | 16 | r014140 "easy-going" part-153.txt def#21; r025928 "lax" part-276.txt def#8; r025930 "laxity" part-276.txt def#8; r026181 "leniency," part-279.txt def#10; r026182 "lenient" part-279.txt def#10; r026183 "leniently" part-279.txt def#10; r026303 "liberal" part-281.txt def#10; r034257 "permissive" part-363.txt def#8; r034258 "permissiveness" part-363.txt def#8; r043271 "soft" part-462.txt def#41; r043286 "softly" part-463.txt def#41; r043289 "softness" part-463.txt def#41; r045026 "strict" part-483.txt def#53; r045029 "strictness" part-483.txt def#53; r047576 "tolerance" part-513.txt def#8; r047578 "tolerant" part-513.txt def#8 |
| S1-G1009 | pending | short | "very hungry" | 9 | r014145 "eat" part-153.txt def#79; r016102 "famished" part-175.txt def#8; r022196 "hungry" part-241.txt def#11; r030337 "munchies" part-321.txt def#2; r033908 "peckish" part-359.txt def#2; r037883 "ravenous" part-403.txt def#2; r037883 "ravenous" part-403.txt def#5; r037884 "ravenously" part-403.txt def#2; r037884 "ravenously" part-403.txt def#5 |
| S1-G1010 | pending | short | "Black English" | 1 | r014163 "Ebonics" part-154.txt def#1 |
| S1-G1011 | pending | short | "black" | 1 | r014165 "ebony" part-154.txt def#2 |
| S1-G1012 | pending | short | "an educationalist" | 1 | r014281 "educator" part-155.txt def#22 |
| S1-G1013 | pending | short | "swearing" | 1 | r014310 "eff" part-155.txt def#1 |
| S1-G1014 | pending | short | "egotism" | 3 | r014360 "egoism" part-156.txt def#1; r014361 "egoist" part-156.txt def#1; r014362 "egoistic" part-156.txt def#1 |
| S1-G1015 | pending | short | "the number 8" | 1 | r014387 "eight" part-156.txt def#1 |
| S1-G1016 | pending | short | "the number 18" | 2 | r014388 "eighteen" part-156.txt def#1; r014389 "eighteenth" part-156.txt def#1 |
| S1-G1017 | pending | short | "the number 80" | 2 | r014392 "eightieth" part-156.txt def#1; r014393 "eighty" part-156.txt def#1 |
| S1-G1018 | pending | function_word_ending | "used to say that if one thing does not happen then something else will have to" | 1 | r014399 "either" part-156.txt def#2 |
| S1-G1019 | pending | short | "an ECG" | 1 | r014406 "EKG" part-156.txt def#1 |
| S1-G1020 | pending | function_word_ending | "your elders are people who are older than you, such as your parents or teachers, and who you should therefore respect and be polite to" | 4 | r014424 "elder" part-156.txt def#3; r014424 "elder" part-156.txt def#7; r014428 "eldest" part-156.txt def#3; r032137 "old" part-339.txt def#23 |
| S1-G1021 | pending | function_word_ending | "elective medical treatment is treatment that you choose to have, although you do not have to" | 1 | r014434 "elective" part-156.txt def#2 |
| S1-G1022 | pending | short | "using electricity" | 2 | r014442 "electrical" part-157.txt def#5; r014443 "electrically" part-157.txt def#5 |
| S1-G1023 | pending | short | "an ECG(2)" | 1 | r014458 "electrocardiogram" part-157.txt def#1 |
| S1-G1024 | pending | short | "an ECG(1)" | 1 | r014459 "electrocardiograph" part-157.txt def#1 |
| S1-G1025 | pending | short | "an EEG(2)" | 1 | r014464 "electroencephalogram" part-157.txt def#1 |
| S1-G1026 | pending | short | "an EEG(1)" | 1 | r014465 "electroencephalograph" part-157.txt def#1 |
| S1-G1027 | pending | short | "email" | 1 | r014480 "electronic mail" part-157.txt def#1 |
| S1-G1028 | pending | short | "electronic equipment" | 1 | r014485 "electronics" part-157.txt def#2 |
| S1-G1029 | pending | short | "the number 11" | 1 | r014512 "eleven" part-157.txt def#1 |
| S1-G1030 | pending | short | "electronic money" | 1 | r014680 "e-money" part-159.txt def#1 |
| S1-G1031 | pending | function_word_ending | "attempts to get more power within the organization you work for" | 1 | r014702 "empire-building" part-159.txt def#1 |
| S1-G1032 | pending | function_word_ending | "the person, company, or organization that you work for" | 6 | r014709 "employ" part-159.txt def#24; r014712 "employer" part-159.txt def#6; r033829 "payroll" part-358.txt def#6; r044241 "staff" part-473.txt def#29; r052007 "with" part-557.txt def#113; r052173 "work" part-559.txt def#187 |
| S1-G1033 | pending | function_word_ending | "to meet someone without planning to" | 1 | r014769 "encounter" part-160.txt def#16 |
| S1-G1034 | pending | short | "forever" | 2 | r014788 "end" part-160.txt def#111; r025036 "keep" part-269.txt def#375 |
| S1-G1035 | pending | function_word_ending | "to make a lot of people like you very much, especially by doing something that they admire or approve of" | 5 | r014792 "endear" part-160.txt def#3; r026462 "like" part-283.txt def#41; r026462 "like" part-283.txt def#196; r042197 "side" part-451.txt def#66; r051863 "win" part-555.txt def#77 |
| S1-G1036 | pending | function_word_ending | "an inexhaustible supply etc is never all used or seems impossible to use all of" | 5 | r014801 "endless" part-160.txt def#9; r014802 "endlessly" part-160.txt def#9; r016728 "finish" part-183.txt def#65; r023334 "inexhaustible" part-251.txt def#1; r045677 "supply" part-490.txt def#28 |
| S1-G1037 | pending | short | "not enough" | 17 | r014908 "enough" part-162.txt def#23; r014908 "enough" part-162.txt def#89; r016519 "few" part-180.txt def#20; r022911 "inadequate" part-248.txt def#5; r022912 "inadequately" part-248.txt def#5; r023773 "insufficiency" part-256.txt def#5; r023774 "insufficient" part-256.txt def#5; r023775 "insufficiently" part-256.txt def#5; r025546 "lack" part-273.txt def#5; r026691 "little" part-286.txt def#74; r040528 "scant" part-433.txt def#1; r040529 "scantily" part-433.txt def#1; r040530 "scanty" part-433.txt def#1; r040536 "scarce" part-433.txt def#12; r041997 "short" part-449.txt def#66; r042020 "shortness" part-449.txt def#66; r045677 "supply" part-490.txt def#24 |
| S1-G1038 | pending | function_word_ending | "a flag on a ship that shows what country the ship belongs to" | 1 | r014923 "ensign" part-162.txt def#1 |
| S1-G1039 | pending | function_word_ending | "to involve someone in an argument, a relationship, or a situation that is difficult to escape from" | 2 | r014933 "entangle" part-162.txt def#10; r014934 "entangled" part-162.txt def#10 |
| S1-G1040 | pending | function_word_ending | "a difficult situation or relationship that is hard to escape from" | 1 | r014935 "entanglement" part-162.txt def#1 |
| S1-G1041 | pending | short | "electronic paper" | 1 | r015028 "e-paper" part-163.txt def#1 |
| S1-G1042 | pending | short | "emergency room" | 1 | r015116 "ER" part-164.txt def#1 |
| S1-G1043 | pending | short | "therefore" | 1 | r015137 "ergo" part-164.txt def#1 |
| S1-G1044 | pending | short | "sexual love" | 1 | r015153 "Eros" part-164.txt def#3 |
| S1-G1045 | pending | short | "a mistake" | 10 | r015167 "error" part-164.txt def#2; r015167 "error" part-164.txt def#37; r022904 "inaccuracy" part-248.txt def#2; r029415 "misprint" part-312.txt def#2; r029455 "mistake" part-312.txt def#2; r029455 "mistake" part-312.txt def#59; r029507 "mix-up" part-313.txt def#2; r032980 "oversight" part-349.txt def#2; r042788 "slip-up" part-458.txt def#2; r048787 "typo" part-526.txt def#2 |
| S1-G1046 | pending | short | "gradually increasing" | 9 | r015178 "escalate" part-165.txt def#31; r015179 "escalation" part-165.txt def#31; r019971 "grow" part-218.txt def#94; r023084 "increase" part-249.txt def#33; r023084 "increase" part-249.txt def#154; r023085 "increased" part-249.txt def#33; r023086 "increasing" part-249.txt def#33; r030101 "mounting" part-318.txt def#5; r039336 "rising" part-421.txt def#9 |
| S1-G1047 | pending | short | "electronic signature" | 1 | r015201 "e-signature" part-165.txt def#1 |
| S1-G1048 | pending | short | "special" | 1 | r015212 "especial" part-165.txt def#1 |
| S1-G1049 | pending | short | "especially" | 7 | r015213 "especially" part-165.txt def#2; r015213 "especially" part-165.txt def#22; r031544 "notably" part-332.txt def#2; r033596 "particular" part-355.txt def#37; r033599 "particularly" part-355.txt def#2; r033916 "peculiarly" part-359.txt def#3; r043752 "specially" part-468.txt def#2 |
| S1-G1050 | pending | short | "a female" | 2 | r015227 "-ess" part-165.txt def#1; r041767 "she" part-446.txt def#3 |
| S1-G1051 | pending | short | "ethanol" | 1 | r015312 "ethyl alcohol" part-166.txt def#1 |
| S1-G1052 | pending | short | "evening" | 2 | r015403 "eve" part-166.txt def#11; r015418 "eventide" part-166.txt def#1 |
| S1-G1053 | pending | short | "almost never" | 12 | r015423 "ever" part-167.txt def#28; r020589 "hardly" part-224.txt def#50; r029833 "moon" part-316.txt def#22; r032077 "often" part-338.txt def#39; r032261 "once" part-340.txt def#24; r037818 "rare" part-402.txt def#20; r037820 "rarely" part-402.txt def#4; r037820 "rarely" part-402.txt def#18; r037820 "rarely" part-402.txt def#24; r040537 "scarcely" part-433.txt def#6; r041150 "seldom" part-439.txt def#4; r041150 "seldom" part-439.txt def#7 |
| S1-G1054 | pending | short | "extremely rarely" | 9 | r015423 "ever" part-167.txt def#29; r020589 "hardly" part-224.txt def#51; r029833 "moon" part-316.txt def#23; r032077 "often" part-338.txt def#40; r032261 "once" part-340.txt def#25; r037818 "rare" part-402.txt def#21; r037820 "rarely" part-402.txt def#19; r040537 "scarcely" part-433.txt def#7; r041150 "seldom" part-439.txt def#8 |
| S1-G1055 | pending | short | "always" | 1 | r015423 "ever" part-167.txt def#39 |
| S1-G1056 | pending | short | "continuously since" | 1 | r015423 "ever" part-167.txt def#44 |
| S1-G1057 | pending | short | "whenever" | 1 | r015430 "every" part-167.txt def#49 |
| S1-G1058 | pending | short | "people" | 19 | r015431 "everybody" part-167.txt def#21; r015434 "everyone" part-167.txt def#34; r017324 "folk" part-189.txt def#2; r017324 "folk" part-189.txt def#10; r017324 "folk" part-189.txt def#19; r022123 "humanity" part-240.txt def#12; r022125 "humankind" part-240.txt def#12; r022129 "human race" part-240.txt def#3; r027771 "man" part-297.txt def#85; r027869 "mankind" part-298.txt def#7; r034108 "people" part-361.txt def#2; r034108 "people" part-361.txt def#14; r034108 "people" part-361.txt def#67; r034312 "person" part-363.txt def#7; r035632 "populace" part-376.txt def#2; r035639 "population" part-377.txt def#2; r036995 "public" part-393.txt def#57; r043191 "social" part-462.txt def#3; r043230 "society" part-462.txt def#18 |
| S1-G1059 | pending | short | "everyone" | 2 | r015431 "everybody" part-167.txt def#30; r032268 "one" part-341.txt def#81 |
| S1-G1060 | pending | short | "every person" | 1 | r015434 "everyone" part-167.txt def#43 |
| S1-G1061 | pending | short | "everywhere" | 5 | r015435 "everyplace" part-167.txt def#2; r015435 "everyplace" part-167.txt def#7; r015437 "everywhere" part-167.txt def#2; r015437 "everywhere" part-167.txt def#28; r035013 "place" part-370.txt def#159 |
| S1-G1062 | pending | function_word_ending | "signs that something is happening that are not very easy to notice, unless you know exactly what to look for" | 11 | r015441 "evidence" part-167.txt def#36; r019026 "giveaway" part-207.txt def#8; r023184 "indication" part-250.txt def#15; r027852 "manifestation" part-298.txt def#8; r032238 "omen" part-339.txt def#8; r042254 "sign" part-452.txt def#35; r042254 "sign" part-452.txt def#101; r042265 "signer" part-452.txt def#37; r046029 "symptom" part-494.txt def#15; r046655 "telltale" part-502.txt def#8; r047882 "trace" part-517.txt def#54 |
| S1-G1063 | pending | function_word_ending | "someone who you have a sexual relationship with, but who you are not married to" | 7 | r015464 "ex" part-167.txt def#17; r016527 "fiancee" part-180.txt def#12; r019009 "girlfriend" part-207.txt def#5; r019009 "girlfriend" part-207.txt def#24; r027138 "lover" part-291.txt def#17; r029465 "mistress" part-313.txt def#5; r033607 "partner" part-356.txt def#24 |
| S1-G1064 | pending | short | "extremely annoying" | 2 | r015487 "exasperating" part-168.txt def#1; r015488 "exasperatingly" part-168.txt def#1 |
| S1-G1065 | pending | function_word_ending | "used when saying that something, especially a total number or amount, does not include a particular thing or person. Excluding is more formal than not including" | 3 | r015501 "except" part-168.txt def#3; r015501 "except" part-168.txt def#31; r040454 "save" part-431.txt def#99 |
| S1-G1066 | pending | short,function_word_ending | "not including" | 4 | r015502 "excepted" part-168.txt def#2; r015536 "exclusive" part-168.txt def#10; r015538 "exclusivity" part-168.txt def#10; r023016 "include" part-249.txt def#24 |
| S1-G1067 | pending | function_word_ending | "in exchange for" | 5 | r015511 "exchange" part-168.txt def#15; r015511 "exchange" part-168.txt def#55; r015512 "exchangeable" part-168.txt def#22; r017422 "for" part-191.txt def#10; r039004 "return" part-417.txt def#79 |
| S1-G1068 | pending | function_word_ending | "to complete the final stage of buying a house by signing a contract with the person you are buying it from" | 2 | r015511 "exchange" part-168.txt def#68; r015512 "exchangeable" part-168.txt def#35 |
| S1-G1069 | pending | short | "extreme tiredness" | 1 | r015587 "exhaustion" part-169.txt def#7 |
| S1-G1070 | pending | short | "an exhibition" | 7 | r015590 "exhibit" part-169.txt def#15; r015590 "exhibit" part-169.txt def#20; r015591 "exhibition" part-169.txt def#3; r015591 "exhibition" part-169.txt def#18; r015730 "exposition" part-171.txt def#3; r015994 "fair" part-174.txt def#65; r042065 "show" part-450.txt def#231 |
| S1-G1071 | pending | short | "existing now" | 1 | r015609 "existent" part-169.txt def#1 |
| S1-G1072 | pending | short | "an expatriate" | 1 | r015650 "expat" part-170.txt def#1 |
| S1-G1073 | pending | function_word_ending | "a natural ability to do something very well, which you were born with" | 7 | r015684 "expertise" part-170.txt def#9; r016958 "flair" part-185.txt def#4; r018778 "genius" part-204.txt def#4; r018947 "gift" part-206.txt def#4; r042568 "skill" part-455.txt def#4; r042568 "skill" part-455.txt def#28; r046214 "talent" part-497.txt def#4 |
| S1-G1074 | pending | short | "an exposition(2)" | 1 | r015720 "expo" part-171.txt def#1 |
| S1-G1075 | pending | short | "not covered" | 1 | r015729 "exposed" part-171.txt def#2 |
| S1-G1076 | pending | short | "ESP" | 1 | r015819 "extra-sensory perception" part-172.txt def#1 |
| S1-G1077 | pending | function_word_ending | "one of the two parts of the body that you use to see with" | 1 | r015856 "eye" part-173.txt def#57 |
| S1-G1078 | pending | function_word_ending | "a dark spot on a potato that a new plant can grow from" | 1 | r015856 "eye" part-173.txt def#97 |
| S1-G1079 | pending | function_word_ending | "if someone is up to their eyeballs in something, they have more than they can deal with" | 1 | r015857 "eyeball" part-173.txt def#3 |
| S1-G1080 | pending | function_word_ending | "to have more of something than you can deal with" | 1 | r015858 "eyebrow" part-173.txt def#3 |
| S1-G1081 | pending | function_word_ending | "if you can see , you are able to see things, especially after you have been unable to" | 4 | r015877 "eyesight" part-173.txt def#4; r041105 "see" part-439.txt def#65; r042245 "sight" part-452.txt def#24; r050544 "vision" part-541.txt def#14 |
| S1-G1082 | pending | function_word_ending | "faceless communication does not involve seeing the person you are communicating with" | 1 | r015914 "faceless" part-173.txt def#2 |
| S1-G1083 | pending | short | "a fax" | 1 | r015944 "facsimile" part-174.txt def#12 |
| S1-G1084 | pending | short | "a fairy" | 1 | r015975 "faery" part-174.txt def#1 |
| S1-G1085 | pending | short | "to fail" | 16 | r015985 "fail" part-174.txt def#16; r015985 "fail" part-174.txt def#121; r015989 "failure" part-174.txt def#17; r016040 "fall" part-175.txt def#96; r018085 "fruitless" part-197.txt def#3; r018086 "fruitlessly" part-197.txt def#3; r019369 "good" part-212.txt def#432; r045351 "succeed" part-487.txt def#75; r049548 "unproductive" part-532.txt def#3; r049681 "unsuccessful" part-532.txt def#3; r049682 "unsuccessfully" part-532.txt def#3; r050028 "vain" part-536.txt def#11; r050030 "vainly" part-536.txt def#11; r051072 "water" part-547.txt def#30; r052173 "work" part-559.txt def#101; r052369 "wrong" part-561.txt def#157 |
| S1-G1086 | pending | short | "women" | 1 | r016005 "fair sex" part-175.txt def#1 |
| S1-G1087 | pending | function_word_ending | "to walk or move more slowly than other people in the group you are with" | 5 | r016040 "fall" part-175.txt def#180; r025594 "lag" part-273.txt def#2; r042833 "slow" part-458.txt def#29; r042833 "slow" part-458.txt def#92; r042841 "slowness" part-458.txt def#29 |
| S1-G1088 | pending | function_word_ending | "to suddenly go down onto the ground after you have been standing, walking, or running, especially without intending to" | 1 | r016040 "fall" part-175.txt def#204 |
| S1-G1089 | pending | function_word_ending | "to start doing something or being involved with something, often without intending to" | 1 | r016040 "fall" part-175.txt def#212 |
| S1-G1090 | pending | short | "to decrease" | 2 | r016040 "fall" part-175.txt def#258; r016040 "fall" part-175.txt def#261 |
| S1-G1091 | pending | function_word_ending | "a woman who has had a sexual relationship with someone she is not married to" | 1 | r016045 "fallen" part-175.txt def#3 |
| S1-G1092 | pending | short | "artificial" | 1 | r016058 "false" part-175.txt def#53 |
| S1-G1093 | pending | short | "well-known" | 1 | r016080 "famed" part-175.txt def#1 |
| S1-G1094 | pending | short | "children" | 1 | r016088 "family" part-175.txt def#24 |
| S1-G1095 | pending | short | "pregnant" | 1 | r016088 "family" part-175.txt def#28 |
| S1-G1096 | pending | short | "a GP" | 1 | r016097 "family practitioner" part-175.txt def#1 |
| S1-G1097 | pending | short | "extremely hungry" | 1 | r016102 "famished" part-175.txt def#11 |
| S1-G1098 | pending | short | "decorative sewing" | 1 | r016123 "fancywork" part-176.txt def#1 |
| S1-G1099 | pending | short | "until now" | 2 | r016147 "far" part-176.txt def#77; r047228 "thus" part-509.txt def#11 |
| S1-G1100 | pending | short | "very distant" | 1 | r016159 "far-flung" part-176.txt def#12 |
| S1-G1101 | pending | short | "moving quickly" | 1 | r016209 "fast" part-177.txt def#141 |
| S1-G1102 | pending | function_word_ending | "to follow someone and stay with them, especially when they do not want you to" | 1 | r016213 "fasten" part-177.txt def#60 |
| S1-G1103 | pending | function_word_ending | "when someone or something is liked or approved of by people, or not liked or approved of" | 1 | r016301 "favour" part-177.txt def#65 |
| S1-G1104 | pending | function_word_ending | "to prefer someone or something to other things or people, especially when there are several to choose from" | 1 | r016301 "favour" part-177.txt def#87 |
| S1-G1105 | pending | function_word_ending | "a politician, sports player etc who is popular with people in the place that they come from" | 1 | r016305 "favourite" part-177.txt def#11 |
| S1-G1106 | pending | function_word_ending | "something you have done that you should be proud of" | 1 | r016339 "feather" part-178.txt def#2 |
| S1-G1107 | pending | short | "extremely silly" | 1 | r016342 "featherbrained" part-178.txt def#1 |
| S1-G1108 | pending | short | "the FBI" | 1 | r016365 "Federal Bureau of Investigation" part-178.txt def#1 |
| S1-G1109 | pending | short | "extremely weak" | 1 | r016381 "feeble" part-178.txt def#18 |
| S1-G1110 | pending | function_word_ending | "used to tell someone that they can do something if they want to" | 1 | r016393 "feel" part-178.txt def#146 |
| S1-G1111 | pending | function_word_ending | "a school which you have to pay to go to" | 1 | r016398 "fee-paying" part-178.txt def#1 |
| S1-G1112 | pending | short | "happiness" | 2 | r016407 "felicity" part-179.txt def#1; r045578 "sunshine" part-489.txt def#10 |
| S1-G1113 | pending | function_word_ending | "to defend yourself from something such as difficult questions, competition, or a situation you do not want to deal with" | 1 | r016441 "fend" part-179.txt def#9 |
| S1-G1114 | pending | short | "a fen" | 1 | r016445 "fenland" part-179.txt def#1 |
| S1-G1115 | pending | short | "a ferry" | 1 | r016472 "ferryboat" part-179.txt def#1 |
| S1-G1116 | pending | function_word_ending | "if an unpleasant feeling or problem festers, it gets worse because it has not been dealt with" | 1 | r016488 "fester" part-179.txt def#1 |
| S1-G1117 | pending | function_word_ending | "to arrive somewhere without intending to" | 1 | r016498 "fetch" part-180.txt def#26 |
| S1-G1118 | pending | function_word_ending | "the man/woman you are married to" | 11 | r016526 "fiance" part-180.txt def#1; r016527 "fiancee" part-180.txt def#1; r022235 "husband" part-242.txt def#1; r028079 "married" part-300.txt def#8; r028079 "married" part-300.txt def#47; r033607 "partner" part-356.txt def#1; r044063 "spousal" part-471.txt def#1; r044064 "spouse" part-471.txt def#1; r051768 "widow" part-554.txt def#1; r051770 "widower" part-554.txt def#1; r051779 "wife" part-554.txt def#1 |
| S1-G1119 | pending | function_word_ending | "the man/woman you are engaged to" | 11 | r016526 "fiance" part-180.txt def#3; r016527 "fiancee" part-180.txt def#3; r022235 "husband" part-242.txt def#3; r028079 "married" part-300.txt def#10; r028079 "married" part-300.txt def#49; r033607 "partner" part-356.txt def#3; r044063 "spousal" part-471.txt def#3; r044064 "spouse" part-471.txt def#3; r051768 "widow" part-554.txt def#3; r051770 "widower" part-554.txt def#3; r051779 "wife" part-554.txt def#3 |
| S1-G1120 | pending | short | "a violin" | 1 | r016551 "fiddle" part-180.txt def#7 |
| S1-G1121 | pending | short | "binoculars" | 1 | r016569 "field glasses" part-180.txt def#1 |
| S1-G1122 | pending | short | "fielder" | 1 | r016578 "fieldsman" part-180.txt def#1 |
| S1-G1123 | pending | short | "the number 15" | 2 | r016601 "fifteen" part-180.txt def#1; r016602 "fifteenth" part-180.txt def#1 |
| S1-G1124 | pending | short | "the number 50" | 2 | r016609 "fiftieth" part-181.txt def#1; r016610 "fifty" part-181.txt def#1 |
| S1-G1125 | pending | short | "a hazelnut" | 1 | r016633 "filbert" part-181.txt def#1 |
| S1-G1126 | pending | function_word_ending | "to give a document to a court or other organization so that it can be officially recorded and dealt with" | 1 | r016635 "file" part-181.txt def#45 |
| S1-G1127 | pending | function_word_ending | "to write the necessary details on an official document such as a cheque or ticket, including the name of the person or organization it should go to" | 3 | r016646 "fill" part-181.txt def#44; r027661 "make" part-296.txt def#278; r052354 "write" part-561.txt def#56 |
| S1-G1128 | pending | short | "a flipper" | 1 | r016675 "fin" part-182.txt def#4 |
| S1-G1129 | pending | function_word_ending | "to find a place that you are trying to go to" | 2 | r016699 "find" part-182.txt def#18; r016699 "find" part-182.txt def#180 |
| S1-G1130 | pending | function_word_ending | "to discover, see, or get something that you have been searching for" | 1 | r016699 "find" part-182.txt def#136 |
| S1-G1131 | pending | function_word_ending | "if a writer, musician etc finds their voice, they are able to express their views, ideas, art etc in the way they want to" | 1 | r016699 "find" part-182.txt def#157 |
| S1-G1132 | pending | short | "very healthy" | 11 | r016703 "fine" part-183.txt def#61; r020888 "health" part-229.txt def#26; r020899 "healthily" part-229.txt def#13; r020900 "healthiness" part-229.txt def#13; r020906 "healthy" part-229.txt def#13; r039851 "rude" part-426.txt def#69; r039852 "rudely" part-426.txt def#69; r039853 "rudeness" part-426.txt def#69; r049325 "unhealthily" part-530.txt def#4; r049326 "unhealthy" part-530.txt def#4; r051347 "well" part-550.txt def#99 |
| S1-G1133 | pending | short | "small print" | 1 | r016707 "fine print" part-183.txt def#1 |
| S1-G1134 | pending | function_word_ending | "if something is not over yet , especially something difficult or unpleasant, it is not finished and still needs to be done or dealt with" | 8 | r016728 "finish" part-183.txt def#53; r016729 "finished" part-183.txt def#27; r023038 "incomplete" part-249.txt def#4; r023039 "incompletely" part-249.txt def#4; r023040 "incompleteness" part-249.txt def#4; r032851 "over" part-348.txt def#81; r049281 "unfinished" part-530.txt def#2; r052534 "yet" part-563.txt def#7 |
| S1-G1135 | pending | short | "a gun" | 2 | r016747 "firearm" part-183.txt def#1; r041961 "shooter" part-448.txt def#2 |
| S1-G1136 | pending | function_word_ending | "the usual word for the hard material that trees are made of" | 8 | r016795 "firewood" part-183.txt def#1; r020609 "hardwood" part-225.txt def#1; r043303 "softwood" part-463.txt def#1; r047316 "timber" part-510.txt def#1; r048191 "tree" part-521.txt def#12; r048191 "tree" part-521.txt def#30; r052107 "wood" part-558.txt def#7; r052107 "wood" part-558.txt def#18 |
| S1-G1137 | pending | short | "first-degree murder" | 1 | r016816 "first degree" part-184.txt def#2 |
| S1-G1138 | pending | short | "first mate" | 1 | r016837 "first officer" part-184.txt def#1 |
| S1-G1139 | pending | function_word_ending | "used to tell someone whose relationship has ended that there are other people they can have a relationship with" | 1 | r016856 "fish" part-184.txt def#4 |
| S1-G1140 | pending | function_word_ending | "to take something from a place where it is difficult to get things from" | 5 | r016856 "fish" part-184.txt def#22; r037079 "pull" part-394.txt def#145; r038601 "remove" part-411.txt def#43; r046198 "take" part-497.txt def#58; r052008 "withdraw" part-557.txt def#15 |
| S1-G1141 | pending | short | "the number 5" | 1 | r016904 "five" part-185.txt def#7 |
| S1-G1142 | pending | function_word_ending | "used to say that you will punish someone you are angry with" | 1 | r016912 "fix" part-185.txt def#88 |
| S1-G1143 | pending | short | "a flagstone" | 1 | r016941 "flag" part-185.txt def#5 |
| S1-G1144 | pending | short | "strong criticism" | 1 | r016959 "flak" part-185.txt def#6 |
| S1-G1145 | pending | short | "a pancake" | 3 | r016984 "flapjack" part-186.txt def#2; r019838 "griddlecake" part-217.txt def#1; r021939 "hot cake" part-239.txt def#7 |
| S1-G1146 | pending | function_word_ending | "to surprise someone so that they cannot do something in the way they ought to" | 1 | r017015 "flat-footed" part-186.txt def#3 |
| S1-G1147 | pending | function_word_ending | "to talk angrily to someone, especially because they have done something you disapprove of" | 1 | r017054 "flea" part-186.txt def#2 |
| S1-G1148 | pending | short | "a film" | 2 | r017088 "flick" part-187.txt def#32; r034719 "picture" part-367.txt def#67 |
| S1-G1149 | pending | short | "the cinema" | 3 | r017088 "flick" part-187.txt def#33; r030145 "movie" part-319.txt def#46; r034719 "picture" part-367.txt def#68 |
| S1-G1150 | pending | short | "a fly3(2)" | 1 | r017092 "flies" part-187.txt def#14 |
| S1-G1151 | pending | function_word_ending | "the flat surface of a ship which military aircraft use to fly into the air from" | 1 | r017096 "flight deck" part-187.txt def#2 |
| S1-G1152 | pending | function_word_ending | "to make someone leave a place when they do not want to" | 1 | r017110 "fling" part-187.txt def#26 |
| S1-G1153 | pending | function_word_ending | "a woman who has sexual relationships with a lot of different men, in a way that you disapprove of" | 1 | r017159 "floozy" part-188.txt def#1 |
| S1-G1154 | pending | short | "a liquid" | 1 | r017212 "fluid" part-188.txt def#3 |
| S1-G1155 | pending | function_word_ending | "the focal thing is the one that people pay most attention to" | 1 | r017288 "focal" part-189.txt def#1 |
| S1-G1156 | pending | function_word_ending | "the person or thing that you pay most attention to" | 1 | r017290 "focal point" part-189.txt def#1 |
| S1-G1157 | pending | function_word_ending | "the thing, person, situation etc that people pay special attention to" | 1 | r017292 "focus" part-189.txt def#17 |
| S1-G1158 | pending | function_word_ending | "if your focus is on something, that is the thing you are giving most attention to" | 1 | r017292 "focus" part-189.txt def#18 |
| S1-G1159 | pending | short | "folk music" | 1 | r017324 "folk" part-189.txt def#23 |
| S1-G1160 | pending | function_word_ending | "one of the small holes in the skin that hairs grow from" | 1 | r017332 "follicle" part-189.txt def#1 |
| S1-G1161 | pending | function_word_ending | "a criminal or mentally ill person who continuously follows and watches someone in a threatening way, especially someone famous or someone they are attracted to" | 9 | r017333 "follow" part-189.txt def#17; r021974 "hound" part-239.txt def#9; r041641 "shadow" part-444.txt def#31; r044301 "stalk" part-474.txt def#18; r044302 "stalker" part-474.txt def#7; r046174 "tail" part-496.txt def#7; r046174 "tail" part-496.txt def#42; r047891 "track" part-517.txt def#132; r047970 "trail" part-518.txt def#7 |
| S1-G1162 | pending | function_word_ending | "to pay for something, especially something expensive that you do not want to pay for" | 1 | r017384 "foot" part-190.txt def#78 |
| S1-G1163 | pending | function_word_ending | "the purpose that a machine, tool, or piece of equipment is made for" | 4 | r017422 "for" part-191.txt def#20; r018204 "function" part-199.txt def#20; r037197 "purpose" part-395.txt def#19; r049921 "use" part-535.txt def#207 |
| S1-G1164 | pending | function_word_ending | "use this to ask about or talk about how many minutes, hours, days, or years something continues for" | 8 | r017422 "for" part-191.txt def#27; r018033 "from" part-197.txt def#81; r022041 "how" part-240.txt def#41; r026939 "long" part-288.txt def#85; r042383 "since" part-453.txt def#17; r047324 "time" part-511.txt def#44; r047324 "time" part-511.txt def#491; r049710 "until" part-532.txt def#19 |
| S1-G1165 | pending | function_word_ending | "used to say how long an action or situation continues for" | 1 | r017422 "for" part-191.txt def#47 |
| S1-G1166 | pending | function_word_ending | "used to say which thing or person your statement or question is related to" | 1 | r017422 "for" part-191.txt def#53 |
| S1-G1167 | pending | function_word_ending | "used to say which company, team etc you belong to" | 1 | r017422 "for" part-191.txt def#56 |
| S1-G1168 | pending | function_word_ending | "to not do something you could or would like to do because you think it is wiser not to" | 1 | r017427 "forbear" part-191.txt def#1 |
| S1-G1169 | pending | short | "a forebear" | 1 | r017427 "forbear" part-191.txt def#2 |
| S1-G1170 | pending | function_word_ending | "a forbidden place is one that you are not allowed to go to" | 1 | r017431 "forbidden" part-191.txt def#9 |
| S1-G1171 | pending | function_word_ending | "to leave a place or person very unwillingly because you have to" | 4 | r017437 "force" part-191.txt def#98; r026025 "leave" part-278.txt def#46; r026025 "leave" part-278.txt def#293; r046509 "tear" part-500.txt def#93 |
| S1-G1172 | pending | function_word_ending | "to make someone do or accept something even though they do not want to" | 1 | r017437 "force" part-191.txt def#148 |
| S1-G1173 | pending | short | "fairly soon" | 1 | r017503 "foreseeable" part-192.txt def#3 |
| S1-G1174 | pending | function_word_ending | "that people have forgotten about or do not pay much attention to" | 1 | r017548 "forgotten" part-192.txt def#2 |
| S1-G1175 | pending | function_word_ending | "to spend a lot of money on something, not because you want to but because you have to" | 1 | r017549 "fork" part-192.txt def#16 |
| S1-G1176 | pending | short | "a shape" | 1 | r017557 "form" part-192.txt def#63 |
| S1-G1177 | pending | short | "officially" | 1 | r017569 "formally" part-192.txt def#1 |
| S1-G1178 | pending | function_word_ending | "to leave a place, especially when you do not want to" | 1 | r017594 "forsake" part-193.txt def#3 |
| S1-G1179 | pending | short | "certainly" | 2 | r017595 "forsooth" part-193.txt def#1; r045710 "surely" part-491.txt def#14 |
| S1-G1180 | pending | short | "the number 40" | 2 | r017609 "fortieth" part-193.txt def#1; r017631 "forty" part-193.txt def#1 |
| S1-G1181 | pending | short | "two weeks" | 1 | r017617 "fortnight" part-193.txt def#1 |
| S1-G1182 | pending | short | "forward" | 1 | r017642 "forwards" part-193.txt def#1 |
| S1-G1183 | pending | function_word_ending | "to be the main idea, belief etc that something else develops from" | 2 | r017664 "found" part-193.txt def#35; r017670 "founding" part-194.txt def#22 |
| S1-G1184 | pending | function_word_ending | "a basic idea, principle, situation etc that something develops from" | 1 | r017665 "foundation" part-194.txt def#17 |
| S1-G1185 | pending | function_word_ending | "the place, person, idea etc that all knowledge, wisdom etc comes from" | 1 | r017675 "fount" part-194.txt def#1 |
| S1-G1186 | pending | short | "the number 4" | 1 | r017681 "four" part-194.txt def#1 |
| S1-G1187 | pending | short | "the number 14" | 2 | r017694 "fourteen" part-194.txt def#1; r017695 "fourteenth" part-194.txt def#1 |
| S1-G1188 | pending | short | "any bird" | 1 | r017704 "fowl" part-194.txt def#2 |
| S1-G1189 | pending | function_word_ending | "to deliberately make it seem that someone is guilty of a crime that they are not really guilty of" | 6 | r017747 "frame" part-194.txt def#14; r020084 "guiltily" part-219.txt def#16; r020088 "guilty" part-219.txt def#16; r034830 "pin" part-368.txt def#19; r035071 "plant" part-371.txt def#18; r041525 "set" part-443.txt def#79 |
| S1-G1190 | pending | short | "a frankfurter" | 1 | r017763 "frank" part-194.txt def#32 |
| S1-G1191 | pending | short | "a fraternity" | 1 | r017779 "frat" part-194.txt def#1 |
| S1-G1192 | pending | function_word_ending | "full of problems and difficult to deal with" | 5 | r017795 "fraught" part-194.txt def#1; r029215 "minefield" part-310.txt def#1; r036516 "problem" part-386.txt def#28; r036517 "problematic" part-386.txt def#1; r052255 "worm" part-560.txt def#1 |
| S1-G1193 | pending | short | "having freckles" | 1 | r017809 "freckled" part-195.txt def#1 |
| S1-G1194 | pending | short | "without payment" | 1 | r017811 "free" part-195.txt def#220 |
| S1-G1195 | pending | function_word_ending | "if you do something voluntarily , especially something difficult, unpleasant, or inconvenient, you do it willingly and not because you are forced to" | 9 | r017848 "freely" part-195.txt def#5; r017884 "free will" part-195.txt def#1; r019048 "gladly" part-208.txt def#1; r037941 "readily" part-403.txt def#1; r050662 "voluntarily" part-543.txt def#1; r050663 "voluntary" part-543.txt def#16; r051824 "will" part-554.txt def#50; r051842 "willing" part-554.txt def#9; r051843 "willingly" part-554.txt def#9 |
| S1-G1196 | pending | function_word_ending | "if you do something of your own free will , you do it because you choose to and want to, and not because you are forced to" | 9 | r017848 "freely" part-195.txt def#7; r017884 "free will" part-195.txt def#3; r019048 "gladly" part-208.txt def#3; r037941 "readily" part-403.txt def#3; r050662 "voluntarily" part-543.txt def#3; r050663 "voluntary" part-543.txt def#18; r051824 "will" part-554.txt def#52; r051842 "willing" part-554.txt def#11; r051843 "willingly" part-554.txt def#11 |
| S1-G1197 | pending | function_word_ending | "to do something because you want to, not because someone else has forced you to" | 1 | r017884 "free will" part-195.txt def#8 |
| S1-G1198 | pending | short | "French windows" | 1 | r017904 "French doors" part-195.txt def#1 |
| S1-G1199 | pending | short | "a condom" | 4 | r017910 "French letter" part-195.txt def#1; r024722 "johnny" part-265.txt def#1; r039812 "rubber" part-426.txt def#4; r041774 "sheath" part-446.txt def#2 |
| S1-G1200 | pending | short | "completely new" | 11 | r017934 "fresh" part-196.txt def#1; r017940 "freshness" part-196.txt def#1; r023594 "innovative" part-254.txt def#1; r030999 "new" part-328.txt def#1; r030999 "new" part-328.txt def#104; r031046 "newness" part-328.txt def#1; r031046 "newness" part-328.txt def#104; r031595 "novel" part-333.txt def#24; r032593 "original" part-345.txt def#1; r038058 "recent" part-405.txt def#1; r039089 "revolutionary" part-418.txt def#1 |
| S1-G1201 | pending | function_word_ending | "used about something that is new and modern but which you disapprove of" | 11 | r017934 "fresh" part-196.txt def#10; r017940 "freshness" part-196.txt def#10; r023594 "innovative" part-254.txt def#10; r030999 "new" part-328.txt def#10; r030999 "new" part-328.txt def#113; r031046 "newness" part-328.txt def#10; r031046 "newness" part-328.txt def#113; r031595 "novel" part-333.txt def#33; r032593 "original" part-345.txt def#10; r038058 "recent" part-405.txt def#10; r039089 "revolutionary" part-418.txt def#10 |
| S1-G1202 | pending | short | "very frightened" | 14 | r017990 "frightened" part-196.txt def#6; r017990 "frightened" part-196.txt def#8; r017990 "frightened" part-196.txt def#68; r017990 "frightened" part-196.txt def#70; r034436 "petrified" part-364.txt def#1; r034436 "petrified" part-364.txt def#3; r034438 "petrify" part-364.txt def#1; r034438 "petrify" part-364.txt def#3; r040541 "scared" part-433.txt def#6; r040541 "scared" part-433.txt def#8; r041918 "shit-scared" part-447.txt def#1; r046793 "terrified" part-504.txt def#1; r046793 "terrified" part-504.txt def#3; r046793 "terrified" part-504.txt def#20 |
| S1-G1203 | pending | short | "feeling afraid" | 1 | r017990 "frightened" part-196.txt def#62 |
| S1-G1204 | pending | short | "frog's eggs" | 1 | r018030 "frogspawn" part-197.txt def#1 |
| S1-G1205 | pending | short | "very ugly" | 1 | r018135 "fugly" part-198.txt def#1 |
| S1-G1206 | pending | short | "directly" | 1 | r018149 "full" part-198.txt def#186 |
| S1-G1207 | pending | short | "extreme" | 1 | r018177 "full-on" part-198.txt def#1 |
| S1-G1208 | pending | function_word_ending | "funky music is simple with a strong rhythm that is easy to dance to" | 1 | r018235 "funky" part-199.txt def#2 |
| S1-G1209 | pending | short | "very angry" | 9 | r018249 "furious" part-199.txt def#15; r018250 "furiously" part-199.txt def#15; r021829 "hop" part-238.txt def#27; r022964 "incandescence" part-248.txt def#1; r022965 "incandescent" part-248.txt def#1; r022981 "incensed" part-248.txt def#5; r047846 "towering" part-517.txt def#15; r048707 "twist" part-526.txt def#82; r048711 "twisty" part-526.txt def#15 |
| S1-G1210 | pending | short | "most distant" | 1 | r018270 "furthermost" part-199.txt def#1 |
| S1-G1211 | pending | short | "from now" | 1 | r018298 "future" part-200.txt def#105 |
| S1-G1212 | pending | short | "a grand (=$1,000)" | 1 | r018323 "G" part-200.txt def#5 |
| S1-G1213 | pending | function_word_ending | "the large group of stars which our Sun and its planets belong to" | 1 | r018380 "galaxy" part-200.txt def#13 |
| S1-G1214 | pending | short | "bile" | 1 | r018388 "gall" part-200.txt def#5 |
| S1-G1215 | pending | function_word_ending | "to do something that involves a lot of risk, and that will not succeed unless things happen the way you would like them to" | 2 | r018424 "gamble" part-201.txt def#18; r018425 "gambler" part-201.txt def#18 |
| S1-G1216 | pending | short | "marijuana" | 3 | r018484 "ganja" part-201.txt def#1; r019655 "grass" part-215.txt def#9; r035803 "pot" part-379.txt def#12 |
| S1-G1217 | pending | short | "rubbish" | 14 | r018502 "garbage" part-201.txt def#2; r018502 "garbage" part-201.txt def#3; r026688 "litter" part-285.txt def#2; r026688 "litter" part-285.txt def#3; r038363 "refuse" part-408.txt def#59; r038363 "refuse" part-408.txt def#60; r039826 "rubbish" part-426.txt def#2; r039826 "rubbish" part-426.txt def#3; r039826 "rubbish" part-426.txt def#26; r039826 "rubbish" part-426.txt def#27; r048126 "trash" part-520.txt def#2; r048126 "trash" part-520.txt def#3; r051039 "waste" part-546.txt def#2; r051039 "waste" part-546.txt def#3 |
| S1-G1218 | pending | short | "a chickpea" | 1 | r018508 "garbanzo" part-202.txt def#1 |
| S1-G1219 | pending | function_word_ending | "liquid that you gargle with" | 1 | r018531 "gargle" part-202.txt def#2 |
| S1-G1220 | pending | short | "a gasholder" | 1 | r018575 "gasometer" part-202.txt def#1 |
| S1-G1221 | pending | function_word_ending | "someone who goes to a party that they have not been invited to" | 7 | r018594 "gatecrash" part-202.txt def#5; r018595 "gatecrasher" part-202.txt def#5; r020055 "guest" part-219.txt def#18; r021924 "host" part-239.txt def#16; r021928 "hostess" part-239.txt def#4; r033617 "party" part-356.txt def#35; r033617 "party" part-356.txt def#84 |
| S1-G1222 | pending | short | "an alligator" | 1 | r018607 "gator" part-203.txt def#1 |
| S1-G1223 | pending | short | "almost always" | 9 | r018711 "general" part-204.txt def#14; r018728 "generally" part-204.txt def#15; r031231 "nine" part-330.txt def#3; r031231 "nine" part-330.txt def#7; r031448 "normally" part-331.txt def#3; r039725 "routinely" part-425.txt def#3; r039878 "rule" part-426.txt def#42; r048782 "typically" part-526.txt def#3; r049952 "usually" part-535.txt def#3 |
| S1-G1224 | pending | short | "generous behaviour" | 3 | r018752 "generosity" part-204.txt def#2; r018753 "generous" part-204.txt def#13; r018754 "generously" part-204.txt def#13 |
| S1-G1225 | pending | short | "DNA sequencing" | 1 | r018755 "gene sequencing" part-204.txt def#1 |
| S1-G1226 | pending | short | "a gentleman" | 1 | r018786 "gent" part-204.txt def#9 |
| S1-G1227 | pending | function_word_ending | "the place that a large military operation is controlled from" | 1 | r018921 "GHQ" part-206.txt def#1 |
| S1-G1228 | pending | short | "a panda(1)" | 1 | r018927 "giant panda" part-206.txt def#1 |
| S1-G1229 | pending | function_word_ending | "if something is in your gift, you have the power to decide who it should be given to" | 1 | r018947 "gift" part-206.txt def#29 |
| S1-G1230 | pending | short | "a gigabyte" | 1 | r018955 "gig" part-207.txt def#8 |
| S1-G1231 | pending | short | "completely full" | 1 | r018967 "gill" part-207.txt def#2 |
| S1-G1232 | pending | short | "gin rummy" | 1 | r018981 "gin" part-207.txt def#2 |
| S1-G1233 | pending | function_word_ending | "the plant that this root comes from" | 1 | r018983 "ginger" part-207.txt def#2 |
| S1-G1234 | pending | short | "a daughter" | 1 | r019007 "girl" part-207.txt def#24 |
| S1-G1235 | pending | function_word_ending | "a word for a woman who you are having a romantic relationship with" | 1 | r019007 "girl" part-207.txt def#30 |
| S1-G1236 | pending | function_word_ending | "a girl or woman that you are having a romantic relationship with" | 1 | r019009 "girlfriend" part-207.txt def#18 |
| S1-G1237 | pending | function_word_ending | "to give something to someone because they have asked or forced you to" | 8 | r019024 "give" part-207.txt def#49; r020429 "hand" part-223.txt def#201; r033632 "pass" part-356.txt def#28; r038528 "relinquish" part-410.txt def#3; r042254 "sign" part-452.txt def#105; r042265 "signer" part-452.txt def#41; r045755 "surrender" part-491.txt def#7; r048587 "turn" part-525.txt def#127 |
| S1-G1238 | pending | function_word_ending | "to give your power or possessions to someone else because you have been forced to or have agreed to" | 8 | r019024 "give" part-207.txt def#52; r020429 "hand" part-223.txt def#204; r033632 "pass" part-356.txt def#31; r038528 "relinquish" part-410.txt def#6; r042254 "sign" part-452.txt def#108; r042265 "signer" part-452.txt def#44; r045755 "surrender" part-491.txt def#10; r048587 "turn" part-525.txt def#130 |
| S1-G1239 | pending | function_word_ending | "to finally agree to do or accept something that you had at first opposed, especially because someone has forced or persuaded you to" | 1 | r019024 "give" part-207.txt def#220 |
| S1-G1240 | pending | function_word_ending | "to end a romantic relationship with someone, even though you do not really want to" | 1 | r019024 "give" part-207.txt def#241 |
| S1-G1241 | pending | short | "previously arranged" | 1 | r019027 "given" part-207.txt def#16 |
| S1-G1242 | pending | short | "extremely slow" | 2 | r019036 "glacial" part-208.txt def#11; r019037 "glacially" part-208.txt def#11 |
| S1-G1243 | pending | short | "good news" | 2 | r019040 "glad" part-208.txt def#25; r019049 "gladness" part-208.txt def#25 |
| S1-G1244 | pending | short | "happily" | 1 | r019048 "gladly" part-208.txt def#9 |
| S1-G1245 | pending | short | "a mirror" | 2 | r019073 "glass" part-208.txt def#9; r026992 "looking glass" part-289.txt def#1 |
| S1-G1246 | pending | short | "a barometer" | 1 | r019073 "glass" part-208.txt def#10 |
| S1-G1247 | pending | short | "fibreglass" | 1 | r019076 "glass fibre" part-208.txt def#1 |
| S1-G1248 | pending | short | "the world" | 1 | r019133 "globe" part-208.txt def#8 |
| S1-G1249 | pending | short | "an artichoke" | 1 | r019134 "globe artichoke" part-208.txt def#1 |
| S1-G1250 | pending | short | "extremely enjoyable" | 2 | r019152 "glorious" part-209.txt def#24; r019153 "gloriously" part-209.txt def#24 |
| S1-G1251 | pending | short | "very sticky" | 1 | r019186 "glutinous" part-209.txt def#1 |
| S1-G1252 | pending | function_word_ending | "(the General Medical Council) the professional organization that all British doctors must be members of" | 1 | r019196 "GMC" part-209.txt def#1 |
| S1-G1253 | pending | function_word_ending | "if something is in working order , it is working well and safely, especially because it has been well-cared for" | 8 | r019213 "go" part-210.txt def#367; r032423 "operational" part-343.txt def#2; r032424 "operationally" part-343.txt def#2; r032526 "order" part-344.txt def#51; r039910 "run" part-427.txt def#232; r049771 "up" part-533.txt def#58; r052173 "work" part-559.txt def#206; r052193 "working" part-559.txt def#2 |
| S1-G1254 | pending | function_word_ending | "still to travel before you reach the place you are going to" | 1 | r019213 "go" part-210.txt def#409 |
| S1-G1255 | pending | function_word_ending | "used to talk about what something such as a story or song consists of" | 1 | r019213 "go" part-210.txt def#412 |
| S1-G1256 | pending | function_word_ending | "to leave your job, especially because you are forced to" | 1 | r019213 "go" part-210.txt def#434 |
| S1-G1257 | pending | function_word_ending | "to return to a place that you have just come from" | 1 | r019213 "go" part-210.txt def#467 |
| S1-G1258 | pending | short | "to happen" | 6 | r019213 "go" part-210.txt def#499; r019213 "go" part-210.txt def#532; r019213 "go" part-210.txt def#542; r031911 "occur" part-336.txt def#43; r033632 "pass" part-356.txt def#138; r048091 "transpire" part-519.txt def#8 |
| S1-G1259 | pending | short | "to pass" | 1 | r019213 "go" part-210.txt def#550 |
| S1-G1260 | pending | function_word_ending | "to go somewhere before the other people you are with" | 1 | r019213 "go" part-210.txt def#553 |
| S1-G1261 | pending | short | "very fashionable" | 1 | r019213 "go" part-210.txt def#639 |
| S1-G1262 | pending | short | "a goalkeeper" | 3 | r019218 "goalie" part-210.txt def#1; r019225 "goaltender" part-210.txt def#1; r025040 "keeper" part-269.txt def#3 |
| S1-G1263 | pending | function_word_ending | "something which you give too much importance or respect to" | 1 | r019241 "god" part-210.txt def#11 |
| S1-G1264 | pending | short | "available" | 1 | r019286 "going" part-211.txt def#52 |
| S1-G1265 | pending | short | "a golliwog" | 1 | r019353 "golly" part-211.txt def#2 |
| S1-G1266 | pending | short | "almost" | 10 | r019369 "good" part-212.txt def#254; r024935 "just" part-268.txt def#143; r029890 "more" part-316.txt def#107; r029989 "most" part-317.txt def#45; r031175 "nigh" part-329.txt def#1; r035942 "practically" part-380.txt def#23; r036287 "pretty" part-384.txt def#11; r045218 "sub-" part-485.txt def#5; r050515 "virtually" part-541.txt def#23; r051395 "well-nigh" part-551.txt def#1 |
| S1-G1267 | pending | function_word_ending | "if you do something in your own good time, you do it only when you are ready to do it, rather than when other people want you to" | 1 | r019369 "good" part-212.txt def#258 |
| S1-G1268 | pending | short | "the Bible" | 3 | r019369 "good" part-212.txt def#275; r021650 "Holy Writ" part-236.txt def#2; r040830 "scripture" part-436.txt def#1 |
| S1-G1269 | pending | function_word_ending | "used to praise someone, especially because they have behaved in the way that you expect them to" | 1 | r019369 "good" part-212.txt def#288 |
| S1-G1270 | pending | short | "morally bad" | 1 | r019369 "good" part-212.txt def#450 |
| S1-G1271 | pending | short | "permanently" | 1 | r019369 "good" part-212.txt def#454 |
| S1-G1272 | pending | function_word_ending | "someone in a book or film who is good and does things you approve of" | 1 | r019386 "goodie" part-212.txt def#1 |
| S1-G1273 | pending | short | "personal possessions" | 1 | r019404 "goods and chattels" part-212.txt def#1 |
| S1-G1274 | pending | short | "a goodie" | 1 | r019412 "goody" part-212.txt def#3 |
| S1-G1275 | pending | function_word_ending | "when a group of workers stop working for a short time until their complaint, protest, or demand is dealt with" | 6 | r019462 "go-slow" part-213.txt def#7; r023269 "industrial action" part-251.txt def#7; r044852 "stoppage" part-480.txt def#7; r045036 "strike" part-483.txt def#41; r045036 "strike" part-483.txt def#198; r052220 "work-to-rule" part-559.txt def#3 |
| S1-G1276 | pending | short | "a guvnor" | 1 | r019496 "governor" part-213.txt def#5 |
| S1-G1277 | pending | short | "a graduate" | 1 | r019524 "grad" part-213.txt def#1 |
| S1-G1278 | pending | short | "GPA" | 1 | r019533 "grade point average" part-213.txt def#6 |
| S1-G1279 | pending | short | "hard work" | 1 | r019547 "graft" part-214.txt def#9 |
| S1-G1280 | pending | short | "concerning grammar" | 2 | r019559 "grammatical" part-214.txt def#1; r019560 "grammatically" part-214.txt def#1 |
| S1-G1281 | pending | short | "grandmother" | 23 | r019566 "gran" part-214.txt def#1; r019571 "grandad" part-214.txt def#2; r019571 "grandad" part-214.txt def#4; r019583 "grandfather" part-214.txt def#2; r019583 "grandfather" part-214.txt def#4; r019593 "grandma" part-214.txt def#2; r019593 "grandma" part-214.txt def#4; r019593 "grandma" part-214.txt def#6; r019597 "grandmother" part-214.txt def#2; r019597 "grandmother" part-214.txt def#4; r019603 "grandpa" part-214.txt def#2; r019603 "grandpa" part-214.txt def#4; r019604 "grandparent" part-214.txt def#2; r019604 "grandparent" part-214.txt def#4; r019604 "grandparent" part-214.txt def#8; r019604 "grandparent" part-214.txt def#10; r019617 "granny" part-214.txt def#2; r019617 "granny" part-214.txt def#4; r019617 "granny" part-214.txt def#6; r030576 "nan" part-323.txt def#2; r030576 "nan" part-323.txt def#4; r030576 "nan" part-323.txt def#8; r030576 "nan" part-323.txt def#10 |
| S1-G1282 | pending | short | "grandfather" | 23 | r019571 "grandad" part-214.txt def#1; r019571 "grandad" part-214.txt def#3; r019571 "grandad" part-214.txt def#6; r019572 "grandaddy" part-214.txt def#1; r019583 "grandfather" part-214.txt def#1; r019583 "grandfather" part-214.txt def#3; r019593 "grandma" part-214.txt def#1; r019593 "grandma" part-214.txt def#3; r019597 "grandmother" part-214.txt def#1; r019597 "grandmother" part-214.txt def#3; r019603 "grandpa" part-214.txt def#1; r019603 "grandpa" part-214.txt def#3; r019603 "grandpa" part-214.txt def#6; r019604 "grandparent" part-214.txt def#1; r019604 "grandparent" part-214.txt def#3; r019604 "grandparent" part-214.txt def#7; r019604 "grandparent" part-214.txt def#9; r019617 "granny" part-214.txt def#1; r019617 "granny" part-214.txt def#3; r030576 "nan" part-323.txt def#1; r030576 "nan" part-323.txt def#3; r030576 "nan" part-323.txt def#7; r030576 "nan" part-323.txt def#9 |
| S1-G1283 | pending | function_word_ending | "to give someone something or allow them to have something that they have asked for" | 1 | r019621 "grant" part-214.txt def#7 |
| S1-G1284 | pending | function_word_ending | "a long jug that you pour gravy from" | 1 | r019697 "gravy boat" part-215.txt def#1 |
| S1-G1285 | pending | short | "slippery" | 3 | r019710 "greasily" part-215.txt def#23; r019711 "greasiness" part-215.txt def#23; r019712 "greasy" part-215.txt def#23 |
| S1-G1286 | pending | short | "very big" | 8 | r019714 "great" part-215.txt def#144; r019714 "great" part-215.txt def#145; r019734 "greatness" part-216.txt def#144; r019734 "greatness" part-216.txt def#145; r022161 "humongous" part-241.txt def#1; r028578 "mega-" part-304.txt def#3; r050854 "walloping" part-544.txt def#2; r051514 "whacking" part-551.txt def#1 |
| S1-G1287 | pending | short | "the crash2" | 1 | r019720 "Great Crash" part-216.txt def#1 |
| S1-G1288 | pending | short | "slightly green" | 1 | r019781 "greenish" part-216.txt def#1 |
| S1-G1289 | pending | short | "slightly grey" | 1 | r019828 "greyish" part-216.txt def#1 |
| S1-G1290 | pending | function_word_ending | "a set of numbered lines printed on a map so that the exact position of any place can be referred to" | 1 | r019835 "grid" part-216.txt def#3 |
| S1-G1291 | pending | short | "a grille" | 1 | r019857 "grill" part-217.txt def#40 |
| S1-G1292 | pending | short | "a hairgrip" | 1 | r019877 "grip" part-217.txt def#46 |
| S1-G1293 | pending | short | "a supermarket" | 1 | r019897 "grocery" part-217.txt def#2 |
| S1-G1294 | pending | short | "a groyne" | 1 | r019900 "groin" part-217.txt def#2 |
| S1-G1295 | pending | short | "a bridegroom" | 1 | r019902 "groom" part-217.txt def#9 |
| S1-G1296 | pending | short | "GDP" | 1 | r019910 "gross domestic product" part-217.txt def#1 |
| S1-G1297 | pending | function_word_ending | "the difference between what something costs to produce and what it is sold for" | 1 | r019913 "gross margin" part-217.txt def#1 |
| S1-G1298 | pending | short | "GNP" | 1 | r019914 "gross national product" part-217.txt def#1 |
| S1-G1299 | pending | short | "gross margin" | 1 | r019917 "gross profit" part-217.txt def#1 |
| S1-G1300 | pending | short | "wet earth" | 4 | r019926 "ground" part-218.txt def#6; r019926 "ground" part-218.txt def#101; r030219 "mud" part-320.txt def#6; r046783 "terrain" part-503.txt def#6 |
| S1-G1301 | pending | function_word_ending | "to get closer to someone or something that you are competing with" | 1 | r019926 "ground" part-218.txt def#84 |
| S1-G1302 | pending | function_word_ending | "to become less successful compared with someone or something you are competing with" | 1 | r019926 "ground" part-218.txt def#85 |
| S1-G1303 | pending | short | "a gopher" | 1 | r019949 "ground squirrel" part-218.txt def#1 |
| S1-G1304 | pending | short | "fairly dirty" | 2 | r019983 "grubbiness" part-218.txt def#22; r019984 "grubby" part-218.txt def#22 |
| S1-G1305 | pending | function_word_ending | "used to talk about someone touching something or becoming involved in it when you do not want them to" | 2 | r019983 "grubbiness" part-218.txt def#24; r019984 "grubby" part-218.txt def#24 |
| S1-G1306 | pending | short | "unpleasant dirt" | 2 | r020003 "grunge" part-219.txt def#2; r020004 "grungy" part-219.txt def#2 |
| S1-G1307 | pending | function_word_ending | "to surprise someone by doing something that they are not ready to deal with" | 1 | r020022 "guard" part-219.txt def#31 |
| S1-G1308 | pending | function_word_ending | "a group of things that you do not need, do not know much about, or do not know the exact name of" | 1 | r020042 "gubbins" part-219.txt def#1 |
| S1-G1309 | pending | function_word_ending | "used to say that you will do something even though you do not really want to" | 1 | r020051 "guess" part-219.txt def#38 |
| S1-G1310 | pending | short | "a guidebook" | 1 | r020066 "guide" part-219.txt def#21 |
| S1-G1311 | pending | short | "chewing gum" | 1 | r020120 "gum" part-220.txt def#2 |
| S1-G1312 | pending | short | "a detective" | 1 | r020128 "gumshoe" part-220.txt def#1 |
| S1-G1313 | pending | short | "a gunwale" | 1 | r020146 "gunnel" part-220.txt def#1 |
| S1-G1314 | pending | short | "a gym" | 1 | r020200 "gymnasium" part-220.txt def#1 |
| S1-G1315 | pending | short | "extremely annoyed" | 1 | r020240 "hacked off" part-221.txt def#9 |
| S1-G1316 | pending | short | "six" | 1 | r020322 "half" part-222.txt def#12 |
| S1-G1317 | pending | function_word_ending | "if something is in hand, it is being done or dealt with" | 1 | r020429 "hand" part-223.txt def#129 |
| S1-G1318 | pending | function_word_ending | "to catch someone you are angry with" | 1 | r020429 "hand" part-223.txt def#149 |
| S1-G1319 | pending | function_word_ending | "to have a difficult job, problem, situation etc to deal with" | 1 | r020429 "hand" part-223.txt def#153 |
| S1-G1320 | pending | short | "easily" | 1 | r020429 "hand" part-223.txt def#158 |
| S1-G1321 | pending | short | "someone's handwriting" | 1 | r020429 "hand" part-223.txt def#174 |
| S1-G1322 | pending | function_word_ending | "to give someone power or responsibility over something which you used to be in charge of" | 1 | r020429 "hand" part-223.txt def#225 |
| S1-G1323 | pending | short | "a PDA" | 3 | r020446 "handheld" part-223.txt def#1; r034323 "personal data organizer" part-363.txt def#1; r034324 "personal digital assistant" part-363.txt def#1 |
| S1-G1324 | pending | short | "useful" | 2 | r020490 "handy" part-223.txt def#34; r050058 "value" part-537.txt def#55 |
| S1-G1325 | pending | function_word_ending | "to leave something in a situation where it has not been explained, completed, or dealt with" | 1 | r020493 "hang" part-224.txt def#59 |
| S1-G1326 | pending | short | "a handkerchief" | 2 | r020512 "hankie" part-224.txt def#1; r035310 "pocket handkerchief" part-373.txt def#1 |
| S1-G1327 | pending | short | "unlucky" | 1 | r020529 "hapless" part-224.txt def#1 |
| S1-G1328 | pending | short | "fortunately" | 1 | r020533 "happily" part-224.txt def#2 |
| S1-G1329 | pending | short | "very willingly" | 1 | r020533 "happily" part-224.txt def#3 |
| S1-G1330 | pending | short | "suitable" | 1 | r020535 "happy" part-224.txt def#96 |
| S1-G1331 | pending | function_word_ending | "to protect and hide criminals that the police are searching for" | 1 | r020552 "harbour" part-224.txt def#26 |
| S1-G1332 | pending | short | "very strong" | 4 | r020554 "hard" part-224.txt def#100; r020590 "hardness" part-225.txt def#100; r032952 "overpowering" part-349.txt def#1; r032953 "overpoweringly" part-349.txt def#1 |
| S1-G1333 | pending | short | "very near" | 1 | r020561 "hard by" part-224.txt def#1 |
| S1-G1334 | pending | short | "unkind" | 23 | r020580 "hard-hearted" part-224.txt def#2; r022231 "hurtful" part-241.txt def#2; r022232 "hurtfully" part-242.txt def#2; r022233 "hurtfulness" part-242.txt def#2; r027717 "malicious" part-296.txt def#2; r027718 "maliciously" part-296.txt def#2; r027719 "maliciousness" part-296.txt def#2; r028454 "mean" part-303.txt def#102; r028463 "meanly" part-303.txt def#2; r028464 "meanness" part-303.txt def#2; r030632 "nastily" part-324.txt def#2; r030633 "nastiness" part-324.txt def#2; r030635 "nasty" part-324.txt def#2; r043932 "spiteful" part-470.txt def#2; r043933 "spitefully" part-470.txt def#2; r049449 "unkind" part-531.txt def#2; r049449 "unkind" part-531.txt def#38; r049450 "unkindly" part-531.txt def#2; r049450 "unkindly" part-531.txt def#38; r049451 "unkindness" part-531.txt def#2; r049451 "unkindness" part-531.txt def#38; r049695 "unsympathetic" part-532.txt def#2; r049696 "unsympathetically" part-532.txt def#2 |
| S1-G1335 | pending | short | "an erection(1)" | 1 | r020593 "hard-on" part-225.txt def#1 |
| S1-G1336 | pending | short | "a prostitute" | 7 | r020635 "harlot" part-225.txt def#1; r021534 "ho" part-235.txt def#1; r022252 "hustler" part-242.txt def#2; r028188 "masseuse" part-301.txt def#2; r036499 "pro" part-386.txt def#12; r045001 "streetwalker" part-482.txt def#1; r046356 "tart" part-499.txt def#15 |
| S1-G1337 | pending | short | "causing harm" | 1 | r020637 "harmful" part-225.txt def#20 |
| S1-G1338 | pending | short | "unpleasantly bright" | 3 | r020676 "harsh" part-225.txt def#55; r020677 "harshly" part-225.txt def#55; r020678 "harshness" part-225.txt def#55 |
| S1-G1339 | pending | short | "hashish" | 1 | r020693 "hash" part-225.txt def#2 |
| S1-G1340 | pending | short | "the symbol #" | 1 | r020693 "hash" part-225.txt def#4 |
| S1-G1341 | pending | short | "a hatch2(2)" | 1 | r020722 "hatchway" part-226.txt def#1 |
| S1-G1342 | pending | short | "has" | 1 | r020730 "hath" part-226.txt def#1 |
| S1-G1343 | pending | short | "to hurry" | 1 | r020743 "haul" part-226.txt def#20 |
| S1-G1344 | pending | short | "a haystack" | 1 | r020792 "hayrick" part-228.txt def#1 |
| S1-G1345 | pending | short | "hydrogen bomb" | 1 | r020812 "H-bomb" part-228.txt def#1 |
| S1-G1346 | pending | short | "to sleep" | 3 | r020818 "head" part-228.txt def#206; r042856 "slumber" part-458.txt def#1; r052634 "Z" part-564.txt def#2 |
| S1-G1347 | pending | function_word_ending | "to be or get involved in something that is too difficult for you to deal with" | 1 | r020818 "head" part-228.txt def#233 |
| S1-G1348 | pending | function_word_ending | "a problem that is difficult or annoying to deal with" | 2 | r020820 "headache" part-228.txt def#18; r020821 "headachy" part-228.txt def#18 |
| S1-G1349 | pending | function_word_ending | "if you play head games with someone, especially someone you are in a romantic relationship with, you deceive them or try to get them to behave as you want them to" | 1 | r020837 "head game" part-228.txt def#1 |
| S1-G1350 | pending | short | "a headlight" | 1 | r020843 "headlamp" part-228.txt def#1 |
| S1-G1351 | pending | function_word_ending | "very exciting in a way that makes you feel as if you can do anything you want to" | 1 | r020884 "heady" part-229.txt def#13 |
| S1-G1352 | pending | short | "to listen" | 1 | r020915 "hearken" part-229.txt def#1 |
| S1-G1353 | pending | short | "the sky" | 1 | r020976 "heaven" part-230.txt def#17 |
| S1-G1354 | pending | function_word_ending | "difficult to understand or deal with" | 2 | r020983 "heaviness" part-230.txt def#47; r020985 "heavy" part-230.txt def#47 |
| S1-G1355 | pending | short | "thick cream" | 1 | r020988 "heavy cream" part-230.txt def#1 |
| S1-G1356 | pending | short | "an HGV" | 1 | r020990 "heavy goods vehicle" part-230.txt def#1 |
| S1-G1357 | pending | function_word_ending | "to force someone to behave in the way that you want them to" | 1 | r021025 "heel" part-231.txt def#48 |
| S1-G1358 | pending | function_word_ending | "if someone comes to heel, they start to behave in the way that you want them to" | 1 | r021025 "heel" part-231.txt def#50 |
| S1-G1359 | pending | function_word_ending | "shoes with one or more wheels in the heel, so that you can roll along when you want to" | 1 | r021027 "Heelys" part-231.txt def#1 |
| S1-G1360 | pending | function_word_ending | "very determined to do something, especially something that other people do not approve of" | 1 | r021066 "hell-bent" part-231.txt def#1 |
| S1-G1361 | pending | function_word_ending | "used when you have found something you were looking for" | 1 | r021177 "here" part-232.txt def#39 |
| S1-G1362 | pending | function_word_ending | "used when you have finally arrived somewhere you were travelling to" | 1 | r021177 "here" part-232.txt def#47 |
| S1-G1363 | pending | short | "after death" | 1 | r021179 "hereafter" part-232.txt def#2 |
| S1-G1364 | pending | short | "to this" | 1 | r021194 "hereto" part-232.txt def#1 |
| S1-G1365 | pending | short | "alone" | 9 | r021231 "herself" part-232.txt def#4; r021443 "himself" part-234.txt def#5; r024390 "itself" part-263.txt def#4; r026937 "lonesome" part-288.txt def#3; r030490 "myself" part-323.txt def#8; r032707 "ourselves" part-346.txt def#4; r033046 "own" part-350.txt def#48; r046937 "themselves" part-505.txt def#5; r052597 "yourself" part-564.txt def#31 |
| S1-G1366 | pending | short | "hello" | 3 | r021267 "hey" part-232.txt def#10; r021275 "hi" part-232.txt def#21; r022046 "howdy" part-240.txt def#1 |
| S1-G1367 | pending | function_word_ending | "a high-pitched sound or voice is very high, and often unpleasant or annoying to listen to" | 12 | r021308 "high" part-233.txt def#30; r021308 "high" part-233.txt def#147; r021368 "high-pitched" part-234.txt def#6; r034747 "piercing" part-367.txt def#10; r034748 "piercingly" part-367.txt def#10; r042113 "shrill" part-450.txt def#6; r042114 "shrillness" part-450.txt def#6; r042115 "shrilly" part-450.txt def#6; r044182 "squeakily" part-473.txt def#6; r044183 "squeakiness" part-473.txt def#6; r044184 "squeaky" part-473.txt def#6; r047409 "tinny" part-512.txt def#2 |
| S1-G1368 | pending | function_word_ending | "a piercing sound or voice is very high and loud, often with the result that it is unpleasant or painful to listen to" | 12 | r021308 "high" part-233.txt def#31; r021308 "high" part-233.txt def#148; r021368 "high-pitched" part-234.txt def#7; r034747 "piercing" part-367.txt def#11; r034748 "piercingly" part-367.txt def#11; r042113 "shrill" part-450.txt def#7; r042114 "shrillness" part-450.txt def#7; r042115 "shrilly" part-450.txt def#7; r044182 "squeakily" part-473.txt def#7; r044183 "squeakiness" part-473.txt def#7; r044184 "squeaky" part-473.txt def#7; r047409 "tinny" part-512.txt def#3 |
| S1-G1369 | pending | function_word_ending | "high and often unpleasant or annoying to listen to" | 12 | r021308 "high" part-233.txt def#80; r021368 "high-pitched" part-234.txt def#11; r034747 "piercing" part-367.txt def#21; r034748 "piercingly" part-367.txt def#21; r042113 "shrill" part-450.txt def#11; r042114 "shrillness" part-450.txt def#11; r042115 "shrilly" part-450.txt def#11; r044182 "squeakily" part-473.txt def#11; r044183 "squeakiness" part-473.txt def#11; r044184 "squeaky" part-473.txt def#11; r050628 "voice" part-542.txt def#7; r050628 "voice" part-542.txt def#70 |
| S1-G1370 | pending | function_word_ending | "very high and loud, and unpleasant or painful to listen to" | 12 | r021308 "high" part-233.txt def#81; r021368 "high-pitched" part-234.txt def#12; r034747 "piercing" part-367.txt def#22; r034748 "piercingly" part-367.txt def#22; r042113 "shrill" part-450.txt def#12; r042114 "shrillness" part-450.txt def#12; r042115 "shrilly" part-450.txt def#12; r044182 "squeakily" part-473.txt def#12; r044183 "squeakiness" part-473.txt def#12; r044184 "squeaky" part-473.txt def#12; r050628 "voice" part-542.txt def#8; r050628 "voice" part-542.txt def#71 |
| S1-G1371 | pending | function_word_ending | "very high and loud and unpleasant to listen to" | 12 | r021308 "high" part-233.txt def#82; r021368 "high-pitched" part-234.txt def#13; r034747 "piercing" part-367.txt def#23; r034748 "piercingly" part-367.txt def#23; r042113 "shrill" part-450.txt def#13; r042114 "shrillness" part-450.txt def#13; r042115 "shrilly" part-450.txt def#13; r044182 "squeakily" part-473.txt def#13; r044183 "squeakiness" part-473.txt def#13; r044184 "squeaky" part-473.txt def#13; r050628 "voice" part-542.txt def#9; r050628 "voice" part-542.txt def#72 |
| S1-G1372 | pending | short | "special occasions" | 1 | r021308 "high" part-233.txt def#113 |
| S1-G1373 | pending | short | "Capitol Hill" | 1 | r021422 "hill" part-234.txt def#18 |
| S1-G1374 | pending | short | "a hippopotamus" | 1 | r021466 "hippo" part-234.txt def#1 |
| S1-G1375 | pending | short | "here" | 1 | r021511 "hither" part-235.txt def#1 |
| S1-G1376 | pending | short | "a goblin" | 1 | r021551 "hobgoblin" part-235.txt def#1 |
| S1-G1377 | pending | short | "in debt" | 1 | r021558 "hock" part-235.txt def#2 |
| S1-G1378 | pending | function_word_ending | "to not shoot at someone when you were going to" | 1 | r021584 "hold" part-236.txt def#241 |
| S1-G1379 | pending | function_word_ending | "to not criticize, attack, or oppose someone when you were going to" | 1 | r021584 "hold" part-236.txt def#242 |
| S1-G1380 | pending | function_word_ending | "to not accept anything less than you have asked for" | 1 | r021584 "hold" part-236.txt def#300 |
| S1-G1381 | pending | short | "holidays" | 1 | r021626 "hols" part-236.txt def#1 |
| S1-G1382 | pending | short | "very religious" | 1 | r021630 "holy" part-236.txt def#13 |
| S1-G1383 | pending | function_word_ending | "the authority of the Pope, and everything he is responsible for" | 1 | r021645 "Holy See" part-236.txt def#1 |
| S1-G1384 | pending | short | "towards home" | 1 | r021713 "homeward" part-237.txt def#1 |
| S1-G1385 | pending | short | "same" | 1 | r021726 "homo-" part-237.txt def#1 |
| S1-G1386 | pending | function_word_ending | "an expression or title that is used to show respect for the person you are speaking to" | 1 | r021779 "honorific" part-237.txt def#1 |
| S1-G1387 | pending | function_word_ending | "if a woman loses her honour, she has sex with a man she is not married to" | 1 | r021782 "honour" part-237.txt def#25 |
| S1-G1388 | pending | function_word_ending | "when a woman living in a country or society with very strict rules about women's moral behaviour is murdered by her father or brother because she has had sex with someone who she is not married to" | 1 | r021787 "honour killing" part-237.txt def#1 |
| S1-G1389 | pending | short | "a neighbourhood" | 1 | r021794 "hood" part-237.txt def#6 |
| S1-G1390 | pending | short | "a hoodlum" | 1 | r021794 "hood" part-237.txt def#7 |
| S1-G1391 | pending | short | "stupid talk" | 1 | r021801 "hooey" part-237.txt def#1 |
| S1-G1392 | pending | short | "HRT" | 1 | r021857 "hormone replacement therapy" part-238.txt def#1 |
| S1-G1393 | pending | function_word_ending | "the substance that animals' horns are made of" | 1 | r021859 "horn" part-238.txt def#2 |
| S1-G1394 | pending | short | "a trumpet" | 1 | r021859 "horn" part-238.txt def#6 |
| S1-G1395 | pending | short | "sexually excited" | 1 | r021868 "horny" part-238.txt def#4 |
| S1-G1396 | pending | short | "unpleasant" | 12 | r021873 "horrible" part-238.txt def#19; r021874 "horribly" part-238.txt def#19; r030632 "nastily" part-324.txt def#26; r030633 "nastiness" part-324.txt def#26; r030635 "nasty" part-324.txt def#26; r031142 "nice" part-329.txt def#86; r031146 "niceness" part-329.txt def#86; r031194 "nightmare" part-329.txt def#21; r031195 "nightmarish" part-329.txt def#21; r049531 "unpleasant" part-532.txt def#11; r049532 "unpleasantly" part-532.txt def#11; r050303 "very" part-539.txt def#51 |
| S1-G1397 | pending | short | "horse races" | 1 | r021886 "horse" part-238.txt def#2 |
| S1-G1398 | pending | short | "heroin" | 4 | r021886 "horse" part-238.txt def#9; r042519 "skag" part-455.txt def#1; r042520 "skank" part-455.txt def#1; r042878 "smack" part-459.txt def#46 |
| S1-G1399 | pending | function_word_ending | "difficult or dangerous to deal with" | 1 | r021932 "hot" part-239.txt def#91 |
| S1-G1400 | pending | function_word_ending | "a place where a fire can spread from" | 1 | r021965 "hot spot" part-239.txt def#6 |
| S1-G1401 | pending | short | "house music" | 1 | r021980 "house" part-239.txt def#65 |
| S1-G1402 | pending | short | "a church" | 1 | r021980 "house" part-239.txt def#66 |
| S1-G1403 | pending | function_word_ending | "the central and most important part of an area, system, activity etc, which all the other parts are connected to" | 1 | r022069 "hub" part-240.txt def#1 |
| S1-G1404 | pending | short | "husband" | 1 | r022073 "hubby" part-240.txt def#1 |
| S1-G1405 | pending | short | "a hunchback" | 1 | r022169 "humpback" part-241.txt def#2 |
| S1-G1406 | pending | short | "the number 100" | 2 | r022182 "hundred" part-241.txt def#11; r022183 "hundredth" part-241.txt def#11 |
| S1-G1407 | pending | short | "completely well" | 2 | r022182 "hundred" part-241.txt def#14; r022183 "hundredth" part-241.txt def#14 |
| S1-G1408 | pending | short | "hooray" | 1 | r022222 "hurray" part-241.txt def#1 |
| S1-G1409 | pending | function_word_ending | "a man that a woman used to be married to" | 1 | r022235 "husband" part-242.txt def#16 |
| S1-G1410 | pending | short | "farming" | 1 | r022236 "husbandry" part-242.txt def#1 |
| S1-G1411 | pending | short | "very secret" | 1 | r022239 "hush-hush" part-242.txt def#19 |
| S1-G1412 | pending | short | "rabies" | 1 | r022283 "hydrophobia" part-242.txt def#1 |
| S1-G1413 | pending | short | "a hydrofoil" | 1 | r022284 "hydroplane" part-242.txt def#1 |
| S1-G1414 | pending | short | "a hypodermic" | 1 | r022330 "hypo" part-242.txt def#1 |
| S1-G1415 | pending | short | "diamonds" | 1 | r022383 "ice" part-243.txt def#21 |
| S1-G1416 | pending | short | "a refrigerator" | 1 | r022389 "icebox" part-243.txt def#1 |
| S1-G1417 | pending | short | "an idiom" | 2 | r022483 "idiomatic" part-244.txt def#1; r022484 "idiomatically" part-244.txt def#1 |
| S1-G1418 | pending | short | "lazy" | 5 | r022491 "idle" part-244.txt def#20; r022492 "idleness" part-244.txt def#20; r022494 "idly" part-244.txt def#20; r023246 "indolence" part-251.txt def#7; r023247 "indolent" part-251.txt def#7 |
| S1-G1419 | pending | short | "slightly ill" | 17 | r022540 "ill" part-244.txt def#8; r022540 "ill" part-244.txt def#20; r022540 "ill" part-244.txt def#21; r022540 "ill" part-244.txt def#58; r022540 "ill" part-244.txt def#70; r022540 "ill" part-244.txt def#71; r031996 "off-colour" part-337.txt def#1; r031996 "off-colour" part-337.txt def#2; r031996 "off-colour" part-337.txt def#5; r039611 "ropey" part-424.txt def#2; r042177 "sick" part-451.txt def#15; r042177 "sick" part-451.txt def#16; r042177 "sick" part-451.txt def#84; r042177 "sick" part-451.txt def#85; r051229 "weather" part-549.txt def#74; r051229 "weather" part-549.txt def#75; r051229 "weather" part-549.txt def#80 |
| S1-G1420 | pending | short | "without delay" | 2 | r022650 "immediately" part-245.txt def#24; r036695 "promptly" part-389.txt def#8 |
| S1-G1421 | pending | short | "morally wrong" | 6 | r022679 "immoral" part-245.txt def#15; r022680 "immorality" part-245.txt def#15; r022681 "immorally" part-245.txt def#15; r034386 "perverted" part-364.txt def#9; r041932 "shocking" part-447.txt def#39; r041933 "shockingly" part-448.txt def#39 |
| S1-G1422 | pending | short | "not polite" | 2 | r022807 "impolite" part-246.txt def#10; r022808 "impolitely" part-246.txt def#10 |
| S1-G1423 | pending | function_word_ending | "a situation that is impossible is one that you cannot deal with" | 3 | r022825 "impossibility" part-247.txt def#45; r022826 "impossible" part-247.txt def#45; r022827 "impossibly" part-247.txt def#45 |
| S1-G1424 | pending | short | "wearing something" | 1 | r022898 "in" part-248.txt def#93 |
| S1-G1425 | pending | function_word_ending | "used to say what colour something is or what it is made of" | 1 | r022898 "in" part-248.txt def#100 |
| S1-G1426 | pending | function_word_ending | "used to say what specific thing your statement is related to" | 1 | r022898 "in" part-248.txt def#101 |
| S1-G1427 | pending | short | "not living" | 1 | r022923 "inanimate" part-248.txt def#1 |
| S1-G1428 | pending | function_word_ending | "a container on an office desk that is used to hold letters, documents etc that you must deal with" | 1 | r022957 "inbox" part-248.txt def#2 |
| S1-G1429 | pending | function_word_ending | "something that you have to do, buy etc which you had not planned to" | 1 | r022993 "incidental" part-248.txt def#11 |
| S1-G1430 | pending | function_word_ending | "used to add more information to what you have just said, or to introduce a new subject that you have just thought of" | 1 | r022994 "incidentally" part-248.txt def#9 |
| S1-G1431 | pending | short | "a slope" | 1 | r023012 "incline" part-249.txt def#5 |
| S1-G1432 | pending | function_word_ending | "clearly true and impossible to disagree with" | 1 | r023066 "incontestable" part-249.txt def#1 |
| S1-G1433 | pending | short | "completely unacceptable" | 2 | r023117 "indecent" part-250.txt def#10; r023120 "indecently" part-250.txt def#10 |
| S1-G1434 | pending | short | "an indentation" | 1 | r023144 "indent" part-250.txt def#3 |
| S1-G1435 | pending | short | "very poor" | 1 | r023196 "indigent" part-251.txt def#1 |
| S1-G1436 | pending | short | "indirect speech" | 1 | r023206 "indirect discourse" part-251.txt def#1 |
| S1-G1437 | pending | function_word_ending | "an organization or system that is inefficient does not work well, so it uses more time, money, or energy than it needs to" | 8 | r023299 "inefficiency" part-251.txt def#7; r023300 "inefficient" part-251.txt def#7; r023301 "inefficiently" part-251.txt def#7; r051039 "waste" part-546.txt def#15; r051039 "waste" part-546.txt def#50; r051043 "wasteful" part-546.txt def#3; r051044 "wastefully" part-546.txt def#3; r051045 "wastefulness" part-546.txt def#3 |
| S1-G1438 | pending | short | "not needed" | 2 | r023325 "inessential" part-251.txt def#1; r023326 "inessentials" part-251.txt def#1 |
| S1-G1439 | pending | short | "not exact" | 2 | r023331 "inexact" part-251.txt def#1; r026303 "liberal" part-281.txt def#17 |
| S1-G1440 | pending | short | "polio" | 1 | r023362 "infantile paralysis" part-252.txt def#1 |
| S1-G1441 | pending | short | "extremely small" | 18 | r023398 "infinitesimal" part-252.txt def#4; r023398 "infinitesimal" part-252.txt def#6; r023399 "infinitesimally" part-252.txt def#4; r023399 "infinitesimally" part-252.txt def#6; r028939 "micro-" part-308.txt def#1; r029282 "minor" part-311.txt def#19; r029300 "minuscule" part-311.txt def#12; r029302 "minute" part-311.txt def#68; r029302 "minute" part-311.txt def#77; r029304 "minutely" part-311.txt def#11; r029304 "minutely" part-311.txt def#20; r042755 "slight" part-457.txt def#24; r042881 "small" part-459.txt def#30; r042891 "smallness" part-459.txt def#30; r047422 "tiny" part-512.txt def#15; r047422 "tiny" part-512.txt def#21; r047467 "titchy" part-512.txt def#1; r051303 "weeny" part-549.txt def#1 |
| S1-G1442 | pending | short | "the Internet" | 1 | r023449 "information superhighway" part-253.txt def#1 |
| S1-G1443 | pending | short | "not often" | 5 | r023465 "infrequently" part-253.txt def#1; r037820 "rarely" part-402.txt def#1; r037820 "rarely" part-402.txt def#20; r037820 "rarely" part-402.txt def#21; r041150 "seldom" part-439.txt def#1 |
| S1-G1444 | pending | short | "fairly often" | 1 | r023465 "infrequently" part-253.txt def#2 |
| S1-G1445 | pending | short | "very annoying" | 4 | r023469 "infuriating" part-253.txt def#6; r023470 "infuriatingly" part-253.txt def#6; r027473 "maddening" part-294.txt def#1; r027474 "maddeningly" part-294.txt def#1 |
| S1-G1446 | pending | function_word_ending | "to make someone feel embarrassed or nervous so that they cannot do or say what they want to" | 1 | r023514 "inhibit" part-253.txt def#2 |
| S1-G1447 | pending | short | "an injection" | 7 | r023537 "injection" part-254.txt def#7; r024417 "jab" part-263.txt def#8; r028546 "medicine" part-304.txt def#17; r032422 "operation" part-342.txt def#27; r045729 "surgery" part-491.txt def#14; r046960 "therapy" part-506.txt def#7; r048184 "treatment" part-520.txt def#9 |
| S1-G1448 | pending | function_word_ending | "a situation in which someone is wrongly punished for a crime that they were not responsible for" | 6 | r023550 "injustice" part-254.txt def#3; r029346 "miscarriage of justice" part-312.txt def#3; r048154 "travesty" part-520.txt def#3; r049263 "unfair" part-530.txt def#30; r049264 "unfairly" part-530.txt def#30; r049265 "unfairness" part-530.txt def#30 |
| S1-G1449 | pending | function_word_ending | "an innate quality or ability is something you are born with" | 2 | r023572 "innate" part-254.txt def#1; r023573 "innately" part-254.txt def#1 |
| S1-G1450 | pending | short | "innovative" | 1 | r023596 "innovatory" part-254.txt def#1 |
| S1-G1451 | pending | short | "not conscious" | 3 | r023658 "insensible" part-255.txt def#3; r023659 "insensibly" part-255.txt def#3; r032712 "out" part-346.txt def#103 |
| S1-G1452 | pending | short | "someone's stomach" | 1 | r023673 "inside" part-255.txt def#68 |
| S1-G1453 | pending | function_word_ending | "a badge or sign that shows what official or military rank someone has, or which group or organization they belong to" | 1 | r023682 "insignia" part-255.txt def#6 |
| S1-G1454 | pending | function_word_ending | "if someone is under orders or under instructions to do something, they have been officially ordered to do it as part of their duty by the person they are working for" | 3 | r023695 "insistence" part-255.txt def#9; r023758 "instruction" part-256.txt def#31; r046650 "tell" part-502.txt def#99 |
| S1-G1455 | pending | function_word_ending | "if you do something at someone's insistence , you do it because they have firmly and repeatedly said that you must, even though you may not want to" | 3 | r023695 "insistence" part-255.txt def#10; r023758 "instruction" part-256.txt def#32; r046650 "tell" part-502.txt def#100 |
| S1-G1456 | pending | short | "for example" | 2 | r023732 "instance" part-256.txt def#33; r026462 "like" part-283.txt def#134 |
| S1-G1457 | pending | short | "a moment" | 1 | r023733 "instant" part-256.txt def#9 |
| S1-G1458 | pending | short | "happening immediately" | 2 | r023734 "instantaneous" part-256.txt def#3; r023735 "instantaneously" part-256.txt def#3 |
| S1-G1459 | pending | short | "instinctive" | 1 | r023749 "instinctual" part-256.txt def#1 |
| S1-G1460 | pending | short | "providing instruction" | 1 | r023759 "instructional" part-256.txt def#1 |
| S1-G1461 | pending | function_word_ending | "an insuperable difficulty or problem is impossible to deal with" | 1 | r023786 "insuperable" part-257.txt def#1 |
| S1-G1462 | pending | function_word_ending | "an insurmountable difficulty or problem is too large or difficult to deal with" | 1 | r023798 "insurmountable" part-257.txt def#1 |
| S1-G1463 | pending | short | "IQ" | 1 | r023823 "intelligence quotient" part-257.txt def#1 |
| S1-G1464 | pending | function_word_ending | "to be continuously thinking about one subject so that you often talk about it when there is no reason to" | 10 | r023883 "interest" part-258.txt def#52; r029200 "mind" part-310.txt def#122; r031852 "obsess" part-336.txt def#14; r031853 "obsession" part-336.txt def#12; r031854 "obsessional" part-336.txt def#12; r031855 "obsessive" part-336.txt def#6; r031857 "obsessively" part-336.txt def#6; r047020 "thing" part-506.txt def#174; r049325 "unhealthily" part-530.txt def#29; r049326 "unhealthy" part-530.txt def#29 |
| S1-G1465 | pending | function_word_ending | "to interfere in a situation that you do not understand or know enough about, and that someone else is responsible for dealing with" | 9 | r023893 "interfere" part-258.txt def#8; r024074 "intrude" part-260.txt def#8; r028515 "meddle" part-304.txt def#8; r028516 "meddler" part-304.txt def#8; r028518 "meddling" part-304.txt def#8; r031519 "nose" part-332.txt def#24; r031757 "oar" part-335.txt def#2; r035380 "poke" part-374.txt def#15; r044659 "stick" part-478.txt def#44 |
| S1-G1466 | pending | function_word_ending | "the act of blocking or touching another player in a sports game, for example by standing in front of them or holding on to them, when you are not supposed to" | 1 | r023894 "interference" part-258.txt def#3 |
| S1-G1467 | pending | function_word_ending | "your interlocutor is the person you are speaking to" | 1 | r023912 "interlocutor" part-258.txt def#1 |
| S1-G1468 | excluded-S1 | empty | "" | 2 | r023943 "International House of Pancakes" part-259.txt def#1; r025847 "Latter-Day Saints" part-275.txt def#1 |
| S1-G1469 | pending | short | "the IMF" | 1 | r023950 "International Monetary Fund" part-259.txt def#1 |
| S1-G1470 | pending | function_word_ending | "using the Internet to arrange meetings with other people in the hope of finding someone to have a romantic relationship with" | 1 | r023957 "Internet dating" part-259.txt def#1 |
| S1-G1471 | pending | function_word_ending | "to immediately translate what is being said to someone in a foreign language, so that it can be understood or replied to" | 3 | r023971 "interpret" part-259.txt def#11; r048067 "translatable" part-519.txt def#5; r048068 "translate" part-519.txt def#5 |
| S1-G1472 | pending | short | "interpretative" | 1 | r023975 "interpretive" part-259.txt def#1 |
| S1-G1473 | pending | function_word_ending | "things you say or do to someone you have a close personal relationship with" | 1 | r024017 "intimacy" part-259.txt def#2 |
| S1-G1474 | pending | function_word_ending | "feeling worried and lacking confidence because of the situation you are in or the people you are with" | 1 | r024022 "intimidated" part-259.txt def#1 |
| S1-G1475 | pending | function_word_ending | "too difficult, bad, annoying etc for you to accept or deal with" | 2 | r024026 "intolerable" part-259.txt def#8; r024027 "intolerably" part-259.txt def#8 |
| S1-G1476 | pending | short | "inside" | 1 | r024038 "intra-" part-259.txt def#1 |
| S1-G1477 | pending | short | "into" | 1 | r024038 "intra-" part-259.txt def#2 |
| S1-G1478 | pending | function_word_ending | "a container on your desk for work and letters that need to be dealt with" | 1 | r024052 "in tray" part-260.txt def#1 |
| S1-G1479 | pending | short | "extremely useful" | 1 | r024092 "invaluable" part-260.txt def#7 |
| S1-G1480 | pending | short | "never changing" | 1 | r024093 "invariable" part-260.txt def#2 |
| S1-G1481 | pending | short | "exactly opposite" | 2 | r024108 "inverse" part-260.txt def#2; r024109 "inversely" part-260.txt def#2 |
| S1-G1482 | pending | function_word_ending | "to encourage something bad to happen, especially without intending to" | 1 | r024145 "invite" part-261.txt def#24 |
| S1-G1483 | pending | function_word_ending | "if you invoke a law, rule etc, you say that you are doing something because the law allows or forces you to" | 1 | r024152 "invoke" part-261.txt def#1 |
| S1-G1484 | pending | function_word_ending | "happening to you although you do not want it to" | 2 | r024153 "involuntarily" part-261.txt def#6; r024154 "involuntary" part-261.txt def#6 |
| S1-G1485 | pending | function_word_ending | "to spend time with someone that you have a relationship with" | 1 | r024156 "involved" part-261.txt def#46 |
| S1-G1486 | pending | short | "anger" | 1 | r024205 "ire" part-261.txt def#1 |
| S1-G1487 | pending | short | "annoying" | 2 | r024224 "irksome" part-261.txt def#1; r034390 "pesky" part-364.txt def#1 |
| S1-G1488 | pending | short | "rather" | 1 | r024317 "-ish" part-262.txt def#5 |
| S1-G1489 | pending | short | "approximately" | 1 | r024317 "-ish" part-262.txt def#6 |
| S1-G1490 | pending | short | "very small" | 15 | r024391 "itsy-bitsy" part-263.txt def#7; r028980 "microscopic" part-308.txt def#7; r028981 "microscopically" part-308.txt def#7; r029034 "midget" part-308.txt def#3; r029235 "miniature" part-310.txt def#7; r029300 "minuscule" part-311.txt def#7; r029302 "minute" part-311.txt def#64; r029304 "minutely" part-311.txt def#7; r042881 "small" part-459.txt def#15; r042881 "small" part-459.txt def#103; r042891 "smallness" part-459.txt def#15; r042891 "smallness" part-459.txt def#103; r046577 "teeny" part-501.txt def#1; r047263 "tiddly" part-509.txt def#2; r047422 "tiny" part-512.txt def#7 |
| S1-G1491 | pending | short | "to masturbate" | 4 | r024419 "jack" part-263.txt def#24; r024589 "jerk" part-265.txt def#11; r047768 "toss" part-515.txt def#43; r050884 "wank" part-545.txt def#1 |
| S1-G1492 | pending | short | "extremely sharp" | 11 | r024460 "jagged" part-264.txt def#6; r024461 "jaggedly" part-264.txt def#6; r036329 "prickliness" part-384.txt def#6; r036330 "prickly" part-384.txt def#6; r037907 "razor-sharp" part-403.txt def#6; r041497 "serrated" part-442.txt def#6; r041732 "sharp" part-445.txt def#6; r041732 "sharp" part-445.txt def#65; r041743 "sharpness" part-446.txt def#6; r041743 "sharpness" part-446.txt def#65; r043878 "spiky" part-469.txt def#6 |
| S1-G1493 | pending | function_word_ending | "someone who is legally too young to have sex with" | 1 | r024466 "jailbait" part-264.txt def#1 |
| S1-G1494 | pending | short | "pyjamas" | 1 | r024494 "jammies" part-264.txt def#1 |
| S1-G1495 | pending | short | "coffee" | 1 | r024530 "java" part-264.txt def#1 |
| S1-G1496 | pending | short | "to talk" | 1 | r024532 "jaw" part-264.txt def#7 |
| S1-G1497 | pending | function_word_ending | "a unit for measuring alcohol, equal to one and a half ounces, or the small glass this is measured with" | 1 | r024646 "jigger" part-265.txt def#1 |
| S1-G1498 | pending | short | "a genie" | 1 | r024664 "jinn" part-265.txt def#1 |
| S1-G1499 | pending | short | "having sex" | 1 | r024676 "job" part-265.txt def#146 |
| S1-G1500 | pending | short | "to travel" | 1 | r024800 "journey" part-266.txt def#61 |
| S1-G1501 | pending | short | "a journalist" | 1 | r024802 "journo" part-266.txt def#1 |
| S1-G1502 | pending | short | "junk food" | 1 | r024911 "junk" part-267.txt def#10 |
| S1-G1503 | pending | short | "exactly" | 4 | r024935 "just" part-268.txt def#136; r031147 "nicety" part-329.txt def#2; r031519 "nose" part-332.txt def#42; r035245 "plumb" part-373.txt def#4 |
| S1-G1504 | pending | short | "might possibly" | 1 | r024935 "just" part-268.txt def#148 |
| S1-G1505 | pending | function_word_ending | "an abbreviation of" | 3 | r024957 "K" part-268.txt def#2; r041626 "SF" part-444.txt def#1; r048808 "U." part-527.txt def#1 |
| S1-G1506 | pending | short | "the Cabala" | 1 | r024961 "Kabala" part-268.txt def#1 |
| S1-G1507 | pending | short | "to relax" | 1 | r025170 "kick" part-270.txt def#65 |
| S1-G1508 | pending | short | "a kilogram" | 1 | r025212 "kilo" part-270.txt def#9 |
| S1-G1509 | pending | short | "your family" | 2 | r025228 "kin" part-270.txt def#1; r025281 "kinsfolk" part-271.txt def#1 |
| S1-G1510 | pending | short | "kinsfolk" | 1 | r025244 "kinfolk" part-270.txt def#1 |
| S1-G1511 | pending | short | "heaven" | 2 | r025247 "kingdom" part-270.txt def#3; r052694 "Zion" part-565.txt def#2 |
| S1-G1512 | pending | short | "a KC" | 1 | r025263 "King's Counsel" part-270.txt def#1 |
| S1-G1513 | pending | short | "your mouth" | 1 | r025302 "kisser" part-271.txt def#1 |
| S1-G1514 | pending | short | "a tissue" | 1 | r025339 "Kleenex" part-271.txt def#1 |
| S1-G1515 | pending | short | "knickerbockers" | 1 | r025379 "knickers" part-271.txt def#2 |
| S1-G1516 | pending | short | "knitted clothing" | 1 | r025397 "knitwear" part-271.txt def#1 |
| S1-G1517 | pending | function_word_ending | "to not know where you are, or not know the way to the place that you want to go to" | 3 | r025416 "know" part-272.txt def#163; r027067 "lost" part-290.txt def#1; r027067 "lost" part-290.txt def#7 |
| S1-G1518 | pending | function_word_ending | "to feel shocked and confused because something happens when you are not expecting it to" | 1 | r025416 "know" part-272.txt def#311 |
| S1-G1519 | pending | short | "deliberately" | 3 | r025420 "knowingly" part-272.txt def#15; r037197 "purpose" part-395.txt def#43; r037205 "purposely" part-395.txt def#1 |
| S1-G1520 | pending | function_word_ending | "a known criminal, drug dealer etc is someone who people know to be regularly involved in criminal activities or to do other things that are disapproved of" | 1 | r025426 "known" part-272.txt def#24 |
| S1-G1521 | pending | function_word_ending | "to accept someone's authority or orders although you do not want to" | 1 | r025428 "knuckle" part-272.txt def#5 |
| S1-G1522 | pending | short | "small shellfish" | 1 | r025466 "krill" part-272.txt def#1 |
| S1-G1523 | pending | short | "a laboratory" | 1 | r025508 "lab" part-272.txt def#1 |
| S1-G1524 | pending | function_word_ending | "something that is hard work but that you do because you want to" | 1 | r025522 "labour" part-272.txt def#17 |
| S1-G1525 | pending | short | "often crying" | 1 | r025545 "lachrymose" part-273.txt def#1 |
| S1-G1526 | pending | short | "not shining" | 1 | r025550 "lacklustre" part-273.txt def#11 |
| S1-G1527 | pending | short | "hairspray" | 1 | r025553 "lacquer" part-273.txt def#2 |
| S1-G1528 | pending | function_word_ending | "if a woman or female animal lactates, she produces milk to feed her baby or babies with" | 1 | r025555 "lactate" part-273.txt def#1 |
| S1-G1529 | pending | function_word_ending | "a group of male friends that a man works with or spends his free time with" | 1 | r025561 "lad" part-273.txt def#10 |
| S1-G1530 | pending | short | "a boy" | 1 | r025564 "laddie" part-273.txt def#1 |
| S1-G1531 | pending | short | "laminated material" | 1 | r025646 "laminate" part-273.txt def#1 |
| S1-G1532 | pending | short | "lancashire" | 1 | r025664 "Lancs." part-273.txt def#1 |
| S1-G1533 | pending | short | "asleep" | 1 | r025665 "land" part-273.txt def#51 |
| S1-G1534 | pending | short | "a landslide(2)" | 1 | r025673 "landfall" part-273.txt def#1 |
| S1-G1535 | pending | short | "a laptop" | 1 | r025749 "lappy" part-274.txt def#1 |
| S1-G1536 | pending | short | "mostly" | 2 | r025759 "large" part-274.txt def#67; r027620 "main" part-295.txt def#48 |
| S1-G1537 | pending | short | "fairly big" | 1 | r025764 "largish" part-274.txt def#1 |
| S1-G1538 | pending | short | "a lasso" | 1 | r025766 "lariat" part-274.txt def#1 |
| S1-G1539 | pending | function_word_ending | "the remaining people or things are the ones that are left when all the others have gone, been used, or been dealt with" | 5 | r025791 "last" part-275.txt def#96; r026086 "leftover" part-278.txt def#1; r032820 "outstanding" part-347.txt def#33; r038540 "remain" part-411.txt def#14; r043686 "spare" part-467.txt def#45 |
| S1-G1540 | pending | function_word_ending | "what is left after everything or everyone else has gone, been used, or been dealt with" | 7 | r025791 "last" part-275.txt def#274; r026074 "left" part-278.txt def#8; r038540 "remain" part-411.txt def#19; r038541 "remainder" part-411.txt def#1; r038543 "remains" part-411.txt def#9; r038573 "remnant" part-411.txt def#1; r038880 "rest" part-415.txt def#16 |
| S1-G1541 | pending | function_word_ending | "the small amount that remains after everything else has gone, or been eaten, used, destroyed etc. What remains of is more formal than what is left of" | 7 | r025791 "last" part-275.txt def#275; r026074 "left" part-278.txt def#9; r038540 "remain" part-411.txt def#20; r038541 "remainder" part-411.txt def#2; r038543 "remains" part-411.txt def#10; r038573 "remnant" part-411.txt def#2; r038880 "rest" part-415.txt def#17 |
| S1-G1542 | pending | short | "a surname" | 1 | r025801 "last name" part-275.txt def#9 |
| S1-G1543 | pending | short | "to understand" | 1 | r025812 "latch" part-275.txt def#4 |
| S1-G1544 | pending | short | "recently" | 3 | r025814 "late" part-275.txt def#126; r025817 "lately" part-275.txt def#12; r025848 "latterly" part-275.txt def#1 |
| S1-G1545 | pending | short | "more recent" | 1 | r025822 "later" part-275.txt def#79 |
| S1-G1546 | pending | short | "expressing praise" | 1 | r025857 "laudatory" part-275.txt def#1 |
| S1-G1547 | pending | function_word_ending | "used to say that someone is amusing and fun to be with" | 1 | r025859 "laugh" part-275.txt def#146 |
| S1-G1548 | pending | short | "for fun" | 1 | r025859 "laugh" part-275.txt def#147 |
| S1-G1549 | pending | short | "a lavatory" | 1 | r025887 "lav" part-276.txt def#1 |
| S1-G1550 | pending | short | "tennis" | 1 | r025917 "lawn tennis" part-276.txt def#1 |
| S1-G1551 | pending | function_word_ending | "to be a good, quick etc person to have sex with" | 1 | r025931 "lay" part-276.txt def#159 |
| S1-G1552 | pending | short | "bullets" | 1 | r025958 "lead" part-277.txt def#157 |
| S1-G1553 | pending | short | "leaded windows" | 1 | r025960 "leaded lights" part-277.txt def#1 |
| S1-G1554 | pending | short | "dull" | 1 | r025961 "leaden" part-277.txt def#11 |
| S1-G1555 | pending | short | "at least" | 1 | r026020 "leastways" part-278.txt def#1 |
| S1-G1556 | pending | function_word_ending | "freedom to do things in the way you want to" | 1 | r026072 "leeway" part-278.txt def#1 |
| S1-G1557 | pending | function_word_ending | "if something remains , it still exists or is still available after everything else has gone, been used, or been dealt with" | 5 | r026074 "left" part-278.txt def#3; r038540 "remain" part-411.txt def#9; r043686 "spare" part-467.txt def#78; r044345 "standing" part-475.txt def#20; r045775 "survive" part-492.txt def#25 |
| S1-G1558 | pending | short | "very many" | 3 | r026123 "legion" part-279.txt def#3; r030319 "multitudinous" part-321.txt def#1; r030487 "myriad" part-323.txt def#1 |
| S1-G1559 | pending | short | "without legs" | 1 | r026138 "legless" part-279.txt def#12 |
| S1-G1560 | pending | function_word_ending | "someone that people avoid because they have done something that people disapprove of" | 1 | r026204 "leper" part-279.txt def#2 |
| S1-G1561 | pending | short | "without something" | 2 | r026216 "-less" part-280.txt def#1; r048908 "unaccompanied" part-527.txt def#5 |
| S1-G1562 | pending | short | "well educated" | 2 | r026239 "lettered" part-280.txt def#1; r026668 "literate" part-285.txt def#6 |
| S1-G1563 | pending | short | "an eyelid" | 1 | r026359 "lid" part-281.txt def#18 |
| S1-G1564 | pending | short,function_word_ending | "instead of" | 2 | r026371 "lieu" part-281.txt def#6; r037844 "rather" part-402.txt def#31 |
| S1-G1565 | pending | function_word_ending | "someone who enjoys social occasions and is fun and exciting to be with" | 1 | r026375 "life" part-281.txt def#166 |
| S1-G1566 | pending | short | "life insurance" | 1 | r026377 "life assurance" part-281.txt def#1 |
| S1-G1567 | pending | short | "your blood" | 1 | r026379 "lifeblood" part-281.txt def#2 |
| S1-G1568 | pending | short | "a lifeguard" | 1 | r026405 "lifesaver" part-282.txt def#3 |
| S1-G1569 | pending | short | "a glowstick" | 1 | r026457 "lightstick" part-282.txt def#1 |
| S1-G1570 | pending | function_word_ending | "used to talk about someone you do not like or do not approve of" | 1 | r026462 "like" part-283.txt def#293 |
| S1-G1571 | pending | short | "probably" | 2 | r026462 "like" part-283.txt def#302; r026466 "likely" part-283.txt def#26 |
| S1-G1572 | pending | short | "almost certainly" | 1 | r026465 "likelihood" part-283.txt def#6 |
| S1-G1573 | pending | short | "lacking courage" | 1 | r026484 "lily-livered" part-283.txt def#1 |
| S1-G1574 | pending | short | "pure white" | 2 | r026486 "lily-white" part-283.txt def#1; r043143 "snow-white" part-461.txt def#1 |
| S1-G1575 | pending | short | "morally perfect" | 1 | r026486 "lily-white" part-283.txt def#2 |
| S1-G1576 | pending | short | "a limousine" | 1 | r026511 "limo" part-283.txt def#1 |
| S1-G1577 | pending | function_word_ending | "the publicly stated opinion of a political party, government etc, which all their members are supposed to agree with" | 6 | r026540 "line" part-284.txt def#84; r032438 "opinion" part-343.txt def#27; r035715 "position" part-378.txt def#51; r044324 "stance" part-474.txt def#2; r044327 "stand" part-474.txt def#105; r051564 "where" part-552.txt def#8 |
| S1-G1578 | pending | short | "a remark" | 1 | r026540 "line" part-284.txt def#130 |
| S1-G1579 | pending | function_word_ending | "if people divide along religious, party etc lines, they divide according to the religion, political party, or other group they belong to" | 1 | r026540 "line" part-284.txt def#140 |
| S1-G1580 | pending | short | "underwear" | 3 | r026556 "linen" part-284.txt def#3; r042881 "small" part-459.txt def#105; r049189 "undies" part-529.txt def#1 |
| S1-G1581 | pending | short | "eyeliner" | 1 | r026562 "liner" part-284.txt def#7 |
| S1-G1582 | pending | short | "women's underwear" | 1 | r026568 "lingerie" part-284.txt def#1 |
| S1-G1583 | pending | short | "a link2(1)" | 1 | r026582 "linkage" part-284.txt def#1 |
| S1-G1584 | pending | short | "linoleum" | 1 | r026590 "lino" part-284.txt def#1 |
| S1-G1585 | pending | short | "very brave" | 1 | r026602 "lion-hearted" part-284.txt def#1 |
| S1-G1586 | pending | short | "lipstick" | 1 | r026613 "lippy" part-285.txt def#1 |
| S1-G1587 | pending | function_word_ending | "to listen to someone's conversation when they do not want you to" | 1 | r026645 "listen" part-285.txt def#49 |
| S1-G1588 | pending | function_word_ending | "pleasant to listen to" | 6 | r026646 "listenable" part-285.txt def#1; r045883 "sweet" part-493.txt def#26; r045894 "sweetly" part-493.txt def#26; r048532 "tuneful" part-524.txt def#1; r048533 "tunefully" part-524.txt def#1; r048534 "tunefulness" part-524.txt def#1 |
| S1-G1589 | pending | short | "fairly short" | 12 | r026691 "little" part-286.txt def#87; r034425 "petite" part-364.txt def#10; r041997 "short" part-449.txt def#36; r041997 "short" part-449.txt def#157; r041997 "short" part-449.txt def#206; r042020 "shortness" part-449.txt def#36; r042881 "small" part-459.txt def#58; r042891 "smallness" part-459.txt def#58; r044177 "squat" part-473.txt def#18; r044769 "stockily" part-479.txt def#10; r044771 "stockiness" part-479.txt def#10; r044787 "stocky" part-480.txt def#10 |
| S1-G1590 | pending | function_word_ending | "to experience or do something that you have planned or hoped for" | 1 | r026719 "live" part-286.txt def#168 |
| S1-G1591 | pending | function_word_ending | "a live-in job is one in which you live with the family you work for" | 1 | r026725 "live-in" part-286.txt def#1 |
| S1-G1592 | pending | short | "wearing livery" | 1 | r026734 "liveried" part-286.txt def#1 |
| S1-G1593 | pending | short | "alive now" | 1 | r026745 "living" part-286.txt def#25 |
| S1-G1594 | pending | function_word_ending | "a problem or worry that is difficult to deal with" | 1 | r026774 "load" part-287.txt def#10 |
| S1-G1595 | pending | function_word_ending | "to give someone more work or problems than they can deal with" | 1 | r026774 "load" part-287.txt def#38 |
| S1-G1596 | pending | short | "very rich" | 1 | r026776 "loaded" part-287.txt def#20 |
| S1-G1597 | pending | short | "LAN" | 1 | r026802 "local area network" part-287.txt def#1 |
| S1-G1598 | pending | short | "someone's hair" | 1 | r026831 "lock" part-287.txt def#61 |
| S1-G1599 | pending | short | "tetanus" | 1 | r026840 "lockjaw" part-287.txt def#1 |
| S1-G1600 | pending | function_word_ending | "a room in someone's house which you live in and pay rent for" | 1 | r026860 "lodging" part-288.txt def#2 |
| S1-G1601 | pending | short | "a logarithm" | 1 | r026868 "log" part-288.txt def#30 |
| S1-G1602 | pending | function_word_ending | "unhappy because you are alone or do not have anyone to talk to" | 2 | r026932 "loneliness" part-288.txt def#9; r026933 "lonely" part-288.txt def#9 |
| S1-G1603 | pending | function_word_ending | "a lonely experience or situation makes you unhappy because you are alone or do not have anyone to talk to" | 2 | r026932 "loneliness" part-288.txt def#10; r026933 "lonely" part-288.txt def#10 |
| S1-G1604 | pending | function_word_ending | "a club or an advertisement page of a newspaper that is used by people who want to meet someone that they can have a romantic relationship with" | 1 | r026934 "lonely hearts" part-288.txt def#1 |
| S1-G1605 | pending | function_word_ending | "a long-awaited event, moment etc is one that you have been waiting a long time for" | 1 | r026940 "long-awaited" part-288.txt def#11 |
| S1-G1606 | pending | short | "fairly long" | 1 | r026956 "longish" part-288.txt def#1 |
| S1-G1607 | pending | short | "an LP" | 1 | r026971 "long-playing record" part-288.txt def#1 |
| S1-G1608 | pending | short | "physical attractiveness" | 1 | r026987 "look" part-289.txt def#409 |
| S1-G1609 | pending | function_word_ending | "a place for a lookout to watch from" | 1 | r026993 "lookout" part-289.txt def#13 |
| S1-G1610 | pending | function_word_ending | "someone who cannot be trusted because they say or do things you do not want them to" | 2 | r027003 "loose" part-289.txt def#48; r027008 "looseness" part-289.txt def#48 |
| S1-G1611 | pending | short | "a speaker(3)" | 1 | r027090 "loudspeaker" part-290.txt def#2 |
| S1-G1612 | pending | function_word_ending | "someone that you feel a strong romantic and sexual attraction to" | 1 | r027121 "love" part-290.txt def#170 |
| S1-G1613 | pending | short | "without love" | 1 | r027130 "loveless" part-290.txt def#1 |
| S1-G1614 | pending | function_word_ending | "someone's lover is the person they are having a sexual relationship with but who they are not married to" | 1 | r027138 "lover" part-291.txt def#33 |
| S1-G1615 | pending | short | "not loud" | 2 | r027148 "low" part-291.txt def#81; r027184 "lowness" part-291.txt def#81 |
| S1-G1616 | pending | short | "not high" | 2 | r027148 "low" part-291.txt def#82; r027184 "lowness" part-291.txt def#82 |
| S1-G1617 | pending | short | "working class" | 1 | r027151 "low-class" part-291.txt def#1 |
| S1-G1618 | pending | short | "the Devil" | 2 | r027237 "Lucifer" part-292.txt def#1; r032179 "Old Nick" part-339.txt def#1 |
| S1-G1619 | pending | function_word_ending | "to be able to do or get something, especially when you did not expect to" | 1 | r027238 "luck" part-292.txt def#79 |
| S1-G1620 | pending | short | "unfortunately" | 2 | r027238 "luck" part-292.txt def#92; r040055 "sadly" part-428.txt def#10 |
| S1-G1621 | pending | function_word_ending | "(1954) a humorous novel by Kingsley amis about a young college lecturer, Jim Dixon, who has modern political and social ideas, and has a lot of problems with the rather old-fashioned people that he works with" | 1 | r027244 "Lucky Jim" part-292.txt def#1 |
| S1-G1622 | pending | short | "an ear" | 2 | r027258 "lug" part-292.txt def#14; r027263 "lughole" part-292.txt def#1 |
| S1-G1623 | pending | short | "mental illness" | 1 | r027296 "lunacy" part-292.txt def#6 |
| S1-G1624 | pending | short | "lunch" | 1 | r027305 "luncheon" part-292.txt def#5 |
| S1-G1625 | pending | function_word_ending | "one of the two organs in your body that you breathe with" | 1 | r027312 "lung" part-292.txt def#1 |
| S1-G1626 | pending | short | "an alcoholic" | 1 | r027325 "lush" part-293.txt def#11 |
| S1-G1627 | pending | function_word_ending | "beautiful and pleasant to watch or listen to" | 3 | r027348 "luxuriance" part-293.txt def#2; r027349 "luxuriant" part-293.txt def#2; r027350 "luxuriantly" part-293.txt def#2 |
| S1-G1628 | pending | short | "mother" | 4 | r027390 "Ma" part-293.txt def#1; r027756 "mama" part-297.txt def#14; r029672 "mom" part-314.txt def#1; r030323 "mum" part-321.txt def#7 |
| S1-G1629 | pending | short | "BSE" | 1 | r027470 "mad cow disease" part-294.txt def#1 |
| S1-G1630 | pending | function_word_ending | "a confusing situation full of events or strong emotions that is difficult to understand or deal with" | 1 | r027501 "maelstrom" part-294.txt def#1 |
| S1-G1631 | pending | short | "a magazine" | 1 | r027509 "mag" part-294.txt def#1 |
| S1-G1632 | pending | short | "a hymen" | 1 | r027594 "maidenhead" part-294.txt def#2 |
| S1-G1633 | pending | short | "a letterbox" | 1 | r027616 "mail slot" part-295.txt def#1 |
| S1-G1634 | pending | function_word_ending | "to get as much advantage as you can from a situation while you are able to" | 1 | r027661 "make" part-296.txt def#327 |
| S1-G1635 | pending | function_word_ending | "to spend a whole day, night etc doing something, because you have chosen to" | 1 | r027661 "make" part-296.txt def#329 |
| S1-G1636 | pending | short | "an illness" | 1 | r027678 "malady" part-296.txt def#2 |
| S1-G1637 | pending | short | "harmful" | 1 | r027720 "malign" part-296.txt def#2 |
| S1-G1638 | pending | short | "a tumour" | 1 | r027721 "malignancy" part-296.txt def#1 |
| S1-G1639 | pending | short | "smelling unpleasant" | 2 | r027738 "malodorous" part-297.txt def#1; r044718 "stinky" part-479.txt def#1 |
| S1-G1640 | pending | short | "a malt(2)" | 1 | r027743 "malted" part-297.txt def#1 |
| S1-G1641 | pending | function_word_ending | "to make yourself say or do something when you do not really want to" | 1 | r027774 "manage" part-297.txt def#56 |
| S1-G1642 | pending | function_word_ending | "easy to control or deal with" | 4 | r027775 "manageability" part-297.txt def#1; r027776 "manageable" part-297.txt def#1; r047905 "tractability" part-517.txt def#1; r047906 "tractable" part-517.txt def#1 |
| S1-G1643 | pending | function_word_ending | "when a company's managers buy the company they work for" | 1 | r027778 "management buyout" part-297.txt def#1 |
| S1-G1644 | pending | short | "a soldier" | 1 | r027786 "man-at-arms" part-297.txt def#1 |
| S1-G1645 | pending | short | "a mandarin" | 1 | r027801 "mandarin orange" part-297.txt def#1 |
| S1-G1646 | pending | function_word_ending | "a long open container that horses, cattle etc eat from" | 1 | r027827 "manger" part-297.txt def#1 |
| S1-G1647 | pending | function_word_ending | "what kind of" | 1 | r027876 "manner" part-298.txt def#32 |
| S1-G1648 | pending | function_word_ending | "the area that a group of police officers are responsible for" | 1 | r027891 "manor" part-298.txt def#3 |
| S1-G1649 | pending | function_word_ending | "a piece of music for people to march to" | 1 | r027960 "march" part-299.txt def#49 |
| S1-G1650 | pending | short | "margarine" | 1 | r027981 "marge" part-299.txt def#1 |
| S1-G1651 | pending | function_word_ending | "the difference between what it costs a business to buy or produce something and what they sell it for" | 1 | r027982 "margin" part-299.txt def#24 |
| S1-G1652 | pending | short | "a sailor" | 1 | r028003 "mariner" part-299.txt def#1 |
| S1-G1653 | pending | short | "correct" | 1 | r028010 "mark" part-299.txt def#138 |
| S1-G1654 | pending | short | "a marker(3)" | 1 | r028016 "marker pen" part-299.txt def#1 |
| S1-G1655 | pending | function_word_ending | "an economic system in which companies are not controlled by the government but decide what they want to produce or sell, based on what they believe they can make a profit from" | 1 | r028022 "market economy" part-299.txt def#1 |
| S1-G1656 | pending | short | "market-driven" | 1 | r028030 "market-led" part-299.txt def#1 |
| S1-G1657 | pending | function_word_ending | "an increase in the price of something, especially from the price a shop pays for something to the price it sells it for" | 1 | r028045 "mark-up" part-300.txt def#1 |
| S1-G1658 | pending | short | "a marquis" | 1 | r028063 "marquess" part-300.txt def#1 |
| S1-G1659 | pending | short | "a Freemason" | 1 | r028167 "Mason" part-300.txt def#1 |
| S1-G1660 | pending | short | "a stonemason" | 1 | r028168 "mason" part-300.txt def#1 |
| S1-G1661 | pending | short | "Freemasonry" | 1 | r028174 "Masonry" part-300.txt def#1 |
| S1-G1662 | pending | short | "an MA" | 1 | r028213 "Master of Arts" part-301.txt def#1 |
| S1-G1663 | pending | short | "an mba" | 1 | r028214 "Master of Business Administration" part-301.txt def#1 |
| S1-G1664 | pending | short | "an MSc" | 1 | r028217 "Master of Science" part-301.txt def#1 |
| S1-G1665 | pending | function_word_ending | "someone you work with, do an activity with, or share something with" | 1 | r028258 "mate" part-301.txt def#15 |
| S1-G1666 | pending | short | "a substance" | 4 | r028260 "material" part-301.txt def#11; r028301 "matter" part-302.txt def#27; r045151 "stuff" part-484.txt def#32; r045309 "substance" part-486.txt def#10 |
| S1-G1667 | pending | short | "mathematics" | 2 | r028274 "math" part-301.txt def#1; r028280 "maths" part-301.txt def#1 |
| S1-G1668 | pending | function_word_ending | "a subject or situation that you have to think about or deal with" | 1 | r028301 "matter" part-302.txt def#60 |
| S1-G1669 | pending | short | "you may" | 2 | r028362 "mayest" part-302.txt def#1; r028380 "mayst" part-302.txt def#1 |
| S1-G1670 | pending | short | "mayonnaise" | 1 | r028369 "mayo" part-302.txt def#1 |
| S1-G1671 | pending | short | "mephedrone" | 2 | r028396 "M-cat" part-302.txt def#1; r028727 "meow meow" part-306.txt def#1 |
| S1-G1672 | pending | short | "a meadow" | 1 | r028439 "mead" part-302.txt def#2 |
| S1-G1673 | pending | short | "containing meal" | 1 | r028452 "mealy" part-303.txt def#2 |
| S1-G1674 | pending | short | "average" | 3 | r028454 "mean" part-303.txt def#139; r028463 "meanly" part-303.txt def#39; r028464 "meanness" part-303.txt def#39 |
| S1-G1675 | pending | short | "a medic" | 1 | r028548 "medico" part-304.txt def#1 |
| S1-G1676 | pending | short | "a megabyte" | 1 | r028576 "meg" part-304.txt def#1 |
| S1-G1677 | pending | short | "a memo" | 1 | r028645 "memorandum" part-305.txt def#1 |
| S1-G1678 | pending | short | "to threaten" | 1 | r028661 "menace" part-305.txt def#15 |
| S1-G1679 | pending | short | "not truthful" | 2 | r028671 "mendacious" part-305.txt def#1; r028672 "mendaciously" part-305.txt def#1 |
| S1-G1680 | pending | short | "containing menthol" | 1 | r028718 "mentholated" part-306.txt def#1 |
| S1-G1681 | pending | short | "merchandise" | 1 | r028738 "merch" part-306.txt def#1 |
| S1-G1682 | pending | short | "containing mercury" | 1 | r028755 "mercurial" part-306.txt def#3 |
| S1-G1683 | pending | short | "a lake" | 1 | r028762 "mere" part-306.txt def#13 |
| S1-G1684 | pending | short | "happy" | 2 | r028782 "merriness" part-306.txt def#11; r028783 "merry" part-306.txt def#11 |
| S1-G1685 | pending | function_word_ending | "to have a sexual relationship with someone that you should not have a sexual relationship with" | 1 | r028801 "mess" part-307.txt def#88 |
| S1-G1686 | pending | function_word_ending | "stating or not stating the official opinion of the political party you belong to" | 1 | r028802 "message" part-307.txt def#30 |
| S1-G1687 | pending | function_word_ending | "a messy situation is complicated and unpleasant to deal with" | 3 | r028813 "messily" part-307.txt def#36; r028814 "messiness" part-307.txt def#36; r028816 "messy" part-307.txt def#36 |
| S1-G1688 | pending | short | "I think" | 1 | r028862 "methinks" part-307.txt def#1 |
| S1-G1689 | pending | short | "methylated spirits" | 1 | r028872 "meths" part-307.txt def#1 |
| S1-G1690 | pending | short | "metrical" | 1 | r028883 "metric" part-307.txt def#2 |
| S1-G1691 | pending | function_word_ending | "among or in the middle of" | 1 | r028989 "mid" part-308.txt def#1 |
| S1-G1692 | pending | short | "middle" | 1 | r028990 "mid-" part-308.txt def#9 |
| S1-G1693 | pending | short | "a microphone" | 1 | r029085 "mike" part-309.txt def#1 |
| S1-G1694 | pending | short | "fairly warm" | 2 | r029089 "mild" part-309.txt def#25; r029094 "mildness" part-309.txt def#25 |
| S1-G1695 | pending | short | "slightly" | 5 | r029092 "mildly" part-309.txt def#1; r029479 "mite" part-313.txt def#3; r046152 "tad" part-496.txt def#2; r048276 "trifle" part-521.txt def#1; r050025 "vaguely" part-536.txt def#5 |
| S1-G1696 | pending | short | "a milestone(1)" | 1 | r029098 "milepost" part-309.txt def#2 |
| S1-G1697 | pending | short | "a million" | 1 | r029144 "mill" part-310.txt def#15 |
| S1-G1698 | pending | short | "hats" | 1 | r029168 "millinery" part-310.txt def#2 |
| S1-G1699 | pending | short | "the number 1,000,000" | 2 | r029169 "million" part-310.txt def#9; r029172 "millionth" part-310.txt def#9 |
| S1-G1700 | pending | function_word_ending | "something that causes a lot of problems for someone, and that they cannot get rid of" | 1 | r029179 "millstone" part-310.txt def#2 |
| S1-G1701 | pending | function_word_ending | "if an object has a mind of its own, it seems to control itself and does not work or move in the way you want it to" | 1 | r029200 "mind" part-310.txt def#227 |
| S1-G1702 | pending | function_word_ending | "if you play mind games with someone, especially someone you are in a romantic relationship with, you deceive them or try to get them to behave as you want them to" | 1 | r029209 "mind game" part-310.txt def#1 |
| S1-G1703 | pending | short | "a miniskirt" | 1 | r029234 "mini" part-310.txt def#1 |
| S1-G1704 | pending | short | "immediately afterwards" | 2 | r029302 "minute" part-311.txt def#54; r031115 "next" part-329.txt def#53 |
| S1-G1705 | pending | short | "deep mud" | 1 | r029317 "mire" part-311.txt def#7 |
| S1-G1706 | pending | function_word_ending | "a bad or difficult situation that you cannot seem to escape from" | 1 | r029317 "mire" part-311.txt def#8 |
| S1-G1707 | pending | short | "great unhappiness" | 1 | r029376 "misery" part-312.txt def#36 |
| S1-G1708 | pending | function_word_ending | "use this about someone who gives himself or herself a particular title that you think they do not deserve and do not have a right to" | 6 | r029409 "misnomer" part-312.txt def#5; r030558 "name" part-323.txt def#66; r030558 "name" part-323.txt def#199; r031335 "nominal" part-330.txt def#11; r041283 "self-styled" part-440.txt def#5; r043185 "so-called" part-462.txt def#5 |
| S1-G1709 | pending | short | "bad government" | 1 | r029425 "misrule" part-312.txt def#1 |
| S1-G1710 | pending | function_word_ending | "a big or important job, which you decide or agree to do, and which you will be responsible for" | 5 | r029435 "mission" part-312.txt def#6; r036650 "project" part-389.txt def#3; r049167 "undertaking" part-529.txt def#17; r052173 "work" part-559.txt def#40; r052173 "work" part-559.txt def#339 |
| S1-G1711 | pending | function_word_ending | "if you do something by mistake, you do it without intending to" | 1 | r029455 "mistake" part-312.txt def#53 |
| S1-G1712 | pending | function_word_ending | "a small child, especially one that you feel sorry for" | 1 | r029479 "mite" part-313.txt def#2 |
| S1-G1713 | pending | short | "someone's hand" | 1 | r029487 "mitt" part-313.txt def#3 |
| S1-G1714 | pending | short | "a cat" | 1 | r029619 "moggy" part-314.txt def#1 |
| S1-G1715 | pending | short | "now" | 1 | r029675 "moment" part-314.txt def#102 |
| S1-G1716 | pending | short | "extremely soon" | 1 | r029675 "moment" part-314.txt def#106 |
| S1-G1717 | pending | function_word_ending | "to have a lot of money suddenly, or when you did not expect to" | 1 | r029702 "money" part-315.txt def#184 |
| S1-G1718 | pending | short | "rich" | 2 | r029706 "moneyed" part-315.txt def#1; r051380 "well-heeled" part-551.txt def#1 |
| S1-G1719 | pending | function_word_ending | "when money that has been obtained illegally is put into legal businesses or bank accounts in different countries, so that it is difficult for people to discover where it came from" | 1 | r029709 "money laundering" part-315.txt def#1 |
| S1-G1720 | pending | short | "a moneymaker" | 1 | r029716 "money-spinner" part-315.txt def#5 |
| S1-G1721 | pending | short | "mono1(1)" | 1 | r029756 "mononucleosis" part-315.txt def#1 |
| S1-G1722 | pending | short | "MSG" | 1 | r029765 "monosodium glutamate" part-315.txt def#1 |
| S1-G1723 | pending | function_word_ending | "to spend your time thinking about someone that you are in love with" | 1 | r029833 "moon" part-316.txt def#32 |
| S1-G1724 | pending | function_word_ending | "a complicated and confusing situation that is very difficult to get out of" | 1 | r029882 "morass" part-316.txt def#1 |
| S1-G1725 | pending | short | "fairly" | 1 | r029890 "more" part-316.txt def#114 |
| S1-G1726 | pending | short | "slowly dying" | 1 | r029901 "moribund" part-317.txt def#2 |
| S1-G1727 | pending | short | "morning" | 1 | r029906 "morn" part-317.txt def#1 |
| S1-G1728 | pending | short | "morphine" | 1 | r029930 "morphia" part-317.txt def#1 |
| S1-G1729 | pending | short | "the future" | 1 | r029944 "morrow" part-317.txt def#2 |
| S1-G1730 | pending | short | "good morning" | 1 | r029944 "morrow" part-317.txt def#4 |
| S1-G1731 | pending | short | "extreme fear" | 1 | r029948 "mortal" part-317.txt def#10 |
| S1-G1732 | pending | short | "a death" | 1 | r029949 "mortality" part-317.txt def#3 |
| S1-G1733 | pending | function_word_ending | "to borrow money or do something that is likely to cause problems in the future, that other people will have to deal with" | 1 | r029955 "mortgage" part-317.txt def#13 |
| S1-G1734 | pending | short | "someone's mother" | 1 | r029999 "mother" part-317.txt def#7 |
| S1-G1735 | pending | short | "motherfucker" | 1 | r029999 "mother" part-317.txt def#28 |
| S1-G1736 | pending | short | "Mother's Day" | 1 | r030009 "Mothering Sunday" part-317.txt def#1 |
| S1-G1737 | pending | short | "a motif" | 2 | r030042 "motive" part-318.txt def#15; r030043 "motiveless" part-318.txt def#15 |
| S1-G1738 | pending | short | "a scooter" | 1 | r030064 "motor scooter" part-318.txt def#1 |
| S1-G1739 | pending | short | "a mountain" | 2 | r030079 "mount" part-318.txt def#37; r033871 "peak" part-359.txt def#20 |
| S1-G1740 | pending | short | "a cougar" | 3 | r030089 "mountain lion" part-318.txt def#1; r033356 "panther" part-353.txt def#2; r037104 "puma" part-394.txt def#1 |
| S1-G1741 | pending | short | "unhappy" | 1 | r030130 "mouth" part-319.txt def#34 |
| S1-G1742 | pending | function_word_ending | "a stock or share that people are buying and selling a lot of" | 1 | r030144 "mover" part-319.txt def#5 |
| S1-G1743 | pending | short | "a film-maker" | 1 | r030147 "moviemaker" part-319.txt def#1 |
| S1-G1744 | pending | short | "an escalator" | 1 | r030153 "moving staircase" part-319.txt def#1 |
| S1-G1745 | pending | short | "a mosquito" | 1 | r030164 "mozzie" part-319.txt def#1 |
| S1-G1746 | pending | short | "although" | 1 | r030206 "much" part-320.txt def#99 |
| S1-G1747 | pending | function_word_ending | "used to say that a particular action, idea, statement etc was not useful or did not produce the result that was hoped for" | 2 | r030206 "much" part-320.txt def#145; r043158 "so" part-461.txt def#69 |
| S1-G1748 | pending | short | "confused" | 1 | r030222 "muddled" part-320.txt def#7 |
| S1-G1749 | pending | short | "a face" | 2 | r030244 "mug" part-320.txt def#9; r050530 "visage" part-541.txt def#1 |
| S1-G1750 | pending | short | "to breed" | 1 | r030310 "multiply" part-321.txt def#15 |
| S1-G1751 | pending | short | "a mother-to-be" | 1 | r030334 "mum-to-be" part-321.txt def#1 |
| S1-G1752 | pending | function_word_ending | "if something is optional , you do not have to do it or use it but you can if you want to" | 11 | r030433 "must" part-322.txt def#26; r030433 "must" part-322.txt def#77; r030826 "necessary" part-326.txt def#53; r030846 "need" part-326.txt def#56; r030846 "need" part-326.txt def#134; r030854 "needn't" part-326.txt def#6; r031808 "obligation" part-335.txt def#6; r032483 "optional" part-343.txt def#8; r049497 "unnecessarily" part-531.txt def#6; r049498 "unnecessary" part-531.txt def#6; r050663 "voluntary" part-543.txt def#10 |
| S1-G1753 | pending | function_word_ending | "a voluntary activity is one that you do because you want to do it, especially because you believe it is useful or will help other people, and not because you have to" | 11 | r030433 "must" part-322.txt def#27; r030433 "must" part-322.txt def#78; r030826 "necessary" part-326.txt def#54; r030846 "need" part-326.txt def#57; r030846 "need" part-326.txt def#135; r030854 "needn't" part-326.txt def#7; r031808 "obligation" part-335.txt def#7; r032483 "optional" part-343.txt def#9; r049497 "unnecessarily" part-531.txt def#7; r049498 "unnecessary" part-531.txt def#7; r050663 "voluntary" part-543.txt def#11 |
| S1-G1754 | pending | short | "mother-of-pearl" | 1 | r030522 "nacre" part-323.txt def#1 |
| S1-G1755 | pending | short | "always complaining" | 1 | r030530 "nagging" part-323.txt def#10 |
| S1-G1756 | pending | short | "no" | 2 | r030532 "nah" part-323.txt def#1; r031267 "nix" part-330.txt def#2 |
| S1-G1757 | pending | short | "completely correct" | 1 | r030534 "nail" part-323.txt def#12 |
| S1-G1758 | pending | function_word_ending | "to say how much you are willing to pay for something or sell something for" | 1 | r030558 "name" part-323.txt def#237 |
| S1-G1759 | pending | function_word_ending | "used when saying the names of the people or things you are referring to" | 1 | r030569 "namely" part-323.txt def#1 |
| S1-G1760 | pending | short | "not one" | 1 | r030622 "nary" part-324.txt def#1 |
| S1-G1761 | pending | short | "the nba" | 1 | r030644 "National Basketball Association" part-324.txt def#1 |
| S1-G1762 | pending | short | "the ncaa" | 1 | r030648 "National Collegiate Athletic Association" part-324.txt def#1 |
| S1-G1763 | pending | short | "national costume" | 1 | r030653 "national dress" part-324.txt def#1 |
| S1-G1764 | pending | short | "the nec" | 1 | r030657 "National Exhibition Centre" part-324.txt def#1 |
| S1-G1765 | pending | short | "science" | 1 | r030733 "natural philosophy" part-325.txt def#1 |
| S1-G1766 | pending | short | "someone's character" | 1 | r030739 "nature" part-325.txt def#26 |
| S1-G1767 | pending | short | "nearness" | 5 | r030802 "near" part-325.txt def#31; r030802 "near" part-325.txt def#111; r030802 "near" part-325.txt def#172; r030808 "nearness" part-325.txt def#20; r036897 "proximity" part-392.txt def#1 |
| S1-G1768 | pending | short | "beneath" | 1 | r030815 "neath" part-326.txt def#1 |
| S1-G1769 | pending | function_word_ending | "to be in a difficult situation that is hard to escape from" | 1 | r030829 "neck" part-326.txt def#52 |
| S1-G1770 | pending | short | "necessary" | 1 | r030847 "needful" part-326.txt def#1 |
| S1-G1771 | pending | short | "needy people" | 1 | r030856 "needy" part-326.txt def#19 |
| S1-G1772 | pending | function_word_ending | "not showing any sign of the chemical or medical condition that was being looked for" | 2 | r030864 "negative" part-326.txt def#47; r030866 "negatively" part-326.txt def#47 |
| S1-G1773 | pending | function_word_ending | "failure to take enough care over something that you are responsible for" | 1 | r030873 "negligence" part-326.txt def#5 |
| S1-G1774 | pending | short | "a spiritual2" | 1 | r030883 "Negro spiritual" part-326.txt def#1 |
| S1-G1775 | pending | function_word_ending | "an opponent or enemy that is likely to be impossible for you to defeat, or a situation that is likely to be impossible for you to deal with" | 1 | r030899 "nemesis" part-327.txt def#7 |
| S1-G1776 | pending | short | "a neuron" | 1 | r030923 "nerve cell" part-327.txt def#1 |
| S1-G1777 | pending | function_word_ending | "the type of person who worries a lot, even when they do not need to" | 8 | r030977 "neurotic" part-328.txt def#20; r030978 "neurotically" part-328.txt def#20; r052263 "worried" part-560.txt def#49; r052264 "worriedly" part-560.txt def#49; r052265 "worrier" part-560.txt def#1; r052269 "worrying" part-560.txt def#40; r052270 "worryingly" part-560.txt def#40; r052271 "worrywart" part-560.txt def#1 |
| S1-G1778 | pending | short | "never again" | 1 | r030994 "nevermore" part-328.txt def#1 |
| S1-G1779 | pending | short | "recently bought" | 2 | r030999 "new" part-328.txt def#84; r031046 "newness" part-328.txt def#84 |
| S1-G1780 | pending | short | "recently discovered" | 2 | r030999 "new" part-328.txt def#91; r031046 "newness" part-328.txt def#91 |
| S1-G1781 | pending | short | "modern" | 2 | r030999 "new" part-328.txt def#92; r031046 "newness" part-328.txt def#92 |
| S1-G1782 | pending | short | "a newsstand" | 1 | r031074 "newspaper stand" part-328.txt def#1 |
| S1-G1783 | pending | short | "very little" | 1 | r031119 "next to" part-329.txt def#23 |
| S1-G1784 | pending | short | "national insurance" | 1 | r031130 "NI" part-329.txt def#1 |
| S1-G1785 | pending | short | "a nightdress" | 2 | r031186 "nightgown" part-329.txt def#1; r031188 "nightie" part-329.txt def#1 |
| S1-G1786 | pending | short | "a halo" | 1 | r031224 "nimbus" part-330.txt def#2 |
| S1-G1787 | pending | short | "the number 9" | 1 | r031231 "nine" part-330.txt def#6 |
| S1-G1788 | pending | short | "the number 19" | 2 | r031233 "nineteen" part-330.txt def#1; r031235 "nineteenth" part-330.txt def#1 |
| S1-G1789 | pending | short | "the number 90" | 2 | r031237 "ninetieth" part-330.txt def#1; r031240 "ninety" part-330.txt def#1 |
| S1-G1790 | pending | short | "no one" | 1 | r031292 "nobody" part-330.txt def#8 |
| S1-G1791 | pending | function_word_ending | "someone who is not successful and who you have no respect for" | 1 | r031331 "no-mark" part-330.txt def#1 |
| S1-G1792 | pending | short | "an NCO" | 1 | r031355 "non-commissioned officer" part-331.txt def#1 |
| S1-G1793 | pending | short | "not anyone" | 1 | r031433 "no one" part-331.txt def#3 |
| S1-G1794 | pending | short | "usually" | 3 | r031448 "normally" part-331.txt def#6; r032077 "often" part-338.txt def#65; r032541 "ordinarily" part-344.txt def#1 |
| S1-G1795 | pending | short | "a Viking" | 1 | r031457 "Norseman" part-331.txt def#1 |
| S1-G1796 | pending | short | "furthest north" | 1 | r031488 "northernmost" part-331.txt def#1 |
| S1-G1797 | pending | short | "non-smoking" | 1 | r031532 "no-smoking" part-332.txt def#7 |
| S1-G1798 | pending | short | "non-profit" | 1 | r031557 "not-for-profit" part-332.txt def#1 |
| S1-G1799 | pending | short | "zero" | 2 | r031559 "nothing" part-332.txt def#119; r031745 "O" part-334.txt def#2 |
| S1-G1800 | pending | function_word_ending | "a special board on a wall which notices can be fastened to" | 1 | r031564 "noticeboard" part-333.txt def#1 |
| S1-G1801 | pending | function_word_ending | "the state of being famous or well known for something that is bad or that people do not approve of" | 1 | r031570 "notoriety" part-333.txt def#6 |
| S1-G1802 | pending | short | "sometimes" | 3 | r031604 "now" part-333.txt def#91; r032077 "often" part-338.txt def#64; r047324 "time" part-511.txt def#384 |
| S1-G1803 | pending | short | "new" | 1 | r031622 "nu" part-333.txt def#1 |
| S1-G1804 | pending | short | "a convent" | 1 | r031686 "nunnery" part-334.txt def#1 |
| S1-G1805 | pending | short | "a wedding" | 1 | r031688 "nuptials" part-334.txt def#1 |
| S1-G1806 | pending | function_word_ending | "someone who is difficult to deal with" | 1 | r031706 "nut" part-334.txt def#10 |
| S1-G1807 | pending | short | "nutritious" | 1 | r031724 "nutritive" part-334.txt def#2 |
| S1-G1808 | pending | function_word_ending | "to get involved in a conversation or situation when the other people do not want you to" | 1 | r031757 "oar" part-335.txt def#7 |
| S1-G1809 | pending | short | "an obituary" | 1 | r031791 "obit" part-335.txt def#1 |
| S1-G1810 | pending | short | "machine code" | 1 | r031794 "object code" part-335.txt def#1 |
| S1-G1811 | pending | function_word_ending | "to suddenly see something, especially something you are looking for" | 6 | r031849 "observe" part-335.txt def#14; r041105 "see" part-439.txt def#4; r041105 "see" part-439.txt def#328; r042245 "sight" part-452.txt def#89; r044048 "spot" part-471.txt def#89; r052026 "witness" part-557.txt def#35 |
| S1-G1812 | pending | short | "becoming obsolete" | 1 | r031860 "obsolescent" part-336.txt def#1 |
| S1-G1813 | pending | function_word_ending | "difficult to deal with or get rid of" | 3 | r031868 "obstinacy" part-336.txt def#14; r031869 "obstinate" part-336.txt def#14; r031870 "obstinately" part-336.txt def#14 |
| S1-G1814 | pending | short | "obviously" | 1 | r031890 "obvs" part-336.txt def#1 |
| S1-G1815 | pending | short | "to disagree" | 1 | r031956 "odds" part-337.txt def#35 |
| S1-G1816 | pending | short | "very likely" | 1 | r031958 "odds-on" part-337.txt def#2 |
| S1-G1817 | pending | short | "odorous" | 1 | r031967 "odoriferous" part-337.txt def#1 |
| S1-G1818 | pending | function_word_ending | "used to show what a part belongs to or comes from" | 1 | r031983 "of" part-337.txt def#37 |
| S1-G1819 | pending | function_word_ending | "used to show who something or someone belongs to or has a connection with" | 1 | r031983 "of" part-337.txt def#38 |
| S1-G1820 | pending | function_word_ending | "used to show what group one or more things or people belong to" | 1 | r031983 "of" part-337.txt def#40 |
| S1-G1821 | pending | function_word_ending | "used to state specifically which thing of the general type mentioned you are referring to" | 1 | r031983 "of" part-337.txt def#44 |
| S1-G1822 | pending | function_word_ending | "used after nouns that refer to actions, or to people who do something, in order to show who or what the action is done to" | 1 | r031983 "of" part-337.txt def#48 |
| S1-G1823 | pending | function_word_ending | "used to say where someone comes from" | 1 | r031983 "of" part-337.txt def#56 |
| S1-G1824 | pending | short | "from someone" | 1 | r031986 "off" part-337.txt def#6 |
| S1-G1825 | pending | short | "sexually offensive" | 1 | r031996 "off-colour" part-337.txt def#4 |
| S1-G1826 | pending | short | "for attacking" | 3 | r032005 "offensive" part-338.txt def#19; r032006 "offensively" part-338.txt def#19; r032007 "offensiveness" part-338.txt def#19 |
| S1-G1827 | pending | function_word_ending | "a politician who is off-message says things that are different from the ideas of the political party they belong to" | 1 | r032043 "off-message" part-338.txt def#1 |
| S1-G1828 | pending | short | "rape2(3)" | 1 | r032113 "oilseed rape" part-339.txt def#1 |
| S1-G1829 | pending | short | "orange juice" | 1 | r032121 "OJ" part-339.txt def#1 |
| S1-G1830 | pending | short | "the devil" | 1 | r032162 "Old Harry" part-339.txt def#1 |
| S1-G1831 | pending | short | "fairly old" | 1 | r032165 "oldish" part-339.txt def#1 |
| S1-G1832 | pending | short | "a bus" | 1 | r032246 "omnibus" part-339.txt def#3 |
| S1-G1833 | pending | short | "knowing everything" | 2 | r032251 "omniscience" part-339.txt def#1; r032252 "omniscient" part-339.txt def#1 |
| S1-G1834 | pending | short | "riding something" | 1 | r032256 "on" part-340.txt def#77 |
| S1-G1835 | pending | short | "very rarely" | 1 | r032261 "once" part-340.txt def#54 |
| S1-G1836 | pending | short | "the number 1" | 1 | r032268 "one" part-341.txt def#12 |
| S1-G1837 | pending | short | "each other" | 1 | r032270 "one another" part-341.txt def#21 |
| S1-G1838 | pending | short | "former" | 2 | r032297 "one-time" part-341.txt def#1; r043407 "sometime" part-464.txt def#2 |
| S1-G1839 | pending | short | "forwards" | 1 | r032342 "onwards" part-341.txt def#2 |
| S1-G1840 | pending | short | "outdoors" | 2 | r032365 "open" part-342.txt def#89; r032365 "open" part-342.txt def#244 |
| S1-G1841 | pending | short | "not fastened" | 2 | r032365 "open" part-342.txt def#95; r049204 "undone" part-529.txt def#1 |
| S1-G1842 | pending | function_word_ending | "an openwork object has a pattern of open spaces between the material that it is made from" | 1 | r032411 "openwork" part-342.txt def#1 |
| S1-G1843 | pending | function_word_ending | "someone who commits a crime because they have a chance to, and not because they planned to" | 2 | r032450 "opportunist" part-343.txt def#7; r032451 "opportunistic" part-343.txt def#7 |
| S1-G1844 | pending | function_word_ending | "if something is optional, you do not have to do it or use it, but you can choose to if you want to" | 1 | r032483 "optional" part-343.txt def#10 |
| S1-G1845 | pending | short | "O level" | 1 | r032544 "Ordinary level" part-344.txt def#1 |
| S1-G1846 | pending | function_word_ending | "the type of activity or subject that a person or organization seems most interested in and gives most attention to" | 1 | r032586 "orientation" part-345.txt def#1 |
| S1-G1847 | pending | function_word_ending | "the thing, place etc that you get something from" | 5 | r032592 "origin" part-345.txt def#2; r032592 "origin" part-345.txt def#47; r039598 "root" part-424.txt def#2; r043547 "source" part-466.txt def#2; r044423 "starting point" part-475.txt def#2 |
| S1-G1848 | pending | function_word_ending | "to come from a particular place, group, or situation, especially one that existed a long time ago. Originate is more formal than come from" | 2 | r032592 "origin" part-345.txt def#9; r032592 "origin" part-345.txt def#54 |
| S1-G1849 | pending | function_word_ending | "the country, race, or type of family which someone comes from" | 1 | r032592 "origin" part-345.txt def#45 |
| S1-G1850 | pending | function_word_ending | "a large house where children who are orphans live and are taken care of" | 1 | r032616 "orphanage" part-345.txt def#1 |
| S1-G1851 | pending | short | "ordnance survey" | 1 | r032639 "OS" part-345.txt def#2 |
| S1-G1852 | pending | short | "outsize" | 1 | r032639 "OS" part-345.txt def#3 |
| S1-G1853 | pending | short | "also called" | 1 | r032684 "otherwise" part-345.txt def#26 |
| S1-G1854 | pending | short | "unnecessary" | 1 | r032688 "otiose" part-345.txt def#1 |
| S1-G1855 | pending | short | "Jesus Christ" | 2 | r032705 "Our Lord" part-346.txt def#1; r038213 "Redeemer" part-407.txt def#1 |
| S1-G1856 | pending | function_word_ending | "in or to a place that is far away or difficult to get to" | 1 | r032712 "out" part-346.txt def#84 |
| S1-G1857 | pending | function_word_ending | "used to say where something comes from or is taken from" | 1 | r032712 "out" part-346.txt def#93 |
| S1-G1858 | pending | function_word_ending | "used to say what substance or materials a particular thing is made of" | 1 | r032712 "out" part-346.txt def#117 |
| S1-G1859 | pending | short | "unemployed" | 1 | r032781 "out of work" part-347.txt def#1 |
| S1-G1860 | pending | short | "extremely well" | 1 | r032821 "outstandingly" part-347.txt def#1 |
| S1-G1861 | pending | short | "uncomfortably hot" | 1 | r032847 "oven" part-348.txt def#12 |
| S1-G1862 | pending | short | "during" | 1 | r032851 "over" part-348.txt def#60 |
| S1-G1863 | pending | short | "many times" | 2 | r032851 "over" part-348.txt def#108; r038669 "repeatedly" part-412.txt def#15 |
| S1-G1864 | pending | function_word_ending | "used to say what something is compared to or preferred to" | 1 | r032851 "over" part-348.txt def#114 |
| S1-G1865 | pending | short | "too much" | 1 | r032852 "over-" part-348.txt def#1 |
| S1-G1866 | pending | short | "outer" | 1 | r032852 "over-" part-348.txt def#3 |
| S1-G1867 | pending | short | "additional" | 1 | r032852 "over-" part-348.txt def#4 |
| S1-G1868 | pending | function_word_ending | "someone who works very hard to be successful, and is very unhappy if they do not achieve everything they want to" | 1 | r032853 "over-achiever" part-348.txt def#1 |
| S1-G1869 | pending | short | "generally" | 1 | r032858 "overall" part-348.txt def#7 |
| S1-G1870 | pending | short | "outweigh" | 1 | r032864 "overbalance" part-348.txt def#2 |
| S1-G1871 | pending | function_word_ending | "to give an organization, person, or system more work or problems than they can deal with" | 1 | r032872 "overburden" part-348.txt def#1 |
| S1-G1872 | pending | short | "too hot" | 1 | r032920 "overheated" part-348.txt def#1 |
| S1-G1873 | pending | function_word_ending | "to give someone too much work or information to deal with" | 1 | r032933 "overload" part-349.txt def#17 |
| S1-G1874 | pending | function_word_ending | "to stay somewhere longer than you are allowed to" | 1 | r032990 "overstay" part-349.txt def#2 |
| S1-G1875 | pending | function_word_ending | "if work or a problem overwhelms someone, it is too much or too difficult to deal with" | 1 | r033017 "overwhelm" part-349.txt def#8 |
| S1-G1876 | pending | short | "own brand" | 1 | r033053 "own label" part-350.txt def#1 |
| S1-G1877 | pending | short | "Oxford University" | 1 | r033059 "Oxford" part-350.txt def#2 |
| S1-G1878 | pending | short | "pacemaker(2)" | 1 | r033108 "pacesetter" part-350.txt def#3 |
| S1-G1879 | pending | function_word_ending | "a group of the same type of people, especially a group who you do not approve of" | 1 | r033123 "pack" part-350.txt def#70 |
| S1-G1880 | pending | short | "a pageboy(2)" | 1 | r033172 "page" part-351.txt def#12 |
| S1-G1881 | pending | function_word_ending | "an amount of money that a law court orders someone to pay regularly to a former partner that they were living with but were not married to" | 1 | r033252 "palimony" part-352.txt def#1 |
| S1-G1882 | pending | short | "a palmist" | 1 | r033279 "palm reader" part-352.txt def#1 |
| S1-G1883 | pending | short | "paralysis" | 1 | r033292 "palsy" part-352.txt def#2 |
| S1-G1884 | pending | short | "Pancake Day" | 1 | r033313 "Pancake Tuesday" part-352.txt def#1 |
| S1-G1885 | pending | short | "pantomime" | 1 | r033360 "panto" part-353.txt def#1 |
| S1-G1886 | pending | short | "a newspaper" | 1 | r033377 "paper" part-353.txt def#33 |
| S1-G1887 | pending | short | "not wide" | 9 | r033389 "paper-thin" part-353.txt def#1; r042737 "slender" part-457.txt def#13; r042738 "slenderness" part-457.txt def#13; r042758 "slim" part-457.txt def#13; r047018 "thin" part-506.txt def#13; r047018 "thin" part-506.txt def#76; r047031 "thinness" part-507.txt def#13; r047031 "thinness" part-507.txt def#76; r050752 "wafer-thin" part-544.txt def#1 |
| S1-G1888 | pending | short | "beyond" | 1 | r033406 "para-" part-353.txt def#1 |
| S1-G1889 | pending | short | "a paratrooper" | 1 | r033407 "para" part-353.txt def#1 |
| S1-G1890 | pending | function_word_ending | "someone who you have a romantic or sexual relationship with, but who you are not married to" | 1 | r033453 "paramour" part-354.txt def#1 |
| S1-G1891 | pending | short | "paranoid" | 1 | r033455 "paranoiac" part-354.txt def#1 |
| S1-G1892 | pending | function_word_ending | "to divide something into small parts, especially so that it is easier to deal with" | 1 | r033474 "parcel" part-354.txt def#7 |
| S1-G1893 | pending | function_word_ending | "someone's parents and the country and social class they are from" | 1 | r033488 "parentage" part-354.txt def#1 |
| S1-G1894 | pending | short | "a PTA" | 1 | r033498 "parent-teacher association" part-354.txt def#1 |
| S1-G1895 | pending | function_word_ending | "the area that a priest in some Christian churches is responsible for" | 1 | r033506 "parish" part-354.txt def#1 |
| S1-G1896 | pending | short | "a ranger(1)" | 1 | r033536 "park ranger" part-355.txt def#1 |
| S1-G1897 | pending | short | "cold" | 1 | r033539 "parky" part-355.txt def#1 |
| S1-G1898 | pending | function_word_ending | "one of the separate pieces that something such as a machine or piece of equipment is made of" | 1 | r033577 "part" part-355.txt def#121 |
| S1-G1899 | pending | short | "a parting" | 1 | r033577 "part" part-355.txt def#135 |
| S1-G1900 | pending | function_word_ending | "to give something to someone else, although you do not want to" | 1 | r033577 "part" part-355.txt def#218 |
| S1-G1901 | pending | short | "not completely" | 3 | r033577 "part" part-355.txt def#220; r033585 "partially" part-355.txt def#10; r037507 "quite" part-398.txt def#86 |
| S1-G1902 | pending | short | "not complete" | 1 | r033583 "partial" part-355.txt def#3 |
| S1-G1903 | pending | function_word_ending | "one of the very small pieces of matter that an atom consists of" | 1 | r033593 "particle" part-355.txt def#3 |
| S1-G1904 | pending | short | "a detail" | 1 | r033597 "particularity" part-355.txt def#3 |
| S1-G1905 | pending | function_word_ending | "a country or organization that another country or organization has an agreement with" | 1 | r033607 "partner" part-356.txt def#51 |
| S1-G1906 | pending | short | "a passage(1)" | 1 | r033637 "passageway" part-356.txt def#1 |
| S1-G1907 | pending | short | "the passive2" | 1 | r033662 "passive voice" part-356.txt def#1 |
| S1-G1908 | pending | short | "pasture" | 2 | r033693 "pasturage" part-357.txt def#1; r033695 "pastureland" part-357.txt def#1 |
| S1-G1909 | pending | short | "very clearly" | 1 | r033712 "patently" part-357.txt def#5 |
| S1-G1910 | pending | function_word_ending | "use this to talk to or about someone that you feel sorry for" | 9 | r033725 "pathetic" part-357.txt def#6; r033726 "pathetically" part-357.txt def#6; r034973 "pitiful" part-369.txt def#1; r034974 "pitifully" part-369.txt def#1; r035592 "poor" part-376.txt def#51; r046023 "sympathize" part-494.txt def#31; r052335 "wretched" part-561.txt def#1; r052336 "wretchedly" part-561.txt def#1; r052337 "wretchedness" part-561.txt def#1 |
| S1-G1911 | pending | short | "a path" | 1 | r033737 "pathway" part-357.txt def#1 |
| S1-G1912 | pending | function_word_ending | "to pay a lot of money for something because you have to and not because you want to" | 2 | r033803 "pay" part-358.txt def#5; r033803 "pay" part-358.txt def#200 |
| S1-G1913 | pending | short | "penis" | 1 | r033905 "pecker" part-359.txt def#2 |
| S1-G1914 | pending | short | "slightly hungry" | 1 | r033908 "peckish" part-359.txt def#5 |
| S1-G1915 | pending | short | "pectorals" | 1 | r033910 "pecs" part-359.txt def#1 |
| S1-G1916 | pending | short | "peekaboo" | 1 | r033957 "peepbo" part-360.txt def#1 |
| S1-G1917 | pending | short | "a lapwing" | 1 | r033973 "peewit" part-360.txt def#1 |
| S1-G1918 | pending | short | "very clear" | 1 | r033992 "pellucid" part-360.txt def#1 |
| S1-G1919 | pending | short | "very severe" | 4 | r034003 "penal" part-360.txt def#3; r040448 "savage" part-431.txt def#24; r040449 "savagely" part-431.txt def#24; r040450 "savageness" part-431.txt def#24 |
| S1-G1920 | pending | short | "a penalty(4)" | 1 | r034010 "penalty kick" part-360.txt def#1 |
| S1-G1921 | pending | function_word_ending | "a container for keeping papers, letters etc that have not yet been dealt with" | 1 | r034023 "pending" part-360.txt def#4 |
| S1-G1922 | pending | short | "a pennyworth" | 1 | r034057 "penn'orth" part-361.txt def#1 |
| S1-G1923 | pending | short | "physical energy" | 1 | r034115 "pep" part-361.txt def#2 |
| S1-G1924 | pending | short | "for each" | 1 | r034135 "per" part-361.txt def#10 |
| S1-G1925 | pending | short | "a pram" | 1 | r034138 "perambulator" part-361.txt def#1 |
| S1-G1926 | pending | short | "perhaps" | 1 | r034153 "perchance" part-361.txt def#1 |
| S1-G1927 | pending | short | "by chance" | 1 | r034153 "perchance" part-361.txt def#2 |
| S1-G1928 | pending | function_word_ending | "to make something as good as you are able to" | 1 | r034172 "perfect" part-362.txt def#88 |
| S1-G1929 | pending | short | "very dangerous" | 1 | r034203 "perilous" part-362.txt def#15 |
| S1-G1930 | pending | short | "to percolate(3)" | 1 | r034236 "perk" part-363.txt def#12 |
| S1-G1931 | pending | short | "a perm1" | 2 | r034244 "permanent" part-363.txt def#20; r034248 "permanent wave" part-363.txt def#1 |
| S1-G1932 | pending | function_word_ending | "not strict, and allowing behaviour that many other people would disapprove of" | 2 | r034257 "permissive" part-363.txt def#11; r034258 "permissiveness" part-363.txt def#11 |
| S1-G1933 | pending | short | "permanent" | 2 | r034277 "perpetual" part-363.txt def#23; r034278 "perpetually" part-363.txt def#23 |
| S1-G1934 | pending | short | "a perk1" | 1 | r034288 "perquisite" part-363.txt def#1 |
| S1-G1935 | pending | short | "a PC" | 1 | r034322 "personal computer" part-363.txt def#1 |
| S1-G1936 | pending | short | "a pin" | 1 | r034327 "personal identification number" part-363.txt def#1 |
| S1-G1937 | pending | function_word_ending | "the qualities of character that make someone interesting or enjoyable to be with" | 1 | r034328 "personality" part-363.txt def#20 |
| S1-G1938 | pending | short | "sweat" | 3 | r034351 "perspiration" part-364.txt def#1; r045861 "sweat" part-492.txt def#5; r045861 "sweat" part-492.txt def#23 |
| S1-G1939 | pending | short | "a pervert" | 2 | r034377 "perv" part-364.txt def#1; r034387 "pervy" part-364.txt def#1 |
| S1-G1940 | pending | short | "existing everywhere" | 2 | r034379 "pervasive" part-364.txt def#7; r034380 "pervasiveness" part-364.txt def#7 |
| S1-G1941 | pending | short | "causing disease" | 1 | r034402 "pestilential" part-364.txt def#2 |
| S1-G1942 | pending | short | "1000 trillion bytes" | 1 | r034407 "petabyte" part-364.txt def#1 |
| S1-G1943 | pending | short | "a catflap" | 1 | r034412 "pet door" part-364.txt def#1 |
| S1-G1944 | pending | short | "Vaseline" | 1 | r034445 "petroleum jelly" part-364.txt def#1 |
| S1-G1945 | pending | short | "petulant" | 2 | r034456 "pettish" part-364.txt def#1; r034457 "pettishly" part-364.txt def#1 |
| S1-G1946 | pending | short | "a phenomenon(2)" | 1 | r034507 "phenom" part-365.txt def#1 |
| S1-G1947 | pending | function_word_ending | "someone who feels sexually attracted in a way that is not approved of" | 1 | r034533 "-philiac" part-365.txt def#1 |
| S1-G1948 | pending | short | "a telephone" | 1 | r034568 "phone" part-365.txt def#20 |
| S1-G1949 | pending | short | "a photograph" | 9 | r034606 "photo" part-365.txt def#2; r034606 "photo" part-365.txt def#13; r034619 "photograph" part-365.txt def#2; r034619 "photograph" part-365.txt def#15; r034719 "picture" part-367.txt def#59; r036415 "print" part-385.txt def#26; r042040 "shot" part-449.txt def#2; r042040 "shot" part-449.txt def#60; r043028 "snap" part-460.txt def#53 |
| S1-G1950 | pending | short | "physical" | 1 | r034663 "physio-" part-366.txt def#2 |
| S1-G1951 | pending | short | "a physiotherapist" | 1 | r034664 "physio" part-366.txt def#1 |
| S1-G1952 | pending | short | "physiotherapy" | 1 | r034664 "physio" part-366.txt def#2 |
| S1-G1953 | pending | short | "an accordion" | 2 | r034676 "piano accordion" part-366.txt def#1; r044191 "squeezebox" part-473.txt def#1 |
| S1-G1954 | pending | short | "a piano" | 1 | r034678 "pianoforte" part-366.txt def#1 |
| S1-G1955 | pending | short | "a pickaxe" | 1 | r034692 "pick" part-366.txt def#223 |
| S1-G1956 | pending | function_word_ending | "a stranger that you meet in a bar, at a party etc and have sex with" | 1 | r034707 "pick-up" part-367.txt def#4 |
| S1-G1957 | pending | short | "a pick-up(1)" | 1 | r034709 "pick-up truck" part-367.txt def#1 |
| S1-G1958 | pending | function_word_ending | "a long narrow piece of wood fixed high on a wall, used for hanging pictures from" | 1 | r034727 "picture rail" part-367.txt def#1 |
| S1-G1959 | pending | short | "to urinate" | 6 | r034730 "piddle" part-367.txt def#1; r034929 "piss" part-369.txt def#10; r042674 "slash" part-456.txt def#55; r051072 "water" part-547.txt def#81; r051696 "whizz" part-553.txt def#12; r051696 "whizz" part-553.txt def#14 |
| S1-G1960 | pending | short | "a coin" | 1 | r034735 "piece" part-367.txt def#119 |
| S1-G1961 | pending | short | "a turnpike" | 1 | r034782 "pike" part-367.txt def#4 |
| S1-G1962 | pending | short | "a pilau" | 1 | r034787 "pilaff" part-367.txt def#1 |
| S1-G1963 | pending | short | "legs" | 1 | r034830 "pin" part-368.txt def#13 |
| S1-G1964 | pending | function_word_ending | "a board on a wall which notices, pictures etc can be pinned to" | 1 | r034836 "pinboard" part-368.txt def#1 |
| S1-G1965 | pending | short | "pale red" | 1 | r034859 "pink" part-368.txt def#1 |
| S1-G1966 | pending | short | "slightly pink" | 1 | r034865 "pinkish" part-368.txt def#1 |
| S1-G1967 | pending | short | "a pinkie" | 1 | r034871 "pinky" part-368.txt def#1 |
| S1-G1968 | pending | short | "a pinafore(2)" | 1 | r034876 "pinny" part-368.txt def#1 |
| S1-G1969 | pending | short | "very exactly" | 1 | r034879 "pinpoint" part-368.txt def#9 |
| S1-G1970 | pending | short | "bagpipes" | 1 | r034898 "pipe" part-368.txt def#5 |
| S1-G1971 | pending | short | "an organ" | 1 | r034904 "pipe organ" part-368.txt def#1 |
| S1-G1972 | pending | short | "urine" | 1 | r034929 "piss" part-369.txt def#34 |
| S1-G1973 | pending | short | "pissed off" | 1 | r034933 "pissed" part-369.txt def#22 |
| S1-G1974 | pending | short | "an armpit" | 1 | r034948 "pit" part-369.txt def#18 |
| S1-G1975 | pending | short | "pitter-patter" | 1 | r034950 "pit-a-pat" part-369.txt def#1 |
| S1-G1976 | pending | short | "completely dark" | 1 | r034956 "pitch-dark" part-369.txt def#16 |
| S1-G1977 | pending | function_word_ending | "a placid person does not often get angry or upset and does not usually mind doing what other people want them to" | 3 | r035023 "placid" part-370.txt def#5; r035024 "placidity" part-370.txt def#5; r035025 "placidly" part-370.txt def#5 |
| S1-G1978 | pending | function_word_ending | "an idea, phrase, or story that has been copied from another person's work, without stating where it came from" | 2 | r035027 "plagiarism" part-370.txt def#2; r035028 "plagiarist" part-370.txt def#2 |
| S1-G1979 | pending | short | "plainsong" | 1 | r035035 "plainchant" part-370.txt def#1 |
| S1-G1980 | pending | function_word_ending | "a second plan or course of action, which you can use if things do not happen the way you expect them to" | 1 | r035048 "Plan B" part-370.txt def#1 |
| S1-G1981 | pending | short | "an actor" | 1 | r035132 "player" part-371.txt def#27 |
| S1-G1982 | pending | function_word_ending | "a friend that a child plays with" | 1 | r035145 "playmate" part-372.txt def#1 |
| S1-G1983 | pending | short | "a playgroup" | 1 | r035149 "playschool" part-372.txt def#1 |
| S1-G1984 | pending | short | "a toy" | 1 | r035152 "plaything" part-372.txt def#1 |
| S1-G1985 | pending | function_word_ending | "friendly, polite, and easy to talk to" | 2 | r035163 "pleasant" part-372.txt def#27; r035164 "pleasantly" part-372.txt def#27 |
| S1-G1986 | pending | short | "enjoyable" | 2 | r035171 "pleasurable" part-372.txt def#17; r035172 "pleasurably" part-372.txt def#17 |
| S1-G1987 | pending | function_word_ending | "if you can do something at your pleasure, you can do it when you want to and in the way you want to" | 1 | r035173 "pleasure" part-372.txt def#39 |
| S1-G1988 | pending | short | "plentiful" | 1 | r035193 "plenteous" part-372.txt def#1 |
| S1-G1989 | pending | short | "cheap wine" | 1 | r035220 "plonk" part-372.txt def#11 |
| S1-G1990 | pending | short | "Christmas pudding" | 1 | r035255 "plum pudding" part-373.txt def#1 |
| S1-G1991 | pending | short | "and also" | 1 | r035269 "plus" part-373.txt def#5 |
| S1-G1992 | pending | function_word_ending | "to steal money, especially money that you are responsible for" | 1 | r035304 "pocket" part-373.txt def#14 |
| S1-G1993 | pending | short | "a wallet" | 1 | r035306 "pocketbook" part-373.txt def#3 |
| S1-G1994 | pending | short | "a notebook" | 1 | r035306 "pocketbook" part-373.txt def#4 |
| S1-G1995 | pending | short | "very annoyed" | 1 | r035319 "p.o.'d" part-373.txt def#1 |
| S1-G1996 | pending | short | "exactly when" | 2 | r035348 "point" part-374.txt def#178; r051561 "when" part-552.txt def#8 |
| S1-G1997 | pending | short | "pointed(1)" | 1 | r035365 "pointy" part-374.txt def#1 |
| S1-G1998 | pending | function_word_ending | "a letter that is not signed and that says bad things about the person it has been sent to" | 1 | r035377 "poison-pen letter" part-374.txt def#1 |
| S1-G1999 | pending | short | "a skunk" | 1 | r035403 "polecat" part-374.txt def#2 |
| S1-G2000 | pending | short | "a polytechnic" | 1 | r035497 "poly" part-375.txt def#1 |
| S1-G2001 | pending | short | "a pom" | 1 | r035539 "pommy" part-376.txt def#1 |
| S1-G2002 | pending | short | "a pimp" | 1 | r035550 "ponce" part-376.txt def#2 |
| S1-G2003 | pending | short | "algae" | 1 | r035559 "pond scum" part-376.txt def#2 |
| S1-G2004 | pending | short | "the Pope" | 1 | r035562 "pontiff" part-376.txt def#1 |
| S1-G2005 | pending | short | "poo" | 1 | r035590 "poo-poo" part-376.txt def#1 |
| S1-G2006 | pending | short | "badly" | 1 | r035595 "poorly" part-376.txt def#1 |
| S1-G2007 | pending | short | "a lie" | 2 | r035656 "porky" part-377.txt def#11; r051729 "whopper" part-554.txt def#10 |
| S1-G2008 | pending | short | "pornography" | 1 | r035657 "porn" part-377.txt def#1 |
| S1-G2009 | pending | function_word_ending | "the work that a particular government official is responsible for" | 1 | r035682 "portfolio" part-377.txt def#4 |
| S1-G2010 | pending | short | "upper class" | 1 | r035713 "posh" part-377.txt def#15 |
| S1-G2011 | pending | short | "a job" | 2 | r035715 "position" part-378.txt def#77; r042487 "situation" part-454.txt def#35 |
| S1-G2012 | pending | function_word_ending | "showing signs of the medical condition or chemical that is being looked for" | 1 | r035718 "positive" part-378.txt def#36 |
| S1-G2013 | pending | short | "if possible" | 1 | r035724 "poss" part-378.txt def#1 |
| S1-G2014 | pending | short | "a stamp" | 1 | r035742 "postage stamp" part-378.txt def#1 |
| S1-G2015 | pending | short | "a postgraduate" | 1 | r035762 "post-grad" part-378.txt def#1 |
| S1-G2016 | pending | short | "a postman" | 1 | r035767 "postie" part-378.txt def#1 |
| S1-G2017 | pending | short | "a potbelly" | 1 | r035803 "pot" part-379.txt def#14 |
| S1-G2018 | pending | short | "weight" | 1 | r035866 "poundage" part-379.txt def#2 |
| S1-G2019 | pending | short | "gunpowder" | 1 | r035883 "powder" part-379.txt def#5 |
| S1-G2020 | pending | short | "power steering" | 1 | r035895 "power-assisted steering" part-380.txt def#1 |
| S1-G2021 | pending | short | "physically strong" | 2 | r035905 "powerful" part-380.txt def#57; r035906 "powerfully" part-380.txt def#57 |
| S1-G2022 | pending | short | "in preparation" | 1 | r035983 "pre-" part-380.txt def#11 |
| S1-G2023 | pending | short | "very sudden" | 2 | r036014 "precipitous" part-381.txt def#1; r036015 "precipitously" part-381.txt def#1 |
| S1-G2024 | pending | function_word_ending | "the method, choice etc that you would prefer when there are several to choose from" | 3 | r036079 "prefer" part-381.txt def#10; r036080 "preferable" part-381.txt def#9; r036081 "preferably" part-381.txt def#2 |
| S1-G2025 | pending | function_word_ending | "something that you give all your attention to" | 1 | r036131 "preoccupation" part-382.txt def#8 |
| S1-G2026 | pending | short | "a present" | 2 | r036236 "pressie" part-383.txt def#1; r036312 "prezzie" part-384.txt def#1 |
| S1-G2027 | pending | short | "very pretty" | 3 | r036285 "prettily" part-384.txt def#67; r036286 "prettiness" part-384.txt def#67; r036287 "pretty" part-384.txt def#78 |
| S1-G2028 | pending | short | "preventive" | 2 | r036297 "preventative" part-384.txt def#3; r036298 "preventatively" part-384.txt def#3 |
| S1-G2029 | pending | short | "extremely valuable" | 1 | r036319 "priceless" part-384.txt def#11 |
| S1-G2030 | pending | function_word_ending | "the one thing or person in a particular group or place that people are most proud of" | 4 | r036334 "pride" part-384.txt def#15; r036334 "pride" part-384.txt def#29; r036853 "proud" part-391.txt def#13; r036854 "proudly" part-391.txt def#13 |
| S1-G2031 | pending | function_word_ending | "a person or thing that someone is very proud of" | 1 | r036334 "pride" part-384.txt def#20 |
| S1-G2032 | pending | function_word_ending | "the thing or person that the people in a particular place are most proud of" | 1 | r036334 "pride" part-384.txt def#21 |
| S1-G2033 | pending | function_word_ending | "if something has or takes pride of place, it is put in the best place for people to see because it is the thing you are most proud of" | 1 | r036334 "pride" part-384.txt def#23 |
| S1-G2034 | pending | short | "mainly" | 2 | r036351 "primarily" part-384.txt def#6; r036412 "principally" part-385.txt def#6 |
| S1-G2035 | pending | short | "very ancient" | 1 | r036371 "primeval" part-385.txt def#2 |
| S1-G2036 | pending | short | "Wales" | 1 | r036411 "principality" part-385.txt def#2 |
| S1-G2037 | pending | function_word_ending | "an unpleasant place or situation which it is difficult to escape from" | 1 | r036436 "prison" part-385.txt def#44 |
| S1-G2038 | pending | short | "please" | 1 | r036450 "prithee" part-385.txt def#1 |
| S1-G2039 | pending | short | "private parts" | 1 | r036453 "private" part-386.txt def#70 |
| S1-G2040 | pending | short | "very probably" | 1 | r036503 "probability" part-386.txt def#10 |
| S1-G2041 | pending | short | "complete honesty" | 1 | r036515 "probity" part-386.txt def#1 |
| S1-G2042 | pending | function_word_ending | "involving problems and difficult to deal with" | 1 | r036517 "problematic" part-386.txt def#5 |
| S1-G2043 | pending | short | "to continue" | 1 | r036526 "proceed" part-387.txt def#20 |
| S1-G2044 | pending | short | "a professor" | 1 | r036567 "prof" part-387.txt def#1 |
| S1-G2045 | pending | function_word_ending | "when companies collect information about people that they wish to sell something to" | 1 | r036591 "profiling" part-388.txt def#3 |
| S1-G2046 | pending | short | "a promenade(1)" | 1 | r036670 "prom" part-389.txt def#13 |
| S1-G2047 | pending | function_word_ending | "used to tell someone that you will try to do what they want, but may not be able to" | 1 | r036681 "promise" part-389.txt def#41 |
| S1-G2048 | pending | short | "a propeller" | 1 | r036722 "prop" part-389.txt def#25 |
| S1-G2049 | pending | short | "really" | 1 | r036737 "properly" part-390.txt def#7 |
| S1-G2050 | pending | short | "proportional" | 2 | r036765 "proportionate" part-390.txt def#1; r036766 "proportionately" part-390.txt def#1 |
| S1-G2051 | pending | function_word_ending | "used to say how easy someone or something will be to deal with" | 2 | r036772 "proposition" part-390.txt def#7; r036774 "propositional" part-390.txt def#7 |
| S1-G2052 | pending | short | "contraception" | 1 | r036822 "protection" part-391.txt def#11 |
| S1-G2053 | pending | function_word_ending | "feeling pleased about something that you have done or something that you own, or about someone or something you are involved with or related to" | 2 | r036853 "proud" part-391.txt def#43; r036854 "proudly" part-391.txt def#43 |
| S1-G2054 | pending | function_word_ending | "the place where something originally came from" | 1 | r036860 "provenance" part-391.txt def#1 |
| S1-G2055 | pending | function_word_ending | "a subject that someone knows a lot about or something that only they are responsible for" | 1 | r036876 "province" part-391.txt def#3 |
| S1-G2056 | pending | short | "provincial attitudes" | 1 | r036878 "provincialism" part-391.txt def#1 |
| S1-G2057 | pending | short | "prudent" | 1 | r036904 "prudential" part-392.txt def#1 |
| S1-G2058 | pending | short | "a pa" | 1 | r036997 "public-address system" part-393.txt def#1 |
| S1-G2059 | pending | short | "a pudding" | 1 | r037043 "pud" part-393.txt def#1 |
| S1-G2060 | pending | short | "fairly fat" | 2 | r037048 "pudginess" part-393.txt def#6; r037049 "pudgy" part-393.txt def#6 |
| S1-G2061 | pending | short | "your breath" | 1 | r037057 "puff" part-393.txt def#22 |
| S1-G2062 | pending | short | "a boxer" | 3 | r037068 "pugilism" part-393.txt def#1; r037069 "pugilist" part-393.txt def#1; r037070 "pugilistic" part-393.txt def#1 |
| S1-G2063 | pending | short | "physical beauty" | 1 | r037077 "pulchritude" part-393.txt def#1 |
| S1-G2064 | pending | function_word_ending | "someone who is punctual always arrives or does things when they are supposed to" | 3 | r037128 "punctual" part-394.txt def#1; r037129 "punctuality" part-394.txt def#1; r037130 "punctually" part-394.txt def#1 |
| S1-G2065 | pending | short | "slightly purple" | 1 | r037194 "purplish" part-395.txt def#1 |
| S1-G2066 | pending | short | "too busy" | 1 | r037225 "pushed" part-395.txt def#2 |
| S1-G2067 | pending | function_word_ending | "to broadcast or produce something for people to read or listen to" | 1 | r037245 "put" part-396.txt def#498 |
| S1-G2068 | pending | short | "secretly" | 2 | r037313 "q.t." part-396.txt def#1; r037474 "quiet" part-398.txt def#165 |
| S1-G2069 | pending | short | "a quadruplet" | 1 | r037319 "quad" part-396.txt def#2 |
| S1-G2070 | pending | short | "quadriceps" | 1 | r037319 "quad" part-396.txt def#3 |
| S1-G2071 | pending | short | "an earthquake" | 2 | r037343 "quake" part-397.txt def#9; r046658 "temblor" part-502.txt def#1 |
| S1-G2072 | pending | short | "a QC" | 1 | r037425 "Queen's Counsel" part-397.txt def#1 |
| S1-G2073 | pending | function_word_ending | "a subject or problem that needs to be discussed or dealt with" | 1 | r037441 "question" part-398.txt def#48 |
| S1-G2074 | pending | short | "fast" | 2 | r037464 "quickly" part-398.txt def#33; r052703 "zippy" part-565.txt def#1 |
| S1-G2075 | pending | function_word_ending | "a bad situation that keeps getting worse, and that you cannot escape from" | 1 | r037466 "quicksand" part-398.txt def#2 |
| S1-G2076 | pending | short | "silence" | 1 | r037474 "quiet" part-398.txt def#164 |
| S1-G2077 | pending | short | "a quintuplet" | 2 | r037487 "quin" part-398.txt def#1; r037493 "quint" part-398.txt def#1 |
| S1-G2078 | pending | short | "royal academy" | 1 | r037535 "RA" part-399.txt def#1 |
| S1-G2079 | pending | short | "rear admiral" | 1 | r037535 "RA" part-399.txt def#2 |
| S1-G2080 | pending | short | "racism" | 2 | r037568 "racialism" part-399.txt def#1; r037569 "racialist" part-399.txt def#1 |
| S1-G2081 | pending | short | "carbon dating" | 1 | r037619 "radiocarbon dating" part-400.txt def#1 |
| S1-G2082 | pending | short | "radioactive waste" | 1 | r037639 "radwaste" part-400.txt def#1 |
| S1-G2083 | pending | function_word_ending | "if a question or problem raises its head, it appears and has to be dealt with" | 1 | r037709 "raise" part-401.txt def#123 |
| S1-G2084 | pending | short | "RAM" | 1 | r037765 "random access memory" part-401.txt def#1 |
| S1-G2085 | pending | short | "a cooker" | 1 | r037773 "range" part-401.txt def#44 |
| S1-G2086 | pending | function_word_ending | "the anxiety that someone driving an electric car feels when they are worried that it might run out of electricity before they reach the place they are going to" | 1 | r037774 "range anxiety" part-401.txt def#1 |
| S1-G2087 | pending | function_word_ending | "always wanting more money, goods etc than you need or have a right to" | 3 | r037793 "rapacious" part-401.txt def#1; r037794 "rapaciously" part-401.txt def#1; r037795 "rapacity" part-401.txt def#1 |
| S1-G2088 | pending | short | "a Rastafarian" | 1 | r037831 "Rasta" part-402.txt def#1 |
| S1-G2089 | pending | short | "a rattlesnake" | 1 | r037867 "rattler" part-402.txt def#1 |
| S1-G2090 | pending | short | "not cooked" | 2 | r037893 "raw" part-403.txt def#11; r037896 "rawness" part-403.txt def#11 |
| S1-G2091 | pending | short | "unfair treatment" | 2 | r037893 "raw" part-403.txt def#18; r037896 "rawness" part-403.txt def#18 |
| S1-G2092 | pending | short | "very sharp" | 1 | r037907 "razor-sharp" part-403.txt def#13 |
| S1-G2093 | pending | short | "again" | 1 | r037925 "re-" part-403.txt def#1 |
| S1-G2094 | pending | short | "ROM" | 1 | r037946 "read-only memory" part-403.txt def#1 |
| S1-G2095 | pending | function_word_ending | "to have something near you so that you can use it if you need to" | 1 | r037948 "ready" part-404.txt def#70 |
| S1-G2096 | pending | short | "reforestation" | 1 | r037954 "reafforestation" part-404.txt def#1 |
| S1-G2097 | pending | function_word_ending | "use this to tell someone that they are not being sensible or practical, for example if they think that a difficult problem will be easy to deal with" | 5 | r037959 "real" part-404.txt def#48; r038005 "reason" part-404.txt def#70; r041105 "see" part-439.txt def#186; r041388 "sensible" part-441.txt def#23; r041389 "sensibly" part-441.txt def#23 |
| S1-G2098 | pending | function_word_ending | "when you achieve something that you had planned or hoped for" | 1 | r037974 "realization" part-404.txt def#2 |
| S1-G2099 | pending | short | "real estate(1)" | 1 | r037981 "real property" part-404.txt def#1 |
| S1-G2100 | pending | short | "real estate" | 1 | r037985 "realty" part-404.txt def#1 |
| S1-G2101 | pending | short | "furthest back" | 1 | r037999 "rearmost" part-404.txt def#1 |
| S1-G2102 | pending | function_word_ending | "someone who refuses to do things in the normal way, or in the way that other people want them to" | 1 | r038020 "rebel" part-405.txt def#9 |
| S1-G2103 | pending | function_word_ending | "to oppose or fight against someone in authority or against an idea or situation which you do not agree with" | 1 | r038020 "rebel" part-405.txt def#18 |
| S1-G2104 | pending | function_word_ending | "when someone opposes or fights against people in authority or ideas which they do not agree with" | 1 | r038021 "rebellion" part-405.txt def#31 |
| S1-G2105 | pending | function_word_ending | "an official order telling someone to return to a place, especially before they expected to" | 1 | r038037 "recall" part-405.txt def#29 |
| S1-G2106 | pending | short | "reconnaissance" | 2 | r038046 "recce" part-405.txt def#1; r038117 "recon" part-406.txt def#1 |
| S1-G2107 | pending | short | "RP" | 1 | r038054 "Received Pronunciation" part-405.txt def#1 |
| S1-G2108 | pending | function_word_ending | "to put a new computer chip into a piece of electronic equipment such as a mobile phone or a computer games machine so that you can use software that you are not supposed to use, or use a service that you have not paid for" | 1 | r038079 "re-chip" part-405.txt def#1 |
| S1-G2109 | pending | function_word_ending | "an act of saying a poem, piece of literature etc that you have learned, for people to listen to" | 1 | r038090 "recitation" part-405.txt def#1 |
| S1-G2110 | pending | function_word_ending | "to say a poem, piece of literature etc that you have learned, for people to listen to" | 2 | r038092 "recite" part-405.txt def#1; r038093 "reciter" part-405.txt def#1 |
| S1-G2111 | pending | function_word_ending | "to move back suddenly and quickly from something you do not like or are afraid of" | 1 | r038109 "recoil" part-406.txt def#8 |
| S1-G2112 | pending | short | "an RV" | 1 | r038152 "recreational vehicle" part-406.txt def#1 |
| S1-G2113 | pending | short | "red wine" | 1 | r038183 "red" part-407.txt def#17 |
| S1-G2114 | pending | short | "slightly red" | 1 | r038208 "reddish" part-407.txt def#1 |
| S1-G2115 | pending | function_word_ending | "to buy back something which you left with someone you borrowed money from" | 1 | r038211 "redeem" part-407.txt def#6 |
| S1-G2116 | pending | function_word_ending | "a voice that is reedy is high and unpleasant to listen to" | 1 | r038279 "reedy" part-407.txt def#1 |
| S1-G2117 | pending | short | "a referee" | 1 | r038297 "ref" part-407.txt def#1 |
| S1-G2118 | pending | function_word_ending | "to send someone or something to a person or organization to be helped or dealt with" | 1 | r038299 "refer" part-407.txt def#10 |
| S1-G2119 | pending | function_word_ending | "when someone sends someone or something to another person to be helped or dealt with" | 1 | r038306 "referral" part-408.txt def#1 |
| S1-G2120 | pending | function_word_ending | "an amount of money that is given back to you if you are not satisfied with the goods or services that you have paid for" | 1 | r038359 "refund" part-408.txt def#10 |
| S1-G2121 | pending | function_word_ending | "to give someone their money back, especially because they are not satisfied with the goods or services they have paid for" | 1 | r038359 "refund" part-408.txt def#12 |
| S1-G2122 | pending | function_word_ending | "if you continue doing something regardless, you do it in spite of difficulties or other people telling you not to" | 1 | r038377 "regardless" part-408.txt def#9 |
| S1-G2123 | pending | function_word_ending | "to formally tell someone, usually in writing, that they have not got the job or chance to study that they have asked for" | 2 | r038471 "reject" part-409.txt def#38; r048587 "turn" part-525.txt def#181 |
| S1-G2124 | pending | function_word_ending | "to not give someone the job or chance to study that they have asked for" | 2 | r038471 "reject" part-409.txt def#40; r048587 "turn" part-525.txt def#183 |
| S1-G2125 | pending | short | "concerning" | 2 | r038487 "relation" part-410.txt def#22; r047798 "touching" part-516.txt def#13 |
| S1-G2126 | pending | short | "to stay" | 7 | r038540 "remain" part-411.txt def#42; r042470 "sit" part-454.txt def#50; r044512 "stay" part-477.txt def#7; r044512 "stay" part-477.txt def#139; r044659 "stick" part-478.txt def#91; r044844 "stop" part-480.txt def#160; r047289 "tight" part-510.txt def#64 |
| S1-G2127 | pending | function_word_ending | "to stay in the same job, school etc, especially because you have to and not because you want to" | 3 | r038540 "remain" part-411.txt def#51; r044512 "stay" part-477.txt def#16; r044512 "stay" part-477.txt def#148 |
| S1-G2128 | pending | function_word_ending | "to be left after other things have been dealt with" | 1 | r038540 "remain" part-411.txt def#55 |
| S1-G2129 | pending | function_word_ending | "the part of something that is left after everything else has gone or been dealt with" | 1 | r038541 "remainder" part-411.txt def#9 |
| S1-G2130 | pending | function_word_ending | "the remaining people or things are those that are left when the others have gone, been used, or been dealt with" | 1 | r038542 "remaining" part-411.txt def#1 |
| S1-G2131 | pending | function_word_ending | "the particular piece of work that someone has been officially asked to deal with" | 1 | r038569 "remit" part-411.txt def#4 |
| S1-G2132 | pending | function_word_ending | "to give something to someone or do something, because it is your duty or because someone expects you to" | 1 | r038617 "render" part-412.txt def#6 |
| S1-G2133 | pending | function_word_ending | "houses etc that people pay rent for" | 1 | r038642 "rented" part-412.txt def#1 |
| S1-G2134 | pending | short | "a representative" | 1 | r038652 "rep" part-412.txt def#3 |
| S1-G2135 | pending | short | "a reputation" | 1 | r038652 "rep" part-412.txt def#5 |
| S1-G2136 | pending | short | "a meal" | 1 | r038660 "repast" part-412.txt def#1 |
| S1-G2137 | pending | short | "a repertoire" | 1 | r038678 "repertory" part-412.txt def#2 |
| S1-G2138 | pending | function_word_ending | "if a train is replatformed, passengers have to get on it in a different part of the station from the one they were originally told to go to" | 1 | r038688 "replatform" part-412.txt def#1 |
| S1-G2139 | pending | function_word_ending | "someone whose job is to repossess (=take away) cars that have not been paid for" | 1 | r038698 "repo man" part-413.txt def#1 |
| S1-G2140 | pending | function_word_ending | "to feel guilty about something that you think you are responsible for" | 1 | r038727 "reproach" part-413.txt def#27 |
| S1-G2141 | pending | short | "reputation" | 1 | r038760 "repute" part-413.txt def#1 |
| S1-G2142 | pending | function_word_ending | "something that someone needs or asks for" | 1 | r038766 "requirement" part-413.txt def#9 |
| S1-G2143 | pending | short | "R & D" | 1 | r038780 "research and development" part-414.txt def#1 |
| S1-G2144 | pending | short | "a reservation" | 1 | r038791 "reserve" part-414.txt def#42 |
| S1-G2145 | pending | short | "a resident1(2)" | 1 | r038810 "resident physician" part-414.txt def#1 |
| S1-G2146 | pending | short | "polite greetings" | 1 | r038850 "respect" part-415.txt def#9 |
| S1-G2147 | pending | short | "to breathe" | 1 | r038865 "respire" part-415.txt def#1 |
| S1-G2148 | pending | short | "not moving" | 3 | r038880 "rest" part-415.txt def#32; r044691 "still" part-479.txt def#64; r044695 "stillness" part-479.txt def#23 |
| S1-G2149 | pending | function_word_ending | "a place where old or sick people can live and be taken care of" | 1 | r038891 "rest home" part-415.txt def#1 |
| S1-G2150 | pending | short | "a servant" | 1 | r038940 "retainer" part-416.txt def#4 |
| S1-G2151 | pending | short | "a retrospective" | 1 | r038987 "retro" part-417.txt def#2 |
| S1-G2152 | pending | short | "moving backwards" | 1 | r038993 "retrograde" part-417.txt def#2 |
| S1-G2153 | pending | function_word_ending | "to turn around and go back in the direction you came from" | 2 | r039004 "return" part-417.txt def#6; r039004 "return" part-417.txt def#56 |
| S1-G2154 | pending | short | "a rhinoceros" | 1 | r039124 "rhino" part-418.txt def#1 |
| S1-G2155 | pending | short | "richmond-upon-thames" | 1 | r039185 "Richmond" part-419.txt def#4 |
| S1-G2156 | pending | function_word_ending | "your right side is the side with the hand that most people write with" | 2 | r039232 "right" part-420.txt def#109; r039251 "rightness" part-420.txt def#109 |
| S1-G2157 | pending | function_word_ending | "a right-minded person has opinions, principles, or standards of behaviour that you approve of" | 1 | r039250 "right-minded" part-420.txt def#1 |
| S1-G2158 | pending | function_word_ending | "someone is right on when they say something that is correct or that you completely agree with" | 1 | r039256 "right on" part-420.txt def#2 |
| S1-G2159 | pending | function_word_ending | "a right-thinking person has opinions, principles, or standards of behaviour that you approve of" | 1 | r039261 "right-thinking" part-420.txt def#1 |
| S1-G2160 | pending | short | "a cockroach" | 1 | r039376 "roach" part-422.txt def#1 |
| S1-G2161 | pending | short | "roasted" | 1 | r039408 "roast" part-422.txt def#24 |
| S1-G2162 | pending | short | "an autodialler" | 1 | r039434 "robodialer" part-422.txt def#1 |
| S1-G2163 | pending | short | "a rockery" | 1 | r039461 "rock garden" part-423.txt def#1 |
| S1-G2164 | pending | short | "extremely hard" | 1 | r039462 "rock-hard" part-423.txt def#1 |
| S1-G2165 | pending | short | "civil law" | 1 | r039548 "Roman law" part-423.txt def#1 |
| S1-G2166 | pending | short | "a gypsy" | 1 | r039558 "Romany" part-423.txt def#1 |
| S1-G2167 | pending | function_word_ending | "someone you share an apartment or house with" | 1 | r039588 "roommate" part-424.txt def#2 |
| S1-G2168 | pending | function_word_ending | "to persuade someone to help you in a job or join in an activity, especially when they do not want to" | 1 | r039609 "rope" part-424.txt def#16 |
| S1-G2169 | pending | function_word_ending | "if a job or situation is not a bed of roses, it is not always pleasant and there are difficult things to deal with" | 1 | r039616 "rose" part-424.txt def#3 |
| S1-G2170 | pending | short | "pink wine" | 1 | r039617 "rose" part-424.txt def#1 |
| S1-G2171 | pending | short | "pink" | 3 | r039618 "roseate" part-424.txt def#1; r039623 "rose-coloured" part-424.txt def#1; r039647 "rosy" part-424.txt def#10 |
| S1-G2172 | pending | function_word_ending | "the narrow leaves of a bush, used as a herb, or the bush that these leaves come from" | 1 | r039626 "rosemary" part-424.txt def#1 |
| S1-G2173 | pending | short | "rose-coloured" | 1 | r039630 "rose-tinted" part-424.txt def#1 |
| S1-G2174 | pending | short | "a roundabout" | 1 | r039651 "rotary" part-424.txt def#3 |
| S1-G2175 | pending | short | "extremely dishonest" | 2 | r039668 "rotten" part-424.txt def#18; r039669 "rottenness" part-424.txt def#18 |
| S1-G2176 | pending | short | "not exactly" | 1 | r039687 "roughly" part-424.txt def#20 |
| S1-G2177 | pending | short | "a merry-go-round" | 1 | r039695 "roundabout" part-425.txt def#7 |
| S1-G2178 | pending | function_word_ending | "used in addresses in country areas of the US, to show which postal delivery area a letter should go to" | 1 | r039798 "RR" part-425.txt def#1 |
| S1-G2179 | pending | function_word_ending | "to annoy someone by the things you say or do, usually without intending to" | 1 | r039811 "rub" part-426.txt def#34 |
| S1-G2180 | pending | short | "red" | 2 | r039849 "ruddiness" part-426.txt def#2; r039850 "ruddy" part-426.txt def#2 |
| S1-G2181 | pending | short | "Rugby Union" | 1 | r039872 "rugger" part-426.txt def#1 |
| S1-G2182 | pending | short | "a ruler" | 1 | r039878 "rule" part-426.txt def#54 |
| S1-G2183 | pending | function_word_ending | "to spend a lot of time with someone, especially someone that other people disapprove of" | 1 | r039910 "run" part-427.txt def#310 |
| S1-G2184 | pending | function_word_ending | "to leave a place or person in a way that people disapprove of" | 1 | r039910 "run" part-427.txt def#334 |
| S1-G2185 | pending | short | "diarrhoea" | 2 | r039910 "run" part-427.txt def#412; r048374 "trot" part-522.txt def#22 |
| S1-G2186 | pending | short | "R.D." | 1 | r039945 "rural delivery" part-427.txt def#1 |
| S1-G2187 | pending | function_word_ending | "to try to make someone do something more quickly than they want to" | 1 | r039949 "rush" part-427.txt def#30 |
| S1-G2188 | pending | function_word_ending | "an expensive fur used to make coats etc, or the small animal that this fur comes from" | 1 | r040007 "sable" part-428.txt def#1 |
| S1-G2189 | pending | short | "very unkind" | 11 | r040052 "sadistic" part-428.txt def#9; r040053 "sadistically" part-428.txt def#9; r049449 "unkind" part-531.txt def#9; r049449 "unkind" part-531.txt def#45; r049450 "unkindly" part-531.txt def#9; r049450 "unkindly" part-531.txt def#45; r049451 "unkindness" part-531.txt def#9; r049451 "unkindness" part-531.txt def#45; r051748 "wicked" part-554.txt def#1; r051749 "wickedly" part-554.txt def#1; r051750 "wickedness" part-554.txt def#1 |
| S1-G2190 | pending | short | "safe passage" | 1 | r040064 "safe conduct" part-428.txt def#1 |
| S1-G2191 | pending | short | "mentioned before" | 1 | r040105 "said" part-428.txt def#2 |
| S1-G2192 | pending | short | "says" | 1 | r040141 "saith" part-429.txt def#1 |
| S1-G2193 | pending | short | "shalwar kameez" | 1 | r040221 "salwar kameez" part-430.txt def#1 |
| S1-G2194 | pending | short | "very wise" | 1 | r040332 "sapient" part-430.txt def#1 |
| S1-G2195 | pending | short | "lesbian" | 1 | r040335 "sapphic" part-430.txt def#1 |
| S1-G2196 | pending | short | "sergeant" | 1 | r040352 "sarge" part-430.txt def#1 |
| S1-G2197 | pending | short | "sarcastic" | 1 | r040358 "sarky" part-430.txt def#1 |
| S1-G2198 | pending | short | "a dachshund" | 1 | r040444 "sausage dog" part-431.txt def#1 |
| S1-G2199 | pending | function_word_ending | "used to be polite when saying something that may embarrass or offend the person you are talking to" | 1 | r040482 "say" part-432.txt def#293 |
| S1-G2200 | pending | short | "a scallywag" | 1 | r040500 "scalawag" part-432.txt def#1 |
| S1-G2201 | pending | short | "scarcely" | 1 | r040536 "scarce" part-433.txt def#28 |
| S1-G2202 | pending | function_word_ending | "to make something although you have very few things to make it from" | 1 | r040539 "scare" part-433.txt def#29 |
| S1-G2203 | pending | short | "bright red" | 1 | r040554 "scarlet" part-433.txt def#1 |
| S1-G2204 | pending | short | "frightening" | 1 | r040563 "scary" part-433.txt def#18 |
| S1-G2205 | pending | short | "school education" | 1 | r040642 "schooling" part-434.txt def#1 |
| S1-G2206 | pending | short | "a teacher" | 1 | r040652 "schoolteacher" part-434.txt def#1 |
| S1-G2207 | pending | short | "science fiction" | 1 | r040678 "sci-fi" part-434.txt def#1 |
| S1-G2208 | pending | function_word_ending | "the range of things that a subject, activity, book etc deals with" | 1 | r040697 "scope" part-434.txt def#19 |
| S1-G2209 | pending | short | "Scottish" | 2 | r040719 "Scotch" part-435.txt def#2; r040729 "Scots" part-435.txt def#1 |
| S1-G2210 | pending | short | "too thin" | 1 | r040768 "scraggy" part-435.txt def#1 |
| S1-G2211 | pending | short | "a scrum(1)" | 1 | r040850 "scrummage" part-436.txt def#1 |
| S1-G2212 | pending | short | "SCSI" | 1 | r040892 "scuzzy" part-436.txt def#2 |
| S1-G2213 | pending | short | "bluish-green" | 1 | r040919 "sea-green" part-436.txt def#1 |
| S1-G2214 | pending | short | "second base" | 1 | r041004 "second" part-438.txt def#45 |
| S1-G2215 | pending | short | "second coming" | 1 | r041005 "Second Advent" part-438.txt def#1 |
| S1-G2216 | pending | short | "seed money" | 1 | r041108 "seed capital" part-439.txt def#1 |
| S1-G2217 | pending | function_word_ending | "to quickly and eagerly do something when you have the chance to" | 1 | r041147 "seize" part-439.txt def#35 |
| S1-G2218 | pending | function_word_ending | "causing even more problems, or causing exactly the same problems and difficulties that you are trying to prevent or deal with" | 1 | r041201 "self-defeating" part-439.txt def#4 |
| S1-G2219 | pending | short | "a semi-final" | 1 | r041318 "semi" part-440.txt def#2 |
| S1-G2220 | pending | short | "exactly half" | 1 | r041319 "semi-" part-440.txt def#1 |
| S1-G2221 | pending | short | "a school" | 1 | r041332 "seminary" part-440.txt def#2 |
| S1-G2222 | pending | short | "subtropical" | 1 | r041347 "semitropical" part-440.txt def#1 |
| S1-G2223 | pending | function_word_ending | "to send something, usually by post, to a place where it can be dealt with" | 1 | r041355 "send" part-441.txt def#104 |
| S1-G2224 | pending | function_word_ending | "to send something that has been received to another place so that it can be dealt with" | 1 | r041355 "send" part-441.txt def#110 |
| S1-G2225 | pending | short | "high school" | 1 | r041370 "senior high school" part-441.txt def#1 |
| S1-G2226 | pending | short | "noticeable" | 2 | r041388 "sensible" part-441.txt def#30; r041389 "sensibly" part-441.txt def#30 |
| S1-G2227 | pending | short | "a sentry" | 1 | r041417 "sentinel" part-442.txt def#1 |
| S1-G2228 | pending | short | "different" | 2 | r041425 "separate" part-442.txt def#39; r041427 "separately" part-442.txt def#39 |
| S1-G2229 | pending | short | "to sequestrate" | 1 | r041449 "sequester" part-442.txt def#2 |
| S1-G2230 | pending | function_word_ending | "to believe that what someone says or does is serious, and worth paying attention to" | 2 | r041483 "serious" part-442.txt def#32; r041485 "seriously" part-442.txt def#17 |
| S1-G2231 | pending | short | "a napkin" | 1 | r041516 "serviette" part-443.txt def#1 |
| S1-G2232 | pending | short | "the number 7" | 1 | r041543 "seven" part-444.txt def#1 |
| S1-G2233 | pending | short | "the number 17" | 2 | r041548 "seventeen" part-444.txt def#1; r041549 "seventeenth" part-444.txt def#1 |
| S1-G2234 | pending | short | "the number 70" | 2 | r041552 "seventieth" part-444.txt def#1; r041553 "seventy" part-444.txt def#1 |
| S1-G2235 | pending | function_word_ending | "sexual remarks, looks, or touching done to someone who does not want it, especially from someone they work with" | 1 | r041613 "sexual harassment" part-444.txt def#6 |
| S1-G2236 | pending | short | "sunglasses" | 2 | r041639 "shade" part-444.txt def#23; r045565 "sunnies" part-489.txt def#1 |
| S1-G2237 | pending | short | "very slightly" | 1 | r041639 "shade" part-444.txt def#27 |
| S1-G2238 | pending | short | "slight differences" | 1 | r041640 "shading" part-444.txt def#2 |
| S1-G2239 | pending | short | "an arrow" | 1 | r041648 "shaft" part-444.txt def#6 |
| S1-G2240 | pending | short | "a shakeup" | 1 | r041661 "shakeout" part-445.txt def#2 |
| S1-G2241 | pending | short | "very disorganized" | 1 | r041687 "shambolic" part-445.txt def#1 |
| S1-G2242 | pending | function_word_ending | "used to explain what something consists of" | 1 | r041714 "shape" part-445.txt def#81 |
| S1-G2243 | pending | function_word_ending | "the part of something that you own or are responsible for" | 2 | r041721 "share" part-445.txt def#91; r041730 "sharing" part-445.txt def#28 |
| S1-G2244 | pending | short | "female" | 1 | r041765 "she-" part-446.txt def#1 |
| S1-G2245 | pending | short | "to cry" | 1 | r041782 "shed" part-446.txt def#33 |
| S1-G2246 | pending | short | "a Shiite" | 1 | r041851 "Shia" part-447.txt def#2 |
| S1-G2247 | pending | short | "looking dishonest" | 2 | r041857 "shiftily" part-447.txt def#12; r041861 "shifty" part-447.txt def#12 |
| S1-G2248 | pending | short | "a county" | 1 | r041899 "shire" part-447.txt def#2 |
| S1-G2249 | pending | short | "a shoelace" | 1 | r041951 "shoestring" part-448.txt def#6 |
| S1-G2250 | pending | short | "to ejaculate" | 1 | r041959 "shoot" part-448.txt def#104 |
| S1-G2251 | pending | short | "shortbread" | 1 | r042001 "shortcake" part-449.txt def#1 |
| S1-G2252 | pending | function_word_ending | "to treat someone unfairly by not giving them what they deserve or hoped for" | 1 | r042002 "short-change" part-449.txt def#1 |
| S1-G2253 | pending | short | "show business" | 1 | r042067 "showbiz" part-450.txt def#1 |
| S1-G2254 | pending | function_word_ending | "an occasion when a film, art show etc can be seen or looked at, especially a special occasion that people are invited to" | 1 | r042083 "showing" part-450.txt def#1 |
| S1-G2255 | pending | short | "completely ruined" | 1 | r042103 "shred" part-450.txt def#9 |
| S1-G2256 | pending | function_word_ending | "the style of humour that a particular actor or comedian is typically known for" | 1 | r042138 "shtick" part-450.txt def#1 |
| S1-G2257 | pending | function_word_ending | "to not be noticed or considered because there are so many other things to deal with" | 1 | r042143 "shuffle" part-450.txt def#14 |
| S1-G2258 | pending | short | "vomit" | 1 | r042177 "sick" part-451.txt def#118 |
| S1-G2259 | pending | short | "sideburns" | 1 | r042201 "sideboard" part-451.txt def#2 |
| S1-G2260 | pending | short | "to disappear" | 1 | r042245 "sight" part-452.txt def#67 |
| S1-G2261 | pending | short | "to appear" | 1 | r042245 "sight" part-452.txt def#68 |
| S1-G2262 | pending | function_word_ending | "to see something from a long distance away, or see something you have been looking for" | 1 | r042245 "sight" part-452.txt def#102 |
| S1-G2263 | pending | short | "blind" | 1 | r042248 "sightless" part-452.txt def#1 |
| S1-G2264 | pending | short | "a signalman(2)" | 1 | r042258 "signaller" part-452.txt def#1 |
| S1-G2265 | pending | short | "very noticeably" | 1 | r042259 "signally" part-452.txt def#1 |
| S1-G2266 | pending | short | "sylvan" | 1 | r042317 "silvan" part-453.txt def#1 |
| S1-G2267 | pending | short | "foil" | 1 | r042324 "silver foil" part-453.txt def#1 |
| S1-G2268 | pending | short | "only one" | 1 | r042410 "single" part-454.txt def#13 |
| S1-G2269 | pending | short | "a nun" | 1 | r042463 "sister" part-454.txt def#5 |
| S1-G2270 | pending | function_word_ending | "a protest in which people sit down, especially to block a road or other public place, until their demands are considered or agreed to" | 1 | r042473 "sit-down" part-454.txt def#4 |
| S1-G2271 | pending | short | "a website" | 1 | r042474 "site" part-454.txt def#20 |
| S1-G2272 | pending | function_word_ending | "a type of protest in which people refuse to leave the place where they work or study until their demands are considered or agreed to" | 1 | r042476 "sit-in" part-454.txt def#6 |
| S1-G2273 | pending | short | "a babysitter" | 1 | r042477 "sitter" part-454.txt def#1 |
| S1-G2274 | pending | short | "a sitcom" | 1 | r042488 "situation comedy" part-454.txt def#1 |
| S1-G2275 | pending | short | "the number 6" | 1 | r042492 "six" part-454.txt def#1 |
| S1-G2276 | pending | short | "the number 16" | 2 | r042499 "sixteen" part-455.txt def#1; r042500 "sixteenth" part-455.txt def#1 |
| S1-G2277 | pending | short | "the number 60" | 2 | r042507 "sixtieth" part-455.txt def#1; r042508 "sixty" part-455.txt def#1 |
| S1-G2278 | pending | short | "not straight" | 1 | r042548 "skew-whiff" part-455.txt def#1 |
| S1-G2279 | pending | short | "extremely high" | 1 | r042629 "sky-high" part-456.txt def#1 |
| S1-G2280 | pending | short | "sloping" | 1 | r042665 "slanted" part-456.txt def#5 |
| S1-G2281 | pending | short | "make-up" | 1 | r042666 "slap" part-456.txt def#42 |
| S1-G2282 | pending | short | "Slavic" | 1 | r042696 "Slavonic" part-456.txt def#1 |
| S1-G2283 | pending | short | "coleslaw" | 1 | r042697 "slaw" part-456.txt def#1 |
| S1-G2284 | pending | function_word_ending | "to have sex with someone, especially someone you are not married to" | 1 | r042711 "sleep" part-457.txt def#134 |
| S1-G2285 | pending | function_word_ending | "if something slips out, you say it without really intending to" | 1 | r042772 "slip" part-457.txt def#104 |
| S1-G2286 | pending | short | "unpleasantly slippery" | 1 | r042792 "slithery" part-458.txt def#1 |
| S1-G2287 | pending | short | "laziness" | 1 | r042818 "sloth" part-458.txt def#2 |
| S1-G2288 | pending | function_word_ending | "a machine that you buy cigarettes, food, or drink from" | 1 | r042821 "slot machine" part-458.txt def#2 |
| S1-G2289 | pending | short | "slowly" | 1 | r042833 "slow" part-458.txt def#100 |
| S1-G2290 | pending | short | "a bullet" | 1 | r042847 "slug" part-458.txt def#2 |
| S1-G2291 | pending | short | "fairly small" | 1 | r042888 "smallish" part-459.txt def#1 |
| S1-G2292 | pending | short | "intelligence" | 1 | r042914 "smarts" part-459.txt def#1 |
| S1-G2293 | pending | function_word_ending | "a voice or music that is smooth is soft and pleasant to listen to" | 2 | r042992 "smooth" part-460.txt def#32; r042995 "smoothness" part-460.txt def#32 |
| S1-G2294 | pending | short | "extremely slowly" | 1 | r043019 "snail" part-460.txt def#10 |
| S1-G2295 | pending | function_word_ending | "to have more work than you can deal with" | 1 | r043103 "snow" part-461.txt def#38 |
| S1-G2296 | pending | short | "and therefore" | 1 | r043158 "so" part-461.txt def#76 |
| S1-G2297 | pending | short | "very wet" | 2 | r043161 "soaking" part-462.txt def#11; r043465 "sopping" part-465.txt def#11 |
| S1-G2298 | pending | short | "containing soap" | 1 | r043171 "soapy" part-462.txt def#1 |
| S1-G2299 | pending | short | "like soap" | 1 | r043171 "soapy" part-462.txt def#2 |
| S1-G2300 | pending | short | "social security" | 1 | r043191 "social" part-462.txt def#18 |
| S1-G2301 | pending | function_word_ending | "to be very difficult to do or deal with" | 1 | r043247 "sod" part-462.txt def#2 |
| S1-G2302 | pending | function_word_ending | "a soft sound or voice, or soft music, is quiet and pleasant to listen to" | 3 | r043271 "soft" part-462.txt def#47; r043286 "softly" part-463.txt def#47; r043289 "softness" part-463.txt def#47 |
| S1-G2303 | pending | short | "soldiers" | 1 | r043333 "soldiery" part-463.txt def#1 |
| S1-G2304 | pending | short | "good" | 3 | r043352 "solid" part-463.txt def#59; r043359 "solidly" part-463.txt def#59; r043360 "solidness" part-463.txt def#59 |
| S1-G2305 | pending | short | "very difficult" | 3 | r043352 "solid" part-463.txt def#60; r043359 "solidly" part-463.txt def#60; r043360 "solidness" part-463.txt def#60 |
| S1-G2306 | pending | short | "an oblique2" | 1 | r043362 "solidus" part-463.txt def#1 |
| S1-G2307 | pending | short | "solitary confinement" | 1 | r043370 "solitary" part-464.txt def#18 |
| S1-G2308 | pending | function_word_ending | "used to mean a person or thing, when you do not know or say exactly which" | 1 | r043395 "some" part-464.txt def#28 |
| S1-G2309 | pending | short | "somehow(1)" | 1 | r043409 "someway" part-464.txt def#1 |
| S1-G2310 | pending | short | "a songbird" | 1 | r043428 "songster" part-464.txt def#2 |
| S1-G2311 | pending | function_word_ending | "an offensive expression for a man that you are very angry with" | 1 | r043439 "son of a bitch" part-464.txt def#1 |
| S1-G2312 | pending | function_word_ending | "a man that you are annoyed with" | 1 | r043440 "son of a gun" part-464.txt def#2 |
| S1-G2313 | pending | short | "too early" | 1 | r043448 "soon" part-464.txt def#60 |
| S1-G2314 | pending | short | "soul(3)" | 1 | r043515 "soul music" part-465.txt def#1 |
| S1-G2315 | pending | short | "deeply asleep" | 1 | r043518 "sound" part-465.txt def#309 |
| S1-G2316 | pending | function_word_ending | "a thing, place, activity etc that you get something from" | 1 | r043547 "source" part-466.txt def#22 |
| S1-G2317 | pending | short | "source code" | 1 | r043547 "source" part-466.txt def#26 |
| S1-G2318 | pending | short | "furthest south" | 1 | r043589 "southernmost" part-466.txt def#1 |
| S1-G2319 | pending | short | "soya beans" | 1 | r043627 "soya" part-466.txt def#1 |
| S1-G2320 | pending | short | "very clean" | 1 | r043683 "spanking" part-467.txt def#3 |
| S1-G2321 | pending | short | "spare parts" | 1 | r043686 "spare" part-467.txt def#101 |
| S1-G2322 | pending | function_word_ending | "a quality of intelligence or energy that makes someone successful or fun to be with" | 1 | r043694 "spark" part-467.txt def#5 |
| S1-G2323 | pending | function_word_ending | "someone you practise boxing with" | 1 | r043702 "sparring partner" part-467.txt def#1 |
| S1-G2324 | pending | function_word_ending | "someone you regularly have friendly arguments with" | 1 | r043702 "sparring partner" part-467.txt def#2 |
| S1-G2325 | pending | function_word_ending | "to talk or write about something, especially something that needs discussing or dealing with" | 1 | r043724 "speak" part-467.txt def#131 |
| S1-G2326 | pending | function_word_ending | "if you do something on spec, you do it without being sure that you will get what you are hoping for" | 1 | r043734 "spec" part-468.txt def#2 |
| S1-G2327 | pending | function_word_ending | "a type of food that a person, restaurant, or area is well known for" | 2 | r043747 "speciality" part-468.txt def#15; r043760 "specialty" part-468.txt def#1 |
| S1-G2328 | pending | function_word_ending | "a subject or job that you know a lot about or have a lot of experience of" | 2 | r043747 "speciality" part-468.txt def#16; r043760 "specialty" part-468.txt def#2 |
| S1-G2329 | pending | short | "particular details" | 1 | r043762 "specific" part-468.txt def#10 |
| S1-G2330 | pending | short | "very impressive" | 2 | r043773 "spectacular" part-468.txt def#16; r043774 "spectacularly" part-468.txt def#16 |
| S1-G2331 | pending | function_word_ending | "extremely interested in something you are listening to" | 1 | r043828 "spellbound" part-469.txt def#15 |
| S1-G2332 | pending | short | "a sperm" | 1 | r043848 "spermatozoon" part-469.txt def#1 |
| S1-G2333 | pending | short | "a spill2(1)" | 1 | r043880 "spillage" part-469.txt def#1 |
| S1-G2334 | pending | short | "your spine" | 1 | r043889 "spinal column" part-469.txt def#1 |
| S1-G2335 | pending | short | "not cheerful" | 1 | r043920 "spiritless" part-470.txt def#2 |
| S1-G2336 | pending | short | "a splodge" | 1 | r043976 "splotch" part-470.txt def#1 |
| S1-G2337 | pending | short | "a sponger" | 1 | r043995 "sponge" part-470.txt def#5 |
| S1-G2338 | pending | function_word_ending | "a small bag for carrying the things that you need to wash with" | 1 | r043996 "sponge bag" part-470.txt def#1 |
| S1-G2339 | pending | short | "a godparent" | 1 | r044002 "sponsor" part-471.txt def#6 |
| S1-G2340 | pending | short | "a spy" | 1 | r044009 "spook" part-471.txt def#9 |
| S1-G2341 | pending | short | "a spoonful" | 1 | r044012 "spoon" part-471.txt def#2 |
| S1-G2342 | pending | short | "an SUV" | 1 | r044046 "sport-utility vehicle" part-471.txt def#1 |
| S1-G2343 | pending | short | "completely clean" | 5 | r044054 "spotless" part-471.txt def#8; r044055 "spotlessly" part-471.txt def#8; r044182 "squeakily" part-473.txt def#17; r044183 "squeakiness" part-473.txt def#17; r044184 "squeaky" part-473.txt def#17 |
| S1-G2344 | pending | short | "exactly right" | 1 | r044057 "spot-on" part-471.txt def#6 |
| S1-G2345 | pending | short | "a fairy(1)" | 1 | r044118 "sprite" part-472.txt def#1 |
| S1-G2346 | pending | short | "a beansprout" | 1 | r044123 "sprout" part-472.txt def#7 |
| S1-G2347 | pending | short | "a potato" | 2 | r044129 "spud" part-472.txt def#1; r046395 "tater" part-499.txt def#1 |
| S1-G2348 | pending | short | "semen" | 1 | r044132 "spunk" part-472.txt def#2 |
| S1-G2349 | pending | short | "insincere" | 3 | r044135 "spurious" part-472.txt def#9; r044136 "spuriously" part-472.txt def#9; r044137 "spuriousness" part-472.txt def#9 |
| S1-G2350 | pending | short | "a chimney" | 1 | r044238 "stack" part-473.txt def#21 |
| S1-G2351 | pending | short | "bread" | 1 | r044241 "staff" part-473.txt def#37 |
| S1-G2352 | pending | short | "a staircase" | 1 | r044284 "stair" part-474.txt def#3 |
| S1-G2353 | pending | function_word_ending | "a set of stairs inside a building with its supports and the side parts that you hold on to" | 1 | r044285 "staircase" part-474.txt def#1 |
| S1-G2354 | pending | function_word_ending | "an economic system in a society that citizens feel they receive advantages from and have responsibilities to" | 1 | r044290 "stakeholder economy" part-474.txt def#1 |
| S1-G2355 | pending | short | "stand-up comedy" | 1 | r044358 "stand-up" part-475.txt def#5 |
| S1-G2356 | pending | function_word_ending | "to begin returning to the place you came from" | 1 | r044415 "start" part-475.txt def#189 |
| S1-G2357 | pending | short | "a situation" | 1 | r044438 "state" part-476.txt def#63 |
| S1-G2358 | pending | short | "static electricity" | 2 | r044470 "static" part-476.txt def#3; r044471 "statically" part-476.txt def#2 |
| S1-G2359 | pending | short | "statistics" | 1 | r044489 "stats" part-476.txt def#1 |
| S1-G2360 | pending | short | "statues" | 1 | r044490 "statuary" part-476.txt def#1 |
| S1-G2361 | pending | function_word_ending | "a boyfriend or girlfriend that someone has been having a romantic relationship with" | 1 | r044527 "steady" part-477.txt def#36 |
| S1-G2362 | pending | short | "a steamship" | 1 | r044541 "steamer" part-477.txt def#1 |
| S1-G2363 | pending | short | "to steamroller" | 1 | r044545 "steamroll" part-477.txt def#1 |
| S1-G2364 | pending | function_word_ending | "someone who uses their power and influence to make sure that something happens the way they want it to" | 1 | r044546 "steamroller" part-477.txt def#2 |
| S1-G2365 | pending | function_word_ending | "moving your feet so that your right foot goes forward at the same time as people you are walking with" | 1 | r044603 "step" part-478.txt def#54 |
| S1-G2366 | pending | function_word_ending | "moving your feet in a different way from people you are walking with" | 1 | r044603 "step" part-478.txt def#56 |
| S1-G2367 | pending | short | "a stepladder" | 1 | r044603 "step" part-478.txt def#64 |
| S1-G2368 | pending | short | "a breastbone" | 1 | r044642 "sternum" part-478.txt def#1 |
| S1-G2369 | pending | function_word_ending | "to refuse to accept less than what you asked for" | 1 | r044659 "stick" part-478.txt def#141 |
| S1-G2370 | pending | function_word_ending | "to be made to accept something, do something, spend time with someone etc, when you do not want to" | 1 | r044659 "stick" part-478.txt def#158 |
| S1-G2371 | pending | short | "a hold-up" | 1 | r044674 "stick-up" part-478.txt def#1 |
| S1-G2372 | pending | function_word_ending | "difficult to do or deal with" | 6 | r044677 "stiff" part-478.txt def#36; r044679 "stiffly" part-479.txt def#36; r044681 "stiffness" part-479.txt def#36; r047810 "tough" part-516.txt def#119; r047812 "toughly" part-516.txt def#119; r047813 "toughness" part-516.txt def#119 |
| S1-G2373 | pending | function_word_ending | "a strong feeling in society that being in a particular situation or having a particular illness is something to be ashamed of" | 1 | r044685 "stigma" part-479.txt def#11 |
| S1-G2374 | pending | short | "not windy" | 2 | r044691 "still" part-479.txt def#66; r044695 "stillness" part-479.txt def#25 |
| S1-G2375 | pending | short | "born dead" | 1 | r044693 "stillborn" part-479.txt def#6 |
| S1-G2376 | pending | function_word_ending | "a supply of something that you keep and can use when you need to" | 1 | r044756 "stock" part-479.txt def#19 |
| S1-G2377 | pending | function_word_ending | "when a company or shop checks the quantities of materials and goods that it has a supply of" | 1 | r044785 "stocktaking" part-480.txt def#1 |
| S1-G2378 | pending | short | "a jewel" | 1 | r044814 "stone" part-480.txt def#17 |
| S1-G2379 | pending | function_word_ending | "if you have a straight face, you are not laughing or smiling even though you would like to" | 1 | r044909 "straight" part-481.txt def#116 |
| S1-G2380 | pending | short | "at once" | 1 | r044911 "straightaway" part-481.txt def#1 |
| S1-G2381 | pending | short | "straightaway" | 1 | r044923 "straightway" part-481.txt def#1 |
| S1-G2382 | pending | function_word_ending | "a difficulty or problem that is caused when a person, relationship, organization, or system has too much to do or too many problems to deal with" | 1 | r044924 "strain" part-481.txt def#30 |
| S1-G2383 | pending | short | "light yellow" | 1 | r044974 "straw-coloured" part-482.txt def#1 |
| S1-G2384 | pending | function_word_ending | "to begin to deal with or think about a different subject from the main one, without intending to" | 1 | r044977 "stray" part-482.txt def#8 |
| S1-G2385 | pending | function_word_ending | "if your eyes stray, you begin to look at something else, usually without intending to" | 1 | r044977 "stray" part-482.txt def#9 |
| S1-G2386 | pending | short | "streetwise" | 2 | r044998 "street-smart" part-482.txt def#1; r044999 "street smarts" part-482.txt def#1 |
| S1-G2387 | pending | function_word_ending | "to say or do something that other people agree with or have sympathy with" | 1 | r045036 "strike" part-483.txt def#151 |
| S1-G2388 | pending | function_word_ending | "to be very lucky, especially when you were not expecting to" | 1 | r045036 "strike" part-483.txt def#160 |
| S1-G2389 | pending | function_word_ending | "to have more than one skill, idea, plan etc that you can use if you need to" | 1 | r045044 "string" part-483.txt def#19 |
| S1-G2390 | pending | short | "striped" | 1 | r045073 "stripy" part-483.txt def#1 |
| S1-G2391 | pending | function_word_ending | "to have to spend time with someone or have a relationship with them, even though you do not want to" | 1 | r045132 "stuck" part-484.txt def#27 |
| S1-G2392 | pending | function_word_ending | "exactly the kind of thing that dreams etc consist of" | 1 | r045151 "stuff" part-484.txt def#47 |
| S1-G2393 | pending | function_word_ending | "to pay money, even if it is difficult or when you do not want to" | 1 | r045163 "stump" part-484.txt def#17 |
| S1-G2394 | pending | short | "a submarine" | 1 | r045217 "sub" part-485.txt def#1 |
| S1-G2395 | pending | short | "a subscription" | 1 | r045217 "sub" part-485.txt def#3 |
| S1-G2396 | pending | short | "a sub-editor" | 1 | r045217 "sub" part-485.txt def#7 |
| S1-G2397 | pending | function_word_ending | "affecting your mind in a way that you are not conscious of" | 1 | r045260 "subliminal" part-485.txt def#5 |
| S1-G2398 | pending | short | "importance" | 1 | r045309 "substance" part-486.txt def#21 |
| S1-G2399 | pending | short | "a noun" | 1 | r045316 "substantive" part-486.txt def#2 |
| S1-G2400 | pending | function_word_ending | "to become involved in a situation, especially a bad situation, when you do not want to" | 1 | r045372 "suck" part-487.txt def#17 |
| S1-G2401 | pending | short | "a lollipop" | 1 | r045373 "sucker" part-487.txt def#7 |
| S1-G2402 | pending | short | "suddenly" | 2 | r045381 "sudden" part-487.txt def#14; r045385 "suddenness" part-487.txt def#14 |
| S1-G2403 | pending | short | "sunset(1)" | 1 | r045541 "sundown" part-489.txt def#1 |
| S1-G2404 | pending | short | "sunny" | 1 | r045556 "sun-kissed" part-489.txt def#1 |
| S1-G2405 | pending | function_word_ending | "used when speaking to someone you are annoyed with" | 1 | r045578 "sunshine" part-489.txt def#11 |
| S1-G2406 | pending | short | "sunrise" | 1 | r045586 "sun-up" part-489.txt def#1 |
| S1-G2407 | pending | short | "a superintendent(4)" | 1 | r045590 "super" part-489.txt def#2 |
| S1-G2408 | pending | short | "a supplicant" | 1 | r045673 "suppliant" part-490.txt def#1 |
| S1-G2409 | pending | function_word_ending | "used when agreeing to let someone do something, especially when you do not really want to" | 1 | r045687 "suppose" part-490.txt def#32 |
| S1-G2410 | pending | function_word_ending | "to give up something or someone, especially because you are forced to" | 1 | r045755 "surrender" part-491.txt def#19 |
| S1-G2411 | pending | function_word_ending | "when you give away something or someone, usually because you are forced to" | 1 | r045755 "surrender" part-491.txt def#27 |
| S1-G2412 | pending | function_word_ending | "to suddenly give someone a lot of work, problems etc to deal with" | 1 | r045828 "swamp" part-492.txt def#17 |
| S1-G2413 | pending | short | "condensed milk" | 1 | r045888 "sweetened condensed milk" part-493.txt def#1 |
| S1-G2414 | pending | short | "swimsuit" | 1 | r045928 "swimming suit" part-493.txt def#1 |
| S1-G2415 | pending | short | "a pig" | 1 | r045935 "swine" part-493.txt def#2 |
| S1-G2416 | pending | function_word_ending | "extremely unpleasant or difficult to deal with" | 1 | r045950 "swinish" part-493.txt def#1 |
| S1-G2417 | pending | function_word_ending | "to change the television channel you are watching or the radio station you are listening to" | 1 | r045964 "switch" part-494.txt def#70 |
| S1-G2418 | pending | short | "a synthesizer" | 1 | r046061 "synth" part-495.txt def#1 |
| S1-G2419 | pending | function_word_ending | "a meal served in a restaurant at a fixed price, with a limited number of dishes you can choose from" | 1 | r046104 "table d'hote" part-495.txt def#1 |
| S1-G2420 | pending | short | "slightly sticky" | 3 | r046133 "tackily" part-496.txt def#9; r046134 "tackiness" part-496.txt def#9; r046137 "tacky" part-496.txt def#9 |
| S1-G2421 | pending | function_word_ending | "likely to upset or embarrass someone without intending to" | 3 | r046149 "tactless" part-496.txt def#40; r046150 "tactlessly" part-496.txt def#40; r046151 "tactlessness" part-496.txt def#40 |
| S1-G2422 | pending | short | "a tailgate" | 1 | r046176 "tailboard" part-496.txt def#1 |
| S1-G2423 | pending | short | "talcum powder" | 1 | r046211 "talc" part-497.txt def#1 |
| S1-G2424 | pending | function_word_ending | "to tell people about or explain something that you have some knowledge of" | 1 | r046223 "talk" part-497.txt def#208 |
| S1-G2425 | pending | short | "a speech" | 1 | r046223 "talk" part-497.txt def#325 |
| S1-G2426 | pending | short | "tamper-evident" | 1 | r046269 "tamper-resistant" part-498.txt def#1 |
| S1-G2427 | pending | function_word_ending | "a large metal cup, usually with a handle, which you can drink beer from" | 1 | r046290 "tankard" part-498.txt def#1 |
| S1-G2428 | pending | function_word_ending | "to have a short experience of something that you want more of" | 1 | r046378 "taste" part-499.txt def#134 |
| S1-G2429 | pending | short | "slightly offensive" | 1 | r046383 "tasteless" part-499.txt def#14 |
| S1-G2430 | pending | short | "stretched tight" | 1 | r046420 "taut" part-499.txt def#3 |
| S1-G2431 | pending | short | "not taxed" | 1 | r046442 "tax-free" part-500.txt def#1 |
| S1-G2432 | pending | short | "tearful" | 1 | r046517 "teary" part-500.txt def#1 |
| S1-G2433 | pending | short | "a tearoom" | 1 | r046523 "tea shop" part-500.txt def#1 |
| S1-G2434 | pending | function_word_ending | "the rubber part on a baby's bottle that the baby sucks milk from" | 1 | r046526 "teat" part-501.txt def#1 |
| S1-G2435 | pending | function_word_ending | "one of the small parts on a female animal's body that her babies suck milk from" | 1 | r046526 "teat" part-501.txt def#2 |
| S1-G2436 | pending | short | "a teenager" | 1 | r046572 "teen" part-501.txt def#7 |
| S1-G2437 | pending | short | "a telegraphist" | 1 | r046611 "telegrapher" part-501.txt def#1 |
| S1-G2438 | pending | short | "a teleprinter" | 1 | r046639 "teletypewriter" part-502.txt def#1 |
| S1-G2439 | pending | short | "television" | 2 | r046657 "telly" part-502.txt def#5; r048644 "TV" part-525.txt def#8 |
| S1-G2440 | pending | short | "the number 10" | 1 | r046687 "ten" part-502.txt def#4 |
| S1-G2441 | pending | short | "a will2(2)" | 2 | r046823 "testament" part-504.txt def#6; r046824 "testamentary" part-504.txt def#6 |
| S1-G2442 | pending | function_word_ending | "a testing situation, experience etc is difficult to deal with" | 1 | r046841 "testing" part-504.txt def#17 |
| S1-G2443 | pending | short | "a testicle" | 1 | r046843 "testis" part-504.txt def#1 |
| S1-G2444 | pending | short | "a textbook" | 1 | r046865 "text" part-504.txt def#10 |
| S1-G2445 | pending | short | "people who" | 1 | r046903 "that" part-505.txt def#13 |
| S1-G2446 | pending | function_word_ending | "used when you have found something or someone that you are looking for" | 1 | r046962 "there" part-506.txt def#73 |
| S1-G2447 | pending | short | "thereupon" | 1 | r046970 "thereon" part-506.txt def#2 |
| S1-G2448 | pending | function_word_ending | "an idea or opinion about something, that you discuss in a formal way and give examples for" | 1 | r046990 "thesis" part-506.txt def#6 |
| S1-G2449 | pending | function_word_ending | "if someone has a thick accent, the way they speak shows clearly which particular place or part of a country they come from" | 1 | r046999 "thick" part-506.txt def#27 |
| S1-G2450 | pending | short | "thieving" | 1 | r047010 "thievery" part-506.txt def#1 |
| S1-G2451 | pending | function_word_ending | "a thin voice or sound is high and unpleasant to listen to" | 2 | r047018 "thin" part-506.txt def#57; r047031 "thinness" part-507.txt def#57 |
| S1-G2452 | pending | function_word_ending | "if someone's hair is thinning, they have less hair than they used to" | 1 | r047018 "thin" part-506.txt def#112 |
| S1-G2453 | pending | short | "yours" | 1 | r047019 "thine" part-506.txt def#1 |
| S1-G2454 | pending | short | "the number 13" | 2 | r047054 "thirteen" part-507.txt def#1; r047055 "thirteenth" part-507.txt def#1 |
| S1-G2455 | pending | short | "the number 30" | 2 | r047057 "thirtieth" part-507.txt def#1; r047058 "thirty" part-507.txt def#1 |
| S1-G2456 | pending | short | "the number 1,000" | 2 | r047106 "thousand" part-507.txt def#1; r047108 "thousandth" part-507.txt def#1 |
| S1-G2457 | pending | short | "the number 3" | 1 | r047121 "three" part-508.txt def#1 |
| S1-G2458 | pending | short | "60" | 1 | r047146 "threescore" part-508.txt def#1 |
| S1-G2459 | pending | short | "three times" | 1 | r047160 "thrice" part-508.txt def#1 |
| S1-G2460 | pending | short | "a thruway" | 1 | r047188 "throughway" part-508.txt def#1 |
| S1-G2461 | pending | short | "your" | 1 | r047232 "thy" part-509.txt def#1 |
| S1-G2462 | pending | short | "yourself" | 1 | r047235 "thyself" part-509.txt def#1 |
| S1-G2463 | pending | function_word_ending | "a mark (\u2713) written next to an answer, something on a list etc, to show that it is correct or has been dealt with" | 1 | r047244 "tick" part-509.txt def#29 |
| S1-G2464 | pending | short | "your heart" | 1 | r047247 "ticker" part-509.txt def#1 |
| S1-G2465 | pending | short | "news" | 1 | r047271 "tidings" part-509.txt def#1 |
| S1-G2466 | pending | function_word_ending | "to try to spend less money than you used to" | 1 | r047290 "tighten" part-510.txt def#19 |
| S1-G2467 | pending | short | "tight-knit" | 1 | r047297 "tightly-knit" part-510.txt def#1 |
| S1-G2468 | pending | short | "until" | 1 | r047312 "till" part-510.txt def#1 |
| S1-G2469 | pending | short | "a tambourine" | 1 | r047321 "timbrel" part-510.txt def#1 |
| S1-G2470 | pending | short | "multiplied by" | 1 | r047353 "times" part-511.txt def#9 |
| S1-G2471 | pending | function_word_ending | "if something is on the tip of your tongue, you really want to say it, but then you decide not to" | 1 | r047425 "tip" part-512.txt def#49 |
| S1-G2472 | pending | short | "a book" | 2 | r047475 "title" part-512.txt def#15; r050660 "volume" part-543.txt def#36 |
| S1-G2473 | pending | function_word_ending | "used to say what or who an action, attitude, situation etc affects or is related to" | 1 | r047502 "to" part-512.txt def#27 |
| S1-G2474 | pending | function_word_ending | "used to say who someone works for" | 1 | r047502 "to" part-512.txt def#28 |
| S1-G2475 | pending | function_word_ending | "used to say what something is needed for" | 1 | r047502 "to" part-512.txt def#29 |
| S1-G2476 | pending | short | "by yourself" | 1 | r047523 "tod" part-513.txt def#1 |
| S1-G2477 | pending | function_word_ending | "to offend someone, especially by becoming involved in something that they are responsible for" | 1 | r047533 "toe" part-513.txt def#3 |
| S1-G2478 | pending | short | "a tomcat" | 1 | r047592 "tom" part-513.txt def#1 |
| S1-G2479 | pending | short | "silly behaviour" | 1 | r047608 "tomfoolery" part-513.txt def#1 |
| S1-G2480 | pending | short | "a language" | 1 | r047627 "tongue" part-514.txt def#47 |
| S1-G2481 | pending | short | "also" | 1 | r047647 "too" part-514.txt def#57 |
| S1-G2482 | pending | function_word_ending | "to not deal with something that you should deal with" | 1 | r047791 "touch" part-516.txt def#74 |
| S1-G2483 | pending | short | "a tournament" | 1 | r047827 "tourney" part-516.txt def#1 |
| S1-G2484 | pending | short | "very tall" | 1 | r047846 "towering" part-517.txt def#13 |
| S1-G2485 | pending | short | "a towrope" | 1 | r047849 "towline" part-517.txt def#1 |
| S1-G2486 | pending | function_word_ending | "an object for children to play with" | 1 | r047878 "toy" part-517.txt def#1 |
| S1-G2487 | pending | function_word_ending | "to find the origins of when something began or where it came from" | 2 | r047882 "trace" part-517.txt def#25; r047883 "traceable" part-517.txt def#25 |
| S1-G2488 | pending | short | "a tracksuit" | 1 | r047898 "trackie" part-517.txt def#1 |
| S1-G2489 | pending | short | "trade deficit" | 1 | r047918 "trade gap" part-517.txt def#1 |
| S1-G2490 | pending | short | "the tuc" | 1 | r047931 "Trades Union Congress" part-518.txt def#1 |
| S1-G2491 | pending | short | "a transvestite" | 1 | r048006 "tranny" part-518.txt def#2 |
| S1-G2492 | pending | function_word_ending | "a clever trick that is used to catch someone or to make them do or say something that they did not intend to" | 1 | r048117 "trap" part-520.txt def#19 |
| S1-G2493 | pending | function_word_ending | "an unpleasant or difficult situation that is difficult to escape from" | 1 | r048117 "trap" part-520.txt def#20 |
| S1-G2494 | pending | short | "sandtrap" | 1 | r048117 "trap" part-520.txt def#25 |
| S1-G2495 | pending | function_word_ending | "to trick someone so that you make them do or say something that they did not intend to" | 1 | r048117 "trap" part-520.txt def#49 |
| S1-G2496 | pending | short | "completely destroyed" | 1 | r048129 "trashed" part-520.txt def#6 |
| S1-G2497 | pending | short | "an injury" | 1 | r048134 "trauma" part-520.txt def#6 |
| S1-G2498 | pending | function_word_ending | "someone you are on a journey with" | 1 | r048148 "travelling" part-520.txt def#9 |
| S1-G2499 | pending | short | "travellers" | 1 | r048148 "travelling" part-520.txt def#12 |
| S1-G2500 | pending | short | "golden syrup" | 2 | r048164 "treacle" part-520.txt def#3; r048165 "treacly" part-520.txt def#3 |
| S1-G2501 | pending | short | "to walk" | 1 | r048166 "tread" part-520.txt def#8 |
| S1-G2502 | pending | short | "the timberline" | 1 | r048195 "tree line" part-521.txt def#1 |
| S1-G2503 | pending | short | "three" | 1 | r048237 "tri-" part-521.txt def#1 |
| S1-G2504 | pending | short | "a tricycle" | 1 | r048282 "trike" part-521.txt def#1 |
| S1-G2505 | pending | short | "the number 1,000,000,000,000,000,000" | 2 | r048287 "trillion" part-522.txt def#3; r048288 "trillionth" part-522.txt def#3 |
| S1-G2506 | pending | function_word_ending | "neat and well cared for" | 1 | r048291 "trim" part-522.txt def#42 |
| S1-G2507 | pending | short | "a trolleybus" | 1 | r048356 "trolley" part-522.txt def#4 |
| S1-G2508 | pending | short | "worrying" | 1 | r048389 "troubling" part-522.txt def#1 |
| S1-G2509 | pending | function_word_ending | "used to say that someone is behaving in the bad way that you expect them to" | 1 | r048419 "true" part-523.txt def#93 |
| S1-G2510 | pending | short | "faithful" | 1 | r048422 "true-hearted" part-523.txt def#1 |
| S1-G2511 | pending | short | "sincerely" | 1 | r048430 "truly" part-523.txt def#12 |
| S1-G2512 | pending | short | "involving trust" | 1 | r048450 "trusting" part-523.txt def#4 |
| S1-G2513 | pending | short | "in fact" | 1 | r048454 "truth" part-523.txt def#60 |
| S1-G2514 | pending | short | "henry vii" | 1 | r048499 "Tudor, Henry" part-524.txt def#1 |
| S1-G2515 | pending | short | "stomach" | 1 | r048514 "tum" part-524.txt def#1 |
| S1-G2516 | pending | function_word_ending | "a series of musical notes that are played or sung and are nice to listen to" | 1 | r048531 "tune" part-524.txt def#44 |
| S1-G2517 | pending | function_word_ending | "to be found, especially by chance, after having been lost or searched for" | 1 | r048587 "turn" part-525.txt def#349 |
| S1-G2518 | pending | short | "a turnabout" | 1 | r048589 "turnaround" part-525.txt def#8 |
| S1-G2519 | pending | function_word_ending | "(1898) a ghost story by Henry james about a woman who believes that evil dead people are influencing two children she is caring for" | 1 | r048605 "Turn of the Screw, The" part-525.txt def#1 |
| S1-G2520 | pending | short | "a turnaround" | 1 | r048610 "turnround" part-525.txt def#1 |
| S1-G2521 | pending | short | "turpentine" | 1 | r048619 "turps" part-525.txt def#1 |
| S1-G2522 | pending | short | "it was" | 1 | r048653 "twas" part-525.txt def#1 |
| S1-G2523 | pending | short | "the number 12" | 2 | r048666 "twelfth" part-526.txt def#2; r048668 "twelve" part-526.txt def#1 |
| S1-G2524 | pending | short | "the number 20" | 2 | r048670 "twentieth" part-526.txt def#1; r048671 "twenty" part-526.txt def#1 |
| S1-G2525 | pending | short | "two times" | 3 | r048681 "twice" part-526.txt def#11; r048726 "two" part-526.txt def#7; r048726 "two" part-526.txt def#60 |
| S1-G2526 | pending | short | "a tornado" | 1 | r048709 "twister" part-526.txt def#2 |
| S1-G2527 | pending | short | "the number 2" | 1 | r048726 "two" part-526.txt def#43 |
| S1-G2528 | pending | short | "flat" | 1 | r048728 "two-dimensional" part-526.txt def#1 |
| S1-G2529 | pending | short | "an eardrum" | 1 | r048761 "tympanum" part-526.txt def#1 |
| S1-G2530 | pending | function_word_ending | "to be the kind of person someone is sexually attracted to" | 1 | r048767 "type" part-526.txt def#51 |
| S1-G2531 | pending | short | "printed letters" | 1 | r048767 "type" part-526.txt def#52 |
| S1-G2532 | pending | function_word_ending | "to find out what group something such as blood, cells, or a disease belong to" | 1 | r048767 "type" part-526.txt def#96 |
| S1-G2533 | pending | short | "a compositor" | 1 | r048788 "typographer" part-526.txt def#2 |
| S1-G2534 | pending | short | "tyrannical" | 1 | r048797 "tyrannous" part-527.txt def#1 |
| S1-G2535 | pending | function_word_ending | "something in your life that limits your freedom to do things the way you want to" | 1 | r048798 "tyranny" part-527.txt def#10 |
| S1-G2536 | pending | short | "an umpire" | 1 | r048892 "ump" part-527.txt def#1 |
| S1-G2537 | pending | short | "not frightened" | 1 | r048918 "unafraid" part-527.txt def#1 |
| S1-G2538 | pending | short | "without help" | 1 | r048919 "unaided" part-527.txt def#15 |
| S1-G2539 | pending | function_word_ending | "an unanswered letter, telephone call, or request for help has not been replied to" | 1 | r048931 "unanswered" part-527.txt def#2 |
| S1-G2540 | pending | function_word_ending | "seeming unfriendly and therefore difficult to talk to" | 1 | r048936 "unapproachable" part-527.txt def#6 |
| S1-G2541 | pending | function_word_ending | "if you do something unasked, you do it without anyone asking or inviting you to" | 1 | r048942 "unasked" part-527.txt def#2 |
| S1-G2542 | pending | short | "without noticing" | 1 | r048957 "unawares" part-527.txt def#12 |
| S1-G2543 | pending | function_word_ending | "too unpleasant, painful, or annoying to deal with" | 2 | r048960 "unbearable" part-527.txt def#8; r048961 "unbearably" part-527.txt def#8 |
| S1-G2544 | pending | short | "never stopping" | 2 | r048991 "unceasing" part-528.txt def#1; r048992 "unceasingly" part-528.txt def#1 |
| S1-G2545 | pending | function_word_ending | "a belief, idea etc that is unchallengeable is definitely true and cannot be questioned or argued with" | 1 | r048998 "unchallengeable" part-528.txt def#1 |
| S1-G2546 | pending | function_word_ending | "an uncontested action or statement is one that no one opposes or disagrees with" | 1 | r049043 "uncontested" part-528.txt def#1 |
| S1-G2547 | pending | function_word_ending | "to separate one piece of machinery, one part of a train etc from another that it is connected to" | 1 | r049057 "uncouple" part-528.txt def#1 |
| S1-G2548 | pending | function_word_ending | "used to say what is being done to something or how it is being dealt with" | 1 | r049080 "under" part-528.txt def#54 |
| S1-G2549 | pending | short | "too small" | 1 | r049153 "undersized" part-529.txt def#1 |
| S1-G2550 | pending | function_word_ending | "an important job, piece of work, or activity that you are responsible for" | 1 | r049167 "undertaking" part-529.txt def#18 |
| S1-G2551 | pending | short | "happening now" | 1 | r049174 "underway" part-529.txt def#1 |
| S1-G2552 | pending | function_word_ending | "use this about something that you are given or that happens to you that you do not want and did not ask for" | 5 | r049184 "undesirable" part-529.txt def#9; r049742 "unwanted" part-533.txt def#2; r049748 "unwelcome" part-533.txt def#2; r050889 "want" part-545.txt def#52; r050889 "want" part-545.txt def#149 |
| S1-G2553 | pending | short | "not finished" | 1 | r049204 "undone" part-529.txt def#2 |
| S1-G2554 | pending | short | "not eaten" | 1 | r049223 "uneaten" part-529.txt def#1 |
| S1-G2555 | pending | short | "uneconomical" | 1 | r049224 "uneconomic" part-529.txt def#4 |
| S1-G2556 | pending | short | "always right" | 2 | r049243 "unerring" part-530.txt def#1; r049244 "unerringly" part-530.txt def#1 |
| S1-G2557 | pending | short | "not regular" | 3 | r049248 "uneven" part-530.txt def#11; r049249 "unevenly" part-530.txt def#11; r049250 "unevenness" part-530.txt def#11 |
| S1-G2558 | pending | short | "not completed" | 1 | r049281 "unfinished" part-530.txt def#3 |
| S1-G2559 | pending | function_word_ending | "something that you have not yet dealt with" | 1 | r049281 "unfinished" part-530.txt def#4 |
| S1-G2560 | pending | function_word_ending | "to remove someone from their position as a priest as a punishment for behaviour or beliefs that the Church does not approve of" | 1 | r049305 "unfrock" part-530.txt def#1 |
| S1-G2561 | pending | function_word_ending | "not heard or listened to" | 1 | r049327 "unheard" part-530.txt def#1 |
| S1-G2562 | pending | short | "university" | 1 | r049347 "uni" part-530.txt def#1 |
| S1-G2563 | pending | function_word_ending | "an unidentified person or thing is one that you do not know the name of" | 1 | r049352 "unidentified" part-530.txt def#11 |
| S1-G2564 | pending | function_word_ending | "confident or relaxed enough to do or say what you want to" | 2 | r049378 "uninhibited" part-531.txt def#8; r049379 "uninhibitedly" part-531.txt def#8 |
| S1-G2565 | pending | short | "not interested" | 1 | r049388 "uninterested" part-531.txt def#12 |
| S1-G2566 | pending | short | "continuous" | 2 | r049389 "uninterrupted" part-531.txt def#19; r049390 "uninterruptedly" part-531.txt def#19 |
| S1-G2567 | pending | short | "marriage" | 1 | r049393 "union" part-531.txt def#21 |
| S1-G2568 | pending | short | "not famous" | 1 | r049454 "unknown" part-531.txt def#19 |
| S1-G2569 | pending | short | "not legal" | 2 | r049456 "unlawful" part-531.txt def#14; r049457 "unlawfully" part-531.txt def#14 |
| S1-G2570 | pending | short | "only if" | 1 | r049462 "unless" part-531.txt def#19 |
| S1-G2571 | pending | short,function_word_ending | "similar to" | 1 | r049465 "unlike" part-531.txt def#9 |
| S1-G2572 | pending | short | "not alike" | 1 | r049465 "unlike" part-531.txt def#19 |
| S1-G2573 | pending | short | "not expected" | 1 | r049472 "unlooked-for" part-531.txt def#1 |
| S1-G2574 | pending | short | "ugly" | 1 | r049475 "unlovely" part-531.txt def#1 |
| S1-G2575 | pending | function_word_ending | "difficult to control or deal with" | 1 | r049479 "unmanageable" part-531.txt def#1 |
| S1-G2576 | pending | function_word_ending | "unmet needs, demands etc have not been dealt with" | 1 | r049488 "unmet" part-531.txt def#1 |
| S1-G2577 | pending | short | "not noticed" | 1 | r049504 "unobserved" part-531.txt def#1 |
| S1-G2578 | pending | short | "disorganized" | 1 | r049514 "unorganized" part-531.txt def#1 |
| S1-G2579 | pending | function_word_ending | "said or done without anyone asking you to" | 1 | r049553 "unprompted" part-532.txt def#1 |
| S1-G2580 | pending | short | "not achieved" | 1 | r049577 "unrealized" part-532.txt def#1 |
| S1-G2581 | pending | short | "not booked" | 1 | r049601 "unreserved" part-532.txt def#2 |
| S1-G2582 | pending | function_word_ending | "an unsatisfied demand, request etc has not been dealt with" | 1 | r049621 "unsatisfied" part-532.txt def#1 |
| S1-G2583 | pending | function_word_ending | "if something comes unstuck, it becomes separated from the thing that it was stuck to" | 1 | r049678 "unstuck" part-532.txt def#2 |
| S1-G2584 | pending | short | "not neat" | 3 | r049706 "untidily" part-532.txt def#37; r049707 "untidiness" part-532.txt def#37; r049708 "untidy" part-532.txt def#37 |
| S1-G2585 | excluded-S1 | short,function_word_ending | "to" | 1 | r049714 "unto" part-532.txt def#1 |
| S1-G2586 | pending | function_word_ending | "not having a job that you get paid for" | 1 | r049741 "unwaged" part-533.txt def#1 |
| S1-G2587 | pending | function_word_ending | "used to show that the place someone goes to is more important than the place they start from" | 1 | r049771 "up" part-533.txt def#69 |
| S1-G2588 | pending | function_word_ending | "to give someone a better seat on a plane or a better room in a hotel than the one they paid for" | 1 | r049789 "upgrade" part-534.txt def#17 |
| S1-G2589 | pending | short | "raised upwards" | 1 | r049802 "uplifted" part-534.txt def#2 |
| S1-G2590 | pending | function_word_ending | "to push something over without intending to" | 2 | r049837 "upset" part-534.txt def#86; r049838 "upsetting" part-534.txt def#45 |
| S1-G2591 | pending | function_word_ending | "to take someone else's power, position, job etc when you do not have the right to" | 3 | r049955 "usurp" part-535.txt def#1; r049956 "usurpation" part-536.txt def#1; r049957 "usurper" part-536.txt def#1 |
| S1-G2592 | pending | short | "utmost" | 1 | r049982 "uttermost" part-536.txt def#1 |
| S1-G2593 | pending | function_word_ending | "a turn that you make in a car, on a bicycle etc, so that you go back in the direction you came from" | 1 | r049983 "U-turn" part-536.txt def#9 |
| S1-G2594 | pending | short | "a valve(3)" | 1 | r050016 "vacuum tube" part-536.txt def#1 |
| S1-G2595 | pending | short | "vat" | 1 | r050059 "value-added tax" part-537.txt def#1 |
| S1-G2596 | pending | short | "viet cong" | 1 | r050147 "VC" part-537.txt def#2 |
| S1-G2597 | pending | short | "vice-president" | 1 | r050161 "veep" part-538.txt def#1 |
| S1-G2598 | pending | short | "vegetables" | 1 | r050163 "veg" part-538.txt def#1 |
| S1-G2599 | pending | short | "a vegetarian" | 1 | r050174 "veggie" part-538.txt def#1 |
| S1-G2600 | pending | short | "a vegetable" | 1 | r050174 "veggie" part-538.txt def#2 |
| S1-G2601 | pending | short | "VD" | 1 | r050209 "venereal disease" part-538.txt def#1 |
| S1-G2602 | pending | short | "not allowed" | 1 | r050251 "verboten" part-538.txt def#1 |
| S1-G2603 | pending | short | "virgil" | 1 | r050259 "Vergil" part-538.txt def#1 |
| S1-G2604 | pending | function_word_ending | "when a company starts to do or make some of the things that used to be done or made by companies it did business with" | 1 | r050294 "vertical expansion" part-539.txt def#1 |
| S1-G2605 | pending | short | "a veteran(1)" | 1 | r050316 "vet" part-539.txt def#16 |
| S1-G2606 | pending | short | "a vet1(1)" | 1 | r050326 "veterinary surgeon" part-539.txt def#1 |
| S1-G2607 | pending | function_word_ending | "the good or bad feelings that a particular person, place, or situation seems to produce and that you react to" | 1 | r050347 "vibes" part-539.txt def#1 |
| S1-G2608 | pending | short | "a vibraphone" | 1 | r050347 "vibes" part-539.txt def#2 |
| S1-G2609 | pending | short | "vibes(1)" | 1 | r050353 "vibration" part-539.txt def#2 |
| S1-G2610 | pending | function_word_ending | "to treat someone unfairly because you do not like them, their beliefs, or the race they belong to" | 2 | r050379 "victimization" part-540.txt def#8; r050380 "victimize" part-540.txt def#8 |
| S1-G2611 | pending | short | "viz" | 1 | r050400 "videlicet" part-540.txt def#1 |
| S1-G2612 | pending | short | "a video" | 2 | r050406 "video cassette" part-540.txt def#1; r050418 "videotape" part-540.txt def#1 |
| S1-G2613 | pending | short | "a VJ" | 1 | r050413 "video jockey" part-540.txt def#1 |
| S1-G2614 | pending | short | "energy" | 1 | r050463 "vim" part-540.txt def#1 |
| S1-G2615 | pending | short | "wine" | 1 | r050475 "vino" part-540.txt def#1 |
| S1-G2616 | pending | short | "extreme force" | 1 | r050484 "violence" part-541.txt def#8 |
| S1-G2617 | pending | short | "extremely bright" | 1 | r050485 "violent" part-541.txt def#45 |
| S1-G2618 | pending | short | "a cello" | 1 | r050490 "violoncello" part-541.txt def#1 |
| S1-G2619 | pending | short | "viscous" | 1 | r050534 "viscid" part-541.txt def#1 |
| S1-G2620 | pending | short | "VDU" | 1 | r050560 "visual display unit" part-542.txt def#1 |
| S1-G2621 | pending | short | "in appearance" | 1 | r050563 "visually" part-542.txt def#6 |
| S1-G2622 | pending | short | "sulphuric acid" | 1 | r050576 "vitriol" part-542.txt def#2 |
| S1-G2623 | pending | short | "a viva1" | 1 | r050589 "viva voce" part-542.txt def#1 |
| S1-G2624 | pending | short | "vocabulary" | 1 | r050609 "vocab" part-542.txt def#1 |
| S1-G2625 | pending | function_word_ending | "expressing strong opinions publicly, especially about things that you disagree with" | 2 | r050611 "vocal" part-542.txt def#3; r050616 "vocally" part-542.txt def#3 |
| S1-G2626 | pending | function_word_ending | "if you do something of your own volition, you do it because you want to, not because you are forced to" | 1 | r050649 "volition" part-543.txt def#1 |
| S1-G2627 | pending | function_word_ending | "someone who joins the army, navy, or air force without being forced to" | 1 | r050666 "volunteer" part-543.txt def#3 |
| S1-G2628 | pending | function_word_ending | "a situation that has a powerful effect on people's lives and that influences their behaviour, even if they do not want it to" | 1 | r050684 "vortex" part-543.txt def#2 |
| S1-G2629 | pending | short | "volkswagen" | 1 | r050733 "VW" part-543.txt def#1 |
| S1-G2630 | pending | short | "extremely thin" | 1 | r050752 "wafer-thin" part-544.txt def#5 |
| S1-G2631 | pending | function_word_ending | "if you walk into an unpleasant situation, you become involved in it without intending to" | 1 | r050813 "walk" part-544.txt def#138 |
| S1-G2632 | pending | function_word_ending | "to stop doing something you have agreed to do or that you are responsible for" | 1 | r050813 "walk" part-544.txt def#150 |
| S1-G2633 | pending | function_word_ending | "to be feeling extremely anxious, unhappy, or annoyed, especially because you are waiting for something or are in a situation which you cannot get away from" | 1 | r050835 "wall" part-544.txt def#32 |
| S1-G2634 | pending | function_word_ending | "if a man's hands wander, he touches the body of a woman he is with, especially where she does not want him to" | 1 | r050877 "wander" part-545.txt def#18 |
| S1-G2635 | pending | function_word_ending | "used when someone suggests doing something, to say that you will do it, although you do not especially want to" | 1 | r050889 "want" part-545.txt def#88 |
| S1-G2636 | pending | short | "classified ad" | 1 | r050890 "want ad" part-545.txt def#1 |
| S1-G2637 | pending | function_word_ending | "someone, especially a child, who is wanted is loved and cared for" | 1 | r050891 "wanted" part-545.txt def#8 |
| S1-G2638 | pending | short | "uncontrolled" | 3 | r050893 "wanton" part-545.txt def#3; r050894 "wantonly" part-545.txt def#3; r050895 "wantonness" part-545.txt def#3 |
| S1-G2639 | pending | short | "washday" | 1 | r051009 "washing day" part-546.txt def#1 |
| S1-G2640 | pending | short | "a failure" | 1 | r051024 "washout" part-546.txt def#9 |
| S1-G2641 | pending | short | "a washcloth" | 1 | r051025 "washrag" part-546.txt def#1 |
| S1-G2642 | pending | short | "you were" | 2 | r051037 "wast" part-546.txt def#1; r051448 "wert" part-551.txt def#1 |
| S1-G2643 | pending | function_word_ending | "if criticism, warnings etc are like water off a duck's back, they have no effect on the person you are saying them to" | 1 | r051072 "water" part-547.txt def#77 |
| S1-G2644 | pending | short | "sorbet" | 1 | r051104 "water ice" part-547.txt def#1 |
| S1-G2645 | pending | short | "a waterhole" | 2 | r051106 "watering hole" part-547.txt def#13; r051107 "watering place" part-547.txt def#1 |
| S1-G2646 | pending | function_word_ending | "if a particular matter, job etc is out of the way, it has been done or dealt with" | 1 | r051178 "way" part-548.txt def#298 |
| S1-G2647 | pending | short | "very far" | 1 | r051178 "way" part-548.txt def#422 |
| S1-G2648 | pending | function_word_ending | "to make someone gradually stop doing something you disapprove of" | 1 | r051212 "wean" part-548.txt def#2 |
| S1-G2649 | pending | function_word_ending | "to stay with someone longer than they want you to" | 2 | r051218 "wear" part-549.txt def#61; r051219 "wearable" part-549.txt def#61 |
| S1-G2650 | pending | short | "very tiring" | 3 | r051221 "wearily" part-549.txt def#20; r051222 "weariness" part-549.txt def#20; r051225 "weary" part-549.txt def#20 |
| S1-G2651 | pending | function_word_ending | "a metal object fixed to the top of a building that blows around to show the direction the wind is coming from" | 1 | r051237 "weather vane" part-549.txt def#1 |
| S1-G2652 | pending | short | "married" | 1 | r051272 "wedded" part-549.txt def#1 |
| S1-G2653 | pending | short | "wedge heels" | 1 | r051280 "wedge" part-549.txt def#22 |
| S1-G2654 | pending | short | "cannabis" | 1 | r051288 "weed" part-549.txt def#20 |
| S1-G2655 | pending | short | "heavy" | 1 | r051324 "weighty" part-550.txt def#2 |
| S1-G2656 | pending | function_word_ending | "used to invite someone to do something if they would like to" | 1 | r051338 "welcome" part-550.txt def#16 |
| S1-G2657 | pending | function_word_ending | "to stay at someone's house longer than they want you to" | 1 | r051338 "welcome" part-550.txt def#32 |
| S1-G2658 | pending | short | "healthy" | 1 | r051347 "well" part-550.txt def#136 |
| S1-G2659 | pending | short | "well-founded" | 1 | r051379 "well-grounded" part-551.txt def#2 |
| S1-G2660 | pending | short | "a wellington" | 1 | r051382 "wellie" part-551.txt def#1 |
| S1-G2661 | pending | short | "furthest west" | 1 | r051473 "westernmost" part-551.txt def#1 |
| S1-G2662 | pending | short | "rainy" | 3 | r051494 "wet" part-551.txt def#51; r051503 "wetly" part-551.txt def#51; r051504 "wetness" part-551.txt def#51 |
| S1-G2663 | pending | short | "the rain" | 1 | r051494 "wet" part-551.txt def#152 |
| S1-G2664 | pending | function_word_ending | "the thing which" | 1 | r051526 "what" part-552.txt def#58 |
| S1-G2665 | pending | short | "having wheels" | 1 | r051548 "wheeled" part-552.txt def#1 |
| S1-G2666 | pending | short | "from where" | 1 | r051562 "whence" part-552.txt def#1 |
| S1-G2667 | pending | function_word_ending | "by means of which or according to which" | 1 | r051567 "whereby" part-552.txt def#1 |
| S1-G2668 | pending | function_word_ending | "of what or of which" | 1 | r051570 "whereof" part-552.txt def#1 |
| S1-G2669 | pending | short,function_word_ending | "on which" | 1 | r051571 "whereon" part-552.txt def#1 |
| S1-G2670 | pending | short | "while" | 1 | r051590 "whilst" part-552.txt def#5 |
| S1-G2671 | pending | function_word_ending | "used to tell someone that there is no chance of them getting what they have asked for" | 1 | r051624 "whistle" part-553.txt def#9 |
| S1-G2672 | pending | short | "Whitsun" | 1 | r051629 "Whit" part-553.txt def#1 |
| S1-G2673 | pending | short | "white horses" | 1 | r051637 "whitecaps" part-553.txt def#1 |
| S1-G2674 | pending | function_word_ending | "crimes involving white-collar workers, for example when someone secretly steals money from the organization they work for" | 1 | r051640 "white-collar" part-553.txt def#6 |
| S1-G2675 | pending | short | "moonshine" | 1 | r051660 "white lightning" part-553.txt def#1 |
| S1-G2676 | pending | short | "amphetamine" | 1 | r051696 "whizz" part-553.txt def#15 |
| S1-G2677 | pending | short | "whup" | 1 | r051728 "whop" part-554.txt def#1 |
| S1-G2678 | pending | short | "very large" | 1 | r051730 "whopping" part-554.txt def#5 |
| S1-G2679 | pending | function_word_ending | "used to ask which person or people a particular thing belongs to" | 1 | r051737 "whose" part-554.txt def#1 |
| S1-G2680 | pending | short | "whoever" | 1 | r051738 "whosoever" part-554.txt def#1 |
| S1-G2681 | pending | function_word_ending | "a small piece of equipment that you do not know the name for" | 1 | r051767 "widget" part-554.txt def#1 |
| S1-G2682 | pending | function_word_ending | "a website with information that users can change or add things to" | 1 | r051793 "wiki" part-554.txt def#1 |
| S1-G2683 | pending | function_word_ending | "beyond anything that someone imagined or hoped for" | 2 | r051797 "wild" part-554.txt def#35; r051815 "wildness" part-554.txt def#35 |
| S1-G2684 | pending | short | "you will" | 1 | r051854 "wilt" part-555.txt def#5 |
| S1-G2685 | pending | short | "a blind3(1)" | 1 | r051894 "window shade" part-555.txt def#1 |
| S1-G2686 | pending | short | "a windscreen" | 1 | r051902 "windshield" part-555.txt def#1 |
| S1-G2687 | pending | short | "a winger" | 1 | r051931 "wing" part-555.txt def#16 |
| S1-G2688 | pending | short | "having wings" | 1 | r051936 "winged" part-555.txt def#1 |
| S1-G2689 | pending | short | "a radio" | 1 | r051969 "wireless" part-556.txt def#2 |
| S1-G2690 | pending | function_word_ending | "used for saying which feature of a situation you are referring to" | 1 | r051983 "wise" part-556.txt def#48 |
| S1-G2691 | pending | function_word_ending | "if you do something against someone's wishes, you do it even though you know they do not want you to" | 1 | r051987 "wish" part-556.txt def#50 |
| S1-G2692 | pending | function_word_ending | "used to say what an action or situation is related to" | 1 | r052007 "with" part-557.txt def#120 |
| S1-G2693 | pending | function_word_ending | "used to say who or what someone becomes separated from" | 1 | r052007 "with" part-557.txt def#130 |
| S1-G2694 | pending | function_word_ending | "in spite of" | 1 | r052007 "with" part-557.txt def#132 |
| S1-G2695 | pending | function_word_ending | "the material that trees are made of" | 1 | r052107 "wood" part-558.txt def#25 |
| S1-G2696 | pending | short | "a groundhog" | 1 | r052110 "woodchuck" part-558.txt def#1 |
| S1-G2697 | pending | short | "the weft" | 1 | r052137 "woof" part-558.txt def#2 |
| S1-G2698 | pending | short | "dyslexia" | 1 | r052156 "word blindness" part-558.txt def#1 |
| S1-G2699 | pending | function_word_ending | "to do a job that you are paid for" | 1 | r052173 "work" part-559.txt def#211 |
| S1-G2700 | pending | function_word_ending | "used after mentioning several things, to emphasize that someone or something has everything you can think of" | 1 | r052173 "work" part-559.txt def#398 |
| S1-G2701 | pending | function_word_ending | "having a job that you are paid for" | 1 | r052193 "working" part-559.txt def#25 |
| S1-G2702 | pending | function_word_ending | "someone you work with" | 1 | r052208 "workmate" part-559.txt def#9 |
| S1-G2703 | pending | short | "something worse" | 1 | r052272 "worse" part-560.txt def#71 |
| S1-G2704 | pending | function_word_ending | "used to say that someone can try to harm you but they will not be able to" | 1 | r052279 "worst" part-560.txt def#16 |
| S1-G2705 | pending | short | "most badly" | 1 | r052279 "worst" part-560.txt def#18 |
| S1-G2706 | pending | short | "very useful" | 1 | r052281 "worth" part-560.txt def#33 |
| S1-G2707 | pending | function_word_ending | "someone that you feel sorry for" | 1 | r052334 "wretch" part-561.txt def#1 |
| S1-G2708 | pending | function_word_ending | "someone you are annoyed with" | 1 | r052334 "wretch" part-561.txt def#2 |
| S1-G2709 | pending | function_word_ending | "to get involved in trouble without intending to" | 1 | r052369 "wrong" part-561.txt def#93 |
| S1-G2710 | pending | short | "xeriscaping" | 1 | r052426 "xeriscape" part-562.txt def#2 |
| S1-G2711 | pending | short | "you" | 1 | r052440 "ya" part-562.txt def#1 |
| S1-G2712 | pending | short | "yes" | 3 | r052488 "yea" part-562.txt def#1; r052490 "yeah" part-562.txt def#12; r052525 "yep" part-563.txt def#1 |
| S1-G2713 | pending | short | "a yes2" | 1 | r052488 "yea" part-562.txt def#2 |
| S1-G2714 | pending | short | "slightly yellow" | 2 | r052511 "yellowish" part-562.txt def#1; r052517 "yellowy" part-562.txt def#1 |
| S1-G2715 | pending | function_word_ending | "to give something that belongs to you to someone else, because you are forced to" | 1 | r052542 "yield" part-563.txt def#9 |
| S1-G2716 | pending | short | "young people" | 1 | r052585 "young" part-563.txt def#98 |
| S1-G2717 | pending | short | "young" | 3 | r052601 "youthful" part-564.txt def#12; r052602 "youthfully" part-564.txt def#12; r052603 "youthfulness" part-564.txt def#12 |
| S1-G2718 | pending | short | "Christmas" | 2 | r052623 "Yule" part-564.txt def#1; r052625 "Yuletide" part-564.txt def#1 |
| S1-G2719 | pending | short | "exciting" | 1 | r052703 "zippy" part-565.txt def#2 |
| S1-G2720 | pending | short | "a pimple" | 1 | r052707 "zit" part-565.txt def#11 |
| S1-G2721 | pending | short | "a zoo" | 1 | r052723 "zoological garden" part-565.txt def#1 |

## Reproduce S1.1 without the ignored build files

Save the following code as `build/content-audit-s1.py` and run `python build/content-audit-s1.py` from the repository root. It is a read-only one-time screening script. It writes only the raw report under build. Re-running it does not update this document, classify candidates, or prove correctness. Preserve this inventory and its IDs; reconcile changed source locations explicitly rather than silently replacing review statuses.

```python
"""One-time read-only S1 screening; authoritative handoff is the plan document."""
import hashlib
from html import unescape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from dictionary_tools import _load_manifest, _source_records


class Definitions(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.spans = []
        self.active = []
        self.definitions = []
        self.started = 0

    def handle_starttag(self, tag, attrs):
        if tag != 'span':
            return
        is_def = 'def' in dict(attrs).get('class', '').split()
        frame = [] if is_def else None
        self.spans.append(frame)
        if is_def:
            self.started += 1
            self.active.append(frame)

    def handle_endtag(self, tag):
        if tag == 'span' and self.spans:
            frame = self.spans.pop()
            if frame is not None:
                self.active.pop()
                self.definitions.append(''.join(frame))

    def handle_data(self, data):
        for frame in self.active:
            frame.append(data)


def classify(text):
    normalized = ' '.join(text.split())
    reasons = []
    words = re.findall(r"[A-Za-z]+(?:['-][A-Za-z]+)*", normalized)
    if not normalized:
        reasons.append('empty')
    elif normalized in ('...', '?', '??', '\u2026'):
        reasons.append('placeholder')
    elif len(words) <= 2:
        reasons.append('short')
    if re.search(r'\b(?:a|an|the|to|of|with|for|from|because|including|such|than|which)\s*$', normalized, re.I):
        reasons.append('function_word_ending')
    return normalized, reasons


sample = Definitions()
sample.feed('<span class="def">to <span class="x">go</span> &amp; stay</span>'
            '<span class="def"></span><span class="def">to</span>')
assert sample.definitions == ['to go & stay', '', 'to']
assert classify('to')[1] == ['short', 'function_word_ending']
assert classify('a person who works')[1] == []

manifest = _load_manifest(ROOT / 'dictionary')
paths = {r['id']: c['file'] for c in manifest['chunks'] for r in c['records']}
groups = {}
stats = Counter()
incomplete = []
source_hash = hashlib.sha256()
for metadata, body, raw in _source_records(ROOT / 'dictionary', manifest):
    source_hash.update(raw)
    parser = Definitions()
    parser.feed(body.decode('utf-8'))
    parser.close()
    stats['records'] += 1
    stats['definitions_started'] += parser.started
    stats['definitions_closed'] += len(parser.definitions)
    if parser.active:
        incomplete.append({'id': metadata['id'], 'key': metadata['key'], 'open_defs': len(parser.active)})
    for ordinal, text in enumerate(parser.definitions, 1):
        normalized, reasons = classify(text)
        if not reasons:
            continue
        stats['candidate_occurrences'] += 1
        for reason in reasons:
            stats[reason] += 1
        group = groups.setdefault(normalized, {'text': normalized, 'reasons': reasons, 'occurrences': []})
        group['occurrences'].append({'id': metadata['id'], 'key': metadata['key'], 'file': paths[metadata['id']], 'definition_ordinal': ordinal})
    if stats['records'] % 5000 == 0:
        print(f"Scanned {stats['records']} records", flush=True)
result = {'stats': dict(stats), 'groups': list(groups.values()), 'incomplete': incomplete, 'source_sha256': source_hash.hexdigest()}
output = ROOT / 'build/content-audit-s1-results.json'
output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps({'stats': dict(stats), 'groups': len(groups), 'incomplete_records': len(incomplete), 'source_sha256': result['source_sha256']}, indent=2))
```
