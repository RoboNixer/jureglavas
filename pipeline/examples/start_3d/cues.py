import numpy as np
def clickS(d=.15):
    k=int(d*SR);tt=np.arange(k)/SR;return (lp(noise(d),3000)*np.exp(-tt*60)+np.sin(2*np.pi*1800*tt)*np.exp(-tt*80))*.7
def hiss(d=2.4):
    k=int(d*SR);tt=np.arange(k)/SR;return lp(noise(d),5000)*np.minimum(1,tt/1.2)*np.exp(-np.maximum(0,tt-1.6)*4)*.22
def tapS(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*1200*tt)*np.exp(-tt*90)*.35
beat(0,DUR,turn=T('s2'),seed=311,key=55)
add(sfx,whoosh(.4),0.0,.2)
add(sfx,whoosh(.4),T('s1')+1.65,.3)
for tg,dt in [('s2',1.9),('s3',.9),('s4',.9),('s4',1.9),('s5',.9),('s5',1.8)]: add(sfx,tapS(),T(tg)+dt,.5)
for tg in ['s3','s4','s5','s6']: add(sfx,whoosh(.3),T(tg)-.1,.18)
add(sfx,hiss(),T('s6')+.4,.5)
add(sfx,clickS(),T('p1')+.15,.9);chime(T('p1')+.2)
add(sfx,whoosh(.35),T('s7')-.1,.25);buzz(T('s7')+.05,.6);chime(T('s7')+.1)
chime(T('cta'))
