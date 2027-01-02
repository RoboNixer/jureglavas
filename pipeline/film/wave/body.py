exec(open("keys.py").read())
# ================================================================== GRAN AND THE 18:10 (metres, lawn z=0; rails along x at y=0, garden at y>3.6; the carriage T moves along x) | P phones (x=60)
#HELP
#FUR
#KNIT
#LIGHT
#MITT
#LEAVESB
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
skin=mat('skin','#dda07c',.5,sss=.0);CRM=mat('crm','#fbf3e0',.45,coat=.2);prl=mat('pearl','#fff7ea',.18,coat=1)
#ARM
#HEAD
import view as VV
VV.K.update(win=('#1a2a78','#5a62b8','#c79ac8','#9aa0d8','#2a3270','#7a86c8','#b09ad0',.8,.35),mar=('#5a8ae0','#ffc9a8','#ffe0a0','#f0d8c8','#5f8a4a','#b0c0c8','#ffd0b0',1.1,0),jun=('#2489e8','#8ccdfb','#eaf6ff','#d8ecf0','#4f9a40','#a8d0c0','#ffffff',1.1,0),oct=('#4a3aa8','#e07aa8','#ffb06a','#eab0a0','#5a3a30','#c8886a','#ff8a5a',1.0,0),dusk=('#2a2a86','#9a5ab4','#ff9a7a','#c88ab8','#2a2456','#7a60a8','#ff8a9a',1.0,.25))
CA=setcol('A');A=empty('A');PI_=pi
WH=mat('wh','#fff8ea',.4,coat=.3);IRN=mat('iron','#1b1d22',.4,coat=.4);TEAL=mat('teal','#0aa3a0',.85,sheen=.4,bump=.25,scale=380);YEL=mat('yel','#ffc21a',.3,coat=.6);PEG=mat('peg','#e8b45a',.6)
WGL=mat('wgl','#20344e',.08,coat=1);WGW=mat('wgw','#ffc56a',.3,emit=2.4)
# ------------------------------------------------------------------ cloths that wave
class Cloth:
    def __init__(s,png,w,h,par,nu=34,nv=18,em=.10,name=None):
        s.w,s.h,s.nu,s.nv=w,h,nu,nv;n=name or png;m=img('cl_'+n,png+'.png',.9,sheen=.25);N,L=nodes(m);t=next(q for q in N if q.type=='TEX_IMAGE');L.new(t.outputs['Color'],B_(m,'Emission Color'));B_(m,'Emission Strength').default_value=em;s.m=m
        s.o=grid('cl',lambda u,v:(u*w,0,v*h),nu,nv,m,par,None,False);s.P=np.zeros(((nv+1)*(nu+1),3),'f4')
    def put(s,P):s.o.data.vertices.foreach_set('co',P.reshape(-1).astype('f4'));s.o.data.update();s.o.data.update_tag()
    def flag(s,p0,p1,t,w=5.0,ph=0,lag=1.1,rip=.05,side=-1,drop=.25,k=1.0):   # the edge p0 -> p1 is held, the rest trails behind the swing
        u=np.linspace(0,1,s.nu+1)*s.w*k;ds=u[1]-u[0];vel=np.cos(w*t+ph-lag*u);f=np.pi/2+(np.pi/2)*.96*np.tanh(1.9*vel);X=np.cumsum(np.r_[0,np.cos(f[1:])*ds]);Y=side*np.cumsum(np.r_[0,np.sin(f[1:])*ds]);p0=np.array(p0,'f4');p1=np.array(p1,'f4');P=np.zeros((s.nv+1,s.nu+1,3))
        for j in range(s.nv+1):
            v=j/s.nv;q=p0+(p1-p0)*v;r=rip*np.sin(u*7.5/s.w*1.6-w*1.7*t+v*1.6)*(u/s.w);r2=rip*.6*np.sin(u*13/s.w-w*2.3*t+v*3.0)*(u/s.w);P[j,:,0]=q[0]+X-np.sin(f)*(r+r2);P[j,:,1]=q[1]+Y+np.cos(f)*(r+r2);P[j,:,2]=q[2]-drop*(u/s.w)**1.6*s.w*.5+.5*r*np.sin(v*3)-.05*s.w*(u/s.w)*math.sin(w*t+ph)*0
        s.put(P)
    def sheet(s,a,b,t,w=6,amp=.45,ph=0,side=-1,k=1.0,front=None):   # hangs between two hands and billows
        a=np.array(a,'f4');b=np.array(b,'f4');P=np.zeros((s.nv+1,s.nu+1,3));L=np.linalg.norm(b-a);z=0;y=0
        vs=np.linspace(0,1,s.nv+1);dv=s.h*k/s.nv
        for j,v in enumerate(vs):   # v=1 is the held edge
            pass
        ang=[amp*math.sin(w*t+ph-2.4*q) for q in vs];yy=np.cumsum([0]+[math.sin(q)*dv for q in ang[1:]]);zz=-np.cumsum([0]+[math.cos(q)*dv for q in ang[1:]])
        u=np.linspace(0,1,s.nu+1)
        for j in range(s.nv+1):
            d=j/s.nv;wid=1+(s.w*k/L-1)*min(1,d*3);c=(a+b)/2;q=c+(b-a)*(u-.5)[:,None]*wid;sag=.10*np.sin(np.pi*u)*(1-d);P[s.nv-j,:,0]=q[:,0];P[s.nv-j,:,1]=q[:,1]+side*(yy[j]+.05*d*np.sin(u*17+w*.7*t)+.03*d*np.sin(u*31-t*3));P[s.nv-j,:,2]=q[:,2]+zz[j]-sag
            if front is not None:lim=front-.10*min(1,d*2)-.02*np.sin(u*17+w*.7*t);m=P[s.nv-j,:,1]>lim;P[s.nv-j,:,1]=np.where(m,lim,P[s.nv-j,:,1])
        s.put(P)
