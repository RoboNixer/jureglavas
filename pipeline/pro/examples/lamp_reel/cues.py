beat(0,DUR,turn=T('s1'),seed=2112,key=60)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def tick(t,g=.14): add(sfx,tone(1800,.04,.01)*.5,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def snow(t,d,g=.1):
    n=int(d*SR);env=np.minimum(np.linspace(0,8,n),1)*np.minimum(np.linspace(8,0,n),1);add(sfx,lp(noise(d),2600)[:n]*env*(.75+.25*np.sin(np.arange(n)/SR*2*np.pi*1.7)),t,g)
A,Bw,Cl,Dg,E,EN=SC[:6]
tick(.05,.3);snow(.1,A['t1']-.3,.12);add(sfx,whoosh(.5),.25,.14)
f=A['flick'][0]
for i in range(3): tick(f+i*.09,.2)
pop(A['say'][0]['at'],.2)
b=Bw['t0'];add(sfx,whoosh(.35),b-.08,.16)
for q in Bw['say']: pop(b+q['at'],.16)
for q in Bw['leaves'][1:]: tick(b+q[0],.26)
thud(b+2.75,.3)
c=Cl['t0'];add(sfx,whoosh(.45),c-.1,.2);pop(c+.45,.22);chime(c+1.9)
d=Dg['t0'];add(sfx,whoosh(.35),d-.08,.14);buzz(d+.1,.4);chime(d+.15);thud(d+Dg['shutAt']+.15,.4);add(sfx,whoosh(.25),d+Dg['doorAt'],.16)
e=E['t0'];add(sfx,whoosh(.5),e-.1,.2);snow(e,E['t1']-e-.1,.1);pop(e+1.6,.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
