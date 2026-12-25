beat(0,DUR,turn=T('s1'),seed=2512,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,CA,CB,LK,CH,PG,OK,EN=SC[:8]
[pop(A['markAt']+i*.5,.08) for i in range(5)];thud(A['seal']['at'],.4)
add(sfx,whoosh(.4),CA['t0']-.08,.16);thud(CA['t0']+CA['tagAt'],.35)
add(sfx,whoosh(.3),CB['t0']-.06,.12)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*1.0,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.4,.2);chime(c+1.75)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+.6,.25)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
