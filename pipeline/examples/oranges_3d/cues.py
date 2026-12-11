import numpy as np
def whistle(d=.7,f0=2900):
    # own-synth referee whistle (pea trill)
    k=int(d*SR);tt=np.arange(k)/SR;tr=1+.5*(np.sin(2*np.pi*28*tt)>0)
    w=np.sin(2*np.pi*f0*tt+3*np.sin(2*np.pi*28*tt))*tr*np.minimum(1,tt*40)*np.minimum(1,(d-tt)*25)
    return w*.16
def cheer(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;rng=np.random.default_rng(3);n=rng.standard_normal(k)
    n=np.convolve(n,np.ones(18)/18,'same');env=np.minimum(1,tt*3)*np.exp(-np.maximum(0,tt-1.0)*3)
    return n*env*.35
def plop(f0=520):
    k=int(.12*SR);tt=np.arange(k)/SR;return np.sin(2*np.pi*f0*(1-tt*3)*tt)*np.exp(-tt*30)*.4
beat(0,DUR,turn=T('s2'),seed=4411,key=54)
add(sfx,whistle(.75),.08,.55)              # sound gag: half-time whistle at frame 1
add(sfx,plop(480),T('s1')+1.6,.35)         # the one orange 'plop'
for tg in ['s1','h1','s2','s3','s4','p1']: add(sfx,whoosh(.35),T(tg)-.12,.22)
buzz(T('s3')+.05,.45);chime(T('s3')+.15)
add(sfx,whistle(.5),T('s4')+.05,.35)
add(sfx,cheer(1.8),T('s4')+.2,.22)
for i in range(5): add(sfx,plop(500+i*60),T('s4')+.6+i*.25,.2)
chime(T('cta'))
