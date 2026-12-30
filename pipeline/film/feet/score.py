import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=40.6;N=int(END*sr);rng=np.random.default_rng(3);B=.625
sy=tinysoundfont.Synth(samplerate=sr);fid=sy.sfload(os.path.expanduser('~/tts/gu.sf2'))
IN=dict(piz=45,cla=71,fag=70,glk=9,flt=73,obo=68,pno=0,vln=48,slow=49,cel=42,cho=52,harp=46,horn=60,trem=44,bell=14,cele=8,bass=43,vib=11,xyl=13,mar=12,tpt=56,hps=6,box=10)
EV={k:[] for k in list(IN)+['timp']}
def n(i,t,d,p,v):
    for q in(p if hasattr(p,'__len__') else[p]):EV[i].append((t+rng.normal()*.004,1,q,v));EV[i].append((t+d,0,q,0))
def stem(i,cc=None):
    s=sy;ch=0;s.program_select(ch,fid,0,47 if i=='timp' else IN[i]);ev=sorted(EV[i],key=lambda e:(e[0],e[1]));out=[];pos=0
    for t,on,p,v in ev+[(END,2,0,0)]:
        k=max(pos,int(max(0,t)*sr))
        if k>pos:out.append(np.frombuffer(bytes(s.generate(k-pos)),dtype='f4').reshape(-1,2).copy());pos=k
        if on==1:s.noteon(ch,p,int(min(127,v)))
        elif on==0:s.noteoff(ch,p)
    s.sounds_off_all() if hasattr(s,'sounds_off_all') else [s.noteoff(0,q) for q in range(128)];s.generate(sr*3)
    x=np.concatenate(out)[:N];return np.pad(x,((0,N-len(x)),(0,0)))

def arp(i,t,notes,st,d,v,acc=6):
    for k,p in enumerate(notes):n(i,t+k*st,d,p,v+(acc if k%3==0 else 0))

