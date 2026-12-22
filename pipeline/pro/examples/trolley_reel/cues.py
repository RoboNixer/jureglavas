beat(0,DUR,turn=T('m1'),seed=2214,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.4): add(sfx,tone(95,.3,.09,(1,2))*.8,t,g)
def squeak(t,g=.08):
    k=int(.22*SR);tt=np.arange(k)/SR;add(sfx,np.sin(2*np.pi*np.cumsum(1900+500*np.sin(tt*40))/SR)*np.exp(-tt*9)*.5,t,g)
def slide(t,d=1.2,g=.14): x=noise(d);k=len(x);tt=np.arange(k)/SR;add(sfx,bp(x,900,3800)*np.minimum(tt/.05,1)*np.exp(-tt*1.6),t,g)
def cheer(t,d=2.0,g=.11): x=noise(d);k=len(x);tt=np.arange(k)/SR;add(sfx,bp(x,700,3200)*np.minimum(tt/.25,1)*np.exp(-tt*1.1)*(.8+.2*np.sin(tt*38)),t,g)
A,B1,C1,D1,E1,EN=SC[:6]
for q in (.15,.95,1.75,3.6,4.4): squeak(q)
tk=A['top']['tkAt'];pop(tk,.22);thud(tk+.45,.4);slide(tk+.45,1.3)
add(sfx,whoosh(.75),A['div'][1][0]-.05,.3);thud(A['div'][2][0],.3);pop(3.7,.2)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2)
for i in range(3): buzz(b+.1+i*B1['gap'],.3)
thud(b+B1['tagAt'],.4)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.24);popme(c+.45);pop(c+2.0,.22);chime(c+2.05)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);pop(d+D1['tagAt'],.24)
e=E1['t0'];add(sfx,whoosh(1.3),e+.35,.34);sparkle(e+1.7);pop(e+1.9,.2);cheer(e+2.8);sparkle(e+2.8)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