# ------------------------------------------------------------------ THE TRAIN
T=empty('T',(0,0,0),A);FZ=1.0;PW=1.9;NW=9;PLUM=mat('plum','#7a1c62',.22,coat=.9);CRE=mat('cream_','#fff0cf',.25,coat=.8);ORG=mat('org','#ff8a14',.25,coat=.8);INC=mat('inc','#ffe2b4',.6);FLO=mat('flo','#3a2440',.7)
LEN_=NW*PW;WB,WT=FZ+.84,FZ+2.06;YW=1.36
def shell(par,full=True):
    def P(s,loc,m,bev=.0):return box('tr',s,loc,m,par,bev)
    L=LEN_+.7
    P((L,.07,WB-.55),(0,YW,(WB+.55)/2),PLUM);P((L,.075,.10),(0,YW+.004,WB-.20),ORG);P((L,.07,.50),(0,YW,WT+.25),CRE)
    for i in range(NW+1):x=-LEN_/2+i*PW;w=.30 if 0<i<NW else .65;P((w,.07,WT-WB),(x+(0 if 0<i<NW else (-.175 if i==0 else .175)),YW,(WT+WB)/2),CRE,0)
    for i in range(NW):   # rubber frames
        x=-LEN_/2+(i+.5)*PW
        for z in(WB,WT):P((1.64,.085,.035),(x,YW,z),IRN)
        for s in(-1,1):P((.035,.085,WT-WB),(x+s*.80,YW,(WT+WB)/2),IRN)
    P((L,2.74,.05),(0,0,FZ-.025),FLO);P((L,.07,2.4),(0,-YW,FZ+1.05),INC);P((L,2.74,.06),(0,0,FZ+2.42),INC)
    o=grid('rf',lambda u,v:(-L/2+L*v,1.41*math.cos(pi*u),FZ+2.44+.30*math.sin(pi*u)),14,1,mat('roof','#4a3a5a',.5),par,None,False)
    for s in(-1,1):P((.10,2.74,2.7),(s*(L/2),0,FZ+1.1),PLUM)
    for bx in(-LEN_/2+2.2,LEN_/2-2.2):
        P((2.6,1.8,.30),(bx,0,.62),IRN,.03)
        for dx in(-.85,.85):
            for y in(-.72,.72):o=lathe('wl',spl([(0,.07),(.10,.07),(.12,.05),(.36,.05),(.40,.06),(.40,-.05)],3),mat('whl','#5a5660',.35,metal=.7),(bx+dx,y,.62),par,40);o.rotation_euler=(-pi/2,0,0) if y>0 else (pi/2,0,0)
    P((L-7,1.9,.34),(0,0,.66),mat('und','#2a2430',.8))
shell(T)
LAMP=emi('lamp','#fff0cc',5.0);box('lp',(LEN_,.20,.03),(0,-.35,FZ+2.36),LAMP,T,0);box('lp',(LEN_,.20,.03),(0,.62,FZ+2.36),LAMP,T,0)
TLS=[]
for i in range(4):
    l=bpy.data.lights.new('tl','AREA');l.shape='RECTANGLE';l.size=3.4;l.size_y=.5;l.energy=60;l.color=lin('#ffd9a0')[:3];o=bpy.data.objects.new('tl',l);link(o,T);o.location=(-LEN_/2+(i+.5)*LEN_/4,-.1,FZ+2.30);o.visible_camera=False;TLS.append(o)
# inside: ledge, panel, notice, stools, poles, rack
LEDGE=wood_('ledg','#d98a3a',1.6,.35,.5);box('ledge',(LEN_,.36,.035),(0,YW-.20,WB-.035),LEDGE,T,.008);INP=mat('inp','#8a2a70',.5);box('ip',(LEN_,.02,WB-FZ-.06),(0,YW-.05,(WB+FZ)/2-.03),INP,T,0);box('ip2',(LEN_,.02,2.42-(WT-FZ)),(0,YW-.05,(WT+FZ+2.42)/2),INC,T,0)
for i in range(1,NW):box('ip3',(.30,.02,WT-WB),(-LEN_/2+i*PW,YW-.05,(WT+WB)/2),INC,T,0)
for i in range(0,NW):x=-LEN_/2+(i+.5)*PW;q=quad('nt',1.0,.14,img('mnt','notice.png',.5),T);q.location=(x,YW-.065,WT+.10)
MOQ=boxm('moq','moq.png',None,.34,.34,.95)
def stool(x):lathe('st',spl([(0,.60),(.15,.60),(.185,.585),(.19,.54),(.17,.52),(0,.52)],4),MOQ,(x,.62,FZ),T,40);tube('sl',[(x,.62,FZ),(x,.62,FZ+.25),(x,.62,FZ+.53)],.028,chrome,T);lathe('sb',[(0,.02),(.16,.015),(.17,0)],chrome,(x,.62,FZ),T,32)
POL=mat('pol','#ffc21a',.25,coat=.8)
for x in(-6.65,-2.85,2.85,6.65):tube('po',[(x,.10,FZ),(x,.10,FZ+1.2),(x,.10,FZ+2.4)],.021,POL,T)
tube('rail',[(-LEN_/2,.10,FZ+2.05),(0,.10,FZ+2.05),(LEN_/2,.10,FZ+2.05)],.018,POL,T)
# ---- passengers, always from behind (from outside: dark shapes against the light)
def torso(par,m,k=1.0):
    return loftb('mt',[(-.06,.165,.125,0),(.04,.185,.140,0),(.20,.195,.145,-.01),(.34,.200,.128,0),(.43,.170,.108,.01),(.49,.100,.082,.01),(.53,.066,.062,.01)],m,par,.84,.03)
