"""Plain text to narrated MP4 in one local command."""
import argparse
import tempfile
import subprocess
import sys
from pathlib import Path
from scenes import storyboard
from render import render

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--title')
    p.add_argument('--model',type=Path,help='MeloTTS model directory. Defaults to macOS say without a model.')
    args=p.parse_args()
    script=args.output.with_suffix('.md')
    if args.source.suffix.lower()!='.txt' or args.output.suffix.lower()!='.mp4':
        p.error('Expected TXT input and MP4 output')
    script.write_text(storyboard(args.source.read_text(encoding='utf8'),args.title or args.source.stem),encoding='utf8')
    with tempfile.TemporaryDirectory() as audio:
        if args.model:
            from neural import generate
            generate(script,audio,args.model)
        else:
            subprocess.run([sys.executable,str(Path(__file__).with_name('voice.py')),str(script),audio],check=True)
        render(script,audio,args.output)

if __name__=='__main__': main()
