pi=math.pi
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
DC=setcol('D')
#DOG
col=CA
# ================================================================== THE HOUSE, cut open (metres; back wall y=0, floor z=0, cut at y=-1.62). Rooms: kitchen x=0, hall 2.2, living room 4.4, bedroom 6.6
XS=dict(k=0.0,h=2.2,l=4.4,b=6.6);HW=1.05;crm=mat('crm','#fff4df',.45,coat=.25);brs=mat('brs2','#d9a441',.22,metal=1);oak=wood_('oak','#b9733a',1.1,.42,.25,0,.6);wal=wood_('wal','#7a3f1e',1.3,.35,.4,0,.5)
def wall(x,png,z0=0,z1=2.9,tile=.44):return grid('wl',lambda u,v:(x-HW-.06+(2*HW+.12)*u,0,z0+(z1-z0)*v),1,1,img('m'+png,png,.9),A,lambda u,v:((2*HW+.12)*u/tile,(z0+(z1-z0)*v)/tile),False)
def floor_(x,m,tile=.5):return grid('fl',lambda u,v:(x-HW-.06+(2*HW+.12)*u,-1.62+1.62*v,0),1,1,m,A,lambda u,v:((2*HW+.12)*u/tile,1.62*v/tile),False)
pls=mat('pls','#f3e6cc',.9,bump=.25,scale=60);brk=mat('cutw','#e9c9a0',.95,bump=.5,scale=30,c2='#d98f6a')
for x in(-1.1,1.1,3.3,5.5,7.7):   # party walls with a dog-high doorway; their cut edge faces us
    box('pw',(.10,.30,2.9),(x,-1.47,1.45),pls,A,0);box('pc',(.10,.012,2.9),(x,-1.626,1.45),brk,A,0);box('pw',(.10,.42,2.9),(x,-.21,1.45),pls,A,0);box('pw',(.10,.9,.9),(x,-.87,2.45),pls,A,0);box('pj',(.13,.05,2.0),(x,-.42,1.0),crm,A,.006);box('pj',(.13,.05,2.0),(x,-1.32,1.0),crm,A,.006)
# what's under the floor: boards, joists, plaster, dark
bd=wood_('bdf','#d79a5c',1.4,.6,.1,0,.6);jst=wood_('jst','#a8703c',2.0,.8,0,pi/2,.6)
box('s1',(10.4,.02,.035),(3.3,-1.628,-.018),bd,A,.004);box('s2',(10.4,.02,.19),(3.3,-1.60,-.13),mat('s2','#2a1a18',.95),A,0);box('s3',(10.4,.02,.03),(3.3,-1.63,-.24),pls,A,.003);box('s4',(10.4,.02,1.6),(3.3,-1.61,-1.05),mat('s4','#231a3a',.95),A,0)
for k in range(26):box('js',(.055,.03,.19),(-1.75+k*.40,-1.625,-.13),jst,A,.003)
def skirt(x,c=None):box('sk',(2*HW,.03,.13),(x,-.012,.065),c or crm,A,.006)
class Dial:   # a clock face with two hands (+ a second hand), centre at loc, faces -y
    def __init__(s,parent,loc,r,png,c='#1d1626',w=1.0,sec=None):
        s.e=empty('dial',loc,parent);n=64;s.f=mesh('df',[(r*math.cos(2*pi*i/n),0,r*math.sin(2*pi*i/n)) for i in range(n)],[tuple(range(n))],img('di'+png,png,.45),s.e,False);u=s.f.data.uv_layers.new()
        for q in s.f.data.loops:v=s.f.data.vertices[q.vertex_index].co;u.data[q.index].uv=(.5+v.x/r/2,.5+v.z/r/2)
        m=mat('hnd'+c,c,.35,coat=.4);s.h=empty('hh',(0,-.006,0),s.e);s.m=empty('mh',(0,-.010,0),s.e);box('b',(.085*r*w,.004,.60*r),(0,0,.24*r),m,s.h,.001);box('b',(.060*r*w,.004,.90*r),(0,0,.37*r),m,s.m,.001);ball('c',(.065*r,.012,.065*r),(0,-.010,0),brs if not sec else mat('sec',sec,.3,coat=.5),s.e,20)
        if sec:s.s=empty('sh',(0,-.013,0),s.e);box('b',(.022*r,.003,1.0*r),(0,0,.34*r),mat('sec',sec,.3,coat=.5),s.s,.0005)
    def set(s,h,sec=0):
        s.h.rotation_euler=(0,h/12*2*pi,0);s.m.rotation_euler=(0,(h%1)*2*pi,0)
        if hasattr(s,'s'):s.s.rotation_euler=(0,sec/60*2*pi,0)
