import numpy as np,cv2
from PIL import Image as PI,ImageDraw as PD,ImageFilter as PF_
class Cv:
    SCV=420
    def __init__(s,w=2.2,h=2.3):s.im=PI.new('L',(int(w*s.SCV),int(h*s.SCV)),0);s.d=PD.Draw(s.im);s.w,s.h=w,h
    def p(s,x,z):return((x+s.w/2)*s.SCV,(s.h-.1-z)*s.SCV)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=14
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):
                u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.002,q[2]);s.el(q[0],q[1],r,r)
    def out(s,blur=.006):
        a=np.asarray(s.im.filter(PF_.GaussianBlur(blur*s.SCV)));c,_=cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);R=[]
        for q in c:
            if len(q)<30:continue
            q=cv2.approxPolyDP(q,.6,True)[:,0].astype('f4');R.append([(float(x/s.SCV-s.w/2),float(s.h-.1-y/s.SCV)) for x,y in q])
        return R
import math
def _head(c,x,z,k=1,lean=0):   # mum's head in profile, facing +x, high pony tail that sticks out
    c.el(x,z,.078*k,.105*k);c.el(x+.030*k,z-.045*k,.052*k,.062*k);c.poly((x+.070*k,z+.030*k),(x+.112*k,z-.022*k),(x+.068*k,z-.034*k));c.limb([(x+.072*k,z-.050*k),(x+.084*k,z-.060*k)],[.012*k,.010*k]);c.el(x+.058*k,z-.090*k,.020*k,.020*k)
    c.el(x-.018*k,z+.028*k,.086*k,.086*k);c.el(x-.118*k,z+.075*k+lean*.004,.050*k,.048*k);c.limb([(x-.07*k,z+.05*k),(x-.10*k,z+.07*k)],[.040*k,.035*k])
def _body(c,x=0,b=0):   # jumper, trousers, long legs, slippers
    c.limb([(x+.0,1.44+b),(x-.012,1.34)],[.034,.040]);c.limb([(x-.012,1.27),(x+.004,1.12),(x-.006,.98),(x-.016,.86)],[.082,.090,.080,.098]);c.poly((x-.105,.93),(x+.082,.93),(x+.085,.84),(x-.112,.84))
    for q in(-.055,.050):c.limb([(x+q*.8,.84),(x+q-.004,.46),(x+q-.012,.09)],[.070,.050,.038]);c.limb([(x+q-.02,.035),(x+q+.11,.028)],[.034,.026])
def count_(b=0):   # mum counts: face in both hands, elbows out in front
    c=Cv();_head(c,.03,1.54+b,.92);_body(c,0,b);c.limb([(-.01,1.31),(.20,1.215),(.165,1.47+b)],[.046,.036,.022]);c.el(.140,1.52+b,.028,.052);c.limb([(.14,1.54+b),(.105,1.60+b)],[.020,.012]);return c.out(.004)
def call_(w=0):   # mum on the phone, the other hand waves about
    c=Cv();_head(c,.03,1.54,.92,w);_body(c);c.limb([(-.01,1.30),(-.16,1.20),(-.045,1.44)],[.050,.040,.026]);c.el(-.03,1.475,.030,.036);c.limb([(-.01,1.42),(.012,1.60)],[.018,.018])
    c.limb([(.0,1.30),(.15,1.12),(.31+.02*w,1.19+.07*w)],[.050,.038,.024]);c.el(.335+.02*w,1.21+.08*w,.028,.032)
    for q in(-.3,.2,.7):c.limb([(.34+.02*w,1.22+.08*w),(.34+.02*w+.055*math.cos(q+.5),1.22+.08*w+.055*math.sin(q+.5))],[.012,.008])
    return c.out(.004)
