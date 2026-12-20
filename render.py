"""Local, frame-accurate explainer renderer. No network access."""
import space
import diagrams
import math, os, subprocess, sys, tempfile, wave
from pathlib import Path
from array import array
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

FPS=25
RATE=24000
W,H=1280,720
ink='#163c42'
paper='#fff6dc'
red='#b34125'

def parse(path):
    title=Path(path).stem
    scenes=[]
    for line in Path(path).read_text(encoding='utf8').splitlines():
        line=line.strip()
        if line.startswith('## '):
            label,_,spec=line[3:].partition('|')
            mode,*args=(spec.strip() or 'text').split()
            if mode not in space.MODES and mode not in diagrams.MODES and mode not in ('sun','text','bars','dial'): raise ValueError(mode)
            args=list(map(float,args))
            if mode=='sun' and (len(args)!=2 or not all(20<=a<=75 for a in args)):
                raise ValueError('Expected sun START END in degrees (20–75)')
            if mode=='bars' and (not 2<=len(args)<=6 or not all(0<x<=9999 for x in args)):
                raise ValueError('Expected bars with 2–6 positive values up to 9999')
            scenes.append(dict(label=label.strip(),mode=mode,args=args,lines=[]))
        elif line.startswith('# '): title=line[2:]
        elif line and not line.startswith('#'):
            if not scenes: scenes.append(dict(label=title,mode='text',args=[],lines=[]))
            scenes[-1]['lines'].append(line)
    if not scenes or any(not s['lines'] for s in scenes): raise ValueError('Missing narration')
    return title,scenes

