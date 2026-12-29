REPO='/home/claude/w/mm/pipeline/film/'
exec(open(REPO+'chess/score.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=39.6'))
# REALLY FAR AWAY, in G / E minor. A three-note signal (B D E) asks in the celesta all through the film; nobody answers it until Nina does.
IN.update(mbx=10,vib=11)
for k in('mbx','vib'):EV[k]=[]
STOP=16.50
def pad(t,d,b,c,v,i='slow'):n('cel',t,d,b,v+6);n(i,t,d,c,v)
T1=((0,74,.45),(.45,79,.45),(.9,78,.3),(1.2,76,.3),(1.5,74,.45),(1.95,71,.9))
def tune(i,t0,k,v,tr=0,T=T1):
    for t,p,d in T:n(i,t0+t*k,d*k*1.5,p+tr,v)
def sig(i,t,v,tr=0,k=.17):
    for q,p in enumerate((83,86,88)):n(i,t+q*k,.9,p+tr,v)
# A deep space
pad(0,2.05,40,(59,64,66,71),46);n('cho',0,2.05,(59,64,66),34);sig('cele',.05,78);sig('cele',1.15,56)
for k,p in enumerate((52,59,64,66,71,66,64,59)):n('harp',.02+k*.255,1.1,p,52)
pad(2.05,1.67,36,(60,64,67,71),50);n('cho',2.05,1.67,(60,64,67),38);n('horn',2.2,1.5,(55,64),44)
for k,p in enumerate((48,55,60,64,67,71)):n('harp',2.05+k*.27,1.1,p,56)
# the message travels, and it is answered: two days
pad(3.72,1.88,43,(62,67,69,74),56);n('vln',3.72,1.88,(74,79),46);n('trem',3.72,1.88,(62,67,69),40)
for k in range(14):n('piz',3.72+k*.134,.12,(67,74,79,74)[k%4],60+k)
pad(5.60,1.10,45,(60,64,69,74),58);n('horn',5.6,1.05,(57,64),50);pad(6.70,.88,43,(62,67,71,74),64);n('vln',6.70,.88,(74,79,83),62);n('horn',6.7,.88,(55,62,67),56);sig('glk',6.72,66,0,.12);arp('harp',6.70,(55,62,67,71,74,79),.11,.8,64)
# but she texted me: everybody stops playing except the bassoon
n('piz',7.66,.3,(40,52,55),88);n('fag',7.68,.16,52,92);n('fag',7.92,.16,51,90);n('fag',8.16,.40,47,94);n('piz',8.16,.3,(35,47,51),84)
# B the kitchen: walking pizzicato, a carefree clarinet
for i,(b,c) in enumerate(((43,(59,62,67)),(40,(59,64,67)),(45,(60,64,69)),(38,(60,66,69)))):
    t=8.86+i*.545;n('piz',t,.3,(b,b+12),78);n('piz',t+.272,.2,c,56);n('slow',t,.55,c,30)
for t,p,d in((8.9,74,.25),(9.17,79,.25),(9.44,78,.2),(9.65,76,.2),(9.95,74,.4),(10.4,76,.2),(10.6,78,.3)):n('cla',t,d,p,70)
for k,p in enumerate((62,61,59)):n('fag',11.06+k*.17,.15,p-10,82)
pad(11.55,1.0,42,(60,66,69),40,'trem');[n('harp',11.5+k*.062,.8,p,44+2*k) for k,p in enumerate((54,57,60,62,66,69,72,74,78,81,84,86,90,93,96))]   # the phone lifts off
n('timp',12.10,.1,47,40);[n('timp',12.12+k*.055,.06,47,40+7*k) for k in range(8)]
# C four planets, two months each: the bass climbs, the orchestra piles in
PL=((12.55,1.0,40,(59,64,67,71)),(13.55,.95,43,(59,62,67,74)),(14.50,.95,45,(60,64,69,76)),(15.45,1.05,47,(63,66,71,78)))
for i,(t,d,b,c) in enumerate(PL):
    n('bass',t,d,b-12 if b>45 else b,78+8*i);n('cel',t,d,(b,b+12),78+7*i);n('slow',t,d,c,54+9*i);n('timp',t,.5,40 if i==0 else (43,45,47)[i-1],80+8*i);n('horn',t,d,(c[0],c[2]),58+13*i)
    st=d/8
    for k in range(8):n('piz',t+k*st,.1,(b+12,c[0],c[1],c[2])[k%4],70+7*i);n('pno',t+k*st,.2,(c[0],c[1],c[2],c[3])[k%4]+12,46+8*i)
    if i>0:n('vln',t,d,[q+12 for q in c[1:]],48+13*i)
    if i>1:n('cho',t,d,c,50+14*(i-1));n('trem',t,d,[q+12 for q in c],56+11*i)
