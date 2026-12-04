import numpy as np
def creak(d=.7,f=95,seed=0):
    # our own wooden creak: slow pitch-bent saw + rasp noise
    k=int(d*SR);tt=np.arange(k)/SR;r=np.random.RandomState(seed)
    fr=f*(1+.35*np.sin(np.pi*tt/d)+.08*np.sin(2*np.pi*13*tt))
    ph=np.cumsum(fr)/SR;w=2*(ph%1)-1;w=np.tanh(2.5*w)
    n=np.convolve(r.randn(k),np.ones(8)/8,'same')*(.5+.5*np.sign(np.sin(2*np.pi*fr*tt*.5)))
    env=np.sin(np.pi*tt/d)**.7
    return (w*.7+n*.4)*env*.25
def thud(d=.5):
    k=int(d*SR);tt=np.arange(k)/SR
    return np.sin(2*np.pi*(70-30*tt/d)*tt)*np.exp(-tt*9)*.6
def shutter():
    k=int(.08*SR);n=np.random.RandomState(3).randn(k)*np.exp(-np.arange(k)/SR*60)*.35;return n
beat(0,DUR,turn=T('s2'),seed=2004,key=55)
add(sfx,creak(.9,90,1),1.2,.35);add(sfx,creak(.8,110,2),2.4,.3);add(sfx,creak(1.0,80,3),3.6,.4)
add(sfx,whoosh(.4),T('h0')-.15,.3)
add(sfx,creak(.9,85,4),T('h0')+.3,.35);add(sfx,creak(.7,100,5),T('h0')+2.7,.3)
LL=(T('s2')-T('s1'))/3
for i in range(3): add(sfx,creak(.8,95-i*8,6+i),T('s1')+i*LL+LL*.45,.45)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.4,.5);chime(T('s3')+.45)
buzz(T('s4')+.1,.5);chime(T('s4')+.15)
add(sfx,creak(1.0,120,9),T('s4')+1.6,.4);add(sfx,thud(),T('s4')+2.5,.5)
add(sfx,whoosh(.45),T('p1')-.1,.3)
for f in [1.0,1.9,2.7]: add(sfx,shutter(),T('p1')+f,.4)
add(sfx,creak(.9,85,11),T('p1')+.5,.25)
chime(T('cta'))
