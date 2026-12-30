# phone screens: ui.js writes NAME_.png, the set uses the pre-saturated NAME.png
node ui.js && python3 - <<'P'
from PIL import Image;import numpy as np,glob
for p in glob.glob('*_.png'):
    x=np.asarray(Image.open(p).convert('RGB'),'f4')/255;l=x.mean(2,keepdims=True);x=np.clip(l+(x-l)*1.45,0,1)**1.25;Image.fromarray((x*255).astype('u1')).save(p.replace('_.png','.png'))
P
