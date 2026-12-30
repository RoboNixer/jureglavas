def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE','CURVES'):o.hide_render=not v
random.seed(1)
# ---------------------------------------------------------------- materials
cob=mat('cob','#0a3fd0',.42,coat=.25,bump=.03,scale=30);cobd=mat('cobd','#062a96',.45,coat=.2);cream=mat('creamw','#fff0cf',.5,coat=.15);inn=mat('inn','#ff5a4c',.5,coat=.15);marb=mat('marb','#fbf7ee',.18,coat=.5,c2='#e3ddd4',scale=5);lem=mat('lem','#ffc91f',.32,coat=.5);cor=mat('cor','#ff5548',.35,coat=.5);wht=mat('whtc','#ffffff',.3,coat=.6)
btl=mat('btl','#0f4a22',.07,coat=1);foilm=mat('foil','#e9ae2e',.24,metal=1,bump=.35,scale=95);corkm=img('corkm','cork.png',.9);twm=mat('twine','#c81e2c',.8);foamm=mat('foam','#fffaf0',.55,sss=.2,emit=.12)
gl_=glassm('fgl','#ffffff',.95,.02);glb_=glassm('fglb','#ffffff',.22,.02);chm=glassm('champ','#fff0b8',.40,.05)
def glow(m,c_,k):
    N,L=nodes(m);o=next(n for n in N if n.type=='OUTPUT_MATERIAL');b=o.inputs[0].links[0].from_socket;e=N.new('ShaderNodeEmission');e.inputs[0].default_value=lin(c_);e.inputs[1].default_value=k;a=N.new('ShaderNodeAddShader');L.new(b,a.inputs[0]);L.new(e.outputs[0],a.inputs[1]);L.new(a.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE'
glow(chm,'#ffc23a',.17)
# ---------------------------------------------------------------- the bottle
BP=spl([(.0,.014),(.030,.006),(.041,.0),(.0445,.007),(.0445,.080),(.0445,.150),(.0430,.172),(.0360,.196),(.0262,.216),(.0190,.238),(.0158,.262),(.0150,.284),(.0172,.288),(.0172,.296),(.0140,.2975)],5)
frost=mat('btlf','#0f4a22',.30,coat=.5,c2='#7fb0a4',scale=38);frost2=1
def cylpatch(n,r,a,z0,z1,m,parent,nu=24):return grid(n,lambda u,v:(r*math.sin(a*(2*u-1)),-r*math.cos(a*(2*u-1)),z0+(z1-z0)*v),nu,2,m,parent)
LABm=img('labm','label.png',.55);TM={}
def tagm(png):
    if png not in TM:TM[png]=img('tg'+png,png+'.png',.75,alpha=True)
    return TM[png]
class Bottle:
    def __init__(s,parent,loc=(0,0,0),open_=False,tags=(),rz=0,m=None):
        s.root=empty('bot',loc,parent);s.root.rotation_euler=(0,0,rz);r=s.root;lathe('b',BP,m or btl,(0,0,0),r,64);cylpatch('l',.0449,1.08,.034,.094,LABm,r);cylpatch('nb',.0,.1,.0,.001,LABm,r).hide_render=True
        top=.262 if open_ else .3165
        F_=spl([(.0338,.2035),(.0270,.2170),(.0200,.2385),(.0170,.262)],6)
        rg=lambda n,P,m=foilm:grid(n,lambda u,v:(lambda q:(q[0]*(1+.018*math.sin(11*2*pi*u+q[1]*90))*math.cos(2*pi*u),q[0]*(1+.018*math.sin(11*2*pi*u+q[1]*90))*math.sin(2*pi*u),q[1]))(P[int(round(v*(len(P)-1)))]),72,len(P)-1,m,r)
        rg('f',F_)
        if not open_:
            s.cap=rg('fc',spl([(.0170,.261),(.0168,.284),(.0196,.289),(.0206,.298),(.0196,.3085),(.0130,.3150),(0,.3165)],5));lathe('mp',spl([(0,.3185),(.0085,.3182),(.0100,.3165)],4),cor,(0,0,0),r,30)
            for k in range(4):a=k*pi/2+.4;tube('mw',[(.0205*math.cos(a),.0205*math.sin(a),.287),(.0215*math.cos(a),.0215*math.sin(a),.300),(.0125*math.cos(a),.0125*math.sin(a),.3165)],.0006,chrome,r)
            tube('mr',[(.0208*math.cos(a),.0208*math.sin(a),.2875) for a in [k*pi/6 for k in range(12)]],.0007,chrome,r,cyc=True)
        s.T={};s.az={};s.k=0
        for q in tags:s.tag(*q)
    def tag(s,png,az,z0,tilt=0,w=.050,lean=.0,R=None):
        s.k+=1;R=R or (.0475+.0032*s.k);E=empty('te',(0,0,0),s.root);E.rotation_euler=(0,0,az);H=empty('th',(0,-R,z0),E);h=w*760/520;q=quad('tq',w,h,tagm(png),H);q.location=(0,0,-h*.90);b=quad('tb',w*.97,h*.86,mat('tbk','#c9b48a',.9),H);b.location=(0,.0008,-h*.90)
        rn=.0205;st=tube('ts',[(0,-rn*.6,.2405),(-.004,-rn-.003,.236),(-.003,-.036,.206),(0,-R-.0012,z0+.002)] if z0<.2 else [(0,-rn,.238),(0,-R,z0)],.00062,twm,E);s.T[png]=(E,H,tilt,lean,z0,R);s.az[png]=az;H.rotation_euler=(lean,tilt,0)
    def show(s,names,t=0,k=1,sway=.02,front=False):   # which tags hang; the last one drops in with k 0..1+ (seconds since it fell)
        for i,(n,(E,H,ti,le,z0,R)) in enumerate(s.T.items()):
            v=n in names;tree(E,v)
            if not v:continue
            E.rotation_euler=(0,0,s.az[n]);H.scale=(1,)*3;w_=sway*math.sin(t*2.3+i*1.7)
            if front and n==names[-1]:E.rotation_euler=(0,0,-.10);R=.096;z0=.180;le=-.04;ti=-.05;H.scale=(1.22,)*3
            H.location=(0,-R,z0);H.rotation_euler=(le,ti+w_,0)
            if n==names[-1] and k<9:
                f=max(0,1-k/.16);H.location=(0,-R-.03*f,z0+.22*f*f);d=max(0,k-.16);H.rotation_euler=(le-.55*math.exp(-5*d)*math.cos(d*17)*(k>.16),ti+.65*math.exp(-3.6*d)*math.cos(d*13),0)
# ---------------------------------------------------------------- glasses
GP=spl([(.0065,.082),(.018,.092),(.0275,.115),(.0318,.145),(.0318,.172),(.0290,.205)],5)
def rin(z):
    for a,b in zip(GP,GP[1:]):
        if z<=b[1]:u=max(0,(z-a[1])/(b[1]-a[1]+1e-9));return a[0]+(b[0]-a[0])*u
    return GP[-1][0]
class Glass:
    def __init__(s,parent,loc,name=False,liquid=False):
        s.root=empty('gls',loc,parent);r=s.root;lathe('g0',spl([(.034,.0008),(.031,.0035),(.008,.006),(.0040,.012)],3),glb_,(0,0,0),r,48).visible_shadow=False;o=lathe('g',spl([(.0040,.012),(.0034,.03),(.0034,.066),(.0045,.078)],3)+GP,gl_,(0,0,0),r,48);o.visible_shadow=False
        tube('rim',[(.0290*math.cos(a),.0290*math.sin(a),.205) for a in [k*pi/8 for k in range(16)]],.0007,mat('rimg','#ffffff',.05,coat=1),r,cyc=True);tube('bs',[(.0335*math.cos(a),.0335*math.sin(a),.001) for a in [k*pi/8 for k in range(16)]],.0007,MC['rimg'],r,cyc=True)
        if name:grid('nm',lambda u,v:(lambda z,a:((rin(z)+.0008)*math.sin(a),-(rin(z)+.0008)*math.cos(a),z))(.138+.0325*v,.95*(2*u-1)),24,8,DADm,r)
        s.L=None
        if liquid:
            s.N=40;s.M=14;s.L=lathe('lq',[(.001,.09+.001*i) for i in range(s.M)]+[(0,.105)],chm,(0,0,0),r,s.N);s.L.visible_shadow=False;s.F=lathe('fo',[(.001,.09+.001*i) for i in range(6)],foamm,(0,0,0),r,s.N);random.seed(3);bm=mat('bub','#fff6da',.2,emit=.9);s.B=[(ball('bb',random.uniform(.0007,.0014),(0,0,0),bm,r,8),random.random(),random.uniform(0,6.28),random.random()**.5) for _ in range(46)]
    def fill(s,l,foam,t):   # l 0..1
        z1=.0835+.100*l
        for o in(s.L,s.F):o.hide_render=l<=.01
        for q in s.B:q[0].hide_render=l<=.08
        if l<=.01:return
        P=[(max(.0004,rin(.0835+(z1-.0835)*i/(s.M-1))-.0009),.0835+(z1-.0835)*i/(s.M-1)) for i in range(s.M)]+[(0,z1)];s.L.data.vertices.foreach_set('co',[c for r_,z in P for j in range(s.N) for c in(r_*math.cos(2*pi*j/s.N),r_*math.sin(2*pi*j/s.N),z)]);s.L.data.update()
        f=max(.0012,foam);R=rin(z1)-.0007;P=[(R,z1-.0005),(R,z1+f*.5),(R*.97,z1+f*.85),(R*.8,z1+f),(R*.4,z1+f*1.02),(0,z1+f)];s.F.data.vertices.foreach_set('co',[c for r_,z in P for j in range(s.N) for c in(r_*math.cos(2*pi*j/s.N),r_*math.sin(2*pi*j/s.N),z)]);s.F.data.update()
        for o,p,a,q in s.B:u=(p+t*.55)%1;z=.086+(z1-.088)*u;rr=(rin(z)-.003)*q;o.location=(rr*math.cos(a),rr*math.sin(a),z)
DADm=img('dadm','dadg.png',.5,alpha=True)
# ================================================================ A the cobalt kitchen (worktop z=0, wall y=.24)
CA=setcol('A');A=empty('A')
def groove(u):x=(u*46)%1;return -.004*math.exp(-((x-.5)/.07)**2)
gv=grid('wall',lambda u,v:(-.9+1.8*u,.24-groove(u),-.02+1.5*v),920,1,cob,A)
box('wt',(1.8,.62,.030),(0,-.05,-.015),marb,A,.006);box('fr',(1.8,.02,.5),(0,-.345,-.29),cobd,A,.002)
rail=tube('rail',[(-.6,.205,.455),(.6,.205,.455)],.0055,brass,A)
for i,(x,m) in enumerate(((-.215,lem),(-.075,wht),(.075,cor),(.215,lem))):
    e=empty('mg',(x,.200,.392),A);e.rotation_euler=(.0,-pi/2+.10*(-1)**i,0);lathe('m',spl([(0,-.040),(.030,-.040),(.034,-.034),(.036,.034),(.035,.038),(.0325,.034),(.0315,-.030),(0,-.034)],4),m,(0,0,0),e,40);tube('h',[(.034,0,.022),(.056,0,.026),(.062,0,.0),(.054,0,-.024),(.034,0,-.020)],.0048,m,e);tube('hk',[(.050,-.004,0),(.058,-.012,0),(.070,-.006,0),(.066,.004,0)],.0020,brass,e)
co_=lathe('cst',[(0,0),(.043,0),(.0435,.0012),(.0435,.0030),(.043,.0040)],corkm,(.098,-.02,0),A,48);cq=grid('csq',lambda u,v:(.0430*v*math.cos(2*pi*u),.0430*v*math.sin(2*pi*u),.0042),48,3,img('cstm','coaster.png',.9),A,lambda u,v:(.5+.5*v*math.cos(2*pi*u),.5+.5*v*math.sin(2*pi*u)));cq.location=(.098,-.02,0)
TAGS=[('t_dad',.46,.190,.06,.056,-.03,.0740),('t_house',-.50,.178,-.12),('t_baby',-.02,.128,-.05),('t_ny',-1.02,.150,-.16),('t_cat',1.12,.140,.14),('t_x1',-.30,.108,-.05),('t_x6',.52,.106,.10),('t_x4',-.82,.104,-.10),('t_x3',-.02,.076,-.03),('t_x7',1.25,.100,.12),('t_x2',-1.35,.110,-.14),('t_x5',1.5,.140,.10)]
ALL=[q[0] for q in TAGS]
BA=Bottle(A,(0,0,0),False,TAGS)
BO=Bottle(A,(0,0,0),True,TAGS,0,frost)   # opened
GD=Glass(A,(.098,-.02,.0045),True,True);G2=Glass(A,(-.100,-.05,0));G3=Glass(A,(-.155,.03,0))
DR={k:empty('d'+k,(0,0,0),A) for k in('house','baby','ny','cat','last','phone','two','home')}
# new house: box, keys, cactus
p=DR['house'];e=empty('bx',(-.135,.105,0),p);e.rotation_euler=(0,0,.10);cbm=mat('cbx','#b98246',.9,bump=.15,scale=60);box('b',(.235,.17,.170),(0,0,.085),cbm,e,.002);q=quad('bq',.232,.167,img('boxk','boxk.png',.85),e);q.location=(0,-.0862,.001)
for s_ in(-1,1):o=box('fl',(.116,.17,.002),(s_*.150,0,.196),cbm,e,.0005);o.rotation_euler=(0,-s_*.65,0)
box('pp',(.19,.13,.03),(0,0,.165),mat('pps','#ffffff',.9,bump=.8,scale=40),e,.012)
kr=empty('kr',(-.075,-.115,0),p);kr.rotation_euler=(0,0,.5)
for a in(0,.55):
    k_=empty('k',(0,0,0),kr);k_.rotation_euler=(0,0,a);tube('r',[(.011*math.cos(b),.011*math.sin(b),.002) for b in [j*pi/6 for j in range(12)]],.0024,brass if a else chrome,k_,cyc=True);box('s',(.036,.0045,.0026),(.029,0,.002),brass if a else chrome,k_,.0005);[box('q',(.003,.007,.0024),(.038+j*.005,-.005,.002),brass if a else chrome,k_,.0004) for j in range(2)]
h_=[(.0011*16*math.sin(a)**3,.0011*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)),z) for z in(.001,.006) for a in [j*2*pi/30 for j in range(30)]];o=mesh('ht',h_,[tuple(range(30))[::-1],tuple(range(30,60))]+[(j,(j+1)%30,30+(j+1)%30,30+j) for j in range(30)],cor,kr,False);o.location=(-.024,-.006,0)
ct=empty('cac',(.185,.10,0),p);lathe('pt',spl([(0,0),(.028,0),(.036,.052),(.040,.054),(.040,.064),(.033,.064),(.032,.055),(0,.055)],3),lem,(0,0,0),ct,40);cg=mat('cacg','#2f9a3e',.6);grid('cb',lambda u,v:(lambda r:(r*math.cos(2*pi*u),r*math.sin(2*pi*u),.055+.105*v))((.027*math.sin(pi*(.12+.88*v))**.45+.0002)*(1+.10*math.cos(20*pi*u))),100,18,cg,ct)
random.seed(4)
for _ in range(130):a=round(random.uniform(0,10))*2*pi/10;v=random.uniform(.05,.93);r=.0275*math.sin(pi*(.12+.88*v))**.45*1.09;d=V((math.cos(a+random.uniform(-.5,.5)),math.sin(a+random.uniform(-.5,.5)),random.uniform(-.2,.6)));P0=V((r*math.cos(a),r*math.sin(a),.055+.105*v));tube('sp',[tuple(P0),tuple(P0+d*.007)],.0003,cream,ct,res=1)
# the baby: block tower, bottle, balloon
p=DR['baby']
for i,ch in enumerate("YBAB"):   # from the bottom up: B A B Y read from the top
    e=empty('bl',(-.108+.004*(i%2),.035,.0235+.0472*i),p);e.rotation_euler=(0,0,(.12,-.16,.10,-.08)[i]);box('b',(.0465,.0465,.0465),(0,0,0),mat('bwd','#f0d9a8',.6),e,.004)
    qm=img('bk%d'%i,f'blk_{ord(ch)}.png',.55);o=quad('q',.0425,.0425,qm,e);o.location=(0,-.0236,-.02125);o=quad('q',.0425,.0425,qm,e);o.rotation_euler=(0,0,pi/2);o.location=(.0236,0,-.02125)
