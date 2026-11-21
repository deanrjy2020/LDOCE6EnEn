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

### 1. 特殊结构与孤立词条 (原第 10 节, ST 系列)
- **ST-01**: `Yours truly,/Sincerely,/Yours sincerely,` (行 2403)
  - **核对**: 原书 PDF 第 690 页及书末官方 Index 索引完全以此形式收录，带逗号与斜杠连写，完全忠实原书。
- **ST-02**: `not know` 孤立空条目 (行 2286)
  - **核对**: 原书 PDF 第 657 页第 1 栏独立排印为 `not know /nɒt 'nəʊ/ [v T not in progressive]`，与下文 `not be familiar with` 对应，保持原书版面布局。
