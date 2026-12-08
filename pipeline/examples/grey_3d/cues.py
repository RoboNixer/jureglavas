import numpy as np
def zap(f0=500,d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    f=f0*(1+3*tt)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)*.3
beat(0,DUR,turn=T('s2'),seed=4120,key=55)
add(sfx,whoosh(.4),T('h0')-.15,.3)
for tg in ['s1','s2','s2b','s3','s4','s5','p1']: add(sfx,whoosh(.35),T(tg)-.12,.28)
buzz(T("s3")+.35,.5);chime(T("s3")+.4)
add(sfx,zap(420,.6),T('s4')+1.6,.35)
for i in range(3): add(sfx,zap(520+80*i,.4),T('s5')+.1+i*.44,.22)
chime(T('cta'))
