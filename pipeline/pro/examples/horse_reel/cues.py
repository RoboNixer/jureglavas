beat(0,DUR,turn=T('s1'),seed=2012,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.05,.02)*.6,t,g)
def neigh(t,g=.12):
    for i,f in enumerate([880,1100,990,1240,1050]): add(sfx,tone(f,.09,.03,(1,1.5))*.5,t+i*.07,g)
A,Bs,C,D1,D2,F,G,EN=SC[:8]
add(sfx,whoosh(.4),.3,.1);neigh(.6);pop(A['say'][0]['at'],.22);thud(A['card']['at'],.18)
b=Bs['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in Bs['leaves'][1:]: add(sfx,whoosh(.22),b+q[0]-.06,.12)
for q in Bs['lies']: pop(b+q[1],.18)
thud(b+Bs['soldAt'],.3)
c=C['t0'];add(sfx,whoosh(.35),c-.08,.18);thud(c+C['sulkAt']+.4,.16);pop(c+C['say'][0]['at'],.22)
add(sfx,whoosh(.45),D1['t0']-.1,.22);pop(D1['t0']+.5,.2);add(sfx,whoosh(.3),D2['t0'],.16);pop(D2['t0']+.2);chime(D2['t0']+.25)
f=F['t0'];add(sfx,whoosh(.35),f-.08,.16);buzz(f+.25,.4);chime(f+.3)
for i in range(4): tick(f+F['tapAt']+i*F['gap'],.2)
chime(f+F['okAt'])
g=G['t0'];add(sfx,whoosh(.45),g-.1,.18);neigh(g+.4,.14);pop(g+G['say'][0]['at'],.24)
chime(T('cta'))
