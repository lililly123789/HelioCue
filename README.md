# HelioCue · 中文科普动画生成器 / Text to Animated Explainers

[English guide](README.en.md) · [贡献指南](CONTRIBUTING.md) · [MIT](LICENSE)

把中文纯文本转成带旁白、同步字幕和程序动画的 MP4。默认本地处理。当前动画包专注声音传播和月面通信，其他主题可使用文字卡或手写 Markdown 分镜。

![月球通信九镜动画，三倍速静音预览](example.gif)

[下载完整无旁白演示 · 32 秒 · MP4](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4)

## 0.2.1 · 跑通第一个例子

安装下列依赖后，用 `python demo.py` 生成无旁白示范影片（含两声合成提示音）、同步字幕和首页动图。需要 FFmpeg（含 libx264），无需下载语音模型。输出目录为当前工作目录，程序会覆盖 example.mp4、example.srt 和 example.gif。

### 只看分镜

Local, rule-based science animation toolkit. Preview Markdown storyboards with Pillow and a Chinese font. No speech model, account or FFmpeg is required for still previews.

准备 Python 3.12 和中文字体。若没有自动找到字体，设置 CJK_FONT 指向本机字体文件。以下命令在项目根目录执行。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python preview.py moon.md sheet.png
python preview.py sun.md shadows.png
python -m unittest
```

![九格分镜示例](sample.png)

每镜截取一张图，每句按两秒估时，最多 48 镜。可编辑 Markdown 再运行，覆盖同名 PNG。实际成片时长取决于音频。欢迎贡献独立的图解规则、示例和测试。请核对图解的科学假设，避免提交未获授权的素材。

## 0.2 版 · 从纯文本生成短片

推荐 Python 3.12、FFmpeg、中文字体。先按下文安装基础依赖。macOS 可直接运行：

```sh
python make_video.py moon.txt demo.mp4 --title 月球上的声音
```

使用本地神经配音时，先下载并解压 [sherpa-onnx 中文 MeloTTS 模型](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-melo-tts-zh_en.tar.bz2) 到项目外的上级目录。模型及音频不包含在源码包内。

```sh
python -m pip install sherpa-onnx==2.0.4 numpy
python make_video.py moon.txt demo.mp4 --title 月球上的声音 --model ../vits-melo-tts-zh_en
```

输出同名 .md、.srt、.mp4，已有同名文件会被覆盖。需要手工调整时，可先执行：

```sh
python scenes.py moon.txt 月球上的声音 > edited.md
# 在此编辑分镜，随后合成
python neural.py edited.md speech ../vits-melo-tts-zh_en
python render.py edited.md speech edited.mp4
```

scenes.py 使用按优先级排列的关键词规则，无需语言模型。相邻同类句子合并，陌生概念回退至文字。space.py 实现九种动画模式，画面是原理示意，距离、时间、分子大小及电磁波形均非实测比例。添加新主题时需要扩展规则和绘图函数。示范音由程序合成，画面波形仅作示意。公开传播前请核对模型和音色授权，MIT 仅适用于本项目自有源码。


用 Markdown 编排中文讲解短片。每行旁白对应一段录音，按录音时长排帧并生成同步 SRT。示例用几何计算驱动太阳、影子和角度读数。默认离线运行，无需 API Key。

## 在 macOS 复现样片

需要 Python 3.9+、带 libx264 的 FFmpeg、系统中文语音 Tingting 和中文字体。在解压后的项目目录运行以下命令。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python voice.py sun.md recordings
python render.py sun.md recordings demo.mp4
open demo.mp4
python -m unittest
```

输出为 1280×720、25 fps 的 demo.mp4 和同名字幕。视频已经带字幕，播放时无需再加载 SRT。重新渲染会覆盖指定输出。同一录音目录每次生成会覆盖同编号语音，给不同项目用不同目录。

## 换成自己的内容

把中文文案存为 article.txt，执行 `python plan.py article.txt > story.md`。默认按中文标点切分，每三行组成一镜。可选用本机已有的 Ollama 模型，执行 `python plan.py article.txt 模型名 > story.md` 生成标题。此项会把正文发送给本机 127.0.0.1:11434，请自行确认服务和模型在本地运行。检查标题与断句，再用 story.md 替换上面两条生成命令里的 sun.md。改了旁白顺序或内容后请重新生成语音。

一行一级标题为片名，二级标题为镜头。默认显示文字卡，图解由作者指定。示例如下。

```md
# 小实验
## 三杯水 | bars 1 2 3
三只杯子里的水量，依次是一份、两份和三份。
## 光线变陡 | sun 25 45
观察影子怎样缩短。
## 春分时的影子 | dial
在平地上竖起一根杆子，逐小时记录影子尖端。
```

- bars 接受 2 至 6 个正数，按最大值归一化。
- sun 接受起止角度 20 至 75 度，竖杆一米，水平地面。影长等于杆高除以高度角的正切。示例角度用于比较，未模拟特定地点的全天日照。
- dial 是北纬 35 度、太阳赤纬为零时的理想化俯视演示，使用当地太阳时。
- voice.py 使用系统 say，可通过 VOICE 环境变量指定语音。其他平台跳过此步，按旁白顺序提供 000.wav、001.wav 等单声道或立体声文件，也支持 mp3、aiff、m4a。用 CJK_FONT 指向可用的中文字体文件。当前仅在 macOS 实测。
- 开源包仅含代码和示例文本，不分发字体、语音、模型或 FFmpeg。发布生成物之前请核实所选语音、字体与素材的使用权限。
