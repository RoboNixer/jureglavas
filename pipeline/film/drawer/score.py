exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=43.2'))
# THE DRAWER, G major. A little motif that grows by one note whenever something grows; the drawer itself is the drum; the whole orchestra opens with the tulips
IN.update(solo=40,trp=56,mar=12);[EV.setdefault(k,[]) for k in('solo','trp','mar')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,p+tr,v)
G_,C_,Am,D7,Em,B7=(43,(59,62,67)),(48,(60,64,67)),(45,(60,64,69)),(50,(60,62,66)),(40,(59,64,67)),(47,(57,63,66))
TH=((0,74,.5),(.5,79,1),(1.5,81,.5),(2,83,1),(3,86,1),(4,88,1.5),(5.5,86,.5),(6,84,1),(7,81,1),(8,84,1),(9,83,.5),(9.5,81,.5),(10,78,1),(11,81,1),(12,79,2.5))
def oom(t,q,ch,v=72,beats=4):
    b,c=ch
    for k in range(beats):
        if k%2==0:n('piz',t+k*q,.2,(b if k%4==0 else b+7,),v+8)
        else:n('piz',t+k*q,.14,c,v-14)
# A one sprout, then the whole palm: harp climbs, strings swell
n('cele',.04,.8,79,70);n('cele',.34,.6,81,62)
CL=[43,50,55,59,62,67,71,74,79,83,86,91]
for k,p in enumerate(CL):n('harp',.45+k*.11,1.0,p,58+3*k)
for t,(b,c),v in((.45,G_,40),(1.35,C_,56),(2.05,D7,66),(2.75,G_,76)):n('cel',t,.95,b,v);n('slow',t,.95,c,v);n('vln',t,.95,[x+12 for x in c],v-8)
for k in range(10):n('mar',.6+k*.215,.2,(67,71,74,79,83,86,88,86,83,86)[k],58+2*k)
n('horn',2.75,1.3,(55,62),60);n('glk',2.75,1.2,(91,95),58);n('flt',2.2,.12,86,60);n('flt',2.33,.12,88,60);n('flt',2.46,.12,90,60);n('flt',2.6,.6,91,66);n('timp',2.75,.6,43,64)
n('slow',3.7,1.3,G_[1],40);n('cel',3.7,1.3,43,46);mel('cla',3.2,.40,((0,83,.5),(.5,81,.5),(1,79,1),(2,74,1)),58)
# A2 my drawer: caught
n('fag',5.60,.16,55,92);n('fag',5.84,.16,54,88);n('fag',6.08,.16,52,86);n('fag',6.32,.5,47,96);n('piz',5.60,.2,(43,55),80);n('piz',6.32,.3,(47,59,63),88)
# B month by month: one more instrument every time the drawer opens
q=.42
for k,c in enumerate((G_,Em,C_,D7)):oom(7.30+k*2*q,q,c,70,2)
mel('cla',7.30,q,((0,74,.5),(.5,79,1),(1.5,81,.5),(2,83,1),(3,79,1),(4,76,1),(5,79,1),(6,78,1.6)),70)
for k,c in enumerate((G_,Em)):oom(10.86+k*2*.36,.36,c,72,2)
mel('cla',10.86,.36,((0,74,.5),(.5,79,1),(1.5,83,.5),(2,81,1),(3,79,.8)),72);mel('mar',10.86,.36,((0,86,.5),(.5,91,1),(1.5,95,.5),(2,93,1),(3,91,.8)),58)
oom(12.44,.33,C_,74,4);mel('flt',12.44,.33,((0,84,.5),(.5,88,1),(1.5,86,.5),(2,84,.8)),66);mel('cla',12.44,.33,((0,72,.5),(.5,76,1),(1.5,74,.5),(2,72,.8)),70);mel('mar',12.44,.33,((0,84,.5),(.5,88,1),(1.5,86,.5),(2,84,.8)),62)
for k,c in enumerate((D7,G_)):oom(13.98+k*2*.36,.36,c,78,2)
mel('flt',13.98,.36,((0,86,.5),(.5,90,.5),(1,93,1),(2,91,1)),68);mel('mar',13.98,.36,((0,74,.5),(.5,78,.5),(1,81,1),(2,79,1)),66);n('fag',14.70,.16,55,90);n('fag',14.88,.16,50,88);n('fag',15.06,.40,43,98);n('piz',15.06,.3,(43,55,59),92);n('glk',15.06,.6,91,50)
# C Christmas Day: warm and tidy, then somebody has to answer
for t,c in((15.70,C_),(16.55,G_)):arp('harp',t,(c[0]+12,c[1][0],c[1][1],c[1][2]),.2,1.0,48);n('slow',t,.85,c[1],42);n('cel',t,.85,c[0],50)
for t,p in((15.70,88),(16.12,91),(16.55,86),(16.97,83)):n('cele',t,.8,p,66);n('bell',t,.8,p-12,34)
n('trem',17.36,.42,(60,63,66),46);n('piz',17.36,.2,(38,50),70)
n('fag',19.30,.20,48,84);n('fag',19.54,.55,47,92);n('piz',19.54,.3,(35,47),80)
# D in the bag: they have started without me
for k,p in enumerate((79,)):n('cele',20.10,.8,p,56)
for k,p in enumerate((79,81)):n('cele',20.60+k*.16,.7,p,60)
for k,p in enumerate((79,81,83)):n('cele',21.15+k*.15,.7,p,66)
for k,p in enumerate((79,81,83,86,91)):n('cele',21.78+k*.13,.8,p,72);n('harp',21.78+k*.13,1.0,p-12,58)
n('slow',20.1,2.6,(59,62),34);n('slow',21.7,1.0,(64,67),40);n('cel',20.1,2.6,43,44);n('flt',22.15,.5,91,50)
# E the text
q=.385
for k,c in enumerate((G_,C_,D7)):oom(22.78+k*4*q,q,c,66,4)
mel('cla',22.78,q,TH[:-2],72);mel('cele',22.78,q,[z for z in TH[:-1] if z[0]%2==0],54,0);n('slow',24.3,3.0,(60,64),30);n('cel',24.3,3.0,48,40)
# F Sunday morning, outside
n('slow',27.40,1.9,G_[1],48);n('cel',27.40,1.9,43,54);mel('flt',27.44,.36,((0,74,.5),(.5,79,1),(1.5,81,.5),(2,83,1),(3,86,1.4)),72);arp('harp',27.4,(55,59,62,67,71,74),.12,1.0,56)
n('trem',28.75,.62,(66,69,72),44)
n('glk',29.42,1.2,(91,),72)
# G into the soil: a note for every bulb
for k in range(11):n('piz',30.62+k*.075+.12,.12,(79,76,74,71,69,67,64,62,59,57,55)[k],70+2*k)
n('fag',30.55,.14,50,76);n('fag',31.0,.14,50,74);n('piz',31.55,.3,(38,50),88)
# H and up they come
for z in range(20):n('timp',31.75+z*.078,.07,50 if z<10 else 43,40+4*z)
for k,(t,(b,c)) in enumerate(((31.75,D7),(32.15,Em),(32.55,C_),(32.93,D7))):
    n('cel',t,.42,b,70+10*k);n('slow',t,.42,c,58+13*k);n('trem',t,.42,[x+12 for x in c],56+12*k);n('horn',t,.42,c[:2],50+14*k)
