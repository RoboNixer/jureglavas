beat(0,DUR,turn=T('s1'),seed=2217,key=53)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def creak(t,g=.08):
    n=int(.35*SR);x=np.linspace(0,1,n);f=240+160*x;add(sfx,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5,300,2000)*np.sin(np.pi*x)*(.5+.5*np.sin(x*140)),t,g)
def squeeze(t,g=.12):
    n=int(.3*SR);x=np.linspace(0,1,n);f=420+260*np.sin(np.pi*x);add(sfx,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x)*.5,t,g)
def slide(t,d=.6,g=.12,a=720,b=300):
    n=int(d*SR);x=np.linspace(0,1,n);f=a+(b-a)*x+14*np.sin(x*50);add(sfx,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x)**.6*.5,t,g)
def step(t,g=.1): add(sfx,bp(noise(.08),500,2600)[:int(.08*SR)]*.6,t,g)
def bonk(t): add(sfx,tone(196,.9,.4,(1,2.76,5.4))*.8,t,.42);add(sfx,tone(392,.6,.25,(1,2.4))*.4,t,.3);add(sfx,impact(.2),t,.4)
A,O,C1,C2,Y,H,EN=SC[:7]
squeeze(.35);pop(.04,.16)
for q in A['sq'][1:]: squeeze(q,.08)
for q in A['say']: pop(q['at'],.26)
o=O['t0'];add(sfx,whoosh(.35),o-.08,.2);pop(o+1.0,.22)
for w in O['walks']:
    t=w[0]
    while t<w[1]: step(o+t,.1);t+=.35
add(sfx,whoosh(.2),o+O['walks'][1][0]-.15,.16);bonk(o+O['bonkAt']);sparkle(o+O['bonkAt']+.25)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.22);popme(t+1.0);t=C2['t0'];add(sfx,whoosh(.3),t,.16);pop(t+.2);chime(t+.25)
y=Y['t0'];add(sfx,whoosh(.35),y-.08,.16);buzz(y+.3,.4);chime(y+.36);add(sfx,whoosh(.5),y+Y['onAt']-.55,.18);add(sfx,whoosh(.35),y+Y['onAt']+.02,.3);sparkle(y+Y['onAt']+.22)
h=H['t0'];add(sfx,whoosh(.4),h-.08,.18);pop(h+.5,.24);squeeze(h+.5,.09);slide(h+H['sadAt']);creak(h+H['sadAt']+.1,.06);pop(h+H['say'][1]['at'],.22)
for i in range(2): thud(h+H['pokeAt']+.3+i*.24,.14)
add(sfx,whoosh(.3),h+H['hugAt'],.2);squeeze(h+H['hugAt']+.1,.14);sparkle(h+H['hugAt']+.15)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
