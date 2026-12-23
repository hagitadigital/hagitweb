# Clean the misspelt 04 label in frames/3-house-open.png
import fix, numpy as np
from PIL import Image, ImageChops
p=fix.H+'/frames/3-house-open.png'; fix.im=Image.open(p).convert('RGB')
fix.erase_text([(1144,1707),(1229,1707),(1229,1736),(1144,1736)],9)
g=np.asarray(fix.line.convert('L').crop((1150,346,1262,368))).astype(float); g=np.clip(g/np.percentile(g,40),0,1)
w=Image.fromarray((g*255).astype('uint8')).resize((54,11),Image.LANCZOS)
L=Image.new('L',fix.im.size,255); L.paste(w,(1161,1713)); fix.im=ImageChops.multiply(fix.im,Image.merge('RGB',[L]*3)); fix.im.save(p)