# ---------------------------------------------------------------- KITCHEN: tomato red units round an eye-level oven
wall(0,'tile.png',tile=.48);floor_(0,img('chkm','chk.png',.3),.62)
red=mat('red','#4fb896',.30,coat=.5);redd=mat('redd','#2f8a6c',.35,coat=.4);stl=mat('stl','#c9ccd0',.28,metal=1);blks=mat('blks','#0d0e12',.12,coat=1)
def front(x,z0,z1,w,y=-.60,kn=None,m=red,par=None):
    par=par or A;box('fr',(w-.008,.022,z1-z0-.008),(x,y,(z0+z1)/2),m,par,.004);t=.055
    for sx in(-1,1):box('fs',(t,.012,z1-z0-.010),(x+sx*(w/2-t/2-.005),y-.014,(z0+z1)/2),m,par,.003)
    for zz in(z0+t/2+.005,z1-t/2-.005):box('fs',(w-2*t-.014,.0115,t),(x,y-.0138,zz),m,par,.002)
    if kn:lathe('kn',spl([(0,0),(.008,0),(.007,.012),(.016,.020),(.015,.028),(0,.032)]),brs,(x+kn[0],y-.018,kn[1]),par,20).rotation_euler=(pi/2,0,0)
box('tall',(.70,.58,2.6),(0,-.30,1.3),redd,A,0);front(0,.06,.415,.68,kn=(0,.32));front(0,1.335,2.6,.68);box('pl',(.70,.54,.06),(0,-.28,.03),blks,A,0)
OV=empty('ov',(0,-.60,-.085),A);box('o1',(.66,.03,.90),(0,-.005,.96),stl,OV,.008);box('o2',(.64,.02,.205),(0,-.018,1.285),blks,OV,.006);box('o3',(.64,.025,.60),(0,-.020,.86),blks,OV,.010)
q_=quad('oi',.47,.40,screenm('ovin.png',1.5),OV);q_.location=(0,-.0335,.64);tube('oh',[(-.27,-.045,1.115),(-.27,-.080,1.115),(.27,-.080,1.115),(.27,-.045,1.115)],.013,stl,OV,res=3)
OD={}
for k in('o19','o18','opz','ohp','oer','oeg','o00','off'):q=quad('od',.330,.126,screenm(k+'.png',2.6),OV);q.location=(0,-.0290,1.222);OD[k]=q
def oven(k,g=2.6):
    for q,o in OD.items():o.hide_render=q!=k
    B_(OD[k].data.materials[0],'Emission Strength').default_value=g
OK_=[]
for x in(-.245,.245):e=empty('okn',(x,-.030,1.285),OV);lathe('k',spl([(0,0),(.034,0),(.032,.022),(.026,.028),(0,.029)]),stl,(0,0,0),e,36).rotation_euler=(pi/2,0,0);box('kl',(.006,.004,.026),(0,-.030,.014),mat('kl','#e8402f',.4),e,.001);OK_.append(e)
TWE=empty('twe',(-.14,-.095,1.115),OV);grid('tw',lambda u,v:(-.085+.17*u,-.008-.006*math.sin(u*17)*v-.012*(1-v)**6,.012-.34*v),40,20,mat('tww','#ffd23a',.9,sheen=.4,bump=.3,scale=300),TWE);[box('ts',(.172,.003,.018),(0,-.016,-.28+k*.035),mat('tws','#2f6fe0',.9),TWE,0) for k in range(2)]
for sx in(-1,1):   # worktops left and right
    x=sx*.72;box('bc',(.70,.56,.86),(x,-.29,.47),redd,A,0);front(x,.06,.66,.68,kn=(-sx*.27,.58));front(x,.67,.875,.68,kn=(0,.775));box('wt',(.72,.63,.035),(x,-.305,.905),oak,A,.006);box('pl',(.70,.50,.06),(x,-.27,.03),blks,A,0)
