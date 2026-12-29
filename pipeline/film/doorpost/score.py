import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=37.4;N=int(END*sr);rng=np.random.default_rng(3);B=.625
sy=tinysoundfont.Synth(samplerate=sr);fid=sy.sfload(os.path.expanduser('~/tts/gu.sf2'))
IN=dict(piz=45,cla=71,fag=70,glk=9,flt=73,obo=68,pno=0,vln=48,slow=49,cel=42,cho=52,harp=46,horn=60,trem=44,bell=14,cele=8,bass=43)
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
# THE DOOR POST in F. A music box counts one, two, three... a harp runs up the bare wood... twelve
STOP=12.18
n('cel',0,2.0,41,40);n('slow',0,2.0,(60,65,69),26)
for t,p in((.10,77),(.50,81),(.90,84),(1.35,81),(1.70,79)):n('cele',t,1.2,p,64);n('glk',t,.8,p,30)
for k,p in enumerate((53,57,60,65,67,69,72,77,79,81,84,89)):n('harp',2.0+k*.135,1.2,p,52+3*k)
n('slow',2.0,1.7,(58,62,65,70),30);n('cel',2.0,1.7,46,44);n('glk',3.72,1.6,89,60);n('cele',3.72,1.6,(89,93),60);n('piz',3.72,.4,(41,53),76)
n('slow',3.72,2.6,(57,60,65,69),32);n('cel',3.72,1.3,41,44);n('cel',5.02,1.3,38,44)
for t,p,d in((4.35,77,.4),(4.75,76,.4),(5.15,74,.6),(5.75,72,.6)):n('cla',t,d,p,54)
# B every weekend she ran past: pizzicato trots, one bar per age, each year a step higher
BT=.494
for i in range(12):
    t=6.35+i*BT if i<3 else 8.15+(i-4)*BT if i>3 else None
    if t is None:continue
    b,c=((41,(57,60,65)),(43,(58,62,67)),(45,(60,65,69)),(41,(57,60,65)),(41,(60,65,69)),(43,(58,62,67)),(45,(60,64,67)),(46,(62,65,70)),(48,(60,64,67)),(50,(62,65,69)),(46,(62,65,70)),(48,(64,67,70)))[i];v=0 if i<3 else (i-3)*3
    n('piz',t,.2,(b,b+12),78+v);n('piz',t+BT/2,.15,c,56+v);n('slow',t,BT,c,26+v)
    if i>3:
        for k,p in enumerate((c[0]+12,c[1]+12,c[2]+12,c[1]+12)):n('flt',t+k*BT/4,.10,p,62+v);n('cla',t+k*BT/4,.10,p,52+v)
        n('timp',t,.2,41 if i%2 else 48,34+4*(i-3))
    if i>7:n('vln',t,BT,c,34+9*(i-7));n('horn',t,BT,c[:2],36+8*(i-7))
for t,p,d in((6.42,81,.24),(6.67,84,.24),(6.92,81,.24),(7.16,79,.5)):n('fag',t,d,p-24,80);n('flt',t,d,p,50)
# C bare wood: nearly nothing. One piano remembers three notes of the music box, one by one, slower
for t,p,v in((12.75,69,42),(13.62,72,38),(14.55,65,34)):n('pno',t,2.4,p,v)
n('slow',12.6,2.9,(53,60),16);n('cel',13.4,2.3,41,22)
# D New Year: it starts to move again
for t,b,c in((15.75,46,(62,65,70,74)),(17.35,48,(60,64,67,72)),(18.95,50,(62,65,69,74)),(20.2,48,(60,64,70,76))):
    d=1.6 if t<18 else 1.25;n('cel',t,d,b,52);n('slow',t,d,c[1:],38);arp('harp',t,(c[0],c[1],c[2],c[3],c[2]+12,c[3]),d/6,.9,52)
