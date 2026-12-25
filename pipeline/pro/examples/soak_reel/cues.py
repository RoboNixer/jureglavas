beat(0,DUR,turn=T('s1'),seed=2622,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def croak(t,g=.22): add(sfx,tone(150,.16,.01,(1,2,3))*.8,t,g);add(sfx,tone(190,.12,.01,(1,2))*.6,t+.17,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def squeak(t,g=.14): add(sfx,tone(1250,.09,.005,(1,2))*.5,t,g);add(sfx,tone(1550,.07,.004)*.3,t+.06,g)
A,B2,LK,CH,TH,OK,EN=SC[:7]
croak(0.15,.2);croak(A['t0']+2.9,.24);squeak(1.6);pop(A['say'][0]['at']+.15,.16)
add(sfx,whoosh(.4),B2['t0']-.08,.16);croak(B2['t0']+2.2,.22);squeak(B2['t0']+1.0)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+3.45)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);buzz(e+.2,.35);chime(e+.25);pop(e+1.6,.18);thud(e+TH['tagAt'],.35)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2);croak(o+OK['say'][0]['at']+.3,.16)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