NTE=empty('nte',(.165,-.0475,1.035),OV);NTE.rotation_euler=(0,.07,0);grid('nq',lambda u,v:((u-.5)*.135,-.016*(1-v)**2.2,(v-.5)*.135),10,16,img('ntem','note.png',.8),NTE)
KT=empty('ket',(-.74,-.33,.923),A);teal=mat('teal','#d8231f',.2,coat=.9);lathe('k1',spl([(0,0),(.095,0),(.105,.02),(.098,.09),(.070,.145),(.040,.165),(0,.168)]),teal,(0,0,0),KT,48);ball('k2',.014,(0,0,.178),blk,KT,16);tube('k3',[(.085,0,.08),(.135,0,.115),(.155,0,.155)],.016,teal,KT,rad=[1.3,1,.7]);tube('k4',[(-.075,0,.13),(-.085,0,.24),(.04,0,.26),(.075,0,.15)],.009,blk,KT)
FB_=empty('frb',(.72,-.34,.923),A);lathe('fb',spl([(0,.01),(.05,.01),(.055,0),(.06,.01),(.13,.075),(.135,.08),(.125,.078),(.05,.025),(0,.022)]),mat('fbm','#fff4df',.2,coat=.8),(0,0,0),FB_,48)
for x,y,z,c in((-.05,0,.075,'#ffb01a'),(.045,-.02,.078,'#ffb01a'),(0,.05,.075,'#7ac23a'),(.0,-.03,.125,'#ffb01a')):ball('fr',.047,(x,y,z),mat('fr'+c,c,.35,coat=.3,bump=.1,scale=300),FB_,28)
for sx,zz in((-1,1.42),(1,1.42)):box('sh',(.66,.20,.028),(sx*.72,-.10,zz),oak,A,.004)
for k,(x,c,h,r) in enumerate(((-.95,'#ffd23a',.15,.055),(-.80,'#1fa39a',.12,.050),(-.62,'#fff4df',.17,.048),(.52,'#2f6fe0',.13,.050),(.68,'#ffd23a',.17,.055),(.88,'#fff4df',.12,.052))):lathe('jr',spl([(0,0),(r,0),(r*1.04,.01),(r*1.04,h*.8),(r*.8,h*.92),(r*.8,h),(0,h)]),mat('jr'+c,c,.25,coat=.7),(x,-.10,1.434),A,36);ball('jk',.014,(x,-.10,1.434+h+.008),brs,A,14)
# ---------------------------------------------------------------- HALL: aubergine, white panelling, the grandfather clock
wall(2.2,'wp_hall.png',.0);floor_(2.2,wood_('flh','#a8622e',1.0,.35,.35,0,.6));X=2.2
box('wn',(2*HW,.02,.78),(X,-.010,.39),crm,A,0);box('wr',(2*HW,.045,.035),(X,-.022,.795),crm,A,.006);skirt(X)
for k in(-2,-1,1,2):
    for s_,l_ in(((.40,.012,.018),(0,0,.62)),((.40,.012,.018),(0,0,.20)),((.018,.012,.42),(-.20,0,.41)),((.018,.012,.42),(.20,0,.41))):box('wp',s_,(X+k*.50+l_[0]-(.0),-.024,l_[2]),crm,A,.004)
GC=empty('gc',(X,-.20,0),A);HR=.165;CZ=1.235
box('g1',(.44,.26,.30),(0,0,.15),wal,GC,.012);box('g1',(.48,.30,.05),(0,0,.025),wal,GC,.008);box('g1',(.47,.29,.03),(0,0,.315),wal,GC,.008);box('g2',(.30,.20,.70),(0,0,.66),wal,GC,.006);box('g1',(.48,.29,.03),(0,0,1.015),wal,GC,.008);box('g3',(.43,.25,.42),(0,0,1.235),wal,GC,.010);box('g1',(.49,.30,.035),(0,0,1.46),wal,GC,.010)
grid('g4',lambda u,v:(-.235+.47*u,-.14+.27*v,1.478+.115*math.sin(pi*u)**.8),30,2,wal,GC);mesh('g5',[(-.235+.47*i/30,-.14,1.478+.115*math.sin(pi*i/30)**.8) for i in range(31)]+[(.235,-.14,1.475),(-.235,-.14,1.475)],[tuple(range(33))],wal,GC,False)
for x in(-.22,0,.22):ball('gb',(.022,.022,.030),(x,-.09,1.50+(.125 if x==0 else .03)),brs,GC,20)
box('gd',(.20,.012,.56),(0,-.098,.66),mat('gdk','#1a0d0a',.5),GC,.004);HD_=Dial(GC,(0,-.136,CZ),HR,'dial_h.png');lathe('gr',[(HR-.004,-.010),(HR+.016,-.010),(HR+.020,.0),(HR+.016,.010),(HR-.004,.010)],brs,(0,-.134,CZ),GC,64).rotation_euler=(pi/2,0,0)
PEN=empty('pen',(0,-.112,.93),GC);box('pr',(.008,.004,.36),(0,0,-.18),brs,PEN,0);lathe('pb',spl([(0,-.006),(.050,-.005),(.055,0),(.050,.005),(0,.006)]),brs,(0,0,-.37),PEN,40).rotation_euler=(pi/2,0,0)
box('hk',(.62,.03,.09),(X-.66,-.018,1.50),crm,A,.008)
for k in range(3):tube('hh',[(X-.88+k*.22,-.03,1.50),(X-.88+k*.22,-.09,1.49),(X-.88+k*.22,-.10,1.535)],.008,brs,A)
def hung(x,z,w,L,c,c2=None,seed=1):   # a coat on a hook
    m=mat('hc'+c,c,.9,sheen=.5,bump=.3,scale=260);p=random.Random(seed).uniform(0,6)
    def f(u,v):
        a=2*pi*u;r=w*(.30+.70*min(1,v*3.2)**.6+.18*v);return(x+r*math.cos(a)*(1+.07*math.sin(5*a+p)*v),-.13+.075*(.5+.5*v)*math.sin(a)*(1+.20*math.sin(7*a+p)*v),z-.02-L*v)
    grid('co',f,80,40,m,A)
    for s in(-1,1):tube('sl',[(x+s*w*.85,-.13,z-.10),(x+s*w*1.22,-.15,z-.30),(x+s*w*1.16,-.17,z-.62*L/.8)],.046,m,A,rad=[1.1,1,.9])