class Pax:
    def __init__(s,x,c,hair,style,k=1.0,hat=None,knit=False,seed=1):
        s.x=x;s.k=k;s.P=empty('px',(x,.62,FZ+.60),T);s.P.scale=(k,)*3;m=mat('px'+c,c,.9,sheen=.5,bump=.25,scale=380);s.T=empty('ptt',(0,0,0),s.P);torso(s.T,m);stool(x);s.m=m
        if style in('bun','tail'):s.H,_=head(s.P,(0,.03,.70),*hair,style,seed)
        else:
            s.H=head_(s.P,(0,.03,.70),hair,'dad' if style!='curls' else 'curls')
        s.H.rotation_mode='ZXY';s.A=[Arm(s.P,m,.052,mitt(s.P,skin,m)) for _ in(0,1)];s.hat=hat
        box('hip',(.28,.22,.12),(0,.0,.02),mat('tr_','#2b2f55',.9),s.P,.06)
        s.L=[]
        if hat:hat(s.H)
    def pose(s,t,wave=0,ph=0,nod=0,yaw=0,dz=0,w=7.0,lean=0,cl=None,both=False,rest=None):
        s.P.location=(s.x,.62,FZ+.60+dz+(.018*abs(math.sin(w*t/2+ph)) if wave>.5 else 0));s.H.location=(0,.03-.70*math.sin(lean),.70*math.cos(lean));s.H.rotation_euler=(nod,.06*math.sin(w*t/2+ph)*wave,yaw);s.T.rotation_euler=(lean,0,0);b=.17*math.sin(w*t+ph)
        R=rest or ((-.13,.30,.33),(.13,.30,.33));E0=((-.30,.06,.24),(.30,.06,.24))
        for i,(q,a) in enumerate(zip((-1,1),s.A)):
            sh=V((q*.190,.0,.385));r=V(R[i]);e=V(E0[i]);W_=wave if(i==1 or both) else 0
            h=r.lerp(V((q*.30+b,.10,.98)),W_);e=e.lerp(V((q*.35+.3*b,.03,.60)),W_);a.set(sh,e,h);s.h=h if i==1 else getattr(s,'h',h)
            if i==0:s.h0=h
def capr(H):   # ticket lady's cap
    n=mat('navy','#1b2a66',.8,sheen=.3);lathe('cap',spl([(.088,.030),(.100,.035),(.103,.075),(.125,.110),(.118,.128),(0,.135)],4),n,(0,0,0),H,44);lathe('cb',[(.104,.040),(.107,.045),(.107,.062),(.104,.066)],mat('rdb','#e3202c',.6),(0,0,0),H,44);ball('pk',(.075,.05,.008),(0,.105,.036),blk,H,20)
def bobble(c1,c2):
    def f(H):
        km=knitm('kb'+c1,c=c1);hf=lambda u,v:(lambda a,r:(r*math.cos(a)*.96,r*math.sin(a)*1.10,.02+.118*v))(2*pi*u,.106*(1-max(0,v-.05)**2.2)**.5 if v<.999 else 0);kuv(grid('hf',hf,64,26,km,H),8,2);kuv(grid('hb',lambda u,v:(lambda a,b:((.107+.013*math.cos(b))*math.cos(a)*.96,(.107+.013*math.cos(b))*math.sin(a)*1.10,.030+.030*math.sin(b)))(2*pi*u,2*pi*v),96,14,km,H),9,1);fur('pom',[((0,0,.165),(.022,.022,.022))],1800,.032,(0,0,1),furmat('pm'+c2,c2,'#ffffff',.6),H,4,.95,.002,.3,None,.0009,.0)
    return f
def mohawk(H):fur('moh',[((0,-.015,.06),(.014,.095,.070))],5200,.150,lambda q:(0,q[1]*1.5,1),furmat('moh','#e0107a','#ff5ab8',.5),H,7,.35,.003,.75,60,.0009,.0,lambda P:P[:,2]>.06)
def flowers(H):
    lathe('br',spl([(.145,.040),(.150,.046),(.105,.055),(.100,.120),(.06,.135),(0,.137)],4),mat('straw','#ffd98a',.9,bump=.5,scale=90),(0,-.005,0),H,44)
    for k in range(9):a=k*.7;ball('fl',.026,(.112*math.cos(a),.112*math.sin(a)-.005,.075),mat('fl%d'%(k%3),('#ff3f74','#e0206a','#ff6a9a')[k%3],.6),H,14)
CORA='#ff4a3a'
ME=Pax(0,CORA,('#5a2a14','#b06a34'),'bun',seed=7);P1=Pax(-.66,'#1f3f9a',('#8a5a2a','#d8a04a'),'bun',hat=capr,seed=3);P2=Pax(.64,'#2fae5a',('#d6d3da','#ffffff'),'dad',1.04);P3=Pax(1.24,'#ffb41f',('#3a1a0c','#7a3a1c'),'tail',.80,bobble('#1467c8','#1467c8'),seed=5);P4=Pax(-1.30,'#15151d',('#2a1a14','#3a2a20'),'dad',1.0,mohawk);P5=Pax(-1.96,'#b06ae0',('#cfc8e6','#ffffff'),'bun',.92,flowers,seed=9);P6=Pax(1.90,'#e06a9a',('#1a1210','#4a3026'),'tail',1.0,seed=11)
PAX=[P5,P4,P1,ME,P2,P3,P6];OTH=[P5,P4,P1,P2,P3,P6]
JEA=mat('jean','#3b62b0',.9,sheen=.3,bump=.3,scale=400);ME.L=[tube('lg',[(q*.09,0,.05),(q*.095,.0,-.25),(q*.095,.01,-.55),(q*.095,0,-.92)],.078,JEA,ME.P,rad=[1.1,1.0,.9,.85]) for q in(-1,1)]
# on my ledge: a cup with my name, the phone, the crisps
CUP=empty('cup',(.30,YW-.22,WB-.017),T);cm=img('mcup','cup.png',.6);o=grid('cu',lambda u,v:((.031+.010*v)*math.cos(2*pi*u),(.031+.010*v)*math.sin(2*pi*u),.115*v),48,4,cm,CUP,lambda u,v:(u,v),True);lathe('lid',spl([(.043,.112),(.046,.116),(.045,.124),(.038,.126),(.036,.120),(0,.121)],4),mat('lid_','#2a2430',.4,coat=.3),(0,0,0),CUP,40);CUP.scale=(1.25,)*3;CUP.rotation_euler=(0,0,0)
PHT,SCT=phone(['cat','k48'],T)
def crispbag(par):
    e=empty('cb',(0,0,0),par);m=img('mcr','crisps.png',.28);B_(m,'Coat Weight').default_value=.5
    for s in(-1,1):
        def f(u,v):x=(u-.5)*.17;z=(v-.5)*.235;b=max(0,math.sin(pi*min(1,max(0,u))))**.55*max(0,math.sin(pi*min(1,max(0,v*1.02))))**.5;w=.0035*math.sin(u*34)*(abs(v-.5)*2)**4;return(x*(1-.05*b),-s*(.032*b+w)+.003*nz.noise(V((x*30,z*30,s))),z)
        grid('cg',f,36,44,m,e,(lambda u,v:(u,v)) if s>0 else (lambda u,v:(1-u,v)),False)
    return e
