beat(0,DUR,turn=T('s1'),seed=2012,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
A,Bc,Cl,D,E=SC[:5]
add(sfx,whoosh(.4),.3,.1)
thud(A['t0']+A['drop'][0][1]+.25,.35);thud(A['t0']+A['drop'][0][1]+.6,.15)
add(sfx,whoosh(.4),Bc['t0']-.08,.2)
for k in range(5): pop(Bc['t0']+.3+k*.45,.14)
chime(Bc['t0']+3.0)
c=Cl['t0'];add(sfx,whoosh(.35),c-.08,.16)
for k in range(5): buzz(c+.2+k*.6,.25)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.18)
for q in D['ticks']: pop(d+q,.18)
chime(T('cta'))
