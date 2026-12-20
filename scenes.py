"""Sentence routing by ordered concepts, independent of sentence position."""
import re
RULES=[
 ('speaker','声音从振动开始','音箱|扬声器|喇叭'),
 ('ear','鼓膜也在振动','鼓膜|耳膜'),
 ('headset','在头盔里重新响起','耳机|重新响起'),
 ('radio','穿过真空的电磁波','无线电|电磁波|聊天|天线'),
 ('vacuum','没有空气接力','真空|没有空气'),
 ('moon','月球上，喊一声能听见吗？','月球|月面'),
 ('particle','分子没有跑远','分子|微粒'),
 ('wave','疏密变化向前传','疏密|声波|波动'),
 ('compression','挤紧，再分开','振膜|稀一些|压缩|稀疏')]
def route(sentence):
    return next(((mode,title) for mode,title,pattern in RULES if re.search(pattern,sentence)),('text',sentence[:14]))
def storyboard(text,title):
    result=['# '+title]
    previous=None
    for s in re.split('(?<=[。！？])|\n',text):
        s=s.strip()
        if not s: continue
        mode,label=route(s)
        if mode!=previous or mode=='text': result.append(f'## {label} | {mode}')
        previous=mode
        result.extend(s[j:j+32] for j in range(0,len(s),32))
    return '\n'.join(result)+'\n'
if __name__=='__main__':
    import sys
    from pathlib import Path
    print(storyboard(Path(sys.argv[1]).read_text(encoding='utf8'),sys.argv[2]),end='')
