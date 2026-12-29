exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=38.2'))
# GRAN'S GOLD DRESS: a small waltz in F for a dress that wants to dance (celesta, pizzicato, clarinet); it gets a hat and a drink every year (brass hits);
# a schmaltzy solo violin for the date; full stop, one piano for Gran; harp climbs with the reminder; Auld Lang Syne (trad.) for the full orchestra at midnight; a bassoon for Tom
IN.update(mbx=10,acc=21,tpt=56,solo=40)
for k in('mbx','acc','tpt','solo'):EV[k]=[]
STOP=18.05
def pad(t,d,b,c,v,i='slow'):n('cel',t,d,b,v+6);n(i,t,d,c,v)
def waltz(t,d,b,c,v=80,lift=0):   # oom - pah - pah
    n('piz',t,.3,(b,b+12),v+6)
    for q in(1,2):n('piz',t+q*d/3,.2,c,v-22);n('acc',t+q*d/3,d/3*.6,c,38+lift)
    n('slow',t,d,c,32+lift);n('cel',t,d*.95,b,46+lift)
def mel(i,t0,bt,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*bt,d*bt*.96,[q+tr for q in p] if hasattr(p,"__len__") else p+tr,v)
F_,Dm,Gm,C7,Bb,A7=(41,(57,60,65)),(38,(57,62,65)),(43,(58,62,67)),(36,(58,60,64)),(46,(58,62,65)),(45,(55,61,64))
# A the window: six quick bars, the tune in celesta + clarinet
B1=5.95/6
for i,(b,c) in enumerate((F_,F_,Dm,Gm,C7,F_)):waltz(i*B1,B1,b,c,80,4*(i>3))
T1=((0,72,2),(2,69,1),(3,77,2),(5,76,1),(6,74,2),(8,69,1),(9,70,2),(11,74,1),(12,72,1),(13,70,1),(14,67,1),(15,69,2.6))
mel('cele',.02,B1/3,T1,72,12);mel('cla',.02,B1/3,T1,66);arp('harp',4.05,(77,81,84,89,93,96),.07,.8,62);n('glk',4.5,1,89,50)
# B the box, the strap: flute, warmer
B2=(9.30-5.95)/3
for i,(b,c) in enumerate((Bb,Gm,C7)):waltz(5.95+i*B2,B2,b,c,74,6);arp('harp',5.95+i*B2,(c[0],c[1],c[2],c[1]+12),B2/6,.7,46)
mel('flt',5.95,B2/3,((0,74,2),(2,77,1),(3,79,1.5),(4.5,77,.5),(5,74,1),(6,76,1),(7,72,1),(8,70,1)),70);mel('mbx',5.95,B2/3,((0,86,2),(3,91,2),(6,88,2)),56)
# C 2023: a hat (brass, stop) | 2024: a drink (louder) | shut
def hit(t,b,c,v):n('tpt',t,.16,[q+12 for q in c],v);n('horn',t,.2,c,v);n('timp',t,.4,b,v+6);n('piz',t,.3,(b,b+12)+tuple(c),v+8);n('glk',t,.8,c[2]+24,50);n('bass',t,.3,b,v)
hit(9.30,41,(57,60,65),84);n('fag',9.62,.14,53,80);n('fag',9.78,.14,52,80);n('fag',9.94,.24,50,86)
hit(10.60,43,(59,62,67),96)
B3=.667
for i,(b,c) in enumerate(((43,(59,62,67)),(36,(58,60,64)),(41,(57,60,65)))):waltz(10.60+i*B3,B3,b,c,80,8)
mel('cla',10.95,B3/3,((0,79,1),(1,77,1),(2,74,1),(3,72,1),(4,70,1),(5,67,1),(6,69,1)),70)
hit(12.60,46,(58,61,65),88)
for t,p,d in((12.95,70,.25),(13.25,68,.25),(13.55,65,.25),(13.85,61,.55)):n('fag',t,d,p-12,88);n('cel',t,d,p-12,70);n('piz',t,.2,(p-12,p),70)
n('trem',13.85,.55,(58,61,64),46)
# D the date: solo violin, very in love
B4=(18.05-14.45)/3.5
for i,(b,c) in enumerate((Bb,C7,F_)):waltz(14.45+i*B4,B4,b,c,72,8)
mel('solo',14.45,B4/3,((0,70,.5),(.5,74,1.5),(2,77,1),(3,76,1.4),(4.4,74,.6),(5,72,1)),92);mel('solo',14.45+2*B4,B4/3,((0,69,.5),(.5,77,.5),(1,81,2.8)),104);mel('vln',14.45+2*B4,B4/3,((1,(69,72,77),2.8),),70);arp('harp',16.90,(65,69,72,77,81,84,89),.055,1,74);n('glk',17.05,1.2,(89,93),58);n('horn',16.95,1.0,(57,60),60)
# E Gran asks: one piano, the same tune in D minor, then nothing
for t,p,d in((18.45,69,.6),(18.95,65,.35),(19.3,74,.7),(19.95,73,.3),(20.25,69,.9)):n('pno',t,d*1.5,p,54)
n('pno',18.45,1.3,(50,57),40);n('pno',19.65,1.5,(45,55),40)
# F tonight: harp and strings start to climb
B5=(25.80-21.05)/5
for i,(b,c) in enumerate(((46,(58,62,65)),(45,(57,60,65)),(43,(58,62,67)),(41,(57,60,65)),(43,(59,62,65)))):
    t=21.05+i*B5;pad(t,B5,b,c,40+5*i);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),B5/6,.8,50+4*i);n('piz',t,.3,(b,b+12),62+5*i)
    if i>1:[n('piz',t+q*B5/3,.2,c,50+5*i) for q in(1,2)]
    if i>2:n('vln',t,B5,[q+12 for q in c],44+8*(i-2))
