# Replaces the odd reflection in the vanity mirror of clips/2-hand.mp4 (frames 46-73). Usage: python3 mirror.py <dir with %03d.png frames>
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D=sys.argv[1]; K={46:(-21,124,19,240),49:(7,144,42,240),52:(36,160,63,240),55:(61,171,80,240),58:(80,180,92,243),61:(98,187,103,243),64:(110,191,112,246),67:(122,191,121,244),70:(134,195,127,246),73:(143,197,132,248)}
ks=sorted(K); S=4
for f in range(44,74):
    xl,xr,t,b=[np.interp(f,ks,[K[k][i] for k in ks]) for i in range(4)]
    if f<46: d=(46-f)*10; xl-=d; xr-=d*.7; t-=d*.8
    xl+=60; xr+=60
    p=f'{D}/{f:03d}.png'; im=Image.open(p).convert('RGB'); c=im.crop((380,840,700,1140))
    m=Image.new('L',(320*S,300*S),0); d=ImageDraw.Draw(m); r=(xr-xl)/2
    d.ellipse([v*S for v in (xl,t,xr,t+2*r)],fill=255); d.rectangle([v*S for v in (xl,t+r,xr,b)],fill=255)
    m=m.resize((320,300),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8))
    y,x=np.mgrid[0:300,0:320].astype(float); u=(x-xl)/(xr-xl); v=(y-t)/(b-t); q=(f-44)/29
    base=np.array([206,194,218])*(1-q)+np.array([196,184,203])*q
    g=base+((.5-v)*16)[...,None]+(14*np.exp(-((u-.55+.35*(v-.5))/.18)**2))[...,None]
    a=np.interp(f,[44,46,71,74],[0,1,1,.2]); fill=Image.fromarray(np.clip(g,0,255).astype('uint8'))
    c=Image.composite(fill,c,m.point(lambda z:int(z*a))); im.paste(c,(380,840)); im.save(p)
