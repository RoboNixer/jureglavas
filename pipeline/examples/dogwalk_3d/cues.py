import numpy as np
def rewind(d=1.6):
    k=int(d*SR);tt=np.arange(k)/SR;f=300+1400*tt/d;ph=np.cumsum(f)/SR;return (np.sign(np.sin(2*np.pi*ph))*.25+np.sin(2*np.pi*ph*2)*.2)*np.sin(np.pi*tt/d)*.5
def woof(d=.18,f0=300):
    k=int(d*SR);tt=np.arange(k)/SR;f=f0*(1+.5*np.exp(-tt*30))*np.exp(-tt*3);ph=np.cumsum(f)/SR
    n=np.random.RandomState(7).randn(k)*.15;return (np.sign(np.sin(2*np.pi*ph))*.35+np.sin(2*np.pi*ph)*.5+n)*np.exp(-tt*14)*np.minimum(1,tt*300)*.8
beat(0,DUR,turn=T('s1'),seed=4040,key=55)
add(sfx,woof(),.15,.25);add(sfx,woof(.15,340),.42,.2)
add(sfx,whoosh(.4),T('h1')-.12,.3)
D=T('r1')-T('h1')
for i in range(3): add(sfx,woof(.14,260),T('h1')+i*D/3+.9,.12)
add(sfx,rewind(1.6),T('r1'),.35)
add(sfx,whoosh(.35),T('s1')-.12,.3)
buzz(T('s2')+.35,.5);chime(T('s2')+.4)
buzz(T('s2')+3.4,.5);chime(T('s2')+3.45)
add(sfx,woof(),T('s2')+3.9,.2)
add(sfx,whoosh(.45),T('p1')-.1,.3)
add(sfx,woof(.15,330),T('p1')+2.4,.18)
chime(T('cta'))
