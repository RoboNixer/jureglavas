def ping(t,g=1):dong(t,1318,.24*g);dong(t+.13,1046,.18*g)
def rainf(t0,t1,g,lo=900,hi=7000):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;x=rng.normal(size=(m,2));e=np.minimum(1,np.minimum(w/.02,(t1-t0-w)/.25).clip(0));i=int(t0*sr);y=np.stack([bp(x[:,c],lo,hi,1)+.9*bp(x[:,c],200,700,1) for c in(0,1)],1)*(e*g)[:,None];fx[i:i+m]+=y[:max(0,N-i)]
    for _ in range(int((t1-t0)*38)):u=rng.uniform(t0,t1-.06);k=int(.05*sr);q=np.arange(k)/sr;f=rng.uniform(900,2600);add(np.sin(2*np.pi*(f*q+f*5*q*q))*np.exp(-q*110),u,g*rng.uniform(.3,1.1),rng.uniform(-.8,.8))
def thunder(t,g):
    m=int(2.2*sr);w=np.arange(m)/sr;x=rng.normal(size=m);add((bp(x,35,160,1)*np.exp(-w*1.7)*(1+.6*np.sin(2*np.pi*3.1*w+1))+.5*bp(x,160,900,1)*np.exp(-w*6))*np.minimum(1,w/.01),t,g,-.2)
def fireb(t0,t1,g):
    m=int((t1-t0)*sr);w=np.arange(m)/sr;add(bp(rng.normal(size=m),120,900)*(.7+.3*np.sin(2*np.pi*.9*w))*np.minimum(1,np.minimum(w/.3,(t1-t0-w)/.3).clip(0)),t0,g*.5)
    for _ in range(int((t1-t0)*11)):u=rng.uniform(t0+.1,t1-.1);k=int(.018*sr);q=np.arange(k)/sr;add(bp(rng.normal(size=k),1200,7000)*np.exp(-q*300),u,g*rng.uniform(.5,2.6),rng.uniform(-.5,.5))
def whoosh(t,d,g,lo=250,hi=3600):m=int(d*sr);q=np.linspace(0,1,m);add(bp(rng.normal(size=m),lo,hi,1)*np.sin(np.pi*q**1.4)**2,t,g)
def crick(t0,t1,g):
    u=t0
    while u<t1:
        for j in range(3):k=int(.035*sr);w=np.arange(k)/sr;add(np.sin(2*np.pi*4300*w)*np.sin(np.pi*w/.035)*(1+.5*np.sin(2*np.pi*190*w)),u+j*.055,g,.6)
        u+=.62
rainf(0,4.4,.050);rainf(4.3,9.04,.016,500,3000);thunder(.92,.42);pop(.48,420)
swish(2.50,.14,.07);pop(2.58,520);pop(2.72,600);whoosh(3.2,1.2,.12);swish(4.98,.14,.05)
for k in range(len(KT)):tick(T_K[k]+rng.uniform(-.012,.012),.10)
swish(T_C1-.08,.12,.06);pop(T_C1,740);pop(T_C2,880);pop(T_C2+.11,1175)
whoosh(8.86,.34,.16);tick(9.25,.10);tick(9.55,.10);tick(9.85,.10)
buzz(T_PING,.40);ping(T_PING+.01,1.25);ping(T_PING+.13,.6)
thud(T_GRAB,.16);swish(T_GRAB+.05,.3,.10);whoosh(10.70,.75,.30,200,5200)
fireb(T_SAT,16.9,.040);crick(11.8,16.6,.010);clink(12.35,.05);whoosh(12.95,.5,.07);pop(13.12,660);pop(14.50,880);pop(14.60,1320)