mel('cla',21.05,B5/3,((0,74,2),(2,77,1),(3,72,2),(5,69,1),(6,70,2),(8,74,1)),66);mel('flt',21.05+3*B5,B5/3,((0,77,2),(2,81,1),(3,83,2),(5,86,1)),74)
# G gone dancing: C7 climb with a roll into midnight
n('bass',25.8,1.38,36,80);n('cel',25.8,1.38,(36,48),84);n('slow',25.8,1.38,(58,60,64,67),70);n('trem',25.8,1.38,(70,72,76),66);n('horn',25.8,1.38,(58,64),64)
for q in range(16):n('timp',25.8+q*1.36/16,.07,48 if q%2 else 36,44+4*q)
for q,p in enumerate((60,64,67,70,72,76,79,82,84,88,91,94)):n('harp',26.35+q*.068,.7,p,58+3*q)
n('vln',26.83,.36,(72,84),92);n('horn',26.83,.36,60,92)
# H midnight: Auld Lang Syne
Q=.375
def lang(t0,q,seq,chords,v=100):
    for o,p,d in seq:n('vln',t0+o*q,d*q*.98,(p,p+12),v);n('horn',t0+o*q,d*q*.98,p-12,v-6);n('flt',t0+o*q,d*q*.95,p+12,64);n('tpt',t0+o*q,d*q*.9,p,v-26)
    for o,b,c,d in chords:n('bass',t0+o*q,d*q,b,94);n('cel',t0+o*q,d*q,(b,b+12),94);n('slow',t0+o*q,d*q,c,80);n('cho',t0+o*q,d*q,c,74);n('timp',t0+o*q,.6,41 if b in(41,46,38) else 36,92);arp('harp',t0+o*q,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12),d*q/7,.8,72);[n('piz',t0+(o+z)*q,.2,c,84) for z in range(int(d))]
