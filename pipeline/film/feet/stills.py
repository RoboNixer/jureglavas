import sys;sys.argv=['x']
exec(open('film.py').read())
import json as _j
from PIL import Image
cs=open('comp.py').read();NS={};sys.argv=['c'];exec(cs[:cs.index("FR=sorted(glob")].replace("GR=[rng","GR_=[rng"),NS)
def big(p,s,k=None):
    shoot(p,1080,1920,14);a=np.asarray(Image.open(p),'f4');gm,sat,ex=NS['GRD'][s];a=255*(np.clip(a*ex,0,255)/255)**gm;l=a.mean(2,keepdims=True);a=l+(a-l)*sat
    if k:a=a*np.array([1.04,.93,.76],'f4');NS['TIPS']={str(k):tips(k/24,s==16)};a=NS['sparks'](a,k,s)
    Image.fromarray(np.clip(a,0,255).astype('u1')).save(p,quality=94)
os.makedirs('st',exist_ok=True)
pose(10.9);night([(.30,.24,'#ffd45e',.55,1.1),(.72,.42,'#ff5a7a',.35,.9)]);packets(6);feet(((.52,-.30,.03),(.46,.30,.05),(.55,-.20,.04),(.60,.40,.05)));look((0,-.06,1.10),(0,2.9,.98),30,f=1.35,fs=6);big('st/s1.jpg',9)
S.render.resolution_x,S.render.resolution_y=1080,1920;pose(28.6);look((0+60,-3.05,.78),(60,-.6,.36),46,f=2.0,fs=7);big('st/s3.jpg',16,686)
