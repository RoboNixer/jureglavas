exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=44.2'))
# THE CAT WHO TELLS THE TIME: a tiptoe tune in A minor for the cat, a jig in G for London; at midnight the whole orchestra plays the cat the jig
IN.update(solo=40,obo2=68,toy=112,trp=56,acc=21,whi=78,mbx=10,tba=58);[EV.setdefault(k,[]) for k in('solo','obo2','toy','trp','acc','whi','mbx','tba')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
def tip(t,q,ps,v=80,tr=0,cl=0,low=1):   # tiptoe: pizzicato and bassoon, one step per eighth
    for k,p in enumerate(ps):
        n('piz',t+k*q,q*.5,(p+tr,p+tr+12),v+(8 if k==0 else 0))
        if low:n('fag',t+k*q,q*.45,p+tr-12+(12 if p+tr-12<36 else 0),v-8)
        if cl:n('cla',t+k*q,q*.45,p+tr+12,cl)
A1,A2,A3,A4=(57,60,64,63),(57,60,65,64),(57,62,65,64),(60,59,56,52)
# A hook: three things go
q=.2675
tip(.02,q,A1,84);tip(1.09,q,A2,86,0,58);tip(2.16,q,A3,88,0,64);n('slow',.02,3.2,(57,64),24)
for t in(.32,1.46,2.60):   # over the edge: a little slide down
    for k,p in enumerate((88,85,83,80,76)):n('cele',t+k*.055,.12,p,60-3*k)
n('piz',3.36,.2,(52,56),80);n('fag',3.36,.2,40,86);n('piz',3.63,.2,(52,59),66);n('piz',4.27,.4,(45,57,60,64),98);n('fag',4.27,.4,45,98);n('cla',4.27,.35,69,80)
# B London: a jig for squeezebox and whistle
E_=.17;JG=(((0,74,1),(1,71,1),(2,67,1),(3,71,1),(4,72,1),(5,74,1)),((0,76,1),(1,72,1),(2,69,1),(3,72,2),(5,74,1)),((0,74,1),(1,71,1),(2,67,1),(3,69,1),(4,71,1),(5,72,1)),((0,71,2),(2,69,1),(3,67,2.6)))
CD=((43,(55,59,62)),(45,(57,60,64)),(50,(54,57,60)),(43,(55,59,62)))
T_=4.80
for b in range(4):
    t=T_+b*6*E_;mel('acc',t,E_,JG[b],82);mel('whi',t,E_,JG[b],70,12);r_,c=CD[b]
    for z in(0,3):n('piz',t+z*E_,.2,(r_,r_+12) if z==0 else (r_+7 if r_<50 else r_-5,),92);[n('piz',t+(z+y)*E_,.1,c,64) for y in(1,2)]
    n('cel',t,6*E_,r_,60);n('slow',t,6*E_,c,40+4*b);n('timp',t,.3,43 if r_!=45 else 45,60)
t=8.90
for z in range(16):n('timp',t+z*.06,.06,38,34+5*z)
n('trem',t,.96,(66,69,72),62);n('horn',t,.94,(62,66),60);n('acc',t,.5,74,64);n('acc',t+.5,.44,(74,78),70)
for k in range(12):n('harp',9.88+k*.045,.3,(91,88,86,83,81,79,76,74,71,69,67,62)[k],84)
n('timp',10.45,.8,43,112);n('bell',10.47,2.0,67,96);n('slow',10.45,2.1,(55,59,62,67),66);n('horn',10.45,1.0,(55,62),84);n('cel',10.45,2.1,(43,50),84);n('glk',10.45,1,79,60)
mel('whi',11.05,E_,((0,74,1),(1,71,1),(2,67,1),(3,71,1),(4,72,1),(5,74,1),(6,79,2.5)),62,0);n('acc',11.05,1.4,(55,59,62),44)
for k,p in enumerate((62,67,71,74,79)):n('horn' if k<2 else 'whi',12.72+k*.11,.13 if k<4 else .55,p,82)
n('slow',12.72,1.1,(55,59,62),50);n('timp',13.16,.4,43,60)
# C the sofa: nobody looks up
n('fag',14.40,.22,45,88);n('fag',14.74,.22,44,84);n('fag',15.08,.40,43,88);n('piz',14.40,.2,(57,60),70);n('piz',14.74,.2,(56,59),66);n('piz',15.08,.3,(55,58),70);n('piz',15.9,.15,(52,56),60);n('piz',16.12,.15,(52,59),64)
# D the months: a step up every time, one more voice every time
q=.2125
tip(16.37,q*2,A1[:3],78);tip(17.6,.20,(64,63),66)
tip(18.07,q,A1,86,2,64);n('slow',18.07,.9,(59,62),40)
tip(19.07,q,A1,90,3,72);tip(19.92,q,A2,92,3,76);n('slow',19.07,1.7,(60,63,67),50);n('cel',19.07,1.7,48,60);n('horn',19.92,.8,(60,63),52);tip(20.77,.25,(63,62),86,3)
tip(21.32,.185,A1,100,5,84);n('trem',21.32,1.25,(62,65,69),66);n('vln',21.32,1.25,(74,77),74);n('bass',21.32,.6,50,84);n('horn',21.32,1.2,(62,65,69),74);n('bass',21.9,.6,45,96)
for z in range(10):n('timp',21.9+z*.07,.07,45,60+5*z)
for k,p in enumerate((86,84,81,77,74,72,69,65,62,57)):n('harp',22.20+k*.04,.2,p,92);n('vln',22.20+k*.04,.05,p,84)
n('timp',22.62,.3,38,118);n('tba',22.62,.28,(38,45),96)
# E nothing left: a music box that runs down
for t,p,v in((23.35,76,52),(23.85,72,48),(24.35,69,46),(24.95,68,42),(25.75,76,46),(26.35,72,40),(27.0,71,34)):n('mbx',t,1.4,p,v);n('pno',t,1.5,p-12,34)
n('solo',25.45,.9,64,44);n('solo',26.3,1.0,62,38);n('cel',23.3,3.9,45,38);n('slow',25.4,1.9,(57,60),22)
# F the text: C major, the light comes on
q=.30
for i,(r_,c) in enumerate(((48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,62,67)))):
    t=27.55+i*4*q;L=4 if i<3 else 3.2
    n('piz',t,.3,(r_,r_+12),70);[n('piz',t+z*q,.14,c,50) for z in(1,2,3) if z<L];arp('harp',t,(c[0],c[1],c[2],c[1]+12),q,.8,46);n('slow',t,q*L,c,26+5*i)
