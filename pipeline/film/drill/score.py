import tinysoundfont,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
sr=48000;END=33.7;N=int(END*sr);rng=np.random.default_rng(3);B=.625
sy=tinysoundfont.Synth(samplerate=sr);fid=sy.sfload(os.path.expanduser('~/tts/gu.sf2'))
IN=dict(gtr=24,vio=40,piz=45,cla=71,fag=70,glk=9,flt=73,obo=68,pno=0,vln=48,slow=49,cel=42,cho=52,harp=46,horn=60,trem=44,bell=14,cele=8,bass=43)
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
STOP=19.0
def arp(i,t,notes,st,d,v,acc=6):
    for k,p in enumerate(notes):n(i,t+k*st,d,p,v+(acc if k%3==0 else 0))
def mel(ins,t0,seq,b,v,up=0,leg=1.02):
    t=t0
    for p,q in seq:
        if p:
            for i in ins:n(i,t,q*b*leg,p+up,v)
        t+=q*b
F_=(53,57,60,65);DM=(50,57,62,65);BB=(46,53,58,62);C_=(48,55,58,64);AM=(45,52,57,60);GM=(43,55,58,62)
# A Gran's board: a nylon guitar, a small waltz, a clarinet that is counting
b=.463
for i,c in enumerate((F_,DM,BB,C_)):
    t=i*3*b
    if t<5.1:n('gtr',t,b*2.6,c[0],88);[n('gtr',t+(k+1)*b/2,b*1.3,c[(1,2,3,2,1)[k]],62) for k in range(5)];n('slow',t,3*b,c[1:],26)
mel(('cla',),0,((72,1),(77,1),(81,1.5),(79,.5),(77,1),(74,1),(72,2),(70,1),(69,1),(67,2)),b,54)
for k in range(5):n('glk',2.85+k*.40,.5,(77,79,81,84,86)[k],34+4*k)
# B two years of 'no rush' fly past: it speeds up
b=.24
for i,c in enumerate((F_,C_,DM,AM,BB,F_,GM,C_)):
    t=5.12+i*.36;v=52+5*i;n('gtr',t,.34,c[0],v+24);n('piz',t,.2,c[0],v+18);[n('gtr',t+k*.09,.2,c[k%4]+12,v) for k in range(1,4)];n('piz',t+.18,.2,c[1:3],v+6);n('slow',t,.38,c[1:],26+4*i)
mel(('flt',),5.74,((84,1),(81,1),(79,1),(77,1),(81,1),(84,1),(86,1)),.18,62)
n('piz',8.02,.4,(41,53,57),96)
# C Monday: the air goes out of it, then a spider on tiptoe
n('fag',8.30,.5,50,80);n('fag',8.82,.7,49,80);n('slow',8.30,1.35,(50,53,57),36);n('gtr',8.30,1.2,(38,57,62,65),60)
for k in range(8):n('piz',9.72+k*.24,.2,(38,50,45,50,37,49,45,49)[k],80)
for t,p,d in((9.96,65,.2),(10.2,64,.2),(10.44,62,.2),(10.68,61,.42),(11.2,57,.4)):n('cla',t,d,p,70)
# D the text: warm, clear, then the bell of Sunday
for i,(c,t,d) in enumerate(((BB,11.70,1.16),(C_,12.86,1.14))):n('gtr',t,d,c[0],82);arp('gtr',t+.145,(c[1],c[2],c[3],c[2],c[1]+12,c[3],c[2]),.145,.6,56);n('cel',t,d,c[0],46);n('slow',t,d,c[1:],38);n('pno',t,1.1,c[3]+12,46)
for i,(c,t) in enumerate(((DM,14.0),(BB,14.66),(C_,15.32))):
    n('cel',t,.68,c[0],62+10*i);n('slow',t,.7,c[1:],50+12*i);n('vln',t,.7,[q+12 for q in c[1:]],36+18*i);n('horn',t,.68,c[1:3],36+14*i);arp('gtr',t,(c[0]+12,c[2],c[3],c[2]+12),.165,.5,64)
