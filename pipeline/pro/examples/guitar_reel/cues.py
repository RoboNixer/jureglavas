beat(0,DUR,turn=T('s1'),seed=1225,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def strum(t,g=.3):
  for i,f in enumerate([196,247,294,392,494,587]): add(sfx,tone(f,.9,.005,(1,2,3))*.35,t+i*.018,g)
A,CA,LK,CH,PG,OK,EN=SC[:7]
thud(A['seal']['at'],.4)
add(sfx,whoosh(.4),CA['t0']-.08,.16);[pop(CA['t0']+CA['markAt']+i*.6,.06) for i in range(5)];thud(CA['t0']+CA['mythAt'],.35)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*1.0,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.4,.2);chime(c+1.6)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.15,.4);chime(p+.2)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);strum(o+.3,.35);thud(o+OK['seal']['at'],.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
