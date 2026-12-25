# python3 prep.py <repo root> · enlarges the world photos to slide size, sharpens a touch and adds even grain
import sys,os,numpy as np
from PIL import Image,ImageFilter
R=sys.argv[1];O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
P={'velune-door':('velune/assets/street/shopfront.webp',1080,0,150,1080),'chasen-table':('chasen/assets/lecon/table.webp',2160,0,60,2160),'window':('signe/assets/street/window.webp',1080,0,505,1080)}
for n,(f,w,x,y,cw) in P.items():
    im=Image.open(os.path.join(R,f)).convert('RGB');h=round(im.height*w/im.width);im=im.resize((w,h),Image.LANCZOS).crop((x,y,x+cw,y+1350)).filter(ImageFilter.UnsharpMask(2.2,70,2))
    a=np.asarray(im).astype(float);a+=np.random.default_rng(3).normal(0,3.2,a.shape[:2])[...,None]
    Image.fromarray(a.clip(0,255).astype('uint8')).save(f'{O}/{n}.jpg',quality=94);print(n,im.size)
