beat(0,DUR,turn=T('s1'),seed=1614,key=57)
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def clink(t,g=.2):
    for f,q in ((2350,0),(3520,.012),(5100,.02)): add(sfx,tone(f,.16,.035,(1,1.51,2.7))*.4,t+q,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def scrib(a,b,g=.07):
    t=a
    while t<b: add(sfx,bp(noise(.07),2500,7000)*np.sin(np.linspace(0,np.pi,int(.07*SR))),t,g);t+=.095
def clap(a,b,g=.05):
    r=np.random.RandomState(4)
    for i in range(int((b-a)*38)): 
        t=a+r.rand()*(b-a);add(sfx,bp(noise(.035),900,3600)*env(int(.035*SR),.001,.009),t,g*(.5+r.rand())*min(1,(b-t)/.8))
pop(.12,.22); add(sfx,whoosh(.4),.02,.15)
B=T('h2')-.25; add(sfx,whoosh(.4),B-.1,.24); popme(B+.5,.16); add(sfx,whoosh(.35),B+1.7,.16); pop(B+2.35,.16)
C_=T('h3')-.25; add(sfx,whoosh(.35),C_-.1,.2)
for q in (.12,.55,1.05,1.5): thud(C_+q+.18,.26)
add(sfx,whoosh(.55),C_+2.25,.4); clink(C_+2.75,.14)
D=T('s1')-.3; add(sfx,whoosh(.6),D-.12,.28); popme(D+.6); add(sfx,whoosh(.3),D+2.38,.2); pop(D+2.7); chime(D+2.75)
E_=T('s2')-.3; buzz(E_+.25,.4); chime(E_+.3); add(sfx,whoosh(.4),E_+1.12,.28)
for a,b in ((1.45,1.95),(1.98,2.4),(2.43,2.75),(2.8,3.3)): scrib(E_+a,E_+b)
F=T('s3')-.35; add(sfx,whoosh(.8),F+.2,.36); clap(F+.6,F+3.2); clink(F+1.1,.14); clink(F+1.3,.1); pop(F+1.35,.16); pop(F+2.95,.2)
add(sfx,whoosh(.5),T('cta')-.4,.26); chime(T('cta')); pop(T('cta')+2.95,.26)
