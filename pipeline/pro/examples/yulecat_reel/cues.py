beat(0,DUR,turn=T('s1'),seed=1717,key=53)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def glide(t,d,f0,f1,g=.16,vib=0):
    n=int(d*SR);x=np.linspace(0,1,n);f=(f0+(f1-f0)*x)*(1+vib*np.sin(x*d*2*np.pi*7));ph=2*np.pi*np.cumsum(f)/SR;add(sfx,(np.sin(ph)+.35*np.sin(2*ph)+.12*np.sin(3*ph))*np.sin(np.pi*x)**.5*.5,t,g)
def meow(t,g=.14): glide(t,.22,420,760,g);glide(t+.2,.42,760,390,g,.02)
def purr(t,d,g=.2):
    n=int(d*SR);x=np.arange(n)/SR;add(sfx,bp(noise(d),60,420)[:n]*(.5+.5*np.sin(2*np.pi*24*x))*np.minimum(1,np.minimum(x/.1,(d-x)/.15)),t,g)
def beep(t,g=.16): add(sfx,tone(1320,.11,.06,(1,3))*.5,t,g)
def munch(t,g=.2): add(sfx,bp(noise(.07),700,3600)*env(int(.07*SR),.003,.02),t,g)
A,B1,S1,C1,C2,S2,F,EN=SC[:8]
purr(.05,1.0,.2);glide(A['dipAt'],.5,300,170,.12);pop(A['say'][0]['at'],.2)
t=B1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for i in range(3): pop(t+.5+i*.16,.12)
t=S1['t0'];add(sfx,whoosh(.35),t-.08,.18);pop(t+S1['say'][0]['at'],.16)
for c in S1['chz']: thud(t+c[0]+.42,.36);beep(t+c[0]+.62)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.3);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=S2['t0'];add(sfx,whoosh(.35),t-.08,.16);beep(t+.35,.1);buzz(t+1.3,.4);chime(t+1.35)
glide(t+S2['grabAt'],.5,360,880,.14);thud(t+S2['grabAt']+.55,.25);beep(t+S2['grabAt']+.72,.18);sparkle(t+S2['grabAt']+.6)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.2);sparkle(t+.1);glide(t+1.15,.4,260,150,.14,.03)
q=t+F['chzAt'];glide(q,.35,300,640,.12);thud(q+.38,.22)
for i in range(4): munch(q+.75+i*.2)
purr(q+.6,1.2,.16)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