BAG=crispbag(T);CRM_=mat('crisp','#f0b030',.55,bump=.6,scale=120);_r=random.Random(4);CRI=[]
for i in range(18):
    o=grid('ci',lambda u,v:(.026*(u-.5)*2*math.sqrt(1-.5*(2*v-1)**2),.020*(v-.5)*2*math.sqrt(1-.5*(2*u-1)**2),.010*(2*u-1)**2),8,8,CRM_,T,None,False);CRI.append((o,[_r.uniform(-1,1) for _ in range(6)]))
MPH=[mitt(T,skin,ME.m) for _ in(0,1)]   # my hands for the close-ups
MSLV=[tube('msl',[(0,0,0),(0,0,-.1),(0,0,-.2),(0,0,-.4)],.046,ME.m,T,rad=[.9,1,1.1,1.2]) for _ in(0,1)]
def myhand(i,h,d,on=True):   # grip point, direction of the fingers
    h=V(h);d=V(d).normalized();tree(MPH[i],on);MSLV[i].hide_render=not on;MPH[i].location=h;MPH[i].rotation_euler=d.to_track_quat('Z','Y').to_euler();w=h-d*.075;setpts(MSLV[i],[w,w-d*.1,w-d*.22+V((0,0,-.02)),w-d*.4+V((0,-.05,-.12))])
# tea towels and my own duvet
TT=[Cloth('tt%d'%i,.62,.46,T,18,12,.16) for i in range(6)];MYD=Cloth('cloud',1.55,1.02,T,40,24,.20)
# steamed-up glass (a little, only for the outside shots)
GLS=glassm('gls','#ffffff',.55,.02);GL=[quad('gl',1.60,WT-WB,GLS,T) for i in range(NW)]
for i,q in enumerate(GL):q.location=(-LEN_/2+(i+.5)*PW,YW,WB)
# ---- two more carriages with dark passengers that wave too
DRK=mat('drk','#3a1a3c',.9);GLOW=emi('glow','#ffb85a',1.5);SIL=[];EXT=[]
def sil(par,x,c,k,kind,i):
    e=empty('si',(x,.45,FZ+.60),par);e.scale=(k,)*3;m=mat('sc'+c,c,.9);torso(e,m);ball('sh',(.088,.10,.112),(0,0,.70),DRK,e,24);ball('sn',(.04,.04,.10),(0,0,.58),DRK,e,16)
    if kind=='bob':lathe('bh',spl([(.10,.72),(.11,.76),(.07,.83),(0,.85)],3),mat('bh_','#e3202c',.9),(0,0,0),e,24);ball('bb',.04,(0,0,.88),WH,e,14)
    elif kind=='bun':ball('bn',.06,(0,0,.85),DRK,e,16)
    elif kind=='top':lathe('th',[(0,.97),(.085,.97),(.085,.78),(.14,.775),(.14,.765)],DRK,(0,0,0),e,28)
    a=empty('ar',(.19,0,.38),e);tube('aa',[(0,0,0),(.10,-.02,.16),(.07,0,.36),(.05,0,.54)],.048,m,a);ball('ha',(.045,.03,.06),(.05,0,.60),skin,a,16);SIL.append((a,e,i,i*1.7));return e
for s in(-1,1):
    C2=empty('C2',(s*(LEN_+1.3),0,0),T);EXT.append(C2);shell(C2);quad('gw',LEN_,1.5,GLOW,C2).location=(0,-YW+.05,FZ+.7);tube('gw2',[(0,0,0),(.1,0,0),(.2,0,0)],.01,IRN,C2)
    for i in range(NW):
        x=-LEN_/2+(i+.5)*PW;sil(C2,x-.33,('#ff5a8a','#1fb58a','#1467c8','#ffb41f')[i%4],1.0,('bob','bun','top','x')[i%4],i);sil(C2,x+.36,('#8a4ae0','#ff8a14','#e3202c','#2fae5a')[(i+1)%4],(.82,1.05,.95,1.0)[i%4],('x','top','bob','bun')[(i*3+1)%4],i+20)
SLH=[]
for i in(0,1,2,6,7,8):   # the ends of my own carriage
    x=-LEN_/2+(i+.5)*PW;SLH+=[sil(T,x-.33,('#ff8a14','#1467c8')[i%2],1.0,('bob','top')[i%2],i+40),sil(T,x+.34,('#2fae5a','#ff5a8a')[i%2],.95,('bun','x')[i%2],i+50)]
