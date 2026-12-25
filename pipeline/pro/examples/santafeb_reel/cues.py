beat(0,DUR,turn=T('m1'),seed=1902,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
A,MA,AP,LK,CH,PG,JN,EN=SC[:8]
for s in (MA,AP,JN): add(sfx,whoosh(.3),s['t0']-.06,.14)
l=LK['t0'];add(sfx,whoosh(.35),l-.08,.16);buzz(l+.1,.3);buzz(l+1.2,.3);pop(l+LK['tagAt'],.2)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=PG['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+PG['tagAt'],.2)
sparkle(JN['t0']+.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
