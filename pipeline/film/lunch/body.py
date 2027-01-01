exec(open("keys.py").read())
# ================================================================== SUNDAY LUNCH (metres, floor z=0, camera looks to +y)
#HELP
#FUR
#KNIT
#LIGHT
#SDF
#MITT
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
skin=mat('skin','#dda07c',.5,sss=.15);TWD=boxm('tweedm','tweed.png',None,.20,.20,.95);CRM=mat('crm','#fbf3e0',.45,coat=.2);IRN=mat('iron','#1b1d22',.4,coat=.4)
RASP=mat('rasp','#e0245e',.22,coat=.8);RASP2=mat('rasp2','#c81c52',.22,coat=.8);SUNY=mat('suny','#ffb81a',.22,coat=.8);SUNY2=mat('suny2','#f0a200',.22,coat=.8);BRS=mat('brs','#d9a441',.22,metal=1)
OVM=mat('ovm','#e8342a',.95,sheen=.5,bump=.5,scale=260);OVC=mat('ovc','#fff3da',.95,sheen=.4);GLV=knitm('glv',c='#3f6a5a')
def mitt(par,m,cm,knit=False):   # origin = the grip, fingers +z, sleeve -z
    e=empty('mitt',(0,0,0),par);a=grid('mf',mf,48,32,m,e);b=grid('tf',tf,24,18,m,e);c_=grid('cf',cf,64,12,cm,e)
    if knit:kuv(a,4,2.2);kuv(b,2,1.2);kuv(c_,6,1)
    return e
class Arm:   # shoulder -> elbow -> wrist, a hand at the end
    def __init__(s,par,m,r,hand):s.o=tube('arm',[(0,0,0),(0,0,-.1),(0,0,-.2),(0,0,-.3),(0,0,-.4)],r,m,par,rad=[1.12,1.10,1.0,.86,.78],res=10);s.h=hand
    def set(s,S_,E_,H_,up=None,roll=0):
        S_,E_,H_=V(S_),V(E_),V(H_);d=(H_-E_).normalized();w=H_-d*.095;setpts(s.o,[S_,S_.lerp(E_,.55),E_,E_.lerp(w,.5),w]);s.h.location=H_;q=d.to_track_quat('Z','Y' if up is None else up);s.h.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
def loftb(n,T_,m,par,sq=.85,fold=0):   # a body from (z, rx, ry, cy)
    T=smoothT(T_,6);K=len(T)-1
    def f(u,v):
        z,rx,ry,cy=T[min(K,int(round(v*K)))];a=2*pi*u;c,s_=math.cos(a),math.sin(a);k=1+fold*(1-v)**2*(.6*math.sin(7*a+1)+.4*math.sin(11*a+2));return(rx*k*math.copysign(abs(c)**sq,c),cy+ry*k*s_,z)
    return grid(n,f,84,K,m,par)
def legs(par,m,h=.86,dx=.095):
    for s in(-1,1):tube('leg',[(s*dx,.0,h),(s*dx,-.01,h*.55),(s*dx,.01,.30),(s*dx,.02,.10)],.082,m,par,rad=[1.15,1.0,.86,.84])
def head_(par,at,hairc,kind):
    p=empty('hp',at,par);ball('sc',(.080,.097,.112),(0,0,0),skin,p);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.054,skin,p)
    for a in(-1,1):o=ball('er',(.012,.022,.034),(a*.083,.008,-.012),skin,p,20);o.rotation_euler=(0,0,a*.35)
    ball('nose',(.014,.022,.020),(0,.100,-.016),skin,p,20)
    m=furmat('hr_'+kind,*hairc,.5)
    if kind=='dad':fur('fringe',[((0,-.004,-.012),(.084,.100,.100))],5200,.040,(0,-.15,-1),m,p,3,.06,.002,.4,None,.0007,.2,lambda P:(P[:,1]<.035)&(P[:,2]<.040)&(P[:,2]>-.078))
    else:fur('curls',[((0,-.012,.030),(.094,.104,.104))],9000,.085,lambda q:(q-np.array((0,-.01,.02)))/np.linalg.norm(q-np.array((0,-.01,.02)))+np.array((.3*math.sin(q[2]*60),.3*math.cos(q[0]*60),0)),m,p,5,.75,.026,.85,420,.0008,.35,lambda P:(P[:,1]<.062+.5*P[:,2])&(P[:,2]>-.055))
    return p
def flatcap(par):
    e=empty('cap',(0,-.002,.016),par);e.rotation_euler=(-.10,0,0)
    def f(u,v):
        a=2*pi*u;c,s=math.cos(a),math.sin(a)
        if v<.35:k=v/.35;r=.092+.030*math.sin(k*pi/2);z=.028+.030*k
        else:k=(v-.35)/.65;r=.122*math.cos(k*pi/2)**.75;z=.058+.050*math.sin(k*pi/2)
        fr=max(0,s);return(r*c*.98,r*s*1.10+.022*fr*(z>.03),z-(.030*fr*(1 if v>.2 else .3)-.012*max(0,-s))*(1-max(0,(v-.35)/.65)**2))
    grid('cp',f,72,40,TWD,e);grid('pk',lambda u,v:((.088+.006*v)*math.sin((u-.5)*2.5),.085+.056*v*math.cos((u-.5)*2.5)**.7+.012*math.cos((u-.5)*3)-.03*(1-math.cos((u-.5)*2.5)),.030-.018*v-.020*abs(u-.5)),30,8,TWD,e);ball('bt',(.011,.011,.006),(0,.004,.109),mat('capb','#5c4326',.95),e,16);return e
# --- the crumble: oval dish, gingham cloth round it
def crumble(par,cloth=True,eaten=0):
    e=empty('crum',(0,0,0),par);dm=mat('dish','#3f8fd0',.15,coat=.9);di=mat('dishi','#fff6e6',.15,coat=.9);gd=mat('crt','#e09a3a',.85,bump=1.0,scale=70,c2='#a8571a')
    o=lathe('ds',spl([(0,0),(.095,0),(.104,.008),(.120,.050),(.126,.056),(.126,.060),(.118,.060)],4),dm,(0,0,0),e,64);o.scale=(1.18,.86,1);o=lathe('di',[(.118,.060),(.110,.046)],di,(0,0,0),e,64);o.scale=(1.18,.86,1)
    o=grid('cr',lambda u,v:((.114*v)*math.cos(2*pi*u)*1.18,(.114*v)*math.sin(2*pi*u)*.86,.060+.012*(1-v*v)+.006*nz.noise(V((v*math.cos(2*pi*u)*9,v*math.sin(2*pi*u)*9,1)))+.004*nz.noise(V((v*math.cos(2*pi*u)*28,v*math.sin(2*pi*u)*28,3)))),120,50,gd,e)
    R=random.Random(4)
    for i in range(70):a,q=R.uniform(0,6.28),.105*math.sqrt(R.random());k=R.uniform(.003,.0085);ball('cb',(k,k*.9,k*.8),(q*math.cos(a)*1.15,q*math.sin(a)*.84,.070-.010*(q/.11)**2),mat('crb%d'%(i%3),('#f0b450','#d98a2e','#b8661e')[i%3],.9),e,10)
    for a in(.4,2.1,3.5,5.2):ball('jam',(.016,.010,.004),(.098*math.cos(a)*1.16,.098*math.sin(a)*.84,.062),mat('jam','#b81e4a',.12,coat=1),e,16)
    if cloth:
        cm=boxm('gtea','ging.png',None,.10,.10,.95);grid('tt',lambda u,v:((.128+.016*math.sin(u*2*pi*9)*v+.010*v)*math.cos(2*pi*u)*1.18,(.128+.016*math.sin(u*2*pi*9)*v+.010*v)*math.sin(2*pi*u)*.88,-.010+.052*(1-v)-.0*v),140,10,cm,e);o=quad('tb',.27,.20,cm,e,True);o.location=(0,0,-.008)
    return e
