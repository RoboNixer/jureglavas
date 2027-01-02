exec(open("keys.py").read());T_K=[27.42+.10*i for i in range(len(KT))]
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def squeak(t,d,g,f0=1500,f1=2300,pan=.1):
    m=int(d*sr);w=np.arange(m)/sr;u=w/d;f=f0+(f1-f0)*u+60*np.sin(2*np.pi*31*w);p=2*np.pi*np.cumsum(f)/sr;add((np.sin(p)+.4*np.sin(2*p))*np.sin(np.pi*u)**.6*(.7+.3*np.sin(2*np.pi*43*w)),t,g,pan)
def crunch(t,g,pan=0):
    for k in range(5):
        u=t+.018*k+rng.uniform(0,.008);m=int(.03*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),700,5200)*np.exp(-w*150),u,g*rng.uniform(.5,1),pan)
def wind(t0,t1,g):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;x=bp(rng.normal(size=m),180,900)*(.55+.45*np.sin(2*np.pi*.37*w+1))*np.minimum(1,np.minimum(w/.3,(t1-t0-w)/.15).clip(0));add(x,t0,g)
def rustle(t,g,pan=0):m=int(.20*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2200,8000)*np.sin(np.pi*w/.20)**2*(rng.random(m)>.35),t,g,pan)
def wood(t,g,f=1.0,pan=0):m=int(.16*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*260*f*w)*np.exp(-w*42)+.6*np.sin(2*np.pi*655*f*w)*np.exp(-w*70)+.35*bp(rng.normal(size=m),600,4200)*np.exp(-w*130),t,g,pan)

def clack(t,g,pan=0):   # wheels over a joint: da-dum
    for o,k in((0,1),(.085,.8)):
        m=int(.07*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*92*w)*np.exp(-w*60)*1.2+.5*bp(rng.normal(size=m),500,2600)*np.exp(-w*110)),t+o,g*k,pan)
def rumble(t0,t1,g,lo=60,hi=420):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),lo,hi)*(.8+.2*np.sin(2*np.pi*1.9*w))*np.minimum(1,np.minimum(w/.15,(t1-t0-w)/.12).clip(0)),t0,g)
def flap(t,g,pan=0,d=.16):m=int(d*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),180,1500)*np.sin(np.pi*w/d)**2*(1+.6*np.sin(2*np.pi*31*w)),t,g,pan)
def toot(t,d,g):m=int(d*sr);w=np.arange(m)/sr;e=np.minimum(1,np.minimum(w/.03,(d-w)/.12).clip(0));add(sum(np.sin(2*np.pi*f*w+.02*np.sin(2*np.pi*5*w))+.35*np.sin(4*np.pi*f*w) for f in(370,466,554))*e*.33,t,g,.1)
# train beds: outside passing by | inside
for a,b,g in((1.92,3.46,.085),(5.08,6.62,.08),(10.62,12.4,.05),(24.42,26.05,.05),(36.76,43.2,.045)):rumble(a,b,g,70,700)
for a,b in((3.48,5.06),(6.66,7.80),(9.28,10.58),(13.38,19.40),(20.93,24.40),(26.15,31.0),(31.05,33.93)):rumble(a,b,.05)
t=2.0
for a,b,st,g in((2.0,3.4,.62,.11),(3.6,5.0,.62,.09),(5.15,6.6,.55,.11),(6.8,7.8,.55,.08),(9.4,10.5,.62,.08),(10.7,12.0,.5,.05),(13.5,19.3,.62,.07),(21.0,24.3,.62,.06),(24.5,26.0,.62,.05),(26.3,31.0,.62,.05),(31.2,33.8,.62,.07),(36.8,42.4,.62,.07)):
    u=a
    while u<b:clack(u,g,.25*np.sin(u));u+=st
# cloths
for k in range(3):flap(.15+k*.71,.22,(-.3,.3)[k%2],.26)
for k in range(2):flap(2.3+k*.71,.15,(.3,-.3)[k%2],.26)
[flap(5.2+k*.33,.05,.2,.07) for k in range(5)];[flap(7.9+k*.60,.15,(-.2,.2)[k%2],.22) for k in range(3)];flap(7.84,.2,0,.12);[wood(7.95+.05*k,.05,2.2,.3) for k in range(4)]
bird(5.3,3,.03);bird(8.1,3,.03,3000,-.3);swish(11.95,.18,.06);flap(12.05,.2,0,.3);flap(12.45,.16,0,.26);pop(12.62,620);wind(10.65,13.3,.03);rustle(11.1,.03);rustle(12.6,.03)
pop(6.76,980);[tick(6.9+.11*k,.05) for k in range(6)]
# crisps
for u,g in((9.5,.10),(9.72,.07)):[rustle(u+.03*k,g,.1) for k in range(4)]
for u in(9.98,10.16,10.32):crunch(u,.20)
[rustle(13.5+.05*k,.05) for k in range(4)];crunch(13.72,.08);rustle(13.98,.12);rustle(14.05,.12);[crunch(14.25+.07*k,.06*(.8**k),(-.2,.2)[k%2]) for k in range(7)];wood(14.42,.10,.7)
swish(15.9,.20,.07);[flap(16.05+.42*k,.04,(-.3,.3)[k%2],.14) for k in range(8)]
[flap(19.5+k*.71,.16,(-.3,.3)[k%2],.26) for k in range(2)];[flap(21.1+k*.71,.06,(-.3,.3)[k%2],.24) for k in range(2)];wind(24.42,26.1,.035);flap(24.7,.07,.2,.26);flap(25.4,.06,-.2,.26)
# phone
for k in range(len(KT)):tick(T_K[k]+rng.uniform(-.015,.015),.085)
swish(29.08,.12,.05);pop(29.17,740);pop(29.82,880);pop(29.93,1175)
buzz(31.73,.40);ping(31.74,1.15)
# up
squeak(32.38,.16,.010,500,900);flap(32.5,.26,0,.34);swish(32.45,.3,.10);[flap(33.0+k*.38,.14,(-.3,.3)[k%2],.24) for k in range(3)]
toot(33.5,.18,.05);toot(33.74,.30,.05)
flap(34.5,.20,.2,.30);wood(34.92,.14,.6,.3);crunch(34.96,.12,.3);wind(33.95,35.1,.03)
[flap(35.2+k*.39,.05,.2,.08) for k in range(4)];swish(36.72,.16,.06);[flap(36.85+.27*k,.07,(-.35,.35,0)[k%3],.14) for k in range(20)];toot(41.55,.16,.05);toot(41.76,.34,.055)
