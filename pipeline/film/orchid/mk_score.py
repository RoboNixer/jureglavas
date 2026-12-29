s=open('/home/claude/jureglavas/pipeline/film/cake/score.py').read()
head,rest=s.split("# A lonely\n");mid,tail=rest.split("G=dict(pno=1.0")
head=head.replace("END=35.0","END=36.6").replace("IN=dict(","IN=dict(piz=45,cla=71,fag=70,glk=9,flt=73,obo=68,")
mus='''
def arp(i,t,notes,st,d,v,acc=6):
    for k,p in enumerate(notes):n(i,t+k*st,d,p,v+(acc if k%3==0 else 0))
# A hook: tiptoe pizzicato, a clarinet that is up to something (G major)
for k in range(9):
    b=(43,50,43,50,43,50,42,50,40)[k];n('piz',k*.5,.3,b,86);n('piz',k*.5+.25,.25,((59,62),(59,62),(60,62),(59,62),(59,62),(59,62),(57,62),(57,62),(55,59))[k],58)
for t,p,d in((.0,74,.22),(.25,79,.22),(.5,78,.22),(.75,79,.45),(1.5,76,.22),(1.75,74,.45),(2.5,71,.25),(2.75,72,.25),(3.0,74,.5),(3.5,66,.25),(3.75,67,.7)):n('cla',t,d,p,66)
n('slow',0,4.4,(55,62),26)
for t,p in((.75,91),(1.75,86),(3.0,86)):n('glk',t,1,p,44)
# B last winter: the same tune, warm and innocent
for i,(b,c) in enumerate(((43,(59,62,67)),(40,(59,64,67)),(36,(60,64,67)),(38,(60,62,66)))):
    t=4.5+i;n('cel',t,1.0,b+12,50);n('slow',t,1.05,c,40);n('piz',t,.4,b,72);arp('harp',t,(c[0],c[1],c[2],c[0]+12,c[2],c[1]),1/6,.6,52)
for t,p,d in((4.5,74,.5),(5.0,79,.5),(5.5,78,.25),(5.75,79,.75),(6.5,76,.5),(7.0,72,.5),(7.5,74,.25),(7.75,72,.25),(8.0,71,.5)):n('flt',t,d*1.05,p,70);n('pno',t,.8,p,44)
# C the Sundays run away: 8 beats that speed up into a hard stop
STOP=12.67;D0=8.5;CH=[(40,(59,64,67,71)),(36,(60,64,67,72)),(45,(60,64,69,72)),(43,(62,67,70,74)),(41,(60,65,69,72)),(39,(60,63,67,75)),(38,(60,63,66,74)),(47,(59,63,66,71))]
B=(STOP-D0)/8
for i,(b,c) in enumerate(CH):
    t=D0+i*B;g=i/7;n('cel',t,B,b+12 if b<41 else b,56+8*i);n('slow',t,B,c[1:],34+9*i)
    if i>1:n('vln',t,B+.05,c,40+9*i);n('bass',t,B,b,52+8*i)
    if i>3:n('horn',t,B,c[:2],50+12*(i-3));n('trem',t,B,[q+12 for q in c[1:]],46+9*i)
    if i>4:n('cho',t,B,c,54+16*(i-4))
    st=B/2 if i<2 else B/4
    for k in range(int(B/st+.01)):n('piz',t+k*st,.2,c[(0,2,1,3)[k%4]]+12,58+6*i);n('pno',t+k*st,.3,c[(0,2,1,3)[k%4]]+12,46+7*i)
    if i>2:
        for k in range(2 if i<6 else 4):n('timp',t+k*B/(2 if i<6 else 4),.4,45 if i<6 else 47,40+9*i)
# D nothing: two lonely notes
n('pno',13.72,1.6,(71,),44);n('pno',14.95,1.0,(66,),36)
# E the cover-up: bassoon on tiptoe, then she loves it
for k in range(8):n('piz',15.72+k*.25,.2,(40,47,43,47,40,47,42,47)[k],88)
for t,p,d in((15.97,52,.2),(16.22,55,.2),(16.47,58,.2),(16.72,59,.45),(17.22,58,.2),(17.47,59,.3)):n('fag',t,d,p,84)
for t,b,c in((17.8,43,(59,62,67,71)),(18.3,47,(62,67,71,74)),(18.85,48,(64,67,72,76)),(19.35,50,(62,66,69,74)),(19.85,43,(62,67,71,74))):n('piz',t,.4,(b,)+c,82);n('slow',t,.5,c,52);n('cel',t,.5,b,56)
for t,p,d in((17.8,83,.22),(18.05,86,.45),(18.85,88,.22),(19.1,86,.22),(19.35,81,.22),(19.6,84,.22),(19.85,83,.5)):n('flt',t,d,p,76);n('glk',t,.6,p,40)
n('fag',20.93,.22,55,92);n('fag',21.2,.22,54,92);n('fag',21.47,.62,52,96);n('piz',20.93,.3,(43,55),92);n('piz',21.2,.3,(42,54),92);n('piz',21.47,.5,(40,52),96);n('trem',21.47,.55,(52,55,58),34)
# F the text: warm, clear
for t,b,c in((22.05,48,(60,64,67,71)),(23.55,50,(62,66,69,74))):n('cel',t,1.5,b,48);n('slow',t,1.5,c[1:],42);arp('harp',t,(c[0],c[1],c[2],c[3],c[2]+12,c[3]),.25,.9,50);n('pno',t,1.4,(c[3]+0,),52)
# G every Sunday: four rising bells over a swell
for i,(b,c) in enumerate(((43,(59,62,67)),(47,(62,67,71)),(48,(64,67,72)),(50,(62,66,72)))):
    t=25.05+i*.8375;n('cel',t,.85,b,56+9*i);n('slow',t,.9,c,46+12*i);n('vln',t,.9,[q+(12 if i>1 else 0) for q in c],36+16*i)
    for k in range(4):n('pno',t+k*.209,.4,(c[k%3]+12),50+8*i)
    if i>1:n('horn',t,.85,c[:2],50+10*i);n('timp',t,.5,38 if i==3 else 36,60+10*i)
for k in range(4):n('glk',26.55+k*.4625,.9,(83,86,90,91)[k],84);n('cele',26.55+k*.4625,.9,(71,74,78,79)[k],80)
for k in range(8):n('timp',27.6+k*.1,.1,38,50+7*k)
# H in bloom
FN=[(43,(62,67,71,74)),(48,(64,67,72,76))]
for i,(b,c) in enumerate(FN):
    t=28.4+i*.86;n('bass',t,.85,b,100);n('cel',t,.85,(b,b+12),96);n('vln',t,.9,c,100);n('slow',t,.86,[q+12 for q in c],92);n('horn',t,.86,(c[0],c[2]),88);n('cho',t,.86,c,84);n('timp',t,.7,43 if i==0 else 48,100);arp('harp',t,c+tuple(q+12 for q in c[:2]),.143,.8,76)
for t,p,d in((28.4,86,.43),(28.83,91,.43),(29.26,90,.2),(29.47,91,.2),(29.69,88,.40)):n('vln',t,d,(p-12,p),100);n('flt',t,d,p,84)
# I the white one: tiptoe again
for k in range(11):n('piz',30.15+k*.25,.22,(43,50,43,50,42,50,40,47,45,50,50)[k],82)
for t,p,d in((30.15,74,.2),(30.4,79,.2),(30.65,78,.2),(30.9,79,.4),(31.4,76,.2),(31.65,74,.4),(32.15,69,.2),(32.4,72,.2)):n('cla',t,d,p,72)
n('fag',32.65,.18,50,92);n('fag',32.86,.24,43,98);n('piz',32.86,.3,(43,55,59),96)
# J home
for t,d,b,c,v in((33.12,.9,48,(60,64,67,72),84),(34.02,.9,50,(60,62,66,69),86),(34.92,1.55,43,(59,62,67,71),92)):n('bass',t,d,b if b<50 else 38,v);n('cel',t,d,(b,b+12 if b<50 else b),v);n('vln',t,d+.05,c,v);n('slow',t,d,[q+12 for q in c],v-8);n('horn',t,d,c[:2],v-22);arp('harp',t,(b,c[0],c[1],c[2],c[3],c[3]+12),.15,.9,66)
for t,p in((33.12,76),(33.57,79),(34.02,78),(34.47,81),(34.92,79)):n('pno',t,1.2,(p,p+12),76)
n('glk',34.92,1.6,91,64);n('cho',34.92,1.5,(59,62,67),50)
'''
t=tail
t="G=dict(piz=1.05,cla=1.5,fag=1.35,glk=.42,flt=.55,obo=.5,pno=1.0"+t
R=[("e_=int(18.95*sr)","e_=int(15.0*sr)"),
("[0,6.7,9,16.9,16.91,26.8,26.85,31.5,32,35],[.85,.85,.85,1.35,.95,.95,1.45,1.5,1.15,1.15]","[0,4.5,8.5,12.6,12.68,25,28.3,28.4,30.0,30.2,33,33.2,36.6],[.92,1.0,.95,1.4,1.0,1.0,1.35,1.0,.95,.95,.95,.92,1.0]")]
for a,b in R:
    assert a in t,a;t=t.replace(a,b)