mel('cele',27.55,q,((0,76,1),(1,79,1),(2,84,2),(4,81,1),(5,79,1),(6,76,2),(8,77,1),(9,81,1),(10,84,1),(11,86,1),(12,83,1.6)),64)
n('trem',31.85,.62,(59,62,65),46)
# G biscuits, and everything stands
for k,p in enumerate((60,64,67,72,76,79,84,88)):n('harp',33.16+k*.07,.6,p,70+2*k)
n('slow',33.7,1.0,(60,64,67,72),58);n('cel',33.7,1.0,48,66);n('glk',33.72,1,84,54);n('horn',33.7,.9,(60,64),54)
q=.23;tip(34.80,q,(60,64,67,66),78,0,62);tip(35.72,q,(67,65,62,59),76,0,60);n('piz',36.36,.2,(48,60,64),86);n('fag',36.36,.2,48,86)
# H 23:59: up, up, up ... and he lets it go
for i,(b,c) in enumerate(((43,(62,65,71)),(44,(63,66,72)),(45,(64,67,73)))):
    t=36.95+i*.49;n('trem',t,.5,c,52+14*i);n('horn',t,.5,c[:2],48+14*i);n('bass',t,.5,b,60+14*i);n('cho',t,.5,c,44+14*i);n('cel',t,.5,(b,),70+10*i)
    for z in range(6):n('timp',t+z*.082,.08,43+i,42+6*i+3*z)
