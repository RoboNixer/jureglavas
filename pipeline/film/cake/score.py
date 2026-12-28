import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=35.0;N=int(END*sr);rng=np.random.default_rng(3);B=.625
sy=tinysoundfont.Synth(samplerate=sr);fid=sy.sfload(os.path.expanduser('~/tts/gu.sf2'))
IN=dict(pno=0,vln=48,slow=49,cel=42,cho=52,harp=46,horn=60,trem=44,bell=14,cele=8,bass=43)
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
# A lonely
n('cel',0,2.8,38,50);n('slow',0,2.8,(50,57),32)
for t,p,v in((.0,74,58),(1.1,69,46),(2.2,77,50)):n('pno',t,2.4,p,v)
# B theme, small and warm
n('cel',2.7,2.0,34,50);n('cel',4.7,2.0,41,52);n('slow',2.7,2.0,(58,62),36);n('slow',4.7,2.0,(57,60),40)
for t,p,v in((2.7,74,58),(3.2,77,60),(3.7,81,64),(4.7,79,56),(5.2,77,56),(5.75,76,58)):n('pno',t,1.7,p,v)
for k,p in enumerate((46,53,58,62)):n('pno',2.7+k*.25,1.4,p,40)
for k,p in enumerate((41,48,57,60)):n('pno',4.7+k*.25,1.4,p,42)
# D the climb: 16 beats from noon to midnight
D0=6.7;STOP=16.9;B=(STOP-D0)/16
CH=[(38,(57,62,65,69)),(34,(58,62,65,70)),(41,(57,60,65,69)),(36,(55,60,64,67)),(38,(57,62,65,69)),(34,(58,62,65,70)),(43,(58,62,67,70)),(45,(61,64,69,73))]
for i,(b,c) in enumerate(CH):
    t=D0+i*2*B;g=i/7
    n('cel',t,2*B,b+12 if b<40 else b,58+7*i);n('slow',t,2*B,[q+12 for q in c[1:]],30+9*i)
    if i>1:n('bass',t,2*B,b,50+9*i);n('vln',t,2*B+.05,c,40+9*i)
    if i>3:n('horn',t,2*B,c[:2],34+10*(i-3))
    if i>5:n('cho',t,2*B,c,58+20*(i-5))
    st=B if i<2 else B/2 if i<6 else B/4
    for k in range(int(2*B/st+.01)):p=c[(0,2,1,3)[k%4]]+12;n('pno',t+k*st,st*1.6,p,48+6*i+(8 if k%4==0 else 0))
    if i>2:
        for k in range(2 if i<6 else 4):n('timp',t+k*(B if i<6 else B/2),.6,b if b>37 else b+12,38+9*i)
for k in range(20):n('timp',D0+14*B+k*B/10,.1,45,40+4*k)
for k,p in enumerate((62,64,65,67,69,70,73,74)):n('vln',D0+8*B+k*B,B*1.02,(p+12,p),52+8*k)
# F held breath in the dark
n('pno',19.0,2.0,(69,81),40)
# G hope: this year
n('cel',19.7,1.95,43,44);n('cel',21.65,1.95,45,48);n('slow',19.7,1.95,(59,62,67),34);n('slow',21.65,1.95,(61,64,69),38)
for k,(t,p) in enumerate(((19.7,71),(20.2,74),(20.7,79),(21.2,78),(21.65,76),(22.15,73),(22.65,76),(23.1,81))):n('pno',t,1.4,p,50+k)
for k in range(5):n('trem',23.6+k*.45,.5,(57,62,64,69),30+12*k)
n('cel',23.6,2.2,45,50)
# I release, D major theme
T0=26.85
FN=[(38,(62,66,69,74)),(35,(62,66,71,74)),(43,(62,67,71,74)),(45,(61,64,69,73)),(38,(62,66,69,74)),(43,(62,67,71,74)),(45,(61,64,69,73)),(38,(62,66,69,74))]
for i,(b,c) in enumerate(FN):
    t=T0+i;d=1.0 if i<7 else 1.15;q_=1 if i<5 else .72
    n('bass',t,d,b,104*q_);n('cel',t,d,(b+12,b+7+12),100*q_);n('vln',t,d+.05,c,104*q_);n('slow',t,d,[q+12 for q in c],96*q_)
    if i<5 or i==7:n('horn',t,d,(c[0],c[2]),84*q_);n('cho',t,d,c,92*q_);n('timp',t,.8,b if b>37 else b+12,104*q_)
    for k in range(6 if i<7 else 1):n('harp',t+k*.166,.9,(c+tuple(q+12 for q in c))[k],74*q_)
