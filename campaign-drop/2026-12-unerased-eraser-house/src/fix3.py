# v3: the translucent house (eraser-house-03a.png) with the real UNERASED bottles. Reuses the helpers in fix.py.
import fix, numpy as np
from PIL import Image, ImageFilter, ImageChops
im=Image.open(fix.H+'/eraser-house-03a.png').convert('RGB')
# nightstand a little wider, so the wider bottle stands on it
st=im.crop((692,1116,776,1226)).resize((118,110),Image.LANCZOS); n=im.copy(); n.paste(st,(658,1116))
im=Image.composite(n,im,fix.soft([(658,1117),(775,1117),(775,1225),(658,1225)],.6))
# sleeve: the word was cut to UNERASE; write it whole
A=np.asarray(im).astype(float); y0,y1,x0,x1=1868,1916,118,263
t=np.linspace(0,1,y1-y0)[:,None,None]; A[y0:y1,x0:x1]=A[y0-4:y0,x0:x1].mean(0)*(1-t)+A[y1:y1+4,x0:x1].mean(0)*t+np.random.default_rng(1).normal(0,1.2,(y1-y0,x1-x0,1))
im=Image.fromarray(np.clip(A,0,255).astype('uint8'))
g=np.asarray(fix.line.convert('L').crop((132,288,302,317))).astype(float); g=np.clip((g/np.percentile(g,80)-.45)/.5,0,1)
w=Image.fromarray((g*200+55).astype('uint8')).resize((148,25),Image.LANCZOS).rotate(2.4,expand=True,fillcolor=255,resample=Image.BICUBIC).filter(ImageFilter.GaussianBlur(.8))
L=Image.new('L',im.size,255); L.paste(w,(103,1876)); im=ImageChops.multiply(im,Image.merge('RGB',[L]*3))
# old caps out of the way: fill sideways from the clean background
A=np.asarray(im).astype(float)
def fill(x0,x1,y0,y1,l=None,r=None):
    a=A[y0:y1,x0-3:x0].mean(1) if l is None else A[y0:y1,l-3:l].mean(1); b=A[y0:y1,x1:x1+3].mean(1) if r is None else A[y0:y1,r:r+3].mean(1)
    t=np.linspace(0,1,x1-x0)[None,:,None]; A[y0:y1,x0:x1]=a[:,None]*(1-t)+b[:,None]*t
fill(712,760,958,1024); fill(878,930,1070,1134); fill(637,667,1428,1488); fill(736,748,2080,2146,l=752)
im=Image.fromarray(np.clip(A,0,255).astype('uint8'))
fix.im=im; fix.orig=im.copy()
fix.bottle(250,0,718,1116,156,(1,.86,.88),True)
fix.bottle(579,0,895,1238,165,(1,.86,.76))
fix.bottle(908,0,643,1590,160,(.88,1,.88))
fix.bottle(1566,0,712,2255,172,(1,.94,.7))
q=lambda *p:[(990+(p[i]-4)/2.333,1280+(p[i+1]-712)/2.333) for i in range(0,len(p),2)]
# held bottle: between the fingers, no floor shadow
b=fix.im.copy(); fix.bottle(1237,0,1109,1535,171,(.95,.9,1),shadow=False); m=Image.new('L',b.size,0); m.paste(255,(1040,1360,1180,1541)); fix.im=Image.composite(fix.im,b,m)
for f in (q(170,880,178,912,200,934,232,928,332,925,425,908,560,912,560,760,300,780),q(214,1352,236,1326,300,1310,380,1294,480,1286,700,1300,700,1410,214,1410)):
    fix.im=Image.composite(fix.orig,fix.im,fix.soft(f,.9))
fix.im.save(fix.H+'/../out/eraser-house-v3.jpg',quality=95)