for k in range(12):n('harp',38.44+k*.046,.3,(93,91,89,86,83,81,79,77,74,71,67,62)[k],96)
n('timp',38.98,.05,43,60)
# I midnight: the jig, for him, with everybody
T_=39.04
for b in range(4):
    t=T_+b*6*E_;r_,c=CD[b]
    for i_,v,tr in(('vln',112,0),('vln',90,12),('flt',84,12),('trp',70,0),('whi',58,12),('acc',74,0)):mel(i_,t,E_,JG[b],v,tr)
    for z in(0,3):n('bass',t+z*E_,.4,r_ if z==0 else (r_+7 if r_<50 else r_-5),112);n('timp',t+z*E_,.4,43 if r_!=45 else 45,96);[n('horn',t+(z+y)*E_,.12,c,72) for y in(1,2)]
    n('cel',t,6*E_,(r_,r_+12),96);n('slow',t,6*E_,[x+12 for x in c],78);n('cho',t,6*E_,[x+12 for x in c],70);n('glk',t,1,JG[b][0][1]+12,52);arp('harp',t,(r_+12,c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+24),E_,.6,64)
t=43.12;n('slow',t,1.0,(55,59,62,67,71),84);n('vln',t,1.0,(74,79,83),100);n('cel',t,1.0,(43,50),96);n('bass',t,1.0,43,104);n('timp',t,.7,43,108);n('horn',t,.9,(55,59,62),76);n('glk',t,1,91,60);n('piz',t,.4,(43,55,59,67),100);n('cho',t,1,(67,71,74),62)
n('bell',39.04,2.5,60,96);n('bell',40.4,2.5,60,64);n('bell',41.8,2.0,60,50)
G=dict(tba=.6,obo2=.8,toy=.6,trp=.5,piz=1.05,cla=2.0,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.55,cele=.7,bass=.6,timp=.9,mbx=.95,acc=3.4,tpt=.42,solo=.72,gtr=.7,whi=.34)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(4.62,4.76),(14.12,14.38),(22.90,23.30)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4.6,4.8,10.4,14.1,14.4,16.3,16.4,21.3,22.9,23.3,27.3,27.5,33,34.7,36.5,36.9,38.9,39.03,43,44.2],[1.45,1.45,1.2,1.15,1.2,1.4,1.4,1.4,1.2,1.1,1.6,1.6,1.5,1.45,1.35,1.4,1.2,1.15,.95,1.0,1.0]);mu*=au[:,None]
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
def knock(t,g):
    m=int(.16*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(150*q+1.4*(1-np.exp(-q*60))))*np.exp(-q*42)+.5*np.sin(2*np.pi*410*q)*np.exp(-q*70)+.3*bp(rng.normal(size=m),400,3000)*np.exp(-q*140),t,g)
def crackle(t0,t1,g,k):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),90,500)*np.minimum(1,np.minimum(w/.3,(t1-t0-w)/.05)),t0,g*.22)
    for _ in range(k):u=rng.uniform(t0,t1);mm=int(.02*sr);z=np.arange(mm)/sr;add(bp(rng.normal(size=mm),1200,7000)*np.exp(-z*320),u,g*rng.uniform(.2,1.1),rng.uniform(-.5,.5))
def needle(t,g):   # two bamboo needles
    for d_,f,a in((0,1850,1),(.055,2350,.7)):
        m=int(.05*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)*np.exp(-q*170)+.5*np.sin(2*np.pi*f*.53*q)*np.exp(-q*120)+.25*bp(rng.normal(size=m),1500,7000)*np.exp(-q*260)),t+d_,g*a,rng.uniform(-.25,.25))
def birds(t0,t1,g,k):
    for _ in range(k):
        u=rng.uniform(t0,t1-.3);f=rng.uniform(2900,4600);pan=rng.uniform(-.7,.7);gg=g*rng.uniform(.3,1)
        for j in range(rng.integers(2,5)):
            m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(f*w+rng.choice((-1,1))*7000*w*w))*np.sin(np.pi*w/.07)**2,u+j*.10,gg,pan)
