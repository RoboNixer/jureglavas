exec(open('score_chess.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=42.0'))
# GRANDAD'S SLEEVE, G major, a tune that never gets to its last bar: it goes round and round with one more instrument for every metre, needles click on every beat;
# it is only allowed to finish when he gets his number
IN.update(solo=40,obo2=68,toy=112,trp=56);[EV.setdefault(k,[]) for k in('solo','obo2','toy','trp')]
def mel(i,t0,q,seq,v,tr=0):
    for o,p,d in seq:n(i,t0+o*q,d*q*.96,[x+tr for x in p] if hasattr(p,'__len__') else p+tr,v)
F_,Bb,C7,Dm,Gm=(41,(57,60,65)),(46,(58,62,65)),(48,(58,60,64)),(50,(57,62,65)),(43,(58,62,67))
def waltz(t,q,ch,v=76,g=0,h=0):
    b,c=ch;n('piz',t,.3,(b,b+12),v);[n('piz',t+q*k,.16,c,v-20) for k in(1,2)];n('cel',t,q*2.6,b,44+g);n('slow',t,q*3,c,28+g)
    if h:arp('harp',t,(b+12,c[0],c[1],c[2],c[0]+12,c[1]+12),q/2,.9,h)

G_,Am,D7,Em,C_,Bm=(43,(55,59,62)),(45,(57,60,64)),(38,(54,60,62)),(40,(55,59,64)),(48,(55,60,64)),(47,(54,59,62))
TH=((0,79,.5),(.5,83,.5),(1,86,.75),(1.75,84,.25),(2,83,.5),(2.5,81,.5),(3,79,1),(4,81,.5),(4.5,84,.5),(5,88,.75),(5.75,86,.25),(6,84,.5),(6.5,81,.5),(7,78,1))
FN=((0,79,.5),(.5,83,.5),(1,86,.75),(1.75,84,.25),(2,83,.5),(2.5,81,.5),(3,78,.5),(3.5,81,.5),(4,79,1.6))
def vamp(t,q,ch,v=76,st=0):   # soft-shoe: bass on 1 and 3, chord on 2 and 4
    b,c=ch
    for k in range(4):
        if k%2==0:n('piz',t+k*q,q*.7,(b if k==0 else b+7,b+12),v)
        else:n('piz',t+k*q,q*.4,c,v-14)
    if st:n('slow',t,q*4,c,st);n('cel',t,q*4*.95,b if b>40 else b+12,st+8)
# A the hook: clarinet with a wink over pizzicato
q=.394
for i,c in enumerate((G_,Am,D7)):vamp(.06+i*4*q,q,c,84) if i<1 else [n('piz',.06+4*q,q*.7,(45,57),84),n('piz',.06+5*q,.15,(57,60,64),70),n('piz',.06+6*q,q*.7,(38,50),84),n('piz',.06+7*q,.15,(54,60,62),70)] if i==1 else None
mel('cla',.06,q,TH,84,-12);mel('piz',.06,q,TH,46)
vamp(3.22,q,G_,88);mel('cla',3.22,q,TH[:7],86,-12);mel('flt',3.22,q,TH[:7],64);n('fag',4.42,.3,43,94)
# B one number
q=.42
vamp(4.84,q,Em,70);mel('cele',4.84,q,TH[:7],64,-3);vamp(6.86,q,C_,62);mel('cele',6.86,q,TH[:6],62,5)
for t,p in((8.86,71),(9.16,69),(9.46,67),(9.76,62)):n('fag',t,.22,p-12,90);n('piz',t,.15,p-12,64)
# C it grows: one more instrument for every metre, and the bar never resolves
q=.234;T_=10.20;CH=(G_,Am,G_,D7)
for i,c in enumerate(CH):
    t=T_+i*4*q;b,cc=c;v=66+7*i
    for z in(0,2):n('piz',t+z*q,.2,(b,b+12),v+8)
    for z in(1,3):n('piz',t+z*q,.14,cc,v-6)
    mel('cla',t,q,[(o,p-(0 if i%2==0 else 0),d) for o,p,d in TH[:7]],70+4*i,(0,2,0,-1)[i])
    if i>0:n('slow',t,4*q,cc,34+12*i);n('cel',t,4*q,b if b>40 else b+12,44+12*i)
    if i>1:mel('flt',t,q,TH[:7],70,(0,2,12,11)[i]);n('horn',t,4*q,cc[:2],40+10*i)
    if i>2:n('trem',t,4*q,[x+12 for x in cc],64);[n('timp',t+z*q/2,.07,38,50+6*z) for z in range(8)]
