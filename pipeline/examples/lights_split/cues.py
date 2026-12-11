import numpy as np
beat(0,DUR,turn=T('s2'),seed=1411,key=54)
def crow(d=1.1,f0=520):
    k=int(d*SR);tt=np.arange(k)/SR
    seg=np.interp(tt,[0,.12,.3,.45,.7,d],[f0,f0*1.5,f0*1.35,f0*1.7,f0*1.6,f0*.9])
    ph=2*np.pi*np.cumsum(seg*(1+.04*np.sin(2*np.pi*38*tt)))/SR
    env=np.minimum(1,tt/.03)*np.exp(-np.maximum(0,tt-.75)*8)
    sig=np.sign(np.sin(ph))*.35+np.sin(2*ph)*.3+np.sin(3*ph)*.15
    return sig*env*.16
def click(d=.08):
    k=int(d*SR);tt=np.arange(k)/SR;return np.random.RandomState(5).randn(k)*np.exp(-tt*80)*.25
def tink(f,d=.4):
    k=int(d*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*f*tt)*np.exp(-tt*10)*.1
add(sfx,crow(),0.35,.5)
for i,f in enumerate([1568,1760,2093,2349,1976]): add(sfx,tink(f),1.6+i*.3,.25)
for tg in ['h1','s1','s1b','s2','s3']: add(sfx,whoosh(.35),T(tg)-.12,.26)
add(sfx,crow(.9,600),T('s3')+1.7,.32)
buzz(T('s3')+.15,.45);chime(T('s3')+.2)
add(sfx,click(),T('s3')+2.1,.6)
add(sfx,whoosh(.8),T('p1')+.5,.28)
chime(T('cta'))
