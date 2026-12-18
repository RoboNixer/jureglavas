beat(0,DUR,turn=T('s1'),seed=1812,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def motor(t,d,f0,f1,g=.12):
    n=int(d*SR);x=np.linspace(0,1,n);f=f0+(f1-f0)*x;ph=2*np.pi*np.cumsum(f)/SR;add(sfx,lp(np.sign(np.sin(ph))*.3+noise(d)[:n]*.1,1500)*np.sin(np.pi*x)**.4,t,g)
def stamp(t,g=.3): add(sfx,impact(.12),t,g)
A,B,Cf,C1,C2,E1,F,EN=SC[:8]
motor(.05,5.0,80,60,.13);pop(A['say'][0]['at'],.22)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);pop(b+B['say'][0]['at'],.2)
c=Cf['t0'];add(sfx,whoosh(.4),c-.08,.2);pop(c+Cf['pinAt']+.3,.22);stamp(c+Cf['stampAt'],.3)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);pop(t+.35,.2);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=E1['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.3,.4);chime(q+.35);thud(q+E1['cab']['lid'][2],.26);sparkle(q+2.9)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);motor(f+.1,4.2,70,55,.1);pop(f+F['tagAt'],.24);sparkle(f+F['tagAt'])
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
