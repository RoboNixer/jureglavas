beat(0,DUR,turn=T('s1'),seed=2012,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.04,.01)*.5,t,g)
def shutter(t,g=.2): add(sfx,lp(noise(.06),7000)*np.linspace(1,0,int(.06*SR)),t,g);add(sfx,lp(noise(.05),5000)*np.linspace(1,0,int(.05*SR)),t+.09,g*.8)
A,Lk,C1,C2,E,F,EN=SC[:7]
tick(A['t0']+A['tapAt']);buzz(A['t0']+A['tapAt']-.5,.3)
for i in range(6): add(sfx,tone(500+i*40,.05,.01)*.3,.5+i*.55,.08)
add(sfx,whoosh(.35),Lk['t0']-.08,.18)
for i in range(4): buzz(Lk['t0']+.2+i*.55,.25)
add(sfx,whoosh(.45),C1['t0']-.1,.22);pop(C1['t0']+.5,.2);add(sfx,whoosh(.3),C2['t0'],.16);pop(C2['t0']+.2);chime(C2['t0']+.25)
q=E['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.1,.4);chime(q+.15)
for i in range(3): tick(q+1.3+i*.55,.12)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);shutter(f+.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