def stamp(frame):
    seconds,ms=divmod(frame*1000//FPS,1000)
    return f'{seconds//3600:02}:{seconds//60%60:02}:{seconds%60:02},{ms:03}'

def prepare(scenes,folder,wav,srt):
    cues=[]
    samples=RATE//FPS
    with wave.open(str(wav),'wb') as out:
        out.setparams((1,2,RATE,0,'NONE',''))
        for scene in scenes:
            scene['start']=out.tell()//samples
            scene['ends']=[]
            for line in scene['lines']:
                i=len(cues)
                files=[p for p in Path(folder).glob(f'{i:03}.*') if p.suffix.lower() in ('.wav','.aiff','.mp3','.m4a')]
                if len(files)!=1: raise ValueError(f'Expected one recording for {i:03}')
                raw=subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(files[0]),'-ar',str(RATE),'-ac','1','-f','s16le','-'])
                if not raw: raise ValueError('Empty audio '+str(i))
                if scene['mode']=='speaker' and not scene['ends']:
                    # A quiet two-note demonstration, kept within the narration cue.
                    pcm=array('h',raw)
                    for j in range(min(len(pcm),RATE)):
                        t=j/RATE
                        u=t%0.5
                        hz=392 if t<.5 else 523.25
                        env=math.sin(math.pi*u*2)**2
                        tone=int(1120*env*math.sin(2*math.pi*hz*t))
                        pcm[j]=max(-32768,min(32767,pcm[j]+tone))
                    raw=pcm.tobytes()
                a=out.tell()//samples
                out.writeframes(raw+bytes(-len(raw)%(2*samples)))
                b=out.tell()//samples
                scene['ends'].append(b)
                cues.append(f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n')
            scene['end']=b
    Path(srt).write_text(''.join(cues),encoding='utf8')

@lru_cache(None)
def font(size):
    custom = os.getenv('CJK_FONT')
    candidates = [custom] if custom else [
        '/System/Library/Fonts/STHeiti Medium.ttc',
        '/System/Library/Fonts/PingFang.ttc',
        '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',
        'C:/Windows/Fonts/msyh.ttc']
    for name in candidates:
        if Path(name).is_file():
            return ImageFont.truetype(name, size)
    raise FileNotFoundError('Set CJK_FONT to a readable Chinese TTF, TTC or OTF font file.')

def label(d,x,y,s,size,color=ink,anchor='mm',limit=1100,bold=0):
    while size>12 and font(size).getlength(s)>limit: size-=1
    if font(size).getlength(s)>limit: raise ValueError('Split long caption: '+s[:10])
    d.text((x,y),s,font=font(size),fill=color,anchor=anchor,stroke_width=bold)

def background():
    im=Image.new('RGB',(W,H))
    d=ImageDraw.Draw(im)
    for y in range(H):
        p=min(y/520,1)
        d.line((0,y,W,y),tuple(round(a+(b-a)*p) for a,b in zip((181,222,220),(255,228,179))))
    for i,c in enumerate(['#e6b487','#ce8260','#467b72','#275e59']):
        points=[(x,round(450+i*32+28*math.sin(x/148+i*1.8)+14*math.sin(x/75+i)+38*math.sin(x/415))) for x in range(0,W+2,2)]
        d.polygon(points+[(W,H),(0,H)],c)
    for x,y,h in [(61,540,98),(111,540,57),(1190,540,116),(1148,540,73),(1230,540,54)]:
        d.ellipse((x-h*.11,y-h,x+h*.11,y-10),ink)
        d.line((x,y-h/2,x,y+5),ink,4)
    d.rectangle((0,544,W,720),paper)
    d.rectangle((0,624,W,720),ink)
    return im

def shadow(angle):
    return 1/math.tan(math.radians(angle))

def sun(d,angle,t):
    angle=round(angle,1)
    a=math.radians(angle)
    radius=min(224,164/math.sin(a))
    x,y=585-radius*math.cos(a),374-radius*math.sin(a)
    end=585+170*shadow(angle)
    d.polygon([(585,374),(585,544),(end,544)],(255,242,184,145))
    d.line((x,y,end,544),'#fff9ce',4)
    for j in range(24):
        b=j*math.pi/12+t*.15
        d.line((x+48*math.cos(b),y+48*math.sin(b),x+58*math.cos(b),y+58*math.sin(b)),'#ec822b',3)
    d.ellipse((x-42,y-42,x+42,y+42),'#fff9cf')
    d.ellipse((x-36,y-36,x+36,y+36),'#ffac26')
    for u in range(245,1090,17):
        d.line((u,374,u+8,374),(22,60,66,100),2)
    d.arc((491,280,679,468),180,180+angle,red,4)
    label(d,585-117*math.cos(a/2),374-117*math.sin(a/2),f'{angle:g}°',26,red,bold=1)
    d.rounded_rectangle((578,368,592,548),6,ink)
    d.ellipse((578,367,592,381),'#fd6339')
    d.rounded_rectangle((477,436,558,476),20,ink)
    label(d,517,455,'1 m',22,paper)
    d.line((585,544,end,544),ink,11)
    d.ellipse((end-7,537,end+7,551),red)
    d.line((585,561,end,561),red,2)
    for u in [585,end]: d.line((u,555,u,567),red,2)
    label(d,(585+end)/2,589,f'{shadow(angle):.2f} m',25,red,bold=1)
    label(d,1198,192,'太阳高度角',22,anchor='rm')
    label(d,1198,248,f'{angle:g}°',74,anchor='rm',bold=1)
    label(d,1198,315,f'影长  {shadow(angle):.2f} 米',28,anchor='rm')

def dial(d,p):
    # Equinox, latitude 35 N. Horizontal shadow tip traces a straight line.
    d.rounded_rectangle((245,171,1035,531),34,paper)
    label(d,640,211,'俯视观察   /   春分示意   ·   北纬 35°',24)
    x,y=640,452
    lat=math.radians(35)
    top=y-160*math.tan(lat)
    for j in range(-3,4):
        u=x+160*math.tan(math.radians(j*15))/math.cos(lat)
        if p*6>=j+3:
            d.ellipse((u-7,top-7,u+7,top+7),red)
            label(d,u,top-35,str(12+j),21)
    tip=x+160*math.tan(math.radians(90*p-45))/math.cos(lat)
    d.line((x,y,tip,top),ink,8)
    d.ellipse((x-13,y-13,x+13,y+13),ink)
    d.ellipse((tip-6,top-6,tip+6,top+6),'#ffac26')
    label(d,640,494,'杆底',21)
    label(d,640,583,'每小时标一次   /   当地太阳时',26)

def draw(bg,title,scene,i,n,f):
    if scene["mode"] in diagrams.MODES: return diagrams.draw_example(title, scene, i, n, f, FPS, label)
    if scene['mode'] in space.MODES: return space.frame(title,scene,i,n,f,FPS,label)
    im=bg.copy()
    d=ImageDraw.Draw(im,'RGBA')
    t=(f-scene['start'])/FPS
    p=min(1,t*FPS/max(1,(scene['end']-scene['start'])*.76))
    p=p*p*(3-2*p)
    label(d,65,46,'HELIOCUE   /   '+title,21,anchor='lm',limit=750)
    label(d,1210,46,f'{i+1:02}   /   {n:02}',22,anchor='rm')
    label(d,63,109+int(10*math.exp(-7*t)),scene['label'],51,anchor='lm',bold=1)
    if scene['mode']=='dial':
        dial(d,p)
    elif scene['mode']=='sun':
        a,b=scene['args']
        if b in (45,60):
            q=min(1,t/((scene['end']-scene['start'])/FPS*.46))
            p=q*q*(3-2*q)
        sun(d,a+(b-a)*p,t)
    elif scene['mode']=='bars':
        vals=scene['args']
        for j,v in enumerate(vals):
            x=640+(j-(len(vals)-1)/2)*165
            y=543-295*v/max(vals)*min(1,p*2)
            d.rectangle((x-51,y,x+51,544),ink if j else red)
            label(d,x,y-32,f'{v:g}',32)
    else:
        for j,line in enumerate(scene['lines']):
            if f<scene['ends'][j]:
                d.rounded_rectangle((110,235,1170,442),32,ink)
                label(d,640,337,line,56,paper,limit=980)
                break
    line=next(l for l,e in zip(scene['lines'],scene['ends']) if f<e)
    label(d,640,669,line.rstrip('。，'),34,paper,limit=1170)
    d.rectangle((0,714,W*(i+(f-scene['start']+1)/(scene['end']-scene['start']))/n,720),'#ffb342')
    return im

def render(source,audio,target):
    title,scenes=parse(source)
    target=Path(target)
    with tempfile.TemporaryDirectory() as temp:
        wav=Path(temp)/'speech.wav'
        prepare(scenes,audio,wav,target.with_suffix('.srt'))
        bg=background()
        samples = scenes[-1]['end'] * 48000 // FPS
        cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(wav),'-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-af',f'loudnorm=I=-16:TP=-2:LRA=8,aresample=48000,apad=whole_len={samples},atrim=end_sample={samples},asetpts=N/SR/TB','-ar','48000','-c:a','aac','-movflags','+faststart',str(target)]
        with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
            previous=None
            for i,s in enumerate(scenes):
                for f in range(s['start'],s['end']):
                    frame=draw(bg,title,s,i,len(scenes),f)
                    step=f-s['start']
                    if previous is not None and step<6 and s['mode'] in space.MODES:
                        area=(0,148,W,605)
                        frame.paste(Image.blend(previous.crop(area),frame.crop(area),(step+1)/6),area)
                    proc.stdin.write(frame.tobytes())
                previous=frame
            proc.stdin.close()
            if proc.wait(): raise RuntimeError('Encoding failed')

if __name__=='__main__': render(*sys.argv[1:])
