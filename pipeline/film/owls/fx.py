def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def hoot(t,g,f=392,pan=0,d=.34):   # one owl, far away
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;fr=f*(1+.05*np.sin(np.pi*np.minimum(1,u*1.3))-.05*u);p=2*np.pi*np.cumsum(fr)/sr;x=(np.sin(p)+.14*np.sin(2*p)+.10*bp(rng.normal(size=m),300,900))*np.sin(np.pi*np.minimum(1,u))**.7;add(x,t,g,pan)
def hoo(t,g,f=392,pan=0):hoot(t,g,f,pan,.42);hoot(t+.58,g*.7,f*.98,pan,.16);hoot(t+.78,g,f,pan,.44)
def chi(t,g,f=1.0,pan=0):   # glazed pottery put down on wood
    m=int(.20*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*175*f*q)*np.exp(-q*38)+.45*np.sin(2*np.pi*1260*f*q)*np.exp(-q*55)+.30*np.sin(2*np.pi*2310*f*q)*np.exp(-q*70)+.3*bp(rng.normal(size=m),900,5000)*np.exp(-q*160),t,g,pan)
def creak(t,d,g,f0=240,f1=380):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u;p=2*np.pi*np.cumsum(f)/sr;x=np.sign(np.sin(p))*(.5+.5*np.sin(2*np.pi*(18+10*u)*w));add(bp(x+.3*rng.normal(size=m),300,2600)*np.sin(np.pi*u)**.6,t,g,-.1)
def squeak(t,d,g,f0=700,f1=1100,pan=.1):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+40*np.sin(2*np.pi*31*w);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*43*w)),t,g,pan)
def turn(t,g,k=14,d=.18):   # many little heads turn
    for _ in range(k):chi(t+rng.uniform(0,d),g*rng.uniform(.3,1),rng.uniform(1.3,2.4),rng.uniform(-.6,.6))
def fwump(t,g):m=int(.5*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),90,1100)*np.exp(-w*9)+1.2*np.sin(2*np.pi*(62*w-20*w*w))*np.exp(-w*9),t,g)
def leaves(t,d,g):
    for _ in range(40):m=int(.04*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2200,8000)*np.exp(-w*90),t+d*rng.random(),g*rng.uniform(.2,1),rng.uniform(-.5,.5))
def breath(t0,t1,g):m=int((t1-t0)*sr);w=np.linspace(0,1,m);add(bp(rng.normal(size=m),120,600)*np.sin(np.pi*w),t0,g)
paper(.12,.26,.16);pop(.36,520);chi(.62,.16,1.2);turn(.50,.05,10,.22)
turn(2.22,.10,26,.20);hoot(2.46,.10,392,.3,.30);tick(3.30,.2)
chi(4.60,.34,.9);paper(4.74,.14,.06);swish(7.04,.14,.05);pop(7.5,700);tick(8.62,.30);swish(9.58,.14,.05)
chi(10.80,.38,.8);thud(10.80,.14);chi(11.12,.05,2.0)
snap(12.88,.34);swish(13.84,.14,.05)
for k in range(4):tock(13.92+k*.45,.12,1.25 if k%2 else 1.0)
A=json.load(open('land.json'))
for k,t in enumerate(A):chi(t,.085+.02*rng.random(),rng.uniform(.9,1.9),rng.uniform(-.6,.6))
creak(17.46,.34,.05,150,210);squeak(17.64,.22,.030,520,700);creak(18.10,.34,.06,160,240);squeak(18.18,.24,.034,560,820);swish(18.80,.22,.10);fwump(19.10,.55);thud(19.12,.40);leaves(18.95,.9,.05);turn(19.16,.06,5,.12);hoot(19.58,.09,300,0,.36)
chi(20.60,.16,1.8);tock(20.60,.10,1.2);paper(21.55,.40,.12);paper(22.1,.25,.05);paper(24.14,.3,.14)
breath(24.2,27.5,.008);turn(26.60,.035,14,.5)
for k in range(17):tick(27.72+k*.108,.085);chi(27.74+k*.108,.03,2.6)
swish(29.50,.12,.05);pop(29.58,740);pop(32.12,880);pop(32.23,1175);chi(32.46,.05,2.4)
buzz(33.07,.40);ping(33.08,1.15);pop(33.72,620)
for k in range(7):turn(34.24+k*.42,.045,9,.05)
thud(37.45,.42);chi(37.45,.10,.7);thud(37.73,.42);chi(37.73,.10,.8);paper(38.02,.2,.13);paper(38.14,.2,.13);pop(38.24,500);pop(38.36,600);turn(37.36,.05,12,.2);turn(38.95,.10,24,.14)
hoot(38.60,.05,420,.4,.2)
snap(41.34,.45);hoo(42.10,.085,392,-.4);hoo(43.72,.055,466,.5);hoot(44.62,.045,311,0,.4)

chi(6.41,.12,1.1);chi(6.62,.10,1.15)
