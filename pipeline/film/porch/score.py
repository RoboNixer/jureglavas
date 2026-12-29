exec(open('/home/claude/memo/repo/pipeline/film/chess/score.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=38.0'))
# ONE BULB in D. Music box + warm strings under the fact; clarinet and walking pizzicato for the drive home; hard stop at three in the morning;
# harp and strings climb with the reminder; the click of the switch; one held breath; then the tune for the full orchestra
IN.update(mbx=10,vib=11)
for k in('mbx','vib'):EV[k]=[]
STOP=18.38;OFF_=28.70
def pad(t,d,b,c,v,i='slow'):n('cel',t,d,b,v+6);n(i,t,d,c,v)
T1=((0,78,.45),(.5,81,.45),(1,79,.3),(1.33,78,.3),(1.66,76,.35),(2.0,74,.9))   # the tune: F# A G F# E D
def tune(i,t0,k,v,tr=0,T=T1):
    for t,p,d in T:n(i,t0+t*k,d*k*1.5,p+tr,v)
# A the old bulb: warm hum of strings, music box
pad(0,2.0,50,(62,66,69),42);pad(2.0,1.95,47,(62,66,71),42);tune('mbx',.10,.95,74,12);tune('pno',.10,.95,50)
for k,p in enumerate((50,57,62,66,62,57)):n('harp',.05+k*.33,1,p,50)
for k,p in enumerate((47,54,59,62,59,54)):n('harp',2.0+k*.33,1,p,50)
for t,p in((2.35,83),(2.85,86),(3.35,90)):n('mbx',t,1,p,62)
# the cut to Dad's porch: same tune, a little cheeky, clarinet
for i,(b,c) in enumerate(((50,(62,66,69)),(55,(62,67,71)),(57,(61,64,69)),(50,(62,66,69)))):
    t=3.95+i*.70;n('piz',t,.35,(b,b+12),86);n('piz',t+.35,.25,c,62);n('slow',t,.7,c,34)
tune('cla',3.95,.98,82,-0);n('fag',6.05,.18,50,84);n('fag',6.28,.30,45,84)
# B sunday dinner: walking bass, flute answers
for i,(b,c) in enumerate(((50,(62,66,69)),(47,(62,66,71)),(55,(62,67,71)),(57,(61,64,69)),(50,(62,66,69)),(47,(62,66,71)))):
    t=6.72+i*.705;n('piz',t,.35,(b,b+12),76);n('piz',t+.352,.25,c,52);n('slow',t,.72,c,36);n('cel',t,.7,b,48)
for t,p,d in((6.8,81,.4),(7.15,83,.3),(7.45,81,.3),(7.8,78,.5),(8.5,79,.4),(8.85,81,.3),(9.15,79,.3),(9.55,76,.7)):n('flt',t,d,p,70)
for k,p in enumerate((62,60,59)):n('fag',11.55+k*.18,.15,p-9,80)   # I forget
n('piz',12.10,.3,(47,50),80)
# C he waits: B minor, soft, piano alone over low strings, the clock gets faster
CH=[(47,(59,62,66)),(43,(59,62,67)),(45,(57,61,64)),(47,(59,62,66,71)),(40,(59,64,67,71)),(43,(59,62,67,71)),(42,(58,61,66,70))]
D0=12.40;Bt=(STOP-D0)/7
for i,(b,c) in enumerate(CH):
    t=D0+i*Bt;n('cel',t,Bt,b,54+6*i);n('slow',t,Bt,c,36+7*i)
    for k in range(4):n('pno',t+k*Bt/4,.6,c[(0,1,2,1)[k]]+12,44+5*i)
    if i>3:n('vln',t,Bt,[q+12 for q in c[1:]],42+12*(i-4));n('horn',t,Bt,c[:2],50+13*(i-4));n('bass',t,Bt,b,56+10*(i-4));n('trem',t,Bt,c[1:],48+12*(i-4))
    if i>4:
        for k in range(4):n('timp',t+k*Bt/4,.2,42 if i==6 else 43,44+12*(i-5)+3*k)
for t,p,d in((12.5,78,.5),(13.2,74,.5),(14.6,79,.5),(15.0,78,.4),(15.4,76,.6)):n('pno',t,d*1.4,p,56)
# D the message: morning, G major light, harp + pizz
for i,(t,d,b,c) in enumerate(((19.10,1.10,43,(62,67,71)),(20.20,1.10,45,(61,64,69)),(21.30,1.16,50,(62,66,69)),(22.46,1.16,47,(62,66,71)),(23.62,.84,43,(62,67,71,74)),(24.46,.84,45,(61,67,69,76)))):
    pad(t,d,b,c,40+3*i);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),d/6,.8,52+3*i);n('piz',t,.3,(b,b+12),66+3*i)
    if i>1:n('piz',t+d/2,.3,c,56+3*i)
