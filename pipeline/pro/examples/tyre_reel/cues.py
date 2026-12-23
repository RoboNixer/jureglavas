beat(0,DUR,turn=T('m1'),seed=2312,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.4): add(sfx,tone(95,.3,.09,(1,2))*.8,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
buzz(.5,.25);buzz(1.4,.25);thud(2.3,.3)
b=B1['t0'];add(sfx,whoosh(.4),b-.05,.22);thud(b+1.6,.4)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);pop(c+1.2,.2);pop(c+2.9,.22);chime(c+2.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.5,.4);chime(d+.55);pop(d+2.4,.24)
e=E1['t0'];add(sfx,whoosh(.9),e+.7,.3);sparkle(e+1.7);pop(e+2.0,.22);sparkle(e+2.6)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
