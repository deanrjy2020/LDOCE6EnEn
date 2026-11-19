extracted_lla.txt就是python run.py extract-lla得到的build里面的txt文件, 以这个one-section-one-line格式为准, 已经对比过, 和以前自己手动提取的一样, 其他格式仅作参考
如要多行阅读, 用正则替换: (@@.*?@@) -> \n\1

解析里面LDOCE6里面的LLA
keyword - 866个
    section - 整本LLA一共有4953个section
    heading - 每个section一个标题
        phrase - 每个section平均4.46个phrase
        define - 一个对phrase的解释/定义
            subphrase - 也可以叫collocation/form/thespropform
                example - 若干

======================================================================
Longman Language Activator (LLA) Statistics:
----------------------------------------------------------------------
[Section Occurrences in MDX]
  Dictionary entries with LLA : 11,998
  Total section occurrences   : 32,623
  Unique sections (topics)    : 4,953
  Avg appearances per section : 32623 / 4953 = 6.59 times (range: 1 - 29)

[Unique Content Breakdown]
  Total phrases               : 22,068
  Avg phrases per section     : 22068 / 4953 = 4.46 (range: 1 - 14)
  Total examples              : 59,050
  Avg examples per section    : 59050 / 4953 = 11.92 (range: 0 - 77)
  Avg examples per phrase     : 59050 / 22068 = 2.68
  Total definitions           : 20,681 (avg 20681 / 22068 = 0.94 / phrase)
  Total grammatical patterns  : 18,239
  Total variants              : 1,183
  Total glosses               : 3,318
======================================================================
