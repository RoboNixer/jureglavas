beat(0,DUR,turn=T('s1'),seed=2412,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def tick(t,g=.2): add(sfx,tone(1800,.04,.01)*.6,t,g);add(sfx,tone(900,.05,.02)*.4,t+.02,g)
A,B2,LK,CH,TH,OK,EN=SC[:7]
thud(A['pop']+.35,.3);pop(A['say'][0]['at'],.2)
add(sfx,whoosh(.4),B2['t0']-.08,.16);tick(B2['t0']+.9,.2)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+2.65)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);buzz(e+.15,.35);pop(e+1.35,.18);tick(e+2.1,.2);buzz(e+3.5,.35);chime(e+3.55);thud(e+TH['tagAt'],.35)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
