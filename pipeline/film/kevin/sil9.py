from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json,cv2,math
# ------------- silhouettes. local metres, facing LEFT (-x), z up, x=0 = back of the head
SC=800
class Cv:
    def __init__(s,w=2.4,h=2.2):s.im=Image.new('L',(int(w*SC),int(h*SC)),0);s.d=ImageDraw.Draw(s.im);s.w,s.h=w,h
    def p(s,x,z):return((x+s.w/2)*SC,(s.h-.15-z)*SC)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=40
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):
                u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.002,q[2]);s.el(q[0],q[1],r,r)
    def out(s,blur=.0035):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(blur*SC)));c,_=cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);R=[]
        for q in c:
            if len(q)<40:continue
            q=cv2.approxPolyDP(q,.7,True)[:,0].astype('f4');R.append([[round(float(x/SC-s.w/2),4),round(float(s.h-.15-y/SC),4)] for x,y in q])
        return R
def head(c,x,z,hh,hair,tail=0,face=1):   # x,z = middle of the head
    # smooth child-like profile: round skull, small forehead curve, button nose, lips, soft chin that belongs to the jaw
    P=[(-.02,.50),(-.20,.47),(-.35,.36),(-.425,.20),(-.435,.06),(-.425,-.01),(-.455,-.075),(-.500,-.130),(-.470,-.165),(-.425,-.185),(-.445,-.225),(-.420,-.255),(-.432,-.290),(-.400,-.325),(-.405,-.375),(-.360,-.435),(-.270,-.460),(-.12,-.40),(.02,-.33),(.20,-.38),(.36,-.22),(.46,.02),(.42,.26),(.28,.43),(.12,.50)]
    n=len(P);Q=[]
    for i in range(n):
        p=[P[(i+j)%n] for j in(-1,0,1,2)]
        for k in range(8):
            u=k/8;Q.append(tuple(.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1)))
    c.poly(*[(x+u*hh,z+v*hh) for u,v in Q])
    if hair=='pony':
        a=x+.38*hh;s=tail;c.limb([(a-.05*hh,z+.22*hh),(a+.16*hh,z+(.32-.04*s)*hh),(a+(.36+.22*s)*hh,z+(.08+.16*s)*hh),(a+(.38+.42*s)*hh,z-(.32-.42*s)*hh),(a+(.24+.80*s)*hh,z-(.78-.70*s)*hh)],[.07*hh,.12*hh,.17*hh,.15*hh,.02*hh])
    if hair=='bun':c.el(x+.36*hh,z+.36*hh,.17*hh,.16*hh)
    if hair=='pigs':
        for q in(0,1):c.limb([(x+.10*hh,z+.05*hh),(x+(.42+.2*tail)*hh,z-.02*hh),(x+(.50+.3*tail)*hh,z-(.42-.35*tail)*hh)],[.08*hh,.13*hh,.05*hh])
    if hair=='bob':c.limb([(x+.06*hh,z+.12*hh),(x+.24*hh,z-.10*hh),(x+.26*hh,z-.42*hh),(x+.14*hh,z-.60*hh)],[.40*hh,.34*hh,.27*hh,.14*hh])
    if hair=='phones':
        c.el(x+.06*hh,z-.02*hh,.17*hh,.22*hh);c.limb([(x+.36*hh,z-.30*hh),(x+.42*hh,z-.75*hh),(x+.36*hh,z-1.25*hh)],[.14*hh,.13*hh,.05*hh])
def stand(H,hf,hair='pony',book=1,skirt=1,tip=0,arms=0,bulk=1.0):
    c=Cv();hh=hf*H;z=H-.5*hh;x=-.42*hh;sh=H-1.28*hh;b=x+.02*H
    head(c,x,z,hh,hair);c.limb([(x+.06*hh,H-.85*hh),(b,sh)],[.17*hh,.19*hh])
    w=bulk
    if skirt:
        c.limb([(b+.004*H,sh-.02*H),(b,.70*H),(b,.62*H)],[.056*H*w,.052*H*w,.050*H*w]);c.poly((b-.048*H,.66*H),(b+.050*H,.66*H),(b+.125*H,.37*H),(b+.02*H,.352*H),(b-.125*H,.37*H))
    else:   # oversized hoodie with the hood on the back
        c.limb([(b+.006*H,sh-.02*H),(b-.002*H,.69*H),(b,.60*H),(b+.002*H,.525*H)],[.055*H*w,.053*H*w,.050*H*w,.056*H*w])
    for q,f in(((.022*H,0),(-.030*H,-.020*H)) if skirt else ((.012*H,0),(-.014*H,-.010*H))):
        c.limb([(b+q*.6,.50*H),(b+q+f*.6,.285*H),(b+q+f+.006*H,.050*H+tip)],[.050*H,.034*H,.021*H] if skirt else [.049*H,.036*H,.024*H]);X=b+q+f
        if tip:c.limb([(X+.006*H,.045*H+tip),(X-.045*H,.017*H)],[.023*H,.018*H]);c.limb([(X-.045*H,.015*H),(X-.080*H,.013*H)],[.017*H,.013*H])
        else:c.limb([(X+.012*H,.024*H),(X-.040*H,.024*H),(X-.088*H,.016*H)],[.024*H,.024*H,.015*H])
    if arms==0:c.limb([(b,sh-.03*H),(b-.055*H,.64*H),(b-.150*H,.585*H)],[.030*H,.026*H,.018*H]);c.el(b-.168*H,.58*H,.019*H,.017*H)
    if arms==1:c.limb([(b-.02*H,sh-.03*H),(b-.080*H,.665*H),(b-.055*H,.56*H)],[.030*H,.027*H,.024*H])   # hands in the front pocket
    if arms==2:c.limb([(b,sh-.03*H),(b-.07*H,.63*H),(b-.17*H,.70*H)],[.032*H,.026*H,.018*H]);c.el(b-.185*H,.715*H,.020*H,.020*H)
    if book:c.poly((x-.60*hh,H-.004),(x-.60*hh,H+.036),(.045,H+.036),(.045,H-.004))
    return c.out()
