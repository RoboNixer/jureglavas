beat(0,DUR,turn=T('m1'),seed=2712,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def boing(t,g=.12): add(sfx,tone(180,.18,.02,(1,))*.7,t,g);add(sfx,tone(240,.12,.02,(1,))*.4,t+.05,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
A,B1,C1,D1,EN=SC[:5]
for i in range(int(A['t1']/0.8)): boing(0.8+i*0.8)
pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.45),b-.1,.22);popme(b+.5);pop(b+2.8,.22);chime(b+2.85)
c=C1['t0'];add(sfx,whoosh(.3),c-.08,.16);pop(c+.2,.2);thud(c+.9,.25);chime(c+.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);thud(d+2.5,.3);sparkle(d+2.55)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
