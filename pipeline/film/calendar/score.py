exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=43.5'))
# MUM'S CALENDAR, F major waltz. Twelve celesta notes = twelve presents; the tune gets stuck on one bar while it stays February;
# an orchestra tuning up behind the empty seat; the same waltz, played by the whole orchestra, when both seats are taken
IN.update(solo=40,obo2=68,toy=112,trp=56);[EV.setdefault(k,[]) for k in('solo','obo2','toy','trp')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
F_,Bb,C7,Dm,Gm=(41,(57,60,65)),(46,(58,62,65)),(48,(58,60,64)),(50,(57,62,65)),(43,(58,62,67))
def waltz(t,q,ch,v=76,g=0,h=0):
    b,c=ch;n('piz',t,.3,(b,b+12),v);[n('piz',t+q*k,.16,c,v-20) for k in(1,2)];n('cel',t,q*2.6,b,44+g);n('slow',t,q*3,c,28+g)
    if h:arp('harp',t,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12),q/2,.9,h)
TH=((0,72,.5),(.5,77,.5),(1,81,1),(2,84,1),(3,82,1.5),(4.5,81,.5),(5,79,1),(6,77,.5),(6.5,79,.5),(7,81,1),(8,74,1),(9,79,1.5),(10.5,77,.5),(11,76,1),(12,77,2.6))
# A twelve presents, then the pages fall shut
for k,p in enumerate((65,67,69,70,72,74,76,77,79,81,82,84)):n('cele',.06+k*.172,.5,p+12,78);n('glk',.06+k*.172,.5,p+12,34);n('harp',.06+k*.172,.8,p,60)
waltz(.06,.344,F_,82,6);waltz(1.09,.344,C7,82,8)
for k,p in enumerate((96,93,89,86,84,81,77,74,72,69,65,60)):n('harp',2.16+k*.066,.6,p,76-2*k)
n('piz',3.02,.4,(41,53,65),100);n('timp',3.02,.4,41,70);n('fag',3.36,.14,53,84);n('fag',3.60,.24,48,90);n('piz',3.36,.2,(53,),70);n('piz',3.60,.25,(48,),74)
# B the waltz
q=.355
for i,c in enumerate((F_,Bb,Dm,Gm,C7)):waltz(4.02+i*3*q,q,c,80,4)
mel('cla',4.02,q,TH[:-1],78);mel('flt',4.02+6*q,q,[(o-6,p,d) for o,p,d in TH[7:-1]],56,12);n('glk',6.46,1,(89,93),62);n('glk',7.98,1,(86,91),60)
# C it gets stuck on one bar
n('slow',9.40,1.7,(58,60,64),34);n('cel',9.40,1.7,36,46)
for k in range(4):n('piz',9.42+k*.43,.2,(72,76) if k%2 else (60,64),74-6*k)
q=.27;ST=((0,72,.5),(.5,77,.5),(1,81,.9),(2,84,.9))
for j,(t,i,v,tr) in enumerate(((11.14,'cla',78,0),(11.95,'cla',78,0),(12.76,'toy' if 0 else 'cele',92,0),(13.57,'cele',92,0),(14.36,'fag',84,-24))):
    mel(i,t,q,ST if j<4 else ST[:2],v,tr);n('piz',t,.25,(41,53),84);[n('piz',t+q*k,.14,(57,60,65),62) for k in((1,2) if j<4 else(1,))]
    if j in(2,3):n('glk',t+2*q,.5,96,50);n('flt',t+q,.2,81,50)
# D the pages fly
for k,o in enumerate((.10,.50,.80,1.06)):
    for z in range(5):n('harp',14.82+o+z*.045,.5,(53,57,60,65,69)[z]+k*3,64+4*k);
    n('piz',14.82+o,.2,(41+k*3,53+k*3),80);n('cele',14.82+o+.18,.4,77+k*3,64)
