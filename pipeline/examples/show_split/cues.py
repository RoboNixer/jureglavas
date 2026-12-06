import numpy as np
beat(0,DUR,turn=T('s2'),seed=1406,key=55)
def bells(t0,d=1.2):
    k=int(d*SR);tt=np.arange(k)/SR;o=np.zeros(k)
    for i,f in enumerate([1568,1976,2349,1976]):
        s=int(i*.18*SR);n=k-s;u=np.arange(n)/SR;o[s:]+=np.sin(2*np.pi*f*u)*np.exp(-u*5)*.05
    return o
add(sfx,bells(0,1.2),0.0,.25)
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.3,.45);chime(T('s3')+.35)
add(sfx,whoosh(.6),T('p1')+.1,.3)
add(sfx,whoosh(1.0),T('p1')+1.6,.3)
add(sfx,bells(0,1.2),T('p1')+2.4,.25)
chime(T('cta'))
