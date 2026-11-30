# Packaging

`python run.py --build` merges the live shards, packs the MDX, and verifies it by read-back. Use `python run.py --test --build` to run all test suites before packaging. See the [bugfix workflow](../README.md#bugfix-workflow). The default reference is config/mdx-header.xml, a tracked text file. The config is mandatory unless --no-reference is explicit. Use a fresh --output for each accepted build.

The low-level --pack/--unpack/--verify flags below remain for diagnostics and tests. They are not the daily release workflow and do not replace its tests.

# LDOCE6enen

Windows + Git Bash 的 MDX/MDD 离线打包, 解包工具链.

## 固定版本

2026-11-08 从 PyPI 解析并下载当时最新的稳定版: mdict-utils **1.3.14**.
依赖固定为 tqdm 4.70.1, xxhash 4.0.2, colorama 0.4.6.
运行环境固定为现有 **CPython 3.14.x / Windows x64**, 不是要求升级 Python.
Python 安装程序未包含在仓库中; 换电脑需先安装同版本同架构 Python.

`tools/requirements.lock` 保存所有运行依赖的精确版本及 SHA-256; `vendor/wheels/` 保存安装包, 必须与锁文件一起提交 Git. 包内含上游许可证.
`.venv/`, `build/` 不提交. 正常初始化与打包均不联网, 不自动升级.

## Low-level Python 入口(可在 Git Bash 中使用)

```bash
cd /c/code/LDOCE6EnEn
python run.py --help
python run.py --setup

# 默认在输入文件旁生成 dictionary.mdx
python run.py --pack --file "/c/path/to/dictionary.txt"

# 默认解包到输入文件旁的 dictionary.mdx.unpacked/ 目录
python run.py --unpack --file "/c/path/to/dictionary.mdx"

# 也可明确指定输出路径
python run.py --pack --file "/c/path/to/dictionary.txt" --output "build/dictionary.mdx"
python run.py --unpack --file "build/dictionary.mdx" --output "build/unpacked"

# 单独复核源 TXT 与 MDX; 打包时已经自动执行一次校验
python run.py --verify --file "/c/path/to/dictionary.txt" --output "build/dictionary.mdx"

# 资源目录打包为 MDD(默认生成相邻的 resources.mdd)
python run.py --pack --file "/c/path/to/resources"
python run.py --unpack --file "/c/path/to/resources.mdd"
```

`--pack`, `--unpack`, `--verify`, `--setup` 四选一. `--pack` 与 `--file` 之间有空格.
解包输入扩展名为 `.mdx` 或 `.mdd`, 不是 `.md`. 归档扩展名使用小写.
资源目录名称即使含点号, 默认输出也会追加 `.mdd`, 不会截断目录名.

`run.py` 自动调用仓库内固定环境, 不需要 activate; 环境不存在会提示先运行 `--setup`, 不会擅自联网安装.
初始化仍要求 Windows x64 / Python 3.14.x; 如果 PATH 指向其他版本, 可用 `/c/Python314/python.exe run.py --setup`.
原有 `scripts/*.sh` 保留兼容, 日常操作以 `run.py` 为主.

相对路径以当前工作目录为准, 含空格或中文的路径加引号. 输入和输出均支持 Git Bash 的 `/c/path/to/yy.mdx` 路径. `run.py` 自行识别盘符路径, 即使关闭 MSYS 参数自动转换也能使用. 不强制放入仓库的 tmp 目录; 省略输出时放在输入旁边.
输入 TXT 为 UTF-8, 每条词条是词头行, 正文, 单独一行 `</>`, 最后一条也要有结束标记.
输出文件/目录已存在时拒绝覆盖; 失败返回非零退出码. 打包自动解包回读校验成功后才发布输出.

## 本项目的打包参数

修改 `config/title.html`, `config/description.html` 和 `config/build.json`, 修改记录纳入 Git.
默认标题是 LDOCE6 En-En, 描述为 `faq-index`, UTF-8, 索引块 32 KiB, 记录块 64 KiB.
其余行为来自锁定的 mdict-utils 版本, 不保证逐项等同旧 MdxBuilder 的全部开关.

## 校验范围与限制

- MDX: 比较完整词头及正文的 SHA-256, 忽略词条顺序, 统一 CRLF/LF, 保留重复词条数量和正文空白; 不是仅比较词条数.
- MDD: 比较相对路径和文件字节 SHA-256.
- 默认配置用于本项目. 解包其他词典后重打包, 如需保留其标题, 描述, 应先更新 config; 不自动继承所有原始头信息或样式表.
- 固定环境不等于 MDX 文件 MD5 固定. 上游打包器含日期等头信息; 目前不保证跨日期的字节复现, 也不保证与 MdxBuilder 输出相同.
- 自动回读需要临时磁盘空间和额外时间. Windows 临时目录用于回读, 目标目录用于暂存打包结果.
- 某些不规范 TXT(如正文末尾额外空行)可能被上游打包器改变; 回读发现差异会拒绝输出, 避免静默丢失内容.

## 验证与升级

可重复运行合成样例回归:

```bash
python tests/smoke.py .
```

覆盖中文路径, 音标, 多行 HTML, 重复词头, 链接词条, 二进制资源, 拒绝覆盖以及检测内容变化.
完整大词典的阅读器兼容性仍需在实际使用的词典软件中检查.

升级时单独建立 Git 分支, 在干净环境中解析新版本并重新下载 wheel; 更新全部版本, 哈希和 tools/toolchain.json, 运行回归及实际词典验证后再采用. 不要在日常 setup 中加入 `pip install -U`, 也不要单独修改锁文件而不更新离线包.

参考: https://github.com/liuyug/mdict-utils

## 参照原版头信息打包

```bash
python run.py --pack \
  --file "build/2024/LongmanDictionaryOfContemporaryEnglish6thEnEn.txt" \
  --reference "build/2024/LongmanDictionaryOfContemporaryEnglish6thEnEn.mdx" \
  --output "build/repacked-reference.mdx"
```

`--reference` 沿用原版头信息, 但 CreationDate 改为version.txt 中的固定版本日期(例如 2026-11-10), 并重新计算头长度及校验和. 其他 XML 字段及其拼写, 顺序保持原样, 包括标题, 描述, Compact/Compat, DataSourceFormat, StripKey 等; 覆盖 config 中的标题, 描述. 原版 Encrypted=2 时, 会实际加密新生成的关键词索引, 不是只改标签. 原文件只读.

目前限定 MDX 2.0, UTF-8, HTML, 无 StyleSheet, Compact/Compat=No, StripKey=Yes, KeyCaseSensitive=No, 支持 Encrypted=No/0/2; 其他参考类型明确拒绝, 不伪造不支持的格式.

打包后仍执行完整正文回读, 并报告原版与新版 MD5, `binary_identical`. 除创建日期外的头信息一致不等于完整文件一致; 压缩流, 排序等仍由固定版 mdict-utils 生成. 未指定 --reference 时也使用 version.txt 设置 CreationDate, 其他字段保持打包器生成的值.

参考模式回归测试: .venv/Scripts/python.exe tests/reference.py(须使用固定环境).

## Short deployment names

Default build output: `build/LDOCE6EnEn_vYYYY.MM.DD/LDOCE6EnEn.mdx`, using the fixed date in root version.txt, with the merged `LDOCE6EnEn.txt` and `LDOCE6EnEn.css`, `.js`, `.jpg` next to it. For example, the directory for version 2026.11.10 is `build/LDOCE6EnEn_v2026.11.10/`. Another build of the same version refuses to overwrite existing MDX/TXT files. Explicit --output paths are unchanged.
After successful packing, read-back and resource copying, --build prints binary MD5 lines (`hash *path`) for all files in the output directory, recursively and sorted by path. Files are hashed as streams, including large TXT or MDD files. No checksum summary is printed after a failed pack or resource copy.
The complete --build command is also logged to `build/log_vYYYY.MM.DD.txt` as UTF-8 output, including child-process stdout/stderr and the final exit code. Each new attempt overwrites the same-version log; terminal output and the command's exit status are preserved. With a valid version.txt, this also records argument errors and failed tests/builds. An invalid version.txt fails before a versioned log can be opened. Other commands such as --test do not create this build log. Log filenames use the release date from version.txt, matching the default output folder; log headers retain the actual run timestamp. After printing MD5 values, --build verifies the inventory and hashes of output files whose names start with the MDX stem, such as `LDOCE6EnEn*`, against root md5.txt. A mismatch fails without replacing the accepted snapshot. Use --build --update-md5 to accept a reviewed change after successful read-back. Add --test to require the tests to pass before packing; use a fresh --output if artifacts already exist. Snapshot paths are relative to the output directory, not its versioned parent.
Copy the external MDD next to the MDX as `LDOCE6EnEn.mdd`. It is not copied automatically; if already present before the build, its MD5 is included. Keep its internal audio/image paths unchanged; no MDD repack is needed for this filename change. `config/mdd.json` records the expected size and SHA-256. MDD files and extracted resources are not tracked by Git.
The original archive under `build/2024/` and historical baseline metadata retain their original names.
