import numpy as np
def crunch(d=3.3):
    # snow crunch under pushing feet + tyre creak, our own
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(3).randn(k);n=np.convolve(n,np.ones(8)/8,'same')
    steps=(np.sin(2*np.pi*1.6*tt)>.6).astype(float);return n*steps*np.minimum(1,tt/.2)*.5
def rewind(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+1400*tt/d;ph=np.cumsum(f)/SR;return (np.sign(np.sin(2*np.pi*ph))*.25+np.sin(2*np.pi*ph*2)*.2)*np.sin(np.pi*tt/d)*.5
def purr(d=4.0):
    k=int(d*SR);tt=np.arange(k)/SR;ph=2*np.pi*42*tt;return (np.sin(ph)+.5*np.sin(ph*2)+.25*np.sin(ph*3))*np.sin(np.pi*tt/d)*.35
def glug(d=2.2):
    k=int(d*SR);tt=np.arange(k)/SR;out=np.zeros(k)
    for i in range(9):
        a=int((.1+i*.22)*SR)
        if a>=k: break
        m=min(k-a,int(.12*SR));u=np.arange(m)/SR;out[a:a+m]+=np.sin(2*np.pi*(180+60*np.sin(i))*u*(1+2*u))*np.exp(-u*30)
    return out*.5
beat(0,DUR,turn=T('s1'),seed=1904,key=54)
add(sfx,crunch(3.4),0.0,.35)
add(sfx,whoosh(.4),T('h1')-.12,.3)
add(sfx,rewind(1.7),T('r1'),.35)
add(sfx,whoosh(.35),T('s1')-.12,.3)
buzz(T('s2')+.3,.5);chime(T('s2')+.35)
add(sfx,glug(2.2),T('s3')+.1,.3)
add(sfx,whoosh(.45),T('p1')-.1,.3)
add(sfx,purr(4.0),T('p1'),.3)
chime(T('cta'))
