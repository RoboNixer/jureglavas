exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=37.9'))
# WAITING IN DOVER, D major. An accordion by the sea, stopped like a tape when the garage appears; a cycling tune (pizzicato, clarinet, whistle);
# the same tune as a music box at eleven at night; alone on the accordion in D minor for the two chairs, then nothing but a cassette of the sea, click;
# guitar and strings climb with the reminder; the ride; the whole orchestra + accordion for Paris; home on the harp
IN.update(mbx=10,acc=21,tpt=56,solo=40,gtr=24,whi=78)
for k in('mbx','acc','tpt','solo','gtr','whi'):EV[k]=[]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.95,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
M1=((0,78,.5),(.5,79,.5),(1,81,1),(2,83,.5),(2.5,81,.5),(3,78,1),(4,76,.5),(4.5,78,.5),(5,79,.5),(5.5,76,.5),(6,74,1.7))
M2=((0,81,.5),(.5,83,.5),(1,86,1),(2,85,.5),(2.5,83,.5),(3,81,1),(4,83,.5),(4.5,81,.5),(5,79,.5),(5.5,78,.5),(6,76,1.7))
D_,G_,A7,Bm,Fm,Em=(38,(57,62,66)),(43,(59,62,67)),(45,(55,61,64)),(47,(59,62,66)),(42,(57,61,66)),(40,(55,59,64))
def oom(t,q,ch,v=78,g=0,gt=0):   # two beats: bass, chord
    b,c=ch;n('piz',t,.3,(b,b+12),v);n('piz',t+q,.18,c,v-18);n('piz',t+q*1.5,.12,c,v-30);n('cel',t,q*1.8,b,44+g);n('slow',t,q*2,c,30+g)
    if gt:[n('gtr',t+q*z,q*.6,(c[0],c[1],c[2]),gt-6*(z%1>0)) for z in(.5,1,1.5)]
# A the seaside: accordion + harp, very in love with itself
for i,(b,c) in enumerate((D_,G_)):
    t=.05+i*1.32;n('slow',t,1.34,c,44);n('cel',t,1.34,b,54);arp('harp',t,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12),.20,1.1,56)
mel('acc',.05,.66,((0,78,.5),(.5,79,.5),(1,81,1),(2,83,.6),(2.6,81,.4),(3,78,1.0)),84);n('acc',.05,2.64,(62,66),44)
# reveal: tape stop at 2.62, then two dry notes and a bassoon
n('fag',3.30,.14,50,84);n('piz',3.30,.25,(38,50),86);n('fag',3.62,.14,45,80);n('piz',3.62,.25,(33,45),80);n('fag',3.94,.30,50,90);n('piz',3.94,.3,(38,50,54),86);n('piz',4.40,.2,(57,61,64),70)
# B we're cycling to Paris
q=.36
for i,c in enumerate((D_,G_,A7,D_,Bm,G_)):oom(4.80+i*2*q,q,c,80,4)
mel('cla',4.80,q,M1,78);mel('whi',4.80,q,M1,46,12);mel('cla',4.80+8*q,q,((0,81,.5),(.5,83,.5),(1,86,1),(2,83,.5),(2.5,79,.5),(3,74,.7)),76)
# her laundry: the tune gets stuck
for t,p in((9.02,74),(9.02+.18,74)):n('cla',t,.12,p,60)
# C eleven at night: music box
mel('mbx',9.45,.46,((0,78,.5),(.5,79,.5),(1,81,1),(2,76,.6),(2.7,78,.5),(3.4,74,1)),66,12);n('slow',9.40,2.05,(50,57,62),38);n('cel',9.40,2.05,38,44)
# D postcards: one chord each
for t,c,v in((11.66,(38,(62,66,69)),84),(12.42,(43,(62,67,71)),88),(13.18,(45,(61,64,69)),94)):n('piz',t,.3,(c[0],c[0]+12)+c[1],v);n('acc',t,.42,c[1],72);n('glk',t,.8,c[1][2]+24,48);n('cel',t,.6,c[0],70)
mel('cla',11.84,.30,((0,78,.5),(.5,79,.5),(1,81,.7)),72);mel('cla',12.62,.30,((0,79,.5),(.5,81,.5),(1,83,.7)),74);mel('fag',13.52,.24,((0,57,.7),(1,54,.7),(2,50,1.2)),86);n('piz',14.0,.3,(38,50),82)
# E two chairs: the tune alone, slow, in D minor
for o,p,d in((0,77,.55),(.55,79,.45),(1.0,81,.95),(2.05,79,.45),(2.5,77,.45),(2.95,76,.80)):n('acc',14.72+o,d,p,58)
n('acc',14.72,1.95,(50,57,65),30);n('acc',16.77,1.5,(46,58,62),30);n('pno',14.72,1.9,(38,50),40);n('pno',16.77,1.5,(34,46),40)
# F November: guitar, pizzicato, strings start to climb
q=.40
for i,(c,g) in enumerate(((D_,0),(G_,3),(D_,6),(A7,9),(Bm,12),(G_,16))):
    t=19.10+i*2*q;oom(t,q,c,62+4*i,g,58+3*i)
    if i>2:n('vln',t,q*2,[x+12 for x in c[1]],38+7*(i-3))
