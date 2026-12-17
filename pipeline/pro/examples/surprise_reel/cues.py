beat(0,DUR,turn=T('s1'),seed=1716,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def popme(t,g=.25): add(sfx,tone(660,.16,.06,(1,2))*.5,t,g)
def thud(t,g=.3): add(sfx,impact(.16),t,g);add(sfx,tone(150,.14,.05,(1,1.5))*.7,t,g)
def blower(t,g=.16):
    k=int(.5*SR);tt=np.arange(k)/SR;f=420+170*np.minimum(tt/.12,1)+14*np.sin(tt*170);s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4;add(sfx,lp(s,2600)*np.minimum(tt/.02,1)*np.minimum((.5-tt)/.08,1),t,g)
def crunch(t,g=.18):
    for i in range(7): add(sfx,bp(noise(.05),2500,9000)*env(int(.05*SR),.0005,.014),t+i*.045+rng.random()*.02,g)
A,B,H,C1,C2,Q,F,EN=SC[:8]
blower(.04,.1);pop(A['say'][0]['at'],.24);add(sfx,whoosh(.4),1.6,.14)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);m=B['msgs'];pop(b+m[2]['at'],.18);pop(b+m[3]['at'],.3);add(sfx,trombone([62,61,60],.2),b+m[3]['at']+.35,.09);pop(b+m[4]['at'],.2)
h=H['t0'];add(sfx,whoosh(.3),h-.08,.18);m=H['msgs'];popme(h+m[2]['at']);pop(h+m[4]['at'],.2);popme(h+m[5]['at'])
t=C1['t0'];add(sfx,whoosh(.45),t-.1,.24);popme(t+.35);t=C2['t0'];add(sfx,whoosh(.3),t,.18);pop(t+.2);chime(t+.25)
q=Q['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.2,.4);chime(q+.25)
for x in Q['tick'][:3]: pop(q+x,.2)
thud(q+Q['nopeAt'],.34);pop(q+Q['oops'][1],.26)
f=F['t0'];la=F['liteAt'];add(sfx,whoosh(.45),f-.1,.18);pop(f+F['say'][0]['at'],.24);add(sfx,clack(),f+F['doorAt'],.3);add(sfx,clack(),f+la,.34);thud(f+la+.04,.4);sparkle(f+la+.1);blower(f+la+.12,.2);blower(f+la+.4,.14);crunch(f+la+.12,.22);crunch(f+la+.75,.14);pop(f+F['say'][2]['at'],.28)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