for k in range(4):n('glk',14.02+k*.165,.9,(77,81,84,89)[k],80);n('cele',14.02+k*.165,.9,(77,81,84,89)[k],80)
for k in range(9):n('timp',15.98+k*.1,.1,36,44+7*k);
n('trem',15.98,.92,(60,64,67,70),74);n('vln',15.98,.92,(72,76,79),78);n('horn',15.98,.92,(55,60),70);n('bass',15.98,.92,36,70)
mel(('vln','flt'),15.98,((72,1),(74,1),(76,1),(79,1)),.23,78,12)
# E home: the drill clicks into its shape
t=16.90;n('bass',t,.95,41,108);n('cel',t,.95,(41,53),104);n('vln',t,1.0,(65,69,72,77),108);n('slow',t,1.0,(77,81,84),92);n('horn',t,.95,(53,60),92);n('cho',t,.95,(65,69,72),80);n('timp',t,.8,41,108);arp('harp',t,(53,57,60,65,69,72),.09,.8,78)
mel(('vio','flt'),16.90,((89,1.2),(88,.4),(86,.6)),.40,92)
# F ...and then I saw the drawer
n('trem',17.86,1.12,(50,53,56,59),58);n('cel',17.86,1.12,38,66)
for k in range(5):n('piz',17.90+k*.22,.2,(50,53,56,59,62)[k],72+6*k)
# G nothing. Then two rude notes
n('fag',20.72,.20,48,96);n('fag',20.95,.34,41,100);n('piz',20.95,.4,(41,53),92)
# H it was never about the drill: one cello, one guitar
for t,c in((21.38,BB),(22.55,AM)):n('gtr',t,1.2,c[0],66);arp('gtr',t+.195,(c[1],c[2],c[3],c[2],c[1]),.195,.9,48);n('slow',t,1.2,c[1:],36)
mel(('vio',),21.38,((74,1.5),(77,.5),(81,1.6),(79,.4),(77,.55),(76,.5)),.44,66);mel(('cel',),21.38,((62,2),(60,2),(57,1.2)),.45,58)
# I she has done it again: the waltz comes back, with a wink
for i,(c,t) in enumerate(((BB,23.74),(C_,24.44),(AM,25.12),(DM,25.80),(GM,26.56),(C_,27.32))):
    v=64+5*i;n('gtr',t,.6,c[0],v+16);n('piz',t,.3,c[0],v+12);[n('gtr',t+.23*k,.4,c[1:],v-10) for k in(1,2)];[n('piz',t+.23*k,.2,c[1:3],v-6) for k in(1,2)];n('slow',t,.76,c[1:],36+7*i);n('cel',t,.76,c[0],44+8*i)
    if i>2:n('vln',t,.8,[q+12 for q in c[1:]],40+16*(i-2));n('horn',t,.76,c[1:3],40+14*(i-3))
mel(('cla',),23.74,((74,1),(77,1),(82,1),(81,1),(79,1),(76,1),(81,1),(79,1),(77,1)),.23,64)
for k in range(8):n('timp',27.32+k*.0975,.1,36,44+8*k)
mel(('vln','flt'),26.56,((74,1),(77,1),(79,1),(81,1),(82,1),(84,.5),(86,.5)),.245,70)
# J the board again, one outline empty: full orchestra, then only the guitar
b=.40;T0=28.10
for i,(c,d) in enumerate(((F_,3),(BB,3),(DM,1.5),(C_,1.5),(F_,4.6))):
    t=T0+(0,3,6,7.5,9)[i]*b;q=1 if i<4 else .72;n('bass',t,d*b,c[0]-12 if c[0]>47 else c[0],100*q);n('cel',t,d*b,(c[0],c[1]),96*q);n('vln',t,d*b+.04,[p+12 for p in c[1:]],98*q);n('slow',t,d*b,[p+12 for p in c],92*q);n('horn',t,d*b,c[1:3],78*q);n('timp',t,.7,c[0]-12 if c[0]>50 else c[0],98*q);arp('harp',t,tuple(c)+tuple(p+12 for p in c[1:3]),b/2,.8,72*q);n('gtr',t,d*b,c,80)
    if i<4:n('cho',t,d*b,[p+12 for p in c[1:]],78)
