def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def cut_(t,g,pan=0):
    m=int(.10*sr);w=np.arange(m)/sr;f=rng.uniform(2600,3800);add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.52*w))*np.exp(-w*60),t,g,pan)
def hum(t0,t1,g):m=int((t1-t0)*sr);w=np.arange(m)/sr;add((np.sin(2*np.pi*100*w)+.5*np.sin(2*np.pi*200*w)+.2*np.sin(2*np.pi*300*w))*np.minimum(1,np.minimum(w/.1,(t1-t0-w)/.1)),t0,g)
def squish(t,d,g):m=int(d*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),400,2600,1)*np.sin(np.pi*w/d)*(.5+.5*np.sin(2*np.pi*21*w+3*np.sin(w*30))),t,g,.2)
def crowd(t0,t1,g,up=.2,dn=.4):   # a hall full of people: many short wide-band voices
    m=int((t1-t0)*sr);w=np.arange(m)/sr;e=np.minimum(1,w/up)*np.minimum(1,(t1-t0-w)/dn);x=sum(bp(rng.normal(size=m),f*.8,f*1.25,1)*(.6+.4*np.sin(2*np.pi*rng.uniform(3,9)*w+rng.uniform(0,6))) for f in(420,640,900,1250,1900,2700));add(x*e,t0,g)
    for _ in range(int((t1-t0)*2.2)):
        u=rng.uniform(t0,t1-.35);d=rng.uniform(.25,.5);k=int(d*sr);z=np.arange(k)/sr;f=rng.uniform(520,1000)*(1+.25*np.sin(np.pi*z/d));p=2*np.pi*np.cumsum(f)/sr;add(bp(np.sin(p)+.5*np.sin(2*p)+.35*np.sin(3*p),500,3400)*np.sin(np.pi*z/d),u,g*.5,rng.uniform(-.8,.8))
def clap(t,g):m=int(.09*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),120,900)*np.exp(-w*55),t,g)   # two oven gloves
def glass(t,g,f=1900):m=int(.5*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*f*w)*np.exp(-w*16)+.4*np.sin(2*np.pi*f*2.7*w)*np.exp(-w*30),t,g,-.3)
# the glass and the fork answer every beat from upstairs
for k in range(0,37,2):
    u=.10+k*.25
    if not 4.8<u<6.4:glass(u+.01,.022,1900+40*(k%3))
    if k%4==0 and not 4.8<u<6.4:cut_(u+.03,.022,-.5)
[tick(2.55+.06*k,.08) for k in range(7)];pop(3.57,880);pop(3.66,1175);pop(7.06,620);pop(8.52,880);squish(8.35,.6,.07);swish(7.98,.25,.05)
paper(9.66,.25,.06);pop(12.72,740);pop(12.80,988)
swish(13.70,.28,.07);thud(14.00,.26);cut_(14.02,.10);cut_(14.09,.07,-.3);glass(14.01,.05)
pop(15.80,620);pop(16.25,620)
for k in range(8):tick(15.62+.5*k,.075 if k%2 else .055)
hum(15.55,19.7,.006);hum(21.40,25.3,.007)
crowd(19.72,21.40,.045);[tick(21.5+.5*k,.045) for k in range(8)];pop(22.46,780);pop(22.56,620);pop(23.86,520)
paper(25.42,.3,.10);thud(25.5,.07);swish(25.9,.4,.04)
pop(27.32,520);pop(27.42,660)
pop(28.72,660);pop(30.36,740);pop(31.17,880);pop(31.27,1175)
buzz(32.99,.42);ping(33.0,1.15)
swish(33.64,.35,.10);thud(34.10,.30);glass(33.68,.06);cut_(33.72,.08);[cut_(33.7+.07*k,.05*(1-k/12),.2) for k in range(10)]
crowd(34.5,40.86,.030);[clap(34.25+.5*k,.20) for k in range(0,5)];crowd(39.5,41.3,.060,.1,.5)
for t in(36.85,37.35,37.85,38.35,38.85):[tick(t-.10+.05*k,.07) for k in range(3)]
pop(39.46,520);pop(39.56,780)
pop(42.50,880);pop(42.60,660);crowd(42.9,44.0,.018,.2,.5)
for k in range(0,16,2):glass(44.01+k*.25,.018)
pop(44.1,780);pop(46.46,880);pop(46.56,1175)
