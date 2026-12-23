# LLA 音频生成

## TTS 生成规则

`--gen-tts` 接受 `extracted_lla.txt`. `--section` 指定输入文件中从 1 开始的单个行号或连续行号范围 (例如 `902-911`, 包含两端). 每节完成并通过校验才继续, 失败立即停止. 没有 `PHRASE` 的 section 跳过. 安装命令和输出路径见 [README 的音频生成说明](../README.md#生成-lla-section-的音频).

### 朗读文本

朗读以 `Topic <行号>` 和标题开头, 以 `That's all for this topic.` 结尾. `PHRASE`, `THESPROPFORM` 和 `EXAMPLE` 分别读作 `Phrase`, `Pattern` 和 `Example`, 后接从 `one` 开始的英文编号. `DEFINE` 读作 `Meaning`, `GLOSS` 读作 `Note`, `VARIANT` 读作 `Also`. `24/7` 和 `1/4-inch` 分别读作 `twenty-four seven` 和 `quarter-inch`. `http://www.germany-tourism.de` 转成 `W W W dot Germany hyphen tourism dot D E`. 其余 `/` 读作 `or`.

Edge TTS 使用 `en-US-AndrewNeural`, 语速 `-20%`, 音量 `+0%`. 程序按下面的停顿边界分段请求朗读, 保留 Edge TTS 每段自带的首尾静音.

### 插入停顿

| 位置 | 插入时长 | 用途 |
| --- | ---: | --- |
| `PHRASE` + 内容结束后 | 1500 ms | 留时间复述短语, 再听释义或例句. |
| `THESPROPFORM` + 内容结束后 | 1000 ms | 留时间消化句型, 再听后续内容. |
| `EXAMPLE` + 内容结束后 | 500 ms | 在完整例句后留短暂停顿, 分隔下一项. |
| section 结束语后 | 2000 ms | 为连续播放的两个 section 留出间隔. |

程序将朗读和静音片段解码为 24 kHz 单声道 PCM, 拼接后编码为成品 MP3, 并按拼接位置调整字幕时间.

### 静音缓存

实际合成时, 程序在 `build/LLA/pause-mp3/` 检查四档 `pause-<时长>ms.mp3`. 缺失的文件由本地 FFmpeg 的 `anullsrc` 生成, 已有文件直接复用. 每次都解码并检查样本数与时长是否匹配, 以及样本值是否全为零. 解码或校验失败会终止本次生成. 删除报错指向的文件后, 下次运行会补生成.

### 段级断点续跑

每段请求完整结束, 音频解码和字幕校验通过后, 程序将 PCM 和原始字幕时间一起原子保存到 `build/LLA/segment-checkpoints/<输入文件名去掉 .txt>/<section>/<fingerprint>/`. 重启同一 section 时, 即使 `--section` 区间不同, 也直接使用有效的已完成段, 不再发请求. 文本、停顿、音色、语速、音量或缓存格式等改变后不使用旧 checkpoint; 文件损坏时重新生成该段. 断线仍按原有规则停止, 已完成段保留; 每节原有成品校验和输出路径不变. MP3 和 LRC 成功发布后清除本节 checkpoint. 首块音频等待统计只计算本次实际发起的段请求. 需要重新合成某个未完成 section 时, 可以先删除该 section 对应的 checkpoint 目录.
