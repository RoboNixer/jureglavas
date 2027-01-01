# AUNTIE JEAN'S OWLS (metres). A midnight-blue room with white shelves and a walnut table | B front door with the giant (x=20) | P phone on a knitted blanket (x=80)
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE','CURVES'):o.hide_render=not v
#LIGHT
#FUR
exec(open('keys.py').read())
CA=setcol('A');RNG=random.Random(7)
def omat(name,colr,**k):return mat(name,colr,**k)
# ---- eyes: one ball, pupil and ring painted by direction, so turning the ball = looking
def eyemat(name,iris,glow=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');nm=N.new('ShaderNodeVectorMath');nm.operation='NORMALIZE';dt=N.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';dt.inputs[1].default_value=(0,-1,0);r=N.new('ShaderNodeValToRGB');L.new(tc.outputs['Object'],nm.inputs[0]);L.new(nm.outputs[0],dt.inputs[0]);L.new(dt.outputs['Value'],r.inputs[0])
    e=r.color_ramp;e.interpolation='LINEAR';e.elements[0].position=0;e.elements[0].color=lin('#2a1408');e.elements[1].position=1;e.elements[1].color=lin('#050507')
    for p,c in((.60,'#3a1c0a'),(.63,iris),(.86,iris),(.875,'#050507')):q=e.elements.new(p);q.color=lin(c)
    b=next(n for n in N if n.type=='BSDF_PRINCIPLED');L.new(r.outputs[0],b.inputs['Base Color']);L.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glow;b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=1;return m
EYM=[eyemat('ey%d'%i,c,.12) for i,c in enumerate(('#ffb400','#ff8a00','#ffe04a'))]
# ---- shared meshes of the owl, 1 m tall
def _me(o):me=o.data;bpy.data.objects.remove(o);return me
def _p(v):   # body profile: radius x, radius y at height v
    T=[(.0,.20,.18),(.03,.235,.21),(.15,.285,.255),(.32,.305,.272),(.50,.285,.255),(.66,.245,.225),(.76,.16,.15),(.80,.0,.0)];return np.interp(v,[i/7 for i in range(8)],[q[0] for q in T]),np.interp(v,[i/7 for i in range(8)],[q[1] for q in T]),np.interp(v,[i/7 for i in range(8)],[q[2] for q in T])
_TT=smoothT([(.0,.0,.0),(.0,.19,.17),(.02,.232,.208),(.15,.285,.255),(.32,.305,.272),(.50,.285,.255),(.66,.235,.215),(.76,.14,.13),(.79,.0,.0)],5)
def _bf(u,v):q=_TT[min(len(_TT)-1,int(round(v*(len(_TT)-1))))];a=2*pi*u+pi/2;return(q[1]*math.cos(a),q[2]*math.sin(a),q[0])
dm=mat('dummy','#888888')
ME={}
ME['body']=_me(grid('ob',_bf,56,len(_TT)-1,dm,uvf=lambda u,v:(u,_TT[min(len(_TT)-1,int(round(v*(len(_TT)-1))))][0]/.79)))
def _hd(d):x,y,z=d;f=1-.16*max(0,-y)**3;return(.315*x,.285*y*f,.250*z*(1+.05*abs(x)))
ME['head']=_me(ball('oh',1,(0,0,0),dm,seg=48,fn=_hd))
def _tuft(u,v):a=2*pi*u;r=(1-v)**.8;return(.075*r*math.cos(a)+.085*v,.050*r*math.sin(a)+.02*v,.0+.20*v)
ME['tuft']=_me(grid('ot',_tuft,20,8,dm))
def _disc(u,v):a=2*pi*u;r=v;x=.150*r*math.cos(a);z=.158*r*math.sin(a);return(x,-.022*math.sqrt(max(0,1-r*r))+.05*(x/.15)**2*.5,z)
ME['disc']=_me(grid('od',_disc,44,10,dm))
ME['eye']=_me(ball('oe',.082,(0,0,0),dm,seg=36))
def _lid(u,v):a=2*pi*u;t=v*pi/2;r=.0885;return(r*math.sin(t)*math.cos(a),r*math.sin(t)*math.sin(a),r*math.cos(t))
ME['lid']=_me(grid('ol',_lid,32,10,dm))
def _beak(u,v):a=2*pi*u;r=math.sin(pi*min(1,.12+.88*(1-v)))**.0*(1-v)**.75;return(.042*r*math.cos(a),-.055*math.sin(v*1.6)+.045*r*math.sin(a),-.085*v)
ME['beak']=_me(grid('ok',_beak,24,8,dm))
def _wing(d):x,y,z=d;return(.055*x,.155*y*(1-.25*z)+.02*z,.27*z*(1+.12*(z<0)*-z))
ME['wing']=_me(ball('ow',1,(0,0,0),dm,seg=32,fn=_wing))
ME['toe']=_me(ball('oo',(.034,.055,.028),(0,0,0),dm,seg=16))
def inst(k,m,parent,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
    o=bpy.data.objects.new('i_'+k,ME[k]);col.objects.link(o);o.parent=parent;o.location=loc;o.rotation_euler=rot;o.scale=sc;o.material_slots[0].link='OBJECT';o.material_slots[0].material=m;return o
COLS=dict(must=('#d99a1c','#fff0cf'),rust=('#c2491d','#ffe6c8'),cream=('#f1e4cc','#fffaf0'),teal=('#1f8a86','#e9f6e6'),brown=('#8a5630','#f2dcb8'),white=('#f7f3ea','#ffffff'),pink=('#ef8f8a','#fff0ea'),grey=('#9aa0a8','#f0f0ee'),green=('#6f9a3a','#f4f3cf'),red=('#c8202c','#fff0dc'),strp=('#f4ead6','#ffffff'),black=('#2b2b33','#f5e6cf'))
FIN=dict(glaze=dict(rough=.16,coat=.9),matt=dict(rough=.75),felt=dict(rough=.95,sheen=.6,bump=.25,scale=300))
def skin(c,fin):
    k='sk_%s_%s'%(c,fin)
    if k in MC:return MC[k],MC[k+'h'],MC[k+'d'],MC[k+'w']
    f=FIN[fin];m=img(k,'o_%s.png'%c,f['rough'],sheen=f.get('sheen',0));B_(m,'Coat Weight').default_value=f.get('coat',0);MC[k]=m;a,b=COLS[c];g=lambda q:'#%02x%02x%02x'%tuple(int(int(a[i:i+2],16)*q) for i in(1,3,5))
    MC[k+'h']=mat(k+'H',a,**f);MC[k+'d']=mat(k+'D',b,**f);MC[k+'w']=mat(k+'W',g(.80),**f);return MC[k],MC[k+'h'],MC[k+'d'],MC[k+'w']
def solid(k):   # one material all over: brass, wood, glass-like
    m={'brass':lambda:mat('obr','#d9a03c',.22,metal=1),'silver':lambda:mat('osi','#d8dde4',.18,metal=1),'wood':lambda:mat('owo','#a8683a',.55,bump=.04,scale=7,kind='wood',c2='#8a5026'),'stone':lambda:mat('ost','#a9a59c',.9,bump=.5,scale=90)}[k]();return m,m,m,m
beakm=mat('beakm','#f0a020',.35,coat=.5);OW=[]
class Owl:   # root on the surface it stands on, looks to -y
    def __init__(s,c='must',fin='glaze',h=.2,sc=(1,1,1),loc=(0,0,0),rz=0,tuft=1,acc=None,eye=0,parent=None,reg=True):
        s.home=V(loc);s.rz=rz;s.h=h;s.root=empty('owl',loc,parent);s.root.scale=(h*sc[0],h*sc[1],h*sc[2]);s.root.rotation_euler=(0,0,rz);s.sc=sc
        b,hm,dm_,w=solid(c) if c in('brass','silver','wood','stone') else skin(c,fin);s.m=(b,hm,dm_,w);s.metal=c in('brass','silver','wood','stone')
        s.bod=empty('bo',(0,0,0),s.root);inst('body',b,s.bod)
        for k in(-1,1):
            inst('wing',w,s.bod,(k*.285,.02,.36),(0,k*-.10,0))
            for q in(-1,0,1):inst('toe',beakm if not s.metal else b,s.bod,(k*.105+q*.046,-.235+.012*abs(q),.022),(0,0,q*.25))
        s.head=empty('he',(0,0,.68),s.bod);H=s.hh=empty('hh',(0,0,.11),s.head);inst('head',hm,H);s.ey=[];s.ld=[]
        for k in(-1,1):
            if tuft:inst('tuft',w if tuft==1 else hm,H,(k*.175,.0,.155),(.0,0,0),(k,1,1))
            inst('disc',dm_,H,(k*.128,-.243,.020),(.06,0,k*.20));e=inst('eye',EYM[eye],H,(k*.118,-.205,.022));s.ey.append(e);l=inst('lid',hm,H,(k*.118,-.205,.022));s.ld.append(l)
        inst('beak',beakm if not s.metal else w,H,(0,-.262,-.030));s.acc(acc,H) if acc else None
        s.ph=RNG.uniform(0,6.28);s.pose()
        if reg:OW.append(s)
    def acc(s,a,H):
        if a=='scarf':
            m=mat('scf'+s.m[1].name,RNG.choice(('#e2632c','#1f8a86','#f0b429','#c8202c')),.95,sheen=.5,bump=.6,scale=70);tube('sc',[(.235*math.cos(q),.215*math.sin(q),.0) for q in np.linspace(0,2*pi,25)[:-1]],.052,m,s.head,cyc=True);o=box('sce',(.085,.04,.26),(.13,-.245,-.15),m,s.head,.015);o.rotation_euler=(.10,-.12,0)
        if a=='hat':
            m=mat('hht'+s.m[1].name,RNG.choice(('#e2632c','#f7f3ea','#f0b429','#c8202c')),.95,sheen=.5,bump=.6,scale=60);lathe('ht',spl([(.272,.10),(.275,.15),(.24,.24),(.15,.33),(.0,.37)],5),m,(0,.01,0),H,40);tube('hb',[(.262*math.cos(q),.01+.245*math.sin(q),.115) for q in np.linspace(0,2*pi,25)[:-1]],.034,mat('hbw','#fff6e6',.95,sheen=.5,bump=.6,scale=60),H,cyc=True);ball('hp',.062,(0,.01,.40),mat('hbw','#fff6e6',.95),H,20)
        if a=='specs':
            m=mat('spx','#1b1b22',.25,coat=.6)
            for k in(-1,1):tube('sp',[(k*.128+.108*math.cos(q),-.300,.020+.108*math.sin(q)) for q in np.linspace(0,2*pi,25)[:-1]],.011,m,H,cyc=True)
            tube('sb',[(-.024,-.303,.03),(0,-.312,.045),(.024,-.303,.03)],.010,m,H)
        if a=='bow':
            m=mat('bwt'+s.m[1].name,RNG.choice(('#c8202c','#1c3a8c','#1f8a86')),.7,sheen=.4)
            for k in(-1,1):ball('bw',(.075,.03,.055),(k*.075,-.262,-.10),m,s.head,20)
            ball('bk',.03,(0,-.275,-.10),m,s.head,14)
        if a=='teapot':
            m=s.m[1];tube('hd',[(.28,.0,.50),(.44,.0,.50),(.50,.0,.34),(.42,0,.17),(.28,0,.14)],.035,m,s.bod);tube('spt',[(-.24,0,.24),(-.40,0,.30),(-.46,0,.46),(-.54,0,.54)],.045,m,s.bod);ball('kn',.05,(0,0,.27),beakm,H,18)
        if a=='candle':lathe('cn',[(.07,.2),(.07,.52),(.0,.53)],mat('wax','#fff3d8',.5,sss=.3),(0,0,0),H,24);s.fl=ball('fl',(.026,.026,.06),(0,0,.60),mat('flm','#ffb648',.5,emit=18),H,14)
        if a=='shade':
            m=mat('shd','#ff9a6a',.8,emit=0);NP=72;vs=[];T=[(.30,.16),(.18,.56)]
            for r_,z_ in T:vs+=[((r_*(1+(.05 if j%2 else 0)))*math.cos(2*pi*j/NP),(r_*(1+(.05 if j%2 else 0)))*math.sin(2*pi*j/NP),z_) for j in range(NP)]
            s.shade=mesh('sh',vs,[(j,(j+1)%NP,NP+(j+1)%NP,NP+j) for j in range(NP)],m,H,False);s.shm=m
    def pose(s,turn=0,nod=0,roll=0,gz=(0,0),lid=.06,hop=0,sq=0,brow=0):   # lid 0 open .. 1 shut; gz = where the eyes go (right, up)
        s.head.rotation_euler=(nod,roll,turn);s.root.location=s.home+V((0,0,hop));k=s.h;s.root.scale=(k*s.sc[0]*(1+sq*.5),k*s.sc[1]*(1+sq*.5),k*s.sc[2]*(1-sq))
        for q,(e,l) in enumerate(zip(s.ey,s.ld)):
            e.rotation_euler=(-gz[1],0,gz[0]);l.hide_render=lid<=.01 or s.vis==0;l.rotation_euler=(-.72+2.22*min(1,lid),brow*(1 if q else -1),0)
    vis=1
    def show(s,v):
        if s.vis!=v:
            s.vis=v;tree(s.root,bool(v))
# ---- the room
wp=img('wp_','wp.png',.9);ww=mat('ww','#f3efe6',.35,coat=.3);flm=img('flm_','planks.png',.35);wal=img('wal_','walnut.png',.28);B_(wal,'Coat Weight').default_value=.5
def pl(n,w,h,m,loc,rot,su,sv,parent=None):
    o=grid(n,lambda u,v:((u-.5)*w,(v-.5)*h,0),1,1,m,parent,lambda u,v:(u*su,v*sv));o.location=loc;o.rotation_euler=rot;return o
pl('wall',5,3.4,wp,(0,0,1.7),(pi/2,0,0),10,6.8);pl('floor',5,5,flm,(0,-2.2,0),(0,0,0),4,4);box('skb',(5,.03,.14),(0,-.015,.07),ww,None,.004)
SX=.80;SZ=[.70,1.06,1.42,1.78,2.14];DP=.30
box('cab',(2*SX+.06,DP+.06,.68),(0,-(DP+.06)/2,.34),ww,None,.006);box('ctop',(2*SX+.12,DP+.10,.03),(0,-(DP+.10)/2,.685),ww,None,.008)
for k in(-1,1):
    box('cd',(SX-.05,.02,.54),(k*SX/2,-DP-.07,.36),ww,None,.006);box('cdi',(SX-.19,.01,.40),(k*SX/2,-DP-.084,.36),mat('ww2','#e6e0d4',.4,coat=.3),None,.01);ball('kb',.016,(k*.06,-DP-.10,.40),brass,None,20);box('up',(.035,DP,1.86),(k*SX,-DP/2,.70+.93),ww,None,.004)
for z in SZ[1:]:box('sh',(2*SX,DP,.026),(0,-DP/2,z-.013),ww,None,.004)
box('crn',(2*SX+.14,DP+.06,.07),(0,-DP/2-.02,2.55),ww,None,.014)
# warm little lamps under every shelf
SL=[area('sl%d'%i,(0,-.27,z+.315),(0,-.10,z),.9,.06,'#ffc98a') for i,z in enumerate(SZ)]
for l in SL:l.data.shape='RECTANGLE';l.data.size=1.45;l.data.size_y=.04;l.visible_glossy=False
# things that lived there before the owls
LIFE=empty('life')
def books(x,z,n,sd,lean=0):
    r=random.Random(sd)
    for i in range(n):w=r.uniform(.022,.045);h=r.uniform(.18,.25);box('bk',(w*.94,.16,h),(x+w/2,-.14,z+h/2),mat('bk%d'%r.randrange(6),('#c2491d','#e9b23a','#1f8a86','#f1e4cc','#ef8f8a','#7f9fd0')[r.randrange(6)],.6),LIFE,.003);x+=w
    return x
books(-.72,SZ[1],8,1);books(.20,SZ[1],7,2);books(-.30,SZ[3],9,3);books(.35,SZ[2],6,4)
lathe('vas',spl([(.03,0),(.065,.03),(.075,.10),(.035,.17),(.045,.20)],5),mat('vsm','#ef8f8a',.3,coat=.6),(-.50,-.14,SZ[2]),LIFE)
for k in range(9):a=k*.7;tube('stm',[(-.50,-.14,SZ[2]+.18),(-.50+.05*math.cos(a),-.14+.03*math.sin(a),SZ[2]+.24),(-.50+.10*math.cos(a),-.14+.05*math.sin(a),SZ[2]+.28)],.0025,mat('stg','#5d7f3a',.7),LIFE);ball('blm',.020,(-.50+.10*math.cos(a),-.14+.05*math.sin(a),SZ[2]+.285),mat('blc','#fff4e0',.7),LIFE,12)
# walnut table in front
TB=empty('tb',(0,-1.25,0));TZ=.50
grid('tt',lambda u,v:(.46*(v if v<1 else 1)*math.cos(2*pi*u),.38*v*math.sin(2*pi*u),TZ),72,6,wal,TB,lambda u,v:(.5+.5*v*math.cos(2*pi*u),.5+.45*v*math.sin(2*pi*u)))
tube('te',[(.455*math.cos(a),.375*math.sin(a),TZ-.014) for a in np.linspace(0,2*pi,61)[:-1]],.015,wal,TB,cyc=True)
for a in(.8,2.3,4,5.5):tube('tl',[(.26*math.cos(a),.22*math.sin(a),TZ-.02),(.36*math.cos(a),.30*math.sin(a),0)],.017,wal,TB)
pl('rug',2.4,1.5,mat('rugm','#c2491d',.98,sheen=.5,bump=.8,scale=160),(0,-1.25,.006),(0,0,0),1,1)
# ---- the collection: five shelves
random.seed(11);SHELF=[]
pool=[('rust','glaze',None,1),('white','glaze',None,1),('teal','glaze','bow',1),('brass',0,None,1),('pink','matt',None,2),('must','felt','scarf',1),('black','glaze',None,1),('cream','matt','hat',0),('grey','glaze','specs',1),('red','glaze',None,1),('wood',0,None,1),('green','glaze','teapot',1),('strp','felt',None,2),('brown','matt','candle',1),('silver',0,None,1),('white','glaze','teapot',0),('rust','felt','hat',1),('teal','matt',None,0),('must','glaze',None,2),('pink','glaze','bow',1),('cream','glaze',None,1),('stone',0,None,1),('black','felt','scarf',0),('green','matt',None,1),('red','felt','specs',2)]
q=0
for r_ in range(5):
    x=-SX+.10;row=[];back=[]
    while x<SX-.09:
        c,f,a,tf=pool[(q*7+r_*3)%len(pool)];big=RNG.uniform(.17,.255) if a!='candle' else .19
        if a=='hat':big=min(big,.21)
        w=big*.33*RNG.uniform(.94,1.0);sx=RNG.uniform(.9,1.1);x+=w*sx
        if x>SX-.06:break
        row.append(Owl(c,f or 'glaze',big,(sx,1,RNG.uniform(.95,1.08)),(x,-.165+RNG.uniform(-.02,.02),SZ[r_]),RNG.uniform(-.16,.16),tf,a,RNG.randrange(3)));x+=w*sx+RNG.uniform(-.004,.012);q+=1
    for k in range(7):   # small ones at the front edge
        xx=-SX+.13+k*(2*SX-.26)/6+RNG.uniform(-.05,.05)
        if RNG.random()<.55:c,f,a,tf=pool[(q*5+1)%len(pool)];row.append(Owl(c,f or 'glaze',RNG.uniform(.075,.105),(1.05,1,1),(xx,-.262,SZ[r_]),RNG.uniform(-.2,.2),tf,None,RNG.randrange(3)));q+=1
    SHELF+=row
TOP=[Owl('must','matt',.24,(1,1,1),(-.55,-.15,2.585),.1,1,None,0),Owl('teal','glaze',.19,(1.1,1,1),(.10,-.15,2.585),-.1,1,'hat',1),Owl('white','glaze',.26,(1,1,1),(.52,-.15,2.585),-.1,0,None,2)];SHELF+=TOP
# ---- heroes on the table
def mug(parent):   # the first owl: a mug of tea with an owl's face
    e=empty('mug',(0,0,0),parent);b,hm,dm_,w=skin('must','glaze');R_=.047;H_=.105
    P=spl([(.030,.0),(.042,.004),(.047,.022),(.0475,.07),(.0465,H_),(.0435,H_+.001),(.0425,.08),(.040,.012),(.0,.010)],5)
    grid('mb',lambda u,v:(lambda q:(q[0]*math.cos(2*pi*u+pi/2),q[0]*math.sin(2*pi*u+pi/2),q[1]))(P[int(round(v*(len(P)-1)))]),64,len(P)-1,hm,e)
    k=.155;F_=empty('mf',(0,0,0),e);eyes=[]
    for s in(-1,1):
        for o in(inst('disc',dm_,F_,(s*.0195,-.0435,.073),(0,0,s*.42),(k,k,k)),inst('wing',w,F_,(s*.0465,-.006,.045),(0,s*-.06,0),(k*.8,k,k*.9)),inst('tuft',hm,F_,(s*.033,-.024,H_-.006),(0,0,0),(s*k*1.1,k,k*1.1))):pass
        y=inst('eye',EYM[0],F_,(s*.0195,-.0385,.073),(0,0,0),(k,k,k));eyes.append(y)
    inst('beak',beakm,F_,(0,-.0505,.066),(0,0,0),(k,k,k))
    for j in range(3):
        for i in range(-1,2):
            x=(i+(.5 if j%2 else 0))*.016
            if abs(x)<.022:y=-math.sqrt(.0478**2-x*x)-.0002;z=.046-j*.011;tube('vv',[(x-.005,y,z+.003),(x,y-.0004,z-.003),(x+.005,y,z+.003)],.0011,mat('vvm','#7d3206',.4),F_,res=2)
    tube('mh',[(.045,0,.084),(.068,0,.088),(.080,0,.060),(.070,0,.030),(.044,0,.026)],.0065,hm,e);lathe('tea',[(0,.092),(.0425,.092)],mat('team','#a8531a',.06,coat=1),(0,0,0),e,40);return e,eyes
TBL=empty('tbl',(0,-1.25,TZ))
MUG,MEY=mug(TBL)
def standcard(png,w,parent):   # a folded card that stands
    e=empty('cd',(0,0,0),parent);h=w*.7;m=img('m_'+png,png+'.png',.85);o=quad('cf',w,h,m,e);o.rotation_euler=(-.20,0,0);b=quad('cb',w,h,mat('cbk','#efe6d4',.9),e);b.location=(0,h*math.sin(.2)*2,0);b.rotation_euler=(.20,0,0);return e
CD={k:standcard('cd_'+k,w,TBL) for k,w in(('jan',.17),('feb',.17),('apr',.17),('jul',.17),('oct',.17))}
BET=Owl('rust','glaze',.215,(1.05,1,1),(0,0,0),0,1,'bow',1,TBL,False);BET.par=1
LMP=Owl('teal','glaze',.25,(1,1,1),(0,0,0),0,1,'shade',2,TBL,False)
LPL=bpy.data.lights.new('lpl','POINT');LPL.color=lin('#ffc27a')[:3];LPL.shadow_soft_size=.03;LPO=link(bpy.data.objects.new('lpl',LPL),LMP.hh);LPO.location=(0,0,.36)
NEW=[Owl('red','glaze',.20,(1.05,1,1),(0,0,0),0,1,'hat',1,TBL,False),Owl('white','glaze',.20,(1,1,1),(0,0,0),0,0,'bow',0,TBL,False)]
# ---- parcels
kraft=mat('kraft','#c08a52',.85,bump=.10,scale=200);kin=mat('krin','#d9b07c',.9);tape=mat('tape','#e7c98f',.25,coat=.5);tis=mat('tis','#fbf3ea',.9,sheen=.3)
class Parcel:
    def __init__(s,w,d,h,parent,lab=True,tissue=False):
        s.w,s.d,s.hh=w,d,h;s.e=empty('par',(0,0,0),parent);t=.004
        for a,l in(((w,d,t),(0,0,t/2)),((w,t,h),(0,-d/2,h/2)),((w,t,h),(0,d/2,h/2)),((t,d,h),(-w/2,0,h/2)),((t,d,h),(w/2,0,h/2))):box('pw',a,l,kraft,s.e,.001)
        box('pt',(.04,.001,h*.30),(0,-d/2-t/2-.0008,h*.85),tape,s.e,0)
        if lab:
            q=min(w*.66,h*.66/.633);o=quad('lb',q,q*.633,img('lab','label.png',.8),s.e);o.location=(w*.0,-d/2-t/2-.0016,h*.10);o.rotation_euler=(0,.03,0)
        s.f=[]
        for k in(-1,1):p=empty('fl',(k*w/2,0,h),s.e);box('fp',(w/2,d,t*.8),(-k*w/4,0,0),kraft,p,.001);box('ft',(.022,d,.001),(-k*(w/2-.011),0,t*.5),tape,p,0);s.f.append((k,p))
        if tissue:
            r=random.Random(3)
            for i in range(26):o=ball('ts',(.022,.018,.012),(r.uniform(-w*.36,w*.36),r.uniform(-d*.36,d*.36),h*.52+r.uniform(0,.008)),tis,s.e,10,fn=lambda v_,r=r:(v_[0]*.024*r.uniform(.7,1.3),v_[1]*.02*r.uniform(.7,1.3),v_[2]*.012*r.uniform(.6,1.5)));o.rotation_euler=(0,0,r.uniform(0,6))
    def open(s,a):   # 0 shut .. 1 open
        for k,p in s.f:p.rotation_euler=(0,k*(-2.35*a),0) if False else (0,k*2.35*a,0)
PB=Parcel(.25,.22,.20,TBL);PS=Parcel(.13,.11,.06,TBL,False,True);PN=[Parcel(.24,.21,.20,TBL),Parcel(.24,.21,.20,TBL)]
# the card at Christmas
CX=empty('cx',(0,0,0),TBL);o=quad('cxf',.20,.14,img('m_xm','cd_xm.png',.85),CX,True);box('cxb',(.20,.14,.0012),(0,0,-.0009),mat('cbk','#efe6d4',.9),CX,0)
XM=empty('xm',(0,0,0),TBL);random.seed(5)
def sprig(x,y,rz,L=.16):
    e=empty('sp',(x,y,.006),XM);e.rotation_euler=(0,0,rz);tube('s',[(0,0,0),(L*.5,.004,.004),(L,0,.002)],.002,mat('bark','#5a3c22',.9),e);v=[];f=[]
    for i in range(620):
        t=random.random();a=random.uniform(0,2*pi);b=V((t*L,0,.003));d=V((.55,math.cos(a),.55*abs(math.sin(a)))).normalized()*random.uniform(.020,.030);n=d.cross(V((0,0,1))).normalized()*.0013;k=len(v);v+=[b-n,b+n,b+d];f.append((k,k+1,k+2))
    mesh('ndl',v,f,mat('ndl','#2c6b3c',.6),e,False)
for x,y,a in((-.30,.05,.5),(-.27,-.12,-.3),(.14,.15,.4),(.13,-.13,-.25),(-.25,.17,.1),(.17,.02,.05)):sprig(x,y,a)
for x,y,c in((-.17,.10,'#c8202c'),(.20,.055,'#d9a03c'),(-.18,-.05,'#d9a03c'),(.16,-.085,'#c8202c')):ball('bb',.022,(x,y,.022),mat('bb'+c,c,.12,metal=.6,coat=1),XM,24)
# ---- the clock
CK=empty('ck',(0,-.33,1.50));CKO=Owl('brown','matt',.34,(1,.8,1),(0,0,0),0,1,None,0,CK,False)
ck=empty('ckd',(0,-.232,.30),CKO.bod);lathe('ckr',[(0,0),(.20,0),(.215,.02),(.20,.05),(.19,.052)],brass,(0,0,0),ck,48);ck.rotation_euler=(pi/2,0,0)
CKF=grid('ckf',lambda u,v:(.19*v*math.cos(2*pi*u),.19*v*math.sin(2*pi*u),.046),48,2,img('dialm','dial.png',.5),ck,lambda u,v:(.5+.485*v*math.cos(2*pi*u),.5+.485*v*math.sin(2*pi*u)))
HAH=empty('hh_',(0,0,.050),ck);box('h1',(.016,.10,.004),(0,.045,0),blk,HAH,0);HAM=empty('hm_',(0,0,.056),ck);box('h2',(.011,.16,.004),(0,.072,0),blk,HAM,0)
PEN=empty('pen',(0,.05,.02),CKO.root);tube('pr',[(0,0,0),(0,0,-.42)],.010,brass,PEN);lathe('pd',spl([(0,-.02),(.085,0),(0,.02)],4),brass,(0,0,-.46),PEN).rotation_euler=(pi/2,0,0)
def clockhands(h):HAH.rotation_euler=(0,0,-h/12*2*pi);HAM.rotation_euler=(0,0,-(h%1)*2*pi)
# ---- the giant: real feathers of wool
GM=furmat('gfur','#6a3f1e','#e8b878');GW=furmat('gfurw','#e6cfa8','#fffaf0');GD=furmat('gfurd','#3a2110','#9a6232')
class Giant:
    def __init__(s,parent,H=1.62,q=1.0):
        s.H=H;s.root=empty('gi',(0,0,0),parent);s.bod=empty('gb',(0,0,0),s.root);s.sk=skb=mat('gsk','#a8703c',.95);k=H
        E=[((0,0,.20*k),(.255*k,.225*k,.19*k)),((0,0,.38*k),(.275*k,.24*k,.25*k)),((0,0,.56*k),(.235*k,.21*k,.18*k))]
        for c,r in E:ball('g',r,c,skb,s.bod,40)
        fl=lambda p:(p[0]*.6,p[1]*.3,-1.0)
        belly=lambda P:(P[:,1]<-.02*k)&(np.abs(P[:,0])<.165*k*np.sqrt(np.clip(1-((P[:,2]-.36*k)/(.33*k))**2,0,1)))
        fur('gb1',E,int(26000*q),.075*k*.62,fl,GM,s.bod,2,.34,.006,.75,drop=.35,r=.0013,keep=lambda P:~belly(P)&(P[:,2]>.03*k));fur('gb2',E,int(26000*q),.060*k*.62,fl,GW,s.bod,3,.30,.005,.75,drop=.35,r=.0013,keep=lambda P:belly(P)&(P[:,2]>.03*k))
        s.head=empty('gh',(0,0,.68*k),s.bod);h=s.hh=empty('ghh',(0,0,.10*k),s.head);HE=[((0,0,0),(.27*k,.235*k,.20*k))];ball('ghb',HE[0][1],(0,0,0),skb,h,40)
        face=lambda P:P[:,1]>-.11*k
        fur('gh1',HE,int(20000*q),.050*k*.62,lambda p:(p[0]*1.2,.5,-.35),GM,h,4,.42,.005,.7,drop=.2,r=.0013,keep=face);s.ey=[];s.ld=[]
        for i in(-1,1):
            DE=[((i*.108*k,-.165*k,.018*k),(.125*k,.055*k,.132*k))]
            ball('gd',DE[0][1],DE[0][0],mat('gdk','#f3e2c2',.95),h,32);cx,cz=DE[0][0][0],DE[0][0][2]
            fur('gd1',DE,int(7000*q),.040*k*.6,lambda p,cx=cx,cz=cz:(p[0]-cx,-.02,p[2]-cz),GW,h,6+i,.25,.003,.6,drop=.05,r=.0011,keep=lambda P,cx=cx,cz=cz:(P[:,1]<-.17*k)&(np.hypot(P[:,0]-cx,P[:,2]-cz)>.062*k))
            TE=[((i*(.17+.012*j)*k,0,(.15+.038*j)*k),((.055-.009*j)*k,(.045-.007*j)*k,.035*k)) for j in range(4)];fur('gt',TE,int(3600*q),.075*k*.62,(i*.45,0,1.0),GD,h,9+i,.18,.004,.85,drop=0,r=.0013)
            e=inst('eye',EYM[1],h,(i*.108*k,-.205*k,.020*k),(0,0,0),(k*.98,)*3);s.ey.append(e);s.ld.append(inst('lid',mat('glid','#8a5226',.9,sheen=.4),h,(i*.108*k,-.205*k,.020*k),(0,0,0),(k*.98,)*3))
            WE=[((i*.262*k,.02*k,.38*k),(.045*k,.14*k,.24*k))];ball('gw',WE[0][1],WE[0][0],skb,s.bod,24);fur('gw1',WE,int(8000*q),.085*k*.6,fl,GD,s.bod,12+i,.25,.006,.8,drop=.4,r=.0014)
            for j in(-1,0,1):ball('gto',(.040*k,.075*k,.034*k),((i*.11+j*.052)*k,-.20*k,.026*k),mat('gtoe','#e0922a',.6),s.bod,20)
        o=inst('beak',beakm,h,(0,-.232*k,-.035*k),(0,0,0),(k*1.15,)*3);s.pose()
    def pose(s,turn=0,nod=0,roll=0,gz=(0,0),lid=.06,sqx=1,sqz=1,brow=0):
        s.head.rotation_euler=(nod,roll,turn);s.bod.scale=(sqx,1,sqz)
        for q,(e,l) in enumerate(zip(s.ey,s.ld)):e.rotation_euler=(-gz[1],0,gz[0]);l.hide_render=lid<=.01;l.rotation_euler=(-.95+2.45*min(1,lid),brow*(1 if q else -1),0)
GIA=Giant(None,1.55);GIA.root.location=(.68,-.66,0);GIA.root.rotation_euler=(0,0,-.16)
# phone that leans on the mug
PHA,SCA=phone(['l0','l1','r0','r1'],TBL);PST=empty('pst',(0,0,0),TBL);PHA.parent=PST
# ================================================================== B the front door
CB=setcol('B');GA=empty('ga',(20,0,0));OW_=.90;OH=2.02
wy=mat('hallw','#e9b23a',.9)
box('wl',(1.6,.12,3),(-OW_/2-.8,0,1.5),wy,GA,0);box('wr',(1.6,.12,3),(OW_/2+.8,0,1.5),wy,GA,0);box('wt',(OW_,.12,1.0),(0,0,OH+.5),wy,GA,0)
for k in(-1,1):box('ar',(.09,.17,OH),(k*(OW_/2+.045),0,OH/2),ww,GA,.008)
box('at',(OW_+.18,.17,.09),(0,0,OH+.045),ww,GA,.008);pl('fl2',4,4,flm,(20,-2,0),(0,0,0),3.3,3.3);box('stp',(1.3,1.6,.05),(0,.9,-.03),mat('stn','#b9b0a6',.9,bump=.3,scale=40),GA,.01)
DO=empty('do',(-OW_/2,.05,0),GA);box('drl',(OW_,.045,OH),(OW_/2,0,OH/2),mat('dred','#c8202c',.25,coat=.7),DO,.006);DO.rotation_euler=(0,0,1.75)
box('mat',(.8,.42,.02),(0,-.40,.01),mat('mtt','#7a5634',.98,bump=1,scale=260),GA,.006)
box('dad',(1.4,.02,.95),(-OW_/2-.79,-.07,.475),ww,GA,0);box('dad',(1.4,.02,.95),(OW_/2+.79,-.07,.475),ww,GA,0);box('dar',(1.4,.04,.04),(-OW_/2-.79,-.08,.96),ww,GA,.006);box('dar',(1.4,.04,.04),(OW_/2+.79,-.08,.96),ww,GA,.006)
BO=[Owl('white','glaze',.30,(1,1,1),(-.66,-.30,0),.35,1,'bow',0,GA,False),Owl('teal','glaze',.24,(1,1,1),(.64,-.34,0),-.35,1,'hat',1,GA,False)]
bd=quad('bd',5.0,5.0*16/9*.62,screenm('street.png',1.15),GA);bd.location=(0,3.4,-1.35)
GIB=Giant(GA,1.42,1.0)
GT=empty('gt',(0,-.38,.81),GIB.bod);o=quad('gtc',.50,.35,img('m_cd_oct2','cd_oct.png',.85),GT);o.location=(0,0,-.33);o.rotation_euler=(-.10,.04,0)
for k in(-1,1):tube('gts',[(k*.15,.0,-.005),(k*.20,.03,.10),(k*.26,.16,.20)],.005,mat('rib','#c8202c',.5),GT)
# two men: only boots, trouser legs and gloves can be seen
MEN=[]
for i,(c,b_) in enumerate((('#2a4f9a','#8a5a2a'),('#3f6b4a','#3a2a20'))):
    for k in(-1,1):
        e=empty('lg',(0,0,0),GA);m=mat('tr'+c,c,.9,sheen=.2,bump=.2,scale=300);bm=mat('bt'+b_,b_,.5,coat=.3,bump=.15,scale=80)
        grid('tl',lambda u,v:((.075+.012*v+.004*math.sin(v*40))*math.cos(2*pi*u),(.080+.014*v)*math.sin(2*pi*u),.10+.75*v),28,24,m,e);ball('bt',(.058,.135,.062),(0,-.055,.055),bm,e,24);ball('bt2',(.060,.070,.085),(0,.015,.09),bm,e,20);box('so',(.112,.27,.022),(0,-.045,.011),mat('sol','#e9dcc0',.8),e,.008);MEN.append((i,k,e))
GLV=[]
for i,(c,) in enumerate((('#f0702a',),('#3fa0c8',))):
    for z in(0,):
        e=empty('gv',(0,0,0),GA);e.scale=(2.0,)*3;m=mat('gl'+c,c,.85,bump=.3,scale=200)
        ball('pm',(.030,.050,.060),(0,0,0),m,e,20)
        for j in range(4):o=ball('fg',(.050,.017,.0165),(0,-.030,.048-.032*j),m,e,16);o.rotation_euler=(0,0,.0)
        o=ball('th',(.018,.040,.018),(0,-.01,.072),m,e,14);GLV.append(e)
LV_=[mesh('lf',[(-.03,0,0),(0,-.022,.004),(.035,0,0),(0,.022,.004)],[(0,1,2,3)],mat('lv%d'%(i%3),('#e8892a','#d9571d','#f2b53a')[i%3],.8),GA,False) for i in range(26)]
# ================================================================== P the phone
CP=setcol('P');PA=empty('pa',(80,0,0));PH,SCR=phone(KEYS,PA)
km=img('knt','knit.png',.95,sx=9,sy=14,sheen=.4);N_,L_2=nodes(km);ti=N_.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(os.path.abspath('knit_h.png'));ti.image.colorspace_settings.name='Non-Color';mp=next(n for n in N_ if n.type=='MAPPING');L_2.new(mp.outputs[0],ti.inputs['Vector']);bp=N_.new('ShaderNodeBump');bp.inputs['Distance'].default_value=.004;L_2.new(ti.outputs[0],bp.inputs['Height']);L_2.new(bp.outputs[0],B_(km,'Normal'))
pl('bed',.8,1.2,km,(80,0,-.002),(0,0,0),1,1)
PO=[Owl('red','glaze',.031,(1,1,1),(-.062,.088,0),0,1,None,0,PA,False),Owl('teal','glaze',.075,(1,1,1),(.064,-.060,0),0,1,None,1,PA,False)]
for o in PO:o.root.rotation_euler=(-1.0,0,0)