hung(X-.88,1.50,.135,.84,'#e0662a',seed=2);hung(X-.56,1.50,.12,.72,'#1f8fb0',seed=5)
US=empty('us',(X+.80,-.28,0),A);lathe('u1',spl([(0,.01),(.095,.0),(.10,.02),(.10,.40),(.105,.42),(.092,.42),(.090,.05),(0,.05)]),mat('usm','#ffc22a',.3,coat=.6),(0,0,0),US,40);tube('u2',[(.02,0,.10),(.05,.02,.62),(.055,.02,.74),(.10,.02,.79),(.13,.02,.75)],.011,wal,US);tube('u3',[(.01,0,.10),(.045,.02,.60)],.030,mat('umb','#d8231f',.6),US,rad=[.6,1.3])
PF_=empty('pf',(X+.66,-.022,1.28),A)   # his portrait
for s_,l_ in(((.42,.035,.05),(0,0,.245)),((.42,.035,.05),(0,0,-.245)),((.05,.035,.54),(-.185,0,0)),((.05,.035,.54),(.185,0,0))):box('pb',s_,l_,brs,PF_,.010)
import os as _o
POR=quad('pq',.33,.45,img('porm','portrait2.jpg' if _o.path.exists('portrait2.jpg') else 'poster.png',.5),PF_);POR.location=(0,-.008,-.225)
RG=quad('rg',1.5,.62,img('rg1','rug1.png',.95,sheen=.5),A,True);RG.location=(X,-.85,.006)
# ---------------------------------------------------------------- LIVING ROOM: ochre, a sunburst clock over a teal sofa
wall(4.4,'wp_liv.png');X=4.4;floor_(X,wood_('fll','#c98a4c',1.0,.35,.35,0,.62));skirt(X)
SB=empty('sb',(X,-.045,1.235),A);LD=Dial(SB,(0,-.022,0),.165,'dial_l.png','#1d4b52',1.3);lathe('lr',[(.160,-.02),(.180,-.02),(.184,0),(.180,.02),(.160,.02)],wal,(0,-.012,0),SB,64).rotation_euler=(pi/2,0,0)
for k in range(24):a=k*pi/12;r0,r1=.185,(.345 if k%2==0 else .275);tube('ry',[(r0*math.cos(a),0,r0*math.sin(a)),(r1*math.cos(a),0,r1*math.sin(a))],.0085 if k%2==0 else .006,brs if k%2 else wal,SB,rad=[.7,1.5]);(ball('rb',.016,(r1*math.cos(a),0,r1*math.sin(a)),brs,SB,16) if k%2==0 else None)
SF=empty('sf',(X-.02,-.36,0),A);svm=mat('svm','#1c7c80',.85,sheen=.8,bump=.1,scale=70);sv2=mat('sv2','#24908f',.85,sheen=.8)
box('sb_',(1.62,.62,.20),(0,0,.24),svm,SF,.05)
for k in(-1,0,1):cush('sc',.50,.52,.17,(k*.50,-.05,.42),m=sv2,p=SF,puff=.025);cush('sk_',.50,.16,.42,(k*.50,.20,.63),(-.12,0,0),m=svm,p=SF,puff=.015)
for s in(-1,1):cush('sa',.17,.66,.34,(s*.80,-.02,.44),m=svm,p=SF,puff=.01);tube('sl',[(s*.70,-.24,.15),(s*.72,-.27,0)],.018,wal,SF)
cush('pi',.34,.12,.34,(-.55,-.02,.66),(-.30,.25,.1),m=mat('pi1','#f04f5a',.9,sheen=.5),p=SF,puff=.03);cush('pi',.32,.12,.32,(.58,-.02,.65),(-.30,-.2,-.1),m=mat('pi2','#fff0c8',.9,sheen=.5),p=SF,puff=.03)
RL2=quad('rg',1.6,.66,img('rg2','rug2.png',.95,sheen=.5),A,True);RL2.location=(X,-.90,.006)
LMP=empty('lmp',(X+.90,-.22,0),A);lathe('l1',[(0,.02),(.11,.02),(.115,0)],brs,(0,0,0),LMP,40);tube('l2',[(0,0,.02),(0,0,1.25)],.009,brs,LMP);SHM=mat('shm','#fff0cf',.8,sss=.2,emit=.0);lathe('l3',[(.17,1.22),(.11,1.50)],SHM,(0,0,0),LMP,48)
PT=empty('pt',(X-.93,-.24,0),A);lathe('p1',spl([(0,0),(.09,0),(.13,.20),(.135,.24),(.12,.24),(0,.22)]),mat('ptm','#f6ead4',.5),(0,0,0),PT,40);grn=mat('grn','#2f8a4a',.45,sss=.1,coat=.2)
for k in range(11):
    a=k*2.4;L_=.55+.30*((k*7)%5)/5;u_=V((math.cos(a),math.sin(a)*.5,0));w_=.045
    grid('lf',lambda u,v:tuple(u_*(.02+.30*v*v*L_*1.2)+V((0,0,.22+L_*v*(1-.22*v)))+V((-u_.y*2,u_.x,0)).normalized()*((u-.5)*2*w_*math.sin(pi*min(1,.06+.94*v))**.7)),4,16,grn,PT)
