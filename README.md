# HelioCue｜科普动画生成器

**Text-to-Video for Science Education**　·　[English](README.en.md)　·　[MIT](LICENSE)

给**科普视频创作者和老师**的本地工具。输入中文讲稿，先看分镜，再用本地配音或自己的录音生成带字幕的教学视频。可单独导出课件插图，无需 API Key。

[看四个案例](#四个有声案例)　·　[两步开始](#两步开始)　·　[图解模板](#图解模板)　·　[下载最新版源码](https://github.com/lililly123789/HelioCue/archive/refs/heads/main.zip)

## 四个有声案例

点动图下载完整的中文配音视频。点分镜源码，可以直接看每句旁白对应什么画面。

| 月球上能听见喊声吗？ | 太阳升高，影子会短多少？ |
| :---: | :---: |
| [![月球上能听见喊声吗？](examples/moon.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) | [![太阳升高，影子会短多少？](examples/sun.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) |
| [有声视频 · 42s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) · [分镜源码](moon.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.srt) | [有声视频 · 32s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) · [分镜源码](sun.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.srt) |
| **冰块为什么浮在水面？** | **降噪耳机如何抵消噪声？** |
| [![冰块为什么浮在水面？](examples/ice.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) | [![降噪耳机如何抵消噪声？](examples/sound.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) |
| [有声视频 · 23s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) · [分镜源码](examples/ice.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.srt) | [有声视频 · 26s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) · [分镜源码](examples/sound.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.srt) |

四条样片使用微软晓晓合成配音（Edge TTS，需联网）。本地渲染可换用自己的录音或其他音色。动图为无声片段，视频为 720p、25 fps。另有[无需语音模型的 32 秒演示](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4)。

## 两步开始

先[安装环境](#在本机跑通第一张图)。新样例请下载上方主分支源码，早期 v0.2.1 标签不含浮冰和降噪图解。

**第一步，选一篇讲稿，看分镜。** 用 [月球讲稿](moon.txt) 试一次，再把文件名换成自己的 UTF-8 文本。

```sh
python scenes.py moon.txt 月球上的声音 > story.md
python preview.py story.md sheet.png
```

**第二步，检查并修改 story.md，再生成视频。** 在装有 Tingting 中文语音的 macOS 上执行以下命令。其他系统可以[自己录音](#自录配音)，也可以按下方用法安装 MeloTTS。

```sh
python voice.py story.md recordings
python render.py story.md recordings output.mp4
```

输出包含画面字幕的 `output.mp4` 和独立的 `output.srt`。想复现任一案例？把两条命令里的 `story.md` 换成表中的分镜文件，每个案例用单独的录音目录。

## 图解模板

| 想讲什么 | 可以直接改的例子 | 如何选择画面 |
|---|---|---|
| 振动、声波、真空和无线电 | [月球通信](moon.md) | 中文关键词自动匹配九种场景 |
| 太阳、影长、日晷、数据对比 | [日影](sun.md) · [三镜课件](examples/shadow.md) | 手写 `sun`、`dial`、`bars` 参数 |
| 密度与浮力 | [浮冰](examples/ice.md) | 手选 `float`、`volume`、`balance`、`scale` |
| 噪声与反相补偿 | [耳机](examples/sound.md) | 手选 `mic`、`inverse`、`sum`、`residual` |

这是 Python 命令行工具。也可以用 AI 辅助写稿，保存为中文纯文本后导入。自动分镜按关键词匹配，未命中的句子会显示为文字卡。浮冰和降噪采用固定示意图，改旁白时请核对画面含义。新增题材要补绘图代码。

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

### 自录配音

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

从 [scenes.py](scenes.py) 查看匹配规则和优先级，到 [space.py](space.py) 和 [diagrams.py](diagrams.py) 查看画法。图中距离、分子大小与波形用于解释原理。欢迎[提出新场景](https://github.com/lililly123789/HelioCue/issues)或按[贡献指南](CONTRIBUTING.md)提交例子和测试。

项目自有代码采用 [MIT](LICENSE) 许可。发布作品前请核对字体、音色、模型和素材的使用权限。