# ================================================================== A: my OLD front door, from outside (wall y=0)
CA=setcol('A');A=empty('A_');DW,DH=.90,2.06
BRK=boxm('brk','brick.png','brick_h.png',.9,.6,.8,.9,.008);HDR=[]
for s in(-1,1):box('w',(2.4,.22,3.4),(s*(DW/2+.07+1.2),.11,1.7),BRK,A,0)
HDR.append(box('wh',(DW+.14,.22,1.3),(0,.11,DH+.07+.65),BRK,A,0))
for s in(-1,1):box('ar',(.07,.16,DH),(s*(DW/2+.035),.05,DH/2),CRM,A,.006)
HDR.append(box('ar',(DW+.20,.18,.085),(0,.05,DH+.0425+.001),CRM,A,.006))
box('st',(1.5,.95,.10),(0,-.475+.02,-.05),mat('stone','#b9b2a6',.9,bump=.5,scale=40),A,.012)
PAV=mat('pave','#8d8a86',.9,bump=.5,scale=30,c2='#a7a29b');box('pv',(8,6,.04),(0,-3.4,-.12),PAV,A,0)
q=quad('mt',.74,.44,img('matm','mat.png',1.0),A,True);q.location=(0,-.36,.013);box('mb',(.75,.45,.012),(0,-.36,.006),mat('matb','#6a4522',1),A,.003)
def door(par,m,m2,num,x=0,y=.06):   # hinge on the left, opens inwards
    D=empty('D',(x-DW/2+.004,y,0),par);box('dp',(DW-.008,.045,DH-.01),((DW-.008)/2,0,DH/2),m,D,.004)
    for z0,z1 in((.16,.84),(1.06,1.92)):
        for xa,xb in((.11,.41),(.49,.79)):
            for s in(-1,1):box('pn',(xb-xa,.008,z1-z0),((xa+xb)/2,s*.0235,(z0+z1)/2),m2,D,.014)
    for s in(-1,1):o=lathe('kn',spl([(0,.060),(.022,.055),(.029,.040),(.020,.022),(.010,.016),(.010,.0),(.026,-.002),(.026,-.006)]),BRS,(DW-.075,s*.028,.98),D,32);o.rotation_euler=(pi/2*(1 if s<0 else -1),0,0)
    box('lb',(.24,.010,.062),(DW/2,-.030,.95),BRS,D,.008);box('lf',(.19,.006,.032),(DW/2,-.036,.95),mat('brd','#a8782a',.3,metal=1),D,.004)
    q=quad('nu',.26,.216,img('num'+num,f'num{num}.png',.3,True),D);q.location=(DW/2,-.0300,1.36);return D
DA=door(A,RASP,RASP2,'12')
# bell plate to the right of the door
BP=empty('bp',(DW/2+.235,-.012,1.36),A);box('bpl',(.150,.014,.230),(0,0,0),BRS,BP,.010);BTN=[]
for i,(z,k) in enumerate(((.046,'b_sally'),(-.072,'b_dn'))):
    q=quad('bl',.094,.030,img('m'+k,k+'.png',.5,True),BP);q.location=(-.018,-.0078,z-.015);zb=z-.020*(i==0);BTN.append(lathe('bb',spl([(0,.010),(.008,.009),(.0105,.004),(.011,0)]),CRM,(.050,-.0072,zb),BP,28));BTN[-1].rotation_euler=(pi/2,0,0)
    o=lathe('br',spl([(.0115,.0),(.0155,.002),(.0165,0)]),BRS,(.050,-.0072,zb),BP,28);o.rotation_euler=(pi/2,0,0)
GRG=quad('gt',.104,.0300,img('mgreg','b_greg.png',.8,True),BP);GRG.location=(-.016,-.0095,-.010);GRG.rotation_euler=(0,-.07,0)
for s in(-1,1):
    for z in(-.100,.100):o=ball('sw',(.004,.003,.004),(s*.060,-.0075,z),BRS,BP,12)
# lamp, bay tree, hallway behind
pt=empty('bay',(-.82,-.30,0),A);lathe('pt',spl([(0,0),(.13,0),(.17,.24),(.185,.25),(.185,.29),(.165,.29),(.160,.26),(0,.25)],4),mat('potb','#2f6fc0',.2,coat=.8),(0,0,0),pt,48);tube('tk',[(0,0,.25),(.01,0,.6),(0,0,1.0)],.016,mat('tkk','#6a4a2c',.9),pt)
LF=[]
def leavesb(name,c,r,n,s,cols,par,seed=1):
    R=np.random.default_rng(seed);d=R.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];P=np.array(c)+d*r*R.uniform(.75,1.05,n)[:,None];u=np.cross(d,R.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None];w=d+R.normal(size=(n,3))*.5;v=np.cross(w,u);v/=np.linalg.norm(v,axis=1)[:,None];z=s*R.uniform(.7,1.3,n)[:,None];q=np.stack([P-u*z,P+v*z*.45,P+u*z,P-v*z*.45],1);me=bpy.data.meshes.new(name);me.from_pydata(q.reshape(-1,3).tolist(),[],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(n)]);o=link(bpy.data.objects.new(name,me),par)
    for c_ in cols:me.materials.append(mat(name+c_,c_,.45,coat=.2))
    me.polygons.foreach_set('material_index',R.integers(0,len(cols),n));return o
