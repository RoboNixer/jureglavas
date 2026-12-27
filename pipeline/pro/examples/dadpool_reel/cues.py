beat(0,DUR,turn=T('m1'),seed=1227,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def flop(t,g=.08): add(sfx,tone(150,.07,.01,(1,))*.6,t,g)
A,B1,C1,EN=SC[:4]
for i in range(int(A['t1']/0.48)): flop(0.2+i*0.48)
pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.45),b-.1,.22);popme(b+.5);pop(b+B1['msgs'][1]['at'],.22);chime(b+B1['msgs'][1]['at']+.05)
c=C1['t0'];add(sfx,whoosh(.3),c-.08,.16);buzz(c+.15,.4);chime(c+.2);pop(c+C1['tagAt'],.22);sparkle(c+C1['tagAt']+.05)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
