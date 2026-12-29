import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=36.0;N=int(END*sr);rng=np.random.default_rng(3);B=.625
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
# GRANDAD'S CHESS in E flat. A snow: a lonely piano plays the tune, a celesta answers, C minor
STOP=16.95
n('cel',0,3.2,48,46);n('slow',0,3.25,(60,63,67),28);n('cel',3.25,2.0,44,46);n('slow',3.25,2.0,(60,63,68),28)
TUNE=((0,75,.5),(.5,79,.5),(1.0,77,.25),(1.25,75,.25),(1.5,74,.5),(2.0,72,1.0))
for t,p,d in TUNE:n('pno',.1+t*1.05,d*1.6,p,62)
for k,p in enumerate((48,55,60,63,60,55)):n('pno',.1+k*.525,1.2,p,38)
for t,p in((.6,91),(1.7,87),(2.75,84),(3.6,84),(4.3,80)):n('cele',t,1.4,p,48)
for t,p,d in((3.35,72,.5),(3.85,75,.5),(4.35,74,.9)):n('pno',t,d*1.6,p,54)
for k,p in enumerate((44,51,56,60)):n('pno',3.35+k*.48,1.2,p,36)
# B summer: the same tune in E flat major, clarinet over pizzicato and harp
for i,(b,c) in enumerate(((39,(58,63,67)),(44,(60,63,68)),(46,(58,62,65)),(39,(58,63,67)))):
    t=5.3+i*.875;n('piz',t,.35,(b,b+12),80);[n('piz',t+.219*q,.2,c,54) for q in(1,2,3)];n('slow',t,.9,c,36);arp('harp',t,(c[0],c[1],c[2],c[1]+12),.219,.7,54);n('cel',t,.85,b+12,48)
for t,p,d in((5.3,75,.42),(5.74,79,.42),(6.18,80,.2),(6.4,79,.2),(6.61,77,.42),(7.05,74,.42),(7.49,77,.2),(7.71,74,.2),(7.93,75,.8)):n('cla',t,d,p,74);n('flt',t,d,p+12,50)
n('glk',7.95,1,87,50)
# C last year: it starts again... and nobody answers. Monday = a bassoon that shrugs
for i,(b,c) in enumerate(((39,(58,63,67)),(44,(60,63,68)))):
    t=8.85+i*.875;n('piz',t,.35,(b,b+12),78);[n('piz',t+.219*q,.2,c,50) for q in(1,2,3)];n('slow',t,.9,c,34)
for t,p,d in((8.95,75,.42),(9.39,79,.42),(9.83,80,.2),(10.05,79,.35)):n('cla',t,d,p,70)
n('fag',10.78,.2,51,90);n('fag',11.02,.2,50,90);n('fag',11.26,.42,48,94);n('piz',10.78,.3,(51,55),78);n('piz',11.02,.3,(50,53),76);n('piz',11.26,.4,(48,51),80)
# D the wait: soft at first (he never complained), then autumn and winter roll over it
D0=11.75;B=(STOP-D0)/8;CH=[(48,(60,63,67,72)),(46,(58,62,67,70)),(44,(60,63,68,72)),(43,(59,62,67,71)),(48,(60,63,67,75)),(41,(60,65,68,72)),(44,(60,63,68,75)),(43,(59,65,67,74))]
for i,(b,c) in enumerate(CH):
    t=D0+i*B;n('cel',t,B,b,50+7*i);n('slow',t,B,c[1:],32+8*i)
    if i>2:n('vln',t,B+.05,c,36+11*(i-2));n('bass',t,B,b-12 if b>43 else b,46+9*i)
    if i>4:n('horn',t,B,c[:2],54+13*(i-4));n('trem',t,B,[q+12 for q in c[1:]],50+12*(i-4));n('cho',t,B,c,58+15*(i-4))
    st=B/3 if i<4 else B/6
    for k in range(int(B/st+.01)):n('pno',t+k*st,.5,c[(0,1,2,3,2,1)[k%6]]+12,46+6*i)
    if i>3:
        for k in range(3 if i<6 else 6):n('timp',t+k*B/(3 if i<6 else 6),.4,43 if i%2 else 48,36+9*i)
# E a small hope: this year
for t,b,c in((17.65,44,(60,63,67,72)),(19.1,46,(62,65,70,74)),(20.55,43,(62,65,70,75)),(21.75,46,(62,65,68,74))):
    d=1.45 if t<20 else 1.2;n('cel',t,d,b,50);n('slow',t,d,c[1:],40);arp('harp',t,(c[0],c[1],c[2],c[3],c[2]+12,c[3]),d/6,.9,52)
for t,p,d in((17.75,75,.5),(18.25,79,.5),(18.75,77,.35),(19.1,74,.5),(19.6,77,.7)):n('pno',t,d*1.5,p,58)
n('timp',22.55,.1,46,46);[n('timp',22.6+k*.05,.06,46,46+6*k) for k in range(8)]
# F the split: eight beats, one chess move on every sixteenth, the tune in the horns
Q=3.88/8;T0=23.0;CF=[(39,(63,67,70,75)),(43,(62,67,70,74)),(44,(63,68,72,75)),(46,(62,65,70,74)),(48,(63,67,72,75)),(44,(63,68,72,77)),(41,(65,69,72,77)),(46,(65,70,74,80))]
for i,(b,c) in enumerate(CF):
    t=T0+i*Q;g=i/7;n('bass',t,Q,b,84+4*i);n('cel',t,Q,(b,b+12),84+4*i);n('timp',t,.3,39 if i%2==0 else 46,72+7*i);n('slow',t,Q,c,60+6*i)
    for k in range(4):n('piz',t+k*Q/4,.12,(c[(0,2,1,3)[k]],c[(0,2,1,3)[k]]+12),88+4*i);n('pno',t+k*Q/4,.2,c[(0,2,1,3)[k]]+12,60+6*i)
    if i>3:n('vln',t,Q,[q+12 for q in c],64+10*(i-3));n('cho',t,Q,c,60+11*(i-3))