leavesb('bayl',(0,0,1.22),.26,3200,.030,('#2f7a3a','#3f9148','#256a30'),pt,2);ball('bayc',.215,(0,0,1.22),mat('bayd','#1c4f24',.9),pt,24)
HAL=empty('hal',(0,0,0),A);box('hb',(2.6,.05,3),(0,2.3,1.5),boxm('wpo','wp_old.png',None,.5,.5,.9),HAL,0);box('hf',(2.6,2.3,.03),(0,1.2,-.015),boxm('plk','planks.png',None,1.2,1.2,.5),HAL,0)
[box('hs',(.05,2.3,3),(s*1.1,1.2,1.5),boxm('wpo2','wp_old.png',None,.5,.5,.9),HAL,0) for s in(-1,1)];fr=box('hp',(.42,.03,.52),(-.25,2.26,1.55),mat('gfr','#f0b030',.4),HAL,.01);box('hpi',(.34,.02,.44),(-.25,2.245,1.55),mat('ppi','#f4775a',.8),HAL,0)
# --- DAD
def mkdad(par,front=False):
    P=empty('dad',(0,0,0),par);tr=mat('dtr','#4a4f5c',.9,sheen=.3,bump=.3,scale=300);legs(P,tr)
    loftb('coat',[(.62,.235,.170,0),(.80,.225,.160,0),(1.00,.215,.150,0),(1.20,.222,.150,-.005),(1.35,.226,.142,-.010),(1.43,.196,.120,-.012),(1.485,.125,.090,-.010),(1.505,.078,.076,-.008)],TWD,P,.84,.035)
    col_=mat('colr','#5c4326',.95,sheen=.4);lathe('clr',spl([(.082,-.02),(.092,.02),(.080,.050),(.068,.048)]),col_,(0,-.006,1.492),P,48)
    sc=knitm('scf',c='#e8432f');o=grid('sf',lambda u,v:((.078+.026*math.cos(2*pi*v))*math.cos(2*pi*u),(.076+.026*math.cos(2*pi*v))*math.sin(2*pi*u)-.004,1.530+.032*math.sin(2*pi*v)),64,20,sc,P);kuv(o,10,3)
    if front:
        tube('pl',[(0,.168,.64),(0,.158,1.0),(0,.140,1.34),(0,.100,1.46)],.006,mat('dks','#4a3318',.95),P);[ball('bn',(.014,.006,.014),(.03,.166-.02*i*.3,.84+i*.20),mat('bnn','#3a2412',.3,coat=.6),P,20) for i in range(3)]
        for s in(-1,1):box('pk',(.13,.014,.05),(s*.125,.160,.80),TWD,P,.004,(0,s*-.1,s*-.28))
        o=grid('sf2',lambda u,v:((u-.5)*.085+.035,.110+.060*sm(v*2)-.012*math.cos((u-.5)*3),1.52-.36*v),12,24,sc,P);kuv(o,1.5,6)
    HD=head_(P,(0,.012,1.655),('#b9b6bd','#f2f0f4'),'dad');flatcap(HD)
    return P,HD,[Arm(P,TWD,.062,mitt(P,GLV,GLV,True)) for _ in(0,1)]
DAD,DHD,DAR=mkdad(A);DCR=crumble(DAD)
# --- GREG, in an apron
def mkgreg(par,ap='ap1',mits=True):
    P=empty('greg',(0,0,0),par);legs(P,mat('jean','#3b62b0',.9,sheen=.3,bump=.3,scale=400));jm=knitm('gjm',c='#2aa79a') if 'gjm' not in bpy.data.materials else bpy.data.materials['gjm']
    o=loftb('jmp',[(.84,.185,.130,0),(1.00,.182,.128,0),(1.22,.205,.130,0),(1.40,.220,.125,0),(1.48,.185,.108,0),(1.535,.110,.085,0),(1.555,.070,.070,0)],jm,P,.84,.02);kuv(o,14,11)
    am=img('m'+ap,ap+'.png',.95);zz=lambda v:1.36-.78*v
    def af(u,v):
        w=.125+.125*sm((v-.10)/.22);x=(u-.5)*2*w;z=zz(v);rx=.228;y=-.137*(1-min(.97,abs(x)/rx)**2.3)**.45-.012-.01*math.sin(u*9)*max(0,v-.6);return(x,y,z)
    grid('apr',af,40,40,am,P,lambda u,v:(u,1-v))
    for s in(-1,1):tube('strp',[(s*.115,-.118,1.35),(s*.10,-.10,1.47),(s*.075,0,1.57)],.008,mat('strp','#d8294a',.9),P)
    HD=head_(P,(0,-.012,1.725),('#8a3a14','#e07a34'),'greg');HD.rotation_euler=(0,0,pi)
    return P,HD,[Arm(P,jm,.056,mitt(P,OVM if mits else skin,OVC if mits else jm)) for _ in(0,1)]
GRE,GHD,GAR=mkgreg(A)
def dadpose(x,y,rz=0,fw=.36,cz=1.12,wob=0,nod=0,lean=0):   # holds the crumble in front of him with both hands
    DAD.location=(x,y,0);DAD.rotation_euler=(lean,0,rz);DCR.location=(0,fw,cz+wob);DHD.rotation_euler=(nod,0,0)
    for s,a in zip((-1,1),DAR):a.set((s*.205,.0,1.40),(s*.275,.06,1.13),(s*.155,fw+.005,cz+.012+wob),None,0)
def gregpose(x,y,rz,L,R,nod=0):
    GRE.location=(x,y,0);GRE.rotation_euler=(0,0,rz);GHD.rotation_euler=(nod,0,pi)
    for a,s,(E_,H_) in zip(GAR,(-1,1),(L,R)):a.set((s*.195,0,1.44),E_,H_)
# ================================================================== H: the hall floors, feet and slippers (x=20)
CH=setcol('H');H_=empty('H_',(20,0,0));PLK=bpy.data.materials['plk']
HF=box('hf',(6,7,.03),(0,-2.0,-.015),PLK,H_,0);WO=empty('wo',(0,0,0),H_);WN=empty('wn',(0,0,0),H_)
box('ow',(5,.05,2.6),(0,.50,1.3),bpy.data.materials['wpo'],WO,0);box('os',(5,.03,.16),(0,.465,.08),CRM,WO,.006)
WPN=boxm('wpn','wp_new.png',None,.4,.4,.9)
def feetmat(par,x,y,t_='mat.png'):box('mb',(.80,.46,.012),(x,y,.006),bpy.data.materials['matb'],par,.003);q=quad('mt',.79,.45,bpy.data.materials['matm'],par,True);q.location=(x,y,.013)
feetmat(WO,0,-.10)
def shoe2(fn,par):
    P=empty('pair',(0,0,0),par);R=[]
    for s in(-1,1):o=fn(P,s);R.append(o)
    return P,R
#TRAINER
dn=mat('jean2','#3b62b0',.9,sheen=.3,bump=.3,scale=400);crm=CRM
SLP,SL=shoe2(lambda p,s:slip2(p,s),WO);TRN,TR=shoe2(lambda p,s:trainer(p,'#ff7a2a'),WO)
for (o,s,dx) in zip(SL,(-1,1),(-.062,.062)):o.location=(dx,0,.012)
for (o,s,dx) in zip(TR,(-1,1),(-.062,.062)):o.location=(dx,.0,.012)
# labels on tape on the skirting board: whose place is whose
for x,k,h in((-.20,'b_greg',.052),):o=quad('lbg',.18,h,img('mlg','b_greg.png',.8,True),WO);o.location=(x,.447,.055)
LDAD=quad('lbd',.18,.096,img('mld','c_dad.png',.8),WO);LDAD.location=(.20,.447,.030)
# ================================================================== N: my NEW front door, from outside, in the snow (x=100)
CN=setcol('N');N_=empty('N_',(100,0,0));SKY=mat('skyw','#8ec9ee',.9,bump=.12,scale=50)
for s in(-1,1):box('w',(2.4,.22,3.4),(s*(DW/2+.07+1.2),.11,1.7),SKY,N_,0);box('ar',(.07,.16,DH),(s*(DW/2+.035),.05,DH/2),CRM,N_,.006)
box('wh',(DW+.14,.22,1.3),(0,.11,DH+.07+.65),SKY,N_,0);box('ar',(DW+.20,.18,.085),(0,.05,DH+.0435),CRM,N_,.006)
DN=door(N_,SUNY,SUNY2,'4');SNO=mat('snow','#f4f8ff',.8,sss=.2,bump=.3,scale=30)
grid('sn',lambda u,v:(-4+8*u,-7+6.9*v,-.02+.03*nz.noise(V((u*14,v*12,2)))+.05*sm((v-.985)/.015)),90,90,SNO,N_)
box('mb',(.80,.46,.02),(0,-.34,.018),bpy.data.materials['matb'],N_,.003);q=quad('mt',.79,.45,bpy.data.materials['matm'],N_,True);q.location=(0,-.34,.030)
leavesb('wr',(0,0,0),.001,10,.01,('#2f7a3a',),N_)
WRE=empty('wre',(.0,-.055,1.66),DN);WRE.location=(DW/2,-.045,1.64);_R=np.random.default_rng(5);_X=[]
for k in range(3200):
    a_=_R.uniform(0,2*pi);b_=_R.uniform(0,2*pi);rr_=.135+.026*math.cos(b_);p=np.array((rr_*math.cos(a_),-.026*abs(math.sin(b_)),rr_*math.sin(a_)));d=np.array((-math.sin(a_)+.9*math.cos(a_)*math.cos(b_),-.7*abs(math.sin(b_)),math.cos(a_)+.9*math.sin(a_)*math.cos(b_)))+_R.normal(size=3)*.35;d/=np.linalg.norm(d);_X.append([p,p+d*.016,p+d*.032])
