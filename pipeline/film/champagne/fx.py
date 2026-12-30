def cork(t,g=1):   # the pop: a hollow thump in the neck, a burst of gas
    m=int(.5*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(150*q+9*(1-np.exp(-q*45))))*np.exp(-q*22)*1.1+np.sin(2*np.pi*(620*q-900*q*q))*np.exp(-q*48)*.8+.9*bp(rng.normal(size=m),500,9000)*np.exp(-q*60),t,.62*g);m=int(1.7*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),2200,11000)*np.exp(-q*3.2)*(1-np.exp(-q*90)),t+.01,.16*g)
def fizz(t0,t1,g):
    m=int((t1-t0)*sr);q=np.arange(m)/sr;f=np.minimum(1,np.minimum(q/.1,(t1-t0-q)/.3));add(bp(rng.normal(size=m),4500,14000)*f,t0,g*.35)
    for _ in range(int((t1-t0)*70)):u=rng.uniform(t0,t1-.03);k=int(.012*sr);w=np.arange(k)/sr;add(np.sin(2*np.pi*rng.uniform(4000,9000)*w)*np.exp(-w*400),u,g*rng.uniform(.3,1.6),rng.uniform(-.5,.5))
def glug(t0,t1,g):   # filling a glass: the note climbs
    m=int((t1-t0)*sr);q=np.arange(m)/sr;u=q/(t1-t0);f=np.minimum(1,np.minimum(q/.06,(t1-t0-q)/.12));p=2*np.pi*np.cumsum(480+900*u**1.5+60*np.sin(2*np.pi*11*q))/sr;add((np.sin(p)*.25*(.5+.5*np.sin(2*np.pi*11*q))+bp(rng.normal(size=m),700,5200)*.7)*f,t0,g)
def purr(t0,t1,g):
    m=int((t1-t0)*sr);q=np.arange(m)/sr;f=np.minimum(1,np.minimum(q/.2,(t1-t0-q)/.2));add(bp(rng.normal(size=m),70,420)*(np.sin(2*np.pi*24*q)>-.1)*(.7+.3*np.sin(2*np.pi*.9*q))*f,t0,g)
def hum(t0,t1,g):
    m=int((t1-t0)*sr);q=np.arange(m)/sr;f=np.minimum(1,np.minimum(q/.05,(t1-t0-q)/.05));add((np.sin(2*np.pi*100*q)+.5*np.sin(2*np.pi*200*q)+.25*bp(rng.normal(size=m),80,500))*f,t0,g)
swish(.0,.55,.20);slide(.0,.45,.05);tock(.62,.22);paper(.10,.5,.12);swish(2.05,.5,.16);paper(2.12,.9,.12)
swish(4.02,.4,.10);paper(5.6,.35,.07)
for T,f in((8.80,1),(10.82,1.06),(12.83,1.12),(15.12,1.2)):paper(T,.18,.20);tock(T+.15,.30,f);paper(T+.35,.3,.07)
thud(7.27,.25);jangle(7.45,.05);swish(9.35,.3,.10);thud(9.45,.16);swish(11.38,.3,.10);toot(11.95,.13);toot(12.25,.09,620);swish(13.38,.3,.08);purr(13.5,15.9,.11)
thud(15.95,.20);swish(15.95,.4,.14);hum(15.97,17.60,.05)
clink(18.62,.10);clink(18.70,.06)
clink(20.12,.030);swish(22.22,.3,.10);thud(22.35,.10);jangle(22.9,.03)
for k in range(8):tick(24.45+k*.5,.13*(1 if k%2 else .8))
swish(28.42,.45,.14);thud(28.88,.10);pop(30.30,740);pop(31.95,740);pop(32.95,880);pop(33.06,1175)
buzz(34.72,.40);dong(34.73,1175,.32);dong(34.88,1568,.26);buzz(35.08,.36);dong(35.09,1318,.26);dong(35.22,1760,.20)
thud(35.92,.24);swish(35.90,.35,.13);hum(35.95,36.68,.05)
cork(37.27);fizz(37.32,39.9,.045);shimmer(37.3,38.6,.05,46)
for t,g,p in((36.78,.20,-.5),(37.62,.30,.5),(38.10,.22,-.4),(38.8,.2,.6),(39.4,.16,-.6)):boom(t,g,p,10)
glug(38.34,39.80,.13);clink(40.62,.05);toot(38.05,.06,600)
swish(39.95,.35,.10);swish(40.10,.3,.12);thud(40.42,.42);clink(40.44,.05);paper(40.45,.3,.07)
