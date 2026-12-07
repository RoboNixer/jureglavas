import numpy as np
def boing(f0=180):
    # our own spring 'boing': pitch wobbling up, decaying
    k=int(.55*SR);tt=np.arange(k)/SR
    f=f0*(1+1.6*tt)*(1+.25*np.sin(2*np.pi*14*tt)*np.exp(-tt*4))
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)*.45
def swish(d=.35):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k)
    return n*np.sin(np.pi*tt/d)**2*.12
def bells(t0):
    for i,f in enumerate([1318,1568,1760,1568]): add(sfx,np.sin(2*np.pi*f*np.arange(int(.5*SR))/SR)*np.exp(-np.arange(int(.5*SR))/SR*7)*.07,t0+i*.22,.5)
beat(0,DUR,turn=T('s2'),seed=2071,key=55)
add(sfx,whoosh(.4),T('h0')-.15,.3)
for i in range(3): add(sfx,swish(.4),T('s1')+.4+i*(T('s2')-T('s1'))/3,.4)
add(sfx,boing(120),T('s1')+(T('s2')-T('s1'))*.82,.35)
for tg in ['s2','s3','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T("s3")+.35,.5);chime(T("s3")+.4)
bells(T('s4')+.1)
add(sfx,boing(170),T('s4')+1.35,.6)
for i in range(3): add(sfx,boing(220+i*40),T('s5')+.6+i*.35,.25)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
