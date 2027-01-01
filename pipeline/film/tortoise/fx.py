exec(open('/home/claude/mm/pipeline/film/rain/fxr.py').read().split("wet=[k+.5")[0])
def hum(t0,t1,g):   # a fridge, humming
    m=int((t1-t0)*sr);w=np.arange(m)/sr;x=.7*np.sin(2*np.pi*50*w)+np.sin(2*np.pi*100*w+.4)+.45*np.sin(2*np.pi*150*w)+.25*np.sin(2*np.pi*200*w)+.10*np.sin(2*np.pi*300*w);x=x*(1+.10*np.sin(2*np.pi*.7*w))+bp(rng.normal(size=m),90,420,1)*.9;add(x*np.minimum(1,np.minimum(w/.08,(t1-t0-w)/.06)),t0,g)
def suck(t,g,op=1):   # the rubber seal lets go / takes hold
    m=int(.16*sr);q=np.arange(m)/sr;f=(140+900*q/.16) if op else (700-560*q/.16);add((np.sin(2*np.pi*np.cumsum(f)/sr)*.5+bp(rng.normal(size=m),300,2600)*.9)*np.minimum(1,q/.004)*np.exp(-q*26),t,g);knock(t+(.02 if op else .05),g*(.7 if op else 1.6),.8)
def rattle(t,g,k=6):   # jars in the door
    for _ in range(k):clink(t+rng.uniform(0,.22),g*rng.uniform(.4,1))
def munch(t,g):   # lettuce, strawberry
    for _ in range(9):u=rng.uniform(0,.10);m=int(.022*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),900,rng.uniform(3000,7500))*np.exp(-q*rng.uniform(120,260)),t+u,g*rng.uniform(.4,1))
def snore(t,g,up=1):
    m=int(.95*sr);q=np.arange(m)/sr;f=(62 if up else 48)+6*np.sin(2*np.pi*.6*q);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*.5+.5*np.sin(2*np.pi*np.cumsum(f)/sr);e=np.sin(np.pi*q/.95)**1.3;add((bp(x,160,900)*.8+bp(rng.normal(size=m),500,2200)*.22*(1 if up else 1.5))*e*(1+.35*np.sin(2*np.pi*27*q)),t,g)
def whis(t,g):   # the out-breath of something very small
    m=int(.8*sr);q=np.arange(m)/sr;f=1500-500*q/.8;add((np.sin(2*np.pi*np.cumsum(f)/sr)*.25+bp(rng.normal(size=m),1200,2400)*.7)*np.sin(np.pi*q/.8)**1.5,t,g)
suck(.0,.26);rattle(.12,.05);snap(.04,.20)
for a,b,g in((.05,6.40,.030),(6.40,7.55,.018),(9.84,10.84,.032),(10.86,12.14,.020),(12.34,14.26,.030),(14.68,28.42,.026),(28.44,29.90,.018),(38.96,41.72,.028),(41.74,47.7,.020)):hum(a,b,g)
for k in range(4):snore(.9+1.3*2*k*.5 if 0 else 4.45+1.30*k,.050 if k<2 else .03,1);whis(5.25+1.30*k,.016 if k<2 else .01)
snore(2.2,.03)
for k in range(6):pop(8.0+k*.14,620+70*k)
snap(10.84,.30);suck(10.84,.20,0);snap(11.24,.30);suck(11.22,.16);swish(11.28,.26,.10);clink(11.54,.06);swish(11.62,.4,.08);snap(12.14,.32);suck(12.12,.22,0)
paper(13.2,.25,.08);snap(14.26,.30);suck(14.20,.24,0)
suck(14.66,.20);rattle(14.74,.035);swish(16.92,.22,.12);knock(17.52,.14,2.2);knock(17.76,.12,2.2);swish(17.92,.22,.12);knock(18.34,.14,2.0);knock(18.58,.12,2.0)
suck(18.93,.20);rattle(19.0,.035);[squelch_ for squelch_ in ()]
for k in range(8):tock(19.35+k*.19,.05,1.1+.1*(k%2));tup(19.35+k*.19,.05,1.2)
for k in range(8):munch(21.95+k*.155,.16 if t_ok(21.95+k*.155) else 0) if 0 else munch(21.90+k*.155,.15)
creak(23.35,.55,.045,420,300);munch(24.64,.16);munch(24.82,.16)
paper(25.3,.2,.06);snap(28.43,.34);suck(28.40,.26,0);munch(29.30,.07)
snore(30.05,.045);whis(30.9,.014)
for a_,k_ in((31.80,5),(32.10,5),(32.42,6),(32.74,6),(33.06,6),(33.40,6),(33.74,6),(34.08,6),(34.42,4)):[tock(a_+j*.050,.055,2.6) for j in range(k_)]
pop(34.95,740);pop(35.42,880);pop(35.53,1175);buzz(36.34,.42);ping(36.35,1.05);ping(36.47,.5)
m=int(2.1*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),300,1500,1)*(.5+.5*np.sin(2*np.pi*1.7*w)**2)*np.minimum(1,np.minimum(w/.1,(2.1-w)/.3)),36.84,.035);plink(37.0,520,.05);plink(37.25,700,.04)
munch(37.84,.24);munch(37.98,.20);munch(38.2,.12);munch(38.42,.12)
m=int(2.0*sr);w=np.arange(m)/sr
for t_,f_ in((36.95,2900),(37.1,3300),(37.6,2700),(38.3,3100),(38.45,3400)):q=np.arange(int(.10*sr))/sr;add(np.sin(2*np.pi*(f_*q+2600*q*q))*np.sin(np.pi*q/.10),t_,.018)
snore(39.3,.04);whis(40.2,.014);creak(41.1,.4,.03,300,220);suck(41.70,.34,0);rattle(41.74,.07,8);snap(41.74,.2)
pop(42.38,520);pop(42.72,660);tock(43.2,.05,2);shimmer(44.5,46.1,.018,16);snore(46.75,.05)
