# LLA 音频生成

## TTS 生成规则

`--gen-tts` 接受 `extracted_lla.txt`. `--section` 指定输入文件中从 1 开始的单个行号或连续行号范围 (例如 `902-911`, 包含两端). 每节完成并通过校验才继续, 失败立即停止. 没有 `PHRASE` 的 section 跳过. 安装命令和输出路径见 [README 的音频生成说明](../README.md#生成-lla-section-的音频).

### 朗读文本

朗读以 `Topic <行号>` 和标题开头, 以 `That's all for this topic.` 结尾. `PHRASE`, `THESPROPFORM` 和 `EXAMPLE` 分别读作 `Phrase`, `Pattern` 和 `Example`, 后接从 `one` 开始的英文编号. `DEFINE` 读作 `Meaning`, `GLOSS` 读作 `Note`, `VARIANT` 读作 `Also`. `24/7` 和 `1/4-inch` 分别读作 `twenty-four seven` 和 `quarter-inch`. `http://www.germany-tourism.de` 转成 `W W W dot Germany hyphen tourism dot D E`. 其余 `/` 读作 `or`.

Edge TTS 使用 `en-US-AndrewNeural`, 语速 `-20%`, 音量 `+0%`. 程序按下面的停顿边界分段请求朗读, 保留 Edge TTS 每段自带的首尾静音.

### 插入停顿

| 位置 | Edge | Azure | 用途 |
| --- | ---: | ---: | --- |
| `PHRASE` + 内容结束后 | 1500 ms | 2140 ms | 留时间复述短语, 再听释义或例句. |
| `THESPROPFORM` + 内容结束后 | 1000 ms | 1640 ms | 留时间消化句型, 再听后续内容. |
| `EXAMPLE` + 内容结束后 | 500 ms | 675 ms | 在完整例句后留短暂停顿, 分隔下一项. |
| section 结束语后 | 2000 ms | 2000 ms | 为连续播放的两个 section 留出间隔. |

Edge 将朗读和静音片段解码为 24 kHz 单声道 PCM, 拼接后编码成品 MP3, 并按拼接位置调整字幕时间. Azure 通过 SSML 插入停顿, 直接使用服务返回的字幕时间戳. 其他标记和标点保留自然停顿, 不另外插入固定时长.

### Edge 静音缓存

实际合成时, 程序在 `build/LLA/pause-mp3/` 检查四档 `pause-<时长>ms.mp3`. 缺失的文件由本地 FFmpeg 的 `anullsrc` 生成, 已有文件直接复用. 每次都解码并检查样本数与时长是否匹配, 以及样本值是否全为零. 解码或校验失败会终止本次生成. 删除报错指向的文件后, 下次运行会补生成.

### 段级断点续跑

Edge 每段请求完整结束, 音频解码和字幕校验通过后, 程序将 PCM 和原始字幕时间一起原子保存到 `build/LLA/segment-checkpoints/<输入文件名去掉 .txt>/<section>/<fingerprint>/`. 重启同一 section 时, 即使 `--section` 区间不同, 也直接使用有效的已完成段, 不再发请求. 文本、停顿、音色、语速、音量或缓存格式等改变后不使用旧 checkpoint; 文件损坏时重新生成该段. 断线仍按原有规则停止, 已完成段保留; 每节原有成品校验和输出路径不变. MP3 和 LRC 成功发布后清除本节 checkpoint. 首块音频等待统计只计算本次实际发起的段请求. 需要重新合成某个未完成 section 时, 可以先删除该 section 对应的 checkpoint 目录.


### Azure Speech (optional)

Edge remains the default. Use `--tts-provider azure` to send one SSML request
per section using the official Azure Speech SDK. The same Andrew voice, rate,
volume are used. Azure has provider-specific pauses to match the existing Edge
recordings: Example 675 ms, Pattern 1640 ms, Phrase 2140 ms, section footer
2000 ms. Edge keeps 500/1000/1500/2000 ms. Azure inserts the
breaks and returns subtitle timestamps; no local segment concatenation is used.

#### Linux setup and usage

Install the SDK into a virtual environment, not into the externally managed
system Python. For a new Linux setup:

```bash
mkdir -p ~/.config/lla-tts
python -m venv --system-site-packages ~/.config/lla-tts/azure-venv
source ~/.config/lla-tts/azure-venv/bin/activate
python -m pip install azure-cognitiveservices-speech edge-tts
```

If Python reports that `ensurepip` or venv support is missing, install the
distribution's `python3-venv` package first rather than overriding PEP 668.
On Lenovo-Z41 the Azure virtual environment is already installed; do not
repeat installation. If the venv was created without pip, use the repository
environment's pip with `--python ~/.config/lla-tts/azure-venv/bin/python`.

Create a private file `~/.config/lla-tts/azure.env` with these two exported
variables (replace the placeholder privately; never commit or print the actual key):

```bash
export SPEECH_KEY='<your Azure Speech key>'
export SPEECH_REGION=westus2
```

Set its permissions to `chmod 600 ~/.config/lla-tts/azure.env`.
Use the resource's actual region if different. In each new Linux terminal:

```bash
cd ~/code/LDOCE6EnEn
source ~/.config/lla-tts/azure.env
source ~/.config/lla-tts/azure-venv/bin/activate
python run.py --gen-tts dictionary/lla/extracted_lla.txt --section 961-970 --tts-provider azure
```

Alternatively, invoke `~/.config/lla-tts/azure-venv/bin/python` directly
rather than activating the environment. Exit an activated venv with
`deactivate`. If the SDK is missing, verify the selected Python rather than
installing globally:

```bash
python -c "import azure.cognitiveservices.speech as speech; print(speech.__version__)"
```

On Windows, install the Azure Speech SDK and edge-tts in the Python environment
used for the script and set `SPEECH_KEY` and `SPEECH_REGION` privately as user
environment variables. Do not add credentials to the repository.

Azure uses `build/LLA-azure/` for MP3/LRC and verification reports; existing
Edge files and checkpoints under `build/LLA/` are unchanged. The service
limits one real-time request to 10 minutes of audio and 64 KB of SSML.
If a request or final MP3/LRC validation fails, stop without publishing
partial files. Rerun the whole section explicitly; Azure has no segment
checkpoints. Review the resource tier, credit, and usage before large runs.
The Free (F0) real-time limit is 20 requests per 60 seconds and the monthly
free character allowance is 500,000; do not submit requests above the limit.
The default range batch pause is 60 seconds every 10 sections, unless overridden.
