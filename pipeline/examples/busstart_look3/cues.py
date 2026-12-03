import numpy as np
def tapS(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*1200*tt)*np.exp(-tt*90)*.35
def tick(d=.03):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*3000*tt)*np.exp(-tt*200)*.2
beat(0,DUR,turn=T('s2'),seed=523,key=57)
add(sfx,whoosh(.4),2.0,.3)
for tg,dt in [('s2',1.75),('s3',.75),('s4',.75),('s4',1.6),('s5',.65)]: add(sfx,tapS(),T(tg)+dt,.5)
for tg in ['s3','s4']: add(sfx,whoosh(.3),T(tg)-.15,.18)
chime(T('s5')+1.45)
add(sfx,whoosh(.35),T('p1')-.3,.25);buzz(T('p1')-.1,.6);chime(T('p1')-.05)
chime(T('cta'))
