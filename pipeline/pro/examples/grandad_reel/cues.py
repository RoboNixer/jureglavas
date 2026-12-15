beat(0,DUR,turn=T('s1'),seed=2215,key=55)
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def slap(t,g=.3): add(sfx,tone(170,.09,.03,(1,1.6))*.8,t,g)
def horn(t,g=.2):
    for q in (0,.16): add(sfx,tone(740,.11,.05,(1,2,3))*.5,t+q,g);add(sfx,tone(932,.11,.05,(1,2))*.35,t+q,g)
def bang(t,g=.2): add(sfx,whoosh(.35),t-.35,g*.6);add(sfx,tone(82,.3,.12,(1,1.5))*.9,t,g)
def motor(a,b,g=.05):
    t=a
    while t<b: add(sfx,tone(118,.2,.09,(1,2,3))*.5,t,g); t+=.13
A=T('h1')-.25; B=T('h2')-.2; H=T('h3')-.25; D=T('s1')-.3; E_=T('s2')-.15; F=T('s3')-.25
motor(0,H,.05); bang(.5); bang(1.9,.14); bang(3.5,.14); add(sfx,whoosh(.7),A+.95,.24); pop(A+2.5); horn(A+4.45,.22)
add(sfx,whoosh(.4),B-.05,.24); pop(B+.5,.2)
for i in range(16): slap(B+1.9+i*.135,.11)
for c in (.45,1.5,2.5): add(sfx,whoosh(.6),H+c,.36); slap(H+c+.36,.34)
for c in (.3,.9,1.5): pop(H+c,.16)
add(sfx,whoosh(.7),D-.15,.34); popme(D+1.0); pop(D+3.45); chime(D+3.5)
buzz(E_+.28,.4); chime(E_+.33); popme(E_+1.35); add(sfx,tone(440,.35,.2)*.4,E_+1.65,.16); sparkle(E_+2.35); horn(E_+2.45,.14)
add(sfx,whoosh(.5),F-.05,.26); bang(F+.5,.16); motor(F+1.4,T('cta')-.3,.06); horn(F+2.6,.2); slap(F+2.8,.3); add(sfx,whoosh(.8),F+3.5,.34)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta')); pop(T('cta')+1.2)
