CAPFIX={'Memo Pie':'Memopai'}
import numpy as np
def puff(d=.4):
    k=int(d*SR);tt=np.arange(k)/SR;return lp(noise(d),900)*np.exp(-tt*7)*.7
def thunder(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;return lp(noise(d),300)*np.exp(-tt*2.2)*(1+.6*np.sin(tt*9))*.9
def popS(d=.12):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*np.cumsum(900-500*tt/d)/SR)*np.exp(-tt*30)*.6
beat(0,DUR,turn=T('s3'),seed=203,key=54)
add(sfx,whoosh(.5),0.0,.25)
add(sfx,puff(),T('s1')+.95,.5);add(sfx,thunder(),T('s1')+2.55,.6)
for tg in ['s2','s3','s4','s7']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,whoosh(.3),T('s4')+1.3,.2);chime(T('s4')+1.32)
buzz(T('s5')+.05,.6);chime(T('s5')+.1);add(sfx,popS(),T('s5')+2.55,.6)
for dt in [.45,1.35,1.95,2.15,2.3,2.42,2.52,2.6,2.68,2.75]: add(sfx,popS(),T('s6')+dt,.45)
for j in range(4): add(sfx,popS(),T('s7')+2.3+j*.2,.4)
add(sfx,whoosh(.5),T('p1')-.1,.35)
chime(T('cta'))
