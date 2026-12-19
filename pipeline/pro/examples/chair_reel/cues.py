beat(0,DUR,turn=T('s1'),seed=1912,key=54)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def creak(t,g=.16): add(sfx,tone(180,.35,.02,(1,1.5))*.5,t,g);add(sfx,tone(140,.3,.02)*.4,t+.12,g)
def jingle(t,n=5,g=.09):
    for i in range(n): add(sfx,tone(3100+(i%2)*420,.18,.05,(1,1.5,2.3))*.4,t+i*.11,g)
A,B,C1,H,C2,F,EN=SC[:7]
jingle(.05);creak(1.6);creak(3.4)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);creak(b+1.4,.24);pop(b+.6,.2)
c=C1['t0'];add(sfx,whoosh(.35),c-.08,.2);pop(c+.5,.18);pop(c+1.3,.18);pop(c+2.1,.2)
h=H['t0'];add(sfx,whoosh(.45),h-.1,.24);add(sfx,clack(),h+1.2,.2);pop(h+3.2);chime(h+3.25)
q=C2['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.2,.4);add(sfx,clack(),q+1.0,.26);pop(q+1.3,.28);sparkle(q+1.35);buzz(q+2.4,.4);chime(q+2.45)
f=F['t0'];add(sfx,whoosh(.7),f+.3,.3);add(sfx,clack(),f+2.1,.28);pop(f+2.15,.3);sparkle(f+2.2)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
