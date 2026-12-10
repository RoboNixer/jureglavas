import numpy as np
def bells(d=.45,f0=2093):
    # own-synth jingle-bell shake (sleigh bells on the Santa suits)
    k=int(d*SR);tt=np.arange(k)/SR;w=np.zeros(k);rng=np.random.default_rng(7)
    for j in range(6):
        s=int(rng.uniform(0,.12)*SR);u=tt[:k-s];f=f0*rng.uniform(.95,1.6)
        w[s:]+=np.sin(2*np.pi*f*u)*np.exp(-u*22)*(.6+.4*np.sin(2*np.pi*f*2.7*u))
    return w*.09
def boing(f0=300,d=.6,up=1):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+(1.6 if up else -.5)*tt/d)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
beat(0,DUR,turn=T('s2'),seed=4141,key=57)
# sound gag: jingle bells on every running stride of the Santa pack (loud at 0.15 s, quiet under speech)
for a,b in [(0.1,T('h1')-.2),(T('s4'),T('cta')-.3)]:
    t=a
    while t<b:
        g=.55 if t<1.2 else .18
        add(sfx,bells(),t,g);t+=.42
for tg in ['s1','h1','s2','s2b','s3','s4','p1']: add(sfx,whoosh(.35),T(tg)-.12,.22)
buzz(T('s3')+.05,.45);chime(T('s3')+.15)
add(sfx,boing(420,.5,1),T('p1')+1.4,.25)
chime(T('cta'))