a=t.index("for k in range(7):tick");b=t.index("def pop(");c=t.index("def buzz(");d=t.index("fx+=.10*verb");e=t.index("vo=np.zeros");f_=t.index("    x,s=sf.read")
defs_click='''def click(t,g=.7):
    m=int(.09*sr);q=np.arange(m)/sr;add(bp(rng.normal(size=m),900,6500)*np.exp(-q*140)+np.sin(2*np.pi*310*q)*np.exp(-q*70)*.7,t,g)
def dong(t,f,g=.42):
    m=int(1.6*sr);q=np.arange(m)/sr;add(sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*dc) for k,a,dc in((1,1,3.2),(2.76,.45,5.5),(5.4,.2,9),(.5,.25,3))),t,g*.5)
def water(t0,t1,g):   # a thin stream into wet compost: soft hiss + random little plinks
    m=int((t1-t0)*sr);q=np.arange(m)/sr;ev=np.minimum(1,np.minimum(q/.12,(t1-t0-q)/.18));add(bp(rng.normal(size=m),700,3800)*ev*(.8+.2*np.sin(q*23)),t0,g*.35,.15)
    for _ in range(int((t1-t0)*26)):
        u=rng.uniform(t0+.03,t1-.12);k=int(.07*sr);w=np.arange(k)/sr;f=rng.uniform(420,1500);add(np.sin(2*np.pi*(f*w+f*4*w*w))*np.exp(-w*70),u,g*rng.uniform(.25,.8),rng.uniform(-.2,.4))
def thud(t,g):
    m=int(.4*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(70*q+2.2*(1-np.exp(-q*30))))*np.exp(-q*16)+.35*bp(rng.normal(size=m),300,2500)*np.exp(-q*60),t,g)
'''
ev='''water(0,4.45,.30)
for k in range(5):
    m=int(.07*sr);w=np.arange(m)/sr;add(np.sin(2*np.pi*(820*w+5200*w*w))*np.exp(-w*60),3.3+k*.24,.16)
t=8.6;d=.5
while t<12.6:tick(t,.10+.14*(t-8.6)/4);t+=d;d=max(.07,d*.93)
m=int(3.4*sr);q=np.linspace(0,1,m);ph=np.cumsum(90*2**(q*3.0))/sr;add((np.sin(2*np.pi*ph)*.22+bp(rng.normal(size=m),900,5000)*.45)*q**3,9.27,.20)
m=int(2.2*sr);q=np.arange(m)/sr;add(np.sin(2*np.pi*(38*q+16*(1-np.exp(-q*9))/9*3))*np.exp(-q*5.5),STOP,.45)
dong(15.05,659,.50);dong(15.36,523,.46)
thud(15.95,.55);thud(16.10,.18);thud(19.28,.30)
pop(22.15,740);pop(23.60,880);pop(23.70,1175)
buzz(25.06,.42)
for k in range(4):water(26.70+k*.4625,26.97+k*.4625,.26)
water(33.70,36.5,.17)
wind=bp(rng.normal(size=N),180,700)*(.6+.4*np.sin(np.arange(N)/sr*1.1));env=np.interp(np.arange(N)/sr,[0,8.5,12.6,12.75,15.5,15.7,36.6],[.012,.012,.03,.085,.085,.012,.012]);fx+=(wind*env)[:,None]
'''
t=t[:a]+defs_click+t[b:c]+t[c:c+0]+t[c:].split("for q in(23.62")[0]+ev+t[d:e]+'''vo=np.zeros((N,2));VT={}
import json
PJ=json.load(open('parts.json'));O=.15
for k,(t,_) in PJ.items():
    t+=O
'''+t[f_:]
t=t.replace("({'10':.20,'11':.17}.get(k,.13))","({'1':.155,'3':.135,'6':.19,'7':.165}.get(k,.145))").replace("duck=1-.62*","duck=1-.80*").replace("mu*.60*duck","mu*.52*duck").replace("fx*(1-.25*","fx*(1-.55*").replace("np.ones(3600)/3600","np.ones(9600)/9600").replace("e/.05,0,1)","e/.035,0,1)")
i=t.index("print({k:r(*k)");t=t[:i]+"print({k:r(*k) for k in((0,3),(4.6,8.3),(11,12.6),(12.8,13.5),(15,15.6),(16,17.5),(21,22),(22.2,24.9),(26,28.4),(28.4,30),(30.2,32.8),(33.2,36))})\n"
open('score.py','w').write(head+mus+t)
s=open('score.py').read()
s+='''
M_=mu*.52*duck[:,None]+fx*(1-.55*np.clip(e/.035,0,1))[:,None]
for k,(a,b) in VT.items():
    q=slice(int(a*sr),int(b*sr));l=lambda x:10*np.log10((x[q]**2).mean()+1e-9);bl=lambda x:10*np.log10((sosfilt(butter(4,[300,4000],'band',fs=sr,output='sos'),x[q],axis=0)**2).mean()+1e-9);print('voice over bed',k,round(l(vo)-l(M_),1),'dB; speech band',round(bl(vo)-bl(M_),1))
'''
open('score.py','w').write(s)
