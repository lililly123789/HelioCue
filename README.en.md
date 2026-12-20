# HelioCue 0.2.1 · Science explainers from Chinese text

[中文](README.md) · [Contributing](CONTRIBUTING.md) · [MIT](LICENSE)

![Sound and radio on the Moon, silent preview at 3x speed](example.gif)

[Download the full demo without narration · 32 seconds · MP4](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4)

HelioCue turns a Chinese script into an editable Markdown storyboard, illustrated scenes, a captioned 720p MP4 and a matching SRT. The built-in rules cover sound waves and lunar communication. Unrecognized sentences become text cards. The shadow and bar diagrams use explicit Markdown instructions.

## Start with a storyboard

Use Python 3.12 with a Chinese font. Run these commands from the repository root. On Windows use the virtual environment's Python executable instead of the shell activation command.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python preview.py moon.md sheet.png
python -m unittest
```

If necessary set CJK_FONT to an absolute path to a font with Chinese glyphs. For example, on Linux use `export CJK_FONT=/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc` if that file exists. The preview uses two seconds per line to select stills. It supports up to 48 scenes and runs without a speech engine or FFmpeg. Tested locally on macOS.

## Render a movie

Install FFmpeg with libx264 on PATH. Run `python demo.py` to reproduce example.mp4 (two synthesized tones, no narration), example.srt and the accelerated example.gif above. On macOS with the Tingting system voice installed, try a narrated version.

```sh
python make_video.py moon.txt narrated.mp4 --title 月球上的声音
```

To record your own audio, generate and edit the storyboard first.

```sh
python scenes.py moon.txt 月球上的声音 > edited.md
python preview.py edited.md sheet.png
python render.py edited.md recordings output.mp4
```

Use one file for every nonempty narration line in reading order, starting with recordings/000.wav. Skip heading lines. Use exactly one matching WAV, AIFF, M4A or MP3 per line. When you move lines, also reorder the audio. Each cue is aligned to the 25 fps frame grid. Existing output files are overwritten. The movie already has visible captions.

## Authoring

```md
# 影子的长度
## 高度角 | sun 25 60
太阳升高，影子变短。
## 对比 | bars 1 2 3
三根柱子的高度依次增加。
```

Use one H1 for the film and an H2 per shot. A shot without a diagram specification displays text. The sun diagram assumes level ground and a vertical one-meter stick. Angles must be between 20 and 75 degrees. Bars accept two to six positive values up to 9999. See sun.md for the idealized sundial. The illustrations are schematic.

The default paths run locally. Optional speech models need separate downloads. The optional plan.py model argument sends text to a local Ollama instance. Check licenses for your fonts, speech and other assets before publishing. The MIT license covers this project's own code.
