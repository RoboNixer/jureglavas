import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=42.4;N=int(END*sr);rng=np.random.default_rng(3);B=.625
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

# FROG GREEN in F. A pompous little museum promenade (harpsichord); the baby's tune is Brahms' lullaby (1868), first on a music box, then for everybody
def mel(i,t0,q,P,v,tr=0):
    for b,p,l in P:n(i,t0+b*q,l*q*.95,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
F_=(41,(57,60,65));Bb=(46,(58,62,65));C_=(48,(58,60,64));Dm=(38,(57,62,65));Gm=(43,(58,62,67));A7=(45,(55,61,64));C1=(36,(55,60,64))
def oom(t,q,ch,v=74,i='piz',bass=0):      # 4 beats: bass chord bass chord
    b,c=ch
    for k in range(2):n(i,t+2*k*q,.3,b+(7 if k and b<44 else -5 if k else 0),v+6);n(i,t+(2*k+1)*q,.2,c,v-14);bass and n('bass',t+2*k*q,.3,b+(7 if k and b<44 else -5 if k else 0),bass)
def waltz(t,q,ch,v=72,i='piz',bass=0):
    b,c=ch;n(i,t,.3,b,v+8);n(i,t+q,.2,c,v-12);n(i,t+2*q,.2,c,v-15);bass and n('bass',t,.4,b,bass)
PR=((0,77,.75),(.75,76,.25),(1,77,.5),(1.5,81,.5),(2,79,.75),(2.75,77,.25),(3,79,.5),(3.5,82,.5),(4,81,.75),(4.75,79,.25),(5,77,.5),(5.5,81,.5),(6,79,.5),(6.5,76,.5),(7,77,.9))
# hook: the promenade, very dignified
q=.455
for k,cc in enumerate((F_,C_)):oom(.0+4*k*q,q,cc,76);n('hps',4*k*q,.4,[cc[0]+12]+list(cc[1]),64);n('hps',(4*k+2)*q,.4,cc[1],56)
mel('hps',0,q,PR,88);mel('fag',0,q,((0,53,.8),(1,57,.8),(2,55,.8),(3,52,.8),(4,53,.8),(5,57,.8),(6,48,.8),(7,53,.8)),72);mel('obo',0,q,PR,58)
# lights on: ta-daa
for k in range(8):n('timp',3.68+k*.052,.06,48,40+6*k)
for i_,p,v in(('tpt',(65,69,72),84),('horn',(53,60,65),78),('slow',(57,60,65,69),64)):n(i_,4.10,.16,p,v);n(i_,4.30,.16,p,v);n(i_,4.50,1.5,[x+(5 if x in(69,) else 0) for x in p],v)
n('timp',4.10,.3,41,96);n('timp',4.50,.8,41,104);n('bass',4.5,1.2,41,86);arp('harp',4.5,(53,57,60,65,69,72,77,81),.05,1.0,60);n('hps',5.55,.2,(65,69,72),80);n('hps',5.80,.35,(53,65),84)
# the months: a minuet that gets one more player each time
q=.40;W=[F_,Dm,Gm,C_,F_,Bb,C_]
t=6.44
MN=((0,72,1),(1,77,.5),(1.5,79,.5),(2,81,.5),(2.5,77,.5),(3,74,1),(4,77,1),(5,77,1),(6,70,1),(7,74,.5),(7.5,77,.5),(8,79,.5),(8.5,74,.5),(9,72,1),(10,76,1),(11,76,1),(12,81,1),(13,84,.5),(13.5,82,.5),(14,81,.5),(14.5,79,.5),(15,82,1),(16,86,.5),(16.5,84,.5),(17,82,.5),(17.5,81,.5),(18,79,.5),(18.5,81,.5),(19,82,.5),(19.5,79,.5),(20,76,.5),(20.5,79,.5))
for k,cc in enumerate(W):waltz(t+3*k*q,q,cc,66+2*k,bass=0 if k<3 else 58+2*k);n('hps',t+3*k*q,1.0,cc[1],50+2*k)
mel('hps',t,q,MN,74);mel('flt',t+6*q,q,[(b-6,p,l) for b,p,l in MN if b>=6],56,12);mel('vln',t+12*q,q,[(b-12,p,l) for b,p,l in MN if b>=12],66);n('timp',7.02,.3,41,88);n('horn',t+12*q,3*q,(53,60),52);n('horn',t+15*q,3*q,(58,62),54);n('horn',t+18*q,2.5*q,(55,60),56);n('tpt',14.05,.12,(72,76),60);n('piz',14.95,.3,(41,53,57),86);n('fag',14.95,.25,41,90)
# night: the music box
LU=((0,69,.5),(.5,69,.5),(1,72,1.9),(3,69,.5),(3.5,69,.5),(4,72,1.9),(6,69,.5),(6.5,72,.5),(7,77,1),(8,76,1),(9,74,.95),(10,74,1),(11,72,1.3))
q=.485;mel('box',15.45,q,LU[:4],50);mel('box',15.45,q,LU[4:6],46);n('slow',15.4,3.4,(53,60,65),26);n('cel',15.4,3.3,41,30)
mel('box',18.98,.52,((0,69,.5),(.5,72,.5),(1,77,1),(2,76,1.6)),40);n('slow',19.0,2.2,(50,57,62),24)
# bedtime: she texts
for k,(t,b,cc) in enumerate(((21.34,46,(62,65,70,74)),(22.76,41,(60,65,69,72)),(24.18,43,(58,62,67,70)),(25.60,48,(60,64,67,70)))):
    n('cel',t,1.42,b,46+2*k);n('slow',t,1.42,cc[1:],32+3*k);arp('harp',t,cc+cc[::-1],.177,.8,44+2*k)
mel('cla',21.42,.355,((0,74,1.5),(1.5,77,.5),(2,82,1.8),(4,81,1.5),(5.5,79,.5),(6,77,1.8),(8,79,1.5),(9.5,81,.5),(10,82,1.8),(12,79,1),(13,81,1),(14,82,1)),58);[n('timp',26.55+k*.062,.06,48,32+6*k) for k in range(8)]
# Saturday: paint! the lullaby as a big fast waltz, one step higher for every wall
def lull(t,q,tr,v,ins,L):mel(ins,t,q,[(b,p,l) for b,p,l in LU if b<L],v,tr)
n('piz',27.08,.3,(41,53,60),80);n('glk',27.1,.5,(84,89),50);mel('piz',27.45,.25,((0,60,.5),(1,65,.5),(2,69,.5),(3,72,.5)),70)
q=.2714
for w,(t0,m,tr,V_) in enumerate(((28.45,2.34,0,76),(30.35,1.66,2,86),(31.70,.8,4,94))):
    for k,cc in enumerate((F_,Dm if w else F_,C_)[:int(np.ceil(m))]):
        c2=(cc[0]+tr,[x+tr for x in cc[1]]);waltz(t0+3*k*q,q,c2,V_+8,bass=V_+4);n('slow',t0+3*k*q,3*q,c2[1],V_-26);n('horn',t0+3*k*q,3*q,c2[1],V_-22);n('timp',t0+3*k*q,.3,c2[0],V_);[n('hps',t0+(3*k+z/2)*q,.12,c2[1][(0,1,2,1,2,1)[z]]+12,V_-14) for z in range(6)]
    L=3*m
    lull(t0,q,tr+12*(w>0)*0,V_+14,'vln',L);lull(t0,q,tr+12,V_-8,'flt',L);lull(t0,q,tr-12,V_-4,'cla',L)
    if w:lull(t0,q,tr,V_-22,'tpt',L)
# the fourth wall: up, up, up
for k in range(18):n('timp',32.36+k*.054,.06,48,44+3.6*k)
for k in range(22):n('mar',32.36+k*.045,.08,(60,64,67,70,72,76)[k%6]+12*(k//6)-6*(k//18),50+2.2*k);n('trem',32.36+k*.045,.05,60+k,50+2*k)
n('slow',32.36,1.05,(58,60,64,67),70);n('horn',32.36,1.05,(58,64,67),72);n('tpt',32.85,.5,(70,76),64);n('cel',32.36,1.05,36,86)
# green night: the same lullaby, warm and wide
q=.45
for k,(b,cc) in enumerate(((41,(57,60,65)),(41,(57,60,65)))):n('cel',33.64+3*k*q,1.33,b,56);n('slow',33.64+3*k*q,1.33,cc,50);arp('harp',33.64+3*k*q,cc+(cc[1]+12,cc[2]+12,cc[1]+12),q/2,.8,46)
mel('vln',33.62-.25,q,((.5,69,.5),(1,72,1.9),(3,69,.5),(3.5,69,.5),(4,72,1.9),(6,72,.5)),58);mel('box',33.62-.25,q,((.5,69,.5),(1,72,1.9),(3,69,.5),(3.5,69,.5),(4,72,1.9)),46,12)
n('hps',36.62,.25,(53,57,60),80);n('fag',36.62,.2,41,92);n('hps',37.0,.2,(57,60,65),66);n('fag',37.45,.2,48,84);n('hps',37.45,.2,(58,60,64),72);n('fag',37.78,.3,41,96);n('hps',37.78,.3,(53,57,60,65),82)
# home: the promenade with everybody
q=.41
for k,cc in enumerate((F_,C_)):oom(38.12+4*k*q,q,cc,82,bass=78);n('slow',38.12+4*k*q,4*q,cc[1],52);n('hps',38.12+4*k*q,.4,cc[1],60);n('horn',38.12+4*k*q,4*q,cc[1][:2],48)
mel('vln',38.12,q,PR,82);mel('hps',38.12,q,PR,74);mel('flt',38.12,q,PR,58,12);mel('cla',38.12,q,((0,65,1.9),(2,64,1.9),(4,65,1.9),(6,64,.9),(7,65,.9)),58)
t=38.12+8*q;n('bass',t,.8,41,88);n('cel',t,.9,(41,53),80);n('slow',t,.9,(57,60,65,69),72);n('vln',t,.9,(77,81,84),86);n('horn',t,.9,(60,65),66);n('tpt',t,.8,(65,69,72),62);n('timp',t,.6,41,92);n('glk',t,.8,(89,93),58);arp('harp',t,(53,57,60,65,69,72,77,81,84),.035,.9,64);n('hps',t,.7,(53,60,65,69),84);n('piz',t+.46,.3,(41,53),86)
G=dict(piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35,vib=.9,xyl=.45,mar=.9,hps=2.4,box=1.15)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(33.30,33.60),(36.40,36.60)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3.6,3.7,6.4,6.5,15.2,15.4,21.2,21.4,27,27.1,28.4,28.6,33.4,33.6,36.4,36.6,38,38.2,42.4],[.85,.85,1.0,1.0,.80,.85,1.2,1.2,1.1,1.1,.85,.85,.70,.98,1.15,1.15,.95,.95,.95,1.05]);mu*=au[:,None]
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
snap(4.06,.7);thud(7.02,.5);tock(7.02,.25);tick(7.14,.10);tick(7.24,.06)
clank(11.44,.09);clank(11.50,.08,.93);thud(11.45,.25)
thud(13.88,.30);swish(13.80,.10,.06);clink(14.10,.05);clink(14.24,.05)
for t_ in(12.72,13.12,13.52):thud(t_,.16);tick(t_,.05)
pop(21.42,740);pop(25.75,880);pop(25.86,1175)
def ping(t,g=1):dong(t,1318,.20*g);dong(t+.13,1046,.16*g)
buzz(27.20,.42);ping(27.21);ping(30.24,.9);ping(31.70,.8);ping(32.36,.8)
for t0,d_,k_ in((28.45,1.90,6),(30.35,1.35,6),(31.70,.65,3),(32.45,1.02,3)):
    for z in range(k_):rollr(t0+z*d_/k_,d_/k_*.98,.075,(-.2,.2)[z%2])
swish(33.35,.35,.05)
wind=bp(rng.normal(size=N),120,420)*.02;env=np.interp(np.arange(N)/sr,[0,15.2,15.4,27,27.1,33.5,33.7,36.5,36.6,42],[0,0,.9,.9,0,0,.5,.5,0,0]);fx+=(wind*env)[:,None]
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'3':.176,'5':.195,'6':.176,'7':.180}.get(k,.172));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.64*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3.6),(3.7,6.3),(6.5,15.2),(15.4,18.9),(19,21.2),(21.4,27),(27.1,28.4),(28.5,33.5),(33.6,36.4),(36.6,38),(38.1,41.4))})

M_=mu*.64*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
