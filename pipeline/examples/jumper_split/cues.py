import numpy as np
beat(0,DUR,turn=T('s3'),seed=1410,key=57)
def thud(d=.25):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*np.cumsum(np.linspace(140,55,k))/SR)*np.exp(-tt*14)*.3
for tg in ['h1','s1','s2','s3','s4']: add(sfx,whoosh(.35),T(tg)-.12,.26)
m0=T('s3')-T('s2')
for i in range(4): add(sfx,thud(),T('s2')+.3+i*m0/4,.35)
buzz(T('s4')+.15,.45);chime(T('s4')+.2)
add(sfx,whoosh(.6),T('p1')+2.4,.28)
chime(T('cta'))
