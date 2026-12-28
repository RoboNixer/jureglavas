beat(0,DUR,turn=T('m1'),seed=1228,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def clunk(t,g=.3): add(sfx,tone(150,.12,.005,(1,3))*.8,t,g);add(sfx,tone(2100,.03,.002)*.4,t,g*.5)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,E1,A2,CH,TH,TW,HM,EN=SC[:8]
pop(A['say'][0]['at'],.2);[clunk(x[0],.34) for x in A['off']]
add(sfx,whoosh(.35),E1['t0']-.08,.18);thud(E1['t0']+.15,.25)
a=A2['t0'];add(sfx,whoosh(.3),a-.06,.14);[clunk(a+x[0],.3) for x in A2['off']];pop(a+A2['say'][0]['at'],.2)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.22);popme(c+.8);pop(c+3.6,.2);chime(c+3.65)
e=TH['t0'];add(sfx,whoosh(.3),e-.06,.14);pop(e+.8,.2)
f=TW['t0'];buzz(f+.3,.4);chime(f+.35);buzz(f+.62,.25)
o=HM['t0'];add(sfx,whoosh(.4),o-.1,.2);add(sfx,whoosh(.3),o+HM['nigAt']-.05,.14);thud(o+HM['nigAt']+.45,.35);pop(o+HM['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
