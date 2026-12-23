beat(0,DUR,turn=T('m1'),seed=2320,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
A,LK1,C3,CH,LK,OK,EN=SC[:7]
add(sfx,whoosh(.3),A['extAt'],.14);pop(A['say'][0]['at'],.22)
b=LK1['t0'];add(sfx,whoosh(.4),b-.08,.18);buzz(b+.12,.3);pop(b+LK1['tagAt'],.2)
c=C3['t0'];add(sfx,whoosh(.3),c-.06,.16)
d=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),d-.08,.14);popme(d+m[0]['at']);pop(d+m[1]['at'],.28)
e=LK['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);pop(e+LK['tagAt'],.2)
f=OK['t0'];add(sfx,whoosh(.45),f-.1,.18);sparkle(f+.5);pop(f+OK['say'][0]['at'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