for k in range(20):n('harp',31.78+k*.077,.6,(50,54,57,60,62,66,69,72,74,78,81,84,86,90,93,96,93,96,98,102)[k],54+3*k);n('cele',31.78+k*.077,.4,(74,76,78,79,81,83,84,86,88,90,91,93,95,96,98,100,98,100,102,103)[k],46+3*k)
q=.44;T0=33.32
for i,(b,c) in enumerate((G_,G_)):
    t=T0+i*2*q;n('bass',t,2*q,b if i==0 else b+7,112);n('cel',t,2*q,(b,b+12),104);n('timp',t,.6,43,112-20*i);n('horn',t,2*q,(59,62,67),92);n('slow',t,2*q,[x+12 for x in c],96);n('cho',t,2*q,(67,71,74),84)
for i,v,tr in(('vln',116,0),('vln',104,12),('flt',88,12),('trp',84,0),('glk',70,12)):mel(i,T0,q,TH[:5],v,tr)
arp('harp',T0,(55,59,62,67,71,74,79,83,86,83,79,74,71,74,79,83),q/4,.7,80)
# I Gran's phone: the same tune, small again
t=35.08;n('cel',t,1.7,48,70);n('slow',t,1.7,C_[1],56);mel('cla',t,q,[(o-4,p,d) for o,p,d in TH[5:9]],76);mel('flt',t,q,[(o-4,p,d) for o,p,d in TH[5:9]],54,0);oom(t,q,C_,70,4);n('slow',36.84,.6,D7[1],54);n('cel',36.84,.6,50,64);n('vln',36.84,.6,(78,84),46)
# J home
q=.45;T1=37.45
for t,ch,b_ in((T1,G_,4),(T1+1.8,C_,4),(T1+3.6,D7,2)):oom(t,q,ch,72,b_);n('slow',t,q*b_,ch[1],50);n('cel',t,q*b_,ch[0],62);n('horn',t,q*b_,ch[1][:2],42);arp('harp',t,(ch[0]+12,)+ch[1]+tuple(x+12 for x in ch[1]),q/2,.9,50)
mel('vln',T1,q,TH[:9],66);mel('cla',T1,q,TH[:9],58);mel('vln',T1+3.6,q,((0,84,.5),(.5,83,.5),(1,81,.5),(1.5,78,.5)),70)
F0=T1+3.6+2*q;n('bass',F0,1.1,43,92);n('cel',F0,1.1,(43,55),88);n('slow',F0,1.15,(59,62,67,71),76);n('vln',F0,1.15,(79,83),76);n('piz',F0,.4,(43,55,67),98);n('timp',F0,.7,43,80);arp('harp',F0,(55,59,62,67,71,74,79,83,86,91),.06,.9,78);n('glk',F0+.5,.6,(91,95),70)
G=dict(piz=1.05,cla=1.3,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.60,slow=.52,cel=.75,cho=.5,harp=.85,horn=.55,trem=.6,bell=.4,cele=.75,bass=.6,timp=.9,trp=.45,solo=.7,mar=.9)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(17.78,18.4),(29.32,29.42)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.4,4400,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.12*sr))
mu=dry+.40*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,5,7.2,15.5,15.7,17.8,19.2,20,22.7,27.3,29.4,30.4,31.7,33.2,33.35,35.0,35.15,37.4,41.9,43.2],[1.1,1.0,1.05,1.05,1.0,1.0,1.0,1.1,1.05,1.05,1.0,1.0,1.0,1.05,1.12,1.12,.92,.95,1.1,1.1]);mu*=au[:,None]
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
def paper(t0,d,g,pan=0,lo=1400):   # a stiff sheet of paper turning over
    m=int(d*sr);q=np.linspace(0,1,m);cr=np.repeat(rng.random(m//260+1),260)[:m]**3;add(bp(rng.normal(size=m),lo,8500,1)*(np.sin(np.pi*q**.7)**2*.6+cr*np.sin(np.pi*q)*.9),t0,g,pan)
def munch(t):
    for k in range(3):m=int(.07*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),900,5200)*np.exp(-q*45)*(rng.random(m)>.5),t+k*.13,.16*(1-.2*k))
