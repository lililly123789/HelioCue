import unittest
from pathlib import Path
from render import draw,background,stamp,shadow,parse
from plan import plan
from voice import lines

class TestRender(unittest.TestCase):
    def test_geometry(self):
        self.assertAlmostEqual(shadow(45),1)
        self.assertEqual(round(shadow(60),2),.58)
    def test_time(self):
        self.assertEqual(stamp(1511),'00:01:00,440')
    def test_example(self):
        _,scenes=parse('sun.md')
        self.assertEqual([x for s in scenes for x in s['lines']],lines('sun.md'))
        self.assertEqual(len(scenes),6)
    def test_plan(self):
        self.assertEqual(plan('风来了。雨停了。').splitlines()[-2:],['风来了。','雨停了。'])
    def test_modes(self):
        for mode,args in [('text',[]),('bars',[1,2,4]),('sun',[20,75]),('dial',[])]:
            s=dict(label='测试',mode=mode,args=args,lines=['示例'],ends=[50],start=0,end=50)
            self.assertEqual(draw(background(),'测试',s,0,1,49).size,(1280,720))

class TestRouting(unittest.TestCase):
    def test_reorder(self):
        from scenes import storyboard
        import re
        sentences=['电磁波能穿过真空。','月面风景。','鼓膜振动。','观察空气分子。','音箱发声。']
        for batch in [sentences,sentences[::-1]]:
            got=re.findall(r'\| (\w+)',storyboard(''.join(batch),'声音'))
            expected=['radio','moon','ear','particle','speaker']
            self.assertEqual(got,expected if batch==sentences else expected[::-1])
    def test_fallback(self):
        from scenes import route
        self.assertEqual(route('小草发芽了。')[0],'text')
    def test_sample(self):
        from scenes import storyboard
        text=Path('moon.txt').read_text(encoding='utf8')
        self.assertEqual(storyboard(text,'月球上的声音'),Path('moon.md').read_text(encoding='utf8'))
        self.assertEqual(len(parse('moon.md')[1]),9)
