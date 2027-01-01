exec(open('/home/claude/mm/pipeline/film/pumpkin/fx15.py').read().split("windy(0,3.9,.05)")[0])
def drive(t0,t1,g):   # a little engine and the wind over the roof
    m=int((t1-t0)*sr);w=np.arange(m)/sr;e=np.minimum(1,np.minimum(w/.10,(t1-t0-w)/.10));f=52+3*np.sin(w*1.7);p=2*np.pi*np.cumsum(f)/sr;x=.5*np.sin(p)+.35*np.sign(np.sin(p*2))*.5+.2*np.sin(p*3.01);add(bp(x,45,420)*(1+.25*np.sin(w*41))*e,t0,g*.9);add(bp(rng.normal(size=m),350,2600,1)*(.7+.3*np.sin(w*2.3))*e,t0,g*.55)
def china(t,g,f=1.0,pan=0):   # a cup put down on something hard
    m=int(.42*sr);w=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*fr*f*w)*np.exp(-w*dc) for fr,a,dc in((1180,1,26),(2460,.7,34),(3910,.4,48),(6020,.25,60)))+.5*bp(rng.normal(size=m),800,5200)*np.exp(-w*130),t,g,pan);thud(t,g*.8)
def slosh(t,g,f=1):
    m=int(.34*sr);w=np.arange(m)/sr;u=w/.34;add(bp(rng.normal(size=m),260*f,1300*f,1)*np.sin(np.pi*u)**2*(.6+.4*np.sin(u*22)),t,g)
    for _ in range(3):plop(t+rng.uniform(.05,.25),rng.uniform(420,900)*f,g*.5)
def gulp(t,g):
    for d,f0,f1,a in((0,170,330,1),(.09,240,150,.7)):
        m=int(.10*sr);w=np.linspace(0,1,m);fr=f0+(f1-f0)*w;add(np.sin(2*np.pi*np.cumsum(fr)/sr)*np.sin(np.pi*w)**.7,t+d,g*a)
def pourt(t0,t1,g):   # tea into a cup: the pitch rises as it fills
    m=int((t1-t0)*sr);w=np.arange(m)/sr;u=w/(t1-t0);e=np.minimum(1,np.minimum(w/.08,(t1-t0-w)/.10));add(bp(rng.normal(size=m),500,3600,1)*e*.5,t0,g)
    for k in range(int((t1-t0)*34)):
        z=rng.uniform(0,1);k_=int(.05*sr);w=np.arange(k_)/sr;f=380+900*z+rng.uniform(-80,80);add(np.sin(2*np.pi*(f*w+f*3*w*w))*np.exp(-w*60),t0+z*(t1-t0-.06),g*rng.uniform(.3,.9),rng.uniform(-.2,.2))
def scrub(t,g):m=int(.13*sr);w=np.linspace(0,1,m);add(bp(rng.normal(size=m),900,4200,1)*np.sin(np.pi*w)**1.5,t,g,.1)
drive(0,4.28,.085);[slosh(t,.09) for t in(.35,1.1,1.85,2.6)];[china(t,.035,1.15) for t in(.62,1.48,2.9)]
swish(4.24,.25,.10);shimmer(4.8,6.1,.020,22);plop(4.85,520,.10)
rubt=paper(6.5,.3,.03,lo=700);slosh(6.9,.07);china(8.06,.34);slosh(8.1,.08);[thud(8.55+k*.17,.13-.015*k) for k in range(5)];thud(9.06,.20)
swish(9.90,.14,.07);thud(10.13,.30);swish(10.93,.14,.07);china(11.13,.30,1.05);clink(11.14,.015)
drive(11.93,13.14,.11);slosh(12.1,.10);slosh(12.6,.10);china(12.35,.05,1.1)
china(13.22,.16)
for t,f in((14.05,1.25),(15.12,1.6),(16.85,2.1)):swish(t-.06,.14,.08);china(t+.13,.27,f)
drive(17.80,19.24,.10);[china(t,.045,2.2) for t in(17.95,18.4,18.85)];swish(17.75,.5,.05,.3);swish(18.5,.5,.05,-.3)
water(19.28,21.02,.05);[scrub(19.30+k*.12,.10) for k in range(7)];[plop(rng.uniform(19.3,21.0),rng.uniform(500,1400),.03) for _ in range(12)];swish(20.1,.3,.06);plop(20.55,380,.12)
china(21.07,.10);pourt(21.32,22.72,.13);bird(21.5,3,.02);bird(22.2,2,.018,3000,-.3)
china(23.02,.10,2.9);clink(23.05,.012)
for k in range(9):tick(24.70+.235*k,.16);tick(24.70+.235*k+.11,.10)
swish(26.68,.12,.05);pop(26.74,740);pop(27.44,880);pop(27.55,1175)
buzz(28.62,.42);ping(28.63,1.05)
for t in(29.80,30.18,30.54,30.88):gulp(t,.12)
shimmer(31.05,32.2,.010,14)
for t,f in((33.78,1.25),(34.20,1.6),(34.58,2.1),(34.90,2.9)):china(t,.05,f)
swish(35.30,.35,.05);china(36.84,.30);tock(38.02,.08,1.3);swish(38.0,.2,.06)
for k in range(5):gulp(39.50+k*.185,.30)
pop(40.44,990);shimmer(40.42,41.1,.03,16)
drive(41.20,46.2,.05)
r2=np.random.default_rng(5)
for t in np.arange(41.25,45.9,.145):china(t+r2.uniform(-.03,.03),r2.uniform(.025,.075)*(1 if t<43.3 else .45),r2.choice((1.25,1.6,2.1,2.9)),r2.uniform(-.5,.5))
pop(43.45,880)