def bus(t0,d,g):
    m=int(d*sr);w=np.linspace(0,1,m);e=np.sin(np.pi*w)**2;x=bp(rng.normal(size=m),50,420)*1.0+.5*np.sign(np.sin(2*np.pi*np.cumsum(58-10*w)/sr))*.3+.35*bp(rng.normal(size=m),700,3000);i=int(t0*sr);x*=e*g;fx[i:i+m,0]+=x*(1-w*.7);fx[i:i+m,1]+=x*(.3+w*.7)
def horn2(t,g):
    for d_ in(0,.20):
        m=int(.15*sr);q=np.arange(m)/sr;add(sum(np.sign(np.sin(2*np.pi*f*q)) for f in(349,440))*.3*np.minimum(1,np.minimum(q/.01,(.15-q)/.03)),t+d_,g)
def zipp(t0,d,g):   # the steel tape shoots out
    m=int(d*sr);w=np.linspace(0,1,m);f=1200+2600*w**.6;add((bp(rng.normal(size=m),1800,8000)*.7+.25*np.sin(2*np.pi*np.cumsum(f)/sr))*(1-w)**.35*np.minimum(1,w/.05),t0,g)
    for u in np.linspace(0,1,40):mm=int(.012*sr);z=np.arange(mm)/sr;add(bp(rng.normal(size=mm),2500,9000)*np.exp(-z*500),t0+d*(1-(1-u)**1.8),g*.9)
def smash(t,g,lo=2200,hi=7500,k=26,body=.6,spread=.45):   # pottery or glass on oak
    m=int(.22*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),500,7000)*np.exp(-q*38),t,g*.8);thud(t,g*body)
    for _ in range(k):
        u=t+rng.exponential(.10);m=int(.16*sr);w=np.arange(m)/sr;f=rng.uniform(lo,hi);add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.53*w))*np.exp(-w*rng.uniform(30,80)),min(u,t+spread),g*rng.uniform(.08,.30),rng.uniform(-.5,.5))
def alarm(t0,d,g):   # the little hammer between two bells
    for k in range(int(d*26)):m=int(.12*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*(1.03 if k%2 else 1)*w) for f,a in((2150,1),(3340,.6),(5120,.35)))*np.exp(-w*26),t0+k/26,g*(1-.3*k/(d*26)),.2)
def clang(t,g,f=640):
    m=int(1.1*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*r*w)*np.exp(-w*dc) for r,a,dc in((1,1,5),(1.71,.8,7),(2.63,.6,9),(3.9,.4,13),(5.3,.25,18))),t,g)
def slidew(t0,t1,g):   # something is pushed over a painted board
    m=int((t1-t0)*sr);w=np.linspace(0,1,m);add(bp(rng.normal(size=m),250,1800)*np.sin(np.pi*w)**.6*(.7+.3*np.sin(w*70)),t0,g)
def whistle(t0,d,g,f0=1500,f1=420):   # falling
    m=int(d*sr);w=np.linspace(0,1,m);add(np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*w**1.2)/sr)*np.sin(np.pi*w)**.5,t0,g)