n('trem',14.9,1.5,(60,65,69),36)
# E twenty pounds, and the joke
n('glk',16.62,1.2,(89,94,98),70);n('cele',16.62,1.0,(77,82,86),70);n('slow',16.5,2.35,(58,62,65),36);n('cel',16.5,2.35,46,48)
for t,p in((17.0,74),(17.35,77),(17.7,82),(18.05,81)):n('cla',t,.3,p,62)
for k in range(4):n('piz',18.42+k*.13,.12,(60,61,62,63)[k],66+6*k)
n('fag',19.30,.17,53,96);n('fag',19.50,.17,52,94);n('fag',19.70,.38,(48,),100);n('piz',19.30,.2,(41,53),90);n('piz',19.50,.2,(40,52),88);n('piz',19.70,.35,(36,48,52),96)
# F two tickets: warm, then one violin alone
for t,d,(b,c) in((20.14,.85,Dm),(20.98,.85,Bb),(21.82,1.15,F_)):n('cel',t,d,b,54);n('slow',t,d+.05,c,48);arp('harp',t,(b,c[0],c[1],c[2]),.2,.9,46)
for t,p,d in((20.14,77,.4),(20.55,81,.42),(20.98,82,.8),(21.82,81,.9)):n('solo',t,d,p,66)
n('slow',22.95,1.4,(50,57),26);n('solo',22.75,.5,77,50);n('solo',23.25,.95,74,46);n('pno',24.35,1.4,72,44);n('pno',24.85,1.0,69,36)
# G the orchestra tunes up behind an empty seat
n('obo2',25.50,1.32,69,52);n('vln',25.75,1.05,(57,69),34);n('vln',25.95,.85,(62,64),30);n('cel',25.85,.95,(38,45),40);n('flt',26.15,.6,(69,81),30);n('cla',26.05,.7,69,34)
# H calendars don't ping
n('piz',27.92,.2,(41,53),80);n('piz',28.20,.2,(48,),66)
# I the text
q=.33
for i,c in enumerate((F_,Bb,Gm,C7)):waltz(28.54+i*3*q,q,c,64+3*i,8+4*i,50)
mel('cele',28.54,q,TH[:-1],70);n('vln',30.6,1.9,(70,74),30)
# J wait for it
n('trem',32.50,1.34,(60,64,67),38);n('trem',33.20,.64,(70,72),46)
for k in range(5):n('piz',32.55+k*.25,.12,60+k%2*7,56+4*k)
# K behind it ... two notes for two tickets, and the climb
for z in range(8):n('harp',34.56+z*.045,.6,(53,57,60,65,69,72,77,81)[z],72)
n('glk',34.98,1.2,(89,),92);n('glk',35.36,1.2,(93,),94);n('cele',34.98,1.0,(77,81),86);n('cele',35.36,1.0,(81,84),88)
for i,(t,(b,c)) in enumerate(((34.95,Bb),(35.52,Gm),(36.09,Dm),(36.66,C7))):
    n('cel',t,.6,b,70+9*i);n('slow',t,.6,c,54+12*i);n('vln',t,.6,[x+12 for x in c],50+14*i);n('piz',t,.2,(b,b+12),80);[n('timp',t+z*.285,.25,b if b<49 else b-12,50+12*i) for z in(0,1)]
    if i>1:n('horn',t,.6,c[:2],56+12*i);n('trem',t,.6,[x+12 for x in c[1:]],60+8*i)
for k in range(8):n('timp',36.66+k*.073,.08,48,60+6*k);n('harp',36.66+k*.073,.4,60+(0,4,7,10,12,16,19,22)[k],70)
# L both seats taken: the whole orchestra plays the waltz
q=.319;T0=37.25
for i,(b,c) in enumerate((F_,Bb)):
    t=T0+i*3*q;n('bass',t,q*1.2,b,112);n('cel',t,q*1.2,(b,b+12),104);n('timp',t,.5,b if b<47 else b-5,106)
    for k in(1,2):n('horn',t+k*q,q*.6,c,84);n('slow',t+k*q,q*.7,[x+12 for x in c],88)
    n('cho',t,q*3,c,78);arp('harp',t,(b+12,c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+24),q/2,.9,78)
