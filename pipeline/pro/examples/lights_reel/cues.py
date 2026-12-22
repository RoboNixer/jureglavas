beat(0,DUR,turn=T('m1'),seed=2212,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def click(t,g=.25): add(sfx,tone(1800,.04,.01)*.6,t,g);add(sfx,tone(900,.05,.02)*.4,t+.02,g)
A,B1,C1,D1,E1,EN=SC[:6]
add(sfx,whoosh(1.2),.05,.18);[click(t,.22) for t in (1.9,2.15,2.4,2.7)];pop(A['say'][0]['at'],.26)
b=B1['t0'];add(sfx,whoosh(.45),b-.1,.2);pop(b+2.3,.24)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);pop(c+.4,.22);pop(c+1.9,.22);chime(c+1.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);[click(d+1.2+i*.24,.18) for i in range(8)];sparkle(d+2.8)
e=E1['t0'];add(sfx,whoosh(.6),e-.05,.18);click(e+.5,.3);sparkle(e+.6);pop(e+1.1,.26)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
