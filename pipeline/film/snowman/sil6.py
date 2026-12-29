# front-view shadow people for a winter garden: dad, mum (bobble hats, coats), Leo jumping. contours in metres, feet at z=0
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json,cv2,math
SC=700
class Cv:
    def __init__(s,w=2.2,h=2.6):s.im=Image.new('L',(int(w*SC),int(h*SC)),0);s.d=ImageDraw.Draw(s.im);s.w,s.h=w,h
    def p(s,x,z):return((x+s.w/2)*SC,(s.h-.15-z)*SC)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        for (a,b),(r0,r1) in zip(zip(pts,pts[1:]),zip(rs,rs[1:])):
            for k in range(41):u=k/40;s.el(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,r0+(r1-r0)*u,r0+(r1-r0)*u)
    def out(s):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(.018*SC)));c,_=cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        return[[[round(float(x/SC-s.w/2),4),round(float(s.h-.15-y/SC),4)] for x,y in cv2.approxPolyDP(q,.7,True)[:,0].astype('f4')] for q in c if len(q)>40]
def body(H,hh,arms,legs,z0=0,hair=0,coat=1.0,hat=1,lean=0):
    c=Cv();L=.46*H;sh=H-1.42*hh+z0;hip=L+z0;w=.115*H*coat;hw=.085*H*coat
    k=1.75 if hair else 1.18;c.poly((-.045*H+lean,sh+.055*H),(.045*H+lean,sh+.055*H),(w*.86+lean,sh+.012*H),(w*.92+lean,sh-.05*H),(hw*.92+lean*.5,(sh+hip)/2),(hw*k,hip-.10*H),(-hw*k,hip-.10*H),(-hw*.92+lean*.5,(sh+hip)/2),(-w*.92+lean,sh-.05*H),(-w*.86+lean,sh+.012*H))
    c.limb([(lean,sh),(lean,H-hh+z0)],[.042*H,.036*H]);c.el(lean,H-.52*hh+z0,.42*hh,.52*hh)
    if hair:c.limb([(lean-.30*hh,H-.5*hh+z0),(lean-.34*hh,H-1.05*hh+z0)],[.16*hh,.10*hh]);c.limb([(lean+.30*hh,H-.5*hh+z0),(lean+.34*hh,H-1.05*hh+z0)],[.16*hh,.10*hh])
    if hat:c.el(lean,H-.30*hh+z0,.47*hh,.40*hh);c.el(lean,H+.14*hh+z0,.19*hh,.18*hh)
    for (kx,kz),(fx,fz) in legs:s=1 if fx>=0 else -1;c.limb([(s*hw*.55,hip-.06*H),(kx,kz+z0),(fx,fz+z0),(fx+s*.03*H,fz+z0-.005)],[.058*H*coat,.043*H,.035*H,.032*H])
    for (ex,ez),(hx,hz) in arms:s=1 if ex>=0 else -1;c.limb([(s*w*.82+lean,sh-.01*H),(ex+lean,ez+z0),(hx+lean,hz+z0)],[.036*H*coat,.031*H,.026*H]);c.el(hx+lean,hz+z0,.034*H,.036*H)
    return c.out()
D={}
D['dad']=body(1.82,.235,[((-.46,1.34),(-.70,1.30)),((.42,1.66),(.40,1.98))],[((-.13,.46),(-.17,.03)),((.13,.46),(.17,.03))],coat=1.12)
D['mum']=body(1.66,.225,[((-.38,1.42),(-.46,1.70)),((.36,1.44),(.48,1.68))],[((-.10,.42),(-.12,.03)),((.10,.42),(.13,.03))],hair=1)
for i,(h,a) in enumerate(((0,.75),(.10,.95),(.20,1.0),(.10,.95))):   # Leo, 1.16 m, jumps
    k=h/.20;D[f'leo{i}']=body(1.16,.21,[((-.27,.93+.05*k),(-.36,1.10+.16*k)),((.27,.93+.05*k),(.36,1.10+.16*k))],[((-.10-.07*k,.29+.02*k),(-.09-.13*k,.03+.03*k)),((.10+.07*k,.29+.02*k),(.09+.13*k,.03+.03*k))],coat=1.25)
json.dump(D,open('sil.json','w'));S=Image.new('L',(1500,520),255);d=ImageDraw.Draw(S);X=130
for k in D:
    for q in D[k]:d.polygon([(X+a*230,490-b*230) for a,b in q],fill=30)
    X+=240
S.save('sil.jpg')