for t,p,d in((12.55,64,.5),(13.05,67,.5),(13.55,71,.62),(14.17,69,.33),(14.5,72,.62),(15.12,71,.33),(15.45,75,.55),(16.0,78,.5)):n('horn',t,d,p,96);n('vln',t,d,p+12,82)
for k in range(9):n('timp',15.98+k*.055,.06,47,60+6*k)
# D december: nothing out here but one piano and the signal, unanswered
n('cel',17.0,2.4,28,54);n('slow',17.2,2.2,(52,59),24)
for t,p,d in((17.0,64,.9),(17.75,67,.9),(18.5,66,1.2)):n('pno',t,d,p,46)
sig('cele',18.9,44,-12,.2);n('cel',19.55,1.75,36,50);n('slow',19.55,1.75,(55,59,64),32);n('cho',19.6,1.7,(59,64,67),30);sig('cele',19.75,54);sig('cele',20.65,40)
# E lunch: a small plan
for i,(t,d,b,c) in enumerate(((22.05,.95,43,(59,62,67)),(23.0,.95,40,(59,64,67)),(23.95,1.0,48,(60,64,67)),(24.95,1.0,45,(60,64,69)),(25.95,1.05,50,(60,66,69)),(27.0,.98,43,(59,62,67,71)),(27.98,.97,40,(59,64,67,71)))):
    pad(t,d,b,c,36+3*i);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),d/6,.8,48+3*i);n('piz',t,.3,(b,b+12) if b<46 else (b-12,b),64+3*i);n('piz',t+d/2,.2,c,50+3*i)
for t,p,d in((22.15,74,.4),(22.6,79,.4),(23.05,78,.3),(23.4,76,.4),(24.0,76,.4),(24.45,79,.4),(24.95,81,.35),(25.4,79,.5),(27.05,79,.4),(27.5,83,.4),(28.0,81,.3),(28.35,79,.5)):n('cla' if t<26 else 'flt',t,d,p,68)
# F I'm sorry: strings lean in
pad(28.95,1.05,48,(60,64,67,74),52);n('vln',28.95,1.05,(72,76),50);pad(30.0,1.05,45,(60,64,69,72),58);n('vln',30.0,1.05,(76,81),58);n('horn',30.0,1.05,(57,64),50);n('trem',30.4,.65,(66,69,72),52)
for t,p,d in((29.1,76,.45),(29.6,74,.45),(30.05,72,.45),(30.5,76,.5)):n('pno',t,d*1.5,p,56)
[n('timp',30.55+k*.055,.06,50,44+6*k) for k in range(9)]
# G home: past every planet in a second and a half
H0=31.05;hb=1.57/4
for i,(b,c) in enumerate(((50,(62,66,69,74)),(48,(64,67,72,76)),(47,(62,67,71,79)),(50,(66,69,72,81)))):
    t=H0+i*hb;n('bass',t,hb,b-12,96);n('cel',t,hb,(b-12,b),100);n('timp',t,.3,(50,48,47,50)[i],98);n('slow',t,hb,c,78);n('vln',t,hb,[q+12 for q in c],86+4*i);n('horn',t,hb,(c[0],c[2]),92);n('cho',t,hb,c,66);n('trem',t,hb,[q+12 for q in c],80)
for k in range(24):n('pno',H0+k*1.57/24,.12,(50,54,57,60,62,66,69,72,74,78,81,84)[k//2]+(12 if k%2 else 0)+5,66+k);n('harp',H0+k*1.57/24,.5,62+int(k*1.6),70)
# H she answers: the three notes come back, answered
n('piz',32.66,.3,(43,55,59,62),84);sig('glk',32.68,76,0,.13);sig('mbx',33.15,70,0,.16);pad(32.66,1.45,43,(59,62,67,71),46);n('cla',33.3,.35,83,66);n('cla',33.68,.45,79,66)
# I two cups
FN=((34.15,1.0,43,(62,67,71,74)),(35.15,1.0,48,(64,67,72,76)),(36.15,.95,45,(60,64,69,72)),(37.10,.90,50,(62,66,69,72)),(38.0,1.6,43,(62,67,71,74)))
for i,(t,d,b,c) in enumerate(FN):n('bass',t,d,b-12 if b>45 else b,80);n('cel',t,d,(b-12,b) if b>45 else (b,b+12),84);n('slow',t,d,[q+12 for q in c],74);n('vln',t,d+.05,c,82);n('horn',t,d,(c[0],c[2]),62);n('timp',t,.6,43 if b in(43,48) else 45 if b==45 else 50,66);arp('harp',t,(b+12,c[0],c[1],c[2],c[3],c[3]+5 if b!=43 else 79),.16,.9,66)
for t,p,d in((34.15,74,.45),(34.62,79,.5),(35.15,79,.3),(35.45,78,.3),(35.75,76,.4),(36.15,76,.45),(36.6,81,.5),(37.1,78,.35),(37.45,76,.35),(37.8,74,.2),(38.0,79,1.4)):n('pno',t,d*1.5,(p,p+12),70);n('flt',t,d,p+12,56)
sig('glk',38.05,60,0,.15);sig('mbx',38.65,54,0,.15)
G=dict(piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.55,harp=.8,horn=.5,trem=.7,bell=.4,cele=.75,bass=.6,timp=.9,mbx=.75,vib=.6)
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:mu+=stem(k)*G[k]
dry=mu.copy();CUTS=[(STOP,16.98),(7.60,7.66),(32.60,32.66),(21.35,22.03)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/((.012 if p_<21 or p_>30 else .25)*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
q=np.arange(N)/sr;wet=np.interp(q,[0,7.5,7.7,11.4,12.5,16.5,17,21.4,22.1,30.9,31.1,32.6,32.8,39.6],[.62,.62,.28,.28,.5,.5,.8,.8,.32,.36,.55,.55,.34,.42])
mu=dry+wet[:,None]*verb(dry,3.4,4200,1);mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(q,[0,7.6,7.7,12.4,12.6,14.4,16.4,16.9,17,21.9,22.1,28.9,29,30.9,31.05,32.6,32.7,34.1,34.2,39.6],[1.15,1.15,1.1,1.1,.95,.95,1.05,1.05,1.5,1.5,1.15,1.15,1.1,1.05,1.1,1.1,1.15,1.15,1.0,1.0]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def pop(t,f=880):
    m=int(.35*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.5*w))*np.exp(-w*14),t,.13)
def buzz(t,d=.40,g=.30):
    m=int(d*sr);w=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*w))*.4+np.sin(2*np.pi*82*w)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(w/.02,(d-w)/.04)),t,g)