for t,p in((0,78),(.5,81),(1.0,83),(1.5,86),(2.0,83),(2.5,81),(3.0,79),(3.5,76),(4.0,78),(4.5,81),(5.0,83),(5.5,81),(6.0,79),(6.5,76),(7.0,78)):
    q_=1 if t<5 else .75;n('pno',T0+t,1.2,(p,p-12),96*q_);n('vln',T0+t,.55 if t<7 else 1.1,p,100*q_)
n('bell',T0,2.5,74,60);n('cele',T0+7,1.1,(90,93),60)
G=dict(pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
s_=int(STOP*sr);e_=int(18.95*sr);dry=mu.copy();dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.16*sr));mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,6.7,9,16.9,16.91,26.8,26.85,31.5,32,35],[.85,.85,.85,1.35,.95,.95,1.45,1.5,1.15,1.15]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def tick(t,g):
    m=int(.06*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),1500,6000)*np.exp(-q*160)+.5*np.sin(2*np.pi*2300*q)*np.exp(-q*120),t,g,.3);add(np.sin(2*np.pi*430*q)*np.exp(-q*90),t,g*.7)
for k in range(7):tick(.2+k*.94,.08)
t=6.9;d=.6
while t<16.8:tick(t,.09+.10*(t-6.9)/10);t+=d;d=max(.08,d*.955)
m=int(8.0*sr);q=np.linspace(0,1,m);ph=np.cumsum(90*2**(q*3.0))/sr;add((np.sin(2*np.pi*ph)*.22+bp(rng.normal(size=m),900,5000)*.45)*q**3,8.9,.20)
m=int(2.4*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.45)
def click(t,g=.7):
    m=int(.09*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),900,6500)*np.exp(-q*140)+np.sin(2*np.pi*310*q)*np.exp(-q*70)*.7,t,g)
click(16.88);click(16.95,.35);click(26.70);click(26.77,.35)
def strike(t):   # match + small flame
    m=int(.5*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),1800,7500)*np.exp(-q*9)*np.minimum(1,q/.02),t,.22)
strike(.05);strike(26.92);strike(27.35)
def dong(t,f,g=.42):
    m=int(1.6*sr);q=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*dc) for k,a,dc in((1,1,3.2),(2.76,.45,5.5),(5.4,.2,9),(.5,.25,3))),t,g*.5)
dong(25.98,659);dong(26.36,523)
def pop(t,f=880):
    m=int(.35*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.5*q))*np.exp(-q*14),t,.13)
pop(20.0,740);pop(21.85,880);pop(21.95,1175)
wind=bp(rng.normal(size=N),180,700)*(.6+.4*np.sin(np.arange(N)/sr*1.1));env=np.interp(np.arange(N)/sr,[0,6.7,10.9,11.1,14.5,14.7,16.8,17.1,19.6,19.8,25.8,26,26.7,27,35],[.02,.02,.02,.05,.05,.02,.02,.075,.075,.01,.01,.05,.05,.0,.0]);fx+=(wind*env)[:,None]
def buzz(t,d=.40):
    m=int(d*sr);q=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*q))*.4+np.sin(2*np.pi*82*q)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(q/.02,(d-q)/.04)),t,.30)
for q in(23.62,24.39,25.15):buzz(q,.42)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
for k,t in(('1',.45),('2',2.85),('3',5.35),('4',7.2),('5',11.05),('6',14.75),('7',17.95),('8',19.95),('9',24.0),('10',28.75),('11',32.15)):
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'10':.20,'11':.17}.get(k,.13));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(3600)/3600,'same').clip(0));duck=1-.62*np.clip(e/.05,0,1)
y=vo+mu*.60*duck[:,None]+fx*(1-.25*np.clip(e/.05,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,2.7),(2.7,6.7),(6.7,9),(9,13),(13,16.8),(17.2,17.9),(17.9,19.3),(19.7,23.5),(23.6,25.8),(26.9,28.6),(28.7,31.5),(32,35))})