def mel(i,t0,q,P,v,tr=0):
    for b,p,l in P:n(i,t0+b*q,l*q*.95,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
F_=(41,(57,60,65));Bb=(46,(58,62,65));C_=(48,(58,60,64));Dm=(38,(57,62,65));Gm=(43,(58,62,67));A7=(45,(55,61,64));C1=(36,(55,60,64))
def oom(t,q,ch,v=74,i='piz',bass=0):      # 4 beats: bass chord bass chord
    b,c=ch
    for k in range(2):n(i,t+2*k*q,.3,b+(7 if k and b<44 else -5 if k else 0),v+6);n(i,t+(2*k+1)*q,.2,c,v-14);bass and n('bass',t+2*k*q,.3,b+(7 if k and b<44 else -5 if k else 0),bass)
def waltz(t,q,ch,v=72,i='piz',bass=0):
    b,c=ch;n(i,t,.3,b,v+8);n(i,t+q,.2,c,v-12);n(i,t+2*q,.2,c,v-15);bass and n('bass',t,.4,b,bass)

# TWO MIDNIGHTS in F. Auld Lang Syne (traditional, 1788) twice: silly and quick for the children, slow and true for the two of them
AL=((-1,60,1),(0,65,1.5),(1.5,65,.5),(2,65,1),(3,69,1),(4,67,1.5),(5.5,65,.5),(6,67,1),(7,69,1),(8,65,1.5),(9.5,65,.5),(10,69,1),(11,72,1),(12,74,2.8),(15,74,1),(16,72,1.5),(17.5,69,.5),(18,69,1),(19,65,1),(20,67,1.5),(21.5,65,.5),(22,67,1),(23,69,1),(24,65,1.5),(25.5,62,.5),(26,62,1),(27,60,1),(28,65,3))
HA=((0,F_),(4,C_),(8,F_),(12,Bb),(16,F_),(20,C_),(24,Bb),(26,C_),(28,F_))
def tune(i,t,q,a,b,v,tr=0):mel(i,t-a*q,q,[z for z in AL if a<=z[0]<b],v,tr)
# the clock is wound: faster and faster, up four hours
ts=[0.12+1.90*(k/26)**.80 for k in range(27)]
for k,t in enumerate(ts):
    p=(53,56,59,62)[k%4]+3*(k//4);n('piz',t,.12,p,58+k);n('xyl',t,.08,p+24,40+1.6*k)
    if k%2==0:n('fag',t,.10,p-12+(12 if p<60 else 0),58+k)
n('slow',0,2.0,(53,59),30);[n('timp',1.55+k*.055,.06,41,30+5*k) for k in range(9)]
n('piz',2.05,.3,(41,53,60,65),92);n('glk',2.05,.8,(77,89),58);n('tpt',2.05,.18,(65,69),58)
# Dad tiptoes off
for k,(t,p) in enumerate(((2.62,53),(2.84,57),(3.06,60),(3.28,59),(3.50,58),(3.70,52))):n('fag',t,.13,p-12+(12 if p<54 else 0),76);n('piz',t+.11,.12,(p+12,),56)
# the children's midnight: as fast as it goes
q=.196
for k in range(2):oom(3.98+4*k*q,q,(F_,C_)[k],92,bass=88)
for i_,v,tr in(('cla',98,12),('flt',86,24),('xyl',72,24),('tpt',74,0)):tune(i_,3.98,q,0,8,v,tr)
[n('timp',3.98+k*q,.1,41 if k%2==0 else 48,90) for k in range(8)]
# fast asleep: music box, running down
q=.33
for b,p,l in AL[1:7]:n('box',5.66+b*q*(1+.028*b),.6,p+12,48-2.0*b)
n('slow',5.60,1.9,(53,60,65),26)
# so are we
for k,p in enumerate((60,57,53,48)):n('fag',7.62+k*.09,.12,p-7,84);n('piz',7.62+k*.09,.12,p,60)
n('fag',8.10,.45,36,92);n('cel',8.10,.5,(36,41),64)
# year after year: one step up each time
YC=((41,(57,60,65)),(43,(58,62,67)),(45,(60,64,69)),(46,(62,65,70)),(48,(64,67,72)),(50,(65,69,74)))
for k,(b,cc) in enumerate(YC):
    t=8.70+.46*k;n('piz',t,.2,b,84);n('piz',t+.153,.14,cc,60);n('piz',t+.306,.14,cc,56);n('bass',t,.25,b,64);n('slow',t,.44,cc,40+4*k);n('glk',t,.4,cc[2]+12,44+3*k);n('cla',t,.20,cc[2],66+3*k);n('cla',t+.23,.18,cc[1],58+3*k)
    if k>2:n('horn',t,.44,cc[:2],50+4*k)
n('piz',11.46,.3,(48,55,60,64),86);n('slow',11.46,1.4,(55,60,64,70),40);arp('harp',11.62,(60,64,67,70,72,76),.075,.6,48);n('fag',12.45,.14,48,70);n('fag',12.66,.22,48,66)
# one in the morning
q=.62
for b,p,l in AL[1:6]:n('pno',13.10+b*q,l*q*1.5,p,40)
n('slow',13.05,2.5,(50,57,62),24);n('cel',13.05,2.5,38,30);n('fag',16.14,.16,53,58);n('fag',16.40,.30,46,56)
# breakfast
for k,(t,b,cc) in enumerate(((17.06,41,(60,65,69,72)),(18.54,46,(62,65,70,74)),(20.02,43,(58,62,67,70)),(21.50,48,(60,64,67,70)))):
    L=1.45;n('cel',t,L,b,48+3*k);n('slow',t,L,cc[1:],34+4*k);arp('harp',t,cc+cc[::-1],L/8,.8,46+3*k)
tune('cla',17.15,.37,0,8,60);tune('cla',20.10,.37,8,15,64);tune('flt',20.10,.37,8,15,40,12)
[n('timp',22.42+k*.060,.06,48,30+7*k) for k in range(8)]
# feet up!
n('piz',24.74,.25,(41,53,60,65,69),104);n('tpt',24.74,.16,(65,69,72),84);n('timp',24.74,.3,41,100);n('bass',24.74,.3,41,92)
for k in range(12):n('xyl',25.02+k*.092,.08,(65,69,72,77)[k%4]+3*(k//4)+12,54+2*k);n('piz',25.02+k*.092,.09,(53,57,60)[k%3]+3*(k//4),62+2*k)
n('trem',25.0,1.2,(60,65,69),50);n('flt',25.95,.25,(84,),60)
# one sparkler, then all of them
n('trem',26.30,1.25,(72,77),26);arp('cele',26.40,(77,81,84,89,84,81,77,84),.14,.5,40,3)
for k in range(17):n('timp',27.42+k*.050,.06,48,26+4.4*k)
for k in range(20):n('harp',27.46+k*.040,.5,53+(0,4,7,12)[k%4]+12*(k//4)//1-7*(k//8)*0 if k<16 else 96+k-16,44+2*k)
n('slow',27.45,.85,(58,60,64,67),60);n('horn',27.45,.85,(52,58),62);n('trem',27.45,.85,(70,72,76,79),66)
# our own midnight
q=.545;t0=28.30
for a,cc in HA:
    if a<8:
        t=t0+a*q;v=1 if a<8 else .8;n('bass',t,4*q,cc[0],84);n('cel',t,4*q,(cc[0],cc[0]+12),74);n('slow',t,4*q,cc[1],64);n('horn',t,4*q,cc[1],58);arp('harp',t,tuple(cc[1])+(cc[1][0]+12,cc[1][1]+12,cc[1][2]+12,cc[1][1]+12,cc[1][0]+12),q/2,.9,52)
n('vln',t0-q,q*.95,60,84);n('vln',t0-q,q*.95,72,66);n('timp',t0,.8,41,104);n('glk',t0,1,(89,),50)
tune('vln',t0,q,0,8,92);tune('vln',t0,q,0,8,72,12);tune('horn',t0,q,0,8,66);tune('flt',t0,q,0,8,44,24)
n('slow',t0+8*q,.40,(57,60,65),44);n('vln',t0+8*q,.40,(65,77),60);n('cel',t0+8*q,.4,41,56)
# small feet
for k in range(6):n('piz',32.88+k*.115,.09,(72,77)[k%2]+(0,1,2)[k//2],54)
n('cla',33.80,.12,72,60);n('cla',33.95,.12,74,62);n('cla',34.10,.32,76,66);n('piz',34.62,.2,(48,58,64),74);n('fag',34.62,.24,48,84);n('fag',34.86,.12,47,70)
# tonight: everybody
q=.262
for a,cc in HA:
    if a<16:
        for k in range(1):oom(35.14+a*q,q,cc,84,bass=80)
        n('slow',35.14+a*q,4*q,cc[1],46);n('horn',35.14+a*q,4*q,cc[1][:2],44)
for i_,v,tr in(('cla',84,0),('vln',76,12),('flt',60,24),('xyl',44,24)):tune(i_,35.14,q,0,15,v,tr)
t=35.14+16*q;n('timp',t-.26,.1,48,70)
n('piz',t,.3,(41,53,60,65),96);n('vln',t,.85,(72,77,81),84);n('slow',t,.95,(57,60,65,69),72);n('cel',t,.95,(41,53),82);n('horn',t,.95,(60,65),66);n('tpt',t,.7,(65,69,72),60);n('timp',t,.6,41,96);n('glk',t,.9,(89,93),60);arp('harp',t,(53,57,60,65,69,72,77,81,84),.035,.9,62);n('bass',t,.9,41,88)
G=dict(piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35,vib=.9,xyl=.45,mar=.9,hps=2.4,box=1.15)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(22.93,23.10),(32.68,32.86)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,2.4,2.6,3.9,4.0,5.5,5.6,7.4,7.6,8.6,8.7,12.9,13.1,16.9,17.1,22.8,23,24.6,24.7,26.2,26.3,27.4,28.2,28.9,29.2,32.6,32.8,35,35.2,40.6],[1,1,1,1,.85,.85,1.1,1.0,1,1,.95,1,1.15,1.15,1.1,1.1,1,1,.8,.8,1,1,.95,.95,.62,.70,1.1,1.1,.95,1.05]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def tick(t,g):
    m=int(.06*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),1500,6000)*np.exp(-q*160)+.5*np.sin(2*np.pi*2300*q)*np.exp(-q*120),t,g,.3);add(np.sin(2*np.pi*430*q)*np.exp(-q*90),t,g*.7)
def click(t,g=.7):
    m=int(.09*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),900,6500)*np.exp(-q*140)+np.sin(2*np.pi*310*q)*np.exp(-q*70)*.7,t,g)
def dong(t,f,g=.42):
    m=int(1.6*sr);q=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*dc) for k,a,dc in((1,1,3.2),(2.76,.45,5.5),(5.4,.2,9),(.5,.25,3))),t,g*.5)