# ---------------------------------------------------------------- BEDROOM: pink with moons, the alarm clock on its chest, always six
wall(6.6,'wp_bed.png');X=6.6;floor_(X,mat('cpt','#e9dcf0',1,sheen=.5,bump=.5,scale=260));skirt(X)
NT=empty('nt',(X,-.30,0),A);ntm=mat('ntm','#fff1dc',.35,coat=.4);box('n1',(.62,.42,.030),(0,0,.625),ntm,NT,.008);box('n2',(.58,.38,.46),(0,0,.38),ntm,NT,.006)
for z in(.27,.49):box('n3',(.52,.02,.19),(0,-.195,z),mat('ntd','#ffd9e4',.35,coat=.4),NT,.008);ball('n4',.017,(0,-.218,z),brs,NT,18)
for x in(-.24,.24):tube('n5',[(x,-.13,.16),(x*1.06,-.15,0)],.018,wal,NT)
ALM=empty('alm',(0,-.05,.640),NT);AR_=.145;alr=mat('alr','#1f63d8',.22,coat=.9);AZ=.185
o=lathe('a1',spl([(0,-.055),(AR_*.9,-.055),(AR_+.012,-.040),(AR_+.014,.03),(AR_*.9,.06),(0,.065)]),alr,(0,0,AZ),ALM,64);o.rotation_euler=(pi/2,0,0)
BD=Dial(ALM,(0,-.072,AZ),AR_,'dial_b.png','#20274a',1.3,'#e8402f');lathe('a2',[(AR_-.004,-.008),(AR_+.010,-.010),(AR_+.013,0),(AR_+.008,.006)],brs,(0,-.070,AZ),ALM,64).rotation_euler=(pi/2,0,0)
for s in(-1,1):b=lathe('a3',spl([(0,.040),(.028,.036),(.048,.016),(.052,0),(.046,0),(0,.030)]),brs,(s*.082,0,AZ+.150),ALM,36);b.rotation_euler=(0,s*.48,0);tube('a4',[(s*.070,0,AZ+.13),(s*.080,0,AZ+.158)],.006,brs,ALM);tube('a5',[(s*.085,0,.055),(s*.118,0,.0)],.012,brs,ALM)
tube('a6',[(-.045,0,AZ+.18),(-.03,0,AZ+.235),(.03,0,AZ+.235),(.045,0,AZ+.18)],.006,brs,ALM)
LB=empty('lb',(-.215,.06,.640),NT);lathe('l1',spl([(0,0),(.055,0),(.055,.012),(.018,.03),(.042,.09),(.038,.13),(.013,.17),(0,.18)]),mat('lbm','#ffc22a',.2,coat=.8),(0,0,0),LB,44);SH2=mat('sh2','#fff0cf',.8,sss=.2,emit=.0);lathe('l2',[(.110,.17),(.070,.32)],SH2,(0,0,0),LB,48)
BE=empty('be',(X+.98,-.85,0),A);QM=img('qm','quilt.png',.9,sheen=.4)
grid('bq',lambda u,v:(-.44+1.3*u if 0 else (-.40-.035*math.sin(v*23)*(1 if u<.3 else 0)+(0 if u<.35 else (u-.35)*1.6)),-.72+1.44*v,(.12+.40*min(1,u/.35)**.8+.02*math.sin(v*9)) if u<.35 else .52+.03*math.sin(v*7+u*5)),60,60,QM,BE,lambda u,v:(u*.9,v*1.1))
FRB=empty('frb2',(X-.70,-.02,1.20),A);[box('pb',s_,l_,crm,FRB,.006) for s_,l_ in(((.36,.03,.03),(0,0,.20)),((.36,.03,.03),(0,0,-.20)),((.03,.03,.40),(-.165,0,0)),((.03,.03,.40),(.165,0,0)))];q=quad('pq',.30,.37,img('bnm','bones.png',.5),FRB);q.location=(0,-.008,-.185)
# ================================================================== BOWLS, his dinner, the scoops and the hands
NB=110;_r=np.random.default_rng(5);_nv,_nf=[],[]
for i in range(5):
    for j in range(8):th=pi*i/4;ph=2*pi*j/8;_nv.append((.0125*math.sin(th)*math.cos(ph),.0125*math.sin(th)*math.sin(ph),.0070*math.cos(th)))
