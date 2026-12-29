exec(open('/home/claude/jureglavas/pipeline/film/chess/score.py').read().split("# GRANDAD'S CHESS")[0].replace('END=36.0','END=38.67'))
# THE SNOWMAN IN THE FREEZER, in G. A small waddling waltz-that-isn't: celesta + pizzicato + bassoon (him), sleigh bells far away; the year goes by in three keys; the peas -> the music stops, only the freezer hums;
# harp and strings get up with the message; full orchestra, horns and sleigh bells in the garden; bassoon for the last sign; warm strings to go home
IN.update(mbx=10,vib=11,tub=58)
for k in('mbx','vib','tub'):EV[k]=[]
STOP=18.36
def pad(t,d,b,c,v,i='slow'):n('cel',t,d,b,v+6);n(i,t,d,c,v)
T1=((0,79,.5),(.5,83,.5),(1,81,.25),(1.25,79,.25),(1.5,78,.5),(2,74,.75),(2.75,76,.25),(3,79,1.0))   # his tune: G B A G F# D E G
def tune(i,t0,k,v,tr=0,T=T1):
    for t,p,d in T:n(i,t0+t*k,d*k*1.4,p+tr,v)
# A him: oom-pah on pizz and bassoon, celesta tune
def oom(t,q,b,c,v=78,fg=1):   # one bar of 2 beats, q = beat
    n('piz',t,.3,(b,b+12),v);n('piz',t+q/2,.22,c,v-26);n('piz',t+q,.3,b+7 if b<48 else b-5,v-8);n('piz',t+1.5*q,.22,c,v-26)
    if fg:n('fag',t,q*.45,b+12,60);n('fag',t+q,q*.45,b+7,54)
q=.5875
for i,(b,c) in enumerate(((43,(59,62,67)),(48,(60,64,67)),(50,(57,60,66)),(43,(59,62,67)))):oom(.02+i*2*q,q,b,c);n('slow',.02+i*2*q,2*q,c,30)
tune('cele',.02,2*q/1.0*.98,92);tune('vib',.02,2*q*.98,60,-12)
# B Saturday: strings warm up, clarinet sings, then it slips
for i,(t,d,b,c) in enumerate(((4.93,1.3,48,(60,64,67)),(6.23,1.3,47,(59,62,67)),(7.53,.45,45,(60,64,69)))):pad(t,d,b,c,44);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),d/6,.7,52)
for t,p,d in((5.0,79,.4),(5.4,81,.2),(5.62,83,.6),(6.25,86,.4),(6.65,83,.2),(6.87,81,.55),(7.45,79,.2)):n('cla',t,d,p,72)
for k,p in enumerate((57,56,55,54)):n('fag',8.02+k*.12,.11,p,84)
n('fag',8.50,.22,43,96)
# the last lump: E minor, solo oboe, thin strings
pad(8.70,1.4,52,(59,64,67),40);pad(10.10,1.35,48,(60,64,67),38)
for t,p,d in((8.85,76,.5),(9.35,79,.5),(9.85,78,.3),(10.15,76,.3),(10.5,72,.8)):n('obo',t,d,p,66)
# C saved, dressed: each new thing gets its own note; then the year, one key up every time
pad(11.48,1.2,43,(59,62,67),40);n('piz',11.95,.3,(43,55),88)
for t,p in((12.80,79),(13.05,83),(13.30,86),(13.55,91)):n('mbx',t,.4,p,92);n('piz',t,.25,(p-24,p-12),84);n('glk',t,.3,p,40)
for (t,e),tr,ins in zip(((13.92,14.72),(14.72,15.40),(15.40,17.36)),(0,2,-3),('flt','cla','fag')):
    d=(e-t)
    if tr!=-3:
        oom(t,d/2,43+tr,(59+tr,62+tr,67+tr),84,0);n('slow',t,d,(59+tr,62+tr,67+tr),38)
        for k,p in enumerate((79,83,86,83)):n(ins,t+k*d/4,d/4*.9,p+tr,76);n('mbx',t+k*d/4,.4,p+tr,56)
    else:   # Halloween: minor, bassoon on tiptoe
        for i,(b,c) in enumerate(((40,(59,64,67)),(47,(57,63,66)))):oom(t+i*.98,.49,b,c,84,0)
        for k,(o,p) in enumerate(((0,64),(.245,67),(.49,66),(.735,64),(.98,63),(1.225,66),(1.47,71))):n('fag',t+o,.2,p-12,88);n('cele',t+o,.3,p+12,52)
        n('trem',t,.98,(64,67),30);n('trem',t+.98,.98,(63,66),32)
