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
Every --build also saves its complete stdout/stderr, including tests, packing and errors, to `build/log_v.YYYY.MM.DD.txt` while displaying it in the terminal. For example: `build/log_v.2026.11.10.txt`. A new attempt on the same day overwrites that day's log, even if the attempt fails. After printing MD5 values, --build compares every output file with the tracked root md5.txt. Changed, missing or extra files fail the command without changing md5.txt.
Merge is internal, not a CLI command. Tests and read-back cannot guarantee semantic correctness or reader rendering. Inspect the affected entries in the reader before accepting the fix.

## Resources

dictionary/resources/ holds LDOCE6EnEn.css, .js and .jpg (cover). The CSS/JS filenames must match the references in the entry bodies. After a successful build, every file there is copied next to the MDX with the same name and relative path. A missing directory or a differing destination resource stops the build before merging. Identical resources can be reused. The MDD (audio, images) is not tracked by Git. Place LDOCE6EnEn.mdd next to LDOCE6EnEn.mdx when deploying. Its size and SHA-256 are recorded in config/mdd.json. Do not rename internal resource paths or extract the archive into Git. Keep a separate backup of the MDD.

## TODO

Prioritize content bugs. Defer formatting-only issues; record newly found formatting issues here without changing the corpus.

- [ ] Rule 69: remove the leading `/` immediately after `<span class="lexvar">`.
  - Historical local changelog: 3,358 replacements, not included in the 2024.02.02 release. Recount against the current corpus before applying.
  - Example: `<span class="lexvar">/center on</span>` becomes `<span class="lexvar">center on</span>`.
  - Deferred display/punctuation cleanup. Check surrounding separators and reader rendering before bulk repair; do not remove slashes elsewhere.

- [ ] Investigate and clean up trailing space in class="verb_form " in verb tables
  - Context: In entries with verb inflection tables (e.g., r000078 abase, r000079 abate), `<span class="verb_form ">` contains an extra trailing space in most tense rows (e.g., `<span class="verb_form ">abased</span>`), whereas Future Simple has `<span class="verb_form">abase</span>` without trailing space.
  - Scope: Across verb table templates in the corpus.
  - Note: Needs corpus-wide analysis, baseline scope check, and CSS impact check before bulk repair.

## Version date

`version.txt` is tracked in Git and contains one date, for example `2026.11.10`. It controls the output folder version and MDX CreationDate (`2026-11-10`). Logs still use the actual run date. Missing, malformed or impossible version dates fail the build, including builds with explicit --output.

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
