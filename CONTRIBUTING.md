# Contributing · 贡献指南

Run `python -m unittest` from the repository root. For a visual change, run `python preview.py moon.md sheet.png` and `python preview.py sun.md shadows.png`. Check Chinese text, diagram labels and the last subtitle. With FFmpeg installed, run `python demo.py`. Report the operating system, Python and FFmpeg versions, smallest example and expected result. Use public text only.

修改图解时，先给 scenes.py 的匹配规则加正例、反例和改序测试，再在 space.py 中实现画面。说明假设、单位和可靠的科普来源。若改动时间轴，检查每段音频和字幕的首尾。请勿提交私有脚本、录音、模型、账号信息或未获授权的第三方内容。
