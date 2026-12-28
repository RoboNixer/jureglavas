beat(0,DUR,turn=T('s1'),seed=2822,key=58)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def thud(t,g=.3): add(sfx,tone(110,.18,.01,(1,3))*.9,t,g)
def bong(t,g=.13): add(sfx,tone(392,1.1,.42,(1,2.01,2.76,5.4))*.6,t,g);add(sfx,tone(196,1.0,.4)*.5,t,g)
def crunch(t,g=.09): x=noise(.07);add(sfx,bp(x,1800,6500)*env(len(x),.001,.02),t,g)
A,LF,SH,CH,LK,OK,EN=SC[:7]
b0,st=A['bells']
for i in range(12):
    bong(b0+i*st,.13 if i else .2); crunch(b0+i*st+st*.52)
pop(A['say'][0]['at'],.16)
l=LF['t0'];add(sfx,whoosh(.35),l-.06,.14);add(sfx,whoosh(.55),l+LF['liftAt']-.08,.22);sparkle(l+LF['liftAt']+.25)
add(sfx,tone(330,.35,.12,(1,2))*.5,l+LF['sniffAt']+.1,.2);add(sfx,tone(262,.5,.16,(1,2))*.5,l+LF['sniffAt']+.4,.2)
add(sfx,whoosh(.25),l+LF['dropAt']-.05,.24);thud(l+LF['dropAt']+.12,.5);pop(l+LF['say'][0]['at'],.2)
s=SH['t0'];add(sfx,whoosh(.45),s-.06,.16);thud(s+SH['dropAt']+.02,.5)
d=CH['t0'];add(sfx,whoosh(.5),d-.12,.2);pop(d+.7,.2);chime(d+2.4)
k=LK['t0'];add(sfx,whoosh(.3),k-.06,.14);buzz(k+.1,.4);chime(k+.15);thud(k+LK['tagAt'],.25);pop(k+LK['tagAt'],.2)
g=OK['t0'];sparkle(g+.1);bong(g+.05,.14);bong(g+.75,.11);add(sfx,whoosh(.45),g+OK['liftAt']-.05,.2);sparkle(g+OK['liftAt']+.2);pop(g+OK['say'][0]['at'],.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.2)
