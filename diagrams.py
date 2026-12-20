"""Fixed illustrations for the buoyancy and noise cancellation example scripts."""
from math import sin, cos, pi
from PIL import Image, ImageDraw

MODES = {'float', 'volume', 'balance', 'scale', 'mic', 'inverse', 'sum', 'residual'}
NAVY, TEAL, GOLD, WHITE = '#101c39', '#60e5cf', '#ffbd60', '#f0faff'


def draw_example(title, scene, i, count, f, fps, label):
    mode = scene['mode']
    t = (f - scene['start']) / fps
    p = (f - scene['start']) / (scene['end'] - scene['start'])
    im = Image.new('RGB', (1280, 720), NAVY)
    d = ImageDraw.Draw(im, 'RGBA')

    def text(x, y, caption, size=28, color=WHITE, **kw):
        label(d, x, y, caption, size, color, **kw)

    def arrow(x, y, dy, color):
        sign = 1 if dy > 0 else -1
        d.line((x, y, x, y+dy), color, 8)
        d.polygon([(x, y+dy+sign*12), (x-14, y+dy-sign*14),
                   (x+14, y+dy-sign*14)], color)

    for x in range(40, 1280, 40):
        d.line((x, 155, x, 590), '#a3cafa12')
    for y in range(160, 600, 40):
        d.line((40, y, 1240, y), '#a3cafa12')
    text(65, 45, 'HELIOCUE   /   '+title, 21, TEAL, anchor='lm')
    text(1210, 45, f'{i+1:02}   /   {count:02}', 22, WHITE, anchor='rm')
    text(62, 106, scene['label'], 48, anchor='lm', bold=1)
    if mode == 'volume':
        for x, h, tag, color in [(340, 250, '液态水', '#2c87bc'),
                                  (940, 250+23*min(1, p*3), '冰', '#a5e6fa')]:
            d.rounded_rectangle((x-126, 522-h, x+126, 522), 12, color, WHITE, 3)
            d.line((x-146, 526, x+146, 526), WHITE, 4)
            text(x, 561, tag, 30)
        text(640, 188, '质量相同   /   体积不同', 30, GOLD)
        text(640, 335, '密度', 28, TEAL)
        text(640, 401, '质量 ÷ 体积', 27)
    elif mode in ('float', 'scale', 'balance'):
        y = 265 + 3*sin(t*3)
        x = 516
        d.rounded_rectangle((144, 180, 1092, 575), 30, '#1a3754', '#85c5da', 4)
        d.rounded_rectangle((x-143, y-28, x+143, y+252), 15, '#98daf5', WHITE, 4)
        d.polygon([(x-119, y+5), (x+103, y+5), (x-119, y+202)], '#d2f6ff')
        d.polygon([(x+125, y+92), (x-66, y+236), (x+125, y+236)], '#77c9ef')
        d.rectangle((150, y, 1086, 550), '#207bb9a0')
        d.line([(150+a, y+2*sin(a/40+t*3)) for a in range(937)], TEAL, 3)
        for a in range(21):
            bx, by = 192+(a*37)%125, y+272-(a*81+t*25)%248
            d.ellipse((bx, by, bx+8, by+8), outline='#9cd9ef')
        if mode == 'balance':
            arrow(x, y+115, -137, '#0b5342')
            arrow(x, y+115, 137, GOLD)
            text(838, 224, '浮力向上', 32, TEAL)
            text(838, 405, '重力向下', 32, GOLD)
            text(838, 472, '漂浮时两者平衡')
        else:
            for a in range(11):
                yy = y-28+a*28
                d.line((682, yy, 702 if a in (0, 1, 10) else 693, yy), WHITE, 3)
            d.line((682, y-28, 682, y+252), WHITE, 2)
            text(880, 225, '露出水面' if mode == 'float' else '约一成', 30, GOLD)
            text(880, 383, '水面以下' if mode == 'float' else '约九成', 43, TEAL)
            text(880, 448, '淡水中的实心冰', 24)
    else:
        phase = t*3
        if mode == 'mic':
            d.arc((815, 201, 1095, 526), 170, 370, WHITE, 20)
            for x in [824, 1086]:
                d.rounded_rectangle((x-37, 349, x+37, 495), 28, '#336283', TEAL, 5)
                d.rounded_rectangle((x-20, 372, x+20, 472), 18, NAVY)
            for a in range(6):
                r = 40+((t*73+a*62)%372)
                d.arc((340-r, 374-r, 340+r, 374+r), -23, 23, GOLD, 4)
            d.polygon([(165,337),(203,337),(275,280),(275,467),(203,411),(165,411)], TEAL)
            text(229, 536, '低频噪声', 26, GOLD)
            text(953, 536, '降噪耳机', 26, TEAL)
            d.ellipse((815, 405, 833, 423), GOLD)
            d.line((824,414,739,507,669,507), GOLD, 3)
            text(592, 507, '麦克风')
        else:
            gain = .72 if mode == 'residual' else 1
            for row, (name, color) in enumerate([('环境噪声', GOLD), ('补偿声', TEAL), ('耳边合成', WHITE)]):
                if row == 2 and mode == 'inverse':
                    text(695, 517, '理想情况   /   波峰与波谷相遇', 28, WHITE)
                    break
                y = 235+row*139
                text(176, y, name, 28, color)
                d.line((303, y, 1165, y), '#a1bfdb66', 2)
                pts = []
                for a in range(860):
                    wave = 50*sin(a*pi/107-phase)
                    val = [wave, -gain*wave, (1-gain)*wave][row]
                    pts.append((303+a, y-val))
                d.line(pts, color, 5)
                x, height = pts[325]
                d.ellipse((x-7, height-7, x+7, height+7), color)
            if mode != 'inverse':
                text(700, 588, '理想抵消' if mode == 'sum' else '仍有残余   /   单频示意', 22, TEAL)
    line = next(a for a, end in zip(scene['lines'], scene['ends']) if f < end)
    text(640, 660, line.rstrip('。，'), 34, limit=1170)
    d.rectangle((0, 714, 1280*(i+p)/count, 720), TEAL)
    return im