bb=empty('bbt',(-.062,-.095,0),p);lathe('b',spl([(0,.001),(.021,.001),(.0235,.005),(.0225,.040),(.0235,.078),(.0225,.086)],4),glassm('bbg','#fff3f6',1.0,.05),(0,0,0),bb,40);lathe('ml',spl([(0,.004),(.0205,.004),(.0215,.010),(.0208,.052),(0,.052)],3),mat('mlk','#fffdf5',.4),(0,0,0),bb,40);pk=mat('pkc','#ff6f9c',.35,coat=.4);lathe('cr',[(.0225,.084),(.0245,.086),(.0245,.100),(.0205,.102),(.0,.102)],pk,(0,0,0),bb,40);lathe('nt',spl([(.0165,.102),(.0140,.108),(.0070,.114),(.0062,.122),(.0045,.127),(0,.128)],4),mat('nip','#f6d9b2',.35,sss=.3,coat=.3),(0,0,0),bb,30)
bal=empty('bal',(.118,.07,.345),p);ball('bo',(.062,.062,.076),(0,0,0),mat('balp','#ff5f94',.12,sss=.1,coat=1),bal,48,lambda d:(d[0]*.060*(1+.10*d[2]),d[1]*.060*(1+.10*d[2]),d[2]*.076));lathe('kn',[(0,-.074),(.006,-.083)],mat('balp','#ff5f94'),(0,0,0),bal,16);tube('st',[(0,0,-.08),(.012,0,-.16),(-.008,0,-.24),(.004,.0,-.335)],.0007,white,bal)
# New Year's Eve: peas on the head, clock, fairy lights, streamers
p=DR['ny'];nn=lambda a,b,c,d:nz.noise(V((a+d*7.3,b-d*3.1,c)))
PEA=empty('pea',(.0,-.012,.268),p);PEA.rotation_euler=(-.10,.13,0);pm=img('pea','peas.png',.28);B_(pm,'Coat Weight').default_value=.7
def drap(sg):
    def g(u,v):
        x=(u-.5)*.150*(1-.05*math.sin(v*pi));z=(v-.5)*.196;a=max(0,1-abs(2*u-1)**3.2)**.55*max(0,1-abs(2*v-1)**4.5)**.6;s_=z-.018;return(x+.002*nn(u*9,v*9,1,2),-sg*(a*.017)-.020-.55*abs(s_)*0+(.032*(1-math.exp(-abs(s_)/.05)) if s_>0 else -.012*(1-math.exp(-abs(s_)/.06)))+.003*nn(u*4,v*6,3,1)+.0014*nn(u*34,v*44,1,1)*a,.012+z*.92-.0)
    return g
