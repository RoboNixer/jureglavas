beat(0,DUR,turn=T('s1'),seed=2012,key=57)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def squirt(t,g=.16):
    n=int(.34*SR);x=np.linspace(0,1,n);add(sfx,bp(noise(.34),300,2200)[:n]*np.sin(np.pi*x)**.5*(.6+.4*np.sin(x*120)),t,g)
def knock(t,g=.3):
    for i in range(3): add(sfx,tone(210,.1,.03,(1,1.6,2.7))*.7,t+i*.15,g);add(sfx,clack(),t+i*.15,g*.35)
def beeps(t,g=.1):
    for i in range(3): add(sfx,tone(1760,.11,.05),t+i*.17,g)
def drip(t,g=.12): add(sfx,tone(1250,.07,.02)*.6,t,g);add(sfx,tone(1900,.05,.015)*.4,t+.03,g)
def creak(t,g=.08):
    n=int(.35*SR);x=np.linspace(0,1,n);f=240+160*x;add(sfx,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5,300,2000)*np.sin(np.pi*x)*(.5+.5*np.sin(x*140)),t,g)
A,B,H,C1,C2,E1,F,EN=SC[:8]
squirt(.03,.12);add(sfx,whoosh(.3),.5,.1);pop(A['say'][0]['at'],.24);squirt(A['say'][1]['at']-.02,.2);pop(A['say'][1]['at'],.26)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);beeps(b+.02);[knock(b+q,.26) for q in B['knock']]
for i,(q,_,_2) in enumerate(B['days'][1:]): add(sfx,whoosh(.22),b+q-.06,.16);beeps(b+q+.02,.07)
for q in B['say']: pop(b+q['at'],.22)
add(sfx,clack(),b+B['offAt'],.4);thud(b+B['offAt']+.02,.16)
h=H['t0'];add(sfx,whoosh(.3),h-.06,.16);[drip(h+.2+i*.31) for i in range(8)];creak(h+H['openAt']-.05);sparkle(h+H['openAt']+.25);thud(h+H['openAt']+.35,.2)
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.5);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=E1['t0'];o=E1['openAt'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.25,.4);chime(q+.3);add(sfx,clack(),q+o,.34);creak(q+o,.06);add(sfx,whoosh(.4),q+o+.3,.24);thud(q+o+.85,.2);sparkle(q+o+.9)
f=F['t0'];add(sfx,whoosh(.45),f-.1,.18);add(sfx,whoosh(.5),f+F['kjAt']-.35,.22);thud(f+F['kjAt']+.15,.34);add(sfx,trombone([62,61,60],.2),f+F['kjAt']+.75,.07);squirt(f+F['say'][0]['at']-.05,.2);pop(f+F['say'][0]['at'],.26);add(sfx,whoosh(.25),f+F['hrAt']-.05,.2);squirt(f+F['hrAt']+.3,.16);pop(f+F['say'][1]['at'],.28)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
