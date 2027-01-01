import os,sys;os.environ['SET']='set20_r.py';sys.argv=['x']
exec(open('film_r.py').read())
import numpy as np
from PIL import Image
def save(p,w=1080,h=1350,spp=14):
    shoot(p,w,h,spp);a=np.asarray(Image.open(p),'f4')/255*1.26;a=np.clip(a,0,1)**1.06;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.12,0,1)*255).astype('u1')).save(p,quality=94)
if not os.path.exists('g1.jpg'):pose(46.6);clocks(7,6,5,46.6,'o19');tree(NTE,True);norman(-.10,-1.05,-.10,0,.5,neck=-.04,nyaw=-.42,hyaw=-.78,head=.02,roll=.25,look=(-.05,0),lid=.10,ear=.12,tail=.95,tong=.8);BW_['k'][0].location=(.40,-1.25,0);BW_['k'][1].full(.9);cam_(.03,-4.45,.55,.03,-.9,.27,58,9);save('g1.jpg')
pose(42.6);cam_(6.60,-3.55,.60,6.60,-.9,.20,56,9);save('g3.jpg')
