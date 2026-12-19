beat(0,DUR,turn=T('s1'),seed=1220,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.05,.02)*.6,t,g)
def cheer(t,g=.12):
    for i,f in enumerate([660,880,990,1320,1100,1480]): add(sfx,tone(f,.12,.04,(1,1.5))*.4,t+i*.06,g)
A,Bt,C1,C2,E,F,EN=SC[:7]
for i in range(8): add(sfx,whoosh(.16),.15+i*.37,.07)
b=Bt['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in Bt['leaves'][1:]: tick(b+q[0],.2)
add(sfx,whoosh(.45),C1['t0']-.1,.22);pop(C1['t0']+.5,.2);add(sfx,whoosh(.3),C2['t0'],.16);pop(C2['t0']+.2);chime(C2['t0']+.25)
e=E['t0'];add(sfx,whoosh(.35),e-.08,.16);buzz(e+.2,.4);chime(e+.25);add(sfx,whoosh(.25),e+1.0,.1);pop(e+E['tagAt'],.2)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);cheer(f+1.0,.16)
chime(T('cta'))
