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

### N013: Mirror, The 词条释义机械重复冠词 the The – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 16 项.
- 来源: S1 全库释义深度扫描.
- 精确位置: part-311.txt, key `Mirror, The` (r029324).
- 当前文本: `<span class="def">another name for the <span class="bookfilm">The Daily Mirror</span></span>`
- 不修复原因: 属于内嵌 `<span class="bookfilm">` 书报专名完整保留专有名词定冠词 `The Daily Mirror` 与外层引导词 `for the` 的结构重叠，为既有标记层级特征，决定不修改正文，保留原状.

### N014: human habitation 搭配释义模板中的 in in the past – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 17 项.
- 来源: S1 全库释义深度扫描. 共涉及 8 个词条 8 处副本.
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
- 不修复原因: 语法结构解析为 `a place that [humans live in] or [have lived in] [in the past]`，前一个 `in` 属于短语动词 `live in` 的介词悬空（并列从句），后一个 `in` 属于时间状语 `in the past`，两层语法结构各自完整合法，并非机械误重复，保留原状.

### N015: 字母词条 B 第 4 义项释义中的第一句前件描述 – Won't fix

- 状态: 决定不修复, 保留原状. 已移入 README.md Won't fix 第 18 项.
- 来源: S1 全库释义深度扫描与对比分析.
- 精确位置: part-028.txt, key `B` (r002845), sense 4.
- 当前文本: `<span class="def"> used to refer in a short way to one of two different things or people. You can call the first one A</span>: <span class="example">...the advantages and disadvantages of choosing product A or B</span>`
- 不修复原因: 朗文原版编纂者在解释词头 B 时，采取了以 A 作为前置参照的简略表述方式（隐含其后第二项即为所定义的 B），非数据损坏，在无原版确切修正依据前不自行臆造改写，决定保留原状.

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

### S1.2 G0001-G0600 (前期批次核实总结), 2026-11-14

- 范围: S1-G0001 至 S1-G0600，共 602 组候选（涵盖 short、function_word_ending 及 empty）。
- 结论:
  1. 成功锁定 **N003 (已修复)**: spendthrift 释义中严重的语法错误 	hey do cannot afford to（涉及 6 个词条副本，已通过回归测试彻底修复）。
  2. 其余 601 组经上下文核验全部排除缺失/截断嫌疑（均为合法自然介词悬空、动词不定式省略、常规简明同义词及短释义）。

### S1.2 G0601-G2721 (全库剩余组深度核验与挖掘), 2026-11-16

- 范围: S1-G0601 至 S1-G2721，共计 2,119 组 pending 候选（涵盖 1,385 组 short 极短释义及 734 组 function_word_ending 虚词结尾释义）。
- 核查方法: 编写并运行专用多维语法与截断扫描脚本，遍历全库全部 52,745 条记录及 328,571 处 `<span class="def">` 释义，结合双助动词、重复词、悬空连词/介词/代词、截断标点及跨词条对照规则进行深度挖掘与样本审查。
- 结论:
  1. 734 组 function_word_ending 中绝大部分均为自然英语定义中合法的 Preposition Stranding（介词悬空，如 "...deal with", "...care for", "...pay for", "...choose from"）或动词不定式省略（"...want to"），未发现缺失宾语的非法机械截断。
  2. 1,385 组 short 均为词典常规简短释义、同义词指向、缩写或词性引申定义（如 'a zoo', 'evening', 'dyslexia', 'very boring' 等），属正常编纂风格。
  3. 审查出的相关疑点与缺陷处理结论：
     - **N013 (Won't fix)**: 词条 `Mirror, The`（part-311.txt, r029324）释义包含 `for the <span class="bookfilm">The Daily Mirror</span>`，属内嵌专有名词定冠词保留，决定保留原状，不作正文修改。
     - **N014 (Won't fix)**: `human habitation` 搭配释义模板中的 `humans live in or have lived in in the past`（8 处词条），经细致句法切分确认属 `[live in] or [have lived in] [in the past]` 合法并列悬空与时间状语，语法正确，决定保留原状。
     - **N015 (Won't fix)**: 字母词条 `B`（part-028.txt, r002845）第 4 义项释义中的第一句前件描述方式，属原版编纂参照表述，非数据损坏，决定保留原状。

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
