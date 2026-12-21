beat(0,DUR,turn=T('m1'),seed=2120,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
def water(t0,d,g=.1):
    k=int(d*SR);tt=np.arange(k)/SR;x=lp(noise(d+.05),1900)[:k]*(.75+.25*np.sin(tt*14.5)*np.sin(tt*3.7));add(sfx,x*np.minimum(tt/.15,1)*np.minimum((d-tt)/.25,1),t0,g)
def splash(t,g=.4):
    k=int(.7*SR);tt=np.arange(k)/SR;x=lp(noise(.75),3200)[:k]*np.exp(-tt*5.5)*np.minimum(tt/.02,1);add(sfx,x,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
b=B1['t0'];water(0,b,.12);add(sfx,whoosh(.8),.05,.2);add(sfx,whoosh(.6),1.4,.16);pop(A['say'][0]['at'],.26);splash(A['splashAt'],.36)
for i,q in enumerate(B1['go']): add(sfx,whoosh(.4),b+q[0],.16);thud(b+q[0]+.62,.26)
for q in B1['rows'][:3]: pop(b+q[1],.2)
add(sfx,tone(220,.3,.12,(1,2,3))*.5,b+B1['alarmAt'],.22);add(sfx,whoosh(.5),b+3.6,.14)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);popme(c+.4);pop(c+1.9,.22);chime(c+1.95)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.1,.4);chime(d+.15);add(sfx,whoosh(.4),d+1.75,.18);thud(d+2.37,.28);sparkle(d+2.45)
e=E1['t0'];water(e,EN['t0']-e,.12);splash(e-.02,.26);add(sfx,whoosh(.7),e+.3,.16);pop(e+E1['say'][0]['at'],.28)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