mel(('vln','vio','flt'),T0,((84,1),(89,1),(93,1.5),(91,.5),(89,1),(86,1),(84,1),(86,.5),(88,.5),(89,3.6)),b*.98,96)
n('glk',T0+9*b,1.6,89,60);n('cele',T0+9*b+.2,1.6,93,50)
G=dict(gtr=1.5,vio=.62,piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
s_=int(STOP*sr);e_=int(20.68*sr);dry=mu.copy();dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.16*sr));mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,5,8,8.3,14,16.8,16.9,17.8,18.9,20.6,21.3,23.6,27.9,28.1,33,33.7],[1.15,1.1,1.2,1.0,1.0,1.25,1.05,1.0,1.3,1.0,1.35,1.3,1.1,1.0,1.0,1.0]);mu*=au[:,None]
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
def chalk(t,g,d=.16):
    m=int(d*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),2200,7800)*np.minimum(1,q/.01)*np.exp(-q*9)*(.7+.3*np.sign(np.sin(2*np.pi*95*q))),t,g);add(np.sin(2*np.pi*900*q)*np.exp(-q*200),t,g*.6)
def whoosh(t0,t1,g):
    m=int((t1-t0)*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),500,4200)*np.sin(np.pi*q)**1.5,t0,g)
for k in range(4):chalk(3.10+k*.21,.16)
chalk(4.02,.22,.24)
pop(5.20,740);whoosh(5.72,6.85,.16)
for k in range(9):pop(5.80+k*.105,700+60*(k%3))
pop(6.95,990)
m=int(.9*sr);q=np.arange(m)/sr;fq=180+60*np.sin(q*5)+40*q;add(bp(np.sign(np.sin(2*np.pi*np.cumsum(fq)/sr))*(.4+.6*(rng.random(m)>.3)),400,2600)*np.sin(np.pi*q/.9)**2,8.45,.035)   # the door creaks
for k in range(6):tick(9.95+k*.23,.035)
pop(11.80,740);pop(13.0,880);pop(13.10,1175)
buzz(14.01,.42)
whoosh(16.0,16.85,.10);click(16.89,.85);thud(16.90,.55);click(17.05,.25)
def slide(t0,t1,g):   # a wooden drawer on wooden runners
    m=int((t1-t0)*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),180,1500)*np.sin(np.pi*q)**.7*(.75+.25*np.sin(np.arange(m)/sr*2*np.pi*31)),t0,g)
slide(17.88,19.38,.30);thud(19.36,.60);click(19.37,.35);click(19.44,.22);click(19.50,.14)
m=int(2.2*sr);q=np.arange(m)/sr
buzz(23.80,.25);pop(23.80,740);pop(24.78,740)
pop(25.90,740);pop(26.85,880);pop(26.95,1175)
thud(28.12,.30)
room=bp(rng.normal(size=N),150,600)*(.6+.4*np.sin(np.arange(N)/sr*.9));env=np.interp(np.arange(N)/sr,[0,18.9,19.1,21.2,21.4,33.7],[.010,.010,.032,.032,.012,.008]);fx+=(room*env)[:,None]
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.15
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.155,'5':.135}.get(k,.15));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,2.7),(2.8,5),(5.2,8.2),(8.4,11.2),(11.8,14),(14,15.9),(16.9,17.8),(18.2,19),(19.05,19.35),(21.5,23.6),(24,27.9),(28.2,31.5),(31.7,33.2))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
