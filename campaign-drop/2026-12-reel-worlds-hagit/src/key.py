import sys,os
from rembg import remove,new_session
from PIL import Image
s=new_session(sys.argv[3] if len(sys.argv)>3 else 'isnet-general-use')
src,dst=sys.argv[1],sys.argv[2]; os.makedirs(dst,exist_ok=True)
fs=sorted(os.listdir(src)); fs=fs if len(sys.argv)<5 else fs[:int(sys.argv[4])]
for f in fs:
    remove(Image.open(os.path.join(src,f)),session=s,alpha_matting=False).save(os.path.join(dst,f))
print('done',len(fs))
