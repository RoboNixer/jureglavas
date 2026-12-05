import numpy as np
def poofs(d=.35,seed=0):
    # our own soft snow 'poof': filtered noise burst with a quick low thump
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=np.convolve(r.randn(k),np.ones(24)/24,'same')*np.exp(-tt*11)*1.4
    th=np.sin(2*np.pi*(140-80*tt/d)*tt)*np.exp(-tt*18)*.6
    return (n+th)*.35
def woof(seed=0):
    k=int(.22*SR);tt=np.arange(k)/SR;f=420-180*tt/.22
    w=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.random.RandomState(seed).randn(k)*.25
    return np.convolve(w,np.ones(6)/6,'same')*np.sin(np.pi*tt/.22)**.5*.3
beat(0,DUR,turn=T('s2'),seed=1205,key=57)
for tp in [1.4,2.3,3.0]: add(sfx,poofs(.4,int(tp*10)),tp+.35,.45)
add(sfx,whoosh(.4),T('h0')-.15,.3)
for f in [.6,1.4,2.2]: add(sfx,woof(int(f*10)),T('h0')+f,.35)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,poofs(.4,20+i),T('s1')+i*LL+LL*.72,.5)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.2,.5);chime(T('s3')+.25)
for f in [1.5,1.9]: add(sfx,woof(30+int(f*10)),T('s3')+f,.35)
for i in range(3): add(sfx,poofs(.35,40+i),T('s5')+.55+i*.35,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
