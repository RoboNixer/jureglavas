beat(0,DUR,turn=T('m1'),seed=2112,key=60)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def quack(t,g=.2): add(sfx,tone(310,.12,.04,(1,2,3,4))*.5,t,g);add(sfx,tone(250,.14,.05,(1,2,3))*.5,t+.12,g*.8)
def thud(t,g=.4): add(sfx,tone(95,.3,.09,(1,2))*.8,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
quack(.05,.2);add(sfx,whoosh(.7),.1,.12);add(sfx,whoosh(.8),1.5,.2);pop(A['say'][0]['at'],.24);quack(A['say'][0]['at']+.15,.16)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in B1['go']: popme(b+q[0],.2)
add(sfx,whoosh(.35),b+B1['soldAt']-.02,.22);thud(b+B1['soldAt']+.33)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);popme(c+.4);pop(c+1.9,.22);chime(c+1.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);thud(d+D1['resAt']+.1,.25);pop(d+D1['resAt']+.1,.26)
e=E1['t0'];add(sfx,whoosh(.5),e-.1,.18);add(sfx,whoosh(.7),e+.95,.16);sparkle(e+.5);pop(e+E1['say'][0]['at'],.24)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22);quack(EN['t0']+EN['psAt']+.1,.14)
