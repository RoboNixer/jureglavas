exec(open('/home/claude/mm/pipeline/film/pumpkin/fx15.py').read().split("windy(0,3.9,.05)")[0])
def tup(t,g,f=1,pan=0):   # a drop on a tight umbrella
    m=int(.10*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(210*f*q+1.1*(1-np.exp(-q*90))))*np.exp(-q*48)+.5*bp(rng.normal(size=m),500,3200)*np.exp(-q*130),t,g,pan)
def plink(t,f,g,pan=0):   # a drop in water, or in china
    m=int(.22*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(f*q+f*1.6*q*q))*np.exp(-q*24)+.35*np.sin(2*np.pi*f*2.71*q)*np.exp(-q*40),t,g,pan)
def shower(t0,t1,g,roof=True):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),900,7500,1)*np.minimum(1,np.minimum(w/.15,(t1-t0-w)/.25)),t0,g*.30)
    for _ in range(int((t1-t0)*60)):
        u=rng.uniform(t0,t1);tup(u,g*rng.uniform(.25,1),rng.uniform(.8,1.9),rng.uniform(-.6,.6)) if rng.random()<.6 else plop(u,rng.uniform(500,1500),g*rng.uniform(.3,.9))
def croak(t,g,f=1.0,pan=0):   # crr-eck!
    for d0,d,a in((0,.13,.7),(.17,.20,1)):
        m=int(d*sr);w=np.arange(m)/sr;u=w/d;fr=(620+420*u)*f;pu=np.exp(-((w*52*f)%1)*4.5);x=(np.sin(2*np.pi*np.cumsum(fr)/sr)+.6*np.sin(4*np.pi*np.cumsum(fr)/sr)+.3*np.sin(6*np.pi*np.cumsum(fr)/sr))*pu*np.sin(np.pi*np.minimum(1,u*1.02))**.45;add(bp(x,350,4200),t+d0,g*a,pan)
def boingf(t,g,f=190):m=int(.5*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(f*q+9*np.sin(2*np.pi*8*q)*np.exp(-q*6)/8*2))*np.exp(-q*7),t,g)
wet=[k+.5 for k in range(28)]
for t in wet:
    if t<4.2 or 10.6<t<14 or 14.6<t<15.9 or 17.7<t<22.3:tup(t,.42);[plop(t+.42+j*.13,rng.uniform(600,1250),.035) for j in range(4)]
    elif t<5.56 or 15.98<t<17.7:plink(t,720,.16);
    elif t<10.6:k=int(t-5.5);plink(t,1180*2**([0,2,5,7,9,12][k]/12),.24);clink(t,.018)
    elif 22.35<t<26.5:plink(t,(900 if t<25 else 720),.13 if t<25 else .20,-.3)
shower(0,4.2,.05)
for a,b in((0,4.2),(10.62,15.95),(17.7,22.3)):   # what runs off the ribs into the pool
    for _ in range(int((b-a)*9)):plop(rng.uniform(a,b-.1),rng.uniform(520,1400),rng.uniform(.012,.035))
swish(5.60,.25,.05);paper(7.86,.22,.05)
for k,t in enumerate((10.66,10.98,11.30,11.62)):stretch(t,.30,.10,220*2**(k/6),620*2**(k/6));swish(t,.25,.05,(-.4,.4)[k%2])
for k in range(4):plop(12.55+k*.5,380,.20);water(12.55+k*.5,12.80+k*.5,.05)
boingf(14.42,.20);swish(14.42,.3,.07);plop(14.78,300,.34);water(14.78,15.05,.10);croak(15.42,.20)
for t in(15.98,16.30,16.62):paper(t-.02,.16,.13);thud(t+.03,.10)
swish(17.22,.38,.06);plop(17.60,420,.12)
for k in range(18):tock(18.05+1.75*(k/18)**.75,.10,1.2+k*.05)
thud(19.80,.22);pop(22.55,740);pop(T_R1:=23.75,880);pop(23.86,1175)
buzz(26.62,.42);ping(26.63,1.05)
clink(27.14,.10);knock(27.14,.22,1.7);ratch=[tock(27.24+k*.06,.16,2.4) for k in range(5)]
m=int(6.0*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),90,420,1)*np.minimum(1,np.minimum(w/.5,(6-w)/.4)),28.5,.016)
for t in np.arange(29,34.3,1.0):tock(t,.045,1.4)
paper(30.6,.35,.08);croak(34.02,.055,.86)
pop(34.55,740);pop(35.55,880);pop(35.66,1175);buzz(36.40,.42);ping(36.41,1.05)
creak(36.98,.32,.10,260,420);shower(37.10,39.02,.15);shower(42.30,45.95,.075)
swish(39.02,.25,.06);croak(39.62,.15,1.0,-.35);swish(41.04,.3,.07);boingf(41.06,.16,240);plop(41.42,320,.30);croak(42.02,.17,1.42,.35)
for t in(39.5,40.5,41.5):tup(t,.26);[plop(t+.42+j*.13,rng.uniform(600,1250),.03) for j in range(4)]
pop(44.40,880);shimmer(44.4,45.4,.018,14)
