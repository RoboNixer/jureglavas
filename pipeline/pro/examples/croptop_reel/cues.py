beat(0,DUR,turn=T('m1'),seed=2213,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.4): add(sfx,tone(82,.4,.12,(1,2))*.8,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
def throws(t0,t1,per,ph,g):
  k=0
  while True:
    t=t0+per*k-(ph%per)+per*.62;k+=1
    if t>t1: break
    if t>t0+.1: add(sfx,whoosh(.35),t-.1,g)
add(sfx,whoosh(.6),.05,.2);add(sfx,whoosh(.35),.45,.14)
fz=A['freeze'][0]
for q in range(5): add(sfx,tone(1800-q*260,.05,.02)*.5,fz+q*.035,.22)
thud(fz,.3)
hit=A['hitAt']+A['freeze'][1]-A['freeze'][0]
add(sfx,whoosh(.4),hit-.4,.2);add(sfx,impact(.35),hit,.32);thud(hit,.35)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in B1['leaves'][1:]: pop(b+q[0],.14)
thud(b+B1['tagAt'],.3)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);pop(c+1.2,.2);pop(c+3.2,.22);chime(c+3.25)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);pop(d+2.0,.24)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.2);sparkle(e+.4);throws(e,E1['t1'],2.3,0,.14)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
