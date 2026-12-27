beat(0,DUR,turn=T('s1'),seed=1227,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def boom(t,g=.25): add(sfx,tone(70,.5,.005,(1,2,3))*.9,t,g);add(sfx,whoosh(.25),t-.25,g*.5)
def drip(t,g=.3): add(sfx,tone(1800,.06,.002)*.6,t,g);add(sfx,tone(900,.12,.01)*.4,t+.04,g)
A,TD,CH,LK,OK,EN=SC[:6]
[boom(x,.18) for x in (0.3,1.6,3.4)];thud(A['seal']['at'],.35)
add(sfx,whoosh(.4),TD['t0']-.08,.16);drip(TD['t0']+TD['dropAt']+.3,.35);thud(TD['t0']+TD['seal']['at'],.4)
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.6,.2);chime(c+2.4)
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);buzz(l+.1,.4);chime(l+.15)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);[boom(o+x,.16) for x in (.4,1.5,2.4)]
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