for t,p,d in((15.85,77,.4),(16.3,79,.4),(16.75,81,.6),(17.45,84,.4),(17.9,81,.4),(18.35,79,.55),(19.05,77,.45),(19.55,81,.8)):n('pno',t,d*1.5,p,56);n('cele',t,.8,p+12,30)
[n('timp',20.95+k*.06,.06,48,40+6*k) for k in range(8)]
# E january: a small march, standing to attention
for k in range(4):
    t=21.45+k*.45;b=(41,48,41,48)[k];n('piz',t,.2,(b,b+12),92);n('piz',t+.225,.15,(65,69,72),66);n('timp',t,.2,41 if k%2==0 else 48,58);n('bass',t,.22,b,70);n('slow',t,.45,(65,69,72),44)
for t,p in((21.45,72),(21.675,72),(21.9,77),(22.35,81),(22.8,79)):n('flt',t,.2,p+12,60);n('cla',t,.2,p,76)
# F ten months, ten steps up the scale, everyone joins
T0=23.25;Q=1.8/10;SCL=(65,67,69,70,72,74,76,77,79,81);HB=((41,(65,69,72)),(41,(65,69,72)),(46,(65,70,74)),(46,(65,70,74)),(43,(67,70,74)),(43,(67,70,74)),(48,(67,72,76)),(48,(67,72,76)),(48,(70,72,76)),(48,(70,76,79)))
for i,p in enumerate(SCL):
    t=T0+i*Q;b,c=HB[i];n('vln',t,Q,(p,p+12),74+4*i);n('flt',t,Q*.8,p+12,70+3*i);n('glk',t,.5,p+12,52+3*i);n('piz',t,.12,(p,p+12),84+3*i);n('bass',t,Q,b,78+4*i);n('cel',t,Q,(b,b+12),76+4*i);n('slow',t,Q,c,50+5*i);n('timp',t,.12,41 if i<6 else 48,56+6*i)
    if i>3:n('horn',t,Q,c[:2],58+7*(i-3))
    if i>5:n('cho',t,Q,c,50+12*(i-6))
# G december: everyone holds their breath, the pencil draws... she passed me = the big chord
n('trem',25.05,1.15,(67,70,76,79),46);n('timp',25.05,.9,48,40);[n('timp',25.4+k*.06,.06,48,40+6*k) for k in range(10)]
n('vln',26.25,1.6,(77,81,84,89),108);n('slow',26.25,1.8,(65,69,72,77),94);n('bass',26.25,1.6,41,104);n('cel',26.25,1.6,(41,53),100);n('timp',26.25,.8,41,108);n('horn',26.25,1.5,(65,72),94);n('cho',26.25,1.6,(65,69,72),84);n('glk',26.25,1.6,(89,93),64);arp('harp',26.25,(65,69,72,77,81,84,89,93),.07,1.2,72)
# H mum cheated: bassoon on tiptoe, creeping up in semitones, and slipping back
for t,p in((27.85,48),(28.10,49),(28.35,50),(28.60,51),(28.85,52)):n('fag',t,.12,p,92);n('piz',t,.12,(p,p+12),76)
n('fag',29.10,.5,53,96);n('piz',29.10,.3,(53,57,60),88);n('cla',29.45,.12,72,70);n('cla',29.60,.12,71,70);n('cla',29.75,.4,69,72);n('trem',27.8,1.3,(60,64),26);n('slow',29.1,1.4,(57,60,65),36)
for t,p in((30.62,84),(30.80,81),(30.98,84),(31.16,86),(31.42,89)):n('cele',t,.8,p,62);n('glk',t,.6,p,34)
n('slow',30.55,1.85,(62,65,70),44);n('cel',30.55,.95,46,58);n('cel',31.5,.9,48,60);n('slow',31.5,.9,(64,67,70),46)
# I home: the counting tune, whole orchestra, then the music box alone
FN=((32.4,.95,41,(65,69,72,77)),(33.35,.95,46,(65,70,74,77)),(34.3,.95,43,(67,70,74,79)),(35.25,.9,48,(67,70,76,79)),(36.15,1.25,41,(65,69,72,77)))
for t,d,b,c in FN:n('bass',t,d,b,82);n('cel',t,d,(b,b+12),86);n('slow',t,d,c,74);n('vln',t,d+.05,[q+12 for q in c[:3]],74);n('horn',t,d,(c[0],c[2]),62);n('timp',t,.6,41 if b in(41,46) else 48,66);arp('harp',t,(b+12,c[0],c[1],c[2],c[3],c[3]+12),.15,.9,64)
for t,p,d in((32.4,77,.42),(32.82,81,.42),(33.35,84,.6),(33.95,81,.35),(34.3,79,.45),(34.75,82,.45),(35.25,79,.45),(35.7,76,.4),(36.15,77,1.2)):n('pno',t,d*1.5,(p,p+12),70);n('flt',t,d,p+12,54)
n('glk',36.15,1.1,89,62);n('cele',36.3,1,(93,96),52);n('cho',36.15,1.2,(65,69,72),48)
G=dict(piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
s_=int(STOP*sr);e_=int(12.55*sr);dry=mu.copy();dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.16*sr));mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4.2,6.3,8.1,12.1,12.5,15.7,15.8,21.4,23.2,25,27.7,27.9,30.5,32.3,32.5,37.4],[1.2,1.2,1.1,1.0,1.0,1.7,1.7,1.15,1.1,1.05,1.05,1.05,1.2,1.2,1.1,.95,1.0]);mu*=au[:,None]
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
def scratch(t,d,g,f=1):   # crayon on painted wood
    m=int(d*sr);q=np.arange(m)/sr;x=bp(rng.normal(size=m),1100*f,4200*f)*(.55+.45*np.abs(np.sin(2*np.pi*(9+3*np.sin(q*7))*q)))*np.minimum(1,np.minimum(q/.02,(d-q)/.04).clip(0));add(x,t,g,.15)
