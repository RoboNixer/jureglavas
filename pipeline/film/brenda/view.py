# THE VALLEY: a painted dawn, noon, night for any hour, five misty ridges, a village with a steeple. view(k, sun=, t=, bangs=) -> linear float picture
import numpy as np,cv2,math
VW,VH=1160,1960;HZ=int(VH*.52)     # horizon row
hx=lambda c:np.array([int(c[i:i+2],16)/255 for i in(1,3,5)],'f4')
L_=lambda c:hx(c)**2.2
def ns(n,s,o=5,p=.5):
    r=np.random.default_rng(s);x=np.linspace(0,1,n);y=np.zeros(n)
    for k in range(o):f=3*2**k;y+=p**k*np.interp(x*f,np.arange(f+2),r.normal(size=f+2))
    return y
def ns2(h,w,fx,fy,s,o=4):
    r=np.random.default_rng(s);a=0
    for k in range(o):a=a+.55**k*cv2.resize(r.random((max(2,int(fy*2**k)),max(2,int(fx*2**k)))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
    return a/sum(.55**k for k in range(o))
def smo(y,k):return np.convolve(np.pad(y,k,'edge'),np.hanning(2*k+1)/np.hanning(2*k+1).sum(),'valid')
X_=np.arange(VW);RID=[]
for i,(b,a,sm_,o) in enumerate(((-.018,.016,14,5),(.022,.018,18,5),(.062,.020,20,4),(.112,.022,16,4),(.180,.030,10,4))):
    y=HZ+VH*(b+a*smo(ns(VW,30+i,o),sm_)*.8)
    if i==1:y-=VH*.02*np.exp(-((X_-VW*.22)/150)**2)
    if i==4:y-=VH*.045*(np.exp(-((X_-VW*.05)/220)**2)+np.exp(-((X_-VW*.97)/200)**2))
    RID.append(y)
BAS=[y.copy() for y in RID]
# conifers on the two nearest ridges
_r=np.random.default_rng(4)
for i,n_,h0,h1 in((3,150,9,22),(4,120,24,62),(2,120,4,9)):
    for _ in range(n_):
        x=_r.uniform(0,VW) if i!=4 else (_r.uniform(0,VW*.30) if _r.random()<.55 else _r.uniform(VW*.74,VW));h=_r.uniform(h0,h1);w=h*.23;q=np.abs(X_-x);m=q<w;yy=RID[i].copy();base=RID[i][int(min(VW-1,x))]
        saw=(1-q/w)*h*(1-.16*((q/w*5)%1));RID[i]=np.where(m,np.minimum(yy,base-saw),yy)
CLD=ns2(VH,VW,3.2,26,8,5);CLD2=ns2(VH,VW,5,9,9,5);MST=ns2(VH,VW,4,14,12,4)
Y_=np.arange(VH,dtype='f4')[:,None];XX,YY=np.meshgrid(np.arange(VW,dtype='f4'),np.arange(VH,dtype='f4'))
_s=np.random.default_rng(2);STA=np.zeros((VH,VW),'f4')
for _ in range(520):cv2.circle(STA,(int(_s.integers(VW)),int(_s.beta(1,1.5)*HZ)),int(_s.choice([1,1,1,2])),float(_s.uniform(.3,1)),-1,cv2.LINE_AA)
STA=cv2.GaussianBlur(STA,(0,0),.7)
# key: sky top, sky mid, sky low, mist, near ridge, far ridge, cloud colour, clouds, stars
K={'night':('#060b2e','#101d5c','#2c3f92','#33458f','#070c26','#24357e','#2a3a80',.25,1.0),
 'blue':('#0f1f63','#3c48a4','#c77aa0','#6b72b8','#141a48','#4c5aa6','#b06a9c',.7,.35),
 'pink':('#2f57b4','#a886c8','#ffa78a','#d99ab4','#3a2f6a','#9a7cb8','#ff9aa0',1.0,0),
 'gold':('#3f86d8','#ffc08a','#ffdf8a','#ffcf92','#6a4668','#d99a8c','#ffb06a',1.0,0),
 'noon':('#1f7fe0','#6fbdf8','#d8efff','#cfe4f4','#3f7a4a','#8fb8d8','#ffffff',1.3,0),
 'late':('#3a4fae','#e08ab0','#ffb48a','#e7a7b4','#4a3566','#b98bbd','#ff9f9a',1.0,0)}
def pal(a,b,u):
    A,B=K[a],K[b];return[L_(p)*(1-u)+L_(q)*u if isinstance(p,str) else p*(1-u)+q*u for p,q in zip(A,B)]
VIL=[( .585+dx,.118+dy,w,h) for dx,dy,w,h in((0,0,20,12),(.03,.004,24,13),(-.035,.006,22,12),(.062,.010,26,14),(-.068,.012,20,12),(.012,.016,28,15),(-.02,.022,24,13),(.045,.024,24,13),(.09,.018,20,12))]
def view(a='gold',b=None,u=0,sun=None,sx=.60,glow=1.0,bangs=(),t=0,moon=False):   # sun = height of its middle over the horizon in radii*? (-1.5 below .. 4 high)
    tp,md,lo,ms,nr,fr,cc,cl,st=pal(a,b or a,u);v=np.clip(Y_/HZ,0,1)[...,None]
    im=np.where(v<.58,tp+(md-tp)*np.minimum(1,v/.58)**1.3,md+(lo-md)*np.maximum(0,(v-.58)/.42)**.9)*np.ones((1,VW,1),'f4')
    if st:im+=STA[...,None]*st*.9
    c=CLD if a!='noon' else CLD2;q=np.clip((c-.52)*(3.6 if a!='noon' else 4.5),0,1)*np.clip((v[...,0]-.18)*2.4,0,1)*np.clip((1.02-v[...,0])*7,0,1)*min(1,cl);im=im*(1-.72*q[...,None])+cc*.72*q[...,None]*(1.0+.25*v)
    cx,R=sx*VW,46.
    if moon:
        m=np.hypot(XX-.28*VW,YY-.17*VH);im+=(np.clip((34-m)/1.6,0,1)*1.5+.16*np.exp(-(m/80)**2))[...,None]*L_('#fff2d0')
    for bu in bangs:   # (u, v, colour, age, size)
        bx,by,bc,ag,sz=bu
        if not 0<=ag<1.7:continue
        C_=L_(bc);rn=np.random.default_rng(int(bx*991+by*77));Rr=sz*150*(1-math.exp(-ag*3.4));fd=(1-ag/1.7)**1.1;g=np.zeros((VH,VW),'f4');px,py=bx*VW,by*VH
        for rg_,num in((1,34),(.66,24),(.34,13)):
            for i in range(num):
                an=6.283*i/num+rn.normal()*.05+rg_;rr=Rr*rg_*(1+rn.normal()*.06);p=(px+rr*math.cos(an),py+rr*math.sin(an)+ag*ag*20);p0=(px+rr*.60*math.cos(an),py+rr*.60*math.sin(an)+ag*ag*10)
                cv2.line(g,(int(p0[0]*8),int(p0[1]*8)),(int(p[0]*8),int(p[1]*8)),.7,2,cv2.LINE_AA,3);cv2.circle(g,(int(p[0]*8),int(p[1]*8)),26,1.7,-1,cv2.LINE_AA,3)
        im+=(g+1.3*cv2.GaussianBlur(g,(0,0),6))[...,None]*C_*fd*3.4+.30*np.exp(-((XX-px)**2+(YY-py)**2)/(Rr+30)**2)[...,None]*C_*fd
    if sun is not None:
        cy=HZ-sun*R;d=np.hypot(XX-cx,YY-cy);im+=np.clip((R-d)/2,0,1)[...,None]*L_('#fff3c4')*7;S_=L_('#ffb45a')
        im+=(1.5*np.exp(-(d/95)**1.2)+.55*np.exp(-(d/330)**1.3))[...,None]*S_*glow
    for i,y in enumerate(RID):
        m=np.clip((YY-y[None])/1.4,0,1);dp=np.clip((YY-BAS[i][None])/VH,0,None);f=i/4;col=fr*(1-f)+nr*f;fog=np.clip(dp/(.018+.020*f)*(.75+.6*(MST-.5)),0,1)**.85
        if i==4:fog=fog*.0+np.clip(dp/.16,0,1)*.55
        lit=0
        if sun is not None:lit=(np.exp(-((XX-cx)/(150+90*i))**2)*np.exp(-dp/(.012+.012*f)))[...,None]*L_('#ffb060')*(.95-.45*f)*glow
        c_=col*(1-fog[...,None])+ms*fog[...,None]*(1.05 if i<4 else .8)+lit;im=im*(1-m[...,None])+c_*m[...,None]
        if i==3:   # the village sits in front of ridge 4
            dk=nr*.75+fr*.10
            for (x,yv,w,h) in VIL:
                px,py=int(x*VW),int(HZ+VH*yv);P=np.array([(px-w//2,py),(px-w//2,py-h),(px,py-h-w//2),(px+w//2,py-h),(px+w//2,py)]);z=np.zeros((VH,VW),'f4')[:1];lay=im[py-h-w:py+2,px-w:px+w];k=np.zeros(lay.shape[:2],'f4');cv2.fillPoly(k,[P-np.array([px-w,py-h-w])],1.0,cv2.LINE_AA);lay[:]=lay*(1-k[...,None])+(dk if a!='noon' else L_('#f0e6d8'))*k[...,None]
                g_=1.0 if a in('night','blue') else 0
                if a=='blue':g_=1-u if b else 1
                if g_>0:
                    for ox in(-w//4,w//5):im[py-h+3:py-h+7,px+ox:px+ox+4]+=L_('#ffc25a')*3.2*g_;
            px,py=int(.607*VW),int(HZ+VH*.124);cv2.fillPoly(k:=np.zeros((90,40),'f4'),[np.array([(10,90),(10,48),(20,4),(30,48),(30,90)])],1.0,cv2.LINE_AA);lay=im[py-90:py,px-20:px+20];lay[:]=lay*(1-k[...,None])+(dk if a!='noon' else L_('#e8dcd0'))*k[...,None]
    if sun is not None:im+=(.17*np.exp(-(np.hypot(XX-cx,(YY-(HZ-sun*R))*.8)/520)**1.5))[...,None]*L_('#ffb868')*glow
    return im
def save(im,p):Imax=np.clip(im,0,None);cv2.imwrite(p,(np.clip(Imax/(1+.16*Imax),0,1)**(1/2.2)*255)[...,::-1])
if __name__=='__main__':
    import time;T=time.time()
    for n,k in dict(gold=dict(a='gold',sun=1.9),pink=dict(a='pink',b='gold',u=.45,sun=-.2),blue=dict(a='blue'),noon=dict(a='noon'),late=dict(a='late'),night=dict(a='night',moon=True,bangs=[(.35,.24,'#ff4f9a',.5,1.2),(.7,.33,'#ffc23a',.9,1)])).items():save(view(**k),f'v_{n}.jpg')
    print(time.time()-T)
    S=np.hstack([cv2.resize(cv2.imread(f'v_{n}.jpg'),(330,558)) for n in('gold','pink','blue','noon','late','night')]);cv2.imwrite('v_all.jpg',S)
