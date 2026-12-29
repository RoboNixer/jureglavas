exec(open('/home/claude/jureglavas/pipeline/film/chess/score.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=38.5'))
# THE DOG IN THE BATH, in D: a dignified little march for a dog in a paper hat (bassoon, pizzicato, clarinet); the bang makes the band jump; dusk strings; rocket -> the music stops, wind; oboe and a cold tremolo on the bench;
# his march tiptoes back with wet feet; strings get up with the message; full orchestra in the golden snow and at midnight; harp, celesta and warm strings in the bath
IN.update(mbx=10,vib=11,tub=58)
for k in('mbx','vib','tub'):EV[k]=[]
STOP=15.60
def pad(t,d,b,c,v,i='slow'):n('cel',t,d,b,v+6);n(i,t,d,c,v)
def tune(i,t0,q,v,tr=0,T=None,leg=.9):
    for t,p,d in T:n(i,t0+t*q,d*q*leg,p+tr,v)
MA=((0,66,.75),(.75,69,.25),(1,74,1),(2,73,.75),(2.75,71,.25),(3,69,1),(4,71,.75),(4.75,74,.25),(5,67,1),(6,69,.5),(6.5,67,.5),(7,66,1),(8,64,.75),(8.75,67,.25),(9,71,1),(10,69,.5),(10.5,67,.5),(11,64,.5),(11.5,66,.5),(12,62,1.6))   # his march
CH=((50,(57,62,66)),(45,(57,61,64)),(43,(59,62,67)),(50,(57,62,66)),(40,(59,64,67)),(45,(57,61,67)),(50,(57,62,66)))
q=.44
for i,(b,c) in enumerate(CH[:6]):
    t=.02+i*2*q;n('piz',t,.25,(b,b-12),84);n('piz',t+q*.5,.2,c,54);n('piz',t+q,.25,b-5 if b>45 else b+7,74);n('piz',t+1.5*q,.2,c,54);n('slow',t,2*q,c,26);n('tub',t,q*.5,b-12,50);n('tub',t+q,q*.4,(b-5 if b>45 else b+7)-12,42)
tune('fag',.02,q,88,-12,MA);tune('cla',.02+8*q,q,64,0,MA[14:]);n('glk',2.80,.5,86,40);n('glk',5.02,.5,(86,90),44)
# very brave: postmen, thunder, cat - one proud note each
for t,b,c in((5.72,43,(59,62,67)),(6.32,45,(57,61,64)),(6.98,47,(59,62,66))):n('piz',t,.3,(b,b+12),88);n('horn',t,.35,(c[0],c[2]),62);n('fag',t,.3,c[2],88);n('slow',t,.55,c,34);n('piz',t+.3,.2,c,56)
tune('fag',7.62,.40,86,0,((0,62,.5),(.5,64,.5),(1,66,.5),(1.5,69,.5),(2,74,1.5)));n('slow',7.62,1.5,(57,62,66),36);n('horn',8.42,.7,(62,66,69),60);n('timp',8.42,.4,38,50)
n('trem',9.40,1.35,(59,65),34)
for k,p in enumerate((74,73,72,71,70,69)):n('fag',9.44+k*.085,.09,p-12,78-4*k)
n('piz',10.12,.3,(38,50),64);n('piz',10.46,.3,(41,53),58)
# dusk: strings in B minor, a clock in the harp
for i,(t,d,b,c) in enumerate(((10.85,1.3,47,(62,66,71)),(12.15,1.3,43,(62,67,71)),(13.45,1.15,40,(59,64,71)),(14.60,1.0,42,(61,64,70)))):
    pad(t,d,b,c,42+5*i);arp('harp',t,(c[0],c[1],c[2],c[1]),d/4,.8,46+4*i);n('trem',t,d,[p+12 for p in c[1:]],26+7*i)
for t,p,d in((10.95,78,.5),(11.5,76,.4),(11.95,74,.9),(12.9,79,.4),(13.3,78,.4),(13.65,76,.8)):n('cla',t,d,p,60)
for k in range(9):n('timp',14.85+k*.085,.07,42,30+6*k)
n('vln',14.85,.74,(73,76),58)
# on the bench: nobody there
n('trem',19.80,1.45,(59,66),30);n('cel',19.80,1.45,35,44)
for t,p,d in((19.95,74,.4),(20.35,73,.4),(20.75,71,.55)):n('obo',t,d,p,64)
n('harp',21.30,.6,(66,71,74),60)
# he's home: the march on wet tiptoes, then a smile
for k,(b,c) in enumerate(((50,(57,62,66)),(45,(57,61,64)))):
    t=22.45+k*.86;n('piz',t,.25,(b,b-12),84);n('piz',t+.215,.2,c,56);n('piz',t+.43,.25,b-5 if b>45 else b+7,74);n('piz',t+.645,.2,c,56);n('slow',t,.86,c,34)
