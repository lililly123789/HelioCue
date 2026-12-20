import tempfile
import unittest
from pathlib import Path
from PIL import Image
from preview import preview

class PreviewTests(unittest.TestCase):
    def test_invalid_output(self):
        with self.assertRaises(ValueError):
            preview('moon.md', 'moon.md')

    def test_sheet(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / 'sheet.png'
            self.assertEqual(preview(Path(__file__).with_name('moon.md'), output), 9)
            with Image.open(output) as sheet:
                self.assertEqual(sheet.size, (1488, 858))
                sheet.verify()
