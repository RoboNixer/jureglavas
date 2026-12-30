exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=39.2'))
# THE STRANGERS IN MUM'S FRAME, D major soft-shoe. Twelve celesta notes = twelve presents; the tune gets stuck on one bar while it stays February;
# an orchestra tuning up behind the empty seat; the same waltz, played by the whole orchestra, when both seats are taken
IN.update(solo=40,obo2=68,toy=112,trp=56);[EV.setdefault(k,[]) for k in('solo','obo2','toy','trp')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
F_,Bb,C7,Dm,Gm=(41,(57,60,65)),(46,(58,62,65)),(48,(58,60,64)),(50,(57,62,65)),(43,(58,62,67))
def waltz(t,q,ch,v=76,g=0,h=0):
    b,c=ch;n('piz',t,.3,(b,b+12),v);[n('piz',t+q*k,.16,c,v-20) for k in(1,2)];n('cel',t,q*2.6,b,44+g);n('slow',t,q*3,c,28+g)
    if h:arp('harp',t,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12),q/2,.9,h)

D_,Em,A7,Bm,Gx,Fs=(38,(57,62,66)),(40,(55,59,64)),(45,(55,61,64)),(47,(54,59,62)),(43,(55,59,62)),(42,(57,61,64))
TH=((0,74,.5),(.5,78,.5),(1,81,1),(2,83,.5),(2.5,81,.5),(3,78,1),(4,76,.5),(4.5,79,.5),(5,83,1),(6,81,1.4),(7.5,79,.5),(8,78,1),(9,76,.5),(9.5,74,1.6))
def vamp(t,q,ch,v=76,st=0):   # soft-shoe: bass on 1 and 3, chord on 2 and 4
    b,c=ch
    for k in range(4):
        if k%2==0:n('piz',t+k*q,q*.7,(b if k==0 else b+7,b+12),v)
        else:n('piz',t+k*q,q*.4,c,v-14)
    if st:n('slow',t,q*4,c,st);n('cel',t,q*4*.95,b if b>40 else b+12,st+8)
# A the frame: clarinet, cheerful, with a wink
q=.385
for i,c in enumerate((D_,A7)):vamp(.08+i*4*q,q,c,84)
n('piz',3.16,.3,(38,50,62),92);n('glk',3.16,.6,(86,90),50);n('piz',3.55,.2,(45,57),70)
mel('cla',.08,q,TH[:-1],82);mel('piz',.08,q,[(o,p+0,d*.5) for o,p,d in TH[:-1]],50)
for t,p in((3.98,62),(4.23,61),(4.48,60),(4.73,57)):n('fag',t,.2,p,88);n('piz',t,.2,(p-12,),70)
n('fag',5.0,.24,50,92);n('piz',5.0,.3,(38,50),86)
# B tonight, tonight, tonight
q=.40
vamp(5.24,q,D_,66);vamp(6.84,q,Bm,60);vamp(8.44,q*.92,Em,54);mel('cele',5.24,q,TH[:6],60)
for t,p in((7.42,74),(7.78,71),(8.14,67),(8.50,64)):n('cla',t,.26,p,66);n('piz',t,.15,p-12,58)
for z in range(8):n('harp',9.10+z*.06,.5,(50,54,57,62,66,69,74,78)[z],58+3*z)
# C the strangers move in: one more instrument for each month
q=.305
vamp(9.62,q,D_,80);vamp(9.62+4*q,q,A7,78);mel('cla',9.62,q,TH[:-3],82)
for z in range(6):n('harp',12.06+z*.08,.5,(57,61,64,69,73,76)[z],58+4*z)
q=.29;T_=12.62;vamp(T_,q,(40,(56,59,64)),86,40);n('piz',T_+4*q,.3,(47,59),82);n('piz',T_+5*q,.2,(57,63,66),66);mel('flt',T_,q,TH[:8],78,2);mel('cla',T_,q,TH[:8],70,2);n('glk',T_,.8,(88,92),62);toot_=T_+.1
for z in range(6):n('harp',14.36+z*.08,.5,(59,62,66,71,74,78)[z],62+4*z)
T_=14.92;q=.30;vamp(T_,q,(43,(59,62,67)),94,56);vamp(T_+4*q,q*.98,(38,(57,62,66)),94,60)
for i,v in(('vln',84),('flt',70),('glk',44)):mel(i,T_,q,TH[:6],v,5)
n('horn',T_,1.1,(55,59,62),66);n('horn',T_+1.2,.55,(54,57,62),70);n('timp',T_,.4,43,84);n('timp',T_+1.2,.4,38,84)
n('piz',16.74,.3,(38,50,62,66),104);n('timp',16.74,.4,38,90)
n('fag',17.42,.16,57,92);n('fag',17.58,.26,50,98);n('piz',17.58,.3,(38,50),90)
# D quiet: she kept the place
n('slow',17.95,2.4,(54,59,62),34);n('cel',17.95,2.4,47,44);n('pno',18.0,.8,66,40);n('pno',18.8,.8,71,40);n('pno',19.6,1,69,36)
n('slow',20.36,1.5,(55,59,62),36);n('cel',20.36,1.5,43,46);n('solo',20.40,.5,74,60);n('solo',20.90,.45,78,62);n('solo',21.36,.85,81,70);n('slow',21.86,1.0,(57,61,64),30);n('cel',21.86,.9,45,40);n('solo',22.24,.7,79,52)
n('pno',22.86,1.3,78,38);n('pno',23.16,1.2,74,34)
# E the text
q=.32
for i,c in enumerate((D_,Bm,Gx,A7)):vamp(23.58+i*4*q,q,c,62+4*i,16+6*i)
mel('cele',23.58,q,TH[:-1],72);mel('cele',23.58+8*q,q,TH[:8],70);n('vln',26.2,2.5,(69,73),30)
# F wait for it
n('trem',28.70,.52,(61,64,67),40);[n('piz',28.72+k*.125,.1,57+k%2*7,54+6*k) for k in range(4)]
for z in range(5):n('harp',29.62+z*.06,.5,(57,61,64,69,73)[z],66+4*z)
n('timp',29.62,.1,45,70);n('timp',29.74,.1,45,80);n('timp',29.86,.1,45,92);n('trem',29.5,.45,(69,73,76),64)
# G that's us: everybody
q=.372;T0=29.97
for i,(b,c) in enumerate((D_,(45,(57,61,64)))):
    t=T0+i*4*q
    for k in(0,2):n('bass',t+k*q,q*1.3,b if k==0 else b+7,112);n('cel',t+k*q,q*1.6,(b+(0 if b>40 else 12),b+12),102);n('timp',t+k*q,.5,b if k==0 else 45,100)
    for k in(1,3):n('horn',t+k*q,q*.6,c,82);n('slow',t+k*q,q*.7,[x+12 for x in c],86)
    n('cho',t,q*4,[x+(12 if x<60 else 0) for x in c],78);arp('harp',t,(b+12,c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+24,c[2]+12,c[1]+12),q/2,.9,78)