lang(27.2,Q,((0,65,1.5),(1.5,65,.5),(2,65,1),(3,69,1),(4,67,1.5),(5.5,65,.5),(6,67,1),(7,69,.95)),((0,41,(57,60,65),2),(2,38,(57,62,65),2),(4,36,(58,60,64),2),(6,36,(60,64,70),1.95)))
n('glk',27.2,1.4,(89,93),66)
# I Tom: pizzicato and a bassoon who doesn't know either
n('piz',30.24,.4,(41,53,57),92);n('piz',30.24+.33,.2,(57,60),62);n('piz',30.24+.66,.2,(57,60),62);n('fag',30.62,.2,60,84);n('fag',30.90,.2,57,84);n('fag',31.18,.3,53,90);n('piz',31.18,.3,(41,53),84)
n('fag',31.66,.16,49,84);n('fag',31.86,.22,48,92);n('piz',31.86,.25,(36,48),84)
for i,(b,c) in enumerate((Gm,C7)):waltz(32.15+i*1.02,1.02,b,c,76,6)
mel('cla',32.15,.34,((0,70,1),(1,74,1),(2,79,1),(3,76,1),(4,74,1),(5,72,.9)),72);mel('cele',32.15,.34,((0,82,1),(3,88,1)),52)
# J finale
lang(34.2,.3375,((0,67,1.5),(1.5,65,.5),(2,67,1),(3,69,1),(4,65,1.5),(5.5,62,.5),(6,62,1),(7,60,1),(8,65,3.6)),((0,36,(58,60,64),2),(2,45,(57,60,64),2),(4,46,(58,62,65),2),(6,36,(58,64,67),2),(8,41,(57,60,65,69),3.6)),88)
n('glk',36.9,1.2,(89,93),60);n('cele',37.05,1,(96,101),56);n('timp',36.9,.9,41,92)
G=dict(piz=1.05,cla=1.5,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.05,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.7,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.7,acc=.28,tpt=.42,solo=.72)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(STOP,18.42),(10.18,10.585),(31.42,31.64)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4,9.2,14,18,18.4,21,21.1,25.7,27.1,27.2,30.1,30.3,34.1,34.3,38.2],[1.05,1.05,1.0,1.0,1.1,1.25,1.25,1.1,1.1,1.1,1.08,1.05,1.1,1.05,.98,1.0]);mu*=au[:,None]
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
for t,g,c in((.35,.34,10),(1.9,.26,6),(9.40,.36,10),(10.68,.40,14),(12.75,.32,8),(13.7,.26,6),(17.0,.34,12),(27.30,.42,20),(28.1,.30,14),(28.95,.38,18),(29.7,.30,10),(30.4,.18,4)):boom(t,g,rng.uniform(-.5,.5),c)
shimmer(0,5.9,.022,60);shimmer(4.1,5.9,.040,60);shimmer(27.2,30.2,.045,120);shimmer(36.8,38,.03,20)
swish(5.95,.45,.05);swish(6.25,.35,.035,.3);thud(8.62,.42);thud(8.64,.2)
toot(9.36,.085);toot(10.66,.095,560);toot(10.92,.07,640);swish(12.55,.4,.05);tick(12.74,.16);tick(13.02,.09)
clink(16.98,.05);pop(21.12,740);pop(23.65,880);pop(23.75,1175);buzz(24.53,.42)
dong(25.84,1318,.22);dong(25.98,1046,.18);swish(25.95,.5,.05)
for k_ in range(3):strike(27.22+k_*1.0,.060)
for k_ in range(6):swish(27.2+k_*.5,.55,.055,(-.5,.5)[k_%2])
m=int(1.3*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,5000)*q**3,25.9,.03)
tick(30.30,.12);shimmer(32.1,34,.012,14)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'2':.158,'4':.165,'6':.180,'8':.172}.get(k,.160));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,5.6),(6,9.2),(9.4,14.2),(14.6,17.7),(18.1,20.5),(20.6,21),(21.2,25.7),(25.8,27.2),(27.2,30.1),(30.3,34),(34.3,37.6))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