strandsob(np.array(_X),[.0011,.0010,.0004],mat('ned','#2f7a3a',.5,coat=.2),WRE)
for i in range(9):a_=i*2*pi/9+.2;ball('be',.013,(.135*math.cos(a_),-.032,.135*math.sin(a_)),mat('bee','#e8202e',.15,coat=.8),WRE,20)
for s in(-1,1):o=ball('bw',(.045,.014,.026),(s*.040,-.040,-.135),RASP,WRE,24);o.rotation_euler=(0,s*.4,0);tube('bt',[(0,-.040,-.135),(s*.03,-.042,-.19),(s*.045,-.040,-.24)],.008,RASP,WRE)
ball('bk',.014,(0,-.048,-.135),RASP,WRE,20)
HN2=empty('hal2',(0,0,0),N_);box('hb',(2.6,.05,3),(0,1.9,1.5),WPN,HN2,0);box('hf',(2.6,1.9,.03),(0,1.0,-.015),PLK,HN2,0);[box('hs',(.05,1.9,3),(s*1.0,1.0,1.5),WPN,HN2,0) for s in(-1,1)]
pt2=empty('bay2',(-.86,-.32,0),N_);lathe('pt',spl([(0,0),(.13,0),(.17,.24),(.185,.25),(.185,.29),(.165,.29),(0,.27)],4),RASP,(0,0,0),pt2,48);ball('bs',(.155,.155,.05),(0,0,.27),SNO,pt2,32);tube('tk',[(0,0,.25),(0,0,.5)],.016,mat('tkk','#6a4a2c'),pt2)
for z_,r_ in((.42,.20),(.60,.16),(.78,.115),(.94,.07)):leavesb('fr%d'%(z_*100),(0,0,z_),r_,900,.020,('#2f7a3a','#3f9148','#256a30'),pt2,3)
DA2,DH2,DR2=mkdad(N_);DCR2=crumble(DA2);GR2,GH2,GA2=mkgreg(N_,'ap2',False)
DS2,_s=shoe2(lambda p,s:slip2(p,s),N_);TS2,_t=shoe2(lambda p,s:trainer(p,'#ff7a2a'),N_)
for G_ in(_s,_t):
    for o,dx in zip(G_,(-.085,.085)):o.location=(dx,0,0)
def tul(par,x,y,h,c,sd,lean=(0,0)):   # a tulip for a bunch
    e=empty('tu',(x,y,0),par);e.rotation_euler=(lean[0],lean[1],0);tube('ts',[(0,0,0),(0,0,h*.5),(0,0,h)],.0042,mat('tst','#4d9a3c',.6),e);m=mat('tup'+c,c,.45,sss=.15,sheen=.2)
    for k in range(6):
        a=k*pi/3+(k%2)*.12;rr=.024 if k%2 else .021
        grid('tp',lambda u,v,a=a,rr=rr:(lambda w,R_:(R_*math.cos(a+w),R_*math.sin(a+w),h+.066*v-.004))((u-.5)*1.5*math.sin(pi*(.08+.86*v))**.7,rr*(math.sin(pi*min(1,.18+.62*v))**.8)),7,8,m,e,None,False)
BUN=empty('bun',(0,0,0),GR2);_r=random.Random(3)
for i in range(13):a=i*2.4;k=.022*math.sqrt(i);tul(BUN,k*math.cos(a)*.7,k*math.sin(a)*.7,.30+_r.uniform(-.03,.04),('#ff4e7a','#ffd21f','#fff3e6')[i%3],i,(-k*math.sin(a)*3.0,k*math.cos(a)*3.0))
lathe('pap',spl([(.046,-.01),(.066,.10),(.108,.25),(.113,.255)]),mat('pap','#fff6ea',.9,sheen=.2),(0,0,0),BUN,20)
tube('bow',[(.054*math.cos(a),.054*math.sin(a),.05) for a in np.linspace(0,2*pi,20)[:-1]],.006,mat('bow','#e0245e',.4),BUN,cyc=True)
setcol_=None;col=CH
# feet under my table: three pairs, the cloth hangs into the picture
UT=empty('ut',(0,0,0),H_);GNG=boxm('gng','ging.png',None,.16,.16,.9);grid('hg',lambda u,v:(-1.3+2.6*u,-.62+.030*math.sin(u*50)*v+.012*math.sin(u*23),.74-.27*v),220,10,GNG,UT);box('tt',(2.6,1.2,.03),(0,0.0,.755),GNG,UT,.004)
for x in(-.95,.95):tube('tl',[(x,-.1,.74),(x,-.1,0)],.030,CRM,UT)
box('uw',(5,.05,2.6),(0,1.1,1.3),WPN,UT,0);box('us',(5,.03,.16),(0,1.065,.08),CRM,UT,.006)
dtr=mat('dtr','#4a4f5c');SOK=knitm('sok',c='#ff6fa0');SOK2=knitm('sok2',c='#fff3da')
class Leg:   # a leg that comes down from a chair: knee behind the cloth, foot anywhere
    def __init__(s,par,foot,m,r=.070):s.f=foot;s.o=tube('lg',[(0,0,.6),(0,0,.45),(0,0,.3),(0,0,.14)],r,m,par,rad=[1.1,1.0,.9,.92])
    def set(s,x,y,yaw,kx,lift=0,tip=0,ky=.30,ah=.085):
        s.f.location=(x,y,lift);s.f.rotation_euler=(tip,0,yaw);hl=Matrix.Rotation(yaw,3,'Z')@V((0,.030,0));a=V((x,y,ah+lift))+hl;k=V((kx,y+ky,.56));setpts(s.o,[k,k.lerp(a,.35),k.lerp(a,.7),a])