def step(t,g,pan):   # small feet on floorboards
    m=int(.16*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*(95*q+1.2*(1-np.exp(-q*60))))*np.exp(-q*38)+.4*bp(rng.normal(size=m),250,1800)*np.exp(-q*75)),t,g,pan)
def whoosh(t,d,g):
    m=int(d*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),350,2600)*np.sin(np.pi*q)**2,t,g)
scratch(0,.42,.20);scratch(.5,.38,.17,1.2);whoosh(2.1,1.5,.05);tock(3.72,.22,.8)
for k in range(5):step(6.68+k*.15,.30,-.5+k*.22)
for a in range(8):
    for k in range(3):step(8.17+a*.494+k*.145,.20+.022*a,-.4+k*.35)
    whoosh(8.17+a*.494,.42,.022+.003*a)
m=int(1.6*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,5000)*q**3,STOP-1.6,.030)
m=int(2.0*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(40*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.34)
pop(15.85,740);pop(17.50,880);pop(17.60,1175);buzz(18.97,.42)
thud(21.52,.42);scratch(21.45+.33,.95,.20)
for i in range(10):thud(23.25+i*.18,.20);scratch(23.25+i*.18+.03,.11,.22,1+.05*i)
scratch(25.05+.60,.52,.30,1.3)
for t,g in((28.50,.10),(28.59,.10),(28.68,.10),(28.77,.12)):scratch(t,.07,g*.5,.6)
thud(29.78,.16);scratch(30.55,.88,.20,1.15);tock(31.75,.12,1.4)
air=bp(rng.normal(size=N),200,900);env=np.interp(np.arange(N)/sr,[0,12.1,12.3,15.5,15.8,37.4],[.004,.004,.022,.022,.004,.004]);fx+=(air*env)[:,None]
for t0 in(.9,4.6,7.6,16.2,22.9,32.0,34.2):   # birds outside the hall window
    for j in range(4):m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(3300*w+(9000 if j%2 else -6000)*w*w))*np.sin(np.pi*w/.07)**2,t0+j*.11,.014,.4)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'3':.150,'5':.175,'6':.180,'7':.16}.get(k,.150));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3.2),(3.3,6),(6.4,8),(8.2,11.8),(12.3,15),(15.1,15.7),(15.8,18.9),(19,21.2),(21.6,23.4),(23.5,25),(25.1,27.2),(27.9,30.6),(31.3,36),(36.1,37))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
