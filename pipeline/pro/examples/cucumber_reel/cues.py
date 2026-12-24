beat(0,DUR,turn=T('s1'),seed=2412,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,E,A2,LK,CH,TH,PG,OK,EN=SC[:9]
pop(A['say'][0]['at'],.2)
add(sfx,whoosh(.4),E['t0']-.08,.16);add(sfx,tone(660,.5,.05,(1,2))*.35,E['t0']+2.2,.2)
add(sfx,whoosh(.3),A2['t0']-.06,.12)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+1.95)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
add(sfx,whoosh(.3),TH['t0']-.06,.14);pop(TH['t0']+1.1,.25)
