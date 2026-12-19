beat(0,DUR,turn=T('s1'),seed=1916,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def squeak(t,g=.16): add(sfx,tone(2200,.09,.02,(1,2))*.5,t,g);add(sfx,tone(2600,.07,.02)*.4,t+.08,g)
A,B1,C1,D,E,F,EN=SC[:7]
squeak(.4,.14);squeak(A['waveAt'],.16);pop(A['say'][0]['at'],.22)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B1['msgs'];popme(b+m[2]['at']);pop(b+m[4]['at'],.26)
c=C1['t0'];m=C1['msgs'];pop(c+m[6]['at'],.26);pop(c+m[7]['at'],.2);pop(c+m[8]['at'],.24)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.6);pop(d+3.4,.22);chime(d+3.45)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.05,.4);chime(e+.1);add(sfx,whoosh(.25),e+E['liftAt'],.14);squeak(e+E['liftAt']+.6,.14)
f=F['t0'];add(sfx,whoosh(.4),f-.1,.16);pop(f+.6,.2);sparkle(f+2.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
