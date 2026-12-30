import sys;sys.argv=['x']
exec(open('film.py').read())
def big(p,spp=24):shoot(p,1080,1350,spp)
# 4:5 pictures with an empty strip for the page: 1 = the fan of presents low in the frame, 3 = both seats taken
day(5.6,t=.6);shelf('feb');use('A');fan(1,.6);look((.12,-1.66,2.14),(-.01,-.24,1.71),45,f=1.45,fs=6);big('g1.jpg')
coats(True,False);look(OB+V((.0,-2.75,1.10)),OB+V((0,.1,1.02)),46,fs=2.6);big('g3.jpg')
import numpy as np
from PIL import Image
for p in('g1.jpg','g3.jpg'):
    a=np.asarray(Image.open(p),'f4')/255*1.10;a=np.clip(a,0,1)**1.16;l=a.mean(2,keepdims=True);Image.fromarray((np.clip(l+(a-l)*1.16,0,1)*255).astype('u1')).save(p,quality=94)
