import sys;sys.argv=['x']
exec(open('film_r.py').read())
def big(p,spp=16):shoot(p,1080,1350,spp)
pose(14.62);look((.02,-1.62,.50),(0,0,.47),50,fs=11);big('g1.jpg')
pose(42.0);look(OF+V((.0,-2.0,.62)),OF+V((0,.2,.50)),50,fs=12);big('g3.jpg')
import numpy as np
from PIL import Image
for p in('g1.jpg','g3.jpg'):
    a=np.asarray(Image.open(p),'f4')/255*1.10;a=np.clip(a,0,1)**1.28;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.18,0,1)*255).astype('u1')).save(p,quality=94)