grid('pf',drap(1),70,90,pm,PEA);grid('pb',drap(-1),24,30,mat('pkbk','#1c9a3c',.3,coat=.6),PEA)
CLK=empty('clk',(-.112,.045,.060),p);CLK.rotation_euler=(pi/2-.08,0,.14);lathe('c',spl([(0,-.030),(.040,-.030),(.054,-.018),(.0575,0),(.0555,.010),(.0510,.008)],4),cor,(0,0,0),CLK,60);grid('cf',lambda u,v:(.0515*v*math.cos(2*pi*u),.0515*v*math.sin(2*pi*u),.0045),60,3,img('facem','face.png',.5),CLK,lambda u,v:(.5+.5*v*math.cos(2*pi*u),.5+.5*v*math.sin(2*pi*u)))
HH_=empty('hh',(0,0,.006),CLK);HM_=empty('hm',(0,0,.0075),CLK);box('h',(.0052,.030,.0010),(0,.012,0),blk,HH_,.0005);box('m',(.0036,.044,.0010),(0,.019,0),blk,HM_,.0005)
def clockset(h,m):HH_.rotation_euler=(0,0,-2*pi*((h%12)+m/60)/12);HM_.rotation_euler=(0,0,-2*pi*m/60)
for q_ in(-1,1):
    b=lathe('be',spl([(0,.018),(.012,.016),(.018,.007),(.019,0)]),chrome,(q_*.030,.055,-.012),CLK,28);b.rotation_euler=(-pi/2,0,q_*-.5);tube('ft',[(q_*.034,-.045,-.012),(q_*.044,-.060,-.012)],.0042,chrome,CLK)
