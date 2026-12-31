exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=46.5'))
# GRAN'S TUBS, C major. Five notes (G E F D C) = 'bring me my tub back, love': everybody plays them, every month one step higher; alone on the piano she never gets to the last one; at the end the glockenspiel asks again
IN.update(acc=21,trp=56,solo=40,mar=12);[EV.setdefault(k,[]) for k in('acc','trp','solo','mar')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.94,p+tr,v)
C_,Am,Dm,G7,F_,Em,E7=(48,(60,64,67)),(45,(60,64,69)),(50,(57,62,65)),(43,(59,62,65)),(41,(60,65,69)),(40,(59,64,67)),(40,(56,62,64))
MO=((0,79,.5),(.5,76,.5),(1,77,.5),(1.5,74,.5),(2,72,1.6))
def oom(t,q,ch,v=72,beats=4,acc=0,tr=0):
    b,c=ch;c=[x+tr for x in c]
    for k in range(beats):
        if k%2==0:n('piz',t+k*q,.2,(b+tr if k%4==0 else b+7+tr,),v+8)
        else:
            n('piz',t+k*q,.13,c,v-12)
            if acc:n('acc',t+k*q,.13,c,acc)
# A the bottle: sly
q=.40
for k,c in enumerate((C_,Am)):oom(.02+k*4*q,q,c,74,4,58)
mel('cla',.02,q,MO,80);mel('cla',.02+4*q,q,((0,76,.5),(.5,72,.5),(1,74,.5),(1.5,71,.5),(2,69,.9)),76);mel('fag',.02+3*q,q,((0,55,.4),(.5,57,.4)),78)
n('piz',3.57,.3,(43,55,59,62),92);n('fag',3.57,.3,43,96);n('cele',3.95,.6,83,56);n('cele',4.15,.6,86,56);n('cele',4.35,.8,91,60)
for k in range(9):n('piz',5.10+k*.20,.11,(48,49,50,51,52,53,54,55,56)[k],66+3*k);n('piz',5.20+k*.20,.09,(60,61,62,63,64,65,66,67,68)[k],54+4*k)
n('trem',5.9,.98,(62,65,68,71),56);n('timp',6.45,.42,43,54);[n('timp',6.45+k*.06,.06,43,40+7*k) for k in range(7)]
# B Sundays: a polite little foxtrot
T=8.18;q=.40
for k,c in enumerate((C_,Am,Dm,G7)):oom(T+k*4*q,q,c,70,4,54);n('slow',T+k*4*q,4*q,c[1],30+4*k)
mel('cla',T,q,((0,72,1),(1,76,1),(2,79,1.5),(3.5,81,.5),(4,79,.5),(4.5,76,.5),(5,77,.5),(5.5,74,.5),(6,72,1.6),(8,74,1),(9,77,1),(10,81,1.5),(11.5,79,.5)),74)
mel('obo',12.97,.36,MO,82);mel('flt',12.97,.36,MO,66,12)
n('fag',14.62,.18,55,86);n('fag',14.90,.18,54,84);n('fag',15.18,.18,53,82);n('fag',15.56,.5,48,96);n('piz',15.56,.3,(36,48),92)
# C month by month, one step higher every time, one more player
for t0,t1,tr,ins in((15.97,17.88,0,('cla',)),(17.92,19.33,2,('cla','flt')),(19.37,21.36,4,('cla','flt','acc')),(21.40,23.40,5,('cla','vln','trp','glk'))):
    q=(t1-t0)/5;oom(t0+.04,q,C_,74,3,60,tr);oom(t0+.04+3*q,q,G7,74,2,60,tr)
    for i in ins:mel(i,t0+.04,q,MO,{'cla':80,'flt':64,'acc':66,'vln':72,'trp':60,'glk':44}[i],tr+(12 if i in('flt','glk') else 0))
# the fish: a lounge at sea
arp('harp',23.48,(53,60,65,69,72,76,81,84,81,76,72,69),.085,1.1,60);n('slow',23.48,1.7,(65,69,72,76),46);n('cel',23.48,1.7,(41,53),52);mel('cele',23.60,.30,((0,84,1),(1,81,.5),(1.5,83,.5),(2,81,.5),(2.5,79,.5),(3,77,1.8)),66)
# D her cupboard: the five notes on a piano, but the last one doesn't come
n('pno',25.55,2.2,(45,52),40);mel('pno',26.10,.62,((0,79,1),(1,76,1),(2,77,1),(3,74,2.6)),52);n('slow',25.6,2.6,(57,60,64),20)
n('pno',28.75,1.8,(41,48,57),34);n('pno',29.35,1.3,(76,),40);n('slow',28.75,1.7,(57,60,65),22)
# E somebody has a plan
T=30.76;q=.415
for k,c in enumerate((F_,G7,C_)):
    n('piz',T+k*4*q,.3,c[0]+12,70);arp('harp',T+k*4*q,(c[1][0],c[1][1],c[1][2],c[1][0]+12,c[1][2],c[1][1],c[1][2],c[1][1]),q/2,.7,50);n('slow',T+k*4*q,4*q,c[1],34);n('cel',T+k*4*q,4*q,c[0],46)
