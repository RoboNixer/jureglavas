import numpy as np
def tapS(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*1200*tt)*np.exp(-tt*90)*.35
def squelch(d=.22):
    k=int(d*SR);tt=np.arange(k)/SR;f=180-tt*500;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*12)*.5
beat(0,DUR,turn=T('s2'),seed=1207,key=57)
for dt in [.9,1.9,2.9]: add(sfx,squelch(),dt,.4)
add(sfx,whoosh(.4),T('h1')+1.6,.3)
for tg,dt in [('s2',1.75),('s3',.75),('s4',.75),('s4',1.6),('s5',.65)]: add(sfx,tapS(),T(tg)+dt,.5)
for tg in ['s3','s4']: add(sfx,whoosh(.3),T(tg)-.15,.18)
chime(T('s5')+1.45)
chime(T('s6')+2.6)
add(sfx,whoosh(.35),T('p1')-.3,.25);buzz(T('p1')-.1,.6);chime(T('p1')-.05)
chime(T('cta'))