def sockf(par,s):   # my foot: a fat knitted sock, toe -y
    e=empty('sk',(0,0,0),par);T=smoothT([(0,.0,.0,.012),(.06,.020,.018,.022),(.18,.040,.030,.032),(.40,.044,.034,.036),(.62,.038,.040,.042),(.82,.038,.050,.052),(.95,.034,.046,.054),(1,.0,.0,.054)],6);K=len(T)-1
    o=grid('so',lambda u,v:(lambda q:(q[1]*math.cos(2*pi*u),-.150+.215*q[0],max(.002,q[3]+q[2]*math.sin(2*pi*u))))(T[int(round(v*K))]),40,K,SOK,e);kuv(o,4,4);o=lathe('sc',spl([(.040,.055),(.041,.10),(.043,.15),(.046,.165),(.043,.175)]),SOK2,(0,.026,0),e,40);o.data.uv_layers.new() if not o.data.uv_layers else None;return e
UL={}
for k,fn,m_,n_ in(('dad',lambda p,s:slip2(p,s),dtr,.072),('greg',lambda p,s:trainer(p,'#ff7a2a'),dn,.066),('me',sockf,mat('mjean','#f4efe2',.9,sheen=.4),.056)):UL[k]=[Leg(UT,fn(UT,s),m_,n_) for s in(-1,1)]
# ================================================================== T: the table from straight above (x=40)
CT=setcol('T');T=empty('T_',(40,0,0));TOLD=box('ct',(3,3.4,.012),(0,0,-.006),boxm('dotm','dots.png',None,.20,.20,.95),T,0);TNEW=box('ct2',(3,3.4,.012),(0,0,-.006),GNG,T,0)
PLT=mat('plate','#fffaf0',.15,coat=.9);RIM=mat('rim','#e0245e',.2,coat=.8);SIL=mat('silv','#e6e6ea',.16,metal=1)
def merged(n,items,m,par):   # many small balls in one mesh: (x,y,z,r)
    vs=[];fs=[];R=8;S_=12
    for x,y,z,r in items:
        o=len(vs)
        for i in range(R+1):
            th=pi*i/R
            for j in range(S_):ph=2*pi*j/S_;vs.append((x+r*math.sin(th)*math.cos(ph),y+r*math.sin(th)*math.sin(ph),z+r*math.cos(th)))
        for i in range(R):
            for j in range(S_):a,b=i*S_+j,i*S_+(j+1)%S_;fs.append((o+a,o+a+S_,o+b+S_,o+b))
    return mesh(n,vs,fs,m,par)
def lump(par,loc,r,m,seed,rz=0,f=.16):
    o=ball('lu',1,loc,m,par,28,lambda d:tuple(q*rr_*(1+f*nz.noise(V(d)*1.7+V((seed*7.1,0,0)))+.06*nz.noise(V(d)*5+V((seed,0,0)))) for q,rr_ in zip(d,r)));o.rotation_euler=(0,0,rz);return o
