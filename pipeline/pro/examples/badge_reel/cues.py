beat(0,DUR,turn=T('m1'),seed=2619,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def slap(t,g=.32):
    n=int(.06*SR);tt=np.arange(n)/SR;add(sfx,np.random.RandomState(3).randn(n)*np.exp(-tt*70)*.6,t,g)
def beep(t,f=1760,g=.3): add(sfx,tone(f,.12,.01)*.5,t,g)
A,B1,C1,D,CH,LK,OK,EN=SC[:8]
beep(.25,440,.22);slap(1.3);pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.3),b-.06,.14);slap(b+.7)
c=C1['t0'];add(sfx,whoosh(.3),c-.06,.14);pop(c+.35,.22)
d=D['t0'];add(sfx,whoosh(.3),d-.06,.14);add(sfx,tone(2600,.05,.005)*.6,d+1.0,.3);pop(d+.3,.2)
e=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.35),e-.08,.16);popme(e+m[0]['at']);pop(e+m[1]['at'],.28)
l=LK['t0'];add(sfx,whoosh(.4),l-.1,.2);buzz(l+.12,.4);chime(l+.15);pop(l+LK['tagAt'],.2)
o=OK['t0'];add(sfx,whoosh(.4),o-.1,.16);beep(o+.25,1760,.35);beep(o+.4,2350,.3);sparkle(o+.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
