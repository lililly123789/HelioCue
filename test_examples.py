from pathlib import Path
import unittest
import diagrams
import render


class ExampleTests(unittest.TestCase):
    def test_gallery_modes(self):
        modes = set()
        for name in ('ice', 'sound'):
            title, scenes = render.parse(Path(__file__).parent / 'examples' / (name+'.md'))
            for index, scene in enumerate(scenes):
                modes.add(scene['mode'])
                ends = [25 * (n+1) for n in range(len(scene['lines']))]
                scene.update(start=0, end=ends[-1], ends=ends)
                for frame in (0, ends[-1]-1):
                    image = render.draw(None, title, scene, index, len(scenes), frame)
                    self.assertEqual(image.size, (1280, 720))
                    self.assertEqual(image.mode, 'RGB')
        self.assertEqual(modes, diagrams.MODES)
