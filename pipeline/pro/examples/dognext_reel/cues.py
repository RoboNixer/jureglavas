beat(0,DUR,turn=T('m1'),seed=2313,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def shutter(t,g=.3): add(sfx,lp(noise(.05),3000)[:int(.05*SR)]*.8,t,g);add(sfx,lp(noise(.06),2000)[:int(.06*SR)]*.6,t+.07,g)
def woof(t,g=.25): add(sfx,tone(220,.12,.02,(1,2))*.7,t,g);add(sfx,tone(180,.14,.02,(1,2))*.6,t+.16,g)
def thud(t,g=.3): add(sfx,tone(110,.22,.07,(1,2))*.8,t,g)
A,B1,C1,D1,E1,EN=SC[:6]
for f in A['flash']: shutter(f,.3)
woof(2.2,.2)
pop(A['say'][0]['at'],.2)
b=B1['t0'];add(sfx,whoosh(.4),b-.08,.18);buzz(b+.3,.25);thud(b+B1['tagAt'],.34)
c=C1['t0'];add(sfx,whoosh(.45),c-.1,.22);pop(c+1.2,.22);chime(c+2.75)
d=D1['t0'];add(sfx,whoosh(.3),d-.08,.16);buzz(d+.25,.4);chime(d+.3);thud(d+1.6,.3);sparkle(d+1.65)
e=E1['t0'];add(sfx,whoosh(.6),e-.1,.22);shutter(e+.9,.25);woof(e+2.0,.2);sparkle(e+1.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
