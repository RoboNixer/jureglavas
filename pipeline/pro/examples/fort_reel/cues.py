beat(0,DUR,turn=T('s1'),seed=2626,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def knock(t,g=.3): [add(sfx,tone(160,.07,.004,(1,2,3))*.9,t+i*.16,g) for i in range(3)]
def meow(t,g=.14): add(sfx,tone(700,.22,.02,(1,2))*.5,t,g);add(sfx,tone(560,.16,.02)*.4,t+.18,g)
A,B2,LK,CH,TH,OK,EN=SC[:7]
knock(1.4,.25);pop(A['say'][0]['at']+.15,.16);thud(2.8,.25)
add(sfx,whoosh(.4),B2['t0']-.08,.16);knock(B2['t0']+1.8,.22)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+4.05)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);buzz(e+.2,.35);chime(e+.25);pop(e+1.8,.18);thud(e+TH['tagAt'],.35)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2);meow(o+OK['say'][0]['at']+.4)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
