def crunch(t,g,pan=0):
    m=int(.20*sr);q=np.arange(m)/sr;gr=np.repeat(rng.random(m//90+1),90)[:m]**2;add(bp(rng.normal(size=m),500,5200)*np.sin(np.pi*np.minimum(1,q/.20))**.8*gr,t,g,pan)
def creak(t0,d,g,f0=180,f1=330):
    m=int(d*sr);q=np.linspace(0,1,m);fr=f0+(f1-f0)*q+22*np.sin(q*19);p=np.cumsum(fr)/sr;x=((p*1.0)%1<.10).astype(float)-.1;add(bp(x,300,3600)*np.sin(np.pi*q)**.5*(.6+.4*np.sin(q*37)),t0,g,-.1)
def windy(t0,t1,g):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;x=bp(rng.normal(size=m),220,900,1)*(.6+.4*np.sin(w*1.1)*np.sin(w*.37+1));add(x*np.minimum(1,np.minimum(w/.5,(t1-t0-w)/.4)),t0,g)
def rub(t0,t1,g):   # a woollen mitten on snowy wood
    for k in range(int((t1-t0)*8)):swish(t0+k/8,.13,g*(1 if k%2 else .75),.2-.4*k/8/(t1-t0))
def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def glassy(t,k,g):
    for _ in range(k):u=t+rng.exponential(.09);m=int(.3*sr);w=np.arange(m)/sr;f=rng.uniform(1800,5200);add((np.sin(2*np.pi*f*w)+.5*np.sin(2*np.pi*f*1.6*w))*np.exp(-w*rng.uniform(16,34)),u,g*rng.uniform(.3,1),rng.uniform(-.5,.5))
def kettle(t0,t1,g):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;u=w/(t1-t0);fr=1900+260*u+18*np.sin(w*34);add((np.sin(2*np.pi*np.cumsum(fr)/sr)*.35+bp(rng.normal(size=m),1700,2600)*.5)*np.minimum(1,w/.4)*np.minimum(1,(t1-t0-w)/.15),t0,g)
windy(0,3.9,.05);snap(.17,.22);snap(.51,.22);tock(2.38,.30,.8);creak(2.44,.75,.11)
pop(4.08,1250);bird(4.3,3,.012);bird(5.2,2,.010,3900,-.3)
for k in range(5):tock(4.26+k*.13,.05,2.1)
tock(4.98,.16,2.4);pop(5.98,740);swish(7.52,.12,.05);pop(7.60,900)
bird(9.3,3,.010);stretch(9.3,.8,.045,120,210);creak(9.9,.45,.10,120,95);stretch(10.35,.25,.10,150,90);thud(10.40,.55);knock(10.42,.55,.7);jangle(10.44,.05);knock(10.62,.22,1.3)
m=int(.85*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),2500,8000)*np.exp(-w*4.5),10.52,.05,-.3)
pop(11.24,900);bird(12.2,2,.008);stretch(13.12,.6,.12,110,260);glassy(13.45,10,.030);thud(13.72,.45);glassy(13.72,26,.055);knock(13.74,.40,1.2);glassy(14.02,7,.028);creak(13.95,.6,.05,240,200);pop(13.95,700)
pop(15.14,900);swish(16.40,.12,.05);pop(16.45,900)
windy(17.62,25.1,.055)
for t in(17.98,18.34,18.70,19.06):knock(t,.50,1.25);tock(t+.004,.40,.8);thud(t,.12)
for t in(25.16,26.18,27.18):tock(t,.34,.7);dong(t,392,.05);pop(19.46,740);pop(21.0,420);pop(22.16,620);buzz(22.17,.14);windy(23.4,25.2,.05)
for t in np.arange(25.3,28.1,.5):tock(t,.07,1.6 if int(t*2)%2 else 1.3)
pop(29.02,740);pop(31.75,880);pop(31.86,1175)
buzz(33.04,.45);ping(33.05,1.1)
for k in range(4):crunch(33.98+k*.31,.42,.2*(-1)**k)
rub(35.08,36.28,.10);thud(36.30,.10);crunch(36.34,.16);crunch(36.48,.10,-.2)
kettle(37.5,39.75,.022);[clink(37.8,.03),clink(38.9,.025)]
for i,t in enumerate((40.02,40.55,41.2,41.9,42.45,43.0)):
    boom(t,.17,(-.3,.2,-.4,.1,.3,-.1)[i],16)
    m=int(.6*sr);w=np.arange(m)/sr;fr=700+1500*(w/.6)**1.4;add(np.sin(2*np.pi*np.cumsum(fr)/sr)*np.sin(np.pi*w/.6)**1.5,t-.62 if t>40.6 else t-.2,.012,(-.3,.2,-.4,.1,.3,-.1)[i])