def run(H,hf,hair,ph,skirt=1,bag=0):
    c=Cv();hh=hf*H;up=.03*H*(1 if ph else 0);lean=.10*H;hx=-lean;z=H-.5*hh-.02*H+up;sh=H-1.30*hh-.02*H+up;hip=(.03*H,.50*H+up)
    head(c,hx,z,hh,hair,1);c.limb([(hx+.05*hh,H-.92*hh+up-.02*H),(hx+.02*H,sh)],[.17*hh,.19*hh]);S=(hx+.03*H,sh-.02*H);c.limb([S,((S[0]+hip[0])/2-.01*H,(S[1]+hip[1])/2),hip],[.056*H,.056*H,.060*H])
    if skirt:c.poly((hip[0]-.055*H,hip[1]+.09*H),(hip[0]+.05*H,hip[1]+.10*H),(hip[0]+.17*H,hip[1]-.09*H),(hip[0]-.10*H,hip[1]-.14*H))
    if bag:c.el(S[0]+.115*H,S[1]-.07*H,.075*H,.105*H)
    X,Z=hip
    if ph:L=[[(X,Z),(X-.17*H,Z-.10*H),(X-.20*H,Z-.31*H),(X-.27*H,Z-.31*H)],[(X,Z),(X+.13*H,Z-.19*H),(X+.31*H,Z-.20*H),(X+.33*H,Z-.27*H)]];M=[[S,(S[0]+.13*H,S[1]-.09*H),(S[0]+.10*H,S[1]-.21*H)],[S,(S[0]-.09*H,S[1]-.13*H),(S[0]-.20*H,S[1]-.05*H)]]
    else:L=[[(X,Z),(X-.05*H,Z-.22*H),(X+.02*H,.045*H),(X-.07*H,.025*H)],[(X,Z),(X-.09*H,Z-.18*H),(X+.10*H,Z-.25*H),(X+.13*H,Z-.32*H)]];M=[[S,(S[0]+.03*H,S[1]-.15*H),(S[0]-.10*H,S[1]-.19*H)],[S,(S[0]+.05*H,S[1]-.14*H),(S[0]-.06*H,S[1]-.22*H)]]
    for l in L:c.limb(l,[.058*H,.040*H,.026*H,.018*H])
    for l in M:c.limb(l,[.030*H,.025*H,.020*H])
    return c.out()

def boy(arm):
    H=1.16;hf=.187;c=Cv();hh=hf*H;z=H-.5*hh;x=-.42*hh;sh=H-1.28*hh;b=x+.02*H
    head(c,x,z,hh,None);c.limb([(x+.10*hh,H-.02*hh),(x-.10*hh,H+.10*hh),(x-.22*hh,H+.06*hh)],[.05*hh,.05*hh,.01*hh]);c.limb([(x+.06*hh,H-.85*hh),(b,sh)],[.17*hh,.19*hh])
    c.limb([(b+.006*H,sh-.02*H),(b-.002*H,.69*H),(b,.60*H),(b+.002*H,.50*H)],[.060*H,.060*H,.058*H,.060*H])
    for q,f in((.016*H,0),(-.020*H,-.014*H)):
        c.limb([(b+q*.6,.48*H),(b+q+f*.6,.28*H),(b+q+f+.006*H,.050*H)],[.054*H,.042*H,.030*H]);X=b+q+f;c.limb([(X+.012*H,.024*H),(X-.040*H,.024*H),(X-.095*H,.018*H)],[.026*H,.026*H,.017*H])
    if arm=='leaf':c.limb([(b,sh-.03*H),(b-.08*H,.62*H),(b-.19*H,.68*H)],[.034*H,.028*H,.020*H]);c.el(b-.205*H,.69*H,.022*H,.022*H);c.poly(*[(b-.215*H-.115*H*t,.70*H+.10*H*t+.050*H*math.sin(math.pi*t)*s) for t,s in [(k/14,1) for k in range(15)]+[(1-k/14,-1) for k in range(15)]])
    else:
        for q in(0,-.035):c.limb([(b+q*H,sh-.02*H),(b-(.11+q)*H,sh+.06*H),(b-(.17+q)*H,sh+.24*H)],[.034*H,.028*H,.020*H]);c.el(b-(.175+q)*H,sh+.255*H,.022*H,.022*H)
    return c.out()
json.dump({'leaf':boy('leaf'),'up':boy('up')},open('sil.json','w'))
