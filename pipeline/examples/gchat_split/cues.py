import numpy as np
beat(0,DUR,turn=T('s3'),seed=1403,key=55)
def ring(t0,d=1.8):
    k=int(d*SR);tt=np.arange(k)/SR
    env=(np.sin(2*np.pi*5*tt)>0).astype(float)*np.exp(-tt*.4)
    return (np.sin(2*np.pi*880*tt)+.5*np.sin(2*np.pi*1320*tt))*env*.12
def pop(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*(600+3000*tt)*tt)*np.exp(-tt*60)*.25
for tg in ['h1','s1','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
for i in range(10): add(sfx,pop(),T('s2')+.15+i*.17,.35)
buzz(T('s4')+.6,.45);chime(T('s4')+.65);buzz(T('s4')+.9,.45)
add(sfx,ring(0,1.2),T('s5')+.05,.3);add(sfx,ring(0,1.2),T('s5')+1.35,.3)
add(sfx,whoosh(1.0),T('p1')+.2,.35)
chime(T('cta'))