def hug_(p=0):   # she swings me... I swing her up: pig tails and legs in the air
    c=Cv(2.4,2.7);_head(c,-.17,1.54,.92);_body(c,-.21);x,z=.33,2.02;c.el(x,z,.082,.098);c.el(x+.018,z+.018,.086,.086);c.poly((x-.068,z+.02),(x-.108,z-.022),(x-.066,z-.034))
    c.limb([(x+.01,z-.09),(x+.03,z-.17)],[.030,.050]);c.limb([(x+.03,z-.17),(x+.05,z-.32)],[.064,.070]);c.poly((x-.02,z-.28),(x+.11,z-.25),(x+.26,z-.50+.03*p),(x-.03,z-.55))
    for sx,dx in((1,.075),(-1,-.045)):c.limb([(x+dx,z+.070),(x+dx+sx*.075,z+.090+.02*p),(x+dx+sx*.145,z+.030+.05*p),(x+dx+sx*.165,z-.075+.05*p)],[.018,.034,.046,.026])
    c.limb([(x+.0,z-.16),(x-.15,z-.10),(x-.27,z+.02+.03*p)],[.028,.024,.018]);c.limb([(x+.07,z-.17),(x+.20,z-.25),(x+.34,z-.26+.03*p)],[.028,.024,.018])
    c.limb([(x+.10,z-.48),(x+.26,z-.60+.05*p),(x+.42,z-.52+.10*p)],[.052,.040,.025]);c.limb([(x+.42,z-.52+.10*p),(x+.47,z-.44+.10*p)],[.029,.023]);c.limb([(x+.02,z-.52),(x+.07,z-.72+.03*p),(x+.22,z-.80+.06*p)],[.052,.040,.025]);c.limb([(x+.22,z-.80+.06*p),(x+.29,z-.75+.06*p)],[.029,.023])
    c.limb([(-.20,1.31),(-.02,1.44),(.31,1.74)],[.046,.036,.024]);return c.out(.004)
def arms_open():   # mum from the front, crouching, arms wide open (metres round x=0, z 0..)
    c=Cv(2.4,2.3);c.el(0,1.12,.098,.118);c.el(0,1.15,.112,.112);c.el(.0,1.285,.052,.048);c.limb([(0,1.02),(0,.94)],[.044,.052])
    c.limb([(0,.88),(0,.70),(0,.58)],[.120,.112,.120]);c.limb([(-.10,.90),(.10,.90)],[.072,.072])
    for s in(-1,1):
        c.limb([(s*.11,.90),(s*.30,.94),(s*.46,1.10)],[.062,.048,.032]);c.el(s*.485,1.135,.034,.042)
        for a in(-.55,-.2,.15,.5):c.limb([(s*.485,1.14),(s*(.485+.105*math.sin(a+.25)),1.14+.110*math.cos(a+.25))],[.015,.011])
        c.limb([(s*.485,1.13),(s*.40,1.185)],[.016,.012])
    c.poly((-.150,.60),(.150,.60),(.135,.40),(-.135,.40))
    for s in(-1,1):c.limb([(s*.075,.48),(s*.115,.24),(s*.120,-.05)],[.082,.066,.052])
    return c.out()
def seeker(k=0):   # a child in a tunic who points
    c=Cv();c.el(0,1.06,.092,.105);c.el(-.03,1.09,.100,.095);c.limb([(0,.96),(0,.88)],[.035,.05]);c.poly((-.10,.90),(.10,.90),(.19,.42),(-.17,.42))
    c.limb([(.07,.86),(.24,.90+.10*k),(.42,.95+.16*k)],[.040,.030,.022]);c.limb([(.42,.95+.16*k),(.49,.97+.18*k)],[.012,.010]);c.limb([(-.08,.86),(-.20,.72),(-.15,.58)],[.038,.030,.022])
    for s in(-1,1):c.limb([(s*.07,.44),(s*.09,.22),(s*.09,.03)],[.046,.036,.030]);c.el(s*.09+.03,.02,.055,.022)
    return c.out()
