beat(0,DUR,turn=T('s1'),seed=1712,key=56)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def click(t,g=.3): add(sfx,bp(noise(.03),1500,6000)*env(int(.03*SR),.001,.008),t,g);add(sfx,tone(420,.06,.015,(1,2.3))*.6,t,g)
def shutter(t,g=.4): click(t,g);click(t+.07,g*.8);add(sfx,tone(2400,.5,.16)*.12,t+.02,g)
def glide(t,d,f0,f1,g=.16):
    n=int(d*SR);x=np.linspace(0,1,n);f=f0+(f1-f0)*x;ph=2*np.pi*np.cumsum(f)/SR;add(sfx,(np.sin(ph)+.2*np.sin(2*ph))*np.sin(np.pi*x)**.5*.5,t,g)
def hanger(t,g=.16): add(sfx,tone(2100,.12,.03,(1,1.52,2.3))*.5,t,g);add(sfx,whoosh(.22),t,g)
A,DG,S1,C1,C2,S2,F,EN=SC[:8]
glide(A['droopAt'],.45,520,240,.14);pop(A['say'][0]['at'],.2);shutter(A['flash'][0],.4)
t=DG['t0'];add(sfx,whoosh(.3),t-.05,.16);pop(t+DG['smugAt'],.16)
t=S1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for l in S1['lies']: pop(t+l[1],.16)
for d in S1['days'][1:]:
    for i in range(4): hanger(t+d[1]+i*.08,.14)
thud(t+S1['soldAt']+.08,.45);glide(t+S1['soldAt']+.45,.4,330,220,.1)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=S2['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.25,.4);chime(t+.3)
for i in range(5): hanger(t+S2['takeAt']+i*S2['gap'],.1);add(sfx,tone(520*1.122**i,.14,.05,(1,2))*.5,t+S2['takeAt']+i*S2['gap']+.4,.24)
pop(t+S2['loveAt'],.2);glide(t+S2['loveAt']+.05,.35,420,760,.12)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.2);sparkle(t+.15);shutter(t+F['flash'][0],.34)
for i in range(3): glide(t+F['dogAt']+i*.33,.22,330+i*60,560+i*70,.16)
pop(t+F['say'][0]['at'],.2);shutter(t+F['flash'][1],.4)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
