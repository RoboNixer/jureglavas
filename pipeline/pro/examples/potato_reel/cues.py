beat(0,DUR,turn=T('s1'),seed=1812,key=55)
import json as _j
SC=_j.load(open('scenes.json'))['scenes']
def pop(t,g=.3): add(sfx,tone(990,.14,.05,(1,2))*.5,t,g);add(sfx,tone(1480,.1,.03)*.3,t,g)
def boop(t,g=.14): add(sfx,tone(520,.12,.04,(1,2))*.5,t,g);add(sfx,tone(780,.1,.03)*.35,t+.09,g)
def jingle(t,n=5,g=.09):
    for i in range(n): add(sfx,tone(3100+(i%2)*420,.18,.05,(1,1.5,2.3))*.4,t+i*.11,g)
A,B,C1,H,C2,F,EN=SC[:7]
jingle(.05);boop(1.2);boop(2.6)
b=B['t0'];add(sfx,whoosh(.35),b-.08,.2);add(sfx,boing(),b+.25,.22);pop(b+2.5,.22)
c=C1['t0'];add(sfx,whoosh(.35),c-.08,.2)
for x in C1['shops']: add(sfx,impact(.16),c+x[0],.28)
h=H['t0'];add(sfx,whoosh(.45),h-.1,.24);add(sfx,clack(),h+1.5,.2);pop(h+3.0);chime(h+3.05)
q=C2['t0'];add(sfx,whoosh(.35),q-.08,.16);buzz(q+.2,.4);chime(q+.25);add(sfx,clack(),q+C2['tapAt'],.26);pop(q+C2['tapAt']+.3,.28);sparkle(q+C2['tapAt']+.35)
f=F['t0'];add(sfx,whoosh(.7),f+.6,.3);boop(f+1.4);add(sfx,boing(),f+F['bot']['bedAt'],.22)
chime(T('cta'));pop(EN['t0']+EN['psAt'],.22)
