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
def snipf(t,g=.16,pan=0):   # two blades and a stalk
    for u,f in((0,3900),(.035,5200)):m=int(.10*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.6*np.sin(2*np.pi*f*1.47*w))*np.exp(-w*70)*.5+bp(rng.normal(size=m),2500,9000)*np.exp(-w*120),t+u,g,pan)
def rustle(t,d,g,pan=0):
    m=int(d*sr);w=np.arange(m)/sr;e=np.abs(np.interp(w,np.linspace(0,d,int(d*28)+2),rng.random(int(d*28)+2)))**1.5;add(bp(rng.normal(size=m),1500,8500)*e*np.sin(np.pi*np.minimum(1,w/d))**.5,t,g,pan)
def dring(t,g):
    for k in range(9):m=int(.5*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*2350*w)+.6*np.sin(2*np.pi*3720*w)+.3*np.sin(2*np.pi*5900*w))*np.exp(-w*9),t+k*.042,g*(.5+.5*(k<7)),.2)
def gulpf(t,g):m=int(.22*sr);w=np.arange(m)/sr;f=150+260*(w/.22)**2;add(np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*w/.22)**.7,t,g)
def boingf(t,g,f0=170):m=int(.5*sr);w=np.arange(m)/sr;f=f0*(1+.35*np.sin(2*np.pi*13*w)*np.exp(-w*5));p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.exp(-w*7),t,g)
def windf(t0,t1,g):m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),200,900,1)*(.6+.4*np.sin(2*np.pi*.5*w))*np.minimum(1,np.minimum(w/.3,(t1-t0-w)/.3)),t0,g)
def bzz(t,d=.16,g=.06,f0=900,f1=1500,pan=0):   # the small buzzing voice of a bowerbird
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f_=f0+(f1-f0)*np.sin(np.pi*u*.6);p=2*np.pi*np.cumsum(f_)/sr;add((np.sin(p)+.5*np.sin(2.01*p)+.25*np.sin(3.1*p))*(.5+.5*np.sign(np.sin(2*np.pi*58*w)))*np.sin(np.pi*u)**.5,t,g,pan)
def crickets(t0,t1,g):
    t=t0
    while t<t1:
        for k in range(3):m=int(.030*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*4300*w)*np.sin(np.pi*w/.030),t+k*.045,g,rng.uniform(-.5,.5))
        t+=rng.uniform(.28,.42)
def clack(t,g,f=1500):m=int(.06*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.6*np.sin(2*np.pi*f*1.63*w))*np.exp(-w*95)+.5*bp(rng.normal(size=m),1500,7000)*np.exp(-w*190),t,g)
def china(t,g,f=2100):m=int(.5*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.51*w)+.3*np.sin(2*np.pi*f*2.33*w))*np.exp(-w*13),t,g)
bird(.10,.022);bird(2.0,.014);windf(0,2.7,.03)
[flap(.05+.24*k,.09) for k in range(3)];clack(.67,.20);flap(.72,.34);flap(.94,.20);swish(.76,.5,.10);swish(.70,1.1,.05);clack(.87,.08,1900);rustle(1.8,.14,.08)
bzz(3.52,.28,.050,700,1250)
clack(4.89,.20);clack(4.95,.10,1900);flap(4.96,.26)
for k in range(4):rustle(5.64+k*.24,.18,.17,-.1);clack(5.70+k*.24,.05,700)
swish(6.62,.16,.10);cut_(7.23,.13);cut_(7.29,.08);swish(7.62,.18,.09)
for k in range(6):clack(7.95+k*.10,.035,2300)
bzz(8.72,.10,.03);paper_(8.5,.05)
for k in range(5):clack(9.02+k*.10,.035,2300)
crunch(9.90,.12)
for k in range(17):crunch(10.20+k*.092,.075+.03*(k%3==0),rng.uniform(-.4,.4))
for k in range(5):rustle(10.33+k*.349,.10,.08)
for k in range(21):clack(12.58+k*.031,.075,1300+90*(k*7%11))
rustle(13.5,.15,.05);rustle(14.0,.12,.05)
clack(14.93,.14,1300);rustle(14.93,.25,.10);[rustle(15.50+k*.155,.10,.10) for k in range(4)];bzz(15.9,.10,.03);[rustle(16.27+k*.12,.10,.10) for k in range(2)];clack(16.80,.16,1300);rustle(16.80,.25,.10);bzz(17.30,.26,.055,800,1400)
rustle(18.3,.6,.14);paper_(18.95,.16);paper_(19.3,.10);paper_(20.58,.16);paper_(20.9,.08)
thud(22.97,.20);swish(22.93,.15,.10);bzz(23.30,.16,.05,900,1700)
crackle(24.1,27.7,.012,9);crickets(24.3,27.8,.008);puff(27.84,.22);crickets(28.1,29.2,.020)
for k in range(10):tick(29.50+k*.235+rng.uniform(-.015,.015),.085)
swish(31.78,.12,.05);pop(31.87,740);bzz(33.02,.14,.04);pop(33.52,880);pop(33.63,1175)
buzz(34.45,.40);ping(34.46,1.15);swish(34.60,.14,.06);bzz(35.37,.16,.045)
for k in range(13):crunch(35.88+k*.085,.085,rng.uniform(-.4,.4))
for k in range(23):pop(37.25+k*.043,620+45*(k*5%13)) if k%2==0 else clack(37.25+k*.043,.04,1500)
china(39.00,.05);swish(39.02,.3,.07);swish(39.84,.45,.05);china(41.05,.05);swish(41.07,.3,.07);china(41.36,.07,2500)
for k in range(3):crunch(42.05+k*.37,.09)
[rustle(43.95+k*.16,.10,.10,.4) for k in range(6)];bzz(44.95,.26,.10,1100,2300,-.2);clack(45.10,.16,1400);clack(45.17,.07,1700);rustle(45.24,.12,.10);bzz(45.56,.16,.05,1300,1900,.3)
for k in range(8):rustle(46.2+k*.17,.10,.07,.4-.1*k)
pop(48.05,700)