for i,v,tr in(('vln',112,0),('vln',100,12),('flt',84,12),('trp',70,0)):mel(i,T0,q,TH[:7],v,tr)
n('glk',T0,1,101,60)
# M home
q=.36;T1=39.18
for i,(b,c) in enumerate((Dm,Gm,C7)):
    t=T1+i*3*q;waltz(t,q,(b,c),74,22);n('vln',t,q*3,[x+12 for x in c],52);n('horn',t,q*2.6,c[:2],44)
mel('vln',T1,q,((0,81,1),(1,77,1),(2,74,1),(3,79,1.5),(4.5,77,.5),(5,76,1),(6,72,1),(7,79,1),(8,76,1)),70);mel('cla',T1,q,((0,81,1),(1,77,1),(2,74,1),(3,79,1.5),(4.5,77,.5),(5,76,1),(6,72,1),(7,79,1),(8,76,1)),56)
n('cel',42.44,1.0,(41,53),84);n('slow',42.44,1.0,(57,60,65,69),70);n('vln',42.44,1.0,(77,81),72);n('piz',42.44,.4,(41,53,65),96);n('glk',42.44,1,(89,),70);arp('harp',42.44,(53,57,60,65,69,72,77),.07,.9,74)
G=dict(obo2=.8,toy=.6,trp=.5,piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(3.86,3.99),(25.36,25.46),(26.80,27.90)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3,4,9.3,11,14.4,16.4,20,20.2,22.7,25.3,25.5,26.8,28.5,32.4,34.5,35,37.2,37.3,39.1,39.3,43.5],[1.05,1.05,1,1,1.05,1.1,1.05,1.0,1.1,1.1,1.0,.75,.75,1.05,1.05,1.0,1.1,1.35,1.42,1.42,1.0,1.0]);mu*=au[:,None]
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
for k_ in range(5):paper(.1+k_*.42,.34,.045,rng.uniform(-.5,.5))
for k_ in range(9):paper(2.16+k_*.09,.16,.11+.006*k_,rng.uniform(-.4,.4));tock(2.22+k_*.09,.05)
thud(3.0,.55)
for k_ in range(6):paper(4.0+k_*.38,.34,.05,rng.uniform(-.5,.5),2200)
paper(7.90,.52,.20);tock(8.42,.16);munch(9.30)
for k_ in range(4):tick(9.6+k_*.42,.07)
swish(11.10,.16,.10);swish(12.72,.16,.10);swish(14.32,.16,.10);toot(12.80,.055)
for o in(.10,.50,.80,1.06):paper(14.82+o,.34,.20,rng.uniform(-.3,.3));tock(14.82+o+.26,.12)
coin(16.62,.045);paper(18.92,.36,.24,.4);tock(19.26,.20);thud(19.28,.42)
for k_ in range(3):m=int(.10*sr);w_=np.linspace(0,1,m);add(bp(rng.normal(size=m),2200,7000)*np.sin(np.pi*w_),19.27+k_*.12,.05)
paper(20.12,.45,.20);tock(20.55,.16)
m=int(1.38*sr);w_=np.arange(m)/sr;add(bp(rng.normal(size=m),180,900)*np.minimum(1,np.minimum(w_/.15,(1.38-w_)/.02)),25.42,.030)   # a full hall, murmuring
for k_ in range(3):tick(26.95+k_*.5,.16)
pop(28.66,740);pop(31.05,880);pop(31.16,1175);buzz(33.86,.46);dong(33.87,1318,.30);dong(34.02,1046,.24)
paper(34.55,.50,.22);tock(35.04,.18)
shimmer(37.25,39.0,.03,40)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.15
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'2':.162,'3':.166,'4':.165,'5':.160,'6':.170,'7':.180,'8':.168}.get(k,.162));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3),(4,9.3),(9.4,11.1),(11.2,14.8),(14.8,16.4),(16.5,20),(20.2,25.3),(25.5,26.8),(26.9,28.5),(28.6,32.4),(32.5,34.4),(34.6,37.2),(37.3,39.1),(39.2,43))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
