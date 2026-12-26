beat(0,DUR,turn=T('s1'),seed=2612,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def plink(t,g=.14): add(sfx,tone(1320,.25,.01,(1,2))*.5,t,g);add(sfx,tone(1980,.2,.01)*.25,t+.02,g)
A,B2,LK,CH,TH,CH2,OK,EN=SC[:8]
pop(A['say'][0]['at']+.15,.18);plink(1.2,.1)
add(sfx,whoosh(.4),B2['t0']-.08,.16);thud(B2['t0']+.4,.25)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+3.05)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);pop(e+.9,.2)
f=CH2['t0'];buzz(f+.25,.35);chime(f+.3);pop(f+1.3,.18)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2);[plink(o+.3+i*.18,.08) for i in range(4)]
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
