beat(0,DUR,turn=T('m1'),seed=2712,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def cluck(t,g=.2): [add(sfx,tone(f,.07,.006,(1,2,3))*.6,t+i*.11,g) for i,f in enumerate((520,610,480))]
def flap(t,g=.18):
    n=int(.25*SR);tt=np.arange(n)/SR;add(sfx,np.random.RandomState(5).randn(n)*np.exp(-tt*14)*(0.5+0.5*np.sin(tt*90))*.5,t,g)
A,B1,C1,D,CH,LK,OK,EN=SC[:8]
cluck(.3,.2);pop(A['say'][0]['at'],.2);cluck(2.2,.16)
b=B1['t0'];add(sfx,whoosh(.3),b-.06,.14);flap(b+.35);cluck(b+.5,.2)
c=C1['t0'];add(sfx,whoosh(.3),c-.06,.14);[flap(c+x,.14) for x in (.2,.55,.9)];cluck(c+1.1,.18)
d=D['t0'];add(sfx,whoosh(.4),d-.06,.16);cluck(d+1.5,.12)
e=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.35),e-.08,.16);popme(e+m[0]['at']);pop(e+m[1]['at'],.28)
l=LK['t0'];add(sfx,whoosh(.4),l-.1,.2);buzz(l+.12,.4);chime(l+.15);pop(l+LK['tagAt'],.2)
o=OK['t0'];add(sfx,whoosh(.4),o-.1,.16);sparkle(o+.3);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22);cluck(EN['t0']+EN['psAt']+.3,.15)
