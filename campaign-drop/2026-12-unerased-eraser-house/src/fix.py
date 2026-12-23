# Puts the real UNERASED bottles (unerased/assets/line.webp) into the rooms and cleans the misspelt labels.
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import numpy as np, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,'../../..')
im=Image.open(H+'/eraser-house-02.png').convert('RGB'); orig=im.copy()
line=Image.open(R+'/unerased/assets/line.webp').convert('RGB').crop((0,260,1800,900))
def soft(poly,blur=.8,size=im.size):
    m=Image.new('L',size,0); ImageDraw.Draw(m).polygon(poly,fill=255); return m.filter(ImageFilter.GaussianBlur(blur))
def erase_text(poly,k=11):           # grey closing: thin dark strokes vanish, shading stays
    global im
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; b=(int(min(xs))-20,int(min(ys))-20,int(max(xs))+20,int(max(ys))+20)
    c=im.crop(b).filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k)).filter(ImageFilter.GaussianBlur(2))
    f=im.copy(); f.paste(c,b[:2]); im=Image.composite(f,im,soft(poly,1))
# --- labels
L=lambda x,y:(1000+x/3,1420+(y-660)/3)
erase_text([L(318,990),L(545,1030),L(535,1078),L(568,1082),L(566,1150),L(228,1092),L(236,1040),L(312,1050)])
erase_text([(210+400/3,1980+400/3),(210+765/3,1980+424/3),(210+765/3,1980+472/3),(210+400/3,1980+448/3)])
# "04 GRAPE" lifted from the real label
s=.728; a=np.deg2rad(10.65); T=np.array([1093.3,1487.3]); O=np.array([1127,293])
src=line.convert('L').crop((1150,346,1262,368)); g=np.asarray(src).astype(float); g=np.clip(g/np.percentile(g,85),0,1)
full=np.ones((640,1800)); full[346:368,1150:1262]=g
Minv=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]])/s; off=O-Minv@T
t=Image.fromarray((full*255).astype('uint8')).transform(im.size,Image.AFFINE,(Minv[0,0],Minv[0,1],off[0],Minv[1,0],Minv[1,1],off[1]),Image.BICUBIC,fillcolor=255)
im=Image.composite(ImageChops.multiply(im,Image.merge('RGB',[t]*3)),im,soft([L(318,985),L(560,1030),L(550,1080),L(305,1045)],1))
# --- bottles: centre x of each bottle in line.webp
def bottle(cx,room,x,bottom,h,tint,glow=False,keep=None,shadow=True):
    global im
    dx=cx-250; W=(80,30,420,500); c=line.crop((W[0]+dx,W[1],W[2]+dx,W[3]))
    d=ImageDraw.Draw(c); cream=c.getpixel((180-80,372-30)); d.rectangle((52,346,236,366),fill=cream)   # no size line on a miniature
    m=Image.new('L',c.size,0); d=ImageDraw.Draw(m); P=lambda *q:[(q[i]-80,q[i+1]-30) for i in range(0,len(q),2)]
    d.polygon(P(138,66,150,48,172,44,322,45,363,87,362,158,352,168,152,168,138,152),fill=255)
    d.rectangle((196-80,160-30,307-80,196-30),fill=255)
    d.rounded_rectangle((97-80,187-30,401-80,481-30),radius=52,fill=205)
    d.rounded_rectangle((122-80,205-30,378-80,450-30),radius=40,fill=255)
    d.rectangle((94-80,268-30,403-80,413-30),fill=255)
    k=h/438; sz=(round(c.width*k),round(c.height*k))
    c=c.resize(sz,Image.LANCZOS); m=m.resize(sz,Image.LANCZOS)
    A=np.asarray(c).astype(float)/255; A=A*(np.array(tint)*.45+.55)*(1.0 if glow else .95)
    if glow:
        yy=np.linspace(0,1,sz[1])[:,None,None]; w=np.clip((yy-.3)*5,0,1); A=A*(1-w)+(1-(1-A)*(1-.42*np.array([1,.86,.82])))*w
    c=Image.fromarray((np.clip(A,0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.35))
    px=round(x-(250-80)*k); py=round(bottom-(481-30)*k)
    if shadow and not glow:                      # contact shadow
        sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).ellipse((x-h*.36,bottom-5,x+h*.36,bottom+5),fill=110); sh=sh.filter(ImageFilter.GaussianBlur(4))
        im=Image.composite(ImageChops.multiply(im,Image.new('RGB',im.size,(120,95,90))),im,sh)
    im.paste(c,(px,py),m)
    if glow:
        yy,xx=np.mgrid[0:im.height,0:im.width]; r=np.hypot(xx-x,(yy-(bottom-h*.35)))/150
        B=np.asarray(im).astype(float)/255; g=(np.exp(-r*r*2.2)*.22)[...,None]*np.array([1,.72,.66]); B=1-(1-B)*(1-g); im=Image.fromarray((B*255).astype('uint8'))
    if keep: im=Image.composite(orig,im,soft(keep,.6))
Z=lambda x,y:(436+x,880+y)
bottle(250,0,436+379,880+346,136,(1,.86,.86),True,[Z(363,326),Z(376,326),Z(376,352),Z(363,352)])
bottle(579,0,436+720,880+411,146,(1,.88,.8))
bottle(908,0,436+315,880+698,147,(.9,.97,.88))
bottle(1566,0,436+403,880+1149,150,(1,.93,.74))
im.save(H+'/../out/eraser-house-v2.jpg',quality=94)
