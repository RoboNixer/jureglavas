def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def beep(t,f=1900,d=.09,g=.06,pan=0):
    m=int(d*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*f*w)+.25*np.sin(2*np.pi*3*f*w))*np.minimum(1,np.minimum(w/.004,(d-w)/.012)),t,g,pan)
def claw(t,g,pan=0):   # claws on tiles or boards
    m=int(.035*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2400,8500)*np.exp(-w*260)+.6*np.sin(2*np.pi*900*w)*np.exp(-w*190),t,g,pan)
def crunch(t,g,pan=0):
    for k in range(5):
        u=t+.018*k+rng.uniform(0,.008);m=int(.03*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),700,5200)*np.exp(-w*150),u,g*rng.uniform(.5,1),pan)
def kib(t0,d,g,k=46,pan=.15):   # dry food falls into a china bowl
    for j in range(k):
        u=t0+d*(j/k)+rng.uniform(0,.03);m=int(.07*sr);w=np.arange(m)/sr;f=rng.uniform(1500,3900);e=1-.55*j/k;add(np.sin(2*np.pi*f*w)*np.exp(-w*90)*e+.9*bp(rng.normal(size=m),1200,6000)*np.exp(-w*190),u,g*rng.uniform(.4,1),pan)
def ratch(t0,d,g,pan=0):
    k=0
    while k*.034<d:tick(t0+k*.034,g*(.7+.3*(k%3==0)));k+=1
def whine(t,d,g,f0=620,f1=420):   # a dog who has understood
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+35*np.sin(np.pi*u);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*u)**.5*(.85+.15*np.sin(2*np.pi*27*w)),t,g,.1)
def squeak(t,d,g,f0=1500,f1=2300,pan=.1):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+60*np.sin(2*np.pi*31*w);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*43*w)),t,g,pan)
def clock_(t0,t1,g,q=.5):
    k=0
    while t0+k*q<t1:tock(t0+k*q,g,1.5+.35*(k%2));k+=1
def pathx(t):u=min(1,max(0,(t-.50)/3.62));return 6.60*(u*u*(3-2*u)*.35+u*.65)
for k in range(3):crunch(.03+k*.15,.16)
_p=0
for i in range(int(3.62*400)):
    t=.50+i/400;ph=pathx(t)/.44*4
    if int(ph)>_p:_p=int(ph);claw(t,.11*(1 if _p%2 else .75),-.15 if _p%2 else .15)
for t in(1.10,2.23,3.27):swish(t-.12,.26,.05)
crunch(4.24,.17);crunch(4.40,.16)
swish(4.58,.2,.05);ratch(4.86,1.08,.16);tock(6.00,.16,1.1);dong(6.02,523,.16)
for k,(t,f) in enumerate(((6.95,1900),(7.38,1900),(7.82,1900),(8.28,1400))):beep(t,f,.10,.075);tock(t-.02,.12,1.6)
beep(8.40,1100,.16,.06)
ratch(9.02,.72,.14);tock(9.76,.16,1.0);swish(9.82,.25,.05);ratch(10.47,.72,.14);tock(11.21,.16,.9);swish(11.27,.25,.05)
for k in range(4):tick(11.62+k*.5,.55);tick(11.70+k*.5,.28)
for k in range(5):tick(13.62+k*.5,.26)
for k in range(9):thud(13.9+k*.24,.035)
for T_ in(16.06,18.36,20.78):swish(T_+.02,.35,.06,.3);kib(T_+.70,.66,.10);crunch(T_+1.62,.15);crunch(T_+1.82,.15);crunch(T_+2.02,.14)
beep(23.36,1500,.07,.05);beep(23.75,1700,.07,.05);beep(24.15,2000,.16,.06);pop(25.76,660);pop(25.98,760);pop(26.20,880)
clock_(26.75,30.0,.055,.5);squeak(28.74,.34,.016,1100,1500);claw(29.1,.05)
for k in range(15):tick(30.32+k*.155+rng.uniform(-.015,.015),.085)
swish(32.50,.12,.05);pop(32.57,740);pop(33.0,880);pop(33.11,1175)
crunch(31.08,.14);crunch(31.30,.14);crunch(31.55,.14);crunch(33.46,.15);whine(33.86,.50,.055)
buzz(35.57,.42);ping(35.58,1.15)
for k in range(8):beep(36.04+k*.098,(1900,1500,2100)[k%3],.05,.055);tock(36.04+k*.098,.07,1.6)
beep(36.87,2300,.30,.07);swish(37.05,.35,.06);thud(37.35,.14)
dong(37.52,523,.5);dong(37.53,659,.34);dong(37.54,784,.30);dong(37.82,523,.30);dong(38.12,523,.24)
for t in(38.46,38.72,38.98):swish(t,.28,.09,rng.uniform(-.5,.5));tock(t+.26,.10,1.4)
for k in range(8):claw(39.2+k*.13,.05)
swish(40.50,.4,.06);kib(40.92,.62,.11,40)
for k in range(4):tick(41.66+k*.5,.40)
for k in range(8):thud(41.8+k*.21,.03)
for k in range(5):beep(43.55+k,1700,.05,.022)
dong(48.06,1046,.14)