# December: his tune starts again, a bit slower... and never finishes
for i,(b,c) in enumerate(((43,(59,62,67)),)):oom(17.38,.49,b,c,70)
tune('cele',17.38,.98,84,0,T1[:3]);n('slow',17.38,.97,(59,62,67),30)
# D the message: C major to G, harp, pizz; it starts to walk, then to run
for i,(t,d,b,c) in enumerate(((20.75,1.0,48,(60,64,67)),(21.75,.95,50,(62,66,69)),(22.70,.95,52,(59,64,67)),(23.65,1.0,48,(60,64,67)),(24.65,1.0,45,(60,64,69)),(25.65,1.03,50,(62,66,72)),(26.68,1.07,48,(60,64,67,72)),(27.75,1.07,50,(62,66,69,74)))):
    pad(t,d,b,c,38+4*i);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),d/6,.8,50+3*i);n('piz',t,.3,(b-12 if b>50 else b,b),64+4*i)
    if i>1:n('piz',t+d/2,.3,c,54+4*i)
    if i>4:n('vln',t,d,[p+12 for p in c[-3:]],40+14*(i-4));n('horn',t,d,c[:2],44+12*(i-4));n('timp',t,.3,43 if i%2 else 38,40+14*(i-5))
for t,p,d in((20.85,76,.4),(21.25,79,.5),(21.8,81,.3),(22.1,78,.6),(22.75,79,.4),(23.2,83,.4),(23.7,84,.5),(24.25,83,.3),(24.65,81,.45),(25.15,84,.45),(25.65,86,.4),(26.1,84,.5)):n('cla' if t<23.6 else 'flt',t,d,p,70)
for k,p in enumerate((67,69,71,72,74,76,78,79)):n('vln',27.75+k*.133,.12,p+7,70+4*k);n('flt',27.75+k*.133,.12,p+12,70)
for k in range(8):n('timp',27.75+k*.133,.06,38,52+7*k)
# E the garden: his tune, big, in G, horns and violins, sleigh bells
G0=28.82;Q=.70;FN=((43,(62,67,71,74)),(48,(64,67,72,76)),(50,(62,66,69,74)),(43,(62,67,71,79)))
for i,(b,c) in enumerate(FN):
    t=G0+i*Q;n('bass',t,Q,b-12 if b>47 else b,92);n('cel',t,Q,(b,b+7),88);n('slow',t,Q,c,82);n('horn',t,Q,(c[0]-12+0,c[1]-12),78);n('timp',t,.5,43 if b in(43,48) else 38,92);n('cho',t,Q,c[:3],54);arp('harp',t,(b+12,c[0],c[1],c[2],c[3],c[3]+5),Q/6,.8,70);n('piz',t+Q/2,.25,c[:3],80)
tune('vln',G0,2*Q*.5*1.0,104);tune('horn',G0,Q,94,-12);tune('flt',G0,Q,80,12);tune('glk',G0,Q,52)
# F the freezer again: tiptoe, a held breath, then the bassoon says it: next!
n('piz',31.66,.3,(38,50),70);n('piz',31.96,.3,(42,54),66);n('piz',32.26,.3,(45,57),70)
n('trem',31.66,1.25,(60,66),28)
for t,p,d in((33.01,55,.16),(33.21,59,.16),(33.41,62,.16),(33.61,67,.40)):n('fag',t,d,p,96);n('cele',t,d,p+24,70);n('piz',t,.2,p,70)
n('piz',33.96,.3,(43,55),92);n('fag',33.96,.25,43,98)
# G dusk: home, warm
for i,(t,d,b,c) in enumerate(((34.32,1.05,48,(60,64,67,76)),(35.37,1.0,47,(62,67,71,74)),(36.37,.95,50,(60,66,69,74)),(37.32,1.34,43,(59,62,67,71)))):
    n('bass',t,d,b-12 if b>47 else b,70);n('cel',t,d,(b,b+7),72);n('slow',t,d,c,66);n('vln',t,d,[p+12 for p in c[1:3]],58);n('horn',t,d,c[:2],48);arp('harp',t,(b,c[0],c[1],c[2],c[3],c[2]+12),.165,.9,60)
for t,p,d in((34.36,76,.5),(34.86,79,.5),(35.37,78,.25),(35.62,76,.25),(35.88,74,.45),(36.37,72,.45),(36.84,74,.45),(37.32,79,1.2)):n('cele',t,d*1.4,p+12,68);n('pno',t,d*1.4,p,62)
n('glk',37.36,1.2,91,54)
G=dict(piz=1.05,cla=1.4,fag=1.3,glk=.40,flt=.55,obo=.7,pno=1.0,vln=.62,slow=.52,cel=.75,cho=.5,harp=.8,horn=.5,trem=.7,bell=.4,cele=.62,bass=.6,timp=.9,mbx=.75,vib=.5)
mu=np.zeros((N,2))
for k in EV:
    if EV[k]:x=stem(k);print(k,round(float(abs(x).max()),3));mu+=x*G[k]
