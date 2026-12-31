import sys;sys.argv=['x']
exec(open('film.py').read())
def big(p,spp=24):shoot(p,1080,1350,spp)
street(*SEAS[3]);B8.at(-1.05,.10);look((-1.62,-3.55,1.35),(-1.62,1.2,1.42),40,fs=5.6);cam.dof.focus_distance=3.7;big('g1.jpg')
dawn(3.2,lamp=0);snowv('b');tree(B6.e,True);B8.at(1.02,.12,z=.03,yaw=.10);B6.at(1.86,.16,z=.03,yaw=-.08);tree(TIN,True);TIN.location=(1.86,.14,1.125);look((1.45,-4.4,1.55),(1.45,.4,1.42),42,fs=5.6);big('g3.jpg')
import numpy as np
from PIL import Image
for p in('g1.jpg','g3.jpg'):
    a=np.asarray(Image.open(p),'f4')/255*1.18;a=np.clip(a,0,1)**1.05;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.16,0,1)*255).astype('u1')).save(p,quality=94)
