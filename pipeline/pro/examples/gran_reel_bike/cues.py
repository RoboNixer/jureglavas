beat(0,DUR,turn=T('s1'),seed=1221,key=62)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.04,.01)*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def hum(t,d,rate,g=.1):
    n=int(d*SR);x=np.arange(n)/SR;env=np.minimum(np.linspace(0,8,n),1)*np.minimum(np.linspace(8,0,n),1)
    add(sfx,lp(noise(d),1500)[:n]*env*(.45+.55*np.abs(np.sin(x*rate/2))),t,g)
def squeak(t,d,rate,g=.05):
    k=t
    while k<t+d: add(sfx,tone(1250,.06,.02,(1,2))*.4,k,g);k+=2*np.pi/rate
A,H,O,Cl,Py,Dy,EN=SC[:7]
tick(.03,.3);hum(.05,A['t1']-.1,A['spd'],.13);squeak(.3,A['t1']-.6,A['spd'],.06);pop(A['say'][0]['at'],.2)
b=H['t0'];add(sfx,whoosh(.4),b-.08,.16);hum(b,H['t1']-b,22,.15)
for i in range(16): tick(b+H['n0']+.25+H['nd']*.62*(i/16)**.8,.1)
thud(b+H['n0']+H['nd'],.25)
o=O['t0'];add(sfx,whoosh(.3),o-.06,.18);hum(o,O['t1']-o,O['spd'],.12);squeak(o,O['t1']-o-.2,O['spd'],.06)
c=Cl['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.45,.22);chime(c+1.9)
d=Py['t0'];add(sfx,whoosh(.35),d-.08,.14);buzz(d+.1,.4);chime(d+.15);thud(d+Py['paidAt']+.05,.4);pop(d+Py['paidAt']+.1,.2)
e=Dy['t0'];add(sfx,whoosh(.5),e-.1,.2);hum(e+1.4,Dy['t1']-e-1.5,Dy['spd'],.08);squeak(e+2.0,Dy['t1']-e-2.2,Dy['spd'],.06);pop(e+Dy['plugAt'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
