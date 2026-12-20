# HelioCue · 中文科普动画生成器

**把中文讲稿变成可编辑的分镜、动画视频和同步字幕。** 在本机用 Python 运行，做第一张分镜图只需 Pillow 和中文字体，无需账号或 API Key。

[English · Text to Video](README.en.md) · [下载 32 秒示范片](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4) · [下载源码](https://github.com/lililly123789/HelioCue/archive/refs/heads/main.zip) · [MIT 许可](LICENSE)

**在月球上，离你一步远的人能听见你喊话吗？** 下面这段动画从音箱振动讲到宇航员用无线电通话。打开[原始讲稿](moon.txt)和[九镜分镜](moon.md)，就能对照每句话用了什么画面。

![月球上的声音，九个镜头的三倍速动图](example.gif)

## 什么情况下用得上？

| 你想做什么 | 从哪里开始 | 能拿到什么 |
| --- | --- | --- |
| 给物理课做一组能改参数的插图 | 改[影长实验](examples/shadow.md)中的角度和数值 | 三幅并排的讲解图，适合放进课件 |
| 把科普讲稿做成短片 | 用[月球示例](moon.txt)试关键词分镜，再修改镜头 | Markdown 分镜、带中文字幕的 720p MP4 和独立 SRT |
| 已有自己的讲解录音，想省掉逐句对字幕的时间 | 按旁白顺序放入录音，运行渲染器 | 根据实际录音长度安排的画面和字幕 |

**先看题材是否合适。** v0.2.1 是命令行工具。内置九种声音传播与月面通信动画，由中文关键词匹配。日影、日晷和柱状图可手动指定。没有匹配规则的句子会显示为文字卡，其他题材的专属动画需要自己扩展。

## 试试看，改两行就能做一组图解

一米高的竖杆立在水平地面上。太阳高度角从 45° 升到 60°，影长会减少一半吗？

![三镜对比，影长从一米缩短到约五十八厘米](examples/shadow.png)

下面就是[这张图的完整源文件](examples/shadow.md)。竖线后是图解类型和参数，下一行是旁白。

```md
# 一米高的杆子，影子有多长？
## 先猜一猜 | sun 25 45
太阳升到四十五度，影子有多长？
## 再升高十五度 | sun 45 60
太阳升到六十度，影子还剩约五十八厘米。
## 对比影长（厘米） | bars 100 58
左边是四十五度，右边是六十度。
```

`sun` 根据角度计算影长。`bars` 显示手填数据。换角度时，记得同时修改旁白和柱状图数值。

## 在本机跑通第一张图

准备 Python 3.12 和中文字体。下载并解压源码后，在项目根目录运行以下命令。已在 macOS 测试。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python preview.py examples/shadow.md shadows.png
```

打开生成的 `shadows.png` 就能检查效果。Windows 可用 `.venv\Scripts\python.exe` 代替激活后的 `python`。若找不到中文字体，请把环境变量 `CJK_FONT` 设为本机中文字体文件的绝对路径。

## 想要视频？从下面选一种方式

先安装包含 libx264 的 FFmpeg，确认在终端能运行 `ffmpeg -version`。下面的命令会覆盖同名输出。

### 1. 先复现首页演示

```sh
python demo.py
```

生成 `example.mp4`、`example.srt` 和三倍速的 `example.gif`。影片无旁白，音箱镜头含两声音效。无需语音模型。

### 2. 换成自己的讲稿和系统配音

在 macOS 上安装系统中文语音 Tingting。把 UTF-8 中文讲稿保存为 `article.txt`，或先用自带的 `moon.txt`。

```sh
python make_video.py moon.txt narrated.mp4 --title 月球上的声音
```

同时生成可编辑的 `narrated.md` 和 `narrated.srt`。视频为 1280×720、25 fps，画面已有字幕。

### 3. 自己配音，先看分镜再合成

```sh
python scenes.py moon.txt 月球上的声音 > edited.md
python preview.py edited.md sheet.png
```

核对 [九镜预览](sample.png)，编辑分镜。每个非空旁白行配一段录音，标题行不计。从 `recordings/000.wav`、`recordings/001.wav` 开始，支持 WAV、AIFF、M4A、MP3。每个编号只留一个音频文件。调整文案顺序后同步调整录音编号。

```sh
python render.py edited.md recordings output.mp4
```

<details>
<summary>更多用法 · 日晷、系统语音、本地神经配音和 Ollama</summary>

- [日影和日晷示例](sun.md)中，`sun` 支持 20° 到 75°。`dial` 模拟北纬 35°、太阳赤纬为零时的当地太阳时。`bars` 支持 2 至 6 个正数，每个值不超过 9999。
- 预览图按每句两秒估时，每镜截一帧，最多 48 镜。实际成片按音频时长排帧。
- macOS 可用 `python voice.py sun.md recordings` 生成录音，再用 `python render.py sun.md recordings sun.mp4` 合成。可通过 `VOICE` 选择系统语音。不同项目请分开使用录音目录。
- 可选用[中文 MeloTTS](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-melo-tts-zh_en.tar.bz2)。将模型解压到项目上级目录，再运行以下命令。

```sh
python -m pip install sherpa-onnx==2.0.4 numpy
python make_video.py moon.txt voiced.mp4 --title 月球上的声音 --model ../vits-melo-tts-zh_en
```

- 用 `python plan.py article.txt > story.md` 将其他稿件按句分组。附加模型名会把文案发送给本机 127.0.0.1:11434 上的 Ollama 生成小标题。

</details>

## 增加新的图解

从 [scenes.py](scenes.py) 查看匹配规则和优先级，到 [space.py](space.py) 查看画法。图中距离、分子大小与波形用于解释原理。欢迎[提出新场景](https://github.com/lililly123789/HelioCue/issues)或按[贡献指南](CONTRIBUTING.md)提交例子和测试。

项目自有代码采用 [MIT](LICENSE) 许可。发布作品前请核对字体、音色、模型和素材的使用权限。
