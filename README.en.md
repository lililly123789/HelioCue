# HelioCue

A local, deterministic diagram-video and courseware generator for science explainers and teaching. Built on Python and FFmpeg, it turns Chinese scripts or structured Markdown storyboards into static preview sheets, 720p narrated videos, and synced `.srt` subtitles without calling cloud video-generation APIs.

[Examples](#online-examples) · [Scope & Limits](#use-cases--current-boundaries) · [AI Workflow](#working-with-ai-tools) · [Quick Start](#quick-start) · [Voiceover Options](#voiceover-options) · [Advanced](#advanced-options) · [中文](README.md) · MIT License

## Key Features

- **Deterministic rendering**: Storyboards, parameters, narration, and subtitles live in plain-text Markdown for reproducible builds and clean diffs—no random video generation.
- **Preview before synthesis**: Export a static storyboard sheet first to verify visual-text alignment before running voiceover and video encoding.
- **Dual output for teaching and publishing**: Generate standalone PNG diagrams, or render 1280×720, 25 fps MP4 videos with burned-in captions and separate `.srt` files.
- **No mandatory cloud dependency**: Core local rendering requires no API key and supports system voices, your own recordings, or an optional local neural TTS model.

## Online Examples

GIFs are silent previews. Rendered videos are 720p, 25 fps with synced `.srt` subtitles (the four official sample videos use online Edge TTS with the Microsoft Xiaoxiao voice; local runs can use any voiceover option below).

| Can You Hear a Shout on the Moon? (42s) | How Much Shorter Is the Shadow? (32s) |
| --- | --- |
| [![Can you hear a shout on the Moon?](examples/moon.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) | [![How short can a shadow get?](examples/sun.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) |
| [Narrated MP4 · 42s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) · [Storyboard](moon.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.srt) | [Narrated MP4 · 32s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) · [Storyboard](sun.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.srt) |
| **Why Does Ice Float on Water? (23s)** | **How Do ANC Headphones Cancel Noise? (26s)** |
| [![Why does ice float?](examples/ice.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) | [![How do headphones cancel noise?](examples/sound.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) |
| [Narrated MP4 · 23s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) · [Storyboard](examples/ice.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.srt) | [Narrated MP4 · 26s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) · [Storyboard](examples/sound.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.srt) |

Static storyboard preview (three-scene comparison: shadow shortens from 1 m to ~58 cm):

![Shadow length changes from 100 cm to about 58 cm](examples/shadow.png)

[the Markdown behind this comparison](examples/shadow.md) · [Download the original demo without narration](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4)

> A 32-second local demo without any TTS model can be generated directly with `python demo.py`.

## Use Cases & Current Boundaries

**Best suited for**
- Science teachers, curriculum designers, and creators producing concept-explainer clips and slide visuals.
- Local workflows with existing Chinese scripts or physical/numeric parameters that need consistent layouts and caption timing.

**Built-in diagram templates & limits**

| Topic | Example | Selection method | Current limits |
| --- | --- | --- | --- |
| Vibration, sound waves, vacuum & radio | Moon communication (`moon.txt` / `moon.md`) | Keyword matching across 9 scenes | Unmatched lines fall back to plain text cards |
| Solar elevation, shadows, sundial, bar chart | Shadow comparison (`examples/shadow.md` / `sun.md`) | Explicit `sun`, `dial`, `bars` parameters | `sun`: 20°–75°; `dial`: 35°N, zero solar declination; `bars`: 2–6 positive numbers (≤9999) |
| Density & buoyancy | Floating ice (`examples/ice.gif`) | Explicit `float`, `volume`, `balance`, `scale` | Fixed diagrams; verify narration matches the illustration |
| Noise & phase cancellation | ANC headphones (`examples/sound.gif`) | Explicit `mic`, `inverse`, `sum`, `residual` | Fixed diagrams; verify narration matches the illustration |

- This is **not** a general text-to-video tool for arbitrary topics; adding new domains requires drawing logic in `space.py` / `diagrams.py` and matching rules in `scenes.py`.
- `preview.py` estimates 2 seconds per line and captures 1 frame per scene (up to 48 scenes); final videos follow actual audio durations.
- Distances, molecular scales, and waveforms are conceptual schematics rather than to-scale engineering simulations.

## Working with AI Tools

HelioCue is a standalone Python CLI tool. If you want to speed up authoring or setup with AI, **you do not need to chain multiple tools—1 tool you already use is enough**:

- **Coding assistants with local file & command access** (e.g., **Codex**, **WorkBuddy**, **DeepSeek Harness**): Point the assistant at this repository to handle environment setup, script-to-storyboard conversion, parameter edits, and rendering end to end.
- **Chat-only AI tools** (e.g., **Doubao**, **DeepSeek web**): Use one to draft, tighten, or polish your Chinese narration, save it as UTF-8 plain text (e.g., `article.txt`), and feed it into HelioCue.
- **Without AI**: Edit `moon.txt`, `examples/shadow.md`, or your own Markdown storyboard directly.

## Quick Start

### 1. Get the source code

Download from the **`v0.3.0` Release** or the **`main` branch**:

```bash
git clone https://github.com/lililly123789/HelioCue.git
cd HelioCue
```

Alternatively, download the `v0.3.0` source archive from Releases, or click **Code → Download ZIP** for `main`.

> The earlier `v0.2.1` tag does not include the floating-ice and ANC-headphone examples. Use `v0.3.0` or later.

### 2. Environment & dependencies

- Base requirements: **Python 3.12** and a local CJK font (currently tested on macOS).
- Video export requirement: **FFmpeg** with `libx264` support (`ffmpeg -version`).

Create a virtual environment in the repo root and install dependencies:

```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

> **Windows & font notes**: On Windows, replace `python` with `.venv\Scripts\python.exe`. If CJK fonts are not auto-detected, set the `CJK_FONT` environment variable to the absolute path of a local `.ttf` or `.otf` font file.

### 3. Generate your first preview sheet

Verify the base environment without FFmpeg or TTS models:

```bash
python preview.py examples/shadow.md shadows.png
```

Open `shadows.png` to confirm Chinese text and the three-scene shadow comparison render properly.

Storyboard syntax example (`examples/shadow.md`—diagram type and parameters follow the vertical bar in the heading; narration sits on the next line):

```markdown
# 一米高的杆子，影子有多长？
## 先猜一猜 | sun 25 45
太阳升到四十五度，影子有多长？
## 再升高十五度 | sun 45 60
太阳升到六十度，影子还剩约五十八厘米。
## 对比影长（厘米） | bars 100 58
左边是四十五度，右边是六十度。
```

### 4. Export a captioned video

**Option A: Silent demo (quick FFmpeg check)**

```bash
python demo.py
```

Outputs `example.mp4`, `example.srt`, and a 3×-speed `example.gif` (no narration; includes two sound effects in the speaker scene).

**Option B: Two-step workflow (recommended for real scripts)**

```bash
# 1) Generate storyboard draft and preview sheet from plain text
python scenes.py moon.txt 月球上的声音 > story.md
python preview.py story.md sheet.png

# 2) Review/edit story.md, then add voiceover and render
python voice.py story.md recordings
python render.py story.md recordings output.mp4
```

> `python voice.py` uses the macOS system voice `Tingting`. On other platforms, prepare audio files in `recordings/` using the table below and run `render.py`. Re-running overwrites matching output filenames, so use a separate recordings folder per project.

**Option C: One-command macOS run**

```bash
python make_video.py moon.txt narrated.mp4 --title 月球上的声音
```

Also outputs the editable storyboard `narrated.md` and subtitle file `narrated.srt`.

## Voiceover Options

Pick **1 of the 4** options based on your OS and voice preference:

| Option | Network | Platform | Details |
| :--- | :--- | :--- | :--- |
| **macOS `Tingting`** | Offline | macOS only | Generated directly via `voice.py` or `make_video.py`; override with the `VOICE` env var |
| **Self-recorded audio** | Offline | Cross-platform | One audio file per non-empty narration line (headings excluded), numbered `recordings/000.wav`, `001.wav`, etc. Supports WAV / AIFF / M4A / MP3. Keep one file per index, renumber if line order changes, then run `python render.py edited.md recordings output.mp4` |
| **MeloTTS (local)** | Offline | Cross-platform | Requires `sherpa-onnx` and a downloaded local model (see Advanced Options below) |
| **Edge TTS (Microsoft Xiaoxiao)** | Online | Cross-platform | Voice used in the 4 official sample videos. Online TTS is not built into the repo; generate audio externally, place numbered files into `recordings/`, and synthesize via `render.py` |

## Advanced Options

All items below are **optional** and can be skipped on your first run.

<details>
<summary>Expand: MeloTTS local neural TTS, Ollama grouping helper, adding templates & unit tests</summary>

### 1. Local MeloTTS neural voiceover (optional)

Extract `vits-melo-tts-zh_en` into the parent directory of this repo, then run:

```bash
python -m pip install sherpa-onnx==2.0.4 numpy
python make_video.py moon.txt voiced.mp4 --title 月球上的声音 --model ../vits-melo-tts-zh_en
```

### 2. Draft grouping with `plan.py` and local Ollama (optional)

Group sentences into a storyboard draft:

```bash
python plan.py article.txt > story.md
```

Passing an optional model name sends the text to a local Ollama service at `127.0.0.1:11434` to generate scene headings.

### 3. Project layout & adding templates

- `scenes.py`: Keyword matching rules and precedence.
- `space.py` / `diagrams.py`: Rendering logic for waves, celestial scenes, shadows, buoyancy, and ANC.
- `preview.py` / `render.py` / `voice.py` / `neural.py` / `make_video.py` / `plan.py`: Preview, video encoding, audio synthesis, and helper scripts.

See [CONTRIBUTING.md](CONTRIBUTING.md) before adding new topics or modifying rendering logic.

### 4. Unit tests

Run the included test suite (`test_examples.py`, `test_preview.py`, `test_render.py`):

```bash
python -m unittest discover -p "test_*.py"
```

</details>

## License & Compliance

- Source code in this repository is licensed under the [MIT License](LICENSE).
- **The MIT License covers repository code only.** Before publishing or using generated videos commercially, verify licensing for your local CJK fonts, voiceover engines/models, and any third-party assets.
