# after render: remux mix.wav with a limiter (peak)
beat(0,DUR,turn=T('s1'),seed=2016,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def click(t,g=.3): add(sfx,bp(noise(.03),1500,6000)*env(int(.03*SR),.001,.008),t,g);add(sfx,tone(420,.06,.015,(1,2.3))*.6,t,g)
def sweep(t,d,f0,f1,g=.2):
    n=int(d*SR);x=np.linspace(0,1,n);nz=noise(d)[:n];b=bp(nz,min(f0,f1),max(f0,f1)*2.2);add(sfx,b[:n]*np.sin(np.pi*x**.6),t,g)
def bell(t,g=.2):
    for f,a in ((2093,.7),(4190,.35),(5600,.2)): add(sfx,tone(f,.9,.28,(1,2.01))*a,t,g)
def woof(t,g=.3,p=1.):
    n=int(.17*SR);x=np.arange(n)/SR;f=(330-900*x)*p;ph=2*np.pi*np.cumsum(f)/SR
    y=(np.sin(ph)+.6*np.sin(2*ph)+.4*np.sin(3*ph))*np.exp(-x*17)*(1-np.exp(-x*260));y=y+.35*bp(noise(.17)[:n],500,1900)*np.exp(-x*22);add(sfx,y*.6,t,g)
def munch(t,g=.2): add(sfx,bp(noise(.07),300,1600)*env(int(.07*SR),.004,.03),t,g)
A,BF,DS,C1,C2,S2,F,EN=SC[:8]
bell(.1,.2);sweep(A['slip'],.7,900,350,g=.12);click(A['slip']+.95,.35);pop(A['say'][0]['at'],.2)
t=BF['t0'];add(sfx,whoosh(.35),t-.08,.2);d=t+BF['dkAt'];add(sfx,whoosh(.25),d-.14,.24);thud(d+.12,.4)
for i in range(6): munch(d+.2+i*.11,.3)
u=t+BF['upAt'];sweep(u,.35,350,1500,g=.2);pop(u+.06,.2);pop(t+BF['say'][0]['at'],.18)
t=DS['t0'];add(sfx,whoosh(.35),t-.08,.2)
for i,g in enumerate(DS['dogs']):
    if g[0]>=0: thud(t+g[0]+.28,.22);woof(t+g[0]+.36,.16,[1,1.5,1.25,.85,1.35][i])
for q in DS['days'][1:]: click(t+q[0],.3)
thud(t+DS['tagAt']+.1,.35)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.4);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=S2['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.35,.4);chime(t+.4);pop(t+S2['say'][0]['at'],.2);thud(t+S2['robAt']+.3,.34);woof(t+S2['robAt']+.42,.22,.8)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.22);bell(t+.1,.14);sweep(t+F['phAt'],.35,400,1500,g=.16);pop(t+F['say'][0]['at'],.2);sparkle(t+F['say'][0]['at']+.1)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
