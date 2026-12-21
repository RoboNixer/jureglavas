beat(0,DUR,turn=T('m1'),seed=2110,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def step(t,g=.12):
    k=int(.07*SR);x=lp(noise(.08),500)[:k]*np.exp(-np.arange(k)/SR*55)*2.4;add(sfx,x,t,g)
def steps(t0,d,f=2.7,g=.12):
    n=int(d*f)
    for i in range(n): step(t0+i/f,g*(1 if i%2 else .8))
def cheer(t0,d,g=.1):
    k=int(d*SR);tt=np.arange(k)/SR;x=lp(noise(d+.05),2600)[:k]*(.7+.3*np.sin(tt*9)*np.sin(tt*3.1));add(sfx,x*np.minimum(tt/.25,1)*np.minimum((d-tt)/.6,1),t0,g)
A,B1,H,C1,TR,WI,EN=SC[:7]
steps(0,B1['t0'],2.8,.16);add(sfx,whoosh(.6),1.5,.14);pop(3.0,.24)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);steps(b,1.9,3.4,.1)
for i in range(12): step(b+2.75+i*.08,.2)
pop(b+4.05,.3);sparkle(b+4.1)
h0=H['t0'];add(sfx,whoosh(.3),h0-.06,.16);steps(h0,1.2,2.8,.14)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.14);popme(c+m[0]['at']);pop(c+m[1]['at'],.28);popme(c+m[2]['at'])
e=TR['t0'];add(sfx,whoosh(.4),e-.1,.2);buzz(e+.12,.4);chime(e+.15);steps(e,WI['t0']-e,3.8,.13)
for q in TR['leaves'][1:]: add(sfx,tone(880,.05,.02)*.3,e+q[0],.12)
f=WI['t0'];add(sfx,whoosh(.45),f-.1,.18);steps(f,2.0,3.9,.14);cheer(f+.6,3.2,.09);add(sfx,whoosh(.5),f+1.75,.2);sparkle(f+2.0);pop(f+2.75,.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
