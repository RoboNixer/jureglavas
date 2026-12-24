beat(0,DUR,turn=T('m1'),seed=2412,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def click(t,g=.35):
    n=int(.04*SR);tt=np.arange(n)/SR;add(sfx,np.sin(2*np.pi*2400*tt)*np.exp(-tt*160),t,g)
A,BF,CK,DV,DK,CH,LK,ON,EN=SC[:9]
for s in (BF,CK,DV,DK): add(sfx,whoosh(.3),s['t0']-.06,.14)
for f in DK['flick']: click(DK['t0']+f,.3)
pop(DK['t0']+DK['tagAt'],.18);pop(DV['t0']+DV['say'][0]['at'],.2)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
o=ON['t0'];add(sfx,whoosh(.4),o-.1,.16);click(o+ON['clickAt'],.45);sparkle(o+ON['clickAt']+.05)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
