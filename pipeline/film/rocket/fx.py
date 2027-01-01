exec(open('/home/claude/mm/pipeline/film/rain/fxr.py').read().split("wet=[k+.5")[0])
def patterf(t0,t1,g,k=70,lo=900):   # soft rain on moss and glass
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),lo,8500,1)*np.minimum(1,np.minimum(w/.18,(t1-t0-w)/.25)),t0,g*.34)
    for _ in range(int((t1-t0)*k)):u=rng.uniform(t0,t1);plop(u,rng.uniform(700,2100),g*rng.uniform(.25,.9)) if rng.random()<.7 else tup(u,g*.5,rng.uniform(1.6,3),rng.uniform(-.6,.6))
def squelch(t0,d,g,f0=240,f1=520):   # a small wet foot
    m=int(d*sr);q=np.linspace(0,1,m);fr=f0*(f1/f0)**q*(1+.12*np.sin(2*np.pi*17*q*d));add(bp(np.sin(2*np.pi*np.cumsum(fr)/sr)*.6+rng.normal(size=m)*.5,200,2600)*np.sin(np.pi*q)**.8*(.6+.4*np.sin(2*np.pi*23*q*d)),t0,g)
def eye(t,g,f=420):   # an eye on a stalk: boop, upwards
    m=int(.30*sr);q=np.arange(m)/sr;fr=f*(1+1.5*(1-np.exp(-q*16)));add(np.sin(2*np.pi*np.cumsum(fr)/sr+.9*np.sin(2*np.pi*26*q)*np.exp(-q*8))*np.minimum(1,q/.01)*np.exp(-q*11),t,g)
def cheer(t,d,g):   # a very small crowd
    m=int(d*sr);w=np.arange(m)/sr;x=sum(bp(rng.normal(size=m),f,f*1.35,1)*(1+.5*np.sin(2*np.pi*rng.uniform(4,9)*w+rng.uniform(0,6))) for f in(520,760,1100,1600));add(x*np.minimum(1,w/.08)*np.exp(-w*2.6),t,g)
squelch(.35,.8,.03);squelch(2.18,.45,.07,300,200);squelch(3.0,1.2,.05)
snap(4.80,.42);plink(4.88,1320,.05)
patterf(6.24,11.02,.085);swish(8.30,.2,.04);[swish(9.0+k*.604,.22,.035) for k in range(3)]
for k in range(9):pop((11.10+k*.085) if k<7 else 11.72+(k-7)*.085,760+45*k)
for k in range(12):paper(12.10+k*.105,.07,.10)
m=int(5.0*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),80,380,1)*np.minimum(1,np.minimum(w/.6,(5-w)/.4)),13.6,.012)
for t in(14.0,15.0,16.0):tock(t,.055,1.4);tock(t+.5,.040,1.2)
squelch(16.24,.70,.12,420,170);creak(17.0,.70,.07,200,130);knock(17.80,.30,1.5);clink(17.82,.03)
paper(18.68,.18,.10);knock(18.96,.14,2.2)
for k in range(3):swish(23.70+k*.527,.5,.07,(-.4,.4,0)[k])
m=int(1.55*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),250,900,1)*(.6+.4*np.sin(2*np.pi*.9*w))*np.minimum(1,np.minimum(w/.1,(1.55-w)/.1)),23.72,.06)
m=int(3.0*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),80,380,1)*np.minimum(1,np.minimum(w/.5,(3-w)/.3)),27.1,.013)
for t in(27.2,28.2,29.2):tock(t,.050,1.4);tock(t+.5,.036,1.2)
for a_,k_ in((31.85,4),(32.12,4),(32.39,4),(32.66,4),(32.96,4),(33.28,4),(33.56,4),(33.84,4),(34.10,4)):[tock(a_+j*.065,.06,2.6) for j in range(k_)]
pop(34.75,740);pop(35.22,880);pop(35.33,1175);buzz(35.96,.42);ping(35.97,1.05)
patterf(36.52,37.0,.15,110);patterf(36.8,42.44,.075,90);patterf(46.28,50.85,.055)
crackle_=[tock(37.50+k*.035,.07,2.8) for k in range(7)];eye(37.76,.22,420);eye(38.62,.22,520);squelch(39.38,1.45,.10,180,420)
for k in range(13):tock(39.46+1.40*(k/13)**.9,.09,1.6+k*.04)
squelch(40.96,.8,.10,260,520);swish(41.78,.25,.12);snap(41.82,.30);cheer(41.86,.9,.10)
paper(42.52,.25,.14);knock(42.78,.12,2.0);shimmer(44.3,46.2,.022,26);shimmer(48.1,49.6,.018,16);pop(48.10,880)
