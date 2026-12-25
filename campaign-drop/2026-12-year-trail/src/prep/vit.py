import cv2,numpy as np
from PIL import Image
v=cv2.cvtColor(np.asarray(Image.open('/home/user/hagitweb/miel/assets/vitrine-slices.webp').convert('RGB')),cv2.COLOR_RGB2BGR)
b=cv2.GaussianBlur(v,(0,0),1.5).astype(float);h,w=v.shape[:2]
fill=v.astype(float).copy();x0,x1=92,322
# mirror real glass texture from the clear strips on both sides, blended across the gap
for y in range(80,322):
    n=x1-x0;L=b[y,40:92][::-1];R=b[y,322:374][::-1]
    Lt=np.concatenate([L,L[::-1]]*3)[:n];Rt=np.concatenate([R[::-1],R]*3)[-n:]
    k=np.linspace(0,1,n)[:,None];k=k*k*(3-2*k);fill[y,x0:x1]=Lt*(1-k)+Rt*k
fill[80:322,x0:x1]=cv2.GaussianBlur(fill[80:322,x0:x1],(0,0),sigmaX=9,sigmaY=1.2)
m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array([[104,170],[112,120],[165,98],[235,125],[275,180],[308,200],[309,336],[104,328]])],255)
m=cv2.GaussianBlur(m,(0,0),4).astype(float)[...,None]/255
r=v*(1-m)+fill*m
# gold plate seen empty
S=4;p=np.zeros((h*S,w*S,3),np.uint8);a=np.zeros((h*S,w*S),np.uint8)
cv2.ellipse(a,(205*S,325*S),(111*S,14*S),1,0,360,255,-1)
g=np.zeros((h,w,3));xs=np.arange(w);t=np.clip((xs-94)/222,0,1);c=np.interp(t,[0,.2,.45,.7,1],[.62,.95,1.12,.85,.6])[None,:,None];g[:]=np.array([112,172,222])*c
yy=np.clip((np.arange(h)-311)/28,0,1)[:,None,None];g=g*(1.08-.3*yy)
a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).astype(float)[...,None]/255
r=np.clip(r*(1-a)+g*a,0,255)
keep=np.zeros((h,w));keep[331:]=1;keep=cv2.GaussianBlur(keep,(0,0),1)[...,None];r=r*(1-keep)+v*keep
r=r.astype('uint8');o=cv2.cvtColor(r,cv2.COLOR_BGR2RGB);Image.fromarray(o).save('src/assets/vitrine-empty.webp',quality=92);Image.fromarray(o[:,:560]).resize((840,810)).save('/tmp/claude-0/s/475359236009/scratchpad/k/v.jpg')
