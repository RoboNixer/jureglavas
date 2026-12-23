beat(0,DUR,turn=T('s1'),seed=2323,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def mew(t,g=.16): add(sfx,tone(720,.22,.04,(1,2))*.5,t,g);add(sfx,tone(560,.25,.06)*.4,t+.12,g)
def click(t,g=.25): add(sfx,tone(1800,.04,.01)*.6,t,g);add(sfx,tone(900,.05,.02)*.4,t+.02,g)
A,B2,LK,CH,TH,PG,OK,EN=SC[:8]
mew(.6,.14);pop(A['say'][0]['at'],.2)
add(sfx,whoosh(.4),B2['t0']-.08,.16);mew(B2['t0']+.6,.12)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.5,.25) for i in range(3)];thud(l+LK['tagAt'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.5,.2);chime(c+2.45)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);pop(e+.2,.18);click(e+.95,.3)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
