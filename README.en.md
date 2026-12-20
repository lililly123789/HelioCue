# HelioCue · Text-to-Video for Science Education

**For science teachers and video creators.** Turn Chinese scripts into editable storyboards, classroom diagrams and captioned videos. Generate narration locally or use your own voice. No API key required.

[中文](README.md) · [Examples](#four-narrated-examples) · [Quick start](#start-with-a-storyboard) · [Download main](https://github.com/lililly123789/HelioCue/archive/refs/heads/main.zip) · [MIT](LICENSE)

## Four narrated examples

Click any clip to download the full 720p video with Mandarin narration. Each storyboard pairs the narration lines with the drawing instructions.

| Can you hear a shout on the Moon? | How short can a shadow get? |
| :---: | :---: |
| [![Can you hear a shout on the Moon?](examples/moon.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) | [![How short can a shadow get?](examples/sun.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) |
| [Narrated MP4 · 42s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.mp4) · [Storyboard](moon.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/moon-xiaoxiao.srt) | [Narrated MP4 · 32s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.mp4) · [Storyboard](sun.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sun-xiaoxiao.srt) |
| **Why does ice float?** | **How do headphones cancel noise?** |
| [![Why does ice float?](examples/ice.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) | [![How do headphones cancel noise?](examples/sound.gif)](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) |
| [Narrated MP4 · 23s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.mp4) · [Storyboard](examples/ice.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/ice-xiaoxiao.srt) | [Narrated MP4 · 26s](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.mp4) · [Storyboard](examples/sound.md) · [SRT](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/sound-xiaoxiao.srt) |

These examples use Microsoft Xiaoxiao, a Mandarin voice synthesized online via Edge TTS. You can render locally with your own recordings or a different voice. The GIF excerpts are silent. [Download the original demo without narration](https://github.com/lililly123789/HelioCue/releases/download/v0.2.1/example.mp4).

## Pick a template

1. **Preview a script.** Try the commands below with `moon.md`, `sun.md`, `examples/ice.md` or `examples/sound.md`. Download the current main branch for the two new examples. The original v0.2.1 source archive predates them.
2. **Record or synthesize one line at a time, then render.** On macOS run `python voice.py examples/ice.md ice-audio` and `python render.py examples/ice.md ice-audio ice.mp4`. Use a fresh audio folder for each script.

HelioCue is a local Python command-line tool. Chinese keywords route a plain text script to nine sound and lunar communication scenes. Unmatched sentences become text cards. Use Markdown for solar geometry, charts, the four buoyancy illustrations and the four noise-cancellation diagrams. These diagrams illustrate fixed scenarios. Check that any new narration matches them. You can draft the script in an AI writing tool and save it as plain text.

## Try a three-shot physics experiment

How long is the shadow of a one-meter pole when the Sun rises from 45° to 60° above the horizon?

![Shadow length changes from 100 cm to about 58 cm](examples/shadow.png)

Open [the Markdown behind this comparison](examples/shadow.md). The renderer calculates the shadow from the angle. If you change the angle, update the narration and bar values by hand.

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

## Render a movie with FFmpeg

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
