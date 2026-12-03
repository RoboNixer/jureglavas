import numpy as np
def boing(d=.42,f0=520,f1=180):
    # our own 'flip' spring gag: falling pitch with wobble
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(tt/d)**.7
    return np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*16*tt)))/SR)*np.exp(-tt*4)*.35
def thud(d=.22):
    k=int(d*SR);tt=np.arange(k)/SR;f=120-60*tt/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*18)*.7
def roll(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(3).randn(k)
    return n*(.05+.03*np.sin(2*np.pi*9*tt))*np.sin(np.pi*tt/d)**.5
beat(0,DUR,turn=T('s2'),seed=1203,key=54)
add(sfx,boing(),0.25,.35);add(sfx,whoosh(.4),T('h1')-.12,.3)
LL=(T('s2')-T('s1'))/3.1
for i in range(3): add(sfx,boing(.4,560+i*40,200),T("s1")+i*LL+LL*.5,.4)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+1.25,.5);chime(T('s3')+1.3)
add(sfx,roll(),T('s4')+.1,.35)
for i in range(7): add(sfx,thud(),T('s5')+.4+i*.24+.45,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
chime(T('cta'))
