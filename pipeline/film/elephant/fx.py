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
bird(.55,.030);bird(1.15,.022);swish(1.76,.75,.12);rustle(2.60,1.3,.12,.3);thud(2.62,.20)
tick(4.5,.05);tick(4.75,.05);tick(5.0,.05)
bird(5.9,.018);bird(6.6,.014)
for k in range(7):snipf(7.26+k*.27,.15,-.2)
rustle(7.25,1.9,.14,-.2)
pop(9.22,420);boingf(9.30,.11);rustle(9.3,.5,.08)
pop(10.03,620);tock(10.05,.16,1.3)
swish(10.66,.25,.07);bird(10.95,.035);bird(11.25,.02)
rustle(11.46,.85,.20);creakd(11.5,.5,.06,120,220);dring(12.62,.045);crunch(13.14,.16);gulpf(13.24,.20)
creakd(13.60,.45,.12,300,190);crunch(14.22,.18);gulpf(14.32,.20)
rustle(14.5,1.9,.13)
for k in range(5):thud(14.75+k*.33,.10);rustle(14.72+k*.33,.16,.12)
crunch(15.28,.14);paper_(15.0,.10);paper_(15.6,.08)
windf(16.5,23.2,.030);crunch(19.40,.05);crunch(22.4,.04)
windf(23.2,25.05,.05)
for k in range(11):tick(25.15+k*.155+rng.uniform(-.015,.015),.085)
swish(26.85,.12,.05);pop(26.94,740);windf(28.3,29.02,.05);pop(29.12,880);pop(29.23,1175)
buzz(29.86,.40);ping(29.87,1.15)
for k in range(8):snipf(30.78+k*.232,.19,.2)
rustle(30.8,1.9,.20,.2);swish(32.52,.3,.10);thud(32.62,.18)
boingf(35.30,.15,110);boingf(35.66,.13,95);swish(34.5,1.2,.05)
swish(36.5,1.1,.08)
for k in range(4):snipf(36.62+k*.385,.09,.2)
for k in range(5):crunch(39.05+k*.436,.05)
pop(39.07,700)
