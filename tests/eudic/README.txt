欧路词典渲染测试

这套测试在同一个欧路窗口里连续查词和点击链接. 本地和 GitHub Actions
都会读取 test_cases/ 中匹配 test_*.json 的场景文件. 脚本按文件名升序合并步骤,
每个文件里的步骤保留原来的顺序.

场景覆盖短语动词卡片, 普通释义和例句, bank 的名词和动词切换,
cross-reference, 义项 anchor, 展开和折叠, 音标, CSS, 以及含连字符,
撇号和空格的查词. 本地还测试发音输出和图片放大.
测试开始时, 脚本将欧路窗口设为 974 x 1040 的逻辑尺寸, 按当前窗口 DPI 换算为实际像素.
每次查词后, 脚本在左侧词典列表选择 LDOCE6 En-En.
每一步都会核对搜索框和结果页, 只在 LDOCE6 En-En 区块内检查内容.
断言通过后截图.
断言超时会报告失败. 诊断截图存放在 stages/.


增加或删除测试项

短语动词测试在 test_cases/test_phrasal_verb.json. 词性导航测试在
test_cases/test_part_of_speech_navigation.json. 其他测试在 test_cases/test_basic.json.
可以编辑现有文件, 也可以把新的 test_*.json 场景文件放在 test_cases/.
每个文件是一个 JSON 数组. 数组里每个 { ... } 可以是一个步骤,
也可以是带 steps 数组的一组步骤. 组的 disabled 字段设为 true 时,
脚本跳过这组步骤, 继续运行同一文件里的其他步骤.
脚本从上到下执行. 一组测试通常先写一步 search, 再写一步或多步 click.
添加时可以复制现有的一组再改文字. 删除一组时, 一起删掉它的查词和点击步骤.
相邻步骤之间用逗号分隔, 最后一步后面不加逗号.

  action      search 表示查词, click 表示点击结果页里的元素, back 表示历史返回.
  text        要输入的查词文字或要点击的元素名称.
  entry       执行后预期的词条名, 脚本会核对搜索框和结果页.
  visible     结果区域里必须可见的一项文字或多项文字的数组.
  visibleText 同一步还要检查正文时使用. 数组里的每项都按 Text 查找.
  hidden      结果区域里必须不可见的文字数组.
  before      click 可选. 用 visible 和 hidden 指定点击前的正文状态.
              脚本在点击前检查这些条件.
  resultType  可选 Text, Hyperlink 或 Image. search 默认 Hyperlink,
              back 默认 Hyperlink, click 默认 Text.
  clickType   要点击的元素类型, 默认 Hyperlink. 单击正文按钮用 Text.
  label       为无名称图标或图片提供报告中的名称.
  minimumHeight / clickMinimumHeight
              图片可用空名称, 并按 UI Automation 的像素高度选择或检查.
  imageGrows  点击后检查图片高度至少是点击前的 1.25 倍.
  localOnly   仅本地运行需要 MDD 的步骤.
  audio       点击后检查 Eudic 或其 Qt WebEngine 子进程的音频输出.

例如, 查 get off 后应看到 get off phrasal verb at get 这条链接.
点它之后, entry 应为 get, visible 应为 get off.


Local run

1. 安装欧路, 导入并启用要测的 LDOCE6 词典. 在 MDX 旁放好 MDD,
   保持 Windows 默认播放设备可用.
2. 在仓库根目录用 Git Bash 运行

       python run.py --eudic-test

   如果欧路装在自定义位置, 加 --eudic-exe 参数

       python run.py --eudic-test --eudic-exe 'C:/path/to/eudic.exe'

3. 到 build/eudic-local/navigation/ 查看 PNG 和 summary.json. 以本次
   summary.json 中列出的截图为准.

Local run 直接用本机已安装的欧路和已启用的词典运行导航测试.
跳过 --test, 构建、安装和词典文件复制. 保持现有 Windows 桌面分辨率和 DPI 设置.
脚本仍按当前 DPI 调整欧路窗口. 本地也执行三个依赖 MDD 的 localOnly 步骤,
检查 o'clock 英式发音、apple 插图显示和放大. 截图和摘要保存在本地, 没有录屏或上传.
运行时请保持 Windows 桌面解锁. 测试结束后可以在欧路窗口查看跳转结果.


启用 sleep 和 hand 的词性导航

sleep 是正常跳转的对照. hand 在 Windows 欧路曾复现点击词性按钮后页面
停在原位. 两个用例在 test_cases/test_part_of_speech_navigation.json
中默认停用. 欧路修复后, 把该文件的 "disabled": true 改为 "disabled": false,
常规测试就会加载这两个用例.


Regular run 和 triggered run

Regular run 每天在 17:00 UTC 定时开始, 运行 python run.py --test --build.
Triggered run 由 Actions > Eudic render test > Run workflow 手动触发,
也会在 push 涉及 dictionary/, tests/eudic/ 或 workflow 文件时触发.
它运行 python run.py --build. 两种 CI 运行只差 --test.

两种 CI 运行都准备构建环境、构建并读回校验 MDX、设置并读回确认
1920 x 1080 的 Windows 桌面分辨率. 之后安装 EUDIC_VERSION 指定的欧路版本,
部署词典及资源, 录制全桌面并运行导航测试. CI 没有本地 MDD, 所以跳过
三个 localOnly 步骤. 音标、CSS 和 JavaScript 检查仍在 CI 中运行.

在 Actions 的 Summary 查看结果. Artifacts 中的 eudic-screenshots-<run number>
包含 PNG 和 JSON, 保留 30 天. eudic-recording-<run number> 保留 1 天.
