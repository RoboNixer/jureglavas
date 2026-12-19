beat(0,DUR,turn=T('s1'),seed=1219,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.05,.02)*.6,t,g)
def cheer(t,g=.12):
    for i,f in enumerate([660,880,990,1320,1100,1480]): add(sfx,tone(f,.12,.04,(1,1.5))*.4,t+i*.06,g)
A,Bs,Cg,D1,D2,E,F,EN=SC[:8]
add(sfx,whoosh(.4),.3,.1);buzz(.9,.25);buzz(3.2,.2)
b=Bs['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in Bs['leaves'][1:]: tick(b+q[0],.2)
c=Cg['t0'];add(sfx,whoosh(.35),c-.08,.18)
add(sfx,whoosh(.45),D1['t0']-.1,.22);pop(D1['t0']+.5,.2);add(sfx,whoosh(.3),D2['t0'],.16);pop(D2['t0']+.2);chime(D2['t0']+.25)
e=E['t0'];add(sfx,whoosh(.35),e-.08,.16);buzz(e+.35,.4);chime(e+.4);pop(e+1.9,.2);buzz(e+3.4,.4);chime(e+3.45)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);cheer(f+.6,.16)
chime(T('cta'))
