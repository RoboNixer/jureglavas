beat(0,DUR,turn=T('m1'),seed=2612,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def crack(t,g=.22):
  for i in range(3): add(sfx,tone(2400-i*500,.04,.01)*.5,t+i*.05,g)
A,B1,C1,D1,E1,F1,EN=SC[:7]
add(sfx,whoosh(.9),0.15,.16)
pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.18)
for i in range(4): crack(b+.3+i*.45)
sparkle(7.05);thud(7.0,.22);pop(b+2.0,.2)
c=C1['t0'];add(sfx,whoosh(.4),c-.08,.18)
for i in range(2): buzz(c+.3+i*.6,.25)
thud(c+C1['tagAt'],.34)
d=D1['t0'];add(sfx,whoosh(.45),d-.1,.22);popme(d+.4);pop(d+2.35,.22);chime(d+2.4)
e=E1['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.2,.4);chime(e+.25);pop(e+1.6,.3);thud(e+2.3,.3);sparkle(e+2.35)
f=F1['t0'];add(sfx,whoosh(.6),f-.1,.22);sparkle(f+2.0);thud(f+2.0,.2);pop(f+2.2,.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
