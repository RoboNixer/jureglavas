def needlesnd(t0,d,g,k=60):   # dry needles pattering down on boards
    for _ in range(k):
        u=t0+rng.random()*d if d>1 else t0+rng.exponential(d*.4);m=int(.018*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2600,9500)*np.exp(-w*420),u,g*rng.uniform(.25,1),rng.uniform(-.6,.6))
    m=int(d*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),3200,9000)*np.sin(np.pi*q**.4)**2,t0,g*.35)
def scrape(t0,d,g,pan=.4):   # cardboard over wood
    m=int(d*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),180,1800)*np.sin(np.pi*q)**.6*(.7+.3*np.sin(q*60)),t0,g,pan)
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def links(t0,t1,g):   # a chain running round
    k=int((t1-t0)*42)
    for i in range(k):u=t0+(t1-t0)*i/k+rng.uniform(-.008,.008);m=int(.05*sr);w=np.arange(m)/sr;f=rng.uniform(1700,4600);add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.53*w)+.5*rng.normal(size=m))*np.exp(-w*95),u,g*rng.uniform(.4,1),.3*math.sin(i*.4))
def rollc(t0,d,g,p0,p1):   # suitcase wheels on boards
    m=int(d*sr);w=np.arange(m)/sr;x=bp(rng.normal(size=m),120,900)*(.55+.45*(np.sin(2*np.pi*11*w)>.6))*np.sin(np.pi*np.minimum(1,w/d))**.5;add(x,t0,g,(p0+p1)/2)
import math
scrape(.03,.62,.10);thud(.42,.18);boing=stretch(1.10,.18,.07,180,420);knock_=thud(1.16,.42);swish(1.10,.16,.10);scrape(1.72,.70,.09)
needlesnd(0,2.6,.03,26)
swish(2.62,.3,.05);needlesnd(2.95,1.05,.10,150);tock(3.92,.12,2.4)
swish(4.12,.16,.06);swish(5.82,.14,.06);stretch(5.90,.22,.05,300,620);swish(6.80,.14,.06);pop(7.12,520);tock(7.14,.22,1.6);swish(8.76,.2,.07);clink(8.9,.02)
tock(11.42,.05,3.0);needlesnd(11.12,.10,.03,3);tick(11.50,.10)
for t in(11.95,12.50,13.02,13.46):snap(t-.02,.13)
rollc(20.32,1.1,.085,.3,.8)
for k in range(36):tick(21.50+k*.12,.11+.05*(k%6==0))
needlesnd(21.7,3.4,.030,170)
for t,f in((21.62,740),(22.40,780),(23.08,830),(23.72,900)):pop(t,f)
pop(25.03,560)
pop(26.12,740);pop(29.00,880);pop(29.11,1175)
buzz(31.03,.42);ping(31.05,1.0);buzz(31.70,.40);ping(31.72,.9)
dong(32.62,880,.30);dong(32.80,698,.26);rollc(32.76,.42,.09,.8,.3);needlesnd(32.9,1.2,.02,14)
links(36.62,37.95,.055);swish(37.98,.2,.05);clink(38.0,.025)
m=int(.12*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*1900*w)*.6+np.sin(2*np.pi*820*w)+.8*bp(rng.normal(size=m),900,7000))*np.exp(-w*70),38.36,.42);thud(38.37,.16)
thud(39.92,.20);tock(39.94,.20,.8)
for t,p in((39.6,-.3),(40.3,.2),(41.05,-.1),(41.7,-.4),(42.3,.3),(42.9,0),(43.6,-.2)):boom(t,.15,p,12)
