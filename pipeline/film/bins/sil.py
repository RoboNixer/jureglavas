import cv2
from PIL import Image,ImageDraw,ImageFilter
SC=220
class Cv:
    def __init__(s,w=3.6,h=2.2):s.im=Image.new('L',(int(w*SC),int(h*SC)),0);s.d=ImageDraw.Draw(s.im);s.w,s.h=w,h
    def p(s,x,z):return((x+s.w/2)*SC,(s.h-.15-z)*SC)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=26
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):
                u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.002,q[2]);s.el(q[0],q[1],r,r)
    def out(s,blur=.006):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(blur*SC)));c,_=cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);return [[(float(x/SC-s.w/2),float(s.h-.15-y/SC)) for x,y in cv2.approxPolyDP(q,.6,True)[:,0]] for q in c if len(q)>30]
def walter(ph):   # an old man in a flat cap and dressing gown, bent, stick in front, pulls a bin; faces -x; ph in radians
    c=Cv();b=.018*abs(math.sin(ph));L=[(math.cos(ph),max(0,math.sin(ph))),(-math.cos(ph),max(0,-math.sin(ph)))]
    hip=(.0,.84+b);sh=(-.17,1.27+b);hd=(-.33,1.45+b)
    for fx,up in L:X=.02-.17*fx;z=.05*up;c.limb([(.02,.55),(X*.5+.0,.30),(X+.01,.07+z)],[.07,.048,.032]);c.limb([(X+.03,.028+z),(X-.05,.030+z),(X-.13,.022+z)],[.030,.032,.020])
    c.limb([(-.15,1.25+b),(-.07,1.08+b),(.01,.88+b)],[.125,.135,.120]);c.poly((-.135,.95+b),(.125,.95+b),(.185,.36),(.02,.33),(-.165,.37));c.limb([(-.10,1.32+b),(.02,1.20+b),(.09,1.02+b)],[.06,.07,.06])
    c.limb([(-.20,1.30+b),(-.30,1.40+b)],[.060,.055]);c.el(hd[0],hd[1],.088,.108);c.el(hd[0]-.045,hd[1]-.06,.060,.058);c.limb([(hd[0]-.07,hd[1]+.015),(hd[0]-.120,hd[1]-.022),(hd[0]-.09,hd[1]-.035)],[.020,.021,.014]);c.el(hd[0]+.055,hd[1]-.01,.026,.036)
    c.el(hd[0]+.005,hd[1]+.082,.112,.052);c.limb([(hd[0]-.07,hd[1]+.070),(hd[0]-.165,hd[1]+.048)],[.026,.011])
    st=-.50-.10*math.cos(ph);hx,hz=-.44-.03*math.cos(ph),.90;c.limb([(-.20,1.22+b),(-.27,1.03+b),(hx,hz)],[.058,.050,.034]);c.el(hx,hz,.036,.036);c.limb([(hx+.060,hz+.030),(hx+.035,hz+.062),(hx-.005,hz+.060),(hx-.02,hz+.02)],[.012,.014,.014,.014]);c.poly((hx-.034,hz+.02),(hx-.004,hz+.02),(st+.016,0),(st-.014,0))
    c.limb([(-.12,1.22+b),(.10,1.05+b),(.34,.925)],[.055,.050,.038])
    ax,az,th=.83,.105,.50
    R=lambda x,z:(ax+x*math.cos(th)-z*math.sin(th),az+x*math.sin(th)+z*math.cos(th))
    c.poly(R(-.03,-.0),R(.46,-.0),R(.58,.84),R(-.08,.84));c.poly(R(-.12,.875),R(.66,.875),R(.66,.925),R(.52,.985),R(.02,.985),R(-.12,.925));c.poly(R(.05,.80),R(.42,.80),R(.42,.90),R(.05,.90));c.limb([R(-.05,.90),R(-.17,.945)],[.017,.017]);c.el(ax-.03,az,.125,.125);q0=c.p(ax-.03-.050,az+.050);q1=c.p(ax-.03+.050,az-.050);c.d.ellipse((*q0,*q1),fill=0);c.el(ax-.03,az,.018,.018)
    return c.out()
def birds():pass
if __name__=='__main__':
    import numpy as np,math
    S=Image.new('L',(792*2,484),0)
    for i in range(2):
        d=ImageDraw.Draw(S)
        for q in walter(i*1.2):d.polygon([((x+1.8)*220+i*792,(2.05-z)*220) for x,z in q],fill=255)
    S.save('sil_test.png')
