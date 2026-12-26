beat(0,DUR,turn=T('s1'),seed=1226,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def bell(t,g=.25):
  for f in (660,990,1320): add(sfx,tone(f,1.2,.005,(1,2))*.3,t,g)
A,T1,T2,LK,CH,PG,OK,EN=SC[:8]
bell(.3,.2);thud(A['seal']['at'],.4)
add(sfx,whoosh(.4),T1['t0']-.08,.16);thud(T1['t0']+T1['tagAt'],.35)
add(sfx,whoosh(.4),T2['t0']-.08,.16);add(sfx,whoosh(.3),T2['t0']+.15,.12);thud(T2['t0']+T2['seal']['at'],.4)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.7,.22) for i in range(3)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);chime(c+1.5)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.15,.4);chime(p+.2);thud(p+PG['tagAt'],.3)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);bell(o+.3,.25);thud(o+OK['seal']['at'],.3)
chime(T('cta'))
