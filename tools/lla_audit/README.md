# LLA 词条英文质量排查与审计工具套件 (tools/lla_audit)

本目录包含针对 《Longman Language Activator》(LLA) 词条提取文本 (`dictionary/lla/extracted_lla.txt`) 以及全词典分片 (`dictionary/entries/part-*.txt`) 进行英语语言质量审计、拼写检查、标点排查及报告生成的完整工具集。

---

## 核心脚本与用法

### 1. 全量与综合扫描
- **`scan_lla_english.py`**: LLA 提取文本综合排查主程序。扫描拼写疑似异常、单词粘连、单双混杂引号、撇号空格、语法重复词、句首小写等全部类别，并输出统计摘要与分类结果。
  ```bash
  python tools/lla_audit/scan_lla_english.py
  ```
- **`generate_markdown_report.py`**: 基于扫描数据与 PDF 验证结果，自动生成/刷新排查评审清单 `english_issues_report.md`。
  ```bash
  python tools/lla_audit/generate_markdown_report.py
  ```
- **`scan_corpus_apostrophes.py`**: 全词典 565 个分片扫描脚本。统计全词典中撇号后空格 (`word' suffix`)、撇号前空格 (`word 'suffix`) 以及 `o' clock` 的分布与频率。
  ```bash
  python tools/lla_audit/scan_corpus_apostrophes.py
  ```

---

### 2. 专项排查工具

#### 拼写与词汇
- **`check_lowercase_spelling.py`**: 纯小写生僻词/疑似拼写错误高精度扫描（排除专有名词与常见合词）。
- **`check_spelling_lla.py`**: 对比标准词表与常见错词表检测 LLA 文本。
- **`check_common_typos.py`**: 针对英语常见转录错词库（如 completly, aquitted, laywer, recieve 等）的快速筛查。
- **`find_typos_targeted.py`**: 针对可疑词列表的上下文定向提取。
- **`review_typos.py`**: 拼写候选词交互式/分类评审工具。
- **`check_typos_in_pdf.py`**: 结合原书 PDF 文本进行自动对照比对。
- **`filter_spelling.py`**: 过滤已知正常专有名词、拉丁短语与生僻词。

#### 标点、引号与空格
- **`audit_quotes.py`**: 引号匹配审计（重点检测 `"..."'` 双开单闭、单开双闭等混杂错误）。
- **`check_punct_issues.py`**: 标点重复与空格异常检查。
- **`check_more_punct.py`**: 句末双标点、逗号缺失等次级标点检查。
- **`analyze_space_punct.py`**: 空格与标点组合模式统计分析。
- **`check_brackets.py`**: 括号配对与未闭合括号检查。
- **`print_odd_quotes.py`**: 快速打印异常引号例句上下文。

#### 语法、搭配与短语
- **`find_all_dups.py`**: 检测词条、语法标签及释义中的连续重复单词（如 `however however`, `taste taste` 等）。
- **`check_articles.py`**: a / an 冠词搭配错误排查（如 `a expert`, `a old pro`, `a only a` 等）。
- **`check_def_grammar.py`**: 释义文本中的介词搭配与语法问题筛查。
- **`check_more_grammar.py`**: 补充语法模式检查。
- **`check_capitalization.py`**: 独立句子首字母小写及缩略词大小写检测。

#### 结构与切分
- **`inspect_issues_deep.py`**: 结构化深入审查异常词条。
- **`check_merged.py`**: 单词粘连（漏空格连词，如 `somethingor`, `ofsb`）检测。
- **`inspect_structural_items.py`**: 孤立词条与截断词条检查。
- **`check_truncated_range.py`**: 行号区间截断与边界抽检。
- **`analyze_report.py`**: 审计结果分类汇总与分布统计。

---

## Won't Fix 清单 (保留原书排版与历史文本)

