beat(0,DUR,turn=T('s1'),seed=1610,key=64)
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def slap(t,g=.3): add(sfx,tone(170,.09,.03,(1,1.6))*.8,t,g)
def bong(t,g=.3): add(sfx,tone(784,.5,.22,(1,2))*.6,t,g);add(sfx,tone(587,.7,.3,(1,2))*.6,t+.32,g)
def rails(a,d,g=.12):
    k=0
    while k*.62<d:
        add(sfx,tone(92,.07,.02,(1,1.7))*.9,a+k*.62,g);add(sfx,tone(84,.07,.02,(1,1.7))*.9,a+k*.62+.13,g);k+=1
rails(0,6.1); add(sfx,whoosh(.2),1.0,.14); slap(1.4,.2); add(sfx,whoosh(.45),3.35,.28); pop(3.9,.3); add(sfx,boing(),3.95,.16)
B=T('h3')-.2; bong(B+.05,.22); add(sfx,whoosh(1.6),B+1.3,.28); pop(B+1.5,.22); rails(B+1.6,1.5,.14)
C_=T('h4')-.25; add(sfx,whoosh(.3),C_-.05,.2); slap(C_+.6,.5); add(sfx,tone(140,.3,.08,(1,2))*.6,C_+.6,.3); pop(C_+1.45,.26)
D=T('s1')-.25; add(sfx,whoosh(.7),D-.1,.32); popme(D+.8); pop(D+2.5); chime(D+2.55)
E_=T('s2')-.2; rails(E_,3.2); buzz(E_+1.42,.4); chime(E_+1.46); add(sfx,whoosh(.35),E_+2.15,.26); slap(E_+2.6,.25)
F=T('s3')-.25; bong(F+.02,.22); sparkle(F+.5); pop(F+2.2,.24); add(sfx,whoosh(1.3),F+3.2,.2)
add(sfx,whoosh(.6),T('cta')-.4,.3); chime(T('cta')); pop(T('cta')+1.2)