def coin(t,g):
    for d,a in((0,1),(.09,.8)):
        m=int(.7*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*2093*(1.335 if d else 1)*q)+.4*np.sin(2*np.pi*4186*(1.335 if d else 1)*q))*np.exp(-q*8),t+d,g*a,.1)

def slide(t0,d,g,open_=True):   # a wooden drawer running on its rails
    m=int(d*sr);q=np.linspace(0,1,m);w=np.arange(m)/sr;f=np.sin(np.pi*q**(.6 if open_ else 1.3))**.8;x=bp(rng.normal(size=m),180,1500,1)*.9+bp(rng.normal(size=m),1800,5200,1)*.25;x*=1+.55*np.sin(2*np.pi*(34*w+20*w*w));add(x*f,t0,g,-.05)
def knock(t,g,f=1.0):   # it hits the stop
    m=int(.22*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(118*f*q+1.2*(1-np.exp(-q*60))))*np.exp(-q*26)+.6*np.sin(2*np.pi*410*f*q)*np.exp(-q*55)+.4*bp(rng.normal(size=m),500,3800)*np.exp(-q*85),t,g)
def junk(t,k,g):   # the things in it roll about
    for _ in range(k):
        u=t+rng.exponential(.10);m=int(.10*sr);q=np.arange(m)/sr;f=rng.choice([780,1150,1700,2400,3300,4300])*rng.uniform(.9,1.1);add((np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*f*2.3*q))*np.exp(-q*rng.uniform(45,110)),u,g*rng.uniform(.2,1),rng.uniform(-.4,.4))
