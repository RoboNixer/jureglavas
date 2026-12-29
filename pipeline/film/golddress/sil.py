# two dancers as outlines (metres, x along the wall, z up): she in a long gown on the left, Gran on the right, hands joined up high and low, swaying
import cv2 as _cv
from PIL import Image as _I,ImageDraw as _D,ImageFilter as _F
_SC=520;_W,_H=2.8,2.3
class _C:
    def __init__(s,fx=1,x0=0,z0=0,rot=0):s.fx,s.x0,s.z0,s.rot=fx,x0,z0,rot
    def T(s,x,z):x*=s.fx;c,q=math.cos(s.rot),math.sin(s.rot);return(s.x0+x*c+z*q,s.z0+z*c-x*q)
    def p(s,x,z):a,b=s.T(x,z);return((a+_W/2)*_SC,(_H-.1-b)*_SC)
    def el(s,x,z,rx,rz):a,b=s.p(x,z);DR_.ellipse((a-rx*_SC,b-rz*_SC,a+rx*_SC,b+rz*_SC),fill=255)
    def poly(s,*q):DR_.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=22
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):
                u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.002,q[2]);s.el(q[0],q[1],r,r)
def _head(c,x,z,hh,hair,sw):   # profile looking to -x
    c.el(x+.03*hh,z+.05*hh,.44*hh,.45*hh);c.el(x-.10*hh,z-.17*hh,.27*hh,.27*hh);c.el(x-.20*hh,z+.16*hh,.22*hh,.20*hh);c.poly((x-.33*hh,z+.08*hh),(x-.52*hh,z-.10*hh),(x-.30*hh,z-.14*hh));c.el(x-.36*hh,z-.22*hh,.055*hh,.04*hh);c.el(x-.36*hh,z-.29*hh,.05*hh,.035*hh);c.el(x-.30*hh,z-.42*hh,.09*hh,.07*hh)
    if hair=='bun':c.el(x+.34*hh,z+.42*hh,.20*hh,.19*hh)
    else:c.limb([(x+.20*hh,z+.18*hh),(x+(.50+.25*sw)*hh,z-.05*hh),(x+(.55+.5*sw)*hh,z-(.55-.2*sw)*hh),(x+(.42+.7*sw)*hh,z-(1.05-.3*sw)*hh)],[.18*hh,.19*hh,.16*hh,.04*hh])
def dancers(t):
    global DR_
    im=_I.new('L',(int(_W*_SC),int(_H*_SC)),0);DR_=_D.Draw(im);b=2*pi*t/1.1;s=math.sin(b);s2=math.sin(b*2)
    hop=.018*abs(math.sin(b));A=_C(-1,-.40+.05*s,hop,.05*s);G=_C(1,.40+.05*s,.018*abs(math.cos(b)),.05*s)
    # she: slim, gown that swings
    H=1.66;hh=.225;_head(A,-.02,H-.5*hh,hh,'long',.5+.5*s);A.limb([(0,H-.85*hh),(.01,H-1.25*hh)],[.035,.042]);A.limb([(.01,1.33),(.01,1.20),(.012,1.08),(.012,.95)],[.080,.082,.066,.092]);w=.05*s;A.limb([(.012,.95),(.0-w*.3,.70),(-.0-w,.42),(-.0-w*2,.16)],[.092,.105,.150,.10]);A.poly((-.095,.80),(.115,.80),(.31-w*3,.03),(.20-w*3,.0),(.05-w*3,.025),(-.10-w*3,.0),(-.27-w*3,.03))
    # Gran: shorter, rounder, skirt to the shin, bun
    H2=1.50;h2=.215;_head(G,-.03,H2-.5*h2,h2,'bun',0);G.limb([(0,H2-.85*h2),(.015,H2-1.2*h2)],[.036,.050]);G.limb([(.02,1.18),(.025,1.05),(.02,.90)],[.105,.115,.120]);G.poly((-.10,.95),(.14,.95),(.27+w*2,.34),(.12+w*2,.31),(-.05+w*2,.33),(-.21+w*2,.32));G.limb([(.05,.36),(.055,.10)],[.040,.028]);G.limb([(-.04,.36),(-.045,.10)],[.040,.028]);G.limb([(.07,.045),(-.05,.035)],[.034,.026]);G.limb([(-.03,.045),(-.15,.035)],[.034,.026])
    # arms in wall coordinates: one pair high like an arch, one pair low
    Z=_C();a=A.T(.0,1.34);g=G.T(.02,1.19);hi=(.02+.06*s,1.80+.03*s2);lo=(.0+.07*s,1.02+.04*s2)
    Z.limb([a,((a[0]+hi[0])/2-.05,1.55),hi],[.040,.031,.022]);Z.limb([g,((g[0]+hi[0])/2+.08,1.47),hi],[.046,.034,.022]);Z.el(hi[0],hi[1],.030,.030);Z.limb([a,((a[0]+lo[0])/2-.02,1.09),lo],[.038,.030,.022]);Z.limb([g,((g[0]+lo[0])/2+.03,1.00),lo],[.046,.034,.022]);Z.el(*lo,.028,.028)
    m=np.asarray(im.filter(_F.GaussianBlur(3)));cs,hr=_cv.findContours((m>127).astype('u1'),_cv.RETR_CCOMP,_cv.CHAIN_APPROX_NONE);R=[]
    for q,h_ in zip(cs,hr[0]):
        if h_[3]>=0 or len(q)<30:continue
        ch=[k for k in range(len(cs)) if hr[0][k][3]==list(map(id,cs)).index(id(q)) and len(cs[k])>40];P=[tuple(v) for v in _cv.approxPolyDP(q,.8,True)[:,0]]
        for k in ch:   # cut a slit to every hole, so one polygon is enough
            Q=[tuple(v) for v in _cv.approxPolyDP(cs[k],.8,True)[:,0]];d,i,j=min(((p[0]-r[0])**2+(p[1]-r[1])**2,i,j) for i,p in enumerate(P) for j,r in enumerate(Q));P=P[:i+1]+Q[j:]+Q[:j+1]+P[i:]
        R.append([(x/_SC-_W/2,_H-.1-y/_SC) for x,y in P])
    return R
if __name__=='__main__':
    import math,numpy as np;pi=math.pi
