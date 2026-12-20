beat(0,DUR,turn=T('s1'),seed=1220,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def crunch(t,g=.18):
    for i in range(4): add(sfx,tone(180+i*70,.05,.01,(1,3))*.6,t+i*.045,g)
def tick(t,g=.14): add(sfx,tone(1800,.05,.02)*.6,t,g)
A,Bs,C1,C2,D,E,F=SC[:7]
add(sfx,whoosh(.4),.3,.1)
for q in A['eat']: crunch(A['t0']+q)
b=Bs['t0'];add(sfx,whoosh(.35),b-.08,.2);tick(b+2.0,.2)
add(sfx,whoosh(.45),C1['t0']-.1,.22);pop(C1['t0']+.4,.2);pop(C1['t0']+1.7);chime(C1['t0']+1.75)
add(sfx,whoosh(.3),C2['t0'],.16);pop(C2['t0']+1.0,.25)
d=D['t0'];add(sfx,whoosh(.35),d-.08,.16);buzz(d+.15,.4);chime(d+.2)
for q in D['eat']: crunch(d+q)
crunch(d+D['biteAt'],.22)
e=E['t0'];add(sfx,whoosh(.45),e-.1,.18);pop(e+.5,.2)
chime(T('cta'))