mel('cla',19.10,q,M1,64);mel('flt',19.10+8*q,q,((0,81,.5),(.5,83,.5),(1,86,1),(2,83,.5),(2.5,81,.5),(3,79,.9)),68)
# G two pings: A7 climb
n('bass',23.9,1.46,33,78);n('cel',23.9,1.46,(33,45),80);n('slow',23.9,1.46,(57,61,64,67),64);n('trem',23.9,1.46,(69,73,76),56);[n('timp',23.9+k*.0913,.06,45 if k%2 else 33,40+3*k) for k in range(16)]
for k,p in enumerate((57,61,64,67,69,73,76,79,81,85,88,91)):n('harp',24.55+k*.066,.7,p,54+3*k)
# H the ride: double time
q=.19
for i,c in enumerate((D_,G_,A7,D_,Bm,G_,A7)):
    t=25.36+i*2*q;oom(t,q,c,92,20,74);n('bass',t,q*1.6,c[0],84);n('horn',t,q*1.8,c[1],50+3*i)
    [n('trem',t+z*q,q*.4,[x+12 for x in c[1]],54+3*i) for z in(0,1)]
mel('vln',25.36,q,M1,92);mel('flt',25.36,q,M1,70,12);mel('whi',25.36,q,M1,54,12);mel('vln',25.36+8*q,q,((0,81,.5),(.5,83,.5),(1,86,.5),(1.5,88,.5),(2,90,.5),(2.5,91,.5),(3,93,.5),(3.5,95,.5),(4,97,.9)),98)
for k,p in enumerate((61,64,67,69,73,76,79,81,85,88)):n('harp',27.50+k*.05,.6,p,70+3*k)
for k in range(12):n('timp',27.45+k*.045,.05,45,50+4*k)
# I Paris: a Paris waltz of three big bars, the same tune
q=.43
for i,(b,c) in enumerate((D_,G_)):
    t=28.02+i*3*q
    n('bass',t,3*q,b,96);n('cel',t,3*q,(b,b+12),94);n('cho',t,3*q,c,78);n('slow',t,3*q,c,84);n('horn',t,3*q,c,78);n('timp',t,.7,b if b<44 else 43,98);n('glk',t,1.4,(c[1]+24,c[2]+24),62)
    for z in(1,2):n('piz',t+z*q,.2,c,88);n('acc',t+z*q,q*.5,c,72)
    arp('harp',t,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+24),q*.33,.9,76)
PT=((0,78,.5),(.5,79,.5),(1,81,2),(3,83,.75),(3.75,81,.25),(4,79,1),(5,83,.95))
for i,v,tr in(('vln',108,0),('vln',96,12),('acc',98,0),('tpt',70,0),('flt',70,12)):mel(i,28.02,q,PT,v,tr)
# J off to Rome: a bar of tarantella, then home
q=.43
for i,(b,c) in enumerate((Em,A7,D_,Bm)):
    t=30.60+i*2*.40;oom(t,.40,(b,c),82,10,66);[n('piz',t+z*.133,.1,c[2]+12,54) for z in range(6)]
