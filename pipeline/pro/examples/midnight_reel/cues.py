beat(0,DUR,turn=T('m1'),seed=2412,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
A,B1,C1,D1,E1,F1,EN=SC[:7]
pop(.6,.18);pop(A['say'][0]['at'],.22)
b=B1['t0'];add(sfx,whoosh(.5),b-.08,.18)
for i in range(4): add(sfx,tone(1800,.05,.01)*.4,b+.2+i*.8,.12)
c=C1['t0'];add(sfx,whoosh(.4),c-.08,.18);buzz(c+.3,.25);buzz(c+1.3,.25);thud(c+C1['tagAt'],.34)
d=D1['t0'];add(sfx,whoosh(.45),d-.1,.22);pop(d+.5,.2);pop(d+2.1,.22);chime(d+2.15)
e=E1['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.25,.4);chime(e+.3);pop(e+1.65,.18);buzz(e+3.05,.4);chime(e+3.1);thud(e+3.9,.3);sparkle(e+3.95)
f=F1['t0'];add(sfx,whoosh(.6),f-.1,.22);sparkle(f+.6)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
