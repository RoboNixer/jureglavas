import numpy as np
beat(0,DUR,turn=T('s2'),seed=1404,key=54)
def ring(t0,d=1.8):
    k=int(d*SR);tt=np.arange(k)/SR
    env=(np.sin(2*np.pi*5*tt)>0).astype(float)*np.exp(-tt*.4)
    return (np.sin(2*np.pi*1180*tt)+.5*np.sin(2*np.pi*1580*tt))*env*.11
add(sfx,ring(0,1.6),0.0,.3)
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.45,.45);chime(T('s3')+.5)
add(sfx,ring(0,1.4),T('s4')+.05,.25)
add(sfx,whoosh(.6),T('p1')+.1,.3)
add(sfx,whoosh(1.0),T('p1')+1.9,.3)
chime(T('cta'))