def purr(t0,t1,g):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;br=.55+.45*np.sin(2*np.pi*w/1.5);p=np.maximum(0,np.sin(2*np.pi*25*w))**3;add((bp(rng.normal(size=m),70,520)*1.0+.25*np.sin(2*np.pi*50*w))*p*br*np.minimum(1,np.minimum(w/.3,(t1-t0-w)/.3)),t0,g)
def hiss(t0,t1,g,lo,hi):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),lo,hi)*np.minimum(1,np.minimum(w/.06,(t1-t0-w)/.06)),t0,g)
for k in range(5):tick(.0+k*.2675,.10)
slidew(.02,.28,.30);alarm(.02,.62,.045);whistle(.30,.36,.035);clang(.70,.16,900);smash(.70,.22,k=10);alarm(.74,.30,.05)
slidew(1.18,1.44,.26);whistle(1.46,.36,.035,1300,380);smash(1.85,.40,900,3200,20,1.0)
slidew(2.32,2.58,.26);whistle(2.60,.36,.035,1700,480);smash(2.98,.40,2400,8000,34,.7);water(3.0,3.5,.16)
clink(3.84,.13);clang(3.84,.10,1450);clink(4.10,.07);clink(4.24,.04)
sea(4.75,14.12,.10,160,900,3.1);gull(5.0,.05,.4,3);gull(8.0,.035,-.5,2);gull(11.6,.045,.5,3)
for k in range(9):tock(6.62+k*.19,.10,.6);   # the ball is winched up
slidew(6.6,8.3,.05);whistle(9.86,.56,.05,1100,300);thud(10.45,.55);strike(10.47,.16)
for k in range(8):tick(10.70+k*.25,.12)
swish(12.72,.55,.10,.3);tock(13.28,.16,1.4);thud(14.02,.22)
hiss(14.15,16.32,.012,250,1600)
for k in range(24):u=14.2+k*.088;m=int(.075*sr);w=np.arange(m)/sr;f=rng.uniform(150,260);add(bp(np.sign(np.sin(2*np.pi*f*w)),300,1500)*np.sin(np.pi*w/.075)*(k%6!=5),u,.055,-.2)   # the telly, muffled
munch(15.0);munch(15.62)
slidew(16.95,17.21,.16);tock(17.62,.24,1.8);tock(17.74,.13,2.0);tock(17.82,.07,2.1)
birds(18.06,21.25,.035,8);slidew(18.26,18.48,.24);whistle(18.50,.34,.035);smash(18.88,.42,2000,6500,28,.8);water(18.9,19.3,.2)
for k in range(5):tock(19.45+k*.12,.10,1.2)
slidew(20.02,20.28,.26);whistle(20.30,.36,.04,1500,360);clang(20.68,.30,520);thud(20.68,.35);clang(20.98,.13,560)
hiss(21.3,22.92,.030,1500,7000);slidew(21.88,22.22,.5);whistle(22.24,.36,.06,900,180);smash(22.62,.75,1500,7000,46,1.4,.6);clang(22.64,.18,230);crackle(22.64,22.92,.3,14)
wm=int(4.4*sr);add(bp(rng.normal(size=wm),180,520)*(.7+.3*np.sin(np.arange(wm)/sr*1.6)),23.0,.030)
for k in range(5):tick(23.1+k*.95,.10)
pop(28.45,880);pop(31.0,740);pop(31.11,1175);buzz(32.5,.42);dong(32.51,1318,.30);dong(32.65,1046,.24)
for _ in range(95):   # biscuits into the bowl
    u=33.30+1.08*rng.random();m=int(.05*sr);w=np.arange(m)/sr;f=rng.uniform(900,2600)*(1 if u<33.7 else .7);add(np.sin(2*np.pi*f*w)*np.exp(-w*110)+.5*bp(rng.normal(size=m),1500,6000)*np.exp(-w*200),u,rng.uniform(.03,.13),rng.uniform(-.3,.3))
slidew(35.35,35.9,.14);tock(35.92,.10,1.3)
for t0,u,v in((36.35,.30,.05),(37.15,.72,.05),(37.75,.40,.06),(39.00,.50,.26),(39.14,.22,.18),(39.32,.80,.18),(39.75,.42,.12),(40.15,.70,.15),(40.6,.25,.12),(41.1,.6,.13),(41.6,.35,.12),(42.1,.75,.13),(42.6,.45,.12),(43.1,.22,.12)):boom(t0,v,(u-.5)*1.4,8 if t0>39 else 2)
for k in range(4):tick(36.95+k*.49,.12)
tock(38.42,.26,1.5);whistle(38.42,.60,.05,1500,500);tock(39.02,.30,.9);clink(39.04,.10);shimmer(39.05,43.5,.028,70)
purr(39.5,44.1,.26)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.08
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.170,'3':.180,'4':.170,'6':.196,'7':.186}.get(k,.162));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.86*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.70*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,4.7),(4.8,9.8),(9.9,12.6),(12.7,14.1),(14.2,16.3),(16.4,21.2),(21.3,22.9),(23.1,27.3),(27.5,33),(33.2,36.5),(36.6,39),(39,44))})

M_=mu*.52*duck[:,None]+fx*(1-.70*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
