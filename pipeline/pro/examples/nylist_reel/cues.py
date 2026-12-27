beat(0,DUR,turn=T('m1'),seed=2712,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
thud(A['slapAt'],.34);pop(.1,.16)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.2)
for q in B1['steps']+[B1['doneAt']]: pop(b+q,.16)
chime(b+B1['doneAt']+.1)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);pop(c+1.9,.2);chime(c+3.9)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.22);thud(e+E1['tagAt'],.28);sparkle(e+1.9)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
