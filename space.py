"""Original procedural artwork for the acoustics scene pack."""
from math import sin,cos,pi
from functools import lru_cache
from random import Random
from PIL import Image,ImageDraw
from scenes import RULES
MODES={m for m,_,_ in RULES}
navy='#0a1329'
ice='#e8f6ff'
gold='#ffbf50'
aqua='#57e8df'
blue='#5676b2'

def oval(d,x,y,w,h,c,outline=None,k=1):
    d.ellipse((x-w,y-h,x+w,y+h),c,outline,k)

@lru_cache(None)
def sky(lunar):
    im=Image.new('RGB',(1280,720))
    d=ImageDraw.Draw(im,'RGBA')
    rng=Random(68)
    for y in range(720):
        v=sin(pi*y/780)**2
        d.line((0,y,1280,y),(7+int(v*10),14+int(24*v),34+int(44*v)))
    if not lunar:
        for x in range(0,1280,48): d.line((x,160,x,590),(140,183,249,18))
        for y in range(162,590,48): d.line((0,y,1280,y),(140,183,249,18))
    else:
        for _ in range(330):
            x,y=rng.randrange(1280),rng.randrange(550)
            r=rng.choice((.5,.5,1,1.4))
            oval(d,x,y,r,r,(200,239,255,rng.randint(60,225)))
        for j,c in enumerate(['#344a77','#5971a0','#8293b5']):
            pts=[(x,465+j*44+30*sin(x*.012+j)+rng.randint(-13,13)) for x in range(0,1301,25)]
            d.polygon(pts+[(1300,720),(0,720)],c)
        d.ellipse((-420,540,1780,990),'#9eafc9')
        for _ in range(90):
            x,y=rng.randrange(1280),rng.randrange(587,720)
            r=rng.randrange(2,28)
            oval(d,x,y,r,r*.21,'#657da5')
            d.arc((x-r,y-r*.21,x+r,y+r*.21),0,175,ice,1)
    return im

def explorer(d,x,y,k,side,t):
    def box(a,b,w,h,c,r=9):
        u=x+side*a*k
        d.rounded_rectangle((u-w*k/2,y+(b-h/2)*k,u+w*k/2,y+(b+h/2)*k),r*k,c)
    def disk(a,b,w,h,c): oval(d,x+side*a*k,y+b*k,w*k,h*k,c)
    def path(pts,c,width):
        d.line([(x+side*a*k,y+b*k) for a,b in pts],c,max(1,int(width*k)),joint='curve')
    disk(-20,149,107,9,(22,30,60,130))
    box(-47,32,42,109,'#8fa4c7')
    path([(-46,4),(-56,-107)],ice,3)
    disk(-56,-107,5,5,aqua)
    for a in [-25,25]:
        box(a,100,39,85,'#a6bfdb')
        box(a,91,32,63,ice)
        box(a,109,39,9,'#f0783c')
        box(a+4,137,47,22,navy)
        box(a+6,132,43,16,ice)
    box(0,29,99,108,'#b1c6df',24)
    box(7,22,82,87,ice,18)
    box(18,20,50,35,navy)
    for j in range(3): box(6+j*12,17,6,6,[gold,aqua,blue][j],2)
    box(-34,27,32,83,'#7996c2',15)
    box(-34,22,29,66,ice,14)
    box(-34,38,30,10,'#eb723e',1)
    disk(-34,62,15,15,ice)
    disk(0,-36,60,61,'#a9bedd')
    disk(2,-42,58,57,ice)
    disk(14,-40,48,44,navy)
    disk(17,-42,43,37,'#bf561e')
    disk(18,-48,41,30,'#ffb03b')
    disk(22,-54,35,22,'#ffda78')
    disk(31,-61,14,5,'#fffae1')
    disk(-40,-39,18,23,blue)
    disk(-40,-39,13,18,ice)
    disk(-40,-39,7,11,navy)
    path([(-40,-36),(-29,-12),(10,-8)],navy,3)
    disk(10,-8,6,4,aqua if sin(9*t)>0 else '#339094')

def lunar_scene(d,mode,t,p,label):
    x,y=1102+4*t,194-2*t
    for r in range(91,69,-3): oval(d,x,y,r,r,(73,170,255,12))
    oval(d,x,y,70,70,'#468df0',ice,2)
    d.polygon([(x+a,y+b) for a,b in [(-58,-31),(-21,-60),(1,-47),(-9,-26),(15,-12),(3,1),(-33,-6)]],aqua)
    d.polygon([(x+a,y+b) for a,b in [(-20,0),(16,12),(3,37),(-19,59),(-11,24)]],aqua)
    d.arc((x-58,y-58,x+58,y+58),201,298,ice,5)
    if mode=='headset':
        explorer(d,352,454,2.4,1,t)
        for j in range(49):
            h=6+52*abs(sin(j*.17+t*3)*cos(j*.57-t*7))
            u=661+j*10
            d.rounded_rectangle((u,370-h,u+5,370+h),3,aqua if j<25 else gold)
        label(d,892,475,'耳机  →  空气  →  鼓膜',28,ice)
        return
    gap=150+45*p if mode=='moon' else 321
    for side in [1,-1]:
        explorer(d,640-side*gap,399,1.22,side,t)
    if mode=='radio':
        for j in range(5):
            f=(t*.52+j/5)%1
            u=640-gap-68+(2*gap+136)*f
            v=268-92*sin(pi*f)
            oval(d,u,v,7,7,gold)
        points=[(x,268-92*sin(pi*(x-251)/778)+19*sin((x-251)*.096-10*t)) for x in range(251,1030)]
        d.line(points,aqua,3)
        label(d,640,348,'无线电信号',26,aqua)
    else:
        for j in range(0 if mode=="vacuum" else 3):
            r=13+(t*70+j*21)%63
            u=640-gap+77
            d.arc((u-r,350-r,u+r,350+r),-35,35,(255,201,82,int(255*(76-r)/63)),4)
        if mode=='vacuum':
            label(d,640,321,'近乎真空',34,gold)
            for j in range(8):
                u=478+j*42
                d.line((u,365,u+18,365),blue,3)
            d.line((625,349,655,381),gold,5)
            d.line((655,349,625,381),gold,5)