def water(t0,t1,g):   # a thin stream into wet compost: soft hiss + random little plinks
    m=int((t1-t0)*sr);q=np.arange(m)/sr;ev=np.minimum(1,np.minimum(q/.12,(t1-t0-q)/.18));add(bp(rng.normal(size=m),700,3800)*ev*(.8+.2*np.sin(q*23)),t0,g*.35,.15)
    for _ in range(int((t1-t0)*26)):
        u=rng.uniform(t0+.03,t1-.12);k=int(.07*sr);w=np.arange(k)/sr;f=rng.uniform(420,1500);add(np.sin(2*np.pi*(f*w+f*4*w*w))*np.exp(-w*70),u,g*rng.uniform(.25,.8),rng.uniform(-.2,.4))
def thud(t,g):
    m=int(.4*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(70*q+2.2*(1-np.exp(-q*30))))*np.exp(-q*16)+.35*bp(rng.normal(size=m),300,2500)*np.exp(-q*60),t,g)
def pop(t,f=880):
    m=int(.35*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.5*q))*np.exp(-q*14),t,.13)
def buzz(t,d=.40):
    m=int(d*sr);q=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*q))*.4+np.sin(2*np.pi*82*q)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(q/.02,(d-q)/.04)),t,.30)
def tock(t,g,f=1):   # a weighted chess piece on stone
    m=int(.12*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*620*f*q)*np.exp(-q*95)+.6*np.sin(2*np.pi*1480*f*q)*np.exp(-q*150)+.5*np.sin(2*np.pi*190*q)*np.exp(-q*60)+.35*bp(rng.normal(size=m),1200,7000)*np.exp(-q*220)),t,g,rng.uniform(-.2,.2))