for t,p,d in((0,63,1),(1,67,1),(2,68,.5),(2.5,67,.5),(3,65,1),(4,67,1),(5,72,1),(6,72,.5),(6.5,74,.5),(7,77,1)):n('horn',T0+t*Q,d*Q,p,100);n('vln',T0+t*Q,d*Q,p+12,84)
for k in range(8):n('timp',T0+7*Q+k*Q/8,.06,46,66+7*k)
# G mate: one big chord, everyone holds their breath, the king falls over
n('vln',27.0,.7,(75,79,82,87),104);n('slow',27.0,.8,(63,67,70,75),92);n('bass',27.0,.7,39,104);n('cel',27.0,.7,(39,51),100);n('timp',27.0,.6,39,108);n('horn',27.0,.7,(63,70),92);n('cho',27.0,.7,(63,67,70),76);n('glk',27.0,1.2,87,60)
for k,p in enumerate((58,57,56,55)):n('fag',28.02+k*.11,.1,p,84)
n('fag',28.46,.5,51,96);n('piz',28.46,.4,(39,51,55),92);n('trem',27.75,.6,(62,65,68),30)
# H the best Sundays: warm strings, then home
for t,d,b,c in((29.4,.875,44,(60,63,68,72)),(30.27,.88,46,(62,65,70,74))):n('slow',t,d,c,62);n('cel',t,d,(b,b+12),66);n('horn',t,d,c[:2],50);arp('harp',t,c,.2,.8,58)
for t,p,d in((29.4,75,.42),(29.84,80,.42),(30.27,79,.42),(30.71,77,.42)):n('vln',t,d,p,80);n('pno',t,.8,p,58)
FN=((31.15,.95,39,(63,67,70,75)),(32.1,.95,44,(63,68,72,75)),(33.05,.95,46,(62,65,70,74)),(34.0,.9,46,(62,65,68,74)),(34.9,1.1,39,(63,67,70,75)))
for t,d,b,c in FN:n('bass',t,d,b,84);n('cel',t,d,(b,b+12),88);n('slow',t,d,[q+12 for q in c],78);n('vln',t,d+.05,c,84);n('horn',t,d,(c[0],c[2]),66);n('timp',t,.6,39 if b==39 else 46,70);arp('harp',t,(b+12,c[0],c[1],c[2],c[3],c[3]+12),.15,.9,66)
for t,p,d in((31.15,75,.47),(31.62,79,.47),(32.1,80,.24),(32.34,79,.24),(32.57,77,.47),(33.05,74,.47),(33.52,77,.24),(33.76,74,.24),(34.0,77,.45),(34.45,74,.45),(34.9,75,1.1)):n('pno',t,d*1.5,(p,p+12),72);n('flt',t,d,p+12,58)
n('glk',34.9,1.1,87,64);n('cele',35.05,1,(91,94),52);n('cho',34.9,1.1,(63,67,70),50)
G=dict(piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
s_=int(STOP*sr);e_=int(17.62*sr);dry=mu.copy();dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.16*sr));mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,5.2,5.4,11.7,12,14.4,16.9,17,22.9,23.0,27.6,28,31.1,31.3,36],[1.15,1.15,1.05,1.05,.85,.85,.95,1.15,1.15,1.05,1.05,1.1,1.1,.95,1.0]);mu*=au[:,None]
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
ring(5.35,3,.055);buzz(5.35,.5)
tock(7.0+.35+.72,.50);tock(8.85+.72,.50);tock(8.85+1.10,.30,.7)
t=12.0;d=.62
while t<16.85:tick(t,.05+.07*(t-12)/4.9);t+=d;d=max(.09,d*.93)
m=int(2.9*sr);q=np.linspace(0,1,m);ph=np.cumsum(90*2**(q*3.0))/sr;add((np.sin(2*np.pi*ph)*.20+bp(rng.normal(size=m),900,5000)*.42)*q**3,STOP-2.9,.075)
m=int(2.2*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.40)
pop(17.75,740);pop(19.25,880);pop(19.35,1175)
buzz(20.57,.42);buzz(21.78,.42)
for k in range(32):tock(23.0+(k+.92)*3.88/32,.20+.006*k,1+.12*((k*5)%4-1.5)/2)
tock(27.0+.72,.62,.8)
thud(28.29,.50);tock(28.30,.45,.7);tock(28.42,.22,.8)
tock(31.15+.72,.42);tock(31.15+1.52,.42,1.15)
wind=bp(rng.normal(size=N),180,700)*(.6+.4*np.sin(np.arange(N)/sr*1.1));env=np.interp(np.arange(N)/sr,[0,5.25,5.35,12,16.9,17.0,17.6,17.7,36],[.06,.06,.006,.006,.02,.10,.10,.006,.006]);fx+=(wind*env)[:,None]
q=np.arange(N)/sr   # summer birds, far away
for t0 in(5.6,6.9,8.2,9.4,17.9+4.2,24.0):
    for j in range(4):m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(3300*w+(9000 if j%2 else -6000)*w*w))*np.sin(np.pi*w/.07)**2,t0+j*.11,.018,.4)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'3':.158,'5':.185,'6':.165,'7':.16}.get(k,.150));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3),(3.3,5.2),(5.4,8.6),(9,11.3),(12,14),(15,16.9),(17,17.6),(17.7,20.5),(20.6,22.8),(23,25.4),(25.6,27),(27,29),(29.4,31),(31.2,34.7))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