def ping(t,g,f=1240,pan=0):   # a radio ping with a long tail
    for j in range(4):
        m=int(.5*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(f*w+30*np.exp(-w*40)))*np.exp(-w*9)*np.minimum(1,w/.004),t+j*.11,g*.42**j,pan*(1 if j%2 else -1))
def whoosh(t,d,g,lo=250,hi=2600,pan=0):
    m=int(d*sr);w=np.linspace(0,1,m);x=rng.normal(size=m);e=np.sin(np.pi*w**1.6)**2;add((bp(x,lo,hi*.5)*(1-w)+bp(x,lo*2,hi)*w)*e,t,g,pan)
def boom(t,g):
    m=int(2.6*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(36*w+16*(1-np.exp(-w*9))/3))*np.exp(-w*4),t,g)
def clink(t,g):
    m=int(.5*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*w)*np.exp(-w*k) for a,f,k in((1,2350,16),(.6,4120,24),(.35,6480,34))),t,g,.2)
hum=np.stack([sosfilt(butter(2,[45,190],'band',fs=sr,output='sos'),rng.normal(size=N)) for _ in(0,1)],1);he=np.interp(q,[0,7.58,7.62,12.5,12.6,16.5,16.6,22.0,22.05,39.6],[1,1,0,0,.6,.6,1.2,1.2,0,0]);fx+=hum*he[:,None]*.060   # the empty room of space
for i in range(5):ping(3.84+i*.26,.050,1240,.4)
for i in range(3):ping(5.62+i*.24,.045,1240,.3)
for i in range(4):ping(6.74+i*.24,.060,1660,.4)
buzz(7.72,.36,.24);whoosh(11.25,1.35,.16)
for t in(12.55,13.55,14.5,15.45):whoosh(t-.22,.55,.20,180,1800)
m=int(1.9*sr);w=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,5000)*w**3,STOP-1.9,.05);boom(STOP,.42)
for i in range(4):ping(19.74+i*.30,.050,1240,.4)
pop(22.9,740);pop(25.95,880);pop(26.05,1175);buzz(27.02,.40,.20);pop(27.08,990);pop(29.50,740)
whoosh(30.95,.7,.30,200,3000,-.3);whoosh(31.35,.55,.30,300,4200,.4);whoosh(31.65,.5,.30,300,4200,-.4);whoosh(31.95,.75,.34,250,3600);boom(32.60,.20)
pop(32.70,880);pop(32.81,1318);clink(34.20,.05);clink(34.42,.03)
fx+=.16*verb(fx,1.6,5000,5)
vo=np.zeros((N,2));VT={}
def say(k,t,a=0,b=None,g=.16,nm=None):
    x,s=sf.read(f'l_{k}.wav');x=x[int(a*s):int(b*s) if b else None];f=int(.008*s);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);x=resample_poly(x,160,147) if s==44100 else resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*g;VT[nm or k]=(t,t+len(x)/sr)
say('1',.10);say('2',8.96);say('3',16.55,g=.165);say('4',22.15);say('5',29.05,0,2.25);say('5',32.72,2.50,nm='5b');say('6',34.45,g=.165)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
M_=mu*.50*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None];y=vo+M_
fo=np.ones(N);z=int(.5*sr);fo[-z:]=np.linspace(1,0,z);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
print('VO',VT);r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,1.9),(2.2,7),(7.7,8.6),(9,11.8),(12,14.7),(14.9,16.5),(16.55,18.9),(19.6,21.2),(21.4,22),(22.1,28),(29,31),(31.1,32.6),(32.7,34),(34.5,38.3))})
for k,(a,b) in VT.items():
    z=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[z]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[z],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