def ring(t0,k,g):
    for j in range(k):
        m=int(.38*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*784*q)*(np.sin(2*np.pi*11*q)>0)+np.sin(2*np.pi*988*q)*(np.sin(2*np.pi*11*q)<=0))*np.minimum(1,np.minimum(q/.01,(.38-q)/.05)),t0+j*.5,g)
def snap(t,g=.6):   # a wall switch
    m=int(.05*sr);q=np.arange(m)/sr;x=bp(rng.normal(size=m),1200,8000)*np.exp(-q*260)+np.sin(2*np.pi*520*q)*np.exp(-q*170);add(x,t,g);add(x*.6+np.sin(2*np.pi*240*q)*np.exp(-q*110)*.5,t+.045,g*.8)
def jangle(t0,g):
    for k in range(16):
        m=int(.16*sr);q=np.arange(m)/sr;f=rng.uniform(2600,6800);add((np.sin(2*np.pi*f*q)+.6*np.sin(2*np.pi*f*1.47*q))*np.exp(-q*rng.uniform(28,60)),t0+.42*(k/16)**1.2+rng.uniform(0,.02),g*rng.uniform(.3,1)*(1 if k<13 else .5),rng.uniform(-.1,.5))

def boom(t,g,pan=0,cr=0):   # a firework behind the houses, heard through glass
    m=int(1.6*sr);q=np.arange(m)/sr;x=np.sin(2*np.pi*(46*q+3*(1-np.exp(-q*14))))*np.exp(-q*5)+.55*bp(rng.normal(size=m),60,420)*np.exp(-q*4.5);add(x,t,g,pan)
    for _ in range(cr):u=t+.12+rng.exponential(.28);m=int(.02*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),1500,6000)*np.exp(-w*260),u,g*rng.uniform(.15,.5),rng.uniform(-.7,.7))
def shimmer(t0,t1,g,k):
    for _ in range(k):
        u=rng.uniform(t0,t1);m=int(.25*sr);w=np.arange(m)/sr;f=rng.uniform(3800,8200);add(np.sin(2*np.pi*f*w)*np.exp(-w*rng.uniform(22,50)),u,g*rng.uniform(.2,1),rng.uniform(-.7,.7))
def swish(t0,d,g,pan=0):
    m=int(d*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,6500,1)*np.sin(np.pi*q)**2,t0,g,pan)
def toot(t,g,f=520):   # paper party horn
    m=int(.42*sr);q=np.arange(m)/sr;fr=f*(1+.10*np.minimum(1,q/.08)-.12*np.maximum(0,(q-.30)/.12));p=2*np.pi*np.cumsum(fr)/sr;x=np.sign(np.sin(p))*.5+np.sign(np.sin(p*1.012))*.4+.15*rng.normal(size=m);add(bp(x,450,3800)*np.minimum(1,np.minimum(q/.015,(.42-q)/.03))*(1+.25*np.sin(2*np.pi*27*q)),t,g)