tune('fag',22.45,.43,90,-12,MA[:6]);n('cla',24.15,.2,78,70)
# the message: it gets up and walks
for i,(t,d,b,c) in enumerate(((24.37,1.0,50,(62,66,69)),(25.37,1.0,47,(62,66,71)),(26.37,1.0,43,(62,67,71)),(27.37,.57,45,(61,64,69)),(27.94,.56,45,(61,67,69,73)))):
    pad(t,d,b,c,40+5*i);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),d/6,.8,52+4*i);n('piz',t,.3,(b,b-12),66+5*i);n('piz',t+d/2,.3,c,54+4*i)
    if i>1:n('vln',t,d,[p+12 for p in c[-2:]],44+14*(i-2));n('horn',t,d,c[:2],44+12*(i-2))
tune('cla',24.45,.5,70,0,((0,78,.75),(.75,76,.25),(1,74,1),(2,74,.75),(2.75,76,.25),(3,78,1),(4,79,.75),(4.75,78,.25),(5,76,1)))
for k in range(8):n('timp',27.94+k*.07,.06,45,44+7*k)
for k,p in enumerate((69,71,73,74,76,78,79,81)):n('vln',27.94+k*.07,.07,p,66+5*k)
# the golden walk and midnight: his march, big
def big(t,d,b,c,v=0):n('bass',t,d,b-12 if b>45 else b,90+v);n('cel',t,d,(b,b+7),86+v);n('slow',t,d,c,82+v);n('horn',t,d,(c[0],c[1]),80+v);n('timp',t,.5,38 if b in(50,43,38) else 45,88+v);n('cho',t,d,c[:3],58+v);arp('harp',t,(b+12,c[0],c[1],c[2],c[2]+5,c[2]+12),d/6,.8,70)
for t,d,b,c in((28.50,.82,50,(62,66,69,74)),(29.32,.83,47,(62,66,71,74)),(30.15,.80,43,(62,67,71,74)),(30.95,.80,45,(61,67,69,76))):big(t,d,b,c,6 if t>30 else 0);n('piz',t+d/2,.25,c[:3],84)
for i,v,tr in(('vln',104,12),('horn',96,0),('flt',80,12)):tune(i,28.50,.4125,v,tr,MA[:6],1.0);tune(i,30.15,.40,v+4,tr,((0,71,.75),(.75,74,.25),(1,79,1),(2,81,.75),(2.75,79,.25),(3,76,1)),1.0)
n('glk',28.5,1,86,56);n('glk',30.15,1,91,60)
# in the bath: small again, the same march as a lullaby
for i,(t,d,b,c) in enumerate(((31.75,1.1,50,(57,62,66,69)),(32.85,1.1,47,(59,62,66,71)),(33.95,1.1,43,(59,62,67,71)),(35.05,1.1,45,(57,61,67,69)),(36.15,2.3,50,(57,62,66,69)))):
    n('bass',t,d,b-12,66);n('cel',t,d,(b,b+7),66);n('slow',t,d,c,60);n('vln',t,d,[p+12 for p in c[1:3]],46);arp('harp',t,(b,c[0],c[1],c[2],c[3],c[2]+12),.18,.9,60)
tune('cele',31.80,.55,72,12,MA[:6],1.3);tune('pno',31.80,.55,60,0,MA[:6],1.3);tune('cele',34.0,.55,70,12,((0,71,.75),(.75,74,.25),(1,67,1),(2,69,.5),(2.5,67,.5),(3,64,1),(4,62,2.4)),1.3);tune('cla',34.0,.55,52,0,((0,71,.75),(.75,74,.25),(1,67,1),(2,69,.5),(2.5,67,.5),(3,64,1),(4,66,2.4)),1.0)
n('fag',37.30,.18,50,70);n('fag',37.55,.4,50,74);n('glk',36.2,1.2,90,48)
G=dict(piz=1.05,cla=1.3,fag=1.35,glk=.40,flt=.55,obo=.7,pno=.9,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.62,bass=.6,timp=.9,mbx=.75,vib=.5,tub=.45)
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3),end=' ');mu+=x*G[k]
dry=mu.copy();CUTS=[(STOP,19.70)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.015*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.4,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.22*sr))
mu=dry+.40*W*tl[:,None];mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,5.6,5.8,9.2,10.8,10.9,15.6,19.7,24.3,24.4,28.4,28.5,30.1,30.22,30.92,31.05,31.6,31.8,38.5],[1.15,1.1,1.05,1.05,1.0,1.1,1.0,1.2,1.1,1.0,1.0,1.10,1.1,.55,.55,1.25,1.15,1.0,1.0]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def boom(t,g,near=0,pan=0):   # a firework: a thump, then crackle; near=0 through a closed window
    m=int(1.5*sr);w=np.arange(m)/sr;x=np.sin(2*np.pi*(44*w+3.5*(1-np.exp(-w*22))))*np.exp(-w*(6 if near else 8));x+=bp(rng.normal(size=m),60,2600 if near else 420)*np.exp(-w*(9 if near else 14))*(.9 if near else .7);add(x,t,g,pan)
    k=int((90 if near else 40));
    for _ in range(k):u=np.arange(int(.03*sr))/sr;add(bp(rng.normal(size=len(u)),1500 if near else 500,9000 if near else 1500)*np.exp(-u*190),t+.18+abs(rng.normal())*.42,g*(.30 if near else .35)*rng.uniform(.2,1),np.clip(pan+rng.uniform(-.4,.4),-1,1))