TTX=[Cloth('tt%d'%(i%6),.62,.46,T,10,7,.25,name='tt%dx'%(i%6)) for i in range(0)]
# coupling + tail lamps
for s in(-1,1):box('cp',(1.0,1.6,2.0),(s*(LEN_/2+.65),0,FZ+1.0),mat('bel','#1a141e',.95),T,0)
# ------------------------------------------------------------------ THE LINE AND THE GARDEN
BAL=mat('bal','#8a7f86',.95,bump=1.2,scale=14,c2='#6a6068');grid('blb',lambda u,v:(-45+90*v,-2.5+5*u,.21*min(1,min(u,1-u)*5)+.0),12,2,BAL,A,None,False);SLP=mat('slp','#5a4636',.95,bump=.5,scale=20);RAI=mat('rai','#c8b8b0',.25,metal=1)
[box('sl',(.24,2.4,.10),(-30+.66*i,0,.19),SLP,A,0) for i in range(92)]
for y in(-.72,.72):box('ra',(90,.06,.10),(0,y,.28),RAI,A,0)
GRM=mat('grm','#4f8f34',.95,bump=.6,scale=1.6,c2='#6aa83c');GRD=quad('grd',110,110,GRM,A,True);GRD.location=(0,0,-.004)
def gblades(n,x0,x1,y0,y1,h0,h1,m,seed,wd):
    r=np.random.default_rng(seed);x=r.uniform(x0,x1,n);y=r.uniform(y0,y1,n);h=r.uniform(h0,h1,n);a=r.uniform(0,6.28,n);b=h*r.uniform(.2,.85,n);X=np.zeros((n,4,3))
    for k in range(4):u=k/3;X[:,k]=np.stack([x+np.cos(a)*b*u*u,y+np.sin(a)*b*u*u,h*u*(1-.25*u*b/h)],1)
    return strandsob(X,wd*np.array([1,.95,.7,.15]),m,A)
GRS=[gblades(70000,-7,8,3.8,12,.05,.11,furmat('gb1','#2f6a22','#8fca4a',.75),1,.0036)]
PK=mat('pk','#fffaf0',.55,coat=.1);FEN=empty('fen',(0,0,0),A)
_v=[];_f=[]
def pbox(cx,cy,cz,sx,sy,sz,tip=0):
    o=len(_v);[_v.append((cx+a*sx/2,cy+b*sy/2,cz+c*sz/2)) for a in(-1,1) for b in(-1,1) for c in(-1,1)];_f.extend([tuple(o+q for q in f) for f in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))])
    if tip:o2=len(_v);_v.extend([(cx,cy-sy/2,cz+sz/2+tip),(cx,cy+sy/2,cz+sz/2+tip)]);_f.extend([(o+1,o+5,o2),(o+3,o2+1,o+7),(o+1,o2,o2+1,o+3),(o+5,o+7,o2+1,o2)])
for i in range(150):pbox(-11+.16*i,3.62,.36,.085,.025,.62,.06)
for z in(.20,.54):pbox(1,3.645,z,24.2,.03,.07)
mesh('fence',_v,_f,PK,FEN,False)
HGC=('#3f9a3c','#2f8234','#57b04a','#276e2c')
def hedge(x0,x1,y0,y1,h,n,seed):box('hi',(x1-x0-.10,y1-y0-.10,h-.06),((x0+x1)/2,(y0+y1)/2,h/2-.03),mat('hgi','#2a7a2c',1),A,.05);R=np.random.default_rng(seed);E=[((R.uniform(x0+.08,x1-.08),R.uniform(y0+.08,y1-.08),h-.10-(R.uniform(0,h-.25) if k_%2 else 0)),(.22,.22,.15)) for k_ in range(1000)];leaves('hedge',E,n,.05,HGC,A,seed)
hedge(-12,12,12.6,13.3,1.7,42000,3);hedge(-7.2,-6.7,3.8,12.6,1.3,14000,2);hedge(7.4,7.9,3.8,12.6,1.3,14000,4);hedge(-26,26,-5.4,-4.6,1.5,46000,5)
[ball('bsi',(.44*s,.38*s,.36*s),(x,y,.35*s+z),mat('hgi','#2a7a2c',1),A,24) for x,y,s,z in((-9,16,4,1.6),(9.5,17,4.6,2.2),(5,19,3.6,1.5),(-14,15,3.5,1),(15,16,4,1.4),(-7,-8,3.4,1.6),(5,-9,4,2),(14,-8,3.4,1.4),(-15,-9,4,1.6),(-1.5,-10,3,1))]
BSH=leaves('bsh',[((x,y,.35*s+z),(.5*s,.45*s,.42*s)) for x,y,s,z in((-9,16,4,1.6),(9.5,17,4.6,2.2),(5,19,3.6,1.5),(-14,15,3.5,1),(15,16,4,1.4),(-7,-8,3.4,1.6),(5,-9,4,2),(14,-8,3.4,1.4),(-15,-9,4,1.6),(-1.5,-10,3,1))],60000,.10,HGC,A,9)
# --- the house: marigold, white windows, blue door
HX=-3.9;HS=empty('hs_',(HX,0,0),A);PLAS=boxm('plas','plas.png',None,1.5,1.5,.95);box('h',(4.4,3.2,3.0),(0,15.2,1.5),PLAS,HS,0);mesh('gab',[(s*2.2,y,z) for s in(-1,1) for y,z in((13.6,2.98),(16.8,2.98),(15.2,4.5))],[(0,1,2),(3,5,4)],PLAS,HS,False);RFM=mat('rfm','#8a3a5a',.8,bump=.5,scale=10)
for s in(-1,1):box('rf',(4.8,2.35,.10),(0,15.2+s*.92,3.70),RFM,HS,.01,(-s*.757,0,0))
box('chm',(.5,.5,1.1),(1.4,15.2,4.6),mat('chb','#c45a3a',.9),HS,.01);box('dr',(.86,.07,1.98),(.1,13.57,.99),mat('drb','#1467c8',.25,coat=.7),HS,.01);ball('kn',.03,(.42,13.5,1.0),brass,HS,16);WIN=[]
for x,z in((-1.35,1.5),(1.45,1.5),(0.1,3.05)) [:2]:
    box('wf',(1.06,.06,1.16),(x,13.58,z),WH,HS,.006)
    for dx in(-.245,.245):
        for dz in(-.27,.27):WIN.append(box('wg',(.43,.03,.48),(x+dx,13.55,z+dz),WGL,HS,0))