mel('cla',T,q,((0,77,1),(1,81,1),(2,84,1.5),(3.5,83,.5),(4,79,1),(5,77,1),(6,74,1.6)),70);mel('cla',T+8*q,q,MO,76);mel('cele',T+8*q,q,MO,58,12)
n('trem',35.86,1.28,(62,65,71),50);n('cel',35.86,1.28,43,56);[n('timp',36.6+k*.075,.07,43,38+7*k) for k in range(8)];[n('harp',36.62+k*.05,.5,(55,59,62,65,67,71,74,77,79,83)[k],56+3*k) for k in range(10)]
# F the tower: a march, a step on every beat
T=37.38;q=.37
for k in range(6):
    b,c=(C_,G7,C_,F_,G7,C_)[k];n('bass',T+k*q,.2,b if k%2==0 else b+7,100);n('horn',T+(k+.5)*q,.13,c,80);n('piz',T+(k+.5)*q,.13,c,84);n('timp',T+k*q,.2,48 if k%2==0 else 43,74)
for i,v,tr in(('trp',84,-12),('cla',76,0),('flt',62,12),('vln',74,0)):mel(i,T,q,MO,v,tr);mel(i,T+3*q,q,((0,76,.5),(.5,77,.5),(1,79,.5),(1.5,83,.5),(2,86,.8)),v,tr)
n('trem',39.0,.55,(71,74,77),60)
# G do you know what she did?
for k in range(5):n('piz',39.72+k*.21,.12,(48,50,52,53,55)[k],70+3*k)
[n('timp',40.50+k*.06,.06,43,36+8*k) for k in range(8)];n('trem',40.45,.52,(65,71,74,77),60)
# H SHE FILLED THEM
T=41.02;q=.30
for t,(b,c),d in((T,C_,.6),(T+2*q,F_,.6),(T+4*q,G7,.3)):
    n('bass',t,d,b,112);n('cel',t,d,(b,b+12),104);n('horn',t,d,c,92);n('slow',t,d,[x+12 for x in c],96);n('cho',t,d,[x+12 for x in c],88);n('trp',t,d,c,84);n('timp',t,.5,48,104)
for i,v,tr in(('vln',112,0),('flt',84,12),('trp',92,0),('glk',60,12)):mel(i,T,q,((0,79,.5),(.5,76,.5),(1,77,.5),(1.5,74,.5),(2,81,1),(3,79,1),(4,83,.9)),v,tr)
arp('harp',T,(48,55,60,64,67,72,76,79,84,88,91,96),.045,.9,86)
# I now bring them back: small again
T=42.62;q=.42
for k,c in enumerate((C_,F_,G7)):n('piz',T+k*2*q,.3,c[0],72);n('piz',T+(k*2+1)*q,.14,c[1],58);n('slow',T+k*2*q,2*q,c[1],38);n('cel',T+k*2*q,2*q,c[0],48);n('acc',T+(k*2+1)*q,.14,c[1],44)
mel('solo',T,q,((0,76,1),(1,79,1),(2,81,1.5),(3.5,79,.5),(4,77,1),(5,74,1)),74)
n('slow',T+6*q,1.3,(60,64,67),46);n('cel',T+6*q,1.3,(48,55),56);n('piz',T+6*q,.4,(48,60,64),82);n('solo',T+6*q,.9,72,70)
mel('glk',45.30,.17,((0,91,1),(1,88,1),(2,89,1),(3,86,1),(4,84,3)),66);mel('cele',45.30,.17,((0,79,1),(1,76,1),(2,77,1),(3,74,1),(4,72,3)),70);n('piz',45.98,.4,(48,60,64,67),84)