def fairyl(p,pts,n,r_=.0052,e_=7):
    tube('w',pts,.0010,mat('fw','#0d2a6a',.5),p);cs=('#ffd45e','#ff5a4a','#7ae0ff','#ff9fd0');c=[mat('fa'+c_,c_,.3,emit=e_) for c_ in cs]
    for q in c:q.cycles.emission_sampling='NONE'
    for k in range(n):u=k/(n-1)*(len(pts)-1);i=min(len(pts)-2,int(u));f=u-i;x,y,z=(pts[i][w_]*(1-f)+pts[i+1][w_]*f for w_ in range(3));ball('f',(r_,r_,r_*1.5),(x,y,z-.006),c[k%4],p,12)
FA=empty('fa',(0,0,0),A);fairyl(FA,[(-.40+.04*i,.222,.345-.035*math.sin(i*pi/5)**2) for i in range(21)],26)
for c_,x,a in(('#ffd23c',-.055,0),('#ff5548',.055,1.5),('#7fd6ff',.16,.7)):tube('sr',[(x+.03*math.sin(u*2+a)+.010*math.cos(u*22+a),-.10+.010*math.sin(u*22+a)+.06*u,.0022+.0022*(1+math.sin(u*22))) for u in [j/70 for j in range(71)]],.0022,mat('sr'+c_,c_,.45),p,res=3)
CNF=empty('cnf',(0,0,0),A);random.seed(8);cf=[mat('cf%d'%i,c_,.35,metal=.25) for i,c_ in enumerate(('#ffd24a','#ff5548','#7fd6ff','#ffffff','#ff9fd0'))]
for i in range(130):q=quad('cf',.0075,.0075,cf[i%5],CNF,True);q.location=(random.uniform(-.26,.26),random.uniform(-.30,.20),.0009);q.rotation_euler=(random.uniform(-.25,.25),random.uniform(-.25,.25),random.uniform(0,3))
# the cat's birthday
p=DR['cat'];tin=empty('tin',(-.002,-.150,0),p);TN=mat('tinm','#d9dce2',.22,metal=1)
def rrect(w,h,r,n=7):return [(cx+r*math.cos(a0+k/(n-1)*pi/2),cy+r*math.sin(a0+k/(n-1)*pi/2)) for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)) for k in range(n)]
RR=rrect(.092,.058,.016);n_=len(RR);mesh('tn',[(x*k,y*k,z) for k,z in((1,0),(1.0,.020),(1.03,.0215),(.98,.0215),(.96,.012)) for x,y in RR],[tuple(range(n_))[::-1]]+[(l*n_+i,l*n_+(i+1)%n_,(l+1)*n_+(i+1)%n_,(l+1)*n_+i) for l in range(4) for i in range(n_)]+[tuple(range(4*n_,5*n_))],TN,tin)
sv=mat('sard','#b9c4d4',.18,metal=.85,coat=.6,c2='#5d7088',scale=60)
for i in range(4):
    f=empty('fs',((i-1.5)*.020,0,.017),tin);grid('fi',lambda u,v:((.0085*math.sin(pi*min(1,v*1.02+.02))**.6)*math.cos(2*pi*u),(v-.5)*.050,.0060*math.sin(pi*min(1,v*1.02+.02))**.6*math.sin(2*pi*u)),20,20,sv,f);ball('ey',.0014,(.003,-.017,.0055),blk,f,10)