def whistle(t,d,g):
    m=int(d*sr);w=np.arange(m)/sr;f=900+1500*(w/d)**.7;x=np.sin(2*np.pi*np.cumsum(f+25*np.sin(2*np.pi*31*w))/sr)*.6+bp(rng.normal(size=m),1500,5000)*.35;add(x*np.sin(np.pi*np.minimum(1,w/d*.55+.05))*(.3+.7*w/d),t,g)
def pop(t,f=880):
    m=int(.35*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.5*w))*np.exp(-w*14),t,.13)
def buzz(t,d=.40):
    m=int(d*sr);w=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*w))*.4+np.sin(2*np.pi*82*w)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(w/.02,(d-w)/.04)),t,.30)
def tink(t,f,g,dec=26):w=np.arange(int(.4*sr))/sr;add((np.sin(2*np.pi*f*w)+.4*np.sin(2*np.pi*f*2.76*w))*np.exp(-w*dec),t,g,rng.uniform(-.3,.3))
def jingle(t,g):
    for k in range(5):tink(t+.045*k+rng.uniform(0,.02),rng.uniform(3300,5600),g*rng.uniform(.4,1),34)
def squeak(t,g):   # the duck
    m=int(.16*sr);w=np.arange(m)/sr;f=1150+500*np.sin(np.pi*w/.16);ph=2*np.pi*np.cumsum(f)/sr;add((np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph))*np.sin(np.pi*w/.16)**.6,t,g)
def crunch(t,g,pan=0):
    m=int(.20*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),500,5200)*(rng.random(m)<.35)*np.sin(np.pi*np.minimum(1,w/.20))**1.2,t,g,pan)
def step(t,g,pan=0):   # a wet paw on tile
    m=int(.07*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),700,3800)*np.exp(-w*90),t,g,pan);tink(t+.012,rng.uniform(2300,3000),g*.10,90)
for t,g in((.02,.10),(.47,.13),(1.37,.13),(2.22,.10),(2.92,.12),(3.72,.10),(4.62,.12),(5.32,.09),(6.22,.12),(7.12,.12)):boom(t,g*2.0,0,rng.uniform(-.3,.3))
boom(9.30,.62);boom(9.52,.38,0,-.3);boom(9.85,.40,0,.3);boom(10.35,.22)
squeak(3.02,.055);squeak(9.42,.08)
w=np.arange(int(.5*sr))/sr;add(bp(rng.normal(size=len(w)),300,2500)*np.sin(np.pi*w/.5)**2,9.38,.06)   # he slides down into the blanket
boom(12.62,.12,1,.5);tink(12.0,2100,.05);tink(12.13,2100,.04)
jingle(14.86,.05);whistle(14.84,.70,.10);boom(15.55,.95,1);crunch(15.66,.28,.1);crunch(15.75,.24,.3);crunch(15.86,.18,.5);crunch(15.98,.12,.7);crunch(16.10,.07,.8);jingle(16.08,.10)
boom(16.58,.16,1,.4);boom(18.58,.14,1,-.4)
w=np.arange(int(8.7*sr))/sr;wd=bp(rng.normal(size=len(w)),160,900)*(.6+.4*np.sin(w*1.1+1))*np.minimum(1,np.minimum(w/.4,(8.7-w)/.4))*np.interp(w,[0,2.4,2.9,6.4,8.7],[.35,.4,1,1,.6]);add(wd,13.45,.050)
jingle(18.2,.022)
buzz(21.28,.34);buzz(21.72,.34)
for i in range(7):step(22.50+i*.155,.10*(1-.07*i),.25*(-1)**i)
pop(24.42,740);pop(25.75,880);pop(25.85,1175);buzz(27.37,.38);buzz(27.55,.38)
for i in range(4):crunch(28.62+i*.38,.12,.2*(-1)**i)
jingle(28.8,.03);jingle(29.5,.03)
for t,g,p in((29.98,.34,-.3),(30.38,.18,.3),(30.65,.16,-.5),(30.98,.28,.1),(31.18,.45,0),(31.38,.30,.5)):boom(t,g,1,p)
for i in range(10):boom(31.95+.62*i,.085,0,rng.uniform(-.4,.4))
tink(34.2,2900,.05,9);tink(34.23,3480,.04,9)
fx+=.10*verb(fx,1.1,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.16,'4':.155,'6':.172,'7':.172,'8':.165}.get(k,.157));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
fd=(1-.55*np.clip(e/.035,0,1))[:,None]
y=vo+mu*.52*duck[:,None]+fx*fd
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print();print({k:r(*k) for k in((0,2.3),(3,5.4),(5.8,7.6),(9.2,10.2),(11,13.3),(14.8,15.5),(15.55,16.4),(16.6,18.8),(19,19.8),(19.8,21),(24.4,27.7),(28.1,29.8),(30.95,31.5),(31.6,34),(34.6,38))})
M_=mu*.52*duck[:,None]+fx*fd
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
