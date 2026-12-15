beat(0,DUR,turn=T('s1'),seed=1513,key=57)
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def alarm(t,g=.2):
    for j in range(3): add(sfx,tone(1046,.09,.06,(1,3))*.5,t+j*.13,g)
def smoke(t,g=.16):
    for j in range(3): add(sfx,tone(2900,.13,.1,(1,))*.5,t+j*.24,g)
A=T('h1')-.2
alarm(A+.02,.32); buzz(A+.05,.3); alarm(A+1.25,.16); alarm(A+3.2,.16)
B=T('h2')-.12; alarm(B+.02,.14); add(sfx,impact(.08),B+.7,.3); add(sfx,whoosh(.45),B+.85,.25); add(sfx,whoosh(.8),B+1.2,.18); smoke(B+1.75); pop(B+1.9,.2); smoke(B+2.9,.1)
C=T('h3')-.15; add(sfx,whoosh(.5),C-.05,.3); pop(C+.95,.25); add(sfx,impact(.12),C+2.2,.28); add(sfx,impact(.14),C+3.2,.3)
D=T('s1')-.2; add(sfx,whoosh(.5),D-.05,.3); popme(D+1.0); pop(D+3.2); chime(D+3.25)
E=T('s2')-.3; add(sfx,whoosh(.4),E,.22); buzz(E+.45,.35); chime(E+.48); buzz(E+1.15,.3); chime(E+1.2)
F=T('s3')-.25; sparkle(F+.1); add(sfx,impact(.1),F+.1,.2); pop(F+1.0,.22)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta'))
