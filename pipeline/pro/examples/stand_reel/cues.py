beat(0,DUR,turn=T('s1'),seed=1912,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def tick(t,g=.1): add(sfx,tone(2200,.03,.02)*.6,t,g)
A,B1,P1,C1,C2,F1,O1,EN=SC[:8]
thud(A['tagAt'],.3)
t=B1['t0'];add(sfx,whoosh(.35),t-.08,.18)
for i in range(15): tick(t+.3+(i+1)*4.6/15)
t=P1['t0'];add(sfx,whoosh(.35),t-.08,.18);thud(t+P1['packAt']+1.0,.25);pop(t+1.6,.18)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=F1['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.4,.4);chime(t+.45);thud(t+F1['findAt'],.2);pop(t+F1['tagAt'],.22)
t=O1['t0'];add(sfx,whoosh(.45),t-.1,.2);sparkle(t+O1['starAt']+.7)
add(sfx,whoosh(.5),T('cta')-.35,.22);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
