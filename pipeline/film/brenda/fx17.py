def snore(t,g,f=74):
    for d,fr,a in((.42,f*1.15,.8),(.50,f*.8,1)):
        m=int(d*sr);w=np.arange(m)/sr;p=(w*fr)%1;x=np.exp(-p*7)*(1+.5*rng.normal(size=m));add(bp(x-x.mean(),90,1300)*np.sin(np.pi*w/d)**1.2,t,g*a,.25);t+=d+.06
def alarm(t0,d,g):
    for k in range(int(d*26)):m=int(.12*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*(1.03 if k%2 else 1)*w) for f,a in((2150,1),(3340,.6),(5120,.35)))*np.exp(-w*26),t0+k/26,g*(1-.3*k/(d*26)),.2)
def glug(t0,t1,g):
    m=int((t1-t0)*sr);q=np.arange(m)/sr;u=q/(t1-t0);f=np.minimum(1,np.minimum(q/.06,(t1-t0-q)/.12));p=2*np.pi*np.cumsum(420+800*u**1.5+60*np.sin(2*np.pi*11*q))/sr;add((np.sin(p)*.3*(.5+.5*np.sin(2*np.pi*11*q))+bp(rng.normal(size=m),500,3800)*.7)*f,t0,g)
def birds(t0,t1,g,k):
    for _ in range(k):
        u=rng.uniform(t0,t1-.3);f=rng.uniform(2900,4600);pan=rng.uniform(-.7,.7);gg=g*rng.uniform(.3,1)
        for j in range(rng.integers(2,5)):m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(f*w+rng.choice((-1,1))*7000*w*w))*np.sin(np.pi*w/.07)**2,u+j*.10,gg,pan)
def wind(t0,t1,g):
    m=int((t1-t0)*sr);q=np.arange(m)/sr;f=np.minimum(1,np.minimum(q/.3,(t1-t0-q)/.3));add(bp(rng.normal(size=m),220,700)*(.6+.4*np.sin(q*2.1))*f,t0,g)
def baa(t,d,g,f0=330):   # a sheep: a buzzy throat, two vowel bands, a bleating wobble
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0*(1+.10*np.sin(np.pi*np.minimum(1,u*2.2))-.22*u**2)*(1+.035*np.sin(2*np.pi*11.5*w));p=np.cumsum(f)/sr%1;x=np.exp(-p*9)+.12*rng.normal(size=m)*(p<.4);x=x-x.mean()
    y=1.0*bp(x,620,1050)+.75*bp(x,1500,2100)+.30*bp(x,2500,3400)+.35*bp(x,220,500);y*=(.58+.42*np.sin(2*np.pi*11.5*w+.6))*np.minimum(1,np.minimum(w/.045,(d-w)/.16));y/=abs(y).max();add(y,t,g,.05)
def owl(t,g):
    for t_,d in((0,.22),(.34,.42)):m=int(d*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(410*w-40*w*w))*np.sin(np.pi*w/d)**.8,t+t_,g,-.4)
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def crick(t0,t1,g):
    for u in np.arange(t0,t1,.42):
        for j in range(4):m=int(.03*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*4300*w)*np.sin(np.pi*w/.03),u+j*.045,g,.5)
birds(.0,5.2,.045,13);wind(0,6.7,.028);baa(6.36,.36,.0);swish(5.50,.28,.07);tock(5.86,.10,.6)
for t in(5.95,6.16,6.38,6.58):munch(t)
swish(6.68,.14,.06);thud(6.92,.30);tock(6.92,.12,.6);thud(7.04,.32);tock(7.05,.12,.55);birds(6.8,8.5,.02,3)
for k in range(5):tick(8.62+k*.155,.16)
alarm(9.25,1.68,.060);swish(10.72,.2,.12);thud(10.92,.62);tock(10.93,.2,.5);snore(11.36,.16)
swish(12.08,.12,.06)
for k in range(3):
    for j in range(2):m=int(.07*sr);w=np.arange(m)/sr;add(np.sign(np.sin(2*np.pi*980*w))*.5*np.minimum(1,(.07-w)/.01),12.76+k*.16+j*.08,.030)
crick(13.2,14.7,.018);click(13.42,.5);owl(13.62,.05)
thud(15.02,.26);tock(15.03,.20,.8);clink(17.42,.09);tock(17.42,.16,1.5);clink(17.78,.09);tock(17.78,.16,1.4);paper(20.80,.16,.08)
for t,p in((14.95,-.3),(16.65,.3),(18.45,0)):boom(t,.055,p,4)
for t in(21.30,21.80,22.30):tick(t,.20)
birds(21.7,22.6,.014,2);snore(21.55,.045)
pop(25.62,740);pop(27.42,880);pop(27.53,1175)
buzz(29.19,.42);ping(29.20,1.0);buzz(30.10,.44);ping(30.12,.9);swish(30.50,.14,.10);swish(30.68,.14,.10);thud(30.62,.14)
wind(31.3,33.4,.035);birds(33.0,35.6,.035,8);glug(34.52,35.42,.16);clink(35.44,.05)
snore(36.00,.20);snore(37.22,.20)
clink(40.62,.10);tock(40.62,.24,1.3);thud(40.63,.16)
for t,p in((38.35,-.3),(39.55,.3),(40.8,0)):boom(t,.05,p,4)
for t0,p in((41.85,-.2),(42.6,.3),(43.3,0),(43.9,-.4),(44.5,.4),(45.1,0)):boom(t0,.14,p,12)
baa(45.42,.62,.17)

for k in range(24):tick(23.08+k*.088+rng.uniform(-.015,.015),.075)
swish(25.52,.12,.05)

for t_ in(5.86,7.50,11.45,13.55,21.85):pop(t_,700)
for k_,f_ in enumerate((784,988,1175)):pop(33.20+k_*.07,f_)
