# SPACE + GINGHAM KITCHEN + CAFE textures
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,random,math,glob,cv2
rng=np.random.default_rng(5);random.seed(5)
def hw(s):
    f=ImageFont.truetype('caveat.ttf',s)
    try:f.set_variation_by_axes([700])
    except Exception:pass
    return f
def fbm(h,w,o=7,s0=4,per=.55):
    q=np.zeros((h,w),'f4');a=1;t=0
    for i in range(o):
        n=s0*2**i;g=rng.random((n+1,2*n+1)).astype('f4');g[:,-1]=g[:,0];q+=a*cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);t+=a;a*=per
    return q/t
# --- the sky: 8192x4096, a tilted milky way with dust lanes, stars by size
W,H=8192,4096;sw,sh=2048,1024
y,x=np.mgrid[0:sh,0:sw].astype('f4');lo=x/sw*2*np.pi;la=np.pi/2-y/sh*np.pi
X=np.cos(la)*np.cos(lo);Y=np.cos(la)*np.sin(lo);Z=np.sin(la);n=np.array([.62,.30,.72]);n/=np.linalg.norm(n);b=np.arcsin(np.clip(X*n[0]+Y*n[1]+Z*n[2],-1,1))
f1=fbm(sh,sw);f2=fbm(sh,sw,8,6,.6);band=np.exp(-(b/.20)**2)*(.35+1.1*f1)+.35*np.exp(-(b/.45)**2)*f2;dust=np.clip(1-np.exp(-((b+.03*(f1-.5)*6)/.055)**2)*np.clip((f2-.36)*5,0,1)*.9,0,1)
g=np.clip(band*dust-.10,0,2)[...,None];warm=np.array([1.05,.72,.62]);cool=np.array([.36,.70,1.05]);k=np.clip((f2-.35)*2.4,0,1)[...,None];sky=g*(warm*(k)+cool*(1-k))*88+np.array([2.2,3.4,7.0])
im=cv2.resize(sky.astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
dens=cv2.resize((np.clip(band*dust,0,1.4)/1.4).astype('f4'),(W,H))
def stars(N,lo_,hi,sig,milky):
    lay=np.zeros((H,W,3),'f4');c=0
    while c<N:
        xs=rng.integers(4,W-4,N);u=rng.uniform(-1,1,N);ys=np.clip(((np.pi/2-np.arcsin(u))/np.pi*H).astype(int),4,H-5);ok=rng.random(N)<(dens[ys,xs]*1.0+.05 if milky else 1)
        xs,ys=xs[ok],ys[ok];m=len(xs);v=lo_+(hi-lo_)*rng.random(m)**3;t=rng.random(m)[:,None];cc=np.where(t<.3,[1,.82,.62],np.where(t<.7,[1,1,1],[.72,.84,1]));lay[ys,xs]=np.maximum(lay[ys,xs],cc*v[:,None]);c+=m
    return cv2.GaussianBlur(lay,(0,0),sig)*(2*np.pi*sig*sig)
im+=stars(90000,20,120,.62,True)+stars(9000,60,255,.75,False)+stars(700,200,420,1.15,False)
Image.fromarray(np.clip(im,0,255).astype('u1')).save('sky.png')
Image.fromarray(np.clip(im[1200:2400,2000:3400],0,255).astype('u1')).save('/tmp/sky.jpg')
# --- Saturn's rings, radius 1.24..2.27 across the picture, RGBA
m=1400;r=np.linspace(1.15,2.30,m);a=np.zeros(m);c=np.zeros(m)
def seg(a0,a1,op,br):
    q=(r>=a0)&(r<a1);a[q]=op;c[q]=br
seg(1.24,1.526,.22,.45);seg(1.526,1.95,.93,.93);seg(1.95,2.027,.06,.3);seg(2.027,2.27,.72,.76)
nn=np.convolve(rng.normal(size=m),np.ones(3)/3,'same')*.10+np.convolve(rng.normal(size=m),np.ones(16)/16,'same')*.42;a=np.clip(a*(1+nn*1.1),0,1);c=np.clip(c*(1+nn),0,1);a[(r>2.205)&(r<2.218)]=.04
col=np.stack([c*238,c*214,c*178,a*255],1).astype('u1');Image.fromarray(np.repeat(col[None],8,0)).save('rings.png')
# --- golden record: grooves + a few engraved pulses of our own
S=900;y,x=np.mgrid[0:S,0:S]-S/2+.5;R=np.hypot(x,y)/(S/2);gz=(.80+.10*np.sin(R*260)+.05*np.sin(R*61))[...,None]*np.array([236,178,74]);im=Image.fromarray(np.clip(gz,0,255).astype('u1'));d=ImageDraw.Draw(im);C=S/2;ink=(120,74,14)
for q in(.30,.33,.93):d.ellipse((C-q*C,C-q*C,C+q*C,C+q*C),outline=ink,width=6)
d.ellipse((C-26,C-26,C+26,C+26),fill=(70,42,8))
for i in range(14):
    an=i/14*2*math.pi+.3;L=(.46+.36*((i*5)%7)/7);d.line((C+.38*C*math.cos(an),C+.38*C*math.sin(an),C+L*C*math.cos(an),C+L*C*math.sin(an)),fill=ink,width=7)
    for k in range(3):q=.40+k*.05;d.line((C+q*C*math.cos(an-.03),C+q*C*math.sin(an-.03),C+q*C*math.cos(an+.03),C+q*C*math.sin(an+.03)),fill=ink,width=5)
im.save('record.png')
# --- gingham cloth, woven
n=1600;p=100;yy,xx=np.mgrid[0:n,0:n];sx=(xx//p)%2;sy=(yy//p)%2;tw=((xx+yy)//5)%2;v=np.where(sx+sy==2,1.0,np.where(sx+sy==1,.52+.0*tw,0.0));v=np.where((sx+sy==1),np.where(tw==1,.92,.12),v);red=np.array([196,28,38]);wh=np.array([250,243,232]);wv=1+.05*np.sin(xx*2*np.pi/5)*np.sin(yy*2*np.pi/5)+rng.normal(size=(n,n))*.02
Image.fromarray(np.clip((wh+(red-wh)*v[...,None])*wv[...,None],0,255).astype('u1')).save('gingham.png')
# --- latte art: a heart / a little planet with a ring
for nm in('heart','planet'):
    s=512;im=Image.new('L',(s,s),0);d=ImageDraw.Draw(im)
    if nm=='heart':
        P=[(256+13*16*math.sin(t)**3*.78,262-13*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*.78) for t in np.linspace(0,6.283,90)];d.polygon(P,fill=255);d.line([(256+13*16*math.sin(t)**3*.42,250-13*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*.42) for t in np.linspace(0,6.283,90)],fill=120,width=12)
    else:
        e=Image.new('L',(s,s),0);q=ImageDraw.Draw(e);q.ellipse((40,196,472,316),outline=255,width=26);q.ellipse((150,150,362,362),fill=255);q.rectangle((150,196,362,232),fill=255);e=e.rotate(20);im=e
    im=im.filter(ImageFilter.GaussianBlur(5));a=np.asarray(im,'f4')[...,None]/255;yy,xx=np.mgrid[0:s,0:s]-s/2+.5;R=np.hypot(xx,yy)/(s/2);bs=np.array([150,82,34])*(1.0-.28*np.clip((R-.75)/.25,0,1))[...,None]*(1+.10*(cv2.resize(rng.random((64,64)).astype('f4'),(s,s),interpolation=cv2.INTER_CUBIC)[...,None]-.5));Image.fromarray(np.clip(bs*(1-a)+np.array([252,238,214])*a,0,255).astype('u1')).save(f'latte_{nm}.png')
# --- the napkin: Nina's map
s=1400;im=Image.fromarray(np.clip(np.array([253,250,243])+cv2.GaussianBlur(rng.normal(size=(s,s)).astype('f4'),(0,0),1.2)[...,None]*7,0,255).astype('u1'));d=ImageDraw.Draw(im);blue=(28,58,168);rd=(214,38,58);am=(226,140,20)
for q in range(20,s,26):
    for z in(18,s-18,34,s-34):d.ellipse((q-3,z-3,q+3,z+3),fill=(226,220,206));d.ellipse((z-3,q-3,z+3,q+3),fill=(226,220,206))
def wob(pts,c=blue,w=10,j=2.0):
    P=[(a+random.gauss(0,j),b_+random.gauss(0,j)) for a,b_ in pts]
    d.line(P,fill=c,width=w,joint='curve')
    for a,b_ in P:d.ellipse((a-w/2,b_-w/2,a+w/2,b_+w/2),fill=c)
def circ(cx,cy,r,c=blue,w=10,sq=1,rot=0,t0=0,t1=6.6):
    wob([(cx+r*math.cos(t)*math.cos(rot)-r*sq*math.sin(t)*math.sin(rot),cy+r*math.cos(t)*math.sin(rot)+r*sq*math.sin(t)*math.cos(rot)) for t in np.linspace(t0,t1,40)],c,w,1.2)
def txt(tx,x,y,s_,c=blue,rot=0):
    f=hw(s_);w=int(f.getlength(tx))+40;l=Image.new('RGBA',(w,int(s_*1.4)));ImageDraw.Draw(l).text((20,0),tx,font=f,fill=c+(255,));l=l.rotate(rot,expand=1,resample=Image.BICUBIC);im.paste(l,(int(x),int(y)),l)
# earth (bottom left) .. moon, mars, jupiter, saturn, voyager (top right)
circ(250,1080,120,blue,13);wob([(175,1030),(215,1010),(250,1035),(235,1080),(205,1110)],(40,150,70),12);wob([(290,1100),(330,1080),(340,1130),(300,1150)],(40,150,70),12)
circ(455,985,34);circ(585,880,48,rd,12);circ(740,735,92,am,13);wob([(655,715),(740,728),(826,712)],am,9);wob([(655,760),(740,772),(824,756)],am,9);circ(945,545,62,am,12);circ(945,545,132,blue,10,.30,-.45)
vx,vy=1165,300;circ(vx,vy,66,blue,11,.45,.75);wob([(vx-8,vy+8),(vx+52,vy-52)],blue,10);wob([(vx-20,vy+28),(vx-58,vy+72),(vx-34,vy+94),(vx+2,vy+54)],blue,10);wob([(vx-60,vy+76),(vx-170,vy+60)],blue,9);wob([(vx-30,vy+92),(vx+10,vy+190)],blue,9)
f=hw(200);txt('YOU',430,40,250,rd,4);wob([(850,195),(960,200),(1055,235)],rd,12);wob([(1010,190),(1058,236),(1000,268)],rd,12)
txt('March to December',110,345,118,rd,5)
txt('ME',70,720,190,blue,-4);wob([(190,925),(215,950)],blue,12)
# the way home, dashes
P=[(1190,430),(1150,640),(1010,840),(790,1000),(560,1090),(410,1100)]
for i in range(len(P)-1):
    for k in range(0,4):
        a,b_=k/4,(k+.55)/4;wob([(P[i][0]+(P[i+1][0]-P[i][0])*z,P[i][1]+(P[i+1][1]-P[i][1])*z) for z in(a,b_)],rd,11,1)
wob([(470,1050),(405,1100),(478,1140)],rd,12)
txt('welcome back! x',560,1150,128,blue,3)
im.save('napkin.png')

from PIL import ImageEnhance
for n in('chat1','chat2','lock','nina','drift','n0','n1','n2'):   # AgX washes glowing screens out: pre-saturate
    im=Image.open(n+'.png').convert('RGB');im=ImageEnhance.Color(im).enhance(1.45);im=Image.fromarray((255*(np.asarray(im,'f4')/255)**1.25).astype('u1'));im.save('s_'+n+'.png')
