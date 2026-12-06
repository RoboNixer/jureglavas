import numpy as np
def rewind(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+1400*tt/d;ph=np.cumsum(f)/SR;return (np.sign(np.sin(2*np.pi*ph))*.25+np.sin(2*np.pi*ph*2)*.2)*np.sin(np.pi*tt/d)*.5
def thud(d=.35):
    # cardboard box landing: soft low thump + papery rustle, our own
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(7).randn(k);n=np.convolve(n,np.ones(14)/14,'same')
    return (np.sin(2*np.pi*(90-60*tt)*tt)*np.exp(-tt*18)*.9+n*np.exp(-tt*25)*.6)
def stomp(d=.4):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(9).randn(k);return (np.sin(2*np.pi*60*tt)*np.exp(-tt*14)+np.convolve(n,np.ones(6)/6,'same')*np.exp(-tt*20)*.8)*.8
def wheels(d=2.2):
    k=int(d*SR);tt=np.arange(k)/SR;n=np.random.RandomState(4).randn(k);n=np.convolve(n,np.ones(30)/30,'same');return n*(.6+.4*np.sin(2*np.pi*7*tt))*np.sin(np.pi*tt/d)*1.4
beat(0,DUR,turn=T('s1'),seed=1906,key=55)
add(sfx,whoosh(.4),T('h1')-.12,.3)
D=T('r1')-T('h1')
for i in range(4): add(sfx,thud(),T('h1')+i*D/4+.7*D/4,.45)
add(sfx,rewind(1.7),T('r1'),.35)
add(sfx,whoosh(.35),T('s1')-.12,.3)
buzz(T('s2')+.15,.5);chime(T('s2')+.2)
add(sfx,wheels(2.2),T('s3'),.3)
add(sfx,stomp(),T('s3')+1.2,.5)
add(sfx,whoosh(.45),T('p1')-.1,.3)
add(sfx,thud(),T('p1')+.9,.35)
chime(T('cta'))
