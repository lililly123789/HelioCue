"""Create a narration-free 9-scene MP4 and a compact looping preview from moon.md."""
from pathlib import Path
import subprocess
import tempfile
import wave
from render import render
from voice import lines

def main():
    source = Path(__file__).with_name('moon.md')
    with tempfile.TemporaryDirectory() as tmp:
        for i, text in enumerate(lines(source)):
            with wave.open(str(Path(tmp) / f'{i:03}.wav'), 'wb') as output:
                output.setparams((1, 2, 24000, 0, 'NONE', ''))
                output.writeframes(bytes(48000 * (2 if len(text) <= 18 else 3)))
        render(source, tmp, 'example.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'example.mp4',
                    '-filter_complex', 'setpts=PTS/3,fps=8,scale=544:-2:flags=lanczos,split[a][b];'
                    '[a]palettegen=max_colors=96[p];[b][p]paletteuse=dither=bayer:bayer_scale=4',
                    '-loop', '0', 'example.gif'], check=True)

if __name__ == '__main__':
    main()
