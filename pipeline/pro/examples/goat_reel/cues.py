beat(0,DUR,turn=T('m1'),seed=2212,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def crunch(t,g=.3):
    x=lp(noise(.32),2600)[:int(.32*SR)];tt=np.arange(len(x))/SR;env=np.exp(-tt*9)*(1+.6*np.sign(np.sin(2*np.pi*22*tt)))
    add(sfx,x*env,t,g)
def bleat(t,g=.18):
    d=.55;tt=np.arange(int(d*SR))/SR;f=420+60*np.sin(2*np.pi*7*tt)-80*tt;ph=np.cumsum(f)/SR
    x=(np.sin(2*np.pi*ph)+.5*np.sin(4*np.pi*ph)+.3*np.sin(6*np.pi*ph))*(1+.5*np.sin(2*np.pi*31*tt))*np.minimum(tt/.05,1)*np.minimum((d-tt)/.15,1)
    add(sfx,x*.5,t,g)
A,B1,C1,D,E,F,EN=SC[:7]
for b in A['bites']: crunch(b,.32)
bleat(.7,.16);add(sfx,whoosh(.5),2.5,.12)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B1['msgs'];pop(b+m[2]['at'],.24);popme(b+m[3]['at']);pop(b+m[5]['at'],.28)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.14);popme(c+m[6]['at']);pop(c+m[7]['at'],.26);crunch(c+m[7]['at']+.1,.18);pop(c+m[8]['at'],.3)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.6);pop(d+2.7,.22);chime(d+2.75)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.1,.4);chime(e+.15);buzz(e+1.6,.3)
f=F['t0'];add(sfx,whoosh(.5),f-.1,.18);bleat(f+1.2,.12)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