# D through the cat flap: everybody out in the sun
q=.366;T_=13.98
for i,c in enumerate((G_,Am,Em,D7)):
    t=T_+i*4*q;vamp(t,q,c,92,52);n('bass',t,q*2,c[0],84);n('horn',t+q,q*.6,c[1],58);n('horn',t+3*q,q*.6,c[1],58)
mel('vln',T_,q,TH,88);mel('flt',T_,q,TH,70,12);mel('glk',T_,q,TH[:7],38,12);mel('vln',T_+8*q,q,TH[:7],84,-3);mel('cla',T_+8*q,q,TH[:7],80,-3)
n('timp',T_,.4,43,90)
for z,p in enumerate((74,76,78,79,81)):n('cla',18.36+z*.09,.09,p,74);n('flt',18.36+z*.09,.09,p+12,60)
n('piz',18.84,.2,(45,57,60),88);n('piz',19.20,.2,(38,50,54),88)
n('fag',19.56,.16,50,96);n('fag',19.72,.14,50,80)
# E you said tonight
n('pno',20.7,1.4,71,38);n('pno',21.5,1.2,67,34)
n('pno',22.86,.9,64,38);n('solo',23.42,.62,71,58);n('solo',24.0,.95,67,62);n('cel',23.42,1.5,40,40);n('slow',23.42,1.5,(55,59),24)
# F the text
q=.305
for i,c in enumerate((G_,Em,C_)):vamp(25.14+i*4*q,q,c,62+5*i,16+7*i)
mel('cele',25.14,q,TH[:7],72);mel('cele',25.14+4*q,q,TH[:7],72,-3);mel('cele',25.14+8*q,q,TH[:4],72,5)
# G wait for it
n('trem',29.0,.84,(57,60,66),40);[n('piz',29.02+z*.15,.1,50+z%2*12,54+6*z) for z in range(6)]
# H the tape, the number, sent
for z in range(12):n('harp',30.46+z*.055,.4,(55,57,59,60,62,64,66,67,69,71,72,74)[z]+0,58+3*z)
n('slow',31.14,.8,(57,60,66,69),60);n('glk',31.14,.8,(86,),60);n('cel',31.14,.8,(38,50),64)
for z in range(5):n('timp',32.02+z*.05,.05,38,50+9*z)
for i_,p,v in(('piz',(43,55,59,62),104),('slow',(59,62,67,71),88),('horn',(55,59,62),76),('glk',(91,),70)):n(i_,32.28,.34,p,v)
n('timp',32.28,.4,43,96)
# I Christmas morning: at last the tune is allowed to finish
q=.372;T0=32.80
for i,(b,c) in enumerate((G_,Am,C_)):
    t=T0+i*4*q;m_=4 if i<2 else 3.6
    for k in(0,2):n('bass',t+k*q,q*1.3,b if k==0 else b+7,108);n('cel',t+k*q,q*1.6,(b+(0 if b>40 else 12),b+12),98);n('timp',t+k*q,.5,43 if i!=1 else 45,94)
    for k in(1,3):n('horn',t+k*q,q*.6,c,80);n('slow',t+k*q,q*.7,[x+12 for x in c],84)
    n('cho',t,q*m_,[x+(12 if x<60 else 0) for x in c],74);arp('harp',t,(b+12,c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[1]+24,c[2]+12,c[1]+12),q/2,.9,74)
