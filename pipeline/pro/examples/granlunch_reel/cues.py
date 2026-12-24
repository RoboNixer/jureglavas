beat(0,DUR,turn=T('m1'),seed=2412,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def dong(t,g=.3): add(sfx,tone(660,.6,.4,(1,2))*.5,t,g);add(sfx,tone(523,.8,.6,(1,2))*.5,t+.35,g)
A,B1,C1,D,E,F,G,EN=SC[:8]
dong(.15,.28);add(sfx,whoosh(.5),2.0,.1)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);popme(b+.4);pop(b+1.0,.24)
c=C1['t0'];add(sfx,whoosh(.3),c-.08,.14);popme(c+.3);pop(c+1.2,.26);pop(c+2.0,.28)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.5);pop(d+2.8,.22);chime(d+2.85)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);pop(e+1.1,.25)
f=F['t0'];buzz(f+.1,.4);chime(f+.15)
g=G['t0'];add(sfx,whoosh(.5),g-.1,.18)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
