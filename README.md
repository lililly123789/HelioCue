# HelioCue

面向理科科普与教学场景的本地确定性图解视频 / 课件生成工具。基于 Python 与 FFmpeg，从中文讲稿或结构化 Markdown 分镜生成静态分镜预览图、720p 有声视频与同步 `.srt` 字幕，无需调用云端视频生成 API。

[示例预览](#在线示例) · [适用范围](#适用场景与当前边界) · [AI 协作](#与常用-ai-工具的协作方式) · [快速开始](#快速开始) · [配音方案](#配音方案对照表) · [进阶选项](#进阶选项) · [English](README.en.md) · MIT License

## 核心特性

- **确定性图解渲染**：分镜结构、参数、旁白与字幕均以纯文本 Markdown 管理，便于版本对比与复现，不依赖随机抽卡式画面生成。
- **先预览，后合成**：支持先导出静态分镜图核对每镜图文对应关系，再进入配音与视频合成。
- **课件与视频双输出**：可单独导出教学插图（PNG），也可合成为 1280×720、25 fps、带内嵌字幕的视频（MP4）及独立字幕文件（SRT）。
- **无强制云端依赖**：本地核心渲染流程无需 API Key，支持系统语音、自录音频或可选本地神经配音模型。

## 在线示例

动图为无声片段，实际输出视频为 720p、25 fps，附同步 `.srt` 字幕（四条官方案例样片的中文配音使用联网 Edge TTS 微软晓晓音色生成；本地渲染可切换下方任意配音方案）。

| 月球上能听见喊声吗？（42s） | 太阳升高，影子会短多少？（32s） |
| --- | --- |
| [![月球上能听见喊声吗？](examples/moon.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) | [![太阳升高，影子会短多少？](examples/sun.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) |
| [有声视频 · 42s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) · [分镜源码](moon.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.srt) | [有声视频 · 32s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) · [分镜源码](sun.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.srt) |
| **冰块为什么浮在水面？（23s）** | **降噪耳机如何抵消噪声？（26s）** |
| [![冰块为什么浮在水面？](examples/ice.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) | [![降噪耳机如何抵消噪声？](examples/sound.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) |
| [有声视频 · 23s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) · [分镜源码](examples/ice.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.srt) | [有声视频 · 26s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) · [分镜源码](examples/sound.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.srt) |

静态分镜示例（三镜对比，影长从 1 米缩短至约 58 厘米）：

![三镜对比，影长从一米缩短到约五十八厘米](examples/shadow.png)

[这张图的完整源文件](examples/shadow.md) · [无需语音模型的 32 秒演示](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4)

> 另有无需语音模型的 32 秒本地演示，可通过 `python demo.py` 直接生成。

## 适用场景与当前边界

**适用场景**
- 理科教师、教研人员及知识类创作者制作原理说明短片与课件插图。
- 已有中文讲稿或核心物理/数据参数，希望稳定复用版式与字幕节奏的本地化工作流。

**内置图解模板与当前边界**

| 题材范围 | 对应示例 | 画面选择方式 | 当前限制 |
| --- | --- | --- | --- |
| 振动、声波、真空与无线电 | 月球通信（`moon.txt` / `moon.md`） | 中文关键词自动匹配 9 种场景 | 未命中关键词的句子回退为纯文字卡 |
| 太阳高度角、影长、日晷、柱状对比 | 日影三镜（`examples/shadow.md` / `sun.md`） | 手动指定 `sun`、`dial`、`bars` 参数 | `sun` 支持 20°–75°；`dial` 模拟北纬 35°、太阳赤纬为零；`bars` 支持 2–6 个正数（≤9999） |
| 密度与浮力 | 浮冰（`examples/ice.gif`） | 手动选择 `float`、`volume`、`balance`、`scale` | 固定示意图，修改旁白时需人工核对图文一致性 |
| 噪声与反相补偿 | 降噪耳机（`examples/sound.gif`） | 手动选择 `mic`、`inverse`、`sum`、`residual` | 固定示意图，修改旁白时需人工核对图文一致性 |

- 本项目**不是**面向任意主题的通用文本生成视频工具；新增题材需要在 `space.py` / `diagrams.py` 中补充绘图逻辑，并在 `scenes.py` 中维护匹配规则。
- `preview.py` 按每句 2 秒估时，每镜截取 1 帧（最多 48 镜）；最终成片按实际音频时长排帧。
- 图中距离、分子尺度与波形仅用于原理示意，非等比例工程仿真。

## 与常用 AI 工具的协作方式

本工具为本地 Python 命令行项目，可脱离 AI 独立使用。若希望借助 AI 提效，**无需串联多个工具，按自身习惯搭配 1 个即可**：

- **支持本地文件与命令执行的编程助手**（如 **Codex**、**WorkBuddy**、**DeepSeek Harness**）：可将本仓库目录交由助手处理，端到端完成虚拟环境配置、讲稿转分镜、参数调整与视频渲染。
- **纯对话型 AI**（如 **豆包**、**DeepSeek 网页版**）：用于起草、压缩或润色中文科普讲稿，保存为 UTF-8 纯文本（如 `article.txt`）后导入本工具。
- **不使用 AI**：直接编辑仓库自带的 `moon.txt`、`examples/shadow.md` 或新建 Markdown 分镜文件即可运行。

## 快速开始

### 1. 下载源码

推荐直接从 **`v0.3.0` Release** 或 **`main` 分支**下载源码：

```bash
git clone https://github.com/lililly123789/HelioCue.git
cd HelioCue
```

也可在右侧 Releases 页面下载 `v0.3.0` 源码包，或点击 **Code → Download ZIP** 获取 `main` 分支。

> 早期 `v0.2.1` 标签不含浮冰与降噪图解，请使用 `v0.3.0` 或更高版本。

### 2. 环境准备与依赖安装

- 基础环境：**Python 3.12** 与本机中文字体（当前已在 macOS 测试）。
- 视频导出依赖：包含 `libx264` 编码器的 **FFmpeg**（确认终端可执行 `ffmpeg -version`）。

在项目根目录创建虚拟环境并安装依赖：

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

> **Windows 与字体说明**：Windows 可使用 `.venv\Scripts\python.exe` 替代激活后的 `python`。若程序提示未找到中文字体，请将环境变量 `CJK_FONT` 设置为本机 `.ttf` / `.otf` 中文字体文件的绝对路径。

### 3. 生成首张分镜预览图（验证环境）

先运行静态预览，无需 FFmpeg 或配音模型：

```bash
python preview.py examples/shadow.md shadows.png
```

打开生成的 `shadows.png`，若能正常显示中文与三镜影长对比图，说明基础环境已就绪。

以下为 `examples/shadow.md` 对应的分镜语法示例（标题竖线后为图解类型与参数，下一行为旁白）：

```markdown
# 一米高的杆子，影子有多长？
## 先猜一猜 | sun 25 45
太阳升到四十五度，影子有多长？
## 再升高十五度 | sun 45 60
太阳升到六十度，影子还剩约五十八厘米。
## 对比影长（厘米） | bars 100 58
左边是四十五度，右边是六十度。
```

### 4. 导出带字幕视频

**方式 A：无旁白演示（快速验证 FFmpeg 渲染）**

```bash
python demo.py
```

输出 `example.mp4`、`example.srt` 与 3 倍速的 `example.gif`（无旁白，音箱镜头含两声音效）。

**方式 B：两步法（推荐用于正式稿件）**

```bash
# 1) 从纯文本讲稿生成分镜草稿与预览图
python scenes.py moon.txt 月球上的声音 > story.md
python preview.py story.md sheet.png

# 2) 核对并按需修改 story.md 后，配音并合成视频
python voice.py story.md recordings
python render.py story.md recordings output.mp4
```

> `python voice.py` 依赖 macOS 系统中文语音 `Tingting`；其他平台请参考下方配音对照表准备 `recordings/` 目录中的音频后执行 `render.py`。每次运行会覆盖同名输出文件，不同项目请使用独立的录音目录。

**方式 C：macOS 一键命令**

```bash
python make_video.py moon.txt narrated.mp4 --title 月球上的声音
```

同步生成可编辑分镜 `narrated.md` 与字幕 `narrated.srt`。

## 配音方案对照表

请根据运行环境与音色需求，从以下 4 种方案中**任选 1 种**：

| 方案 | 是否联网 | 适用平台 | 使用说明 |
| :--- | :--- | :--- | :--- |
| **macOS 系统语音 `Tingting`** | 离线 | 仅 macOS | 通过 `voice.py` 或 `make_video.py` 直接生成；可用 `VOICE` 环境变量切换其他系统语音 |
| **自录音频** | 离线 | 全平台 | 每个非空旁白行对应一段音频（标题行不计），按 `recordings/000.wav`、`001.wav` 顺序编号，支持 WAV / AIFF / M4A / MP3；每个编号仅保留一个文件，修改文案顺序时同步调整编号，最后执行 `python render.py edited.md recordings output.mp4` |
| **MeloTTS 本地模型** | 离线 | 全平台 | 需额外安装 `sherpa-onnx` 并下载本地模型（见下方“进阶选项”） |
| **Edge TTS（微软晓晓）** | 需联网 | 全平台 | 仓库 4 条官方案例样片采用的音色；本仓库未内置在线 TTS 调用，如需复现可在外部用 Edge TTS 生成对应音频后，按“自录音频”编号方式放入 `recordings/` 并用 `render.py` 合成 |

## 进阶选项

以下内容均为**可选进阶功能**，初次上手可跳过。

<details>
<summary>展开：MeloTTS 本地神经配音、Ollama 分组辅助、扩展新模板与单元测试</summary>

### 1. 使用 MeloTTS 本地神经配音（可选）

将中文模型 `vits-melo-tts-zh_en` 解压至项目上级目录后执行：

```bash
python -m pip install sherpa-onnx==2.0.4 numpy
python make_video.py moon.txt voiced.mp4 --title 月球上的声音 --model ../vits-melo-tts-zh_en
```

### 2. 使用 `plan.py` 与本机 Ollama 辅助分镜（可选）

按句分组生成分镜草稿：

```bash
python plan.py article.txt > story.md
```

若额外传入模型名称，脚本会将文案发送至本机 `127.0.0.1:11434` 运行的 Ollama 服务以生成分镜小标题。

### 3. 目录结构与扩展新图解模板

- `scenes.py`：分镜关键词匹配规则与优先级。
- `space.py` / `diagrams.py`：声波、天体、日影、浮力、降噪等绘图实现。
- `preview.py` / `render.py` / `voice.py` / `neural.py` / `make_video.py` / `plan.py`：预览、视频合成、配音与辅助编排脚本。

新增题材或调整渲染逻辑前，请查阅 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 4. 运行单元测试

仓库包含 `test_examples.py`、`test_preview.py`、`test_render.py`，可通过以下命令运行：

```bash
python -m unittest discover -p "test_*.py"
```

</details>

## 许可协议与合规提示

- 本仓库自有代码采用 [MIT License](LICENSE) 开源。
- **MIT 许可仅覆盖仓库代码本身**。对外发布或商用生成的视频与课件前，请自行核对本机中文字体、配音音色、语音模型及相关第三方素材的使用权限。
