import numpy as np
beat(0,DUR,turn=T('s2'),seed=1907,key=55)
def gasp(t0):
    k=int(.5*SR);tt=np.arange(k)/SR;n=np.random.RandomState(3).randn(k)*np.exp(-((tt-.12)/.1)**2)*.25
    return n
add(sfx,gasp(0),0.35,.35)
for tg in ['h1','s1','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,whoosh(1.0),T('s2')-.1,.35)
buzz(T('s3')+.15,.45);chime(T('s3')+.2)
add(sfx,whoosh(.5),T('p1')+.2,.3)
chime(T('cta'))
