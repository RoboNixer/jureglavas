beat(0,DUR,turn=T('m1'),seed=2131,key=57)
import json as _j,random as _r
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.4): add(sfx,tone(82,.4,.12,(1,2))*.8,t,g)
def far(t,g=.1): add(sfx,tone(58,.5,.16,(1,2,3))*.8,t,g);add(sfx,impact(.3),t,g*.7)
A,B1,C1,D1,E1,EN=SC[:6]
def jumps(a,z,per,jp,g):
  k=0
  while True:
    t=.6-jp+per*k;k+=1
    if t>z: break
    if t<a: continue
    add(sfx,whoosh(.45),t-.35,g*.6);thud(t,g);thud(t+.55,g*.45)
add(sfx,whoosh(.6),.05,.2);jumps(.3,A['t1'],1.9,.62,.22)
for i in range(86,102,2):
  t=i/2.2-39.2
  if 0<t<A['t1']: far(t,.07)
pop(A['say'][0]['at'],.24)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2)
for q in range(6): add(sfx,tone(2600+q*70,.05,.02)*.25,b+.1+q*.14,.12)
add(sfx,whoosh(.35),b+1.4,.22);pop(b+1.85,.2)
for q in B1['leaves'][1:]: popme(b+q[0],.15)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);popme(c+1.0);pop(c+3.0,.22);chime(c+3.05)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);thud(d+2.0,.25);pop(d+2.0,.24)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.2);sparkle(e+.4)
for i in range(150,176,2):
  t=i/2.7-39.2
  if e+.1<t<E1['t1']: far(t,.09)
per=1.55;k=0
while .6-.5+per*k<E1['t1']:
  t=.1+per*k;k+=1
  if t>e+.8: thud(t,.18)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