for i_,v,tr in(('vln',110,0),('vln',92,12),('flt',80,12),('trp',64,0)):mel(i_,T0,q,TH,v,tr);mel(i_,T0+8*q,q,TH[:6],v,5)
n('glk',T0,1,91,58);n('glk',T0+4*q,1,93,52);n('glk',T0+8*q,1,96,52)
# J socks
q=.40;T1=37.22
vamp(T1,q,G_,74,44);vamp(T1+4*q,q,(38,(54,60,62)),70,40);mel('cla',T1,q,TH[:7],80,-12);mel('vln',T1,q,TH[:7],54);mel('cla',T1+4*q,q,((0,78,.5),(.5,81,.5),(1,84,.75),(1.75,83,.25),(2,81,.5),(2.5,78,.5),(3,74,1)),76,-12);n('fag',40.02,.2,50,88);n('fag',40.22,.2,52,88)
T2=40.44;n('slow',T2,1.3,(55,59,62,67),64);n('cel',T2,1.3,(43,55),80);n('vln',T2,1.3,(79,83),64);n('piz',T2,.4,(43,55,59,67),94);n('glk',T2,1,(91,),66);arp('harp',T2,(43,50,55,59,62,67,71,79),.06,.9,72);n('fag',T2+.62,.14,43,92);n('piz',T2+.62,.14,(31,43),86)
G=dict(obo2=.8,toy=.6,trp=.5,piz=1.05,cla=1.4,fag=1.4,glk=.42,flt=.55,obo=.5,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.55,trem=.6,bell=.4,cele=.7,bass=.6,timp=.9,mbx=.85,acc=1.25,tpt=.42,solo=.72,gtr=.7,whi=.35)
bus=dict(a=np.zeros((N,2)))
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(19.88,20.6),(24.96,25.10),(32.66,32.78)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.012*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.6,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.20*sr))
mu=dry+.42*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4.7,4.8,10,10.2,13.9,14,19.9,20.4,24.9,25.1,28.9,30.4,32.7,32.8,37.1,37.2,42],[1.45,1.45,1.4,1.4,1.15,1.15,1.15,1.15,1.5,1.5,1.5,1.5,1.3,1.2,.95,.95,1.15,1.1]);mu*=au[:,None]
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
for t_ in np.arange(.10,4.7,.394):needle(t_,.075)
swish(3.16,.5,.10);swish(4.70,.3,.10)
pop(6.98,660);pop(7.39,880);pop(9.14,740)
for k_ in range(30):needle(10.24+3.7*(k_/30)**.92,.05+.0016*k_)
swish(13.72,.40,.14);tock(14.36,.20);tock(14.62,.16)   # the cat flap
birds(14.6,19.8,.035,9);bus(14.55,2.1,.20);horn2(14.98,.045)
for t_ in np.arange(14.9,19.6,.366):swish(t_,.16,.028)
thud(19.42,.25)
birds(19.95,25.0,.040,9);wm=int(5.1*sr);add(bp(rng.normal(size=wm),200,900)*.5*np.sin(np.pi*np.linspace(0,1,wm))**.5,19.95,.035)
swish(22.52,.2,.08);pop(22.62,880);pop(23.36,660)
pop(25.9,880);pop(28.0,740);pop(28.11,1175);buzz(29.90,.42);dong(29.91,1318,.30);dong(30.05,1046,.24)
zipp(30.50,.62,.16);tock(31.12,.40);clink(31.14,.05)
m=int(.4*sr);w=np.arange(m)/sr
for d_ in(.0,.17,.33):scr=int(.12*sr);add(bp(rng.normal(size=scr),1800,7500)*np.sin(np.pi*np.linspace(0,1,scr))**.7,32.0+d_*.8,.16)
swish(32.30,.30,.12);shimmer(32.9,37.0,.028,60);birds(35.1,37.1,.03,4)
for t_ in(35.02,35.66,36.30):swish(t_-.12,.24,.11)
for t_ in np.arange(37.30,41.5,.40):needle(t_,.085)
paper(37.24,.24,.07)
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
import json;json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,4.7),(4.9,10),(10.2,13.9),(14,19.8),(20,22.8),(22.9,25),(25.1,29),(29,30.4),(30.4,32.7),(32.8,37.1),(37.2,41.9))})

M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