CN=empty('cn',(0,.0,.022),tin);tube('c',[(0,0,0),(0,0,.052)],.0030,mat('cnd','#ff5f94',.5,sss=.1),CN);tube('wk',[(0,0,.052),(0,0,.058)],.0005,blk,CN);FLM=ball('fl',1,(0,0,.068),mat('flm','#ffb63a',.5,emit=26),CN,20,lambda d:(d[0]*.0040*(1-.5*d[2]),d[1]*.0040*(1-.5*d[2]),d[2]*.0105));MC['flm'].cycles.emission_sampling='NONE'
CAT=empty('cat',(-.100,-.185,0),p);HEAD=empty('chd',(0,.004,.128),CAT);fm_=furmat('gin','#a8480e','#ffb869',.6);sk=mat('gsk','#c56a24',.9);BD=[((0,0,.046),(.050,.046,.050)),((0,.006,.085),(.036,.034,.046)),((-.030,.012,.026),(.026,.036,.028)),((.030,.012,.026),(.026,.036,.028))]+[((.036+.0075*j-.0011*max(0,j-5)**2,-.040-.0035*j+.0016*max(0,j-4)**1.7,.0115),(.0105,.0100,.0100)) for j in range(10)];HDs=[((0,0,0),(.045,.041,.038)),((-.016,.024,-.010),(.020,.018,.016)),((.016,.024,-.010),(.020,.018,.016))]
for c_,r_ in BD:ball('cb',r_,c_,sk,CAT,28)
for c_,r_ in HDs:ball('ch',r_,c_,sk,HEAD,28)
fur('cbf',BD,15000,.0095,(0,-.15,-1),fm_,CAT,2,.28,.0006,.30,r=.00030,drop=.3);fur('chf',HDs,14000,.0065,(0,-.75,-.45),fm_,HEAD,3,.28,.0004,.25,r=.00026,drop=.25)
EAR=[]
for s_ in(-1,1):
    e=empty('ear',(s_*.025,-.004,.022),HEAD);e.rotation_euler=(-.06,s_*.30,0);EAR.append(e);E3=[((0,0,.0048*j),(.0190*(1-j/11.5)**1.1,.0065*(1-j/14),.0055)) for j in range(11)]
    for c_,r_ in E3:ball('eb',r_,c_,sk,e,14)
    fur('ef',E3,4200,.0040,(0,-.2,1),fm_,e,5+s_,.22,.0003,.2,r=.00022,drop=0)
dkf=furmat('gdk','#4a1602','#8a3608',.6);fur('chs',HDs,34000,.0068,(0,-.75,-.45),dkf,HEAD,9,.30,.0004,.25,r=.00027,drop=.25,keep=lambda P:(np.abs(np.abs(P[:,0])-.012)<.0028)|(np.abs(P[:,0])<.0025)|(np.abs(P[:,2]+.012+.25*np.abs(P[:,0]))<.0026));fur('cbs',BD,14000,.0098,(0,-.15,-1),dkf,CAT,8,.30,.0006,.3,r=.00031,drop=.3,keep=lambda P:np.sin(P[:,2]*330+np.abs(P[:,0])*60)>.55)
CH=hat(HEAD,.0365,0,'#12a59a','#ffe27a');CH.scale=(.23,.23,.30);CH.rotation_euler=(-.12,0,0)
for s_ in(-1,1):[tube('wh',[(s_*.022,.036,-.010+.004*j),(s_*.045,.042,-.008+.007*j),(s_*.068,.040,-.012+.011*j)],.00035,white,HEAD) for j in range(3)]
# phones
PH_,SC=phone(['chat0','chat1','chat1b','chat2'],DR['phone']);PM,SM=phone(['me0','me'],DR['two']);PD,SD=phone(['dad0','dad'],DR['two'])
DR2=empty('dr2',(0,0,0),BO.root);random.seed(6);dm=mat('drop','#e8f6ff',.03,coat=1);B_(dm,'Alpha').default_value=.45
for _ in range(150):
    z=random.uniform(.09,.283);a=random.uniform(-1.6,1.6);r=next((p_[0]+(q_[0]-p_[0])*(z-p_[1])/(q_[1]-p_[1]+1e-9) for p_,q_ in zip(BP,BP[1:]) if p_[1]<=z<=q_[1]),.0445)+(.0012 if .2035<z<.262 else 0);s_=random.uniform(.0004,.0014);ball('dp',(s_,s_*.6,s_*1.2),(r*math.sin(a),-r*math.cos(a)-.0003,z),dm,DR2,8)