dry=mu.copy();CUTS=[(STOP,20.68),(32.41,32.94)]
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);dry[s_:e_]*=np.exp(-np.arange(e_-s_)/(.015*sr))[:,None]
def verb(x,T,lp,seed):
    r=np.random.default_rng(seed);m=int(T*sr);ir=r.normal(size=(m,2))*np.exp(-np.linspace(0,7.5,m))[:,None];ir=sosfilt(butter(1,lp,fs=sr,output='sos'),ir,axis=0);ir/=np.sqrt((ir**2).sum(0));return np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
W=verb(dry,2.4,4200,1);tl=np.ones(N)
for p_,q_ in CUTS:s_=int(p_*sr);e_=int(q_*sr);tl[s_:e_]=np.exp(-np.arange(e_-s_)/(.22*sr))
mu=dry+.40*W*tl[:,None]
mu/=abs(mu).max();mu=np.tanh(mu*2.2)/2.2*1.7
au=np.interp(np.arange(N)/sr,[0,4.9,5,11.4,11.6,17.3,17.5,20.7,26,28.76,28.82,30.86,31.56,31.66,34.26,34.36,38.66],[1.2,1.15,1.0,1.0,1.1,1.15,1.1,1.05,1.05,1.0,1.12,1.18,1.0,1.1,1.1,1.0,1.0]);mu*=au[:,None]
fx=np.zeros((N,2));bp=lambda x,lo,hi,o=2:sosfilt(butter(o,[lo,hi],'band',fs=sr,output='sos'),x)
def add(x,t,g,pan=0):
    i=int(t*sr);x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,pan));fx[i:i+len(x),1]+=x*g*(1+min(0,pan))
def thud(t,g,f=70):
    m=int(.4*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(f*q+2.2*(1-np.exp(-q*30))))*np.exp(-q*16)+.35*bp(rng.normal(size=m),300,2500)*np.exp(-q*60),t,g)
def pop(t,f=880):
    m=int(.35*sr);q=np.arange(m)/sr;add((np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.5*q))*np.exp(-q*14),t,.13)
def buzz(t,d=.40):
    m=int(d*sr);q=np.arange(m)/sr;x=np.sign(np.sin(2*np.pi*165*q))*.4+np.sin(2*np.pi*82*q)*.6+rng.normal(size=m)*.12;add(bp(x,70,1100)*np.minimum(1,np.minimum(q/.02,(d-q)/.04)),t,.30)
def seal(t,g=.5):   # the rubber seal of a freezer door: a kiss, then a rattle of the shelf
    m=int(.13*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),250,2600)*np.sin(np.pi*q/.13)**2*(.4+.6*(q>.05)),t,g);thud(t+.10,g*.55,58)
    for k in range(3):w=np.arange(int(.09*sr))/sr;add(np.sin(2*np.pi*(2100+430*k)*w)*np.exp(-w*60),t+.12+.028*k,g*.05,rng.uniform(-.4,.4))
def tink(t,f,g):w=np.arange(int(.25*sr))/sr;add((np.sin(2*np.pi*f*w)+.4*np.sin(2*np.pi*f*2.76*w))*np.exp(-w*26),t,g)
def rustle(t0,d,g):   # a bag of frozen peas on the move
    m=int(d*sr);q=np.arange(m)/sr;e_=np.interp(q,np.linspace(0,d,14),np.r_[0,rng.uniform(.25,1,12),0]);add(bp(rng.normal(size=m),1800,9000)*e_,t0,g*.35)
    for _ in range(int(d*130)):w=np.arange(int(.018*sr))/sr;add(np.sin(2*np.pi*rng.uniform(1400,4200)*w)*np.exp(-w*260),t0+rng.uniform(0,d),g*rng.uniform(.1,.6),rng.uniform(-.5,.3))
def crunch(t,g):   # a boot in fresh snow
    m=int(.22*sr);q=np.arange(m)/sr;x=bp(rng.normal(size=m),500,5200)*(rng.random(m)<.35)*np.sin(np.pi*np.minimum(1,q/.22))**1.2;add(x,t,g,rng.uniform(-.4,.4))
def bells(t0,t1,st,g):   # sleigh bells
    t=t0;k=0
    while t<t1:
        for _ in range(7):w=np.arange(int(.16*sr))/sr;add(np.sin(2*np.pi*rng.uniform(4200,8200)*w)*np.exp(-w*rng.uniform(24,45)),t+rng.uniform(0,.035),g*(1 if k%2==0 else .55)*rng.uniform(.4,1),rng.uniform(-.6,.6))
        t+=st;k+=1
