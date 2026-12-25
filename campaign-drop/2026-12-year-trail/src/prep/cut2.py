import numpy as np,onnxruntime as ort,os,sys
from PIL import Image,ImageDraw
R='/home/user/hagitweb/';O=os.environ['A']+'/'
so=ort.SessionOptions();so.intra_op_num_threads=2
s=ort.InferenceSession('/tmp/claude-0/s/475359236009/scratchpad/isnet.onnx',so,providers=['CPUExecutionProvider'])
J={'0':[('images/fashion-wing/light/sage.webp','her-sage',0),('images/fashion-wing/light/dusk.webp','her-dusk',0),('trame/assets/build-8-reveal.webp','pop/trame',1),('one-of-one/assets/by-1.webp','pop/noa',1),('unerased/assets/bottle.webp','pop/unerased',1)],
'1':[(f'chasen/img/glass_{n}.webp',f'glass/{n}',1) for n in('classic','bleu','fraise','hojicha','yuzu')]+[('miel/assets/slice-rose.webp','pop/slice',1)]}[sys.argv[1]]
for src,dst,crop in J:
    im=Image.open(R+src).convert('RGB')
    a=np.asarray(im.resize((1024,1024)),np.float32)/255-.5
    m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0]
    m=(m-m.min())/(m.max()-m.min());m=np.clip((m-.12)/.76,0,1)
    im.putalpha(Image.fromarray((m*255).astype('uint8')).resize(im.size,Image.LANCZOS))
    if crop: im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox())
    im.save(O+dst+'.webp',quality=92);print(dst,im.size)
