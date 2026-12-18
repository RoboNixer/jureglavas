beat(0,DUR,turn=T('s1'),seed=1816,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def hiss(t,d,g=.12):
    k=int(d*SR);add(sfx,bp(noise(d),3000,9000)*np.minimum(np.arange(k)/SR/.05,1)*np.minimum((d-np.arange(k)/SR)/.1,1),t,g)
def rustle(t,g=.2):
    for i in range(9): add(sfx,bp(noise(.07),900,4000)*env(int(.07*SR),.002,.03),t+i*.05+rng.random()*.03,g)
A,B,C1,D,E,F,EN=SC[:7]
hiss(.05,.75,.11);hiss(1.0,.8,.1);pop(A['say'][0]['at'],.24)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B['msgs'];popme(b+m[4]['at']);pop(b+m[5]['at'],.28);popme(b+m[6]['at'])
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);popme(c+.5);pop(c+3.4,.22);chime(c+3.45)
d=D['t0'];add(sfx,whoosh(.3),d-.08,.18);pop(d+.25,.22);add(sfx,clack(),d+1.7,.3);chime(d+1.75)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.05,.4);chime(e+.1)
for x in [.45,.9,1.35,1.8]: pop(e+x,.12)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);add(sfx,clack(),f+.2,.25);pop(f+1.1,.22);rustle(f+2.9,.26);pop(f+3.25,.26);sparkle(f+3.3)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
