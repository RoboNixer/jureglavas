beat(0,DUR,turn=T('m1'),seed=1621,key=52)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def motor(t0,d,f0=26,f1=34,g=.2,fi=.25,fo=.4):
    k=int(d*SR);tt=np.arange(k)/SR;f=np.linspace(f0,f1,k)+1.5*np.sin(tt*5);ph=np.cumsum(f)/SR
    p=np.exp(-((ph%1)*7))*(1+.5*(np.floor(ph)%2));x=lp(noise(d),900)[:k]*p*1.6+np.sin(2*np.pi*ph*3)*p*.5+np.sin(2*np.pi*ph*5)*p*.3
    add(sfx,x*np.minimum(tt/fi,1)*np.minimum((d-tt)/fo,1),t0,g)
A,B1,C1,D,E,F,EN=SC[:7]
motor(0,1.5,30,44,.34,.05,.3);motor(1.3,B1['t0']-1.1,34,52,.3,.2,.4);add(sfx,whoosh(.6),1.5,.14);add(sfx,horn(.35),2.75,.10)
b=B1['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B1['msgs'];popme(b+m[2]['at']);pop(b+m[3]['at'],.24);pop(b+m[4]['at'],.28)
c=C1['t0'];m=C1['msgs'];add(sfx,whoosh(.3),c-.08,.14);sparkle(c+m[5]['at']);pop(c+m[6]['at'],.26);pop(c+m[7]['at'],.3);motor(c+m[7]['at']+.05,.7,36,50,.2,.05,.4)
d=D['t0'];add(sfx,whoosh(.45),d-.1,.24);popme(d+.6);pop(d+2.7,.22);chime(d+2.75)
e=E['t0'];add(sfx,whoosh(.3),e-.08,.16);buzz(e+.1,.4);chime(e+.15);buzz(e+1.6,.3)
f=F['t0'];add(sfx,whoosh(.5),f-.1,.18)
for i in range(4): motor(f+.2+i*.72+.5,1.7,48,30,.2,.8,.5);
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
