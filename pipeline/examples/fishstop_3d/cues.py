import numpy as np
def blub(d=.5,seed=0):
    # our own bubbly 'blub': short rising sine blips
    k=int(d*SR);tt=np.arange(k)/SR;out=np.zeros(k);r=np.random.RandomState(seed)
    for i in range(4):
        s=int((i*.11+r.rand()*.03)*SR);n=int(.07*SR);ts=np.arange(n)/SR
        if s+n<k: out[s:s+n]+=np.sin(2*np.pi*(380+i*60+2400*ts)*ts)*np.sin(np.pi*ts/.07)*.3
    return out
def shake(d=.3,seed=0):
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    return np.convolve(r.randn(k),np.ones(3)/3,'same')*(np.sin(tt*2*np.pi*14)>0)*np.exp(-tt*5)*.18
beat(0,DUR,turn=T('s2'),seed=1310,key=57)
add(sfx,blub(.5,1),.2,.45); add(sfx,blub(.5,2),1.5,.4)
add(sfx,whoosh(.4),T('s1')-.1,.3)
add(sfx,whoosh(.35),T('s2')-.1,.25)
for i in range(6): buzz(T('s3')+i*3.1/6+.02,.18)
chime(T('s3')+.05)
add(sfx,whoosh(.4),T('q1')-.1,.3)
chime(T('s4')+1.5)
add(sfx,blub(.5,3),T('p1')+.3,.35)
add(sfx,whoosh(.45),T('p1')+1.2,.3)
chime(T('cta'))