q=np.arange(N)/sr;hum=np.sin(2*np.pi*50*q)+.55*np.sin(2*np.pi*100*q+.6)+.30*np.sin(2*np.pi*150*q)+.12*np.sin(2*np.pi*300*q);air=bp(rng.normal(size=N),120,900,1)
he=np.interp(q,[0,2.3,2.4,4.9,4.95,11.45,11.5,17.3,17.38,18.4,18.7,20.6,20.7,31.6,31.66,32.36,32.46,34.26,34.32,38.66],[.020,.020,.012,.012,0,0,.013,.013,.016,.020,.042,.042,0,0,.006,.008,.026,.022,0,0]);fx+=((hum*.8+air*.55)*he)[:,None]
seal(.0,.35)
m=int(.55*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),200,1800)*np.sin(np.pi*w/.55)**2,2.33,.05)   # pull back
w=np.arange(int(.30*sr))/sr;add(bp(rng.normal(size=len(w)),1500,6000)*np.sin(np.pi*w/.3)**2,8.06,.10);tink(8.52,3100,.10);tink(8.58,2600,.07);thud(8.52,.12,130)   # paper slips, magnet hits the floor
def drops(t0,t1,g):
    for _ in range(int((t1-t0)*9)):w=np.arange(int(.08*sr))/sr;f=rng.uniform(700,1900);add(np.sin(2*np.pi*(f*w+f*5*w*w))*np.exp(-w*60),rng.uniform(t0,t1),g*rng.uniform(.2,1),rng.uniform(-.6,.6))
drops(8.65,11.4,.055);w=np.arange(int(2.85*sr))/sr;add(bp(rng.normal(size=len(w)),700,6000,1)*np.minimum(1,np.minimum(w/.1,(2.85-w)/.1)),8.62,.018)
w=np.arange(int(.42*sr))/sr;add(bp(rng.normal(size=len(w)),900,4200)*np.sin(np.pi*w/.42)**2,11.50,.09);tink(11.93,1850,.13)   # the saucer slides in
for t in(13.92,14.72,15.40,17.38):seal(t-.07,.62)
rustle(18.20,.72,.20);thud(18.92,.10,90)
seal(32.2,.70)
buzz(26.72,.42);buzz(26.90,.42);pop(20.78,740);pop(22.69,740);pop(24.45,880);pop(24.55,1175)
for k in range(9):crunch(28.88+k*.275,.16 if k<5 else .09)
for t in(28.82+.55,29.92):crunch(t-.02,.30);thud(t-.02,.16,85)   # Leo lands
bells(28.82,31.56,.175,.018);bells(34.36,37.96,.35,.007)
w=np.arange(int(4.4*sr))/sr;add(bp(rng.normal(size=len(w)),180,800)*(.6+.4*np.sin(w*1.3))*np.minimum(1,np.minimum(w/.3,(4.4-w)/.6)),34.26,.018)
m=int(2.2*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(38*w+16*(1-np.exp(-w*9))/9*3))*np.exp(-w*5.5),STOP+.25,.22)
fx+=.10*verb(fx,.9,5000,5)
vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.10
for k,(t,_) in PJ.items():
    t+=O
    x,s=sf.read(f'l_{k}.wav');x=resample_poly(x,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x)
    x/=np.sqrt((x[abs(x)>.02]**2).mean());i=int(t*sr);vo[i:i+len(x)]+=x[:N-i,None]*({'1':.16,'4':.155,'6':.178,'8':.165}.get(k,.157));VT[k]=(t,t+len(x)/sr)
vo+=.05*verb(vo,.5,5000,9)
e=np.sqrt(np.convolve((vo**2).mean(1),np.ones(9600)/9600,'same').clip(0));duck=1-.80*np.clip(e/.035,0,1)
y=vo+mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
fo=np.ones(N);q=int(.5*sr);fo[-q:]=np.linspace(1,0,q);y*=fo[:,None];y=np.tanh(y*1.25)/1.1;y*=.9/abs(y).max();sf.write('mix.wav',y,sr)
json.dump(VT,open('vt.json','w'));r=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*sr):int(b*sr)]**2).mean())+1e-9),1);print({k:r(*k) for k in((0,2.3),(2.4,4.5),(4.6,4.9),(5,8.4),(8.7,11.4),(11.5,13.7),(13.9,17.2),(17.4,18.3),(19,20.6),(20.7,23),(23,25.99),(26.09,28.76),(28.86,30.76),(30.86,31.56),(31.66,32.36),(32,34.26),(34.36,38.46))})
M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
