beat(0,DUR,turn=T('s1'),seed=2712,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def yip(t,g=.12): add(sfx,tone(900,.1,.01,(1,2))*.5,t,g);add(sfx,tone(1100,.08,.01)*.4,t+.12,g)
A,B2,CH,LK,OK,EN=SC[:6]
thud(.6,.22);pop(A['say'][0]['at']+.1,.16);yip(2.6)
add(sfx,whoosh(.4),B2['t0']-.08,.16)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);[pop(c+m['at'],.14) for m in CH['msgs'][:5]];chime(c+CH['msgs'][5]['at'])
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.2+i*.55,.22) for i in range(5)]
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);pop(o+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2);yip(EN['t0']+EN['psAt']+.3)
