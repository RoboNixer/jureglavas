import numpy as np
def fwoom(d=.7):
    k=int(d*SR);tt=np.arange(k)/SR;f=120+500*(tt/d)**1.5
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)**.5*np.exp(-tt*1.5)*.35+np.random.RandomState(2).randn(k)*np.sin(np.pi*tt/d)*.05
def click(d=.06):
    k=int(d*SR);tt=np.arange(k)/SR;return np.random.RandomState(5).randn(k)*np.exp(-tt*120)*.5
def flut(d=.6):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(9).randn(k)
    return n*(0.5+0.5*np.sign(np.sin(2*np.pi*22*tt)))*np.sin(np.pi*tt/d)*.08
beat(0,DUR,turn=T('s2'),seed=1220,key=50)
add(sfx,flut(1.2),0.4,.3);add(sfx,whoosh(.4),T('h1')-.12,.3)
add(sfx,fwoom(),T('s1')+1.0,.55);add(sfx,flut(1.5),T('s1')+1.6,.3)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
add(sfx,click(),T('s3')+1.1,.4)
buzz(T('s3')+1.95,.5);chime(T('s3')+2.0)
for i in range(7): add(sfx,click(),T('s5')+.5+i*.3,.45)
add(sfx,whoosh(.45),T('p1')-.1,.3);add(sfx,flut(1.4),T('p1')+.3,.25)
chime(T('cta'))
