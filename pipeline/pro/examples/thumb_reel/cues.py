beat(0,DUR,turn=T('s1'),seed=1217,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def tick(t,g=.14): add(sfx,tone(2100,.04,.012,(1,2))*.5,t,g)
def page(t,g=.3): add(sfx,bp(noise(.22),900,5200)*env(int(.22*SR),.03,.09),t,g);add(sfx,shutter(),t+.24,g*.6)
def tweet(t,g=.09):
    for i,f in enumerate((2600,3100,2800)): add(sfx,tone(f,.06,.02)*.5,t+i*.08,g)
def boing(t,g=.2):
    for i in range(5): add(sfx,tone(300+i*60,.09,.04,(1,2))*.4,t+i*.045,g*(1-i*.13))
A,B,P,C1,C2,Q,F,EN=SC[:8]
th=T('h1')+2.15
page(.05,.22);tweet(.9);boing(th+.1,.16)
for p in B['pages'][1:]: page(B['t0']+p[0],.34)
pop(B['t0']+B['say'][0]['at'],.2)
t=P['t0'];add(sfx,whoosh(.35),t-.08,.18)
for l in P['lies']: popme(t+l[1],.2)
for i in range(9): tick(t+2.1+i*.1)
for i in range(12): add(sfx,shutter(),t+P['fillAt']+i*.085,.26)
chime(t+P['fillAt']+.1,.2) if chime.__defaults__ else chime(t+P['fillAt']+.1)
t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
t=Q['t0'];add(sfx,whoosh(.35),t-.08,.16);buzz(t+.4,.4);chime(t+.45)
for i in range(12): pop(t+Q['fillAt']+i*.085,.11)
sparkle(t+Q['fillAt']+1.15)
t=F['t0'];add(sfx,whoosh(.45),t-.1,.2);sparkle(t+.15);tweet(t+1.5);pop(t+F['say'][0]['at'],.2)
add(sfx,whoosh(.4),t+F['thumbAt']-.05,.3);thud(t+F['thumbAt']+.36,.34)
add(sfx,shutter(),T('cta')-.32,.4);chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
