import os,sys;os.environ['SET']='set_r.py';sys.argv=['x']
exec(open('film_r.py').read())
import numpy as np
from PIL import Image
def save(p,w=1080,h=1350,spp=12):
    shoot(p,w,h,spp);a=np.asarray(Image.open(p),'f4')/255*1.24;a=np.clip(a,0,1)**1.10;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.18,0,1)*255).astype('u1')).save(p,quality=94)
T0_=1.12
pose(T0_);look((SDX-.50,2.35,2.75),(SDX+.10,SDY,2.60),36,None,9);save('g1.jpg')
pose(37.9);look((.15,7.9,2.0),(-.25,1.36,1.75),31,None,11);save('g3.jpg')
