import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=25.2;N=int(END*sr);rng=np.random.default_rng(3);B=.625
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
n('cel',0,3.1,38,52);n('slow',0,3.1,(50,57),34)
for t,p,v in((.0,74,58),(1.25,69,46),(2.5,77,50)):n('pno',t,2.4,p,v)
# B theme
n('cel',3.0,2.4,34,54);n('cel',5.5,2.1,41,54);n('slow',3.0,2.5,(58,62),38);n('slow',5.5,2.1,(57,60),42)
for t,p,v in((3.0,74,60),(3.62,77,62),(4.25,81,66),(5.5,79,58),(6.12,77,58),(6.75,76,60)):n('pno',t,1.8,p,v)
for k,p in enumerate((46,53,58,62)):n('pno',3.0+k*.31,1.6,p,40)
for k,p in enumerate((41,48,57,60)):n('pno',5.5+k*.31,1.6,p,42)
# D the climb, 8 beats
D0=7.6;CH=[(38,(57,62,65,69)),(34,(58,62,65,70)),(43,(58,62,67,70)),(45,(61,64,69,73))]
for i,(b,c) in enumerate(CH):
    t=D0+i*2*B;g=i/3
    n('cel',t,2*B,b+12 if b<40 else b,70+16*i);n('bass',t,2*B,b,66+18*i);n('vln',t,2*B+.05,c,56+20*i);n('slow',t,2*B,[q+12 for q in c[1:]],40+22*i)
    if i>0:n('horn',t,2*B,c[:2],44+20*i)
    if i>1:n('cho',t,2*B,[q+0 for q in c],60+22*(i-1))
    st=B/2 if i<2 else B/4
    for k in range(int(2*B/st+.01)):p=c[(0,2,1,3)[k%4]]+12;n('pno',t+k*st,st*1.5,p,56+13*i+(8 if k%4==0 else 0))
    for k in range(2 if i<2 else 4):n('timp',t+k*(B if i<2 else B/2),.6,b+0 if b>=38 else b+12,48+20*i)
for k in range(20):n('timp',D0+6*B+k*B/10,.1,45,40+4*k)
for k,p in enumerate((62,64,65,67,69,70,73,74)):n('vln',D0+k*B,B*1.02,(p+12,p),58+8*k)
STOP=12.6
# F one held breath
n('pno',14.75,2.0,(69,81),44);n('trem',14.8,1.8,(57,69),26)
# G ring: suspended strings swell
for k in range(5):n('trem',16.5+k*.45,.5,(57,62,64,69),34+13*k)
n('cel',16.5,2.2,45,56)
n('pno',19.0,1.2,(66,74),40);n('slow',18.95,1.2,(62,66,69),36)
# I release, D major theme
T0=20.1
FN=[(38,(62,66,69,74)),(35,(62,66,71,74)),(43,(62,67,71,74)),(45,(61,64,69,73)),(38,(62,66,69,74))]
for i,(b,c) in enumerate(FN):
    t=T0+i*1.6*B;d=1.6*B if i<4 else 1.4
    n('bass',t,d,b,104);n('cel',t,d,(b+12,b+7+12),100);n('vln',t,d+.05,c,104);n('slow',t,d,[q+12 for q in c],96);n('horn',t,d,(c[0]-0,c[2]),84);n('cho',t,d,c,92);n('timp',t,.8,b if b>37 else b+12,104)
    for k in range(6 if i<4 else 1):n('harp',t+k*.166,.9,(c+tuple(q+12 for q in c))[k],74)
for t,p in((0,78),(.5,81),(1.0,83),(1.5,86),(2.0,83),(2.5,81),(3.0,79),(3.5,76),(4.0,78)):n('pno',T0+t,1.2,(p,p-12),96);n('vln',T0+t,.55 if t<4 else 1.4,p,100)
n('bell',T0,2.5,74,60);n('cele',T0+4,1.4,(90,93),60)
G=dict(pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
s_=int(STOP*sr);e_=int(14.7*sr);dry=mu.copy();dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.16*sr));mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,7.5,9,12.6,12.61,20,20.1,25.2],[.85,.85,.9,1.35,1,1,1.45,1.55]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def tick(t,g):
    m=int(.06*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),1500,6000)*np.exp(-q*160)+.5*np.sin(2*np.pi*2300*q)*np.exp(-q*120),t,g,.3);add(np.sin(2*np.pi*430*q)*np.exp(-q*90),t,g*.7)
for k in range(8):tick(.0+k*.94+.2,.10)
t=7.6;d=.5
while t<12.55:tick(t,.10+.10*(t-7.6)/5);t+=d;d=max(.07,d*.88)
for i,q in enumerate((8.45,9.6,10.6,11.5)):   # season whooshes
    m=int(.9*sr);w=np.hanning(m)**1.5;f=rng.normal(size=m);add(bp(f,250,1500)*w,q-.45,.16+.04*i,(-1)**i*.5)
m=int(4.6*sr);q=np.linspace(0,1,m);ph=np.cumsum(90*2**(q*3.2))/sr;add((np.sin(2*np.pi*ph)*.25+bp(rng.normal(size=m),900,5000)*.5)*q**3,8.0,.22)
m=int(2.4*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.55)
wind=bp(rng.normal(size=N),180,700)*(.6+.4*np.sin(np.arange(N)/sr*1.1));env=np.interp(np.arange(N)/sr,[0,3,3.1,12.5,12.9,13.7,13.8,16.2,16.4,18.6,18.8,25],[.05,.05,.02,.02,.05,.05,.015,.015,.06,.03,.02,.0]);fx+=(wind*env)[:,None]
def buzz(t,d=.40):
    m=int(d*sr);q=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*q))*.4+np.sin(2*np.pi*82*q)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(q/.02,(d-q)/.04)),t,.30)
buzz(14.13);buzz(14.68)
def ring(t,d):
    m=int((d+1.1)*sr);q=np.arange(m)/sr;x=np.zeros(m)
    for k in np.arange(0,d,1/21.):
        i=int(k*sr);r=q[:m-i];hi=int(k*21+.1)%2
        for f,a,dc in((1180*(1+.19*hi),1,7),(2790*(1+.16*hi),.6,9),(4420,.35,14),(6900,.2,22)):x[i:]+=a*np.sin(2*np.pi*f*r)*np.exp(-r*dc)
        c=bp(rng.normal(size=400),2000,7000)*np.exp(-np.arange(400)/60);x[i:i+400]+=c[:max(0,m-i)]*.8
    x*=np.minimum(1,(m-np.arange(m))/(.5*sr));add(x/abs(x).max(),t,.40)
ring(16.53,.95);ring(17.93,.72)
m=2600;add(bp(rng.normal(size=m),500,4000)*np.exp(-np.arange(m)/300),18.70,.8);add(bp(rng.normal(size=m),200,2000)*np.exp(-np.arange(m)/500),18.78,.6)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
for k,t in(('1',.35),('2',3.25),('3',6.15),('4',8.0),('5',18.93),('6',20.72)):
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    if k=='5':x=np.tanh(bp(x,300,3600,2)*3)/2+rng.normal(size=len(x))*.004
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'5':.13,'6':.20}.get(k,.125));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(3600)/3600,'same').clip(0));duck=1-.62*np.clip(e/.05,0,1)
y=vo+mu*.60*duck[:,None]+fx*(1-.25*np.clip(e/.05,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3),(3,6),(6,7.6),(7.6,9.5),(9.5,11),(11,12.6),(12.9,13.7),(14.1,16),(16.5,18.6),(18.9,20),(20.1,22),(22,24))})
