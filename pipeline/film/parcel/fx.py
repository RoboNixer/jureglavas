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

def knock_(t,g,f=1.0):   # knuckles and brass on a wooden door
    m=int(.30*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(150*f*w+1.5*(1-np.exp(-w*60))))*np.exp(-w*26)+.5*np.sin(2*np.pi*412*f*w)*np.exp(-w*55)+.35*bp(rng.normal(size=m),700,4200)*np.exp(-w*120)+.14*np.sin(2*np.pi*1870*w)*np.exp(-w*26),t,g)
def paper_(t,g,d=.16):m=int(d*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),1800,8000)*np.sin(np.pi*w/d)*(.5+.5*np.sin(2*np.pi*34*w)**2),t,g,.1)
def waves(t0,t1,g):m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),250,2600,1)*(.45+.55*np.sin(np.pi*w/(t1-t0))**2)*np.minimum(1,np.minimum(w/.15,(t1-t0-w)/.15)),t0,g)
def gull(t,g):
    for k in range(3):m=int(.16*sr);w=np.arange(m)/sr;f=1500-2600*(w-.03)**1*.9;p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*w/.16),t+k*.21,g*(1-.2*k),-.4)
def crackle(t0,t1,g,k=22):
    for _ in range(int((t1-t0)*k)):u=rng.uniform(t0,t1);m=int(.02*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),900,6500)*np.exp(-w*300),u,g*rng.uniform(.2,1),rng.uniform(-.3,.3))
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),60,320,1)*np.minimum(1,np.minimum(w/.2,(t1-t0-w)/.2)),t0,g*.5)
def puff(t,g):m=int(.30*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),400,3800,1)*np.sin(np.pi*np.minimum(1,w/.30))**1.2,t,g)
def crunchb(t,g):
    for k in range(4):m=int(.03*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),900,5200)*np.exp(-w*120),t+k*.035,g)
pop(.36,700);pop(.46,940);crunchb(1.52,.07);swish(3.06,.42,.16);flap(3.10,.14);thud(3.34,.14)
swish(5.16,.34,.08);tock(6.52,.10,1.5);swish(6.92,.45,.07);cut_(6.95,.05);cut_(7.2,.03,.3);thud(7.06,.22)
for t in(8.72,9.30,9.88,10.46):paper_(t-.05,.16);thud(t+.02,.05)
paper_(7.99,.10)
crackle(11.28,13.15,.07);cut_(12.2,.03,.1)
waves(13.15,14.98,.10);gull(13.3,.035);swish(13.52,.2,.05)
flap(15.2,.10);flap(15.45,.08);swish(15.2,.6,.09);pop(15.86,420);flap(16.0,.05)
tick(17.62,.05);tick(18.3,.04);tick(18.9,.04)
puff(21.28,.10)
for k in range(12):tick(22.45+k*.15+rng.uniform(-.015,.015),.085)
swish(25.08,.12,.05);pop(25.17,740);pop(26.32,880);pop(26.43,1175)
buzz(27.73,.40);ping(27.74,1.15)
knock_(28.62,.55);knock_(28.80,.50,.94)
bird(29.5,.018);paper_(30.9,.12);pop(31.0,880);pop(31.30,520);pop(31.40,680)
crackle(31.95,34.0,.05);flap(34.3,.06);flap(34.9,.04)
pop(36.46,300);flap(36.44,.16);paper_(36.5,.16,.3);swish(36.45,.45,.12);tock(36.92,.24,.9);dong(36.92,1568,.10);cut_(36.97,.06);cut_(37.12,.07,-.3);cut_(37.28,.07,.3)
crackle(37.85,41.5,.05);cut_(38.3,.04,-.2);cut_(39.1,.035,.1);swish(39.82,.5,.06)
pop(42.16,700);pop(42.26,940)
knock_(45.46,.34);knock_(45.72,.42,.94)
