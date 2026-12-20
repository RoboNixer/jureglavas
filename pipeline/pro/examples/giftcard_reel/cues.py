beat(0,DUR,turn=T('s1'),seed=2012,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def tick(t,g=.1): add(sfx,tone(2200,.03,.02)*.6,t,g)
A,B1,L1,C1,F1,O1,EN=SC[:7]
add(sfx,whoosh(.5),.1,.22);thud(1.0,.22);thud(A['tagAt'],.3)
for i in range(12): tick(1.0+(i+1)*2.0/12,.08)
t=B1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for i in range(12): tick(t+.3+(i+1)*3.6/12)
t=L1['t0'];add(sfx,whoosh(.35),t-.08,.16)
for i in range(3): buzz(t+.2+i*.55,.18)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);pop(t+.35,.16);pop(t+1.75,.16);chime(t+1.8)
t=F1['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.3,.4);chime(t+.35);thud(t+F1['takeAt'],.18);pop(t+F1['tagAt'],.22)
t=O1['t0'];add(sfx,whoosh(.45),t-.1,.2);pop(t+1.1,.16)
add(sfx,whoosh(.5),EN['t0']-.1,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