# --- the shed, its sign, its lights
SDX,SDY,SDZ=2.1,7.6,1.72;SHD=wood_('shd','#4fa39a',1.1,.6,.1,pi/2,.6);SHED=empty('shed',(SDX,SDY,0),A);[box('sb',(.20,.05,SDZ),(-1.0+.21*i,-.80+.008*(i%2),SDZ/2),SHD,SHED,.006) for i in range(10)];[box('sbk',(.20,.05,SDZ),(-1.0+.21*i,.78+.008*(i%2),SDZ/2),SHD,SHED,.006) for i in range(10)];[box('sb_',(.05,.20,SDZ),(s*1.05,-.70+.21*i,SDZ/2),SHD,SHED,.006) for i in range(8) for s in(-1,1)];box('sin',(2.0,1.5,SDZ-.05),(0,0,SDZ/2),mat('shd2','#2a5a58',.8),SHED,0);box('srf',(2.5,2.0,.08),(0,0,SDZ+.04),mat('srfm','#6a4a62',.9,bump=.4,scale=30),SHED,.01)
SGN=empty('sgn',(0,-1.03,SDZ-.30),SHED);box('sgb',(1.90,.03,.63),(0,.02,0),WH,SGN,.01);q=quad('sgq',1.88,.607,img('msgn','sign.png',.8),SGN);q.location=(0,0,-.3035)
BULB=[];_c=('#ffd23a','#ff4f6a','#3ad0ff','#7ae05a','#ff9a2a');LTS=empty('lts',(0,0,0),SHED)
def string(p0,p1,sag,n,par=None,r=.030):
    P=[V(p0).lerp(V(p1),i/(n*2))-V((0,0,sag*4*(i/(n*2))*(1-i/(n*2)))) for i in range(n*2+1)];tube('sw',[tuple(p) for p in P],.006,mat('swr','#1c4a2a',.8),par or LTS)
    for i in range(1,2*n,2):m=mat('blb%d'%(i//2%5),_c[i//2%5],.2,emit=7,coat=.5);m.cycles.emission_sampling='NONE';ball('bl',(r,r,r*1.4),tuple(P[i]-V((0,0,.035))),m,par or LTS,12)
string((-1.28,-1.03,SDZ+.05),(0,-1.03,SDZ+.05),.13,7);string((0,-1.03,SDZ+.05),(1.28,-1.03,SDZ+.05),.13,7)
# ladder against the shed
LAD=empty('lad',(-1.18,-.95,0),SHED);LAD.rotation_euler=(-.16,0,.0);[box('lr',(.04,.06,2.1),(s*.19,0,1.05),PEG,LAD,.006) for s in(-1,1)];[tube('ru',[(-.19,0,z),(0,0,z),(.19,0,z)],.015,PEG,LAD) for z in(.3,.6,.9,1.2,1.5,1.8)]
# washing line with the duvet (October)
WLN=empty('wln',(0,0,0),A);[tube('wp',[(x,8.9,0),(x,8.9,1.1),(x,8.9,2.15)],.03,WH,WLN) for x in(-2.2,1.0)];tube('ln',[(-2.2,8.9,2.10),(-.6,8.9,2.02),(1.0,8.9,2.10)],.005,CRM,WLN)
# garden table with a tea for one (June)
TBL=empty('tbl',(1.35,6.5,0),A);TBW=mat('tbw','#fffaf0',.4,coat=.3);lathe('tt_',spl([(0,.72),(.46,.72),(.48,.705),(.47,.69),(0,.69)],3),TBW,(0,0,0),TBL,48);tube('tl',[(0,0,0),(0,0,.35),(0,0,.70)],.035,TBW,TBL);lathe('tb_',[(0,.05),(.2,.03),(.24,0)],TBW,(0,0,0),TBL,32)
POT=empty('pot',(-.12,0,.72),TBL);PTM=mat('ptm','#1467c8',.12,coat=.9);lathe('tp',spl([(0,0),(.055,.0),(.085,.05),(.075,.10),(.045,.125),(0,.14)],5),PTM,(0,0,0),POT,40);ball('tk',.014,(0,0,.152),PTM,POT,14);tube('ts',[(.07,0,.04),(.12,0,.07),(.14,0,.12)],.014,PTM,POT);tube('th',[(-.07,0,.10),(-.125,0,.09),(-.12,0,.04),(-.075,0,.03)],.009,PTM,POT)
CUPS=[]
for dx,dy in((.12,-.10),(.20,.14)):e=empty('tc',(dx,dy,.72),TBL);lathe('c',spl([(0,0),(.02,0),(.040,.03),(.046,.06),(.043,.06),(.036,.03),(0,.01)],4),WH,(0,0,.008),e,32);lathe('s',spl([(0,0),(.05,.004),(.072,.014),(.070,.018),(0,.008)],3),WH,(0,0,0),e,32);CUPS.append(e)
# flowers per season
def border(par,n,x0,x1,y0,y1,h,r,cols,c2,seed,pet=6):
    R=random.Random(seed);gm=mat('gst','#3f8f3a',.8)
    for c in cols:
        vs=[];fs=[]
        for i in range(n//len(cols)):
            x,y,z=R.uniform(x0,x1),R.uniform(y0,y1),h*R.uniform(.8,1.2);a0=R.uniform(0,6);tx,ty=R.gauss(0,.3),-.9+R.gauss(0,.3);nrm=V((tx,ty,.9)).normalized();q=nrm.to_track_quat('Z','Y')
            for k in range(pet):a=a0+2*pi*k/pet;o=len(vs);P=[(0,0,0),(r*.6*math.cos(a-.45),r*.6*math.sin(a-.45),.01),(r*math.cos(a),r*math.sin(a),.02),(r*.6*math.cos(a+.45),r*.6*math.sin(a+.45),.01)];vs+=[tuple(V((x,y,z))+q@V(p)) for p in P];fs.append((o,o+1,o+2,o+3))
            if c2:ball('fc',r*.32,tuple(V((x,y,z))+q@V((0,0,.012))),mat('fc'+c2,c2,.6),par,8)
            tube('fs',[(x,y,0),(x+R.gauss(0,.02),y,z*.5),(x,y,z)],.006,gm,par,res=3)
        mesh('pt',vs,fs,mat('pt'+c,c,.55),par,False)
MAR=empty('mar',(0,0,0),A);border(MAR,40,-5,6.5,3.9,4.5,.30,.065,('#ffd21f','#ffe45a'),'#ff9a14',1)
JUN=empty('jun',(0,0,0),A);border(JUN,54,-5,6.5,3.9,4.6,.42,.075,('#f0184e','#ff5a9a','#ffffff'),'#ffd23a',2,7)
OCT=empty('oct',(0,0,0),A);PKM=mat('pkm','#ff7a14',.45,coat=.3);_r=random.Random(8)
for i in range(7):
    x,y,s=(-3.2+1.25*i,4.25+.2*(i%2),.13+.05*(i%3));f=lambda d,s=s:(lambda a:(d[0]*s*1.2*(1+.09*abs(math.sin(4*a))),d[1]*s*1.2*(1+.09*abs(math.sin(4*a))),d[2]*s*(1-.25*math.exp(-((d[0]**2+d[1]**2)/.05)))))(math.atan2(d[1],d[0]));ball('pu',1,(x,y,s*.9),PKM,OCT,40,f);tube('pst',[(x,y,s*1.5),(x+.02,y,s*1.9),(x+.05,y,s*2.1)],.014,mat('pss','#5a7a2a',.8),OCT)
leaves('lfl',[((x,y,.03),(.9,.8,.02)) for x in range(-6,8,2) for y in(5,7,9,11)],2600,.075,('#ff8a1f','#e0501a','#ffc23a'),OCT,8)
# snow
SNO=mat('snow','#f6faff',.8,sss=.0,bump=.3,scale=30);SNW=empty('snw',(0,0,0),A);grid('gsn',lambda u,v:(-14+28*u,3.5+10*v,.03+.06*(1+nz.noise(V((u*22,v*9,2))))),170,60,SNO,SNW,None,False);GS2=quad('gs2',110,110,SNO,SNW,True);GS2.location=(0,0,.006)
cush('ss',2.56,2.06,.16,(SDX,SDY,SDZ+.12),m=SNO,p=SNW,puff=.03);cush('hs',24.2,.8,.18,(0,12.95,1.74),m=SNO,p=SNW,puff=.04);[cush('hs2',.62,8.9,.16,(x,8.2,1.34),m=SNO,p=SNW,puff=.03) for x in(-6.95,7.65)];cush('hsn',52.2,.9,.2,(0,-5.0,1.53),m=SNO,p=SNW,puff=.04)
for s in(-1,1):o=box('rsn',(4.9,2.3,.12),(HX,15.2+s*.90,3.80),SNO,SNW,.05,(-s*.757,0,0))
_v=[];_f=[]
for i in range(150):pbox(-11+.16*i,3.62,.745,.10,.05,.05)
mesh('fsn',_v,_f,SNO,SNW,False)
# ------------------------------------------------------------------ GRAN: teal coat, white curls, round red glasses, yellow wellies
GR=empty('gran',(0,6.3,0),A);GT=empty('grt',(0,0,0),GR)
loftb('coat',[(.40,.275,.215,0),(.55,.262,.205,0),(.78,.225,.180,0),(.98,.205,.165,0),(1.12,.205,.160,0),(1.26,.205,.140,0),(1.36,.165,.112,0),(1.42,.095,.085,0),(1.45,.07,.07,0)],TEAL,GT,.86,.05);FUCH=knitm('fuch',c='#ff2f86');o=grid('scf',lambda u,v:((.088+.040*math.cos(2*pi*v))*math.cos(2*pi*u),(.088+.040*math.cos(2*pi*v))*math.sin(2*pi*u)+.005,1.480+.060*math.sin(2*pi*v)),64,20,FUCH,GT);kuv(o,10,3)
SCE=cush('sce',.10,.035,.42,(.07,-.165,1.24),(.10,.06,0),m=FUCH,p=GT,puff=.004);kuv(SCE,2,7);[ball('bt',(.018,.008,.018),(0,-.212+.02*k,1.10-.16*k+.16),mat('btn','#ffe9b8',.3,coat=.6),GT,14) for k in range(0)]
SKT=loftb('skt',[(.20,.24,.19,0),(.34,.25,.20,0),(.44,.25,.19,0)],mat('sktm','#7a2a8a',.9,sheen=.3),GT,.86,.06)
GH=empty('ghe',(0,.0,1.62),GR);GH.rotation_mode='ZXY'
_gh=head_(GH,(0,0,0),('#d8d2ee','#ffffff'),'curls');_gh.scale=(1.05,)*3;_gh.rotation_euler=(0,0,pi)   # she faces -y = the line
LNS=[]
def specs(hp,c='#e3202c'):   # round red glasses that reflect the sky, or my train (never eyes: no dolls)
    rm=mat('rimg',c,.3,coat=.6);M=[]
    for k in('lens_d','lens_n','lens_c'):m=img('m'+k,k+'.png',.06);B_(m,'Coat Weight').default_value=1;N,L=nodes(m);t=next(q for q in N if q.type=='TEX_IMAGE');L.new(t.outputs['Color'],B_(m,'Emission Color'));B_(m,'Emission Strength').default_value=.45;M.append(m)
    for q in(-1,1):
        x=q*.046;tube('gr',[(x+.036*math.cos(a),.110,.010+.034*math.sin(a)) for a in np.linspace(0,2*pi,20)[:-1]],.0052,rm,hp,cyc=True);tube('gt',[(q*.082,.108,.012),(q*.095,.06,.012),(q*.092,.0,.008)],.0045,rm,hp)
        for m in M:n_=28;me=mesh('gl',[(x,.112,.010)]+[(x+.035*math.cos(a),.108,.010+.033*math.sin(a)) for a in np.linspace(0,2*pi,n_+1)[:-1]],[(0,1+(i+1)%n_,1+i) for i in range(n_)],m,hp);l=me.data.uv_layers.new();[setattr(l.data[p.index],'uv',(.5-(me.data.vertices[p.vertex_index].co.x-x)/.072,.5+(me.data.vertices[p.vertex_index].co.z-.010)/.070)) for p in me.data.loops];LNS.append(me)
        fur('brow',[((x,.094,.064),(.030,.012,.009))],800,.030,(q*.8,.25,.25),furmat('brw','#f0eef6','#ffffff'),hp,11+q,.45,.002,.5,None,.0010,.3)
    tube('gb',[(-.012,.112,.016),(0,.115,.022),(.012,.112,.016)],.0045,rm,hp)
def eyes(k):   # 0 the sky, 1 my train at night, 2 my duvet
    for i,o in enumerate(LNS):o.hide_render=i%3!=int(k)
specs(_gh)
BN=empty('bne',(0,0,0),_gh);bobble('#ff8a14','#ff8a14')(BN);BN.scale=(1.10,)*3;BN.location=(0,0,.012)
GA=[Arm(GR,TEAL,.058,mitt(GR,skin,TEAL)) for _ in(0,1)];GSH=[ball('gsh',.066,(q*.178,0,1.305),TEAL,GR,24) for q in(-1,1)];GW=[welly(GR,'#ffc81a',1.02) for _ in(0,1)]
for q,w_ in zip((-1,1),GW):w_.location=(q*.095,-.16,0)
def gran(loc,t=0,nod=0,yaw=0,hat=False,hands=None,sway=.0):   # hands in her own space; she faces -y
    GR.location=loc;GR.rotation_euler=(0,sway,0);GH.rotation_euler=(-nod,0,yaw);tree(BN,hat);GT.rotation_euler=(0,0,0)
    hands=hands or ((-.27,-.06,.80),(.27,-.06,.80))
    for q,a,h in zip((-1,1),GA,hands):
        h=V(h);S0=V((q*.185,0,1.30));d=(h-S0);L=d.length;e=S0.lerp(h,.5)+V((q*(.05+.14*max(0,.62-L)),-.05,-.10*max(.2,1-L)));a.set(S0,e,h)
POLE=tube('pole',[(0,0,0),(0,0,1),(0,0,2)],.019,PEG,A);DUV=Cloth('duvet',2.05,1.32,A,46,26,.34);HNK=Cloth('hanky',.25,.25,A,20,14,.20);GNG=Cloth('ging',1.35,1.05,A,34,24,.08)
def duvetpole(loc,t,w=4.2,B=.42,k=1.0,ph=0,side=1):   # both hands on a clothes prop; returns her hands
    a=B*math.sin(w*t+ph);d=V((math.sin(a),-.06,math.cos(a)));g0=V((.13+.13*math.sin(a),-.27,1.26));L=V(loc);P0=L+g0-d*.35;P1=L+g0+d*2.22;setpts(POLE,[P0,P0.lerp(P1,.5),P1]);POLE.hide_render=False;DUV.o.hide_render=False;DUV.flag(L+g0+d*.86,L+g0+d*2.18,t,w,ph,.85,.10,side,.22,k);return(tuple(g0-d*.12),tuple(g0+d*.30))
def hanky(loc,t,w=9.5,k=1.0):
    b=.16*math.sin(w*t);h=V((.30+b,-.10,1.86));L=V(loc);HNK.o.hide_render=False;d=V((b*1.2,0,1)).normalized();HNK.flag(L+h+d*.02,L+h+d*.02+V((-.02,0,.19)),t,w,0,5.5,.045,1,.75,k);return((-.27,-.08,.80),tuple(h))
# --- painted world, in front and behind
BD_M=mat('bdm','#000000',1);N_,L__=nodes(BD_M);BT_=N_.new('ShaderNodeTexImage');BT_.extension='EXTEND';EM_=N_.new('ShaderNodeEmission');L__.new(BT_.outputs[0],EM_.inputs[0]);L__.new(EM_.outputs[0],next(q for q in N_ if q.type=='OUTPUT_MATERIAL').inputs[0]);BDS=[];BW=92;BH=BW*VV.VH/VV.VW
for s in(-1,1):q=quad('bdq',BW,BH,BD_M,A);q.location=(0,s*44,2.0-(1-VV.HZ/VV.VH)*BH);q.rotation_euler=(0,0,0 if s>0 else pi);BDS.append(q);[setattr(q,a_,False) for a_ in('visible_diffuse','visible_glossy','visible_shadow')]
_k=0;_last=None
def world_view(key,**kw):
    global _k,_last
    if key==_last:return
    p=VV.view(**kw);l_=p.mean(2,keepdims=True);p=np.clip(l_+(p-l_)*1.4,0,None)*1.02;node=BT_;o=node.image;_k+=1;im=bpy.data.images.new('v%d'%_k,VV.VW,VV.VH,float_buffer=True);im.pixels.foreach_set(np.concatenate([p[::-1],np.ones((VV.VH,VV.VW,1),'f4')],2).astype('f4').reshape(-1));im.update();node.image=im;_last=key
    if o:bpy.data.images.remove(o)
# ================================================================== P phones
CP=setcol('P');PP=empty('P_',(60,0,0));o=quad('pbl',2,2,wood_('ledgP','#d98a3a',1.6,.35,.5),PP,True)
PH,SCR=phone(KEYS+['l0','l1'],PP);PH.location=(0,0,.004)
BGP=crispbag(PP);BGP.location=(-.140,.150,.020);BGP.rotation_euler=(-pi/2,0,.35);BGP.scale=(.9,)*3;_r=random.Random(5)
for i in range(9):o=grid('ci',lambda u,v:(.026*(u-.5)*2*math.sqrt(1-.5*(2*v-1)**2),.020*(v-.5)*2*math.sqrt(1-.5*(2*u-1)**2),.010*(2*u-1)**2),8,8,CRM_,PP,None,False);o.location=((.055+.03*(i%3),-.075+.055*(i//3)+_r.uniform(-.01,.01),.006) if i%2 else (-.060-.022*(i%3),-.10+.03*i*.6,.006));o.rotation_euler=(_r.uniform(-.2,.2),_r.uniform(-.2,.2),_r.uniform(0,6))
CUPP=empty('cupp',(.100,.105,0),PP)
for o_ in CUP.children:o2=o_.copy();o2.parent=CUPP;CP.objects.link(o2)
CUPP.scale=(1.1,)*3
col=CA
