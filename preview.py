"""Render one still per Markdown scene, without audio, models or FFmpeg."""
import argparse
from pathlib import Path
from PIL import Image
from render import parse, draw, background, FPS

def preview(source, output):
    target = Path(output)
    if target.suffix.lower() != '.png' or target.resolve() == Path(source).resolve():
        raise ValueError('Choose a separate PNG output')
    title, scenes = parse(source)
    count = len(scenes)
    if count > 48:
        raise ValueError('Split the script into groups of at most 48 scenes')
    cols = min(count, 3)
    sheet = Image.new('RGB', (cols * 492 + 12, ((count + cols - 1) // cols) * 282 + 12), '#26354b')
    bg = background()
    for i, scene in enumerate(scenes):
        ends = [2 * FPS * (j + 1) for j in range(len(scene['lines']))]
        scene.update(start=0, end=ends[-1], ends=ends)
        still = draw(bg, title, scene, i, count, int(.68 * ends[-1]))
        sheet.paste(still.resize((480, 270), Image.Resampling.LANCZOS),
                    (12 + 492 * (i % cols), 12 + 282 * (i // cols)))
    sheet.save(target)
    return count

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source')
    parser.add_argument('output')
    args = parser.parse_args()
    print(preview(args.source, args.output), 'scenes')