for i in range(4):
    for j in range(8):_nf.append((i*8+j,(i+1)*8+j,(i+1)*8+(j+1)%8,i*8+(j+1)%8))
NVB=np.array(_nv);KBC=[mat('kb%d'%i,c,.8,bump=.4,scale=260) for i,c in enumerate(('#a85a22','#c98238','#7e3d16'))]
RS=[];_h=[]
for i in range(NB):lv=i/NB;r=.082*math.sqrt(_r.random())*(1-.35*lv);a=_r.random()*6.28;RS.append((r*math.cos(a),r*math.sin(a),.026+.052*lv*(1.15-(r/.095)**2)+.004*_r.random()))
RS=np.array(RS);RT=[np.array(Euler(tuple(_r.uniform(0,6.28,3))).to_matrix()) for _ in range(NB)];TFALL=np.linspace(0,1.0,NB)+_r.uniform(0,.05,NB);JT=_r.normal(0,.014,(NB,2))
class Kib:
    def __init__(s,parent,name):
        v=np.concatenate([NVB@R.T for R in RT]);s.b=v;f=[tuple(q+40*i for q in t) for i in range(NB) for t in _nf];s.o=mesh('kib'+name,v.tolist(),f,KBC[0],parent,True);[s.o.data.materials.append(m) for m in KBC[1:]];s.o.data.polygons.foreach_set('material_index',[i%3 for i in range(NB) for _ in _nf])
    def put(s,P,vis):
        c=np.where(vis[:,None],P,np.array([[0,0,-9.]]));s.o.data.vertices.foreach_set('co',(s.b+np.repeat(c,40,0)).reshape(-1).astype('f4'));s.o.data.update()
    def full(s,k=1.0,t=0):s.put(RS+np.c_[.0012*np.sin(t*31+np.arange(NB)),0*RS[:,0],.0015*np.abs(np.sin(t*37+np.arange(NB)*2))]*(t>0),np.arange(NB)<NB*k)
    def pour(s,t,src,dur=.85):   # t since the scoop tipped; src = lip of the scoop in bowl space
        a=(t-TFALL*dur);fl=max(.16,math.sqrt(2*max(.05,src[2])/9.8));u=np.clip(a/fl,0,1)[:,None];S_=np.array(src);P=np.empty_like(RS);P[:,:2]=S_[:2]+(RS[:,:2]-S_[:2])*u+JT*(u*(1-u))*4;P[:,2]=S_[2]+(RS[:,2]-S_[2])*(u[:,0]**2);s.put(P,a>=0)
BW_={}
for k,x in XS.items():
    e=empty('bowl_'+k,(x+.30,-.95,0),A);m=img('bm'+k,f'bowl_{k}.png',.22);B_(m,'Coat Weight').default_value=.8
    grid('bo',lambda u,v:(lambda r,a:(r*math.cos(a),r*math.sin(a),.066*v))(.128-.022*v,2*pi*u-pi/2-pi/3),72,4,m,e);lathe('bi',spl([(.106,.066),(.1045,.070),(.101,.067),(.090,.030),(.05,.018),(0,.017)]),mat('boi'+k,'#fff6df',.2,coat=.8),(0,0,0),e,64);BW_[k]=(e,Kib(e,k))
def bowls(sh,level=0.0):   # which bowls stand there, how full
    for k,(e,K_) in BW_.items():
        v=k in sh;tree(e,v)
        if v:K_.full(sh[k])
SCP=mat('scp','#eef3f6',.12,coat=.6)
def scoop(parent,c):
    e=empty('scoop',(0,0,0),parent);m=mat('sc'+c,c,.25,coat=.7);lathe('s1',spl([(0,-.045),(.036,-.045),(.041,-.038),(.048,.040),(.050,.042),(.047,.042),(.038,-.034),(0,-.038)]),m,(0,0,0),e,44);tube('s2',[(.046,0,.030),(.085,0,.040),(.150,0,.052)],.0085,m,e,rad=[1.3,1,1.1]);f=empty('sf',(0,0,0),e)
    for i in range(34):a=i*2.4;r=.038*math.sqrt(i/34);o=bpy.data.objects.new('n',KN[i%3]);col.objects.link(o);o.parent=f;o.location=(r*math.cos(a),r*math.sin(a),.034+.010*(1-i/34));o.rotation_euler=(i,i*2,i*3)
    return e,f
