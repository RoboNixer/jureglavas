beat(0,DUR,turn=T('s1'),seed=1612,key=57)
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def snip(t,g=.3):
    for q,f in ((-.08,3100),(0,4200)): add(sfx,tone(f,.06,.014,(1,1.47,2.3))*.5,t+q,g);add(sfx,shutter(),t+q,g*.8)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def boing(t,g=.2):
    for i in range(5): add(sfx,tone(420+i*70,.09,.04,(1,2))*.4,t+i*.045,g*(1-i*.13))
E1=E('h1')
oo=E1-.35
for q in (.35,.95,1.6,oo-.12): snip(q,.28)
thud(oo+.95,.28); pop(oo,.3)
B=T('h2')-.25; add(sfx,whoosh(.4),B-.05,.26)
for q in (.75,1.5,2.2): add(sfx,whoosh(.18),B+q-.05,.14)
for q in (.5,1.2,1.9): popme(B+q,.16)
thud(B+3.0,.4); add(sfx,tone(740,.2,.08,(1,2,3))*.3,B+3.02,.12)
C_=T('h3')-.2; add(sfx,whoosh(.55),C_+1.1,.36); boing(C_+1.45); sparkle(C_+1.5); pop(C_+1.5,.2); add(sfx,whoosh(.6),C_+1.95,.16)
D=T('s1')-.3; add(sfx,whoosh(.7),D-.15,.34); popme(D+1.0); pop(D+3.0); chime(D+3.05)
E_=T('s2')-.2; buzz(E_+.3,.4); chime(E_+.35); popme(E_+1.2); add(sfx,tone(440,.35,.2)*.4,E_+1.5,.16); sparkle(E_+2.2)
F=T('s3')-.25; add(sfx,whoosh(.6),F+1.8,.22)
for q in (2.6,3.1,3.6): snip(F+q,.26)
of=E('s3')-.05
snip(of-.15,.3); pop(of,.32); boing(of+.2,.12)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta')); pop(T('cta')+1.1)