# Dad's glass goes home: lying in a red checked tea towel, next to his car keys
p=DR['home'];twm_=img('towel','towel.png',.95,sheen=.3)
def tw(u,v):x,y=(u-.5)*.30,(v-.5)*.30;return(x+.004*nz.noise(V((v*5,1,2))),y+.004*nz.noise(V((u*5,3,2))),.003+.010*abs(nz.noise(V((u*4.2,v*4.2,3))))+.006*math.exp(-(abs(x)-.052)**2/.0003))
o=grid('tw',tw,70,70,twm_,p);o.location=(-.005,-.055,0);o.rotation_euler=(0,0,.35)
def tw2(u,v):a=pi*(1.12*u-.06);R_=.030+.012*(1-v)+.003*nz.noise(V((u*4,v*4,9)));return(-R_*1.35*math.cos(a)-.03*(1-u)*(1-v),-.155+.080*v+.018*math.sin(u*5),max(.006,.012+R_*.95*math.sin(a)))
grid('tw2',tw2,50,24,twm_,p,lambda u,v:(u*.42,v*.25))
kk=empty('kk',(.108,-.100,.006),p);kk.rotation_euler=(0,0,1.0)
for a in(0,.5,-.45):
    k_=empty('k',(0,0,.001*abs(a)),kk);k_.rotation_euler=(0,0,a);m_=brass if a<0 else chrome;tube('r',[(.011*math.cos(b),.011*math.sin(b),.002) for b in [j*pi/6 for j in range(12)]],.0024,m_,k_,cyc=True);box('s',(.036,.0045,.0026),(.029,0,.002),m_,k_,.0005);[box('q',(.003,.007,.0024),(.038+j*.005,-.005,.002),m_,k_,.0004) for j in range(2)]
box('fob',(.030,.048,.010),(-.030,.002,.006),mat('fobb','#141518',.3,coat=.7),kk,.004)
# cork, foam, spray
POP=empty('pop',(0,0,0),A);CK=empty('ck',(0,0,0),POP);lathe('ck',spl([(0,-.024),(.0125,-.024),(.0138,-.018),(.0098,-.004),(.0098,.002),(.0150,.007),(.0156,.013),(.0140,.0175),(0,.0185)],4),mat('ckm','#b98547',.9,bump=.6,scale=260,c2='#7d5226'),(0,0,0),CK,30);lathe('cc',spl([(.0152,.0165),(.0150,.0200),(.0115,.0215),(0,.0217)],3),mat('capm','#d8222f',.25,metal=.6,coat=.6),(0,0,0),CK,30)
for k_ in range(4):a=k_*pi/2;tube('cw',[(.0150*math.cos(a),.0150*math.sin(a),.019),(.0168*math.cos(a),.0168*math.sin(a),.010),(.0125*math.cos(a),.0125*math.sin(a),.003)],.0007,chrome,CK)
if 1:pass;random.seed(11)
FO=[(ball('fo',1,(0,0,0),foamm,POP,14),random.uniform(0,6.28),random.random(),random.uniform(.0040,.0105)) for _ in range(150)];SP=[(ball('sp',random.uniform(.0008,.0030),(0,0,0),foamm,POP,8),V((random.gauss(0,.16),random.gauss(0,.10),random.uniform(.55,1.7))),random.uniform(0,.35)) for _ in range(240)]
Z0=.2975
def pop(a):   # seconds since the pop
    CK.location=(.02*max(0,a)*3,0,Z0-.0035+(1.9*a-1.0*a*a if a>0 else 0));CK.rotation_euler=(0,(9*a if a>0 else 0),0)
    for o,p,u,r in FO:
        k=min(1,max(0,(a-u*.35)/.25));o.hide_render=k<=0
        if k>0:
            q=(u*3.3+max(0,a)*1.2)%1;up=.034*(1-q)**1.0*min(1,a*5);R=.005+.016*math.sin(pi*min(1,q*1.15))*(.7+.3*math.sin(p*3));z=Z0+.012+up*1.5-(.075*max(0,q-.45)*min(1,a*2.2));o.location=(R*math.cos(p),R*math.sin(p),z);o.scale=(r*k,)*3
    for o,v,d in SP:
        b=a-d*.6;o.hide_render=b<=0 or b>.75
        if b>0:o.location=(v.x*b,v.y*b,Z0+.01+v.z*b-2.4*b*b)
STM=tube('stm',[(0,0,0)]*6,.0034,chm,A,rad=[1.2,1.0,.9,.85,.8,.8])
# light: sun through an invisible window with leaves | a warm kitchen evening | midnight with fireworks
def sun(n):
    sl=bpy.data.lights.new(n,'SUN');sl.angle=.012;o=bpy.data.objects.new(n,sl);col.objects.link(o);return o
def aim(o,d):o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler()
SA=sun('sa');GA_,LA=gobo(A,(-.95,-1.10,1.25));GA_.scale=(.62,1,.62)
A1=area('a1',(-.9,-1.2,1.0),(0,0,.15),10,.8,'#fff1d8');A2=area('a2',(.9,-1.0,.7),(0,0,.15),6,.8,'#e4efff');A3=area('a3',(-.45,.10,.60),(0,0,.20),4,.25,'#ffd6a0');A4=area('a4',(.45,.12,.50),(0,0,.2),3,.20,'#ffffff')
def light(m,t=0,fw=()):
    d=m=='day';SA.data.energy=6.5 if d else 0;SA.data.color=lin('#ffe6bd')[:3];aim(SA,(.60,.70,-.62));LA.rotation_euler=(0,.03*math.sin(t*1.3),0);tree(FA,m in('eve','mid','sad'))
    e={'day':(9,6,4,3),'eve':(10,4,7,4),'mid':(5,4,5,5),'sad':(3.2,2.4,2.2,1.6)}[m];c1={'day':'#fff1d8','eve':'#ffc68a','mid':'#cfe2ff','sad':'#9fb4ff'}[m]
    for a,q in zip((A1,A2,A3,A4),e):a.data.energy=q
    A1.data.color=lin(c1)[:3];A2.data.color=lin({'day':'#e4efff','eve':'#ffd9c0','mid':'#b8d4ff','sad':'#8aa0ff'}[m])[:3]
    for age,cc in fw:
        if 0<=age<1.2:k=math.exp(-age*3.2)*(1 if age>.04 else .4);A2.data.energy+=15*k;A2.data.color=lin(cc)[:3];A4.data.energy+=12*k;A4.data.color=lin(cc)[:3]
    if not fw:A4.data.color=(1,1,1)
    world('#eef3ff' if d else '#ffdfb8' if m!='sad' else '#6a82d8',{'day':.45,'eve':.28,'mid':.22,'sad':.12}[m])
