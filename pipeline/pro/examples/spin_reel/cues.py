beat(0,DUR,turn=T('m1'),seed=2312,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def boing(t,g=.22):
    n=int(.3*SR);tt=np.arange(n)/SR;add(sfx,np.sin(2*np.pi*(220+180*np.sin(tt*30))*tt)*np.exp(-tt*9)*.6,t,g)
def whir(t,d,g=.05):
    n=int(d*SR);tt=np.arange(n)/SR;add(sfx,lp(noise(d),900)[:n]*(.6+.4*np.sin(2*np.pi*3*tt)),t,g)
A,BM,XM,DI,CH,LK,OK,EN=SC[:8]
whir(0,CH['t0'],.06);whir(OK['t0'],EN['t0']-OK['t0'],.06)
pop(A['say'][0]['at'],.22)
add(sfx,whoosh(.3),BM['t0']-.06,.16);pop(BM['t0']+BM['tagAt'],.2)
for s in (XM,DI): add(sfx,whoosh(.3),s['t0']-.06,.16);boing(s['t0']+.05)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
f=OK['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.5)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
