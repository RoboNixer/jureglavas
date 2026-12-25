beat(0,DUR,turn=T('m1'),seed=2512,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def yip(t,g=.12): add(sfx,tone(1250,.09,.02,(1,2))*.5,t,g);add(sfx,tone(1600,.07,.02)*.35,t+.08,g)
A,B1,C1,D1,E1,EN=SC[:6]
yip(.25,.1);buzz(A['fam'][0]['at'],.25);buzz(A['fam'][1]['at'],.25)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.18);buzz(b+B1['fam'][0]['at'],.25);thud(b+B1['tagAt'],.32)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);pop(c+1.2,.22);chime(c+3.4)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);sparkle(d+1.4)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.22);thud(e+E1['tagAt'],.28);sparkle(e+1.7)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