def scene(dress=None,bot='BA',tags=ALL,k=9,t=0,dad=True,mine=False,cnf=False,sway=.02,front=False):
    co_.hide_render=cq.hide_render=False
    for q,e in DR.items():tree(e,q==dress)
    for e,q in((BA,'BA'),(BO,'BO')):
        tree(e.root,q==bot)
        if q==bot:e.show(tags,t,k,sway,front)
    tree(GD.root,dad);GD.fill(0,0,0) if dad else None
    if not dad:tree(GD.root,False)
    G2.root.rotation_euler=G3.root.rotation_euler=(0,0,0);BA.root.location=(0,0,0);BO.root.location=(0,0,0);BO.root.rotation_euler=(0,0,0);GD.root.rotation_euler=(0,0,0)
    for g in(G2,G3):tree(g.root,mine)
    tree(CNF,cnf);tree(POP,False);STM.hide_render=True;GD.root.location=(.098,-.02,.0045)
# ================================================================ B the cupboard (x=20): shelf z=0, opening .50 wide, front y=0
CB=setcol('B');Bo=empty('B',(20,0,0));W2=.265
box('bk',(2*W2,.012,1.3),(0,.262,.1),inn,Bo,0)
for s_ in(-1,1):box('sd',(.02,.27,1.3),(s_*(W2+.010),.130,.1),inn,Bo,.001);box('fs',(.5,.022,1.6),(s_*(W2+.262),-.011,.1),cob,Bo,.003)
for z in(-.016,.445,-.42):box('sh',(2*W2,.255,.022),(0,.133,z+.005),wht,Bo,.003)
DO=[]
for s_ in(-1,1):
    e=empty('dr',(s_*(W2+.004),-.022,0),Bo);DO.append(e);box('d',(W2,.020,1.02),(-s_*W2/2,-.010,.08),cob,e,.003);box('pn',(W2-.10,.006,.86),(-s_*W2/2,-.021,.08),cobd,e,.002);ball('kb',.013,(-s_*(W2-.030),-.036,.10),brass,e,24);[box('st',(W2-.05,.050,.012),(-s_*W2/2,.026,z),cream,e,.002) for z in(-.2,.2)]
def doors(k):   # 0 shut .. 1 open
    for s_,e in zip((-1,1),DO):e.rotation_euler=(0,0,-s_*-1.95*k*1.0 if s_>0 else -1.95*k)
def jar(x,y,png,m,h=.17,r=.040,z=0):
    e=empty('jr',(x,y,z),Bo);o=lathe('j',spl([(0,.002),(r-.003,.002),(r,.008),(r,h-.02),(r*.86,h-.006),(r*.86,h)],4),glassm('jg','#ffffff',1.1,.03),(0,0,0),e,40);o.visible_shadow=False;lathe('in',spl([(0,.004),(r-.004,.004),(r-.002,.010),(r-.002,h*.68),(0,h*.70)],3),m,(0,0,0),e,40);lathe('ld',spl([(r*.92,h-.004),(r*.94,h+.012),(0,h+.016)],3),lem,(0,0,0),e,40)
    if png:cylpatch('lb',r+.0008,.80,h*.30,h*.30+.034,img('i'+png,png+'.png',.7),e)
    return e
jar(-.185,.12,'l_rice',mat('rice','#fff4dc',.8,bump=.9,scale=220),.185,.042);jar(-.215,.045,'l_jam',mat('jamr','#b3122a',.2,coat=.6),.085,.032);jar(.190,.13,'l_pasta',mat('pas','#f0b94a',.6,bump=1,scale=120),.215,.042)
tt=empty('tt',(.205,.045,0),Bo);lathe('t',spl([(0,0),(.034,0),(.035,.003),(.035,.080),(.036,.082),(.036,.100),(.030,.106),(0,.107)],3),cor,(0,0,0),tt,44);cylpatch('tl',.0357,.75,.024,.052,img('ite','l_tea.png',.7),tt)
for i,m in enumerate((lem,wht,cor,wht)):lathe('bw',spl([(0,.0),(.030,.0),(.034,.004),(.068,.040),(.070,.044),(.066,.042),(.030,.008),(0,.007)],3),m,(-.10,.13,-.405+i*.016),Bo,48)
for x,m in((.05,cor),(.135,lem)):lathe('cn',spl([(0,0),(.036,0),(.037,.002),(.036,.004),(.036,.096),(.037,.098),(.035,.100),(0,.098)],2),m,(x,.10,-.405),Bo,40)
for x in(-.12,-.02,.09):lathe('pl',spl([(0,0),(.034,0),(.036,.052),(.040,.054),(0,.055)],2),wht,(x,.13,.458),Bo,40)
B1=Bottle(Bo,(0,.075,0),False,TAGS);B2=Bottle(Bo,(-.082,.085,0),True,TAGS+[('t_cold',-.02,.172,-.05,.056,-.05,.0660)]);GE=Glass(Bo,(.104,.000,.0),True);B3=Bottle(Bo,(.022,.065,0),False,[('t_dad',.0,.184,.05,.052)])
L1=area('b1',(19.75,-1.0,.75),(20,.05,.15),9,.45,'#fff0d6');L2=area('b2',(20.55,-.9,.25),(20,.05,.15),4,.5,'#dfeaff');L3=area('b3',(20.0,.05,.43),(20,.10,.0),1.6,.20,'#ffd9a0')
def cup(first,t,k=9,rz=0):
    tree(B1.root,first);tree(B2.root,not first);tree(B3.root,not first);tree(GE.root,not first)
    B1.root.rotation_euler=(0,0,rz)
    if first:B1.show(ALL,t,9,.03+.25*math.exp(-1.6*max(0,t)))
    else:
        B2.show(ALL+['t_cold'],t,9,.02,True);f=min(1,max(0,k/.30));B3.root.location=(.022,.065-.03*(1-f),.40*(1-f)**1.6+(.010*abs(math.sin((k-.30)*20))*math.exp(-14*(k-.30)) if k>.30 else 0));B3.show(['t_dad'],t,9,.03+.5*math.exp(-3*max(0,k-.2)))
    L1.data.energy=9;L2.data.energy=4;world('#eef3ff',.42)
