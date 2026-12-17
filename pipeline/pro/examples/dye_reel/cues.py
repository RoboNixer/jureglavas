beat(0,DUR,turn=T('s1'),seed=1317,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def glass(t,g=.16): add(sfx,tone(2300,.3,.1,(1,2.7))*.4,t,g);add(sfx,tone(3100,.2,.06)*.3,t+.03,g)
def splash(t,d,g=.2): add(sfx,bp(noise(d),1200,7000)*np.minimum(np.linspace(0,8,int(d*SR)),1)*np.minimum(np.linspace(8,0,int(d*SR)),1),t,g)
def crunch(t,g=.14): add(sfx,bp(noise(.09),1500,6000)*env(int(.09*SR),.002,.03),t,g)
A,B,G,C1,C2,Q,F,EN=SC[:8]
glass(.5);glass(1.2);add(sfx,whoosh(.3),1.55,.2);pop(1.85,.3);sparkle(1.95);glass(2.6,.1)
b=B['t0'];add(sfx,whoosh(.4),b-.08,.22)
for p in B['eps'][1:]: add(sfx,whoosh(.22),b+p[1]-.08,.2);popme(b+p[1],.26)
for i in range(5): crunch(b+.55+i*1.11)
thud(b+4.2,.26)
add(sfx,scratch(),G['t0']-.1,.3);splash(G['t0']+.4,.4,.1);t=C1['t0'];add(sfx,whoosh(.4),t-.1,.22);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.15);chime(t+.2)
q=Q['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.3,.4);chime(q+.35);popme(q+Q['pauseAt'],.2);splash(q+Q['rinseAt']+.2,.8);pop(q+Q['redAt'],.3);sparkle(q+Q['redAt']+.05)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.2);sparkle(f+.15);add(sfx,whoosh(.4),f+F['dadAt']-.05,.3);thud(f+F['dadAt']+.3,.3);pop(f+F['say'][0]['at'],.2);glass(f+F['bbAt']+.1,.22);glass(f+F['bbAt']+.35,.12)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
