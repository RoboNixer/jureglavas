beat(0,DUR,turn=T('m1'),seed=2412,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.35): add(sfx,tone(110,.22,.01,(1,))*.9,t,g);add(sfx,tone(70,.3,.01)*.6,t,g)
A,DY,V,DR,CH,LK,OK,EN=SC[:8]
add(sfx,whoosh(.35),A['t0']+.05,.18)
for i in range(1): pop(A['t0']+A['match'][0]+i*A['match'][1],.14)
b=DY['t0'];add(sfx,whoosh(.4),b-.08,.18);thud(b+DY['seal']['at'])
c=V['t0'];add(sfx,whoosh(.35),c-.05,.18)
d=DR['t0'];add(sfx,whoosh(.35),d-.08,.16);thud(d+DR['seal']['at'],.3)
e=CH['t0'];m=CH['msgs'];add(sfx,whoosh(.3),e-.08,.14);popme(e+m[0]['at']);pop(e+m[1]['at'],.28)
f=LK['t0'];add(sfx,whoosh(.4),f-.1,.2);buzz(f+.12,.4);chime(f+.15);pop(f+LK['tagAt'],.2)
g=OK['t0'];add(sfx,whoosh(.45),g-.1,.18);sparkle(g+.4);thud(g+OK['seal']['at'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