mel('cla',30.64,.40,((0,79,.33),(.33,81,.33),(.67,83,.33),(1,81,.6),(2,76,.33),(2.33,78,.33),(2.67,79,.33),(3,76,.6),(4,78,.33),(4.33,79,.33),(4.67,81,.33),(5,86,.8),(6,83,.9)),80);mel('acc',30.64+4*.4,.40,((0,(66,69),1.6),(2,(62,66),1.6)),50)
q=.42
for i,c in enumerate((G_,D_,Em,A7)):t=33.8+i*2*q;oom(t,q,c,72,12,60);arp('harp',t,(c[0]+12,c[1][0],c[1][1],c[1][2]),q/2,.8,52)
mel('vln',33.8,q,((0,83,.5),(.5,81,.5),(1,79,1),(2,81,.5),(2.5,79,.5),(3,78,1),(4,79,.5),(4.5,78,.5),(5,76,1),(6,76,.5),(6.5,78,.5),(7,85,.9)),72);mel('cla',33.8,q,((0,71,2),(2,69,2),(4,67,2),(6,69,1.9)),56)
t=33.8+8*q;n('bass',t,.95,38,70);n('cel',t,.95,(38,50),72);n('slow',t,.95,(57,62,66),64);n('vln',t,.95,(74,86),76);n('acc',t,.8,(66,69,74),60);n('glk',t,1,(86,90),60);n('timp',t,.6,38,78);arp('harp',t,(62,66,69,74,78,81,86),.045,.9,62)
G=dict(piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
_i,_j=int(2.60*sr),int(3.12*sr);_u=np.linspace(0,1,_j-_i);_p=_i+np.cumsum(1-.93*_u**1.2)   # the tape is stopped: pitch falls
for _c in(0,1):mu[_i:_j,_c]=np.interp(_p,np.arange(N),mu[:,_c])*(1-_u**3)
dry=mu.copy();CUTS=[(3.12,3.285),(18.22,19.06)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3,3.3,4.7,9.3,9.4,11.5,11.6,14.4,14.7,18.5,19.1,23.8,25.3,28,30.5,30.7,33.8,37.9],[.95,.95,1.1,.95,.95,1.25,1.25,1,1,1.35,1.35,1.1,1.05,1.0,1.3,1.35,.95,.95,.95]);mu*=au[:,None]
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
sea(0,3.10,.20,120,5200,3.0,.18);gull(.55,.040,.4);gull(1.95,.030,-.5,2)
sea(3.10,4.80,.10,600,2600,3.0,.2);gull(4.15,.018,0,2,True);swish(2.62,.75,.12);thud(3.22,.30)
bell(4.84,.035);tick(5.0,.14);tick(5.55,.14)
swish(7.2,.5,.03);swish(8.4,.6,.03,-.3)
for k_ in range(4):tick(9.5+k_*.5,.10)
for t_ in(11.66,12.42,13.18):swish(t_-.26,.30,.09,rng.uniform(-.3,.3));thud(t_,.30);tick(t_,.12)
sea(14.45,18.44,.115,500,3000,3.6,.55);gull(16.35,.016,.1,2,True);click(18.44,.9);click(18.52,.35)
pop(19.22,740);pop(22.35,880);pop(22.46,1175);buzz(23.92,.42);dong(23.93,1318,.20);dong(24.06,1046,.16);buzz(24.72,.42);dong(24.73,1318,.20,);dong(24.86,1046,.16)
for t_ in(25.36,25.55,25.74):swish(t_-.04,.22,.10,rng.uniform(-.4,.4))
whirr(25.93,26.60,.045);bell(26.02,.035);tick(26.60,.2);swish(26.6,.9,.05)
for k_ in range(26):tick(28.02+k_*.032,.05+.002*k_)
shimmer(28.1,30.4,.035,60);bell(29.62,.022);m=int(1.0*sr);add(bp(rng.normal(size=m),900,5000)*np.linspace(0,1,m)**3,27.0,.035)
for t_ in(30.75,31.12,31.5,32.0):swish(t_,.32,.085,.2)
bell(37.05,.030)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'2':.162,'4':.165,'5':.166,'6':.178,'8':.168}.get(k,.160));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3),(3.2,4.7),(4.8,9.3),(9.4,11.4),(11.5,14.3),(14.6,18.3),(18.5,19.1),(19.1,23.8),(23.9,25.3),(25.3,28),(28,30.5),(30.6,33.8),(33.8,37.5))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
