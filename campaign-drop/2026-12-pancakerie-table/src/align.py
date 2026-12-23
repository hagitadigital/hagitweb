# Aligns the three edited plates to table-pistache.png (affine fit from phase correlation) and writes 1080-wide-ready JPGs.
from PIL import Image; import numpy as np, os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/plates'); os.makedirs('aligned',exist_ok=True)
L=lambda im:np.asarray(im.convert('L')).astype(float)
A=Image.open('table-pistache.png').convert('RGB'); a=L(A)
PTS=[(0,1000),(20,1750),(1250,1000),(600,1650),(20,2250),(0,760),(1050,760),(1100,1500),(300,1700),(1200,600),(200,600)]
def shift(a,b,x,y,s=256):
  w=np.outer(np.hanning(s),np.hanning(s)); g=lambda m:(m[y:y+s,x:x+s]-m[y:y+s,x:x+s].mean())*w
  F=np.fft.fft2(g(a))*np.conj(np.fft.fft2(g(b))); c=np.fft.ifft2(F/(abs(F)+1e-3)).real
  i=np.unravel_index(c.argmax(),c.shape); return [int((v+s//2)%s-s//2) for v in i]
for n in('fraise','noisette','citron'):
  im=Image.open(f'table-{n}.png').convert('RGB'); M=np.array([[1,0,0],[0,1,0]],float)
  for it in range(3):
    w=im.transform(im.size,Image.AFFINE,M.ravel(),Image.BICUBIC); b=L(w)
    src=[];dst=[]
    for x,y in PTS:
      dy,dx=shift(a,b,x,y); src.append((x+128,y+128,1)); q=np.array([x+128-dx,y+128-dy,1]); dst.append(M@q)
    src=np.array(src,float);dst=np.array(dst)
    for _ in range(3):
      K=np.linalg.lstsq(src,dst,rcond=None)[0]; r=abs(src@K-dst).max(1); ok=r<4; src,dst=src[ok],dst[ok]
    M=K.T
  # reflect-pad the source so the shifted edges never go black
  PAD=40; pad=Image.fromarray(np.pad(np.asarray(im),((PAD,PAD),(PAD,PAD),(0,0)),'reflect'))
  Mp=M.copy(); Mp[:,2]+=PAD
  w=pad.transform(im.size,Image.AFFINE,Mp.ravel(),Image.BICUBIC)
  print(n,M.round(4).tolist(),'residual',[shift(a,L(w),x,y) for x,y in PTS]); w.save(f'aligned/{n}.jpg',quality=94)
A.save('aligned/pistache.jpg',quality=94)
