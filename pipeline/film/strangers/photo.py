# two "photos" drawn in numpy: the shop's sample (couple at sunset, from behind) and the real one (Mum and me on a windy beach, from behind)
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H=1200,1500;SS=2;R=np.random.default_rng(4)
def hx(c):return np.array([int(c[i:i+2],16) for i in(1,3,5)],'f4')/255
def noise(w,h,sx,sy,seed,o=4):
    r=np.random.default_rng(seed);a=np.zeros((h,w),'f4');k=1
    for i in range(o):gx,gy=max(2,int(w/sx*2**i)),max(2,int(h/sy*2**i));a+=cv2.resize(r.random((gy+1,gx+1)).astype('f4'),(w,h),interpolation=2)*k;k*=.5
    return (a-a.min())/(a.max()-a.min())
def grad(st,h=H):
    y=np.linspace(0,1,h);p=[q[0] for q in st];c=np.array([hx(q[1])**2.2 for q in st]);return (np.stack([np.interp(y,p,c[:,k]) for k in range(3)],1)**(1/2.2)).astype('f4')
def mix(a,b,m):return a*(1-m[...,None])+b*m[...,None]
class Cv:
    def __init__(s,x0,y0,sc):s.im=Image.new('L',(W*SS,H*SS),0);s.d=ImageDraw.Draw(s.im);s.x0,s.y0,s.sc=x0,y0,sc
    def p(s,x,z):return((s.x0+x*s.sc)*SS,(s.y0-z*s.sc)*SS)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=60
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.003,q[2]);s.el(q[0],q[1],r,r)
    def out(s,b=3):
        a=np.asarray(s.im.filter(ImageFilter.GaussianBlur(b*SS)),'f4')/255;a=np.clip((a-.5)*3.2+.5,0,1);return cv2.resize(a,(W,H),interpolation=3)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def stock():
    hz=905;a=np.repeat(grad([(0,'#3b1a63'),(.22,'#a02a78'),(.42,'#f0563a'),(.545,'#ffa02c'),(.60,'#ffe07a'),(1,'#ffe07a')])[:,None],W,1)
    c=noise(W,H,520,60,3,5);c=np.clip((c-.50)*4,0,1)*np.clip((hz-60-yy)/300,0,1)*np.clip(yy/260,.25,1);a=mix(a,np.broadcast_to(hx('#ff7a4a'),a.shape),c*.55);c2=np.clip((noise(W,H,420,34,9,5)-.56)*5,0,1)*np.clip((hz-20-yy)/200,0,1);a=mix(a,np.broadcast_to(hx('#5a1c5c'),a.shape),c2*.5)
    sx,sy=640,838;d=np.hypot(xx-sx,yy-sy);a=a+np.exp(-d/150)[...,None]*hx('#ffb84a')*.75;a=mix(a,np.broadcast_to(hx('#fffbe0'),a.shape),np.clip((92-d)/3,0,1))
    sea=np.repeat(grad([(0,'#ff9a3a'),(.10,'#d9503a'),(.5,'#7a2f66'),(1,'#4a2358')],H-hz)[:,None],W,1);w=noise(W,H-hz,300,16,5,5);r=np.arange(H-hz)[:,None]/(H-hz)
    gl=np.exp(-((xx[hz:]-sx)/(60+260*r))**2)*np.clip((w-.46+.10*(1-r))*9,0,1);sea=sea*(.8+.5*w[...,None]);sea=mix(sea,np.broadcast_to(hx('#fff0a8'),sea.shape),np.clip(gl,0,1)*.95);a[hz:]=sea
    # wet sand from y 1180 with a foam line
    fy=1165+26*np.sin(xx[0]/130)+12*np.sin(xx[0]/47+1);m=np.clip((yy-fy[None])/6,0,1);sand=np.repeat(grad([(0,'#ffb070'),(.3,'#c96a58'),(1,'#5c2c4a')])[:,None],W,1);refl=np.exp(-((xx-sx)/210)**2);sand=np.repeat(grad([(0,'#f09a5c'),(.4,'#b85a52'),(1,'#4f2743')],H-1100)[:,None],W,1);s2=np.zeros_like(a);s2[1100:]=sand;s2=s2+refl[...,None]*hx('#ffc060')*.42;s2*=(.92+.16*noise(W,H,30,9,8,3))[...,None];a=mix(a,s2,m);fo=np.exp(-((yy-fy[None]-3)/9)**2)*(.5+.5*noise(W,H,40,10,2));a=mix(a,np.broadcast_to(hx('#fff1d8'),a.shape),np.clip(fo,0,1)*.9)
    q=Cv(600,1330,345)  # metres to px, feet at y 1330
    # him, right: 1.83 m, shirt, rolled trousers
    X=.36;q.limb([(X-.10,.90),(X-.12,.47),(X-.15,.06)],[.105,.072,.050]);q.limb([(X+.09,.90),(X+.13,.50),(X+.10,.06)],[.105,.072,.050]);q.limb([(X-.15,.035),(X-.20,.02)],[.045,.034]);q.limb([(X+.10,.035),(X+.14,.02)],[.045,.034])
    q.poly((X-.19,1.42),(X-.10,1.50),(X+.10,1.50),(X+.20,1.42),(X+.185,1.18),(X+.165,.84),(X-.165,.84),(X-.18,1.18));q.limb([(X,1.50),(X+.005,1.60)],[.062,.055]);q.el(X+.01,1.705,.092,.122);q.el(X+.01,1.755,.098,.085)
    q.limb([(X-.19,1.41),(X-.26,1.15),(X-.345,.90)],[.058,.048,.034]);q.limb([(X+.19,1.41),(X+.26,1.15),(X+.235,.88)],[.058,.048,.034]);q.el(X-.352,.875,.036,.044);q.el(X+.232,.85,.036,.046)
    # her, left: 1.68 m, summer dress blowing, long hair
    X=-.36;q.limb([(X-.04,.55),(X-.05,.30),(X-.045,.05)],[.07,.052,.034]);q.limb([(X+.06,.55),(X+.09,.32),(X+.13,.07)],[.07,.052,.034]);q.limb([(X-.045,.03),(X-.075,.015)],[.036,.026]);q.limb([(X+.13,.045),(X+.17,.025)],[.036,.026])
    q.poly((X-.145,1.31),(X-.09,1.37),(X+.09,1.37),(X+.145,1.31),(X+.115,1.08),(X+.155,.92),(X+.20,.62),(X+.235,.47),(X+.10,.44),(X-.06,.49),(X-.22,.40),(X-.40,.47),(X-.30,.66),(X-.17,.92),(X-.115,1.08));q.limb([(X,1.37),(X,1.47)],[.048,.045]);q.el(X,1.555,.083,.108)
    q.limb([(X+.0,1.60),(X-.03,1.45),(X-.05,1.28),(X-.10,1.12)],[.098,.105,.092,.03]);q.limb([(X-.05,1.45),(X-.15,1.33),(X-.24,1.30)],[.06,.045,.010])
    q.limb([(X+.145,1.30),(X+.22,1.08),(X+.350,.895)],[.044,.036,.027]);q.limb([(X-.145,1.30),(X-.225,1.10),(X-.29,.96)],[.044,.036,.027]);q.el(X-.30,.935,.028,.036)
    m=q.out();sh=np.zeros((H,W),'f4');y0=1330;src=m[:y0][::-1];h=min(H-y0,y0);sh[y0:y0+h]=cv2.resize(src,(W,int(y0*.55)))[:h] if 0 else src[:h];sh=cv2.GaussianBlur(sh,(0,0),7)*np.clip(1-(yy-y0)/170,0,1);a=mix(a,np.broadcast_to(hx('#3a1836'),a.shape),sh*.62)
    e=cv2.GaussianBlur(m,(0,0),4);rim=np.clip((1-e)*2.2,0,1)*m*np.clip(1.25-np.abs(xx-sx)/520,0,1);body=np.broadcast_to(hx('#1c0c22'),a.shape);a=mix(a,body,m);a=mix(a,np.broadcast_to(hx('#ffb45a'),a.shape),rim*.75)
    a=a+np.exp(-d/330)[...,None]*hx('#ff9a3a')*.16
    return a
