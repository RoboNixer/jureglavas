beat(0,DUR,turn=T('s1'),seed=2512,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def plip(t,g=.16): add(sfx,tone(1700,.07,.004,(1,2))*.6,t,g);add(sfx,tone(2300,.05,.003)*.3,t+.012,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,B2,LK,CH,TH,OK,EN=SC[:7]
for i in range(int((B2['t1'])/0.55)):
  plip(0.15+i*0.55+(0.12 if i%3==1 else 0),.11)
pop(A['say'][0]['at']+.15,.18);add(sfx,whoosh(.35),A['yIn'][0]-.05,.14)
add(sfx,whoosh(.4),B2['t0']-.08,.16)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+3.45)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);buzz(e+.2,.35);chime(e+.25);pop(e+1.6,.18);thud(e+TH['tagAt'],.35)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