# ================================================================ C inside the fridge (x=40): shelf z=0
CC=setcol('C');Co=empty('C',(40,0,0));lin_=mat('liner','#eef6fc',.3,coat=.4);W3=.235
box('bk',(2*W3,.01,1.3),(0,.26,.1),lin_,Co,0)
for s_ in(-1,1):box('s',(.02,.30,1.3),(s_*(W3+.01),.11,.1),lin_,Co,.002);box('of',(.5,.05,1.8),(s_*(W3+.27),-.065,.1),lem,Co,.012)
glsh=mat('glsh','#cfe8f2',.08,coat=1)
for z in(-.008,.372,-.34):box('sh',(2*W3,.27,.006),(0,.12,z+.004),glsh,Co,.001);box('se',(2*W3,.008,.014),(0,-.018,z+.004),chrome,Co,.002)
mk=empty('mk',(-.135,.12,0),Co);box('m',(.074,.074,.180),(0,0,.09),wht,mk,.002);q=quad('mq',.072,.0926,img('milk','milk.png',.45),mk);q.location=(0,-.0375,.030);mesh('mt',[(-.037,-.037,.18),(.037,-.037,.18),(.037,.037,.18),(-.037,.037,.18),(-.037,0,.215),(.037,0,.215)],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],wht,mk,False);box('mc',(.074,.003,.022),(0,0,.222),wht,mk,.0005)
eg=empty('eg',(.140,.09,0),Co);box('eb',(.13,.10,.030),(0,0,.015),mat('egb','#8fb0c8',.95,bump=.6,scale=80),eg,.006);[ball('e',(.0205,.0205,.026),(-.042+.042*i,-.024+.046*j,.040),mat('egg%d'%((i+j)%2),('#e9b184','#f6d9bd')[(i+j)%2],.5,sss=.1),eg,24) for i in range(3) for j in range(2)]
lm=mat('lemn','#ffd21a',.4,bump=.25,scale=120,coat=.3);[ball('l',.028,(x,y,.026),lm,Co,28,lambda d:(d[0]*.034*(1+.10*abs(d[0])**8),d[1]*.026,d[2]*.026)) for x,y in((-.075,.17),(.075,.19))]
jm=empty('jm',(-.125,.03,0),Co);lathe('j',spl([(0,.002),(.028,.002),(.030,.007),(.030,.058),(.026,.064)],3),mat('jamr','#b3122a'),(0,0,0),jm,36);lathe('jl',[(.029,.062),(.029,.076),(0,.077)],cor,(0,0,0),jm,36);cylpatch('jb',.0306,.8,.016,.044,img('ijm2','l_jam.png',.7),jm)
tomm=mat('tom','#e8231a',.15,coat=.8);[ball('tm',(.026,.026,.022),(x,y,-.338+.022),tomm,Co,26) for x,y in((-.16,.05),(-.10,.03),(-.13,.11),(-.05,.08))]
for x,m in((-.14,lem),(.0,cor),(.14,wht)):box('tb',(.10,.08,.05),(x,.11,.405),m,Co,.008)
PST=quad('pst',.150,.0557,img('pstm','postit.png',.8),Co);PST.location=(.0,.03,.0);PST.rotation_euler=(-.22,.0,0)
B4=Bottle(Co,(0,.075,0),False,[('t_dad',.62,.186,.10,.050)],0,frost);DRP=empty('drp',(0,0,0),B4.root);random.seed(6);dm=mat('drop','#e8f6ff',.03,coat=1);B_(dm,'Alpha').default_value=.45
for _ in range(260):
    z=random.uniform(.008,.205);a=random.uniform(-1.6,1.6);r=next((p_[0]+(q_[0]-p_[0])*(z-p_[1])/(q_[1]-p_[1]+1e-9) for p_,q_ in zip(BP,BP[1:]) if p_[1]<=z<=q_[1]),.0445);s_=random.uniform(.0004,.0014);ball('dp',(s_,s_*.6,s_*1.2),(r*math.sin(a),-r*math.cos(a)-.0003,z),dm,DRP,8)
F1=area('c1',(40,-.02,.355),(40,.14,0),2.6,.24,'#cfeaff');F2=area('c2',(40.0,-1.1,.35),(40,.05,.12),6,.7,'#bfe0ff');F3=area('c3',(40,.10,-.02),(40,.12,-.3),1.2,.2,'#f2f9ff');F4=area('c4',(39.4,-.8,.5),(40,.05,.12),3,.3,'#ffffff')
def fridge(on,t,drops=False,y=.075,k=1.0):
    tree(B4.root,on);PST.hide_render=on
    if on:B4.show(['t_dad'],t,9,.02);tree(DRP,drops);B4.root.location=(0,y,0)
    F1.data.energy=2.6*k;F2.data.energy=6*k;F3.data.energy=1.2*k;F4.data.energy=3*k;world('#dcecff',.45*k)
