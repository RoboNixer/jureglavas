beat(0,DUR,turn=T('s2'),seed=1402,key=57)
def ring(t0,d=1.8):
    k=int(d*SR);tt=np.arange(k)/SR
    env=(np.sin(2*np.pi*4*tt)>0).astype(float)*np.exp(-tt*.3)
    return (np.sin(2*np.pi*1320*tt)+.5*np.sin(2*np.pi*1760*tt))*env*.12
import numpy as np
add(sfx,ring(0),0.0,.35)
buzz(0.15,.45);chime(0.2)
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,ring(0,2.2),T('s3')+.05,.3);buzz(T('s3')+.35,.45);chime(T('s3')+.4)
add(sfx,whoosh(1.2),T('s4')+.1,.35)
add(sfx,whoosh(.5),T('p1')+.2,.3)
chime(T('cta'))