以下内容经全书审计与原书扫描 PDF 核对，确认为标点/排版瑕疵或原书固有体例，决定**保留原状不予修改 (Won't Fix)**，以忠实原书排版风貌并避免过度改动非核心内容：

### 1. 引号开闭不匹配与残缺 (原第 7 节, QM 系列)

#### 1.1 双开单闭 (`"..."'`) 混杂引号 (QM-01 至 QM-49)
原书排版中，书籍、戏剧、电影名或强调短语常以左双引号开始，右单引号闭合（可能源于原书字体混排）。全书共计 49 处典型条目，决定忠实原书版面保留：
- **QM-01 ~ QM-07**: `marked "URGENT'.`, `"Gone with the Wind'`, `"head of the household'`, `"Paid in Full'`, `"Carmen'`, `"Sunflowers'`, `"What are you snivelling about, Jake?'`
- **QM-08 ~ QM-19**: `"you'`, `"moonwalk'`, `"f'`, `"wonder product'`, `"good old days'`, `"category A'`, `"the right sort of person'`, `"Meals on Wheels'`, `"Henry IV'`, `"culture'`, `"kinsmen'`, `"Heimat'`
- **QM-20 ~ QM-29**: `"The Birds'`, `"Le Monde'`, `"La Traviata'`, `"Jesus Christ Superstar'`, `"Hitler Diaries'`, `"The Jackal'`, `"The Merchant of Venice'`, `"King Lear'`, `"Phantom of the Opera'`, `"Sunflowers'`
- **QM-30 ~ QM-39**: `"user-friendly banking'`, `"Superdiet'`, `"male'`, `"Hot City'`, `"nymphomaniac'`, `"Tom Jones'`, `"Search and Destroy'`, `"s'`, `"unacceptable risk to public safety'`, `"National Security'`
- **QM-40 ~ QM-49**: `"Beowulf'`, `"Animal Farm'`, `"The Tortoise and the Hare'`, `"Tonight'`, `"the economic miracle'`, `"Benelux'`, `"the old boy network'`, `"the end of the beginning'`, `"Iron Curtain'`, `"It'll be alright in the end'`

#### 1.2 对话引号缺失/残缺 (QM-50 至 QM-56)
原书对话例句中印刷缺失前引号或末尾漏闭引号：
- **QM-50**: `What colour are you going to paint your room?"` (行 993, 句首漏前引号)
- **QM-51**: `Why would anyone want to kill Howard, do you think?"` (行 1993, 句首漏前引号)
- **QM-52**: `"Shall I give him a message from you?" "Rosalie shook her head...` (行 2846, 插入多余前引号)
- **QM-53**: `"Aha'!', he exclaimed...` (行 3619, 引号与感叹号杂糅)
- **QM-54**: `"She's quit her job. "Seriously?"` (行 3702, 前半句漏闭引号)
- **QM-55**: `...no trouble at all.` (行 4334, 句末漏后引号)
- **QM-56**: `...forgot all about it.` (行 4376, 句末漏后引号)

---

### 2. 标点多余与异常 (原第 8 节, PU 系列)

Update 2026-11-20: The user authorized fixing PU-01 through PU-04. Those four cases are now corrected in the source and LLA export; their entries below are historical. PU-05 through PU-10 remain deferred.

原书排版中的微小标点噪点与空格：
- **PU-01 ~ PU-03**: 连续句点 `..` (行 1889 `tonight..`, 行 2203 `grapes..`, 行 2304 `beaches..`)
- **PU-04**: 逗句点连缀 `,.` (行 3960 `person,.`)
- **PU-05**: 完整句末漏句点 (行 20 `an accident`)
- **PU-06 ~ PU-10**: 句末标点前空格 (行 79 `Mozart .`, 行 80 `earlier .`, 行 102 `in film .`, 行 106 `intact .`, 行 4924 `in pencil .`)

---

### 3. 特殊结构与孤立词条 (原第 10 节, ST 系列)
- **ST-01**: `Yours truly,/Sincerely,/Yours sincerely,` (行 2403)
  - **核对**: 原书 PDF 第 690 页及书末官方 Index 索引完全以此形式收录，带逗号与斜杠连写，完全忠实原书。
- **ST-02**: `not know` 孤立空条目 (行 2286)
  - **核对**: 原书 PDF 第 657 页第 1 栏独立排印为 `not know /nɒt 'nəʊ/ [v T not in progressive]`，与下文 `not be familiar with` 对应，保持原书版面布局。