POT=mat('pot','#eeb04a',.42,coat=.25,bump=.5,scale=90,c2='#c8761e');BEEF=mat('beef','#7a3a24',.45,coat=.3,bump=.5,scale=160,c2='#a85a40');GRV=mat('gravy','#4a2110',.08,coat=1);PEA=mat('pea','#6fc03a',.3,coat=.3);CAR=mat('car','#ff7a1a',.35,coat=.2);YRK=mat('yrk','#e8a040',.6,bump=.8,scale=60,c2='#a85c18');SPR=mat('spr','#7fbf4a',.5);CRB=mat('cran','#c01838',.12,coat=.9);TOM=mat('tom','#e8281c',.15,coat=.8);EGW=mat('egw','#fffdf6',.3,coat=.3);EGY=mat('egy','#ffb81a',.5);MSH=mat('mash','#ffeeb8',.7,bump=.7,scale=60);SAL=mat('sal','#ff9a7a',.35,coat=.3,bump=.4,scale=140);CRU=mat('crst','#e6a048',.5,coat=.2,bump=.4,scale=70)
def blobd(par,x,y,r,z,m,seed):return grid('bl',lambda u,v:(x+r*v*(1+.20*math.sin(3*2*pi*u+seed)+.10*math.sin(5*2*pi*u))*math.cos(2*pi*u),y+r*v*(1+.20*math.sin(3*2*pi*u+seed)+.10*math.sin(5*2*pi*u))*math.sin(2*pi*u),z+.003*(1-v**4)),48,8,m,par)
def food(par,kind,sd=1,left=1.0):
    R=random.Random(sd);z=.014
    if kind in('roast','xmas'):
        blobd(par,-.022,-.030,.050,z-.002,GRV,sd)
        for i in range(3):o=lump(par,(-.034+.020*i,-.048+.012*i,z+.006+.005*i),(.036,.024,.007),BEEF,sd+i,.5)
        for i,(x,y) in enumerate(((.040,.036),(.062,-.002),(.022,.062),(.030,.012))):lump(par,(x,y,z+.016),(.021,.017,.016),POT,sd+i,R.uniform(0,3))
        if kind=='roast':
            o=lathe('yk',spl([(0,.006),(.018,.008),(.030,.024),(.038,.032),(.034,.034),(.026,.022),(.014,.012),(0,.012)],3),YRK,(-.040,.046,z),par,36);blobd(par,-.040,.046,.014,z+.012,GRV,2)
            merged('pe',[(.040+R.gauss(0,.014),-.052+R.gauss(0,.011),z+R.uniform(.002,.010),.0055) for _ in range(46)],PEA,par)
            for i in range(4):tube('ca',[(-.080+.012*i,-.006+.006*i,z+.006),(-.066+.012*i,.024+.004*i,z+.006)],.007,CAR,par,rad=[1,.5])
        else:
            for i in range(6):lump(par,(-.060+.021*(i%3)+R.uniform(-.003,.003),.038+.022*(i//3),z+.011),(.0125,.0125,.0125),SPR,i,0,.10)
            merged('cr',[(.044+R.gauss(0,.009),-.050+R.gauss(0,.008),z+R.uniform(.003,.010),.0058) for _ in range(26)],CRB,par)
            for i in range(4):tube('ca',[(-.088+.012*i,-.012+.006*i,z+.006),(-.074+.012*i,.014+.004*i,z+.006)],.007,CAR,par,rad=[1,.5])
    if kind=='spring':
        o=lump(par,(-.020,-.030,z+.010),(.052,.028,.012),SAL,sd,.4);[tube('as',[(.010+.010*i,.0+.004*i,z+.006),(.024+.010*i,.070-.004*i,z+.007)],.0042,mat('asp','#6a9a3a',.5),par,rad=[.9,1.3]) for i in range(5)]
        for i,(x,y) in enumerate(((-.050,.030),(-.026,.052),(-.060,.060))):lump(par,(x,y,z+.012),(.015,.014,.013),mat('npt','#f2dc9a',.5,coat=.2),sd+i,0,.1)
        ball('lms',(.016,.016,.004),(-.016,-.030,z+.023),mat('lms','#ffd81a',.3,coat=.3),par,20)
    if kind=='summer':
        leavesb('lt%d'%sd,(0,0,z+.002),.066,150,.024,('#7fc84a','#a8dc5a','#5fae3a'),par,sd).scale=(1,1,.22)
        for i,(x,y) in enumerate(((.040,.030),(-.046,.030),(.010,-.058),(.056,-.020))):ball('tm',(.014,.014,.012),(x,y,z+.016),TOM,par,20)
        for i,(x,y) in enumerate(((-.016,.010),(.022,-.014),(-.044,-.030))):ball('ew',(.022,.017,.009),(x,y,z+.018),EGW,par,24).rotation_euler=(0,0,i*1.1);ball('ey',(.0095,.0095,.004),(x,y,z+.0265),EGY,par,16)
    if kind=='autumn':
        SAU_=mat('saus','#a8522a',.35,coat=.5,bump=.25,scale=120,c2='#7a3418')
        for i in range(2):
            x,y=-.030+.030*i,-.030+.004*i;o=tube('sa',[(x-.030,y-.046,z+.014),(x-.006,y-.016,z+.017),(x+.004,y+.020,z+.017),(x+.0,y+.052,z+.014)],.0145,SAU_,par,rad=[.80,1,1,.80],res=10);[ball('se',.0116,q,SAU_,par,20) for q in((x-.030,y-.046,z+.014),(x+.0,y+.052,z+.014))]
        lump(par,(.048,.036,z+.014),(.032,.028,.018),MSH,sd,0,.2);merged('pe',[(-.030+R.gauss(0,.014),.060+R.gauss(0,.009),z+R.uniform(.002,.010),.0055) for _ in range(44)],PEA,par);blobd(par,.046,-.030,.022,z,GRV,1)
def plate(par,x,y,kind,sd,r=1.0):
    e=empty('pl',(x,y,0),par);e.scale=(r*1.12,)*3;lathe('p',spl([(0,.010),(.070,.010),(.078,.012),(.108,.020),(.112,.021),(.113,.019),(.080,.006),(.060,0),(0,0)],3),PLT,(0,0,0),e,72);tube('rm',[(.103*math.cos(a),.103*math.sin(a),.0200) for a in np.linspace(0,2*pi,61)[:-1]],.0020,RIM,e,cyc=True)
    f=empty('fd',(0,0,0),e);food(f,kind,sd);return e,f
def fork(par,x,y,rz):
    e=empty('fk',(x,y,.003),par);e.rotation_euler=(0,0,rz);tube('h',[(0,-.10,0),(0,-.02,.002),(0,.02,.004)],.0032,SIL,e,rad=[1.6,1,.9]);[tube('t',[(0,.02,.004),(dx,.035,.005),(dx,.075,.003)],.0016,SIL,e) for dx in(-.009,-.003,.003,.009)];return e
def knife(par,x,y,rz):e=empty('kn',(x,y,.003),par);e.rotation_euler=(0,0,rz);tube('h',[(0,-.10,0),(0,0,0)],.0042,SIL,e);o=ball('b',1,(0,.045,.0),SIL,e,24,lambda d:(d[0]*.0085,d[1]*.052,d[2]*.0012));return e
def glass(par,x,y,c):
    e=empty('gl',(x,y,0),par);g=glassm('gls','#f4fcfa',1.1,.03) if 'gls' not in bpy.data.materials else bpy.data.materials['gls'];lathe('g',spl([(0,.001),(.028,.001),(.034,.09),(.0355,.092),(.030,.01)],3),g,(0,0,0),e,40);lathe('w',[(0,.062),(.0315,.062),(.028,.008)],mat('dr'+c,c,.1,coat=.9),(0,0,0),e,32);return e
def pcard(par,png,x,y,rz,w=.115,h=.062,tilt=.95):
    e=empty('cd',(x,y,0),par);e.rotation_euler=(0,0,rz);a=quad('cf',w,h,img('mc_'+png,png+'.png',.85) if 'mc_'+png not in bpy.data.materials else bpy.data.materials['mc_'+png],e,True);a.location=(0,-h*.5*math.cos(tilt*.35),.5*h*math.sin(tilt*.35));a.rotation_euler=(tilt*.35,0,0);b=box('cb',(w,h,.0006),(0,h*.45,.011),mat('cdb','#f4ead6',.9),e,0);b.rotation_euler=(-.45,0,0);return e
def crown(par,loc,c,k=1.0,rot=(0,0,0)):
    e=empty('cr',loc,par);e.scale=(k,)*3;e.rotation_euler=rot;m=mat('tis'+c,c,.8,sheen=.3,sss=.1);o=grid('c',lambda u,v:(.080*math.cos(2*pi*u),.092*math.sin(2*pi*u),(.030+.045*abs(((u*8)%1)*2-1))*v),129,2,m,e);return e
def cracker(par,x,y,rz,c):
    e=empty('ck',(x,y,.021),par);e.rotation_euler=(pi/2,0,rz);o=lathe('c',spl([(.020,-.088),(.016,-.070),(.007,-.052),(.020,-.044),(.0205,0),(.020,.044),(.007,.052),(.016,.070),(.020,.088)],4),mat('ck'+c,c,.35,coat=.4),(0,0,0),e,36);[lathe('r',[(.0208,s*.030-.005),(.0212,s*.030),(.0208,s*.030+.005)],mat('gold2','#f0b030',.2,metal=1),(0,0,0),e,36) for s in(-1,1)];return e
def lemon_(par,x,y,rz,k=1):o=ball('le',1,(x,y,.028*k),mat('lem','#ffd81a',.35,coat=.2,bump=.25,scale=260),par,32,lambda d:(d[0]*.029*k,(d[1]*.033+.011*math.copysign(abs(d[1])**9,d[1]))*k,d[2]*.029*k));o.rotation_euler=(0,0,rz)
#TWIG
PX,PY=.140,-.10;SEA={}
def season(k,kind,cards=True):
    e=SEA[k]=empty('sea_'+k,(0,0,0),T);f=[]
    for i,(x,y) in enumerate(((-PX,PY),(PX,PY),(0,.395))):
        p,q=plate(e,x,y,kind,i+1);f.append(q);fork(e,x-.155 if i==2 else x-.0,y if i==2 else y-.0,0) if i==2 else None
        if i==2:knife(e,x+.155,y,0)
    SEA[k+'f']=f;return e
e=season('mar','spring')
for i,(x,y) in enumerate(((-.05,.155),(.03,.165),(-.01,.135))):   # a jug of tulips from above
    pass
def jug_(par,x,y):
  jg=empty('jug',(x,y,0),par);lathe('jgb',spl([(0,0),(.034,0),(.050,.03),(.046,.07),(.034,.09),(.036,.10),(.031,.10),(.028,.09),(0,.088)],4),mat('jugm','#ffbe2a',.2,coat=.8),(0,0,0),jg,40)
  for i in range(7):a=i*2.4;k=.9 if i else 0;tul(jg,.014*math.cos(a)*k,.014*math.sin(a)*k,.14+.012*(i%3),('#ff4e7a','#ffffff','#ff8a1f')[i%3],i,(-.42*k*math.sin(a),.42*k*math.cos(a)))
jug_(e,.005,.150)
e=season('jul','summer');[lemon_(e,x,y,r) for x,y,r in((-.030,.160,.4),(.035,.145,1.9),(.012,.190,2.8))]
bw=merged('str',[(.19+.05*random.Random(i).uniform(-1,1),-.335+.05*random.Random(i+50).uniform(-1,1),.022,.0135) for i in range(18)],mat('stb','#e8202e',.25,coat=.5),e)
e=season('oct','autumn')
def pumpk(p,loc,s,m):
    o=grid('pu',lambda u,v:(lambda a,b,g:(math.sin(b)**.8*(.8+.2*g)*math.cos(a),math.sin(b)**.8*(.8+.2*g)*math.sin(a),.62*math.cos(b)-.16*math.exp(-(math.sin(b)/.33)**2)*(1 if v<.5 else -1)))(2*pi*u,pi*v,abs(math.cos(5*2*pi*u))**.5),120,32,m,p);o.location=V(loc)+V((0,0,.56*s));o.scale=(s,)*3;tube('ps',[(0,0,.40),(.03,0,.62),(.14,.02,.80)],.085,mat('pst','#6a7a3a',.8),o,rad=[1.3,.9,1.0])
pumpk(e,(0,.150,0),.050,mat('puo','#ff7a14',.4,coat=.3,sss=.05));pumpk(e,(.075,.190,0),.026,mat('puy','#ffc23a',.4,coat=.3))
for i,(x,y,a) in enumerate(((-.08,.170,.4),(.05,.115,2.2),(-.055,.120,4),(.21,.12,1),(-.24,.14,3),(.30,.30,2.0),(-.31,.38,.5))):
    p_=[(.032*q*math.cos(b),.032*q*math.sin(b),.003+.006*abs(math.cos(b*2.5))) for b,q in((j*2*pi/14,(1,.55)[j%2]*(1 if j<8 else .85)) for j in range(14))];o=mesh('lf',p_,[tuple(range(14))],mat('olf%d'%(i%3),('#e0481c','#f0a020','#b8501c')[i%3],.7),e,False);o.location=(x,y,0);o.rotation_euler=(0,0,a)
e=season('dec','xmas');twig(e,(-.11,.150,0),.1,.20,1100,1);twig(e,(.12,.160,0),pi-.1,.20,1100,2);GLD=mat('gold','#f0b030',.18,metal=1)
for x,y,c_,r in((-.02,.175,GLD,.020),(.030,.140,RASP,.018),(-.050,.130,GLD,.014),(.065,.175,RASP,.014)):ball('ba',r,(x,y,r+.004),c_,e,32)
cw=mat('cwax','#fff2dc',.5,sss=.4);lathe('cd',spl([(0,0),(.018,0),(.018,.07),(.006,.069),(0,.069)],3),cw,(.0,.150,0),e,32);FLM=ball('fm',1,(0,.150,.085),emi('flame','#ffb040',14),e,16,lambda d:(d[0]*.0055,d[1]*.0055,d[2]*.014))
CKR=[cracker(e,-.20,.235,.9,'#e0245e'),cracker(e,.285,.10,1.35,'#1f9a6a')];HT3=crown(e,(-.225,.500,0),'#2fb0e0',.72);[crown(e,(x,y,.0),c_,.72) for x,y,c_ in((-.300,-.345,'#ffd21f'),(.300,-.355,'#ff6fa0'))]
GLS_=[glass(T,-.285,.035,'#c8203a'),glass(T,.285,.035,'#ffd070'),glass(T,.205,.500,'#ffd070')]
SCD=pcard(T,'c_sally',.0,.640,0,.190,.101)
# arms with forks, coming in from both sides
HNDS={}
for k,m_,hx_ in(('d',TWD,-1),('g',bpy.data.materials['gjm'],1)):
    e=empty('hn_'+k,(0,0,0),T);h=empty('h',(0,0,0),e);sdfmesh('fist',[((0,0,.022),(0,-.045,.024),.021,.023),((-.020,.022,.016),(-.022,.006,.030),.0095,.0105),((-.007,.026,.016),(-.008,.006,.033),.0095,.0105),((.007,.025,.016),(.007,.005,.033),.0095,.0105),((.020,.020,.016),(.021,.002,.030),.009,.010),((-.024,-.020,.020),(-.020,.016,.012),.011,.0095)],.004,skin,h,.0028)
    grid('cu',lambda u,v:((.040+.014*v)*math.cos(2*pi*u),-.060-.50*v,.034+(.034+.012*v)*math.sin(2*pi*u)),40,20,m_,h) if k=='d' else kuv(grid('cu',lambda u,v:((.037+.014*v)*math.cos(2*pi*u),-.060-.50*v,.034+(.032+.012*v)*math.sin(2*pi*u)),40,20,m_,h),4,8)
    fk=fork(h,0,.062,0);fk.location=(0,.062,.026);fk.rotation_euler=(-.28,0,0);HNDS[k]=h;DFK=fk if k=='d' else DFK
def hands(dx,dy,da,gx,gy,ga,on=True):
    for k,(x,y,a) in(('d',(dx,dy,da)),('g',(gx,gy,ga))):HNDS[k].location=(x,y,.0);HNDS[k].rotation_euler=(0,0,a);tree(HNDS[k],on)
# my own table: three plates, the crumble in the middle
MY=empty('my',(0,0,0),T);MYF=[]
for i,(x,y) in enumerate(((-.0,-.235),(-.185,.235),(.185,.235))):p,q=plate(MY,x,y,'roast',i+4);MYF.append(p)
MCR=crumble(MY,False);MCR.location=(0,.005,0);MCR.scale=(.86,)*3
CBO=pcard(MY,'c_both',0,.400,0,.235,.094);CDA=pcard(MY,'c_dad',0,-.395,0,.105,.056);[glass(MY,x,y,c_) for x,y,c_ in((-.27,.02,'#ffd070'),(.27,.02,'#c8203a'),(.20,-.26,'#ffd070'))]
jug_(MY,-.265,-.205)
def table(k,cl='old'):
    for q in('mar','jul','oct','dec'):tree(SEA[q],q==k and cl!='new')
    tree(MY,cl=='new');TOLD.hide_render=cl=='new';TNEW.hide_render=cl!='new'
    for g_ in GLS_:tree(g_,cl!='new')
    tree(SCD,cl!='new')
# ================================================================== K: the tap (x=60) and the aprons (x=64)
CK=setcol('K');K=empty('K_',(60,0,0));box('kw',(3,.04,2.4),(0,.36,.6),boxm('splm','spl.png',None,.40,.40,.18),K,0);CER=mat('cer','#fbf7ee',.12,coat=.9)
box('wt',(3,.9,.04),(0,-.10,-.02),wood_('wtop','#c98a4a',1.4,.45,.3),K,.004)
def basin(u,v):
    a=2*pi*u;n=.30;c,s=math.cos(a),math.sin(a);cx=math.copysign(abs(c)**n,c);sy_=math.copysign(abs(s)**n,s);T_2=[(.335,.245,.0),(.335,.245,.030),(.300,.210,.030),(.295,.205,-.006),(.285,.195,.004),(0,0,.004)];i=min(4,int(v*5));f=v*5-i;A_,B_2=T_2[i],T_2[i+1];w=A_[0]*(1-f)+B_2[0]*f;d=A_[1]*(1-f)+B_2[1]*f;z=A_[2]*(1-f)+B_2[2]*f;return(cx*w,sy_*d-.10,z)
grid('bs',basin,120,40,CER,K)
tube('tap',[(0,.26,.0),(0,.26,.20),(0,.235,.285),(0,.14,.305),(0,.05,.285),(0,.040,.225)],.017,BRS,K);lathe('tb',spl([(0,.05),(.030,.036),(.036,0)]),BRS,(0,.26,.02),K,40);lathe('tn',spl([(0,.0),(.021,.0),(.022,.020),(.017,.026)]),BRS,(0,.040,.205),K,6)
for s in(-1,1):
    lathe('hb',spl([(0,.075),(.016,.070),(.016,.03),(.026,.0)]),BRS,(s*.15,.26,.0),K,32);HN=empty('hnd',(s*.15,.26,.085),K);[tube('hc',[(0,0,0),(.040*math.cos(a),.040*math.sin(a),0)],.0075,BRS,HN,rad=[.9,1.2]) for a in(.3,.3+pi/2,.3+pi,.3+1.5*pi)];ball('hp',(.014,.014,.006),(0,0,.010),mat('hp%d'%s,('#e0245e','#2f6fd0')[s>0],.2,coat=.8),HN,20)
NOT=empty('not',(.0,.335,.38),K)
def curl(u,v):x=(u-.5)*.150;z=(v-.5)*.150;return(x,-.004-.030*max(0,.45-v)**1.6*2,z)
grid('nt',curl,14,20,img('fixm','fixed.png',.95),NOT)
SPA=empty('spa',(0,0,0),K)   # spanner: flat steel plate with jaws
def plateo(n,P,h,m,par):N_=len(P);return mesh(n,[(x,y,z) for z in(-h/2,h/2) for x,y in P],[tuple(range(N_))[::-1],tuple(range(N_,2*N_))]+[(i,(i+1)%N_,N_+(i+1)%N_,N_+i) for i in range(N_)],m,par,False,0,.0015)
J=[(.022*1.5*math.cos(a),.022*1.5*math.sin(a)) for a in np.linspace(.75,2*pi-.75,26)];plateo('sp1',J+[(.006,-.019),(-.010,-.019),(-.010,.019),(.006,.019)][::1],.011,mat('steel','#cfd4da',.22,metal=1),SPA);tube('sph',[(-.030,0,0),(-.12,0,0),(-.235,0,0)],.011,mat('steel','#cfd4da'),SPA,rad=[1.1,.8,1.0]);tube('spr',[(-.11,0,0),(-.235,0,0)],.0135,mat('grip','#e0245e',.5,coat=.3),SPA)
SPH=mitt(SPA,GLV,GLV,True);SPH.location=(-.185,0,.0);DRP=ball('drp',1,(0,.040,.19),glassm('drm','#dff2ff',1.6,.02),K,20,lambda d:(d[0]*.006,d[1]*.006,d[2]*.008+.004*max(0,d[2])**2))
slk=tube('sla',[(0,0,-.10),(0,.0,-.22),(-.03,-.06,-.36),(-.08,-.16,-.52)],.056,TWD,SPH,rad=[.80,.95,1.05,1.1])
# aprons on hooks
K2=empty('K2',(64,0,0));K2.parent=None;box('kw2',(3,.04,3),(0,.06,0),boxm('wpo3','wp_old.png',None,.5,.5,.9),K2,0);box('rl',(1.3,.030,.085),(0,.026,.565),CRM,K2,.008)
APR=[]
for i,(x,k) in enumerate(((-.235,'ap1'),(.235,'ap2'))):
    tube('hk',[(x,.01,.575),(x,-.045,.560),(x,-.060,.575),(x,-.058,.592)],.006,BRS,K2);p=empty('apr',(x,-.046,.580),K2)
    def af(u,v,i=i):
        w=(.100+.105*sm((v-.16)/.20))*1.0;q=(u-.5)*2;return(q*w*(1-.05*math.sin(v*5)),-.014*math.sin(q*6+i)*(.25+v)-.018*math.sin(pi*(1-abs(q)))*.6,-.085-.62*v)
    grid('ag',af,60,50,img('mh'+k,k+'.png',.95),p,lambda u,v:(u,1-v));tube('as',[(-.095,-.002,-.088),(-.05,-.004,-.02),(0,.0,.004),(.05,-.004,-.02),(.095,-.002,-.088)],.0060,mat('strp','#d8294a'),p)
    for s in(-1,1):tube('at',[(s*.200,-.005,-.235),(s*.222,-.020,-.36),(s*.205,-.030,-.50)],.0055,mat('strp','#d8294a'),p)
    APR.append(p)
LBS=[quad('la',.15,.045,img('mla','b_greg.png',.8,True),K2),quad('lb',.118,.063,bpy.data.materials['mld'],K2)];LBS[0].location=(-.235,.008,.628);LBS[1].location=(.235,.008,.622)
# ================================================================== P: my phone (x=80), two phones (x=84)
CP=setcol('P');P_0=empty('P_',(80,0,0));BED=box('bd',(2,2,.03),(0,0,-.016),mat('quil','#8a6ad8',.95,sheen=.5,bump=.5,scale=40),P_0,0);DAYT=box('dt',(2,2,.03),(0,0,-.015),GNG,P_0,0);PH,SCR=phone(KEYS,P_0)
TO=empty('toa',(0,0,0),P_0)   # breakfast lands on the phone
lathe('tp',spl([(0,.008),(.055,.008),(.085,.016),(.088,.015),(.060,.0),(0,0)],3),mat('tpl','#3fb0c8',.15,coat=.9),(0,0,0),TO,56);_tP=[(.045*(abs(math.cos(a))**.5)*math.copysign(1,math.cos(a)),.045*(abs(math.sin(a))**.5)*math.copysign(1,math.sin(a))) for a in np.linspace(0,2*pi,41)[:-1]]
plateo('ts',_tP,.014,mat('tst_','#c8843a',.8,bump=.6,scale=120),TO).location=(0,0,.016);plateo('ti',[(x*.9,y*.9) for x,y in _tP],.015,mat('tin','#f4cf8a',.85,bump=.8,scale=160),TO).location=(0,0,.0165);plateo('tj',[(x*.80*(1+.05*math.sin(i*1.1)),y*.80*(1+.05*math.sin(i*1.7+1))) for i,(x,y) in enumerate(_tP)],.004,mat('jamr','#e0142e',.12,coat=1,bump=.25,scale=90,c2='#b80c24'),TO).location=(0,0,.0245)
tul_=None
P2o=empty('P2',(84,0,0));box('sf',(2,1.2,.04),(0,.1,-.02),wood_('shf','#b9783f',1.2,.4,.3),P2o,.004);box('bw',(4,.04,2),(0,.55,.8),WPN,P2o,0)
PM=[]
for i,x in enumerate((-.049,.049)):
    e=empty('pm',(x,0,0),P2o);_p,sc_=phone(['l0','l1','d0','d1'],e);_p.rotation_euler=(1.30,0,0);_p.location=(0,0,.078);box('st',(.05,.05,.06),(0,.045,.03),(RASP,SUNY)[i],e,.01);PM.append((e,sc_))
_c=pcard(P2o,'c_dad',.049,-.075,0,.082,.044,2.2);_c2=pcard(P2o,'c_me',-.049,-.075,0,.082,.044,2.2)
def screenof(i,k):show(PM[i][1],k)