def bird(t0,k,g,f=3400,pan=.3):
    for j in range(k):m=int(.11*sr);w=np.arange(m)/sr;fr=f+900*np.sin(2*np.pi*(9+j)*w)+rng.uniform(-300,300);add(np.sin(2*np.pi*np.cumsum(fr)/sr)*np.sin(np.pi*w/.11)**2,t0+j*.15,g,pan)
def stretch(t0,d,g,f0,f1):   # something green pushing up
    m=int(d*sr);q=np.linspace(0,1,m);fr=f0*(f1/f0)**q;p=2*np.pi*np.cumsum(fr)/sr;add(bp(np.sin(p)*(.6+.4*np.sin(2*np.pi*31*q*d))+.35*rng.normal(size=m),150,3500)*np.sin(np.pi*q)**.7,t0,g)
def plop(t,f,g):m=int(.09*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(f*q+f*3.2*q*q))*np.exp(-q*38),t,g,rng.uniform(-.4,.4))
slide(.0,.42,.20);knock(.40,.30);stretch(.45,1.0,.06,160,620);stretch(1.3,1.1,.05,220,900)
for k_ in range(9):swish(1.0+k_*.24,.30,.05,rng.uniform(-.5,.5))
slide(5.08,.5,.26);knock(5.56,.34);junk(5.30,16,.05);junk(5.58,12,.05)
swish(7.36,.34,.10);thud(7.76,.42);paper(7.74,.22,.16);junk(7.78,3,.03)
slide(10.20,.32,.24,False);knock(10.52,.42,.9)
for i_,(a_,b_,c_,d_) in enumerate(((10.82,11.12,12.02,12.28),(12.40,12.64,13.36,13.58),(13.70,13.96,0,0))):
    slide(a_,b_-a_,.24);knock(b_,.32,1.05);junk(a_+.12,6+7*i_,.045);junk(b_,5+6*i_,.045)
    if c_:slide(c_,d_-c_,.24,False);knock(d_,.40,.9);junk(d_,5+5*i_,.04)
junk(14.75,8,.035)
pop(15.75,740);pop(18.43,660)
paper(20.05,.40,.14)
for t_,f_ in((20.95,300),(21.35,360),(21.75,430)):stretch(t_,.45,.035,f_,f_*2.2)
pop(22.95,740);pop(25.75,880);pop(25.86,1175)
bird(27.45,4,.030);bird(28.35,3,.024,3900,-.4);bird(30.55,3,.022,3600,.4);bird(35.2,4,.022,3300,-.5);bird(38.4,3,.016,3700,.5)
buzz(29.40,.46);dong(29.41,1175,.34);dong(29.56,1568,.28)
for k_ in range(11):plop(30.74+k_*.075,150+12*k_,.16)
for k_ in range(24):plop(31.8+k_*.075+rng.uniform(0,.03),420+38*k_,.045)
stretch(31.8,1.5,.05,140,700)
for k_ in range(26):plop(33.25+rng.uniform(0,1.1),rng.uniform(700,1500),.03)
shimmer(33.32,35.0,.03,44)
buzz(35.36,.34);dong(35.37,1175,.22);dong(35.50,1568,.18);clink(36.6,.025)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.15
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.168,'2':.165,'3':.165,'4':.166,'5':.178,'6':.168}.get(k,.162));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.76*np.clip(e/.035,0,1)
y=vo+mu*.68*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,5),(5,7),(7.2,15.5),(15.6,17.7),(18.4,20),(20,22.7),(22.8,27.3),(27.4,30.4),(30.5,33),(33.3,35),(35.1,37.4),(37.5,43))})

M_=mu*.68*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
