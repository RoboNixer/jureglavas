beat(0,DUR,turn=T('s1'),seed=2712,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def clop(t,g=.12): add(sfx,tone(420,.06,.005,(1,2))*.6,t,g);add(sfx,tone(300,.05,.005)*.5,t+.07,g*.8)
A,LK,F1,F2,CH,PG,OK,EN=SC[:8]
pop(.1,.2);[clop(.15+i/2.2,.1) for i in range(int(LK['t0']*2.2))]
l=LK['t0'];add(sfx,whoosh(.3),l-.06,.16);[buzz(l+.1+i*.8,.25) for i in range(2)];thud(l+LK['tagAt'],.4)
a=F1['t0'];add(sfx,whoosh(.45),a-.1,.2);pop(a+1.3,.15);chime(a+2.95)
b=F2['t0'];add(sfx,whoosh(.3),b-.06,.16);[clop(b+.1+i/2.6,.1) for i in range(6)]
c=CH['t0'];add(sfx,whoosh(.45),c-.1,.2);popme(c+.5);pop(c+2.65,.2);chime(c+2.7)
p=PG['t0'];add(sfx,whoosh(.35),p-.08,.14);buzz(p+.1,.4);chime(p+.15);thud(p+PG['tagAt'],.4)
o=OK['t0'];add(sfx,whoosh(.5),o-.1,.2);[clop(o+.3+i*.5,.09) for i in range(7)];pop(o+.65,.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
