import os,sys;os.environ['SET']='set_r.py';sys.argv=['x']
exec(open('film_r.py').read())
def big(p,w=1080,h=1350,spp=14):shoot(p,w,h,spp)
pose(41.0);top(0,-.040,.50,0,50,.44,8);big('g3.jpg')
import numpy as np
from PIL import Image
for p in('g3.jpg',):
    a=np.asarray(Image.open(p),'f4')/255*1.20;a=np.clip(a,0,1)**1.10;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.12,0,1)*255).astype('u1')).save(p,quality=94)
