# python3 prep.py <repo root> · enlarges the world photos to slide size, sharpens a touch and adds even grain
import sys,os,numpy as np
from PIL import Image,ImageFilter
R=sys.argv[1];O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
st=lambda w,n,y:(f'{w}/assets/street/{n}.webp',1080,0,y,1080)
P={'chasen-table':('chasen/assets/lecon/table.webp',2160,0,60,2160),'window':st('signe','window',505),'morning':st('velune','morning-spray',300),'queue':st('signe','morning-queue',335),'beach':st('bol','gordon-beach',420),'walk':('elvea/assets/street/bag-walking.webp',1080,0,0,1080),'bag':('encore/assets/touchpoints/bag-street.webp',1080,0,0,1080),'balcony':st('pardon-me','balcony',545),'shabbat':st('signe','shabbat-table',430)}
F={'velune':'shopfront','oreva':'shopfront','pancakerie':'shopfront','bol':'shopfront-shenkin','pardon-me':'shopfront-rothschild','unerased':'shopfront'}
for w,n in F.items():Image.open(f'{R}/{w}/assets/street/{n}.webp').convert('RGB').save(f'{O}/front-{w}.jpg',quality=93)
for n,(f,w,x,y,cw) in P.items():
    im=Image.open(os.path.join(R,f)).convert('RGB');h=round(im.height*w/im.width);im=im.resize((w,h),Image.LANCZOS).crop((x,y,x+cw,y+1350)).filter(ImageFilter.UnsharpMask(2.2,70,2))
    a=np.asarray(im).astype(float);a+=np.random.default_rng(3).normal(0,3.2,a.shape[:2])[...,None]
    Image.fromarray(a.clip(0,255).astype('uint8')).save(f'{O}/{n}.jpg',quality=94);print(n,im.size)
