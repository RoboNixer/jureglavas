def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def bell2(t,g=.5):   # ding dong
    for u,f in((0,880),(.42,698.5)):
        m=int(1.5*sr);w=np.arange(m)/sr;x=sum(a*np.sin(2*np.pi*f*k*w)*np.exp(-w*d) for k,a,d in((1,1,2.6),(2.01,.45,4),(3.02,.25,7),(5.4,.12,16)));add(x*np.minimum(1,w/.002),t+u,g*.26)
def shaker(t,g):m=int(.05*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),5200,12000)*np.sin(np.pi*np.minimum(1,w/.05))**1.5,t,g,.25)
def cut_(t,g,pan=0):   # a fork on china
    m=int(.10*sr);w=np.arange(m)/sr;f=rng.uniform(2600,3800);add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.52*w))*np.exp(-w*60),t,g,pan)
def creakd(t,d,g,f0=240,f1=380):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u;p=2*np.pi*np.cumsum(f)/sr;x=np.sign(np.sin(p))*(.5+.5*np.sin(2*np.pi*(18+10*u)*w));add(bp(x+.3*rng.normal(size=m),300,2600)*np.sin(np.pi*u)**.6,t,g,-.1)
def squeak(t,d,g,f0=1500,f1=2300,pan=.1):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+60*np.sin(2*np.pi*31*w);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*43*w)),t,g,pan)
def drip_(t,g):m=int(.12*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(900*w+2600*w*w))*np.exp(-w*38),t,g)
def crunch(t,g,pan=0):
    for k in range(5):
        u=t+.018*k+rng.uniform(0,.008);m=int(.03*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),700,5200)*np.exp(-w*150),u,g*rng.uniform(.5,1),pan)
def flap(t,g):m=int(.22*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),180,1500)*np.exp(-w*16)*(1+.8*np.sin(2*np.pi*19*w)),t,g)
def bird(t,g):
    for k in range(3):m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(3100*w+4500*w*w*(1 if k%2 else -1)))*np.sin(np.pi*w/.07),t+k*.10,g,.4)
for t,g in SHK:shaker(t,g)
bell2(.58,1.0);bird(2.2,.02);swish(3.02,.18,.05);tock(3.14,.10,1.6);thud(3.5,.05)
creakd(6.12,.55,.05);thud(6.74,.16);flap(6.9,.05);[swish(7.0+k*.21,.14,.03) for k in range(4)]
swish(8.02,.22,.05);pop(8.64,620);pop(8.76,820);pop(10.32,420);pop(10.44,360)
[squeak(a,.24,.018,700+k*120,1000+k*160) for k,a in enumerate((11.80,12.20))];drip_(11.93,.14);swish(12.46,.14,.07);tock(12.5,.09,1.2);dong(12.95,1568,.10)
flap(13.50,.05);thud(13.92,.30);thud(14.12,.30);pop(14.07,700);flap(15.62,.14);swish(15.62,.22,.09);tock(15.80,.14,1.1);pop(16.17,700)
for k in range(11):cut_(17.62+k*.335+rng.uniform(-.05,.05),.028,(-.4,.4)[k%2])
for t in(17.95,18.76,20.06):pop(t,860);pop(t+.1,1100)
swish(18.70,.14,.05);swish(20.0,.14,.05)
for k in range(9):tick(21.62+k*.10*1.35+rng.uniform(-.01,.01),.085)
swish(24.06,.14,.05);tock(24.70,.20,.7);dong(24.71,1760,.05);bird(24.3,.03);crunch(25.05,.10)
pop(25.47,740);pop(25.58,990);swish(25.95,.5,.05)
for k in range(4):cut_(26.0+k*.27,.02,(-.4,.4)[k%2])
for t in(30.95,31.45,31.95,32.45):swish(t-.06,.16,.05)
for k in range(17):tick(33.75+k*.172+rng.uniform(-.015,.015),.085)
swish(36.95,.12,.05);pop(37.02,740);pop(37.57,880);pop(37.68,1175)
buzz(39.06,.42);ping(39.07,1.15)
bell2(39.97,1.05)
for t in(40.10,42.06,42.19,42.32,42.45):crunch(t,.13,.2 if t>41 else -.1)
flap(42.1,.06);creakd(42.72,.34,.04,260,420);dong(42.9,1046,.06)
squeak(46.95,.10,.012,900,1200);thud(47.27,.16);thud(47.44,.16);pop(47.5,900)
for k in range(4):cut_(48.3+k*.37,.022,(-.3,.3)[k%2])
bell2(51.44,.55)
