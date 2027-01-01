def creak(t0,d,g,f0=180,f1=330):
    m=int(d*sr);q=np.linspace(0,1,m);fr=f0+(f1-f0)*q+22*np.sin(q*19);p=np.cumsum(fr)/sr;x=((p*1.0)%1<.10).astype(float)-.1;add(bp(x,300,3600)*np.sin(np.pi*q)**.5*(.6+.4*np.sin(q*37)),t0,g,-.1)
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def brush(t0,t1,q,g):
    k=0
    while t0+k*q<t1:
        m=int(.22*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2500,9000)*np.sin(np.pi*w/(.22))**2,t0+k*q,g*(1 if k%2 else .5),.3);k+=1
def whirr(t0,t1,g,r=26,pan=0):   # a flywheel: a hum with a soft click for every tooth
    m=int((t1-t0)*sr);w=np.arange(m)/sr;u=np.minimum(1,w/.35);f=60+70*u;x=np.sin(2*np.pi*np.cumsum(f)/sr)*.5+.25*np.sin(4*np.pi*np.cumsum(f)/sr)+.35*bp(rng.normal(size=m),300,1600)*(.6+.4*np.sin(2*np.pi*np.cumsum(4+5*u)/sr));x*=np.minimum(1,w/.08)*np.minimum(1,(t1-t0-w)/.10);add(x,t0,g,pan);t=t0
    while t<t1-.02:tick(t,g*.9);t+=1/(r*(.5+.5*min(1,(t-t0)/.35)))
def dring(t,g,pan=0):   # a bicycle bell
    for k in range(2):
        m=int(.55*sr);w=np.arange(m)/sr;tr=.6+.4*np.sign(np.sin(2*np.pi*23*w));add((np.sin(2*np.pi*2240*w)+.5*np.sin(2*np.pi*3390*w)+.3*np.sin(2*np.pi*5100*w))*np.exp(-w*7)*np.where(w<.22,tr,.7),t+k*.20,g,pan)
def flump(t,g,pan=0):   # heavy cloth lands
    m=int(.34*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),120,1300)*np.exp(-w*15)*1.4+np.sin(2*np.pi*(78*w-40*w*w))*np.exp(-w*16)*.9+.4*bp(rng.normal(size=m),2500,8000)*np.exp(-((w-.06)/.05)**2),t,g,pan)
def squeak(t,d,g,f0=1500,f1=2300,pan=.4):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+60*np.sin(2*np.pi*31*w);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*43*w)),t,g,pan)
def boingf(t,g,f=190):
    m=int(.5*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(f*w+5*np.sin(2*np.pi*11*w)*np.exp(-w*5)))*np.exp(-w*7),t,g)
for k in range(12):tock(.18+k*.37,.05,1.6+.3*(k%2))
brush(.06,4.5,.37,.040);swish(.02,.9,.05);pop(2.76,520)
click(4.72,1.1);tick(4.74,.7);swish(4.76,.25,.10);swish(5.30,.34,.18);flump(5.34,.30);clink(5.42,.05);dring(5.62,.05)
pop(6.50,700);swish(6.44,.3,.08);dring(6.95,.05);clink(6.60,.05)
whirr(8.24,9.68,.085);dring(8.34,.055);whirr(6.5,7.4,.02)
swish(10.80,.26,.12);flump(11.05,.62);tock(11.07,.12,.7)
swish(12.46,.26,.12);flump(12.70,.72);thud(12.71,.3)
swish(13.45,.18,.09);flump(13.62,.34);tock(13.63,.22,1.1);swish(14.32,.14,.07);clink(14.45,.08);tock(14.46,.16,1.9)
squeak(15.35,.28,.022);squeak(15.75,.24,.020,2200,1500);squeak(16.35,.22,.018)
swish(16.75,.5,.06)
for k in range(4):swish(17.08+k*.15,.14,.10-.01*k)
flump(18.10,.20)
for k in range(3):tock(18.6+k*.5,.05,1.6+.3*(k%2))
swish(19.40,.45,.08);pop(20.00,990);pop(20.10,1318)
for k in range(5):tock(21.4+k*.5,.030,1.6+.3*(k%2))
flump(26.97,.36);tock(26.98,.10,1.0)
for k in range(22):tick(28.74+k*.13+rng.uniform(-.015,.015),.075)
swish(31.68,.12,.05);pop(31.74,740);pop(32.22,880);pop(32.33,1175);squeak(33.72,.20,.03,900,520,0);tock(33.92,.14,1.9);tick(34.25,.3)
brush(34.92,37.6,.34,.036);swish(36.84,.2,.10);flump(37.05,.60)
swish(37.62,.1,.05);buzz(38.36,.42);ping(38.37,1.1)
whirr(39.02,39.95,.085);dring(39.10,.05);swish(40.10,.34,.16);pop(40.40,1046)
dring(41.16,.050);whirr(41.1,42.6,.030);bird(41.5,4,.010)
click(42.95,1.1);tick(42.97,.6)
for k in range(5):tock(43.1+k*.33,.045,1.6+.3*(k%2))
swish(44.2,.6,.07);creak(45.25,.45,.05,240,330);pop(44.97,520);boingf(45.10,.05,150)
pop(46.38,620);dring(49.76,.045)
