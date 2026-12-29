# TEXTURES: crayon marks (RGBA decals), scale 8 px/mm; silhouettes -> sil.json (contours in metres)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,json,cv2,math
rng=np.random.default_rng(7);PX=6000   # px per metre
def hw(s):
    f=ImageFont.truetype('caveat.ttf',s);f.set_variation_by_axes([700]);return f
def noise(h,w,s):return cv2.resize(rng.random((max(2,int(h/s)),max(2,int(w/s)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def crayon(mask,c,fn,rough=.40):
    h,w=mask.shape;g=.55*noise(h,w,3)+.30*noise(h,w,7)+.15*noise(h,w,24);g=np.clip((g-.30)/.22,0,1);a=mask*(1-rough+rough*g)
    col=np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')*(.90+.2*noise(h,w,12)[...,None]);im=np.dstack([np.clip(col,0,255)*np.ones((h,w,1)),a*255]).astype('u1');Image.fromarray(im,'RGBA').save(fn)
def line(w_m,h_m,x0,x1,th,seed,y=None):
    W,H=int(w_m*PX),int(h_m*PX);m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);r=np.random.default_rng(seed);p=r.uniform(0,6,3);yb=H-(y or .004)*PX
    pts=[(x,yb+PX*.0007*(math.sin(x/90+p[0])+.6*math.sin(x/37+p[1])+.4*math.sin(x/210+p[2]))) for x in range(int(x0*PX),int(x1*PX),6)]
    for a,b in zip(pts,pts[1:]):
        t=th*PX*(1+.18*math.sin(a[0]/60+p[1]));d.line([a,b],fill=255,width=int(t));d.ellipse((a[0]-t/2,a[1]-t/2,a[0]+t/2,a[1]+t/2),fill=255)
    return m,d
def text(m,tx,cx,top,size,sw=10,ang=0):
    f=hw(int(size*PX));l=Image.new('L',m.size,0);d=ImageDraw.Draw(l);w=f.getlength(tx);d.text((cx*PX-w/2,top*PX),tx,font=f,fill=255,stroke_width=sw)
    if ang:l=l.rotate(ang,center=(cx*PX,(top+size/2)*PX),resample=Image.BICUBIC)
    m.paste(255,(0,0),l)
A=lambda m:np.asarray(m.filter(ImageFilter.GaussianBlur(1.2)),'f4')/255
W=.136
# ages: line across + big number on the right
for n,c in(('1','#d41608'),('2','#ea6a00'),('3','#0c8a34'),('12','#5a16b4')):
    m,_=line(W,.066,.006,.130,.0034,int(n));text(m,n,.100 if n!='12' else .097,-.0085,.066,12,rng.uniform(-3,3));crayon(A(m),c,f'm{n}.png')
m,_=line(W,.050,.004,.133,.0036,40);text(m,'MUM',.0985,.0055,.036,6,1.5);crayon(A(m),'#0a3cc0','mum.png')
MON=['#d41608','#e64a00','#f07800','#dc9c00','#86a800','#279a14','#008a64','#0080b0','#1048d0','#4428c8','#7a18bc','#cc0a6c']
for i,(c,l) in enumerate(zip(MON,'JFMAMJJASOND')):
    m,_=line(W,.0105,.019,.061,.0030 if i<11 else .0036,60+i,.003);text(m,l,.0115,.0006,.0088,4);crayon(A(m),c,f'k{i}.png',.35)
m=Image.new('L',(int(W*PX),int(.060*PX)),0);text(m,'hi down',.072,-.004,.036,7,3);text(m,'there! x',.072,.022,.036,7,3);crayon(A(m),'#b8005e','hi.png',.35)
m=Image.new('L',(int(W*PX),int(.050*PX)),0);text(m,'Ella',.052,-.006,.052,7,4);d=ImageDraw.Draw(m);t=np.linspace(0,2*np.pi,60);d.line([(PX*(.110+.0008*16*np.sin(a)**3),PX*(.026-.0008*(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a)))) for a in t],fill=255,width=20,joint='curve');crayon(A(m),'#cc0a6c','ella.png')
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
HF={3:.205,4:.195,5:.19,6:.183,7:.178,8:.172,9:.167,10:.162,11:.158,12:.154}
HT={3:.95,4:1.02,5:1.09,6:1.15,7:1.21,8:1.27,9:1.33,10:1.38,11:1.44,12:1.495}
D={'s3':stand(HT[3],HF[3],'pigs',arms=9),'s12':stand(HT[12],HF[12],'pony',0,0,0,9,1.0)}
for a in range(4,12):
    for p in(0,1):D[f'r{a}{p}']=run(HT[a],HF[a],'pigs' if a<7 else 'pony',p,a<9,a>6)
for i in range(12):h=1.503+i*.00818;D[f'k{i}']=stand(h,.153,('pony','bun','phones','pony')[i%4],1,i in(5,6,7),0,(9,0,9,2)[i%4],1.0)
D['s7']=stand(HT[7],HF[7],'pony',0,1,0,9);D['e']=stand(1.593,.152,'pony',0,0,0,9,1.0);TP=[0,.012,.025,.037,.050]
for i,t in enumerate(TP):D[f'mum{i}']=stand(1.535+t,.146,'bob',0,1,t,9,1.12)
json.dump(D,open('sil.json','w'))
S=Image.new('L',(2400,900),255);d=ImageDraw.Draw(S);X=150
for k in('s3','r41','r70','r71','r110','r111','s7','s12','k1','k2','k3','e','mum0','mum4'):
    for q in D[k]:d.polygon([(X+a*420,800-b*420) for a,b in q],fill=30)
    X+=165
S.save('sil.jpg')
G=Image.new('RGB',(1700,900),'#f3ead6');x=20;y=20
for n in('m1','m2','m3','m12','mum','hi','ella','k0','k3','k11'):
    a=Image.open(n+'.png');a=a.resize((a.width//2,a.height//2));G.paste(a,(x,y),a);x+=a.width+20
    if x>1300:x=20;y+=230
G.save('marks.jpg')
