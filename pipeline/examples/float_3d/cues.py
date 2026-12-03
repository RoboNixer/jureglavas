import numpy as np
def fwip(d=.45,f0=380,f1=1100):
    # our own slide-whistle 'float up' gag sound
    k=int(d*SR);tt=np.arange(k)/SR;f=f0+(f1-f0)*(tt/d)**1.3
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*tt/d)**.6*(1+.15*np.sin(2*np.pi*7*tt))*.32
def thud(d=.22):
    k=int(d*SR);tt=np.arange(k)/SR;f=120-60*tt/d
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*18)*.7
def coo(d=.5,f=420):
    k=int(d*SR);tt=np.arange(k)/SR;fr=f*(1-.18*np.sin(np.pi*tt/d))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*(np.sin(np.pi*tt/d)**2)*(1+.4*np.sin(2*np.pi*28*tt))*.28
def sip(d=.35):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(5).randn(k)
    return n*np.sin(np.pi*tt/d)*.08
beat(0,DUR,turn=T('s2'),seed=731,key=57)
add(sfx,fwip(.6),0.15,.35);add(sfx,whoosh(.4),T('h1')-.12,.3)
add(sfx,fwip(.5,300,900),T('h1')+1.4,.25)
LL=(T('s2')-T('s1'))/3.15
for i in range(3): add(sfx,fwip(.42,420+i*60,1200+i*80),T("s1")+i*LL+LL*.55,.4)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.95,.5);chime(T('s3')+1.0)
for i in range(7): add(sfx,thud(),T('s5')+.4+i*.25+.7,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3);add(sfx,coo(.5,380),T('p1')+1.2,.3);add(sfx,sip(),T('p1')+2.6,.4)
chime(T('cta'))