KN=[mesh('kn0',_nv,_nf,m,A) for m in KBC];[setattr(o,'hide_render',True) for o in KN];KN=[o.data for o in KN]
def mitten(parent,mk,mc,slv,kn=True):   # origin = the grip, the arm goes along local -z
    e=empty('mit',(0,0,0),parent);e.scale=(1.32,1.32,1.32)
    def mf(u,v):
        a=2*pi*u;q=max(0,(v-.45)/.55);k=math.sqrt(max(0,1-q**2.3));w=(.037+.013*math.sin(pi*min(1,v*1.1)))*k;h=(.024+.012*math.sin(pi*min(1,v*1.2)))*k;z=-.085+.120*v;y=-.030*max(0,v-.55)**1.3*1.6;return(w*math.cos(a),y+h*math.sin(a),z)
    def tf(u,v):
        a=2*pi*u;k=math.sqrt(max(0,1-max(0,(v-.5)/.5)**2.4));c=V((-.030,-.012,-.045)).lerp(V((-.012,-.046,.012)),v)+V((-.016,-.010,0))*math.sin(pi*v);return tuple(c+V((.0150*k*math.cos(a),.0110*k*math.sin(a),.004*k*math.sin(a))))
    def cf(u,v):a=2*pi*u;b=2*pi*v;return((.040+.0085*math.cos(b))*math.cos(a)*(1+.02*math.sin(a*16)),(.027+.0085*math.cos(b))*math.sin(a)*(1+.02*math.sin(a*16)),-.098+.020*math.sin(b))
    for f,n_,m_,uv in((mf,(72,48),mk,(8,4.4)),(tf,(40,28),mk,(4,2.4)),(cf,(96,18),mc,(6,1))):g_=grid('m',f,*n_,m_,e);(kuv(g_,*uv) if kn else None)
    grid('sl',lambda u,v:((.041+.010*v)*math.cos(2*pi*u)*(1+.03*math.sin(v*48+u*6)),(.031+.014*v)*math.sin(2*pi*u)*(1+.03*math.sin(v*48+u*6)),-.108-2.3*v),48,110,slv,e);return e
