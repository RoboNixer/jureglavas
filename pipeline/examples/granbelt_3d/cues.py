import numpy as np
def rumble(d=.6,seed=0):
    # our own soft conveyor-belt rattle
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    n=np.convolve(r.randn(k),np.ones(40)/40,'same')
    return n*(0.6+0.4*np.sin(2*np.pi*7*tt))*np.sin(np.pi*tt/d)*.5
def ding(f=880,d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return (np.sin(2*np.pi*f*tt)+.4*np.sin(2*np.pi*f*2.01*tt))*np.exp(-tt*6)*.22
beat(0,DUR,turn=T('s2'),seed=1311,key=55)
add(sfx,rumble(1.2,1),.1,.35); add(sfx,rumble(1.2,2),2.4,.3)
for i in range(3): add(sfx,ding(760+i*60,.35),.2+i*1.3,.3)
add(sfx,whoosh(.4),T('s1')+1.9,.3)
add(sfx,whoosh(.35),T('s2')-.1,.25)
add(sfx,whoosh(.35),T('q1')-.1,.25)
chime(T('s3')+2.1)
buzz(T('s4')+.1,.3); chime(T('s4')+.15)
add(sfx,whoosh(.4),T('s4')+1.6,.3)
chime(T('cta'))
