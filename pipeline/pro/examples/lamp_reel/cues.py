beat(0,DUR,turn=T('m1'),seed=2720,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def bell(t,g=.22): add(sfx,tone(2350,.5,.005,(1,2.7))*.5,t,g);add(sfx,tone(2350,.4,.005,(1,2.7))*.4,t+.16,g*.8)
def rain(t,d,g=.05):
    n=int(d*SR);add(sfx,np.random.RandomState(7).randn(n)*np.minimum(1,np.arange(n)/SR/.4)*np.minimum(1,(n-np.arange(n))/SR/.4)*.3,t,g)
A,B1,LK,CH,SN,OK,EN=SC[:7]
rain(0,LK['t0'],.05);bell(.35,.2);pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.4),b-.06,.14)
l=LK['t0'];add(sfx,whoosh(.4),l-.1,.18);pop(l+LK['tagAt'],.2)
e=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.35),e-.08,.16);popme(e+m[0]['at']);pop(e+m[1]['at'],.28)
g=SN['t0'];m=SN['msgs'];add(sfx,whoosh(.35),g-.08,.16);buzz(g+m[0]['at'],.4);chime(g+m[0]['at']+.05);popme(g+m[1]['at']);buzz(g+m[2]['at'],.35);chime(g+m[2]['at']+.05);popme(g+m[3]['at'])
o=OK['t0'];add(sfx,whoosh(.4),o-.1,.16);rain(o,EN['t0']-o,.03);sparkle(o+.3);bell(o+.5,.18);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
