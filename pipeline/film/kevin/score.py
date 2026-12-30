import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=40.4;N=int(END*sr);rng=np.random.default_rng(3);B=.625
sy=tinysoundfont.Synth(samplerate=sr);fid=sy.sfload(os.path.expanduser('~/tts/gu.sf2'))
IN=dict(piz=45,cla=71,fag=70,glk=9,flt=73,obo=68,pno=0,vln=48,slow=49,cel=42,cho=52,harp=46,horn=60,trem=44,bell=14,cele=8,bass=43,vib=11,xyl=13,mar=12,tpt=56)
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

# KEVIN THE CRICKET in G. Pizzicato mischief; Kevin's own note is a G7 (a real smoke alarm: ~3.1 kHz), so in the end he can sing along
def mel(i,t0,q,P,v,tr=0):
    for b,p,l in P:n(i,t0+b*q,l*q*.95,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
def oom(t,q,ch,v=76,bass=0):   # two beats: bass, chord, bass, chord on the half beats
    b,c=ch;n('piz',t,.3,b,v+6);n('piz',t+q/2,.16,c,v-14);n('piz',t+q,.3,b+(-5 if b>45 else 7),v);n('piz',t+1.5*q,.16,c,v-14)
    if bass:n('bass',t,.25,b,bass);n('bass',t+q,.25,b+(-5 if b>45 else 7),bass-6)
G_=(43,(59,62,67));C_=(48,(60,64,67));D_=(50,(60,66,69));Em=(40,(59,64,67));Am=(45,(60,64,69));Bm=(47,(59,62,66));E7=(40,(62,68,71))
T1=((0,74,.5),(.5,79,.5),(1,83,.5),(1.5,81,.25),(1.75,79,.25),(2,81,.5),(2.5,78,.5),(3,79,.9));T2=((4,76,.5),(4.5,79,.5),(5,84,.5),(5.5,83,.25),(5.75,81,.25),(6,79,.5),(6.5,76,.5),(7,74,.9))
q=.45
for i,cc in enumerate((G_,D_,C_,D_)):oom(i*2*q,q,cc,74)
mel('cla',0,q,T1+T2[:4],70);mel('fag',0,q,((0,55,.5),(1,59,.5),(2,57,.5),(3,55,.8),(4,52,.5),(5,48,.5)),66)
for k in range(24):n('mar',1.85+k*.108,.12,(55,59,62,67,71,74,79,83)[k%8]+12*(k//8) if k<24 else 0,46+k*1.6)      # up the ladder, rung by rung
n('trem',3.6,.9,(62,66,69,72),44);n('timp',4.0,.1,50,40);[n('timp',4.05+k*.055,.06,50,42+5*k) for k in range(8)]
# Kevin: hold your breath, then a bassoon shrugs
n('slow',4.75,1.4,(55,62),30);n('fag',5.95,.14,50,88);n('fag',6.10,.24,43,96);n('piz',6.10,.3,(43,55),84)
# the months: the same tune, one more instrument each time
q=.365
for i,cc in enumerate((G_,D_,C_,D_)):oom(6.40+i*2*q,q,cc,72+4*i,0 if i<2 else 70)
mel('cla',6.40,q,T1,74);mel('mar',7.35,q,((0,79,.4),(.5,83,.4),(1,86,.4),(1.5,83,.4)),66);mel('cla',6.40,q,T2,76);mel('flt',6.40,q,T2,64,12);mel('glk',8.40,q,((0,91,.4),(.5,95,.4)),52);[n('mar',8.98+k*.04,.08,p,60+3*k) for k,p in enumerate((67,71,74,79,83,86,91))]
# 3 am
n('cel',9.35,2.6,40,46);n('slow',9.35,2.55,(59,64,67),30)
for k,p in enumerate((76,83,79,83,76,83,78,81)):n('cele',9.45+k*.31,.6,p,48)
mel('fag',9.5,.62,((0,52,.8),(1,55,.8),(2,54,.8),(3,47,.8)),48)
# the shop: lift music
q=.41
for i,(b,cc) in enumerate(((43,(59,62,66,69)),(45,(60,64,67,72)))):
    t=12.0+i*q*1.25;n('bass',t,.3,b,70);n('vib',t,.5,cc,56);n('vib',t+.3,.2,cc,44)
mel('flt',12.0,q,((0,78,.6),(.75,79,.4),(1.25,83,.9)),58);n('fag',13.05,.45,43,96);n('piz',13.05,.4,(43,55,58),80)
# the one who wakes us up
for k,(t,b,cc) in enumerate(((13.75,40,(59,64,67)),(14.75,48,(60,64,67)),(15.75,45,(60,64,69)),(16.75,47,(59,63,66)))):
    n('cel',t,1.05,b,50+3*k);n('slow',t,1.05,cc,34+4*k);[n('pno',t+z*.25,.5,(cc+(cc[0]+12,))[z],42+2*k) for z in range(4)]
n('pno',17.75,1.1,(52,59),44);n('slow',17.75,1.15,(59,64,67),32)
mel('pno',13.75,.5,((0,83,1),(1,79,1),(2,76,1),(3,79,1),(4,81,1.2),(5.4,76,.6),(6,78,1.6)),54)
# 3 am again, but now I text
for t,b,cc in((19.78,48,(60,64,67,72)),(20.62,43,(59,62,67,71)),(21.46,45,(60,64,69,72)),(22.30,50,(57,62,66,72))):
    n('cel',t,.86,b,48);n('slow',t,.86,cc[1:],36);arp('harp',t,cc+(cc[1]+12,cc[2]+12),.14,.8,50)
mel('cla',19.85,.42,((0,79,1),(1,83,1),(2,81,1),(3,79,1),(4,84,1),(5,83,1),(6,81,1.6)),62)
[n('timp',22.72+k*.05,.06,50,34+6*k) for k in range(8)]
# the shop, with a battery
q=.4875
for i,cc in enumerate((G_,C_)):oom(23.15+i*2*q,q,cc,86,84);n('slow',23.15+i*2*q,2*q,cc[1],56);arp('harp',23.15+i*2*q,cc[1]+(cc[1][0]+12,),q/2,.5,60)
mel('vln',23.15,q,T1[:7],84);mel('cla',23.15,q,T1[:7],76);n('glk',23.15,1,91,60);n('timp',23.15,.4,43,74)
# quiet: birds, one long chord
n('slow',25.10,1.3,(55,62,67,71),44);n('harp',25.15,1,43,56);arp('harp',25.15,(59,62,67,71,74,79),.09,1.2,46);n('cel',25.1,1.3,43,46)
for i,(t,cc) in enumerate(((26.42,Em),(26.95,C_),(27.48,Am),(28.02,D_))):n('cel',t,.53,cc[0]+12 if cc[0]<43 else cc[0],56+6*i);n('slow',t,.53,cc[1],44+9*i);n('vln',t,.53,[x+12 for x in cc[1]],36+12*i);[n('piz',t+z*.1325,.1,cc[1][z%3]+12,56+7*i) for z in range(4)];n('horn',t,.53,cc[1][:2],36+10*i)
[n('timp',28.02+k*.059,.06,50,46+7*k) for k in range(9)]
# the split: twelve months, everybody
q=3.40/6
for i,cc in enumerate((G_,C_,D_)):
    t=28.55+i*2*q;oom(t,q,cc,100,96);n('timp',t,.4,(43,48,50)[i],96);n('timp',t+q,.4,(50,43,43)[i],84);n('slow',t,2*q,cc[1],76);n('horn',t,2*q,cc[1],78);n('cho',t,2*q,[x+12 for x in cc[1]],62);n('bass',t,2*q,cc[0],96)
    for z in range(8):n('xyl',t+z*q/4,.1,cc[1][(0,1,2,1)[z%4]]+24,58)
P3=((0,79,.5),(.5,83,.5),(1,86,.5),(1.5,84,.25),(1.75,83,.25),(2,84,.5),(2.5,88,.5),(3,84,.5),(3.5,83,.5),(4,81,.5),(4.5,83,.5),(5,84,.5),(5.5,86,.45))
for i,v,tr in(('vln',106,0),('vln',92,-12),('tpt',66,-12),('flt',72,12)):mel(i,28.55,q,P3,v,tr)
# Friday: tidy again; then somebody tiptoes
n('glk',31.97,1,91,54);n('bass',31.97,.4,43,90);n('timp',31.97,.5,43,86);n('slow',31.97,1.5,(59,62,67),50)
q=.41
for i,cc in enumerate((G_,C_)):oom(31.97+i*2*q,q,cc,72)
mel('cla',31.97,q,T1,70);n('piz',33.62,.3,(43,55,59,62),70)
for k,p in enumerate((55,None,58,None,59,None,62,None,61,62,64,66)):
    if p:n('piz',34.12+k*.17,.12,p,62+k);n('fag',34.12+k*.17,.10,p-12,58)
n('trem',35.45,.8,(66,69,72),34)
# home
q=.44
for i,cc in enumerate((G_,C_,D_)):
    t=36.30+i*2*q;oom(t,q,cc,84,76);n('slow',t,2*q,[x+(12 if x<62 else 0) for x in cc[1]],54);n('cel',t,2*q,cc[0],64);arp('harp',t,cc[1]+(cc[1][0]+12,),q/2,.6,56)
mel('vln',36.30,q,T1+((4,84,.5),(4.5,83,.5),(5,81,.5),(5.5,78,.5)),74);mel('cla',36.30,q,T1+((4,76,1),(5,72,.9)),64,-0)
t=36.30+6*q;n('bass',t,.95,43,86);n('cel',t,.95,(43,55),80);n('slow',t,.95,(59,62,67),70);n('vln',t,.95,(79,83,91),84);n('horn',t,.95,(62,67),64);n('glk',t,1,(91,95),62);n('timp',t,.6,43,88);arp('harp',t,(55,59,62,67,71,74,79,83,86),.035,.9,64);n('piz',t+.62,.3,(43,55),84)
G=dict(piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35,vib=.9,xyl=.45,mar=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(4.42,4.74),(13.0,13.04),(18.92,19.76),(33.95,34.10)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4.4,4.7,6.3,9.2,9.4,11.9,12.0,13.6,13.8,18.9,19.8,23.1,23.2,25,25.2,26.4,28.5,28.6,31.9,32.1,36.2,36.4,40.4],[.92,1.05,1.1,.95,.62,.95,.95,.72,.72,.98,.98,1.12,1.10,.85,.85,1.2,1.1,1.05,1.05,1.05,1.05,1.05,.85,.95]);mu*=au[:,None]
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
for t_,g_ in((.10,.17),(4.60,.22),(6.45,.10),(13.0,.0),(14.3,.10),(18.15,.17),(19.0,.20)):
    if g_:chirp(t_,g_)
for i in range(6):chirp(28.60+.5*i,.055,3136*.98,.06,-.4)
MI=lambda p:440*2**((p-69)/12)
for i,p in enumerate((91,91,95,95,98,96,95,96,98,95,93,91)):beep(28.55+(i+.27)*3.4/12,.070,MI(p),.15)
for j in(0,1,2):beep(39.72+j*.0+0,.0,MI(91))
cri(35.55,.085,3);cri(37.0+.0,.0,1);cri(40.02,.10,2,.2)
for t_ in(6.42,7.36,8.42):thud(t_+.10,.34);tick(t_+.10,.12)
swish(1.9,2.4,.035)
for k_ in range(24):tick(1.85+k_*.108,.035)
for k_ in range(6):tick(9.4+k_*.43,.09)
click(12.03,.3);tock(12.45,.2)
pop(19.86,740);pop(21.90,880);pop(22.01,1175);buzz(23.17,.42);dong(23.18,1318,.20);dong(23.31,1046,.16);buzz(26.45,.42);dong(26.46,1318,.20);dong(26.59,1046,.16)
click(25.16,.8);tick(25.28,.2)
for i in range(12):tock(28.55+(i+.24)*3.4/12,.16,1.3)
for j in range(9):   # birds in the quiet hallway
    m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(3600*w+(9000 if j%2 else -6000)*w*w))*np.sin(np.pi*w/.07)**2,25.25+j*.10+(j>4)*.12,.020,.4)
for t_ in(34.75,34.92,35.09,35.26):tick(t_,.05)
for k_ in range(9):swish(35.95+k_*.21,.07,.028,.1)      # munch
wind=bp(rng.normal(size=N),120,420)*.02;env=np.interp(np.arange(N)/sr,[0,9.2,9.4,11.9,12,13.5,13.7,19.7,19.8,23.1,23.2,40],[0,0,1,1,0,0,1.3,1.6,.8,.8,0,0]);fx+=(wind*env)[:,None]
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'2':.180,'3':.172,'4':.172,'5':.180}.get(k,.168));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,4.4),(4.7,6.3),(6.4,9.2),(9.4,11.9),(12,13.4),(13.7,18.9),(19.05,19.7),(19.8,23.1),(23.2,25),(25.1,26.4),(26.4,28.5),(28.6,31.9),(32,36.2),(36.3,39.9))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