def clink(t,g):
    m=int(.9*sr);q=np.arange(m)/sr
    for f,a,dc in((2350,1,7),(3920,.6,10),(6100,.35,16)):add(np.sin(2*np.pi*f*q)*np.exp(-q*dc)*a,t,g,.2);add(np.sin(2*np.pi*f*1.031*q)*np.exp(-q*dc)*a*.8,t+.012,g,-.1)
def strike(t,g):   # the clock at midnight
    m=int(1.5*sr);q=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*349*k*q)*np.exp(-q*dc) for k,a,dc in((1,1,2.6),(2.02,.6,3.6),(2.98,.5,5),(4.2,.3,7),(.5,.4,2.4))),t,g)
def sea(t0,t1,g,lo,hi,per=3.4,ph=0):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;x=rng.normal(size=(m,2));e=.30+.70*(.5-.5*np.cos(2*np.pi*(w/per+ph)))**2;f=np.minimum(1,np.minimum(w/.05,(t1-t0-w)/.02));i=int(t0*sr);y=np.stack([bp(x[:,c]*.8+x[:,0]*.5,lo,hi) for c in(0,1)],1)*(e*f*g)[:,None];fx[i:i+m]+=y[:max(0,N-i)]
def gull(t,g,pan=0,k=3,rad=False):
    for j in range(k):
        d=.26-.03*j;m=int(d*sr);w=np.arange(m)/sr;fr=1250+650*np.sin(np.pi*np.minimum(1,w/d*1.25))-380*w/d;p=2*np.pi*np.cumsum(fr)/sr;x=(np.sin(p)+.55*np.sin(2*p)+.35*np.sin(3*p))*np.sin(np.pi*w/d)**.7*(1+.3*np.sin(2*np.pi*55*w));add(bp(x,900,3600) if rad else x,t+j*.27,g*(1-.18*j),pan)
def bell(t,g,k=2):   # bicycle bell
    for j in range(k):
        for z in range(5):
            m=int(.5*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*w)*np.exp(-w*dc) for f,a,dc in((2380,1,7),(3810,.5,10),(5960,.3,14))),t+j*.26+z*.028,g*(.5+.12*z),.2)
def whirr(t0,t1,g):   # flywheel + chain
    m=int((t1-t0)*sr);w=np.arange(m)/sr;f=np.minimum(1,np.minimum(w/.08,(t1-t0-w)/.08));add(bp(rng.normal(size=m),300,2200)*(.6+.4*np.sin(2*np.pi*4.3*w))*f,t0,g)
    for u in np.arange(t0,t1,1/22):mm=int(.02*sr);z=np.arange(mm)/sr;add(bp(rng.normal(size=mm),2000,7000)*np.exp(-z*300),u,g*2.2,rng.uniform(-.2,.2))

def chirp(t,g,f=3136,d=.075,pan=0):   # a smoke alarm that wants a battery
    m=int(d*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*2*f*q)+.18*np.sin(2*np.pi*3*f*q))*np.minimum(1,np.minimum(q/.004,(d-q)/.010)),t,g,pan)
def beep(t,g,f,d=.16):   # Kevin sings: softer, rounder
    m=int(d*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)+.22*np.sin(4*np.pi*f*q))*np.minimum(1,np.minimum(q/.006,(d-q)/.05)),t,g)
def cri(t,g,k=3,pan=0):   # the real cricket
    for j in range(k):
        for z in range(4):m=int(.022*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(4550-z*40)*q)*np.sin(np.pi*q/.022)**2,t+j*.17+z*.030,g*(.6+.15*z),pan)
def rollr(t0,d,g,pan=0):   # a wet roller on a wall: sticky hiss with a tacky crackle, up and down
    m=int(d*sr);w=np.arange(m)/sr;x=bp(rng.normal(size=m),500,3600)*(.55+.45*np.sin(np.pi*w/d))+.5*bp(rng.normal(size=m)*(rng.random(m)<.02)*6,900,5000);add(x*np.minimum(1,np.minimum(w/.03,(d-w)/.03)),t0,g,pan)
def clank(t,g,f=1):
    m=int(.8*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*k*f*w)*np.exp(-w*dc) for k,a,dc in((640,1,9),(1510,.7,12),(2780,.5,16),(4100,.25,22))),t,g,rng.uniform(-.3,.3))