for i,v,tr in(('vln',112,0),('vln',98,12),('flt',84,12),('trp',68,0)):mel(i,T0,q,TH[:10],v,tr)
n('glk',T0,1,98,60);n('glk',T0+4*q,1,97,52)
# H the loo
n('piz',33.14,.2,(38,50),80)
for t,p in((33.50,62),(33.74,66),(33.98,69),(34.22,66),(34.46,64),(34.70,61)):n('fag',t,.17,p-12,86);n('piz',t+.12,.1,(p,p+4),50)
n('fag',34.94,.2,50,90);n('piz',34.94,.2,(38,50),84)
# I home
q=.36;T1=35.14
for i,c in enumerate((D_,Gx)):vamp(T1+i*4*q,q,c,74,48)
mel('vln',T1,q,TH[:8],70);mel('cla',T1,q,TH[:8],56);n('horn',T1,q*4,(54,57),44);n('horn',T1+4*q,q*4,(55,59),44)
n('slow',38.02,1.4,(57,62,66,69),66);n('cel',38.02,1.4,(38,50),82);n('vln',38.02,1.4,(74,78),66);n('piz',38.02,.4,(38,50,62),92);n('glk',38.02,1,(90,),66);arp('harp',38.02,(50,54,57,62,66,69,74),.07,.9,72)
G=dict(obo2=.8,toy=.6,trp=.5,piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(17.80,17.93),(23.40,23.54),(33.02,33.12)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,3.8,5.2,9.5,12,14.8,16.7,17.8,18,23.4,23.6,28.6,29.9,30,33.0,33.1,35.1,35.2,39.2],[1.5,1.5,1.4,1.4,1.1,1.1,1.2,1.2,1.6,1.6,1.5,1.5,1.1,.92,.92,1.0,1.05,1.0,1.0]);mu*=au[:,None]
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
paper(.02,.30,.10);swish(3.80,.22,.10);tock(4.10,.10)
for t_,f_ in((5.30,660),(6.10,740)):pop(t_,f_)
for t_ in(7.42,7.78,8.14,8.50):pop(t_,880)
swish(8.92,.62,.13);clink(9.70,.05);clink(9.78,.04);tock(10.98,.12);tock(11.35,.12)
swish(11.98,.36,.10);swish(12.36,.30,.12);toot(12.72,.050);swish(14.28,.36,.10);swish(14.66,.30,.12);shimmer(14.95,16.6,.030,40);swish(16.62,.2,.10)
pop(17.98,740);tick(19.60,.10);tick(19.85,.10);tick(20.10,.10);crackle(17.9,23.54,.085,120)
pop(24.0,740);pop(26.6,880);pop(26.71,1175);buzz(29.22,.44);dong(29.23,1318,.30);dong(29.38,1046,.24)
paper(30.05,.60,.26);tock(30.66,.26);thud(30.66,.30);shimmer(30.7,32.8,.03,46)
knock(33.16,.50);knock(33.34,.44)
paper(35.18,.22,.07);tock(35.36,.08)
q=np.arange(N)/sr
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.15
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.166,'4':.170,'6':.182,'7':.170}.get(k,.162));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.84*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,3.8),(3.9,5.1),(5.3,9.6),(9.7,12),(12.6,14.3),(14.9,16.7),(17.9,20.2),(20.3,22.7),(22.75,23.5),(23.6,28.6),(28.7,29.9),(30,33),(33.1,35),(35.2,39))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