def shade(a,m,c,light=(.55,-.55,.63),R_=34,wr=0,seed=1,kn=0,amb=.50):
    c=hx(c);dt=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,5);h=np.sqrt(np.clip(1-(1-np.clip(dt/R_,0,1))**2,0,1))*R_
    if wr:h=h+wr*(noise(W,H,90,150,seed,4)-.5)*26
    h=cv2.GaussianBlur(h,(0,0),2.2)
    if kn:h=h+kn*(np.sin((xx+yy*.35)/3.4)*np.sin((yy)/3.1))
    gx=cv2.Sobel(h,cv2.CV_32F,1,0)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1)/8;n=np.sqrt(gx*gx+gy*gy+1);L=np.array(light);L=L/np.linalg.norm(L);l=np.clip((-gx*L[0]-gy*L[1]+L[2])/n,0,1);col=c[None,None]**2.2*(amb*np.array([.88,.96,1.12])+1.05*l[...,None]*np.array([1.08,1.0,.88]));col=np.clip(col,0,1)**(1/2.2);return mix(a,col.astype('f4'),m)
def us():
    hz=690;a=np.repeat(grad([(0,'#3f9be8'),(.25,'#8cc9f5'),(.46,'#dff1fb'),(1,'#dff1fb')])[:,None],W,1);c=np.clip((noise(W,H,520,230,12,6)-.52)*3.4,0,1)*np.clip((hz+30-yy)/260,0,1);sh=np.clip((noise(W,H,520,230,12,6)-.62)*3,0,1);a=mix(a,np.broadcast_to(hx('#ffffff'),a.shape),c*.95);a=mix(a,np.broadcast_to(hx('#c4d6e6'),a.shape),sh*c*.35)
    sea=np.repeat(grad([(0,'#2a7fb0'),(.35,'#2f9dbb'),(.8,'#7fd0cf'),(1,'#a6dfd6')],H-hz)[:,None],W,1);w=noise(W,H-hz,360,20,7,5);sea*=(.80+.42*w)[...,None];a[hz:]=sea
    for y,s,k in((760,3,1),(828,5,2),(915,8,3),(1010,12,4)):   # waves
        f=y+s*2.2*np.sin(xx[0]/(90+k*20)+k)+s*np.sin(xx[0]/33+k*2);m=np.exp(-((yy-f[None])/s)**2)*np.clip(noise(W,H,160,20,20+k,4)*2.4-.65,0,1);a=mix(a,np.broadcast_to(hx('#ffffff'),a.shape),np.clip(m,0,1)*.95)
    fy=1090+22*np.sin(xx[0]/150+2)+10*np.sin(xx[0]/52);m=np.clip((yy-fy[None])/7,0,1);sand=np.repeat(grad([(0,'#c9a877'),(.12,'#e0c08a'),(1,'#edd29c')],H-1050)[:,None],W,1);s2=np.zeros_like(a);s2[1050:]=sand;s2*=(.86+.22*noise(W,H,46,16,31,5)+.05*(R.random((H,W))-.5))[...,None];a=mix(a,s2.astype('f4'),m);fo=np.exp(-((yy-fy[None]-2)/11)**2)*(.55+.45*noise(W,H,40,12,2));a=mix(a,np.broadcast_to(hx('#ffffff'),a.shape),np.clip(fo*1.2,0,1))
    a=cv2.GaussianBlur(a.astype('f4'),(0,0),2.4)
    SC=460;Y0=1500
    def new():return Cv(600,Y0,SC)
    q=new();q.poly((-.62,.10),(.95,.02),(1.05,-.05),(-.6,0));a=mix(a,a*.62,cv2.GaussianBlur(q.out(),(0,0),12)*.8)
    # me (right, taller): denim, long mustard raincoat, teal bobble hat, long brown hair blowing | Mum (left, shorter): red wool coat, white hat, grey bob, handbag
    X=.27;q=new();q.limb([(X-.09,.60),(X-.10,.30),(X-.10,-.05)],[.085,.075,.06]);q.limb([(X+.09,.60),(X+.11,.30),(X+.11,-.05)],[.085,.075,.06]);a=shade(a,q.out(),'#35507f',wr=.5,seed=2)
    M=-.27;q=new();q.limb([(M-.075,.50),(M-.08,.25),(M-.08,-.05)],[.07,.062,.05]);q.limb([(M+.075,.50),(M+.08,.25),(M+.085,-.05)],[.07,.062,.05]);a=shade(a,q.out(),'#3a3440',wr=.4,seed=3)
    q=new();q.limb([(X+.02,1.40),(X+.02,1.62)],[.05,.05]);a=shade(a,q.out(),'#e7b795')
    q=new();q.poly((X-.21,1.37),(X-.10,1.47),(X+.10,1.47),(X+.21,1.37),(X+.205,1.0),(X+.27,.50),(X+.18,.47),(X,.49),(X-.17,.46),(X-.25,.49),(X-.20,1.0));a=shade(a,q.out(6),'#f0ad12',R_=60,wr=1.25,seed=5)
    q=new();q.poly((X-.004,1.40),(X+.004,1.40),(X+.006,.50),(X-.006,.50));a=mix(a,a*.72,cv2.GaussianBlur(q.out(),(0,0),1.6)*.7)
    q=new();q.limb([(X+.02,1.60),(X+.07,1.48),(X+.17,1.40),(X+.30,1.42)],[.095,.10,.065,.012]);q.limb([(X-.0,1.58),(X-.0,1.42),(X+.04,1.27)],[.10,.105,.03]);q.limb([(X+.06,1.50),(X+.20,1.50),(X+.34,1.53)],[.06,.04,.008]);a=shade(a,q.out(),'#7a4422',wr=.9,seed=8)
    q=new();q.el(X+.01,1.69,.125,.115);q.poly((X-.12,1.60),(X+.14,1.60),(X+.14,1.70),(X-.12,1.70));a=shade(a,q.out(),'#0f8f8a',kn=1.5,R_=50);q=new();q.limb([(X-.115,1.605),(X+.01,1.590),(X+.135,1.605)],[.034,.036,.034]);a=shade(a,q.out(),'#0c726e',kn=1.6,R_=16);q=new();q.el(X+.01,1.835,.062,.060);a=shade(a,q.out(),'#ffe9c8',wr=1.4,seed=15,R_=24)
    # Mum
    q=new();q.poly((M-.185,1.20),(M-.09,1.29),(M+.09,1.29),(M+.185,1.20),(M+.19,.90),(M+.25,.40),(M+.12,.37),(M-.02,.385),(M-.14,.365),(M-.25,.40),(M-.19,.90));a=shade(a,q.out(6),'#d3202e',R_=60,wr=.95,seed=6);q=new();q.poly((M-.19,.835),(M+.19,.835),(M+.195,.795),(M-.195,.795));a=mix(a,a*.62,q.out()*.8)
    q=new();q.limb([(M-.06,1.42),(M-.115,1.33),(M-.105,1.27)],[.07,.062,.045]);q.limb([(M+.06,1.42),(M+.125,1.34),(M+.15,1.29)],[.07,.062,.035]);q.limb([(M,1.42),(M,1.29)],[.10,.10]);a=shade(a,q.out(),'#c9c4c0',wr=1.0,seed=9)
    q=new();q.el(M,1.505,.118,.108);q.poly((M-.115,1.42),(M+.115,1.42),(M+.115,1.52),(M-.115,1.52));a=shade(a,q.out(),'#fff7ea',kn=1.6,R_=50);q=new();q.limb([(M-.112,1.425),(M,1.412),(M+.112,1.425)],[.032,.034,.032]);a=shade(a,q.out(),'#f2c9d2',kn=1.6,R_=16);q=new();q.el(M,1.645,.058,.056);a=shade(a,q.out(),'#f07a95',wr=1.4,seed=16,R_=24)
    # arms round each other: hers round my waist, mine over her shoulders
    q=new();q.limb([(X-.18,1.35),(X-.36,1.27),(M-.02,1.17),(M-.155,1.10)],[.066,.062,.056,.050]);a=shade(a,q.out(),'#f0ad12',wr=1.0,seed=21,R_=28);q=new();q.el(M-.185,1.085,.036,.042);a=shade(a,q.out(),'#0f8f8a',R_=14,kn=.8)
    q=new();q.limb([(M+.175,1.14),(M+.27,.98),(X-.06,.935),(X+.06,.95)],[.060,.056,.050,.044]);a=shade(a,q.out(),'#d3202e',wr=.8,seed=22,R_=26);q=new();q.el(X+.10,.955,.040,.036);a=shade(a,q.out(),'#f2c9d2',R_=14,kn=.8)
    # outer arms up with ice creams
    q=new();q.limb([(X+.18,1.34),(X+.33,1.20),(X+.42,1.42)],[.062,.055,.044]);a=shade(a,q.out(),'#f0ad12',wr=.9,seed=23,R_=28);q=new();q.limb([(M-.165,1.17),(M-.32,1.06),(M-.40,1.26)],[.057,.052,.042]);a=shade(a,q.out(),'#d3202e',wr=.8,seed=24,R_=26)
    for x,z,g in((X+.435,1.47,'#0f8f8a'),(M-.415,1.31,'#f2c9d2')):
        q=new();q.poly((x-.040,z+.13),(x+.040,z+.13),(x+.006,z-.03),(x-.006,z-.03));a=shade(a,q.out(1),'#d9964a',R_=16);q=new();q.el(x,z+.02,.042,.040);a=shade(a,q.out(),g,R_=16,kn=.8);q=new();q.el(x,z+.155,.050,.045);q.el(x+.006,z+.205,.036,.034);q.el(x+.012,z+.243,.018,.022);a=shade(a,q.out(),'#fffaf0',R_=22);q=new();q.poly((x+.022,z+.19),(x+.034,z+.20),(x+.075,z+.29),(x+.058,z+.295));a=shade(a,q.out(1),'#6b3a1c',R_=8)
    return a
def fin(a,g=.012):
    a=a+R.normal(size=(H,W,1))*g;return Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
if __name__=='__main__':
    s=fin(stock());s.save('stock0.jpg',quality=95);u=fin(us());u.save('us.jpg',quality=95);S=Image.new('RGB',(1600,1000));S.paste(s.resize((800,1000)),(0,0));S.paste(u.resize((800,1000)),(800,0));S.save('ph.jpg')