for t,p,d in((19.2,79,.4),(19.65,83,.4),(20.2,81,.35),(20.6,79,.6),(21.37,78,.4),(21.8,81,.4),(22.25,79,.3),(22.6,78,.5),(23.7,79,.4),(24.1,81,.4),(24.5,83,.8)):n('cla' if t<21.3 else 'flt',t,d,p,70)
# home safe: it opens up, then everything waits for the click
pad(25.30,.85,50,(62,66,69,74),62);n('vln',25.30,.85,(74,78,81),64);n('horn',25.3,.85,(62,69),54);arp('harp',25.3,(62,66,69,74,78,81),.13,.8,66);n('glk',25.3,1,86,54)
pad(26.15,.80,55,(62,67,71,74),60);n('vln',26.15,.80,(74,79,83),64);n('pno',26.15,.8,(83,71),56)
pad(26.95,OFF_-26.95,45,(61,64,69),44);n('trem',26.95,OFF_-26.95,(69,73,76),46);n('cel',26.95,OFF_-26.95,33,50)
# after the click: silence, then one soft chord: he sleeps
n('slow',29.10,2.1,(62,66,69),40);n('cel',29.10,2.1,50,44);n('cho',29.3,1.8,(62,66,69),34);tune('mbx',29.40,.80,64,12)
# the other one: still on
n('piz',31.10,.35,(50,62),84);n('piz',31.10+.36,.25,(66,69),60);n('piz',31.82,.35,(47,59),84);n('piz',31.82+.36,.25,(62,66),60);n('slow',31.1,1.45,(62,66,69),42)
n('fag',32.70,.16,57,92);n('fag',32.92,.36,50,96);n('piz',32.92,.4,(38,50,54),92)
# finale
FN=((33.45,.95,50,(62,66,69,74)),(34.40,.95,55,(62,67,71,74)),(35.35,.95,45,(61,64,69,73)),(36.30,.70,47,(62,66,71,74)),(37.0,1.0,50,(62,66,69,74)))
for i,(t,d,b,c) in enumerate(FN):n('bass',t,d,b-12 if b>48 else b,82);n('cel',t,d,(b-12 if b>50 else b,b),84);n('slow',t,d,[q+12 for q in c],76);n('vln',t,d+.05,c,82);n('horn',t,d,(c[0],c[2]),64);n('timp',t,.6,38 if b in(50,47) else 45,68);arp('harp',t,(b+12,c[0],c[1],c[2],c[3],c[3]+4),.15,.9,66)
for t,p,d in((33.45,78,.45),(33.92,81,.45),(34.40,79,.3),(34.70,78,.3),(35.0,76,.35),(35.35,76,.45),(35.8,81,.45),(36.3,78,.35),(36.65,76,.35),(37.0,74,1.0)):n('pno',t,d*1.5,(p,p+12),70);n('flt',t,d,p+12,58)
n('glk',37.0,1.0,86,62);n('mbx',37.15,.9,(90,93),60)
G=dict(piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.5,bass=.6,timp=.9,mbx=.75,vib=.6)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(STOP,19.05),(OFF_,29.08)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3.9,4,12.3,12.5,16,18.3,19.05,25.2,25.3,26.9,27,29,33.4,33.5,38],[1.1,1.1,1.1,1.0,.85,.9,1.0,1.1,1.1,1.05,1.05,.9,1.15,1.1,1.0,1.0]);mu*=au[:,None]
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
def rain(pts,g):   # hiss plus drops on the tin shade
    env=np.interp(np.arange(N)/sr,*zip(*pts));x=np.stack([bp(rng.normal(size=N),900,7000,1) for _ in(0,1)],1)*.5+np.stack([bp(rng.normal(size=N),250,900,1) for _ in(0,1)],1)*.35;fx[:]+=x*env[:,None]*g
    for _ in range(int(38*13)):
        u=rng.uniform(0,37.5);e=np.interp(u,*zip(*pts))
        if e>.05:m=int(.07*sr);w=np.arange(m)/sr;f=rng.uniform(1500,3600);add(np.sin(2*np.pi*f*w)*np.exp(-w*rng.uniform(70,160)),u,g*.55*e*rng.uniform(.15,1),rng.uniform(-.6,.6))
q=np.arange(N)/sr;hum=(np.sin(2*np.pi*120*q)+.45*np.sin(2*np.pi*240*q)+.2*np.sin(2*np.pi*360*q))   # the filament sings
he=np.interp(q,[0,3.9,3.95,4.6,6.7,6.72,31.09,31.1,33.4,33.45,38],[.011,.018,.018,.008,.004,0,0,.016,.016,0,0]);he+=np.interp(q,[26.94,26.95,OFF_,OFF_+.02,38],[0,.010,.012,0,0]);fx+=(hum*he)[:,None]
rain([(0,0),(3.90,0),(3.97,1),(6.70,.9),(6.74,.10),(10.9,.10),(12.38,.12),(12.42,.34),(14.83,.34),(14.87,1),(16.13,1),(16.17,.34),(18.36,.42),(18.42,.60),(19.0,.6),(19.10,0),(38,0)],.085)
jangle(10.98,.10);thud(11.34,.16);snap(11.93,.5);thud(3.95,.20)
t=12.55
while t<16.1:tick(t,.10);t+=.5
t=16.2;d=.16
while t<17.2:tick(t,.12);t+=d;d=max(.075,d*.9)
for k,t in enumerate((17.30,17.80,18.30,18.80)):tick(t,.16 if t<STOP else .30)
m=int(2.0*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,5000)*q**3,STOP-2.0,.03)
m=int(2.2*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.30)
pop(19.20,740);pop(20.55,880);pop(20.65,1175)
buzz(21.32,.42);pop(23.66,990);pop(25.34,740);pop(26.25,880)
snap(OFF_,.95)
for k in range(3):m=int(.05*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(3800+500*k)*w)*np.exp(-w*90),OFF_+.12+.13*k,.035)   # the glass cools
tick(29.7,.07);tick(30.2,.07);tick(30.7,.07);thud(33.47,.16)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.155,'3':.165,'5':.17,'7':.165}.get(k,.155));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3.6),(3.95,6.4),(6.8,10.9),(11,12.2),(12.4,14.5),(14.9,16.8),(17,18.3),(18.45,19),(19.1,21),(21.3,25),(25.3,28.4),(28.5,29.2),(29.4,31),(31.1,33.2),(33.5,37.5))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
