beat(0,DUR,turn=T('s1'),seed=1818,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def glide(t,d,f0,f1,g=.16):
    n=int(d*SR);x=np.linspace(0,1,n);f=f0+(f1-f0)*x;ph=2*np.pi*np.cumsum(f)/SR;add(sfx,(np.sin(ph)+.35*np.sin(2*ph))*np.sin(np.pi*x)**.5*.5,t,g)
def yip(t,g=.12): glide(t,.12,700,1300,g);glide(t+.16,.12,750,1350,g)
def tick(t,g=.12): add(sfx,tone(2200,.03,.02)*.6,t,g)
A,B1,L1,C1,C2,S2,F,EN=SC[:8]
thud(A['tagAt'],.3)
t=B1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for i in range(18): tick(t+.3+(i+1)*5.6/18)
t=L1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for i in range(2): buzz(t+.2+i*.5,.25)
glide(t+1.4,.9,1500,1700,.06)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=S2['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.7,.4);chime(t+.75);yip(t+S2['leadAt']+.5)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.2);yip(t+.4);yip(t+1.3);pop(t+F['tagAt'],.22);sparkle(t+1.0)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
