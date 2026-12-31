def abeep(t,g,f=1568,d=.10,lp=None,pan=0):   # a phone alarm beep
    m=int(d*sr);w=np.arange(m)/sr;x=np.sin(2*np.pi*f*w)+.33*np.sin(2*np.pi*3*f*w)+.12*np.sin(2*np.pi*5*f*w);x*=np.minimum(1,np.minimum(w/.004,(d-w)/.012))
    if lp:x=sosfilt(butter(2,lp,fs=sr,output='sos'),x)
    add(x,t,g,pan)
def pbeep(t,g,f=1568,d=.115,lp=None,pan=0,sl=0):   # the same beep out of a parrot: a rattle in the throat, a wobble, a bit of air
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;fr=f*(1+.035*np.sin(np.pi*u)-.05*u**3+.012*np.sin(2*np.pi*38*w)+sl*u);p=2*np.pi*np.cumsum(fr)/sr;x=np.sin(p)+.55*np.sin(p*.5+.4)+.40*np.sin(2*p)+.30*np.sin(3*p)+.16*np.sin(4*p);x*=.72+.28*np.sign(np.sin(2*np.pi*92*w));x+=.22*bp(rng.normal(size=m),1200,6000);x=np.tanh(1.5*x)*np.minimum(1,np.minimum(w/.008,(d-w)/.022))
    if lp:x=sosfilt(butter(2,lp,fs=sr,output='sos'),x)
    add(x,t,g,pan)
def squawk(t,g,d=.22,f0=1150,f1=720):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0*(1-u)+f1*u;f=f*(1+.05*np.sin(2*np.pi*47*w));p=np.cumsum(f)/sr%1;x=(2*p-1)+.5*rng.normal(size=m);add(np.tanh(1.6*bp(x,650,5200))*np.sin(np.pi*np.minimum(1,u*1.05+.02))**.6,t,g,.1)
def krr(t,g,d=.35):   # a happy rattle
    m=int(d*sr);w=np.arange(m)/sr;x=bp(rng.normal(size=m),500,2600)*(np.sin(2*np.pi*27*w)>.2)*np.sin(np.pi*w/d);add(x,t,g)
def shaker(t0,t1,g):
    k=0
    while t0+k*U<t1:m=int(.05*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),4500,13000)*np.exp(-w*(75 if k%2 else 45)),t0+k*U+rng.uniform(-.004,.004),g*(1 if k%4==2 else .55),.35);k+=1
def bongo(t,g,f=330,pan=-.35):m=int(.16*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(f*w-60*f/330*w*w))*np.exp(-w*30)+.25*bp(rng.normal(size=m),900,4000)*np.exp(-w*160),t,g,pan)
def bong(t0,t1,g):
    k=0
    while t0+k*U<t1:
        q=k%8
        if q in(0,2,3,4,6,7):bongo(t0+k*U,g*(1 if q in(0,4) else .6),420 if q!=6 else 260)
        k+=1
def seedsnd(t0,d,g,k):
    for _ in range(k):m=int(.05*sr);w=np.arange(m)/sr;f=rng.uniform(1700,3900);add((np.sin(2*np.pi*f*w)+.6*rng.normal(size=m))*np.exp(-w*130),t0+d*rng.random()**1.1,g*rng.uniform(.3,1),rng.uniform(-.1,.5))
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def B3(t0,t1,fn,**k):
    j=0
    while t0+j*.62<t1:
        for o in(0,.155,.31):
            if t0+j*.62+o<t1-.02:fn(t0+j*.62+o,**k)
        j+=1
# 0 the hook: only the parrot, dry and loud
B3(0,.92,pbeep,g=.34)
B3(.93,2.42,pbeep,g=.075,lp=900,pan=.7)      # through the wall
B3(2.44,4.6,pbeep,g=.115,pan=.35);squawk(4.42,.03,.12)
thud(1.56,.12)
for a,b in((2.44,4.6),(4.66,8.42),(8.5,11.7),(12.78,14.9),(29.78,35.0),(36.42,37.66),(42.62,45.52)):shaker(a,b,.030 if a<29 or a>36 else .020);bong(a,b,.10 if a in(4.66,36.42,42.62) else .06)
paper(4.70,.2,.12);thud(4.82,.25);jangle(5.40,.05);thud(5.45,.20);thud(6.10,.42);tock(6.10,.2,.7);seedsnd(6.10,.25,.05,18)
seedsnd(7.02,.95,.055,70);clink(7.86,.03);krr(7.95,.07);squawk(8.16,.05,.16)
for k in range(1,6):tick(8.72+.21*k,.32)
click(10.62,.5);pop(10.66,880)
for k in range(9):pop(11.80+.095*k,520*2**(k/12));click(11.80+.095*k,.06)
pop(13.75,990);swish(13.70,.12,.05)
B3(15.12,16.70,abeep,g=.075,pan=-.25);buzz(15.12,.40);buzz(15.74,.40);buzz(16.36,.34)
click(16.72,.8);tick(16.74,.4)
for k in range(5):thud(17.10+k*.16,.13-.02*k)          # off to work
knock_=thud(17.92,.34);tock(17.93,.16,.5)
clink(18.55,.018);tick(20.25,.22);tock(20.62,.07,1.7)
B3(21.62,24.9,pbeep,g=.022,lp=700)
for t in(21.75,22.25,22.75,23.30,23.85):buzz(t,.24);pop(t,740)
B3(25.0,25.52,pbeep,g=.34);B3(25.62,26.22,pbeep,g=.10);swish(24.96,.2,.10);squawk(26.24,.10,.16);swish(26.3,.18,.05)
swish(26.70,.14,.08);clink(26.80,.05);tock(26.80,.14,1.3);clink(28.40,.045);krr(29.15,.05,.3)
for k in range(24):tick(29.97+k*.13+rng.uniform(-.015,.015),.075)
swish(33.50,.12,.05);pop(33.57,740);pop(34.47,880);pop(34.58,1175)
buzz(35.28,.40);ping(35.29,1.0)
seedsnd(36.42,.70,.09,80);thud(36.95,.16);thud(37.05,.16);squawk(36.62,.07,.18,900,1300);krr(37.15,.10,.4)
swish(37.95,.16,.05)
for o in(0,.155):pbeep(38.75+o,.20)
for o,f in((0,1319),(.155,1047)):pbeep(39.25+o,.20,f)
for o in range(5):pbeep(39.75+o*.078,.17,(1760,1397)[o%2],.07)
tick(40.52,.18);krr(41.1,.045,.4);tick(41.87,.18)
for t,p in((42.9,-.3),(43.8,.3),(44.8,0)):boom(t,.05,p,4)
g_,_sr=sf.read('gotit.wav');add(resample_poly(g_,sr,_sr),45.78,.62)
