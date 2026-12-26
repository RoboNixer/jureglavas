beat(0,DUR,turn=T('m1'),seed=2612,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def clack(t,g=.16):
  for i in range(4): add(sfx,tone(2400,.03,.002,(1,))*.6,t+i*.1,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
A,B1,C1,D1,EN=SC[:5]
clack(.25);clack(1.3);pop(A['say'][0]['at'],.2);add(sfx,whoosh(.6),A['t0']+A['goAt'],.14)
b=B1['t0'];add(sfx,whoosh(.45),b-.1,.22);popme(b+.5);pop(b+2.6,.22);chime(b+2.65)
c=C1['t0'];add(sfx,whoosh(.3),c-.08,.16);pop(c+.2,.2);thud(c+.9,.25);chime(c+.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.15,.4);chime(d+.2);thud(d+1.3,.3);sparkle(d+1.35);add(sfx,whoosh(.7),d+D1['goAt'],.14)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