G=dict(piz=1.05,cla=1.3,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.60,slow=.52,cel=.75,cho=.5,harp=.85,horn=.55,trem=.6,bell=.4,cele=.75,bass=.6,timp=.9,trp=.45,solo=.7,mar=.8,acc=.42)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(5.00,5.10),(6.90,8.17),(15.85,15.96),(25.22,25.54),(42.35,42.60)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.4,4400,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.12*sr))
mu=dry+.40*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3.5,5,6.9,8.1,14.5,16,23.4,25.2,25.6,30.4,30.8,35.8,37.2,37.4,39.45,40.9,41.02,41.30,42.02,42.6,43.8,45.3,46.5],[1.0,.95,1.1,1.25,1.0,1.0,1.05,1.1,1.05,1.25,1.25,1.0,1.0,1.0,.72,.90,.85,1.7,.50,1.35,1.0,.95,1.25,1.25]);mu*=au[:,None]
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

def creak(t0,d,g,f0=180,f1=330):
    m=int(d*sr);q=np.linspace(0,1,m);fr=f0+(f1-f0)*q+22*np.sin(q*19);p=np.cumsum(fr)/sr;x=((p*1.0)%1<.10).astype(float)-.1;add(bp(x,300,3600)*np.sin(np.pi*q)**.5*(.6+.4*np.sin(q*37)),t0,g,-.1)
def tub(t,g,f=1,pan=0):   # empty plastic box on something hard: hollow, short, a little buzz of the lid
    m=int(.13*sr);w=np.arange(m)/sr;f0=f*rng.uniform(290,430);x=np.sin(2*np.pi*f0*w)*np.exp(-w*42)+.7*np.sin(2*np.pi*f0*2.31*w)*np.exp(-w*60)+.45*np.sin(2*np.pi*f0*4.1*w)*np.exp(-w*95)+.55*bp(rng.normal(size=m),700,5200)*np.exp(-w*85);add(x,t,g,pan)
def liquid(t0,t1,g,f0=300,f1=640):   # soup into a bowl: a round gurgle that gets higher as it fills
    m=int((t1-t0)*sr);w=np.arange(m)/sr;e=np.minimum(1,np.minimum(w/.05,(t1-t0-w)/.08));add(bp(rng.normal(size=m),350,2100,1)*e*(.7+.3*np.sin(2*np.pi*5.2*w)*np.sin(2*np.pi*1.7*w)),t0,g*.30)
    for _ in range(int((t1-t0)*30)):
        u=rng.uniform(0,t1-t0-.12);k=int(rng.uniform(.05,.10)*sr);z=np.arange(k)/sr;f=(f0+(f1-f0)*u/(t1-t0))*rng.uniform(.7,1.7);add(np.sin(2*np.pi*(f*z+f*2.4*z*z))*np.sin(np.pi*z/(k/sr))**1.5,t0+u,g*rng.uniform(.25,.8),rng.uniform(-.25,.25))
def glugs(t0,t1,g,per=.24):   # air going back into the bottle
    for t in np.arange(t0,t1,per):m=int(.15*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(112*w+420*w*w))*np.sin(np.pi*w/.15)**1.3,t+rng.uniform(-.02,.02),g*rng.uniform(.6,1))
def lidspin(t0,d,g):   # a lid that spins itself to rest
    t=0;k=.085
    while t<d:tub(t0+t,g*(1-t/d)**.8,1.5,.25);t+=k;k=max(.016,k*.90)