def tk(t,g,f=1):   # the big wall clock
    m=int(.05*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*1150*f*w)*np.exp(-w*170)+.6*np.sin(2*np.pi*430*f*w)*np.exp(-w*90)+.4*bp(rng.normal(size=m),2000,7000)*np.exp(-w*260)),t,g,.12)
def fizz(t0,t1,g):   # sparklers: hiss full of tiny cracks
    m=int((t1-t0)*sr);w=np.arange(m)/sr;f=np.minimum(1,np.minimum(w/.10,(t1-t0-w)/.10));x=bp(rng.normal(size=m),3200,11000)*(.5+.25*np.abs(bp(rng.normal(size=m),4,30,1))*8).clip(0,1.6);c=np.zeros(m);k=rng.random(m)<.0016;c[k]=rng.normal(size=k.sum())*5;add((x*.55+bp(c,1800,9000)*2.2)*f,t0,g)
def snore(t,g,f=74):
    for d,fr,a in((.42,f*1.15,.8),(.50,f*.8,1)):
        m=int(d*sr);w=np.arange(m)/sr;p=(w*fr)%1;x=np.exp(-p*7)*(1+.5*rng.normal(size=m));add(bp(x-x.mean(),90,1300)*np.sin(np.pi*w/d)**1.2,t,g*a,.25);t+=d+.06
def yay(t,g):   # two children, far from words: just a bright squeal of voices made of vowels
    for f0_,pan in((520,-.35),(610,.35),(560,.0)):
        d=1.0;m=int(d*sr);w=np.arange(m)/sr;fr=f0_*(1+.25*np.sin(np.pi*w/d))*(1+.02*np.sin(2*np.pi*6*w));p=2*np.pi*np.cumsum(fr)/sr;x=sum(np.sin(k*p)/k for k in range(1,9));x=bp(x,700,1300)+.8*bp(x,1900,3000)+.08*rng.normal(size=m);add(x*np.minimum(1,np.minimum(w/.05,(d-w)/.35)),t+rng.uniform(0,.05),g,pan)
for t_ in ts:tk(t_,.10,rng.uniform(.9,1.15))
strike(2.05,.10);strike(2.42,.05)
for k in range(6):thud(2.66+k*.22,.05)
toot(4.02,.08);toot(4.55,.07,610);toot(5.05,.06,470);boom(3.99,.10)
for k in range(10):thud(4.05+k*.155,.07)
snore(6.05,.05,150);snore(6.95,.035,170)
for k in range(4):thud(7.66+.07*k,.22)
snore(7.98,.13)
for k in range(6):
    t_=8.70+.46*k;boom(t_+.02,.16,-.4,4);tock(t_+.15,.20,.8);snore(t_+.02,.05) if k in(1,3,5) else None
tock(11.50,.16)
for t_ in np.arange(13.1,16.9,.5):tk(t_,.075 if int(round((t_-13.1)*2))%2 else .095)
boom(13.15,.06,-.5,2);swish(14.62,.20,.05);swish(16.10,.18,.05,.3);swish(16.55,.16,.035,.3)
pop(18.95,740);pop(21.05,880);pop(21.16,1175)
def ping(t,g=1):dong(t,1318,.20*g);dong(t+.13,1046,.16*g)
for t_ in(23.03,23.66):buzz(t_,.42);ping(t_,1.0 if t_<23.2 else .7);buzz(t_+.02,.42)
for k in range(4):thud(24.68+.05*k,.16)
swish(24.62,.16,.12)
fizz(26.28,28.0,.10);fizz(27.45,32.8,.085);fizz(27.6,28.9,.22);fizz(32.7,35.12,.10);boom(28.62,.18,.3,8);boom(30.7,.12,-.4,7);boom(32.0,.11,.4,6)
for k in range(6):tock(32.90+k*.12,.05,1.4)
bell(35.2,.0)
wind=bp(rng.normal(size=N),120,420)*.02;env=np.interp(np.arange(N)/sr,[0,12.9,13.1,16.9,17.0,26.2,26.3,35.1,35.2,41],[0,0,1.0,1.0,0,0,.7,.7,0,0]);fx+=(wind*env)[:,None]
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.176,'4':.178,'8':.186,'7':.182,'9':.182,'10':.182}.get(k,.174));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.64*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,2.4),(4,5.5),(5.6,7.4),(8.7,11.4),(13,16.9),(17,22.9),(24.7,26.2),(28.3,29.1),(29.2,32.6),(35.2,39.5))})

M_=mu*.64*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
