import numpy as np
def whirr(d=.55,f0=300):
    # own-synth spinning-top whirr: a wobbling hum that rises and falls (Doppler-ish), with a breathy noise layer
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1+.35*np.sin(np.pi*tt/d))*(1+.04*np.sin(2*np.pi*13*tt))
    env=np.sin(np.pi*tt/d)**1.5;n=np.random.RandomState(3).randn(k)
    n=np.convolve(n,np.ones(24)/24,'same')
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*.6+np.sin(2*np.pi*np.cumsum(f*2)/SR)*.2+n*.5)*env*.22
def wobble(d=.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=520*(1-.5*tt/d)*(1+.08*np.sin(2*np.pi*9*tt))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*4)*.25
def shk(d=.35):
    # skate blade 'shhk' on ice
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(9).randn(k);n=n-np.convolve(n,np.ones(6)/6,'same')
    return n*np.exp(-tt*9)*np.sin(np.pi*tt/d)*.25
beat(0,DUR,turn=T('s2'),seed=5202,key=54)
# sound gag: a whirr every 1.1 s while people spin (loud at the open, quiet under speech)
t=0.25
while t<T('s2')-.3:
    g=.6 if t<T('h1')+1.0 else .2
    add(sfx,whirr(.55,280+(int(t*5)%4)*35),t,g);t+=1.1
add(sfx,wobble(),T('h0')+3.1,.35)
for tg in ['h0','s1','s2','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.2)
buzz(T('s3')+.05,.45);chime(T('s3')+.15)
add(sfx,shk(),T('s4')+1.0,.4);add(sfx,shk(),T('s4')+1.9,.3)
for i in range(5): add(sfx,pop(),T('s5')+(i*.18+.08+.15)*2.6,.25) if 'pop' in globals() else None
for i in range(4): add(sfx,whirr(.5,420+40*i),T('p1')+.5+i*.85,.14); add(sfx,shk(.3),T('p1')+.3+i*.85,.18)
chime(T('cta'))