def strm(n,c1,c2,f):   # striped sleeve
    im=np.zeros((256,16,3),'f4');[im.__setitem__((slice(i,i+1)),np.array([int((c1 if (i//f)%2 else c2)[j:j+2],16) for j in(1,3,5)],'f4')) for i in range(256)];from PIL import Image as _I;_I.fromarray(im.astype('u1')).save(n);return img('st'+n,n,.9,sheen=.4)
MITK=[('#e8402f','#fff4df',mat('slA','#2f6fe0',.92,sheen=.5,bump=.4,scale=300),'#ffc22a'),('#ff7a1a','#fff4df',mat('slB','#1f6b45',.92,sheen=.5,bump=.5,scale=420),'#eef3f6'),('#ffc22a','#ff7a3a',strm('str.png','#7a3fd0','#fff0d8',10),'#35c0a0')]   # me | my husband | our son
HN=[]
for i,(a,b,s_,sc_) in enumerate(MITK):
    e=empty('hand%d'%i,(0,0,0),A);f=empty('flip',(0,0,0),e);so,fill_=scoop(f,sc_);g=empty('gr',(.140,-.004,.045),f);mm=mitten(g,knitm('mk%d'%i,c=a),knitm('mc%d'%i,c=b),s_);g.rotation_euler=V((-.80,.18,-.62)).to_track_quat('Z','Y').to_euler();HN.append((e,f,so,fill_,g))
def hand(i,loc=None,tip=0,flip=1,full=True,arm=(-.80,.18,-.62)):   # the scoop's cup stands at loc; tip = how far it is turned over (towards its own side)
    e,f,so,fi,g=HN[i];tree(e,loc is not None)
    if loc is None:return
    e.location=loc;f.scale=(flip,1,1);so.rotation_euler=(tip,0,0);g.location=(.140,-.004-.02*math.sin(tip),.045);tree(fi,full)
def lip(loc,tip=1.9):return V(loc)+V((0,-.075,-.045))
GLV=empty('glv',(0,0,0),A);GM=mitten(GLV,knitm('mk0g',c='#e8402f'),knitm('mc0g',c='#fff4df'),MITK[0][2]);GL2=empty('gl2',(0,0,0),A);GM2=mitten(GL2,knitm('mk1g',c='#ff7a1a'),knitm('mc1g',c='#fff4df'),MITK[1][2])
def glove(w,loc=None,arm=(0,0,1),roll=0):   # an empty hand: fingers point against arm
    e=(GLV,GL2)[w];tree(e,loc is not None)
    if loc is None:return
    e.location=loc;q=(-V(arm)).to_track_quat('Z','Y');e.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
MAN=empty('man',(-.52,-.66,0),A);col=CA;grid('mn',lambda u,v:((u-.5)*.25,-.03-.020*math.sin(v*19)*(1-.3*v),1.62-1.55*v),2,90,img('manm','manual.png',.8),MAN,lambda u,v:(u,1-v*.70));tree(MAN,False)
# ================================================================== the vet (x=30)
CV_=setcol('V');VV=empty('VV',(30,0,0));grid('vw',lambda u,v:(-2+4*u,.9,-.9+3.2*v),1,1,img('vtm','vtile.png',.25),VV,lambda u,v:(4*u/.9,3.2*v/.9),False)
box('tb',(1.9,.80,.035),(0,0,-.060),stl,VV,.010);box('tr',(1.95,.85,.02),(0,0,-.10),mat('vtr','#e7eef0',.3,coat=.5),VV,.006);box('tl',(1.5,.5,.9),(0,.05,-.56),mat('vtl','#f7f2e6',.4,coat=.3),VV,.02);box('sp',(1.05,.46,.040),(0,0,-.020),mat('spm','#20262e',.55,bump=.4,scale=300),VV,.012);box('sp2',(1.09,.50,.020),(0,0,-.034),stl,VV,.008)
SDP=empty('sdp',(-.395,.30,.115),VV);tube('sd',[(0,0,-.17),(0,0,.40)],.014,stl,SDP);box('sdb',(.30,.06,.155),(0,0,.46),mat('sdb','#f4f1ea',.35,coat=.4),SDP,.014);SD={}
for k in('kg0','kg1','kg2'):q=quad('sdq',.245,.105,screenm(k+'.png',.9),SDP);q.location=(0,-.032,.408);SD[k]=q
def scale_(k):
    for q,o in SD.items():o.hide_render=q!=k
q=quad('po',.66,.88,img('pom','poster.png',.5),VV);q.location=(.22,.885,.48);box('pof',(.70,.012,.92),(.22,.893,.92),wal,VV,.004)
JAR=empty('jar',(.72,.26,-.042),VV);lathe('j1',[(0,.004),(.075,.004),(.078,.02),(.078,.20),(.074,.21)],glassm('jgl','#eaffff',1.2),(0,0,0),JAR,48);lathe('j2',spl([(.082,.205),(.084,.235),(.05,.245),(.018,.25),(.02,.275),(0,.285)]),mat('jl','#e8402f',.25,coat=.7),(0,0,0),JAR,40)
for i in range(60):a=i*2.4;r=.060*math.sqrt(((i*7)%20)/20);o=bpy.data.objects.new('t',KN[i%3]);col.objects.link(o);o.parent=JAR;o.location=(r*math.cos(a),r*math.sin(a),.02+.14*i/60);o.rotation_euler=(i,i*2,i);o.scale=(1.5,1.5,1.5)
# ================================================================== the phone (x=60): on his blanket
CP=setcol('P');P=empty('P',(60,0,0));BNM=img('bnm2','bones.png',.95,sheen=.5)
grid('p1',lambda u,v:(-.5+1.0*u,-.6+1.2*v,.010*math.sin(u*13+v*5)*math.sin(v*11)-.012),60,60,BNM,P,lambda u,v:(u*2.9,v*3.4))
TXN=[0,6,10,13,17,20,24,28,31,35,38,42,46,50];CHT=['k%d'%k for k in TXN]+['c1','c2','l0','l1'];PHO,SCRP=phone(CHT,P)
for i in range(9):o=bpy.data.objects.new('pn',KN[i%3]);col.objects.link(o);o.parent=P;a=i*2.1;o.location=((-1)**i*(.062+.012*((i*5)%4)),-.12+.030*i,.004);o.rotation_euler=(.2,.1,i);o.scale=(.62,.62,.62)
# ================================================================== lights that belong to the house
LC_=LC;col=LC_;PL={}
for k in('k','h','l','b'):PL[k]=area('pl'+k,(XS[k],-.95,2.25),(XS[k],-.55,.5),1,.7,'#ffffff')
P1=bpy.data.lights.new('p1','POINT');P1o=link(bpy.data.objects.new('p1',P1));P2=bpy.data.lights.new('p2','POINT');P2o=link(bpy.data.objects.new('p2',P2))
def point(o,loc=None,e=0,c='#ffffff',s=.06):
    o.hide_render=loc is None or e<=0
    if loc is not None:o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.data.shadow_soft_size=s
for l_ in(FL,F2,F3,P1o,P2o,SO,GB,LV,*_g):
    for c_ in list(l_.users_collection):
        if c_!=LC_:c_.objects.unlink(l_)
    if l_.name not in LC_.objects:LC_.objects.link(l_)
ALLSETS=dict(A=CA,V=CV_,P=CP)