def speaker(d,t):
    v=sin(t*11)
    d.rounded_rectangle((154,168,486,576),38,'#435e88')
    d.rounded_rectangle((142,163,464,569),38,'#202f4e',blue,3)
    for r,c in [(144,navy),(132,'#81a1cb'),(128,navy),(115,'#304975'),(106,'#162745'),(92,'#284267'),(69,'#193153'),(56,navy),(49,aqua)]:
        oval(d,303,386,r+v*6,r+v*6,c)
    for x in range(200,406,17): oval(d,x,203,4,4,gold if x<300+v*80 else blue)
    d.polygon([(521,327),(674,218),(674,514),(521,405)],'#466990')
    d.rounded_rectangle((500,312,562,420),10,ice)
    oval(d,674+v*19,366,39,149,navy,aqua,6)
    for j in range(6):
        r=80+(t*166+68*j)%408
        d.arc((674-r,366-r,674+r,366+r),-27,27,(87,232,223,int((490-r)*.58)),5)

def air(d,mode,t,label):
    if mode=="compression": t*=.56
    mid=368
    for j in range(-5,6):
        for k in range(46):
            x=103+24*k
            phase=x*.022-t*4.5
            u=x+28*sin(phase)
            y=mid+j*25
            c=(102,232,231,int(160-85*cos(phase)))
            oval(d,u,y,5,5,c)
    if mode=='particle':
        x=103+24*22
        u=x+28*sin(x*.022-t*4.5)
        d.line((x-33,mid,x+33,mid),gold,3)
        oval(d,u,mid,21,21,(255,180,42,45),gold,2)
        oval(d,u,mid,10,10,gold)
        d.line((u,mid-24,u,213),gold,2)
        label(d,u,188,'追踪一颗分子',24,gold)
    elif mode=='wave':
        u=116+((t*4.5+pi-116*.022)%(2*pi))/.022
        for j in range(4):
            x=u+j*2*pi/.022
            if x<1170: d.rounded_rectangle((x-33,214,x+33,520),31,(87,232,223,30))
        d.line((265,555,1025,555),gold,4)
        d.polygon([(1025,542),(1050,555),(1025,568)],gold)
        label(d,640,590,'传播方向',22,gold)
    else:
        for j,c,txt in [(1,gold,'密'),(0,aqua,'疏')]:
            x=(t*4.5+j*pi+2*pi)/.022
            label(d,x,185,txt,27,c)
            d.line((x,208,x,230),c,2)

def ear(d,t,label):
    # Cross section, entrance on the left.
    d.rounded_rectangle((421,196,1010,549),126,'#934c59')
    d.rounded_rectangle((451,213,993,527),104,'#ed8e76')
    d.rounded_rectangle((348,309,963,433),60,navy)
    for j in range(8):
        x=105+(t*237+j*103)%824
        d.arc((x-95,320,x,422),-56,56,aqua,4)
    v=11*sin(14*t)
    d.line([(924+v*sin(pi*j/120)-j*.26,311+j) for j in range(121)],gold,9)
    d.line((910,370,1000,368,1030,315),ice,11)
    for j in range(350):
        a=j*.043
        r=83-j*.2
        oval(d,1091+r*cos(a),372+r*sin(a),7,7,'#91c6ff')
    label(d,649,265,'外耳道',26,navy)
    d.line((917,438,947,549),gold,2)
    label(d,947,574,'鼓膜',25,gold)

def frame(title,s,i,n,f,fps,label):
    mode=s['mode']
    lunar=mode in ('moon','radio','vacuum','headset')
    im=sky(lunar).copy()
    d=ImageDraw.Draw(im,'RGBA')
    t=(f-s['start'])/fps
    p=min(1,t/2)
    if lunar: lunar_scene(d,mode,t,p,label)
    elif mode=='speaker': speaker(d,t)
    elif mode=='ear': ear(d,t,label)
    else: air(d,mode,t,label)
    label(d,64,45,'HELIOCUE     /     '+title,21,aqua,anchor='lm')
    label(d,62,105+int(14*(1-p)**6),s['label'],49,ice,anchor='lm',bold=1)
    label(d,1215,48,f'{i+1:02}    /    {n:02}',22,ice,anchor='rm')
    d.rounded_rectangle((48,612,1232,695),28,(6,13,31,236))
    line=next(l for l,e in zip(s['lines'],s['ends']) if f<e)
    label(d,640,651,line.rstrip('。，'),34,ice,limit=1110)
    d.rectangle((0,714,1280*(i+(f-s['start']+1)/(s['end']-s['start']))/n,720),aqua)
    return im
