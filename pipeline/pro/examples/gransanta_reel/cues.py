beat(0,DUR,turn=T('s1'),seed=1417,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def squeak(t,g=.1): add(sfx,tone(1250,.07,.03)*.5,t,g);add(sfx,tone(1600,.06,.02)*.4,t+.06,g)
def jingle(t,n=5,g=.1):
    for i in range(n): add(sfx,tone(3100+(i%2)*420,.18,.05,(1,1.5,2.3))*.4,t+i*.11,g)
A,B,H,C1,C2,Q,F,EN=SC[:8]
jingle(.05);pop(.9,.24)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);add(sfx,whoosh(.45),b+B['liftAt'],.14);add(sfx,boing(),b+B['snapAt'],.3);thud(b+B['snapAt']+.02,.18);add(sfx,whoosh(.4),b+1.45,.2)
for i in range(4): squeak(b+2.0+i*.22)
h=H['t0'];add(sfx,whoosh(.35),h-.08,.2)
for q in (.75,1.4,2.0,2.12): thud(h+q,.26)
add(sfx,whoosh(.4),h+H['nextAt'],.26)
t=h+H['nextAt']+.3
while t<h+H['landAt']-.08: add(sfx,clack(),t,.12);t+=.17
ding(h+H['landAt']);add(sfx,bp(noise(.7),300,2200)*np.sin(np.linspace(0,np.pi,int(.7*SR))),h+H['landAt']+.1,.12)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=Q['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.2,.4);chime(q+.25);add(sfx,clack(),q+Q['tapAt'],.26);pop(q+Q['tapAt']+.35,.28);sparkle(q+Q['tapAt']+.4)
f=F['t0'];add(sfx,whoosh(.7),f+.68,.34);jingle(f+1.2,6,.09);R_=F['right'];add(sfx,whoosh(.35),f+R_['granAt']-.05,.2);pop(f+R_['say'][0]['at'],.2);add(sfx,boing(),f+R_['blushAt']+.1,.16);pop(f+R_['calAt'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
