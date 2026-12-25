import numpy as np,onnxruntime as ort
from PIL import Image,ImageFilter
R='/home/user/hagitweb/';O=R+'campaign-drop/2026-12-year-trail/src/assets/'
s=ort.InferenceSession('/tmp/claude-0/s/475359236009/scratchpad/isnet.onnx',providers=['CPUExecutionProvider'])
for n in('rose','honey'):
    im=Image.open(R+f'images/fashion-wing/light/{n}.webp').convert('RGB')
    a=np.asarray(im.resize((1024,1024)),np.float32)/255-.5
    m=s.run(None,{s.get_inputs()[0].name:a.transpose(2,0,1)[None]})[0][0,0]
    m=(m-m.min())/(m.max()-m.min());m=np.clip((m-.12)/.76,0,1)
    mk=Image.fromarray((m*255).astype('uint8')).resize(im.size,Image.LANCZOS)
    im.putalpha(mk);im.save(O+f'her-{n}.webp',quality=92)
    b=Image.new('RGB',im.size,'#2a4a8a');b.paste(im,(0,0),im);b.resize((900,508)).save(f'/tmp/claude-0/s/475359236009/scratchpad/k/her-{n}.jpg')
