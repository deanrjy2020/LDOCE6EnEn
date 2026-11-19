# Longman Language Activator (extracted_lla.txt) 英文问题排查清单与评审报告

- 源文件: `dictionary/lla/extracted_lla.txt` (全书 4,953 行，约 8.2MB)
- 对照基准: 《Longman Language Activator》(2nd Edition, 2002) 原书扫描 PDF
- 用途: 逐项过目与评审，确认后续是否合入修复

---

## 目录
1. [真实英文单词拼写错误 (Genuine Spelling Errors)](#1-真实英文单词拼写错误)
2. [单词粘连与漏空格 (Missing Spaces / Concatenated Words)](#2-单词粘连与漏空格)
3. [冠词错误 (Article Errors: a vs an / 冗余冠词)](#3-冠词错误)
4. [撇号与缩略词空格错误 (Spacing in Contractions / Apostrophes)](#4-撇号与缩略词空格错误)
5. [短语与语法模式中的重复词 (Word Reduplications)](#5-短语与语法模式中的重复词)
6. [释义中的语法与搭配问题 (Grammar & Collocations in Definitions)](#6-释义中的语法与搭配问题)
7. [引号开闭不匹配与残缺 (Quotation Mark Mismatches)](#7-引号开闭不匹配与残缺)
8. [标点多余与异常 (Punctuation Artifacts)](#8-标点多余与异常)
9. [独立句子首字母小写 (Sentence-initial Lowercase)](#9-独立句子首字母小写)
10. [结构切分异常与孤立词条 (Structural Extraction Issues)](#10-结构切分异常与孤立词条)

---

## 1. 真实英文单词拼写错误

共 20 处。

| 序号 | 状态 | 行号 | 字段 | 错误词 | 原文内容 | 建议修正 | 来源核实 |
|---|---|---|---|---|---|---|---|
| SP-01 | [x] 已修 (47ed081) | 257 | THESPROPFORM0 | `agression` | `armed/foreign/military etc agression` | `aggression` | 原书 PDF 第 91 页印刷错误 |
| SP-02 | [x] 已修 (dc1dd6d) | 258 | EXAMPLE1 | `aquitted` | `Mrs Lundy's alleged assailants were aquitted of all charges.` | `acquitted` | 原书 PDF 第 91 页印刷错误 |
| SP-03 | [x] 已修 (dc1dd6d) | 609 | EXAMPLE0 | `completly` | `A switch to completly different new foods may cause stomach upsets.` | `completely` | 转录遗漏字母 e |
| SP-04 | [x] 已修 (47ed081) | 902 | THESPROPFORM1 | `laywer` | `defense laywer` | `defense lawyer` | 字母颠倒 |
| SP-05 | [x] 已修 (1 分片 3 处) | 922 | GLOSS | `critize` | `not afraid to critize strongly and publicly` | `criticize` | 原书 PDF 第 273 页印刷错误 |
| SP-06 | [x] 已修 (7 分片 7 处) | 1360 | EXAMPLE0 | `widepread` | `There has been widepread flooding in Germany, and the rivers are still rising.` | `widespread` | 原书 PDF 第 396 页印刷错误 |
| SP-07 | [x] 已修 (3 分片 9 处) | 1560 | EXAMPLE0 | `vistors'` | `To satisfy vistors' curiosity, park officials have prepared maps on which the historical sites are clearly marked.` | `visitors'` | 原书 PDF 第 455 页印刷错误 |
| SP-08 | [x] 已修 (4 分片 9 处) | 1829 | GLOSS | `informaion` | `guesses that are not sensible based only on guessing, and not on informaion` | `information` | 原书 PDF 第 527 页印刷错误 |
| SP-09 | [x] 已修 (8 分片 19 处) | 2878 | EXAMPLE1 | `poeple` | `Some poeple in the UK were worried that their country might be regarded as simply being a lackey of the US.` | `people` | 原书 PDF 第 838 页印刷错误 |
| SP-10 | [x] 已修 (1 分片 5 处) | 3037 | EXAMPLE1 | `managd` | `For the next 25 years, Britain managd to remain at peace with France.` | `managed` | 原书 PDF 第 882 页印刷错误 |
| SP-11 | [x] 已修 (3 分片 5 处) | 3099 | EXAMPLE0 | `revisting` | `Johnson will be revisting all his old haunts in Washington.` | `revisiting` | 原书 PDF 第 897 页印刷错误 |
| SP-12 | [x] 已修 (10 分片 19 处) | 3538 | EXAMPLE1 | `harrassment` | `Women felt that complaining about sexual harrassment was dangerous, as there was always the threat of losing their jobs.` | `harassment` | 原书 PDF 第 1024 页印刷错误 (双 r) |
| SP-13 | [x] 已修 (5 分片 6 处) | 3541 | EXAMPLE0 | `compamy` | `They seem to be gambling the whole future of the compamy in return for a quick short-term profit.` | `company` | 原书 PDF 第 1026 页印刷错误 |
| SP-14 | [x] 已修 (12 分片 12 处) | 3545 | EXAMPLE4 | `braod` | `There are plans to replace the old highway with a braod tree-lined boulevard.` | `broad` | 原书 PDF 第 1028 页印刷错误 |
| SP-15 | [x] 已修 (8 分片 11 处) | 3569 | EXAMPLE1 | `attourney` | `Judge Wagenbach ruled that the statement was inadmissible as evidence, after Mr. Lamb's attourney argued that it was hearsay.` | `attorney` | 原书 PDF 第 1034 页印刷错误 |
| SP-16 | [x] 已修 (3 分片 5 处) | 3572 | EXAMPLE0 | `scrurrying` | `We used to hear rats and mice scrurrying around in the attic at night.` | `scurrying` | 原书 PDF 第 1036 页印刷错误 |
| SP-17 | [x] 已修 (8 分片 14 处) | 3655 | EXAMPLE0 | `obained` | `Instructions can also be obained in Braille for the visually impaired.` | `obtained` | 原书 PDF 第 1062 页印刷错误 |
| SP-18 | [x] 已修 (7 分片 12 处) | 3928 | EXAMPLE0 | `frightrened` | `Small children are often frightrened of fireworks that make a bang.` | `frightened` | 原书 PDF 第 1139 页印刷错误 |
| SP-19 | [x] 已修 (6 分片 7 处) | 4700 | EXAMPLE0 | `aggresssion` | `Low-ranking male chimpanzees eat with the dominant females, who show no aggresssion towards them.` | `aggression` | 误打三个 s |
| SP-20 | [x] 已修 (5 分片 7 处) | 4715 | THESPROPFORM0 | `chariman` | `elect somebody leader/chariman/president etc` | `chairman` | 字母颠倒 |

---

## 2. 单词粘连与漏空格

| 序号 | 状态 | 行号 | 字段 | 问题 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|---|
| SP-21 | [x] 已修 (dc1dd6d) | 2939 | GLOSS | 漏空格 | `think somethingor someone is good or bad` | `think something or someone` |
| SP-22 | [x] 已修 (dc1dd6d) | 4437 | PHRASE3 | 漏空格 | `take it out ofsb/do somebody in` | `take it out of sb/do somebody in` |

---

## 3. 冠词错误

| 序号 | 状态 | 行号 | 字段 | 错误类型 | 原文内容 | 建议修正 | 来源核实 |
|---|---|---|---|---|---|---|---|
| AR-01 | [x] 已修 (5 分片 11 处) | 1070 | EXAMPLE0 | a + 元音开头的名词 | `Even a expert would find it hard to distinguish between the original painting and the copy.` | `Even an expert` | 原书 PDF 第 314 页印刷错误 |
| AR-02 | [x] 已修 (10 分片 10 处) | 1377 | DEFINE | a + 元音开头的名词 | `used in spoken English when you are giving a example which is typical of what you mean` | `giving an example` | 原书 PDF 第 401 页印刷错误 |
| AR-03 | [x] 已修 (9 分片 9 处) | 1414 | EXAMPLE0 | a + 元音开头的名词 | `If there's a fish down there he'll catch it - he's a old pro.` | `he's an old pro` | 原书 PDF 第 413 页印刷错误 |
| AR-04 | [x] 已修 (4 分片 6 处) | 2491 | EXAMPLE1 | 冗余冠词 a only a | `Japan is mostly mountainous and has a only a relatively narrow strip of habitable land along the coasts.` | `has only a relatively narrow strip` | 原书 PDF 第 713 页印刷错误 |
| AR-05 | [x] 已修 (2 分片 3 处) | 4710 | THESPROPFORM1 | 漏 a/ | `in an friendly/angry/embarrassed etc tone` | `in a/an friendly/angry/embarrassed etc tone` | friendly 为辅音开头 |

---

## 4. 撇号与缩略词空格错误

| 序号 | 状态 | 行号 | 字段 | 问题 | 原文内容 | 建议修正 | 来源核实 |
|---|---|---|---|---|---|---|---|
| AP-01 | [x] FIXED (全词典 25 分片 37 处, commit 57a4649) | 58 | EXAMPLE1 | 撇号后空格 `He' s` | `He' s a grown man - he should be able to cook for himself!` | `He's a grown man` | 原书 PDF 第 32 页排版带空格 |
| AP-02 | [x] FIXED (全词典两批共 287 处: 代词缩写 234 处 commit 39b43bd; 名词所有格 53 处 commit db90d8b) | 4943 | EXAMPLE1 | 撇号前空格 `that 'd` | `"We're going to the beach this afternoon - want to come?" "Sure, that 'd be great."` | `that'd be great` | 原书 PDF 第 1428 页排版带空格 |

---

## 5. 短语与语法模式中的重复词

| 序号 | 状态 | 行号 | 字段 | 重复词 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|---|
| RP-01 | [x] FIXED (9 分片 11 处) | 2847 | THESPROPFORM1 | however | `however however adj/adv` | `however adj/adv` |
| RP-02 | [x] FIXED (5 分片 8 处) | 4255 | THESPROPFORM0 | taste | `taste taste adjective` | `taste adjective` |
| RP-03 | [x] FIXED (6 分片 7 处) | 4367 | THESPROPFORM0 | thing | `adjective thing thing` | `adjective thing` |
| RP-04 | [x] FIXED (3 分片 4 处) | 4369 | THESPROPFORM0 | thing | `noun thing thing` | `noun thing` |
| RP-05 | [x] FIXED (3 分片 6 处) | 4457 | THESPROPFORM0 | feel | `feel feel adjective` | `feel adjective` |

---

## 6. 释义中的语法与搭配问题

| 序号 | 状态 | 行号 | 字段 | 问题类型 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|---|
| GR-01 | [x] 已修 (8 分片 10 处) | 2058 | DEFINE | 介词错误 | `to look ill and pale, especially because you did not get enough sleep or are suffering for the effects of too much alcohol` | `suffering from the effects of too much alcohol` |
| GR-02 | [x] 已修 (7 分片 7 处) | 2403 | DEFINE | 复数 letters | `use this at the end of letter to members of your family, close friends etc` | `at the end of letters to members` |

---

## 7. 引号开闭不匹配与残缺

### 7.1 双开单闭 (`"..."'`) 混杂引号 (精选高频条目)

| 序号 | 状态 | 行号 | 字段 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|
| QM-01 | [ ] | 514 | EXAMPLE0 | `Ten new orders, all marked "URGENT'.` | `marked "URGENT".` 或 `'URGENT'.` |
| QM-02 | [ ] | 521 | EXAMPLE5 | `"Gone with the Wind' was a great movie, but it was a little long.` | `"Gone with the Wind"` 或 `'Gone with the Wind'` |
| QM-03 | [ ] | 765 | EXAMPLE0 | `There are still men who want to be in every sense, the "head of the household'.` | `"head of the household".` |
| QM-04 | [ ] | 766 | EXAMPLE1 | `The bill had been stamped "Paid in Full'.` | `"Paid in Full".` |
| QM-05 | [ ] | 843 | EXAMPLE0 | `cancel tonight's performance of "Carmen'.` | `"Carmen".` |
| QM-06 | [ ] | 874 | EXAMPLE1 | `Van Gogh's "Sunflowers' was expected to fetch more than $20 million.` | `"Sunflowers"` |
| QM-07 | [ ] | 941 | EXAMPLE0 | `"What are you snivelling about, Jake?'` | `"What are you snivelling about, Jake?"` |
| QM-08 | [ ] | 1016 | EXAMPLE1 | `different words for "you' depending on who you are talking to.` | `"you"` |
| QM-09 | [ ] | 1111 | EXAMPLE0 | `the "moonwalk' was popular for a while in the clubs...` | `"moonwalk"` |
| QM-10 | [ ] | 1395 | EXAMPLE2 | `The Japanese "f' sound does not occur in European languages.` | `"f"` |
| QM-11 | [ ] | 1443 | EXAMPLE1 | `another so-called "wonder product' that flopped...` | `"wonder product"` |
| QM-12 | [ ] | 1526 | EXAMPLE0 | `started talking about the "good old days'.` | `"good old days".` |
| QM-13 | [ ] | 1817 | EXAMPLE0 | `those classed as "category A'.` | `"category A".` |
| QM-14 | [ ] | 1988 | EXAMPLE0 | `told me I was "the right sort of person'.` | `"the right sort of person".` |
| QM-15 | [ ] | 2060 | EXAMPLE0 | `The "Meals on Wheels' service delivers food...` | `"Meals on Wheels"` |
| QM-16 | [ ] | 2090 | EXAMPLE1 | `impressive in "Henry IV' at the National Theatre.` | `"Henry IV"` |
| QM-17 | [ ] | 2102 | EXAMPLE0 | `The word "culture' embraces both artistic and sociological aspects...` | `"culture"` |
| QM-18 | [ ] | 2102 | EXAMPLE1 | `The category "kinsmen' also embraces grandparents and grandchildren.` | `"kinsmen"` |
| QM-19 | [ ] | 2102 | EXAMPLE0 | `"Heimat' is a vivid social drama spanning sixty years...` | `"Heimat"` |
| QM-20 | [ ] | 2183 | EXAMPLE2 | `Hitchcock's film "The Birds' is a brilliant psychological thriller...` | `"The Birds"` |
| QM-21 | [ ] | 2278 | EXAMPLE0 | `"Le Monde' is a newspaper designed for well-informed readers.` | `"Le Monde"` |
| QM-22 | [ ] | 2422 | EXAMPLE0 | `Let's take him to see "La Traviata'.` | `"La Traviata".` |
| QM-23 | [ ] | 2502 | EXAMPLE2 | `The long-running musical "Jesus Christ Superstar' is to close...` | `"Jesus Christ Superstar"` |
| QM-24 | [ ] | 2742 | EXAMPLE1 | `the so-called "Hitler Diaries' were forgeries.` | `"Hitler Diaries"` |
| QM-25 | [ ] | 2781 | EXAMPLE0 | `Carlos, alias "The Jackal', is wanted by police...` | `"The Jackal"` |
| QM-26 | [ ] | 3055 | EXAMPLE0 | `We're doing "The Merchant of Venice' at the local theater...` | `"The Merchant of Venice"` |
| QM-27 | [ ] | 3055 | EXAMPLE0 | `The National Theatre is presenting "King Lear' later this month.` | `"King Lear"` |
| QM-28 | [ ] | 3057 | EXAMPLE0 | `production of "Phantom of the Opera' this year.` | `"Phantom of the Opera"` |
| QM-29 | [ ] | 3082 | EXAMPLE0 | `Van Gogh's "Sunflowers' is one of the most famous pictures...` | `"Sunflowers"` |
| QM-30 | [ ] | 3594 | EXAMPLE1 | `policy of "user-friendly banking'.` | `"user-friendly banking".` |
| QM-31 | [ ] | 3615 | EXAMPLE1 | `The authors of "Superdiet' maintain you can lose pounds...` | `"Superdiet"` |
| QM-32 | [ ] | 3615 | EXAMPLE2 | `ability to do all traditional "male' jobs.` | `"male"` |
| QM-33 | [ ] | 3694 | EXAMPLE0 | `split from the rock band, "Hot City'.` | `"Hot City".` |
| QM-34 | [ ] | 3712 | EXAMPLE0 | `labelled a "nymphomaniac'.` | `"nymphomaniac".` |
| QM-35 | [ ] | 3724 | EXAMPLE1 | `The film "Tom Jones' is famous for its sexually suggestive scene.` | `"Tom Jones"` |
| QM-36 | [ ] | 3792 | EXAMPLE1 | `The exhibit, entitled "Search and Destroy', proved to be very popular.` | `"Search and Destroy"` |
| QM-37 | [ ] | 3945 | DEFINE | `to speak unclearly because you have difficulty pronouncing "s' sounds` | `"s"` |
| QM-38 | [ ] | 4003 | EXAMPLE1 | `involved an "unacceptable risk to public safety'.` | `"unacceptable risk to public safety".` |
| QM-39 | [ ] | 4071 | EXAMPLE0 | `concerns about "National Security' as an excuse...` | `"National Security"` |
| QM-40 | [ ] | 4077 | EXAMPLE0 | `the epic poem "Beowulf'` | `"Beowulf"` |
| QM-41 | [ ] | 4078 | EXAMPLE0 | `"Animal Farm' is an allegory in which the animals represent...` | `"Animal Farm"` |
| QM-42 | [ ] | 4078 | EXAMPLE0 | `best-known of Aesop's fables is "The Tortoise and the Hare'.` | `"The Tortoise and the Hare".` |
| QM-43 | [ ] | 4134 | EXAMPLE0 | `appearance on Johnny Carson's "Tonight' show in America.` | `"Tonight"` |
| QM-44 | [ ] | 4593 | EXAMPLE0 | `brought about what we now call "the economic miracle'.` | `"the economic miracle".` |
| QM-45 | [ ] | 4869 | EXAMPLE0 | `collectively known as the "Benelux' countries.` | `"Benelux"` |
| QM-46 | [ ] | 4875 | EXAMPLE1 | `Are you familiar with the phrase "the old boy network'?` | `"the old boy network"?` |
| QM-47 | [ ] | 4875 | EXAMPLE0 | `Churchill's phrase, "the end of the beginning'.` | `"the end of the beginning".` |
| QM-48 | [ ] | 4875 | EXAMPLE0 | `Who first coined the phrase "Iron Curtain'?` | `"Iron Curtain"?` |
| QM-49 | [ ] | 4875 | EXAMPLE0 | `"It'll be alright in the end' -- that was my mother's favourite expression.` | `"It'll be alright in the end"` |

### 7.2 对话引号缺失/残缺

| 序号 | 状态 | 行号 | 字段 | 问题 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|---|
| QM-50 | [ ] | 993 | EXAMPLE0 | 句首漏前引号 | `What colour are you going to paint your room?" "I can't make up my mind."` | `"What colour are you going to paint your room?" "I can't make up my mind."` |
| QM-51 | [ ] | 1993 | EXAMPLE1 | 句首漏前引号 | `Why would anyone want to kill Howard, do you think?" "It's obvious. He was a nasty piece of work."` | `"Why would anyone want to kill Howard, do you think?" "It's obvious. He was a nasty piece of work."` |
| QM-52 | [ ] | 2846 | EXAMPLE0 | 插入多余前引号 | `"Shall I give him a message from you?" "Rosalie shook her head. "No, I expect he'll be telephoning me."` | `"Shall I give him a message from you?" Rosalie shook her head. "No, I expect he'll be telephoning me."` |
| QM-53 | [ ] | 3619 | EXAMPLE1 | 引号杂糅 | `"Aha'!', he exclaimed triumphantly. "We knew you'd come".` | `"Aha!", he exclaimed triumphantly. "We knew you'd come."` |
| QM-54 | [ ] | 3702 | EXAMPLE0 | 前半句漏闭引号 | `"She's quit her job. "Seriously?"` | `"She's quit her job." "Seriously?"` |
| QM-55 | [ ] | 4334 | EXAMPLE0 | 句末漏后引号 | `"How'd his exams go?" "He breezed through - no trouble at all.` | `"How'd his exams go?" "He breezed through - no trouble at all."` |
| QM-56 | [ ] | 4376 | EXAMPLE0 | 句末漏后引号 | `"Why didn't you call me?" "The thought did cross my mind while I was shopping this afternoon, but then I forgot all about it.` | `"Why didn't you call me?" "The thought did cross my mind while I was shopping this afternoon, but then I forgot all about it."` |

---

## 8. 标点多余与异常

| 序号 | 状态 | 行号 | 字段 | 问题类型 | 原文内容 | 建议修正 |
|---|---|---|---|---|---|---|
| PU-01 | [ ] | 1889 | EXAMPLE1 | 连续两句点 `..` | `Let's ask Jean to come tonight.. It might do her good to meet some new people.` | `tonight. It might` |
| PU-02 | [ ] | 2203 | EXAMPLE0 | 句尾双句点 `..` | `Brown said his rival's comments were just sour grapes..` | `grapes.` |
| PU-03 | [ ] | 2304 | EXAMPLE0 | 句尾双句点 `..` | `The area has miles of unspoiled sandy beaches..` | `beaches.` |
| PU-04 | [ ] | 3960 | EXAMPLE1 | 逗号后紧跟句点 `,.` | `Tim's a very economical person,. He always looks around for the best buys.` | `person. He always` |
| PU-05 | [ ] | 20 | EXAMPLE0 | 完整句末漏句点 | `Marris told the police the killing was an accident` | `an accident.` |
| PU-06 | [ ] | 79 | EXAMPLE2 | 句末标点前空格 | `Four hundred years from now people will still be listening to Mozart .` | `listening to Mozart.` |
| PU-07 | [ ] | 80 | EXAMPLE0 | 句末标点前空格 | `The latest sunrise of the winter is Friday; from then on, the dark winter mornings get brighter earlier .` | `earlier.` |
| PU-08 | [ ] | 102 | EXAMPLE1 | 句末标点前空格 | `Lee agreed with Jackson that more opportunities should be created for minorities in film .` | `in film.` |
| PU-09 | [ ] | 106 | EXAMPLE0 | 句末标点前空格 | `Our policy of not making concessions to terrorists remains intact .` | `remains intact.` |
| PU-10 | [ ] | 4924 | EXAMPLE3 | 句末标点前空格 | `Helga wrote her comments neatly in pencil .` | `neatly in pencil.` |

---

## 9. 独立句子首字母小写

以下例句语义均为完整独立陈述句，且以句点结尾，但首字母为小写 (经查原书 PDF 即为小写):

| 序号 | 状态 | 行号 | 字段 | 现状 | 原文内容 | 建议修正 | 来源核实 |
|---|---|---|---|---|---|---|---|
| CA-01 | [x] 已修 (3 分片 4 处) | 1423 | EXAMPLE0 | 小写 `if` | `if you had followed my instructions, none of this would have happened.` | `If you had followed...` | 原书 PDF 第 415 页 |
| CA-02 | [x] 已修 (2 分片 4 处) | 1873 | EXAMPLE0 | 小写 `the` | `the president's political enemies were quick to denounce him.` | `The president's...` | 原书 PDF 第 540 页 |
| CA-03 | [x] 已修 (3 分片 4 处) | 4413 | EXAMPLE0 | 小写 `we'll` | `we'll pencil May 15 in as a reserve date.` | `We'll pencil...` | 原书 PDF 第 1278 页 |

---

## 10. 结构切分异常与孤立词条

| 序号 | 状态 | 行号 | 字段 | 问题描述 | 原文内容 | 建议处理方式 |
|---|---|---|---|---|---|---|
| ST-01 | [ ] | 2403 | PHRASE2 | 三个短语连在一起未拆开 | `PHRASE2@@Yours truly,/Sincerely,/Yours sincerely,` | 结构化拆分为三个独立 PHRASE，或规范化命名 |
| ST-02 | [ ] | 2286 | PHRASE0 | 孤立短语，无 DEFINE / EXAMPLE | `PHRASE0@@not know` | 确认原书版面是否漏补或将其移至恰当位置 |
