beat(0,DUR,turn=T('s1'),seed=1616,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def clink(t,g=.2):
    for f,q in ((1750,0),(2620,.01),(3900,.02)): add(sfx,tone(f,.2,.05,(1,1.51,2.7))*.4,t+q,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def rustle(a,b,g=.1):
    t=a
    while t<b: add(sfx,bp(noise(.09),1800,7500)*np.sin(np.linspace(0,np.pi,int(.09*SR))),t,g);t+=.075
A=0;fl=SC[0]['flipAt']
add(sfx,tone(784,.12,.05,(1,2))*.5,.02,.2);add(sfx,tone(1046,.16,.06,(1,2))*.5,.13,.2)
add(sfx,whoosh(.4),A+fl-.05,.28); clink(A+fl+.3,.16)
add(sfx,bp(noise(.35),700,3800)*env(int(.35*SR),.005,.09),A+fl+.47,.3)
B=SC[1]['t0']; add(sfx,whoosh(.35),B-.1,.2); clink(B+.7,.1); add(sfx,whoosh(.4),B+.82,.26); rustle(B+1.2,B+1.7); thud(B+2.0,.28); add(sfx,whoosh(.45),B+SC[1]['focus'][3][0],.22); pop(B+SC[1]['focus'][4][0],.16)
C_=SC[2]['t0']; add(sfx,whoosh(.3),C_-.08,.18)
g=tone(220,.4,.2,(1,1.06,2.1));g=g*np.sign(np.sin(np.linspace(0,130,len(g))));add(sfx,g*.4,C_+.33,.12)
rustle(C_+.5,C_+.75,.08); pop(C_+1.9,.2)
t=C_+.8
while t<C_+4.0: add(sfx,tone(105,.09,.03,(1,1.5))*.7,t,.2);t+=.21
D=SC[3]['t0']; rewind(D-.3,.7); popme(D+.6); D2=SC[4]['t0']; add(sfx,whoosh(.3),D2,.18); pop(D2+.2); chime(D2+.25)
E_=SC[5]['t0']; clink(E_+.6,.08); buzz(E_+.5,.4); chime(E_+.55); add(sfx,whoosh(.4),E_+1.2,.22); pop(E_+1.78,.16); thud(E_+2.62,.28); sparkle(E_+2.75)
F=SC[6]['t0'];gv=SC[6]['giveAt']; add(sfx,whoosh(.5),F-.1,.25); popme(F+.38,.16); add(sfx,whoosh(.45),F+gv-.05,.34); clink(F+gv+.4,.2); add(sfx,trombone([62,61,60,59],.26),F+gv+.95,.15)
add(sfx,whoosh(.5),T('cta')-.4,.26); chime(T('cta')); pop(T('cta')+SC[7]['psAt']-.3,.22)
