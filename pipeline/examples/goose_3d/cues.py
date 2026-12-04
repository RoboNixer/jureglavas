import numpy as np
def honk(d=.32,f=330,seed=0):
    # our own goose honk: nasal buzzy saw with a pitch bend
    k=int(d*SR);tt=np.arange(k)/SR;fr=f*(1+.18*np.sin(np.pi*tt/d))*(1-.1*tt/d)
    ph=np.cumsum(fr)/SR;w=2*((ph%1))-1;w=np.tanh(3*w)+.4*np.sin(2*np.pi*ph*3)
    env=np.minimum(1,tt/.02)*np.exp(-tt*3)*(tt<d)
    return w*env*.22
def flap(d=1.2):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(5).randn(k);n=np.convolve(n,np.ones(30)/30,'same')
    return n*(.5+.5*np.sin(2*np.pi*7*tt))**2*np.sin(np.pi*tt/d)*1.4
def wind(d=4.6):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k);n=np.convolve(n,np.ones(60)/60,'same')
    return n*np.sin(np.pi*tt/d)**1.2*1.5
beat(0,DUR,turn=T('s2'),seed=1204,key=57)
add(sfx,wind(),0.0,.4)
add(sfx,honk(.3,300),4.55,.4);add(sfx,honk(.26,360),4.95,.3)
add(sfx,whoosh(.4),T('h0')-.15,.3)
add(sfx,honk(.28,320),T('h0')+3.3,.3)
LL=(T('s2')-T('s1'))/3.1
for i in range(3):
    add(sfx,flap(.6),T('s1')+i*LL+LL*.25,.3);add(sfx,honk(.3,300+i*45),T('s1')+i*LL+LL*.7,.45)
for tg in ['s2','s3','s4','s5']: add(sfx,whoosh(.35),T(tg)-.12,.3)
buzz(T('s3')+.4,.5);chime(T('s3')+.45)
add(sfx,honk(.22,380),T('s3')+.9,.25)
add(sfx,honk(.25,340),T('s4')+1.3,.25)
add(sfx,flap(2.4),T('s5')+.2,.35)
add(sfx,whoosh(.45),T('p1')-.1,.3)
add(sfx,honk(.3,290),T('p1')+4.0,.35)
chime(T('cta'))