def squeak(t,g):m=int(.22*sr);w=np.arange(m)/sr;f=1250+900*np.sin(np.pi*w/.22);add((np.sin(2*np.pi*np.cumsum(f)/sr)+.4*np.sin(4*np.pi*np.cumsum(f)/sr))*np.sin(np.pi*w/.22)**.8,t,g,-.2)
def boot(t,g):thud(t,g);m=int(.09*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),200,1500)*np.exp(-w*45),t,g*.6)
liquid(0,3.44,.22);glugs(.05,3.40,.12)
thud(3.58,.50);knock(3.59,.22,.6);clink(3.60,.05);squeak(3.80,.018)
# the cupboard can't hold it any longer
for t_,g_ in((5.08,.05),(5.46,.09),(6.36,.10)):thud(t_,g_*2.5);[tub(t_+.02*k+rng.uniform(0,.03),g_*rng.uniform(.4,1)) for k in range(5)]
creak(5.15,.70,.05) if creak.__code__.co_argcount==3 else creak(5.15,.70,.05,90,140)
stretch(6.08,.80,.10,150,420)
for k in range(26):tub(6.02+.88*(k/26)**.8,.02+.004*k,1.3,rng.uniform(-.3,.3))
m=int(.16*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),900,8000)*np.exp(-w*90)+np.sin(2*np.pi*(210*w+900*w*w))*np.exp(-w*22)*.9,6.92,.75)   # snap
knock(6.99,.55,.8);thud(7.00,.60);swish(6.95,.5,.16)
R2=np.random.default_rng(11)
for k in range(150):u=7.06+abs(R2.gamma(3.0,.115));tub(u,.34*R2.uniform(.25,1)*np.exp(-max(0,u-7.35)*1.9),R2.uniform(.7,1.7),R2.uniform(-.6,.6))
for t_,g_ in((7.22,.45),(7.34,.55),(7.46,.40),(7.60,.28)):thud(t_,g_)
tub(8.02,.40,.9);tub(8.10,.20,1.1);lidspin(8.18,1.15,.15)
def put(t,g=.30,f=.75):thud(t+.13,g);tub(t+.13,g*.75,f)
for t_ in(8.14,10.10,10.62,11.02,11.40,11.78,12.14,12.46):put(t_)
for t_ in(8.70,12.95,13.62,14.0):paper(t_,.16,.20)
creak(14.95,.35,.03) if creak.__code__.co_argcount==3 else creak(14.95,.35,.03,120,90)
knock(15.27,.45,.8);[tub(15.29+.03*k,.10) for k in range(5)];knock(15.40,.20,.9);stretch(15.44,.10,.10,200,420);tock(15.56,.55,1.2)
thud(16.10,.40);clink(16.10,.10)
thud(18.05,.42);clink(18.05,.05);knock(18.05,.25,1.3);[tock(18.30+.075*k+rng.uniform(0,.02),.09,1.6+.1*(k%2)) for k in range(13)]
thud(19.50,.42);clink(19.50,.12);plop(19.56,180,.18)
thud(21.53,.55);clink(21.53,.07);plop(21.58,120,.30);plop(21.66,160,.2);paper(22.44,.16,.22);tock(22.60,.18,1.4)
liquid(23.48,25.2,.12,260,420);squeak(23.95,.05);[plop(t_,f_,.12) for t_,f_ in((24.3,420),(24.62,520),(24.95,470))]
knock(25.30,.20,1.2)
creak(25.36,1.05,.10) if creak.__code__.co_argcount==3 else creak(25.36,1.05,.10,150,260)
m=int(5.0*sr);add(bp(rng.normal(size=m),60,240)*np.minimum(1,np.arange(m)/sr/.4),25.4,.018)
for k,t_ in enumerate(np.arange(26.0,30.4,1.0)):tick(t_,.06);tock(t_+.5,.03,1.2)
pop(30.80,740);pop(33.90,880);pop(34.01,1175)
buzz(36.55,.42);dong(36.56,1175,.34);dong(36.72,1568,.28)
knock(37.22,.50,.9);creak(37.24,.35,.05) if creak.__code__.co_argcount==3 else creak(37.24,.35,.05,200,300)
for k in range(5):boot(37.38+.185+k*.37,.24);[tub(37.38+.20+k*.37+rng.uniform(0,.12),.07,1.2,rng.uniform(-.4,.4)) for _ in range(6)]
[tub(39.12+k*.045,.10*(1-k/12),1.3) for k in range(11)]
for t_,g_,p_,c_ in((39.75,.10,-.4,5),(40.35,.08,.5,4),(41.10,.14,.3,8),(42.05,.12,-.5,8),(43.3,.10,.4,8),(44.2,.12,-.3,10),(45.0,.09,.5,8)):boom(t_,g_*1.6,p_,c_)
m=int(.12*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),150,1400)*np.sin(np.pi*w/.12)**.6,40.95,.40);thud(40.99,.30);clink(41.2,.05)
m=int(5.0*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*50*w)+.5*np.sin(2*np.pi*100*w)+.2*np.sin(2*np.pi*150*w))*np.minimum(1,w/.2),41.05,.018)
stretch(41.52,.40,.05,220,330);tub(42.12,.28,.9);tock(42.13,.2,1)
paper(42.22,.18,.30);tock(42.42,.32,1.3)

fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.04
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'5':.176,'7':.208,'8':.212,'1':.176}.get(k,.168));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.76*np.clip(e/.035,0,1)
y=vo+mu*.66*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3.4),(3.5,5),(5,6.9),(6.95,8),(8.2,14.4),(16,23.4),(23.5,25.2),(25.4,30.4),(30.7,35.6),(37.3,39.5),(41,42.3),(42.6,46))})

M_=mu*.66*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
