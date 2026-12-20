beat(0,DUR,turn=T('s1'),seed=2012,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def swish(t,g=.14): add(sfx,whoosh(.4),t,g)
def mrrp(t,g=.16):
    n=int(.22*SR);x=np.linspace(0,1,n);f=420+300*np.sin(x*np.pi);ph=2*np.pi*np.cumsum(f)/SR
    add(sfx,np.sin(ph)*np.sin(x*np.pi)*(1+.4*np.sin(ph*2)),t,g)
def tapp(t,g=.12): add(sfx,tone(240,.08,.03)*.8,t,g)
def plug(t,g=.25): add(sfx,tone(1800,.04,.01)*.6,t,g);add(sfx,tone(600,.05,.02)*.5,t+.03,g)
A,B1,C1,C2,D1,E1,EN=SC[:7]
for p in A['cat']['paw']: tapp(A['t0']+p+.15)
mrrp(A['t0']+1.6);pop(A['t0']+A['tagAt'],.2)
b=B1['t0'];swish(b-.06,.16)
for q in B1['leaves'][1:]: add(sfx,tone(660,.08,.04)*.5,b+q[0],.12)
add(sfx,tone(220,.3,.05,(1,1.2))*.5,b+B1['ph']['drop'],.12)
t=C1['t0'];swish(t-.1,.22);pop(t+.35,.2);t=C2['t0'];swish(t,.16);pop(t+.2);chime(t+.25)
q=D1['t0'];swish(q-.08,.16);buzz(q+.1,.4);chime(q+.15);plug(q+D1['plugAt']+.95);pop(q+D1['tagAt'],.2)
f=E1['t0'];swish(f-.1,.18)
for k in range(5): add(sfx,tone(880,.12,.05,(1,2))*.45,f+.3+k*.38,.14)
sparkle(f+E1['tagAt']);mrrp(f+3.0,.14)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
