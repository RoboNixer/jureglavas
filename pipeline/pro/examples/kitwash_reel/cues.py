beat(0,DUR,turn=T('m1'),seed=2512,key=50)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def squirt(t,g=.25):
    x=lp(noise(.28),1800)[:int(.28*SR)];tt=np.arange(len(x))/SR;env=np.exp(-tt*10)*(1+.8*np.sign(np.sin(2*np.pi*14*tt)))
    add(sfx,x*env,t,g)
A,B1,C1,D,E,F,EN=SC[:7]
add(sfx,tone(2200,.25,.02)*.4,2.4,.25);add(sfx,whoosh(.5),2.1,.12)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B1['msgs'];popme(b+m[2]['at']);pop(b+m[3]['at'],.24);pop(b+m[5]['at'],.28)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.14);popme(c+m[6]['at']);pop(c+m[7]['at'],.26);pop(c+m[8]['at'],.3)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.6);pop(d+2.6,.22);chime(d+2.65)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.1,.4);chime(e+.15)
f=F['t0'];add(sfx,whoosh(.5),f-.1,.18)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
