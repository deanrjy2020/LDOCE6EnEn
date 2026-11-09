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

打包保持自动回读校验和拒绝覆盖. 参考模式创建日期为打包当天, 其他支持的头字段和索引加密模式沿用原版. 不保证原版 MD5 复现.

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
Header settings come from the tracked text file config/mdx-header.xml. The original MDX and merged TXT are not needed for daily builds. A missing header config is an error; --no-reference explicitly opts out. CreationDate uses today's date.
Default output folder is build/LDOCE6EnEn/. It holds LongmanDictionaryOfContemporaryEnglish6thEnEn.mdx, the merged .txt with the same name, and the resources below. Existing files (MDX or TXT) are protected; move the previous result away or choose a new --output, for example `python run.py --build --output build/fix-002.mdx` (TXT: build/fix-002.txt).
Merge is internal, not a CLI command. Tests and read-back cannot guarantee semantic correctness or reader rendering. Inspect the affected entries in the reader before accepting the fix.

## Resources

dictionary/resources/ holds LongmanDictionaryOfContemporaryEnglish6thEnEn.css, .js and .jpg (cover). The entries hardcode the css/js file names, so they cannot change. After a successful build, every file there is copied next to the MDX with the same name and relative path. A missing directory or an existing destination file stops the build before merging. The MDD (audio, images) is not in the repository; place it next to the MDX when deploying.

## TODO

- [ ] Investigate and clean up trailing space in class="verb_form " in verb tables
  - Context: In entries with verb inflection tables (e.g., r000078 abase, r000079 abate), `<span class="verb_form ">` contains an extra trailing space in most tense rows (e.g., `<span class="verb_form ">abased</span>`), whereas Future Simple has `<span class="verb_form">abase</span>` without trailing space.
  - Scope: Across verb table templates in the corpus.
  - Note: Needs corpus-wide analysis, baseline scope check, and CSS impact check before bulk repair.

- [ ] Rename output files from LongmanDictionaryOfContemporaryEnglish6thEnEn.* to a shorter name (later)
  - Context: Every record hardcodes LongmanDictionaryOfContemporaryEnglish6thEnEn.css and .js (e.g. <link href=...> and <script src=...>), so the build output uses this name for mdx, txt, css, js and jpg. dictionary/resources/ holds the same names and build copies them as is.
  - Scope: Changing the css/js names means editing the link/script tags in all 52,746 records (bodies), plus the file names in dictionary/resources/ and DEFAULT_BUILD_OUTPUT in run.py.
  - Note: Needs corpus-wide analysis, baseline scope check, and a reader check before a bulk edit. Also check the MDD, in case it contains files under the old names.
