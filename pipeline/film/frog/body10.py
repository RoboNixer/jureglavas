# FROG GREEN (metres). A nursery: back wall y=0, side walls x=+-1.4, floor z=0, camera from -y | C night shelf with the phone | D dust sheet with the phone | E ticket on wood
GRN='#69ba34';
def nodes(m):return m.node_tree.nodes,m.node_tree.links
def woodm(name,c,ax='z',k=1.0,rough=.42,coat=.2,lo=.72):   # long grain along ax
    m=mat(name,c,rough,coat=coat);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');s={'x':(1.6,38,38),'y':(38,1.6,38),'z':(38,38,1.6)}[ax];mp.inputs['Scale'].default_value=tuple(q*k for q in s);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;t.inputs['Detail'].default_value=5;t.inputs['Distortion'].default_value=.6;r=N.new('ShaderNodeValToRGB');q=lin(c);r.color_ramp.elements[0].position=.36;r.color_ramp.elements[0].color=tuple(v*lo for v in q[:3])+(1,);r.color_ramp.elements[1].position=.60;r.color_ramp.elements[1].color=q
    L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);f=t.outputs[0];L.new(f,r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
# ------------------------------------------------------------------ PAINT: a wall that can really be painted (mask picture, new one on every change)
PX=400
class Wall:
    def __init__(s,n,w,h,loc,rz,parent=None):
        s.n,s.w,s.h=n,w,h;s.W,s.H=int(w*PX),int(h*PX);s.k=0;m=bpy.data.materials.new('wall'+n);m.use_nodes=True;s.m=m;N,L=nodes(m)
        s.ti=N.new('ShaderNodeTexImage');s.ti.extension='CLIP';s.ti.interpolation='Linear';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('#fbf8f1');s.gc=mx.inputs[7];s.gc.default_value=lin(GRN);sp=N.new('ShaderNodeSeparateColor');L.new(s.ti.outputs[0],sp.inputs[0]);L.new(sp.outputs[0],mx.inputs[0])
        tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(26,26,1.8);ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=1;ns.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],ns.inputs['Vector']);hs=N.new('ShaderNodeHueSaturation');mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.94;mr.inputs[4].default_value=1.05;L.new(ns.outputs[0],mr.inputs[0]);sm_=N.new('ShaderNodeMix');sm_.data_type='FLOAT';sm_.inputs[2].default_value=1.0;L.new(sp.outputs[0],sm_.inputs[0]);L.new(mr.outputs[0],sm_.inputs[3]);L.new(sm_.outputs[0],hs.inputs['Value']);L.new(mx.outputs[2],hs.inputs['Color']);L.new(hs.outputs[0],B_(m,'Base Color'))
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=170;n2.inputs['Detail'].default_value=2;L.new(tc.outputs['Object'],n2.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';L.new(sp.outputs[0],ad.inputs[0]);ad.inputs[1].default_value=.9;L.new(n2.outputs[0],ad.inputs[2]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.32;bp.inputs['Distance'].default_value=.004;L.new(ad.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],B_(m,'Normal'))
        rr=N.new('ShaderNodeMapRange');rr.inputs[3].default_value=.85;s.wet=rr.inputs[4];s.wet.default_value=.55;L.new(sp.outputs[0],rr.inputs[0]);L.new(rr.outputs[0],B_(m,'Roughness'));B_(m,'Specular IOR Level').default_value=.35
        s.o=quad('w'+n,w,h,m,parent);s.o.location=loc;s.o.rotation_euler=(0,0,rz);r=np.random.default_rng(len(n)*7+ord(n[0]));a=r.normal(size=(s.H,s.W)).astype('f4');s.sp=cv2.GaussianBlur(a,(0,0),sigmaX=1.6,sigmaY=11);s.sp/=s.sp.std();b=cv2.GaussianBlur(r.normal(size=(s.H//4+1,s.W//4+1)).astype('f4'),(0,0),1.8);b=cv2.resize(b,(s.W,s.H));s.ed=b/b.std();s.base=np.zeros((s.H,s.W),'f4');s.set(s.base)
    def set(s,M):   # M: 0..1 how often the roller went over it (0, 1, 2 ...)
        c=cv2.GaussianBlur(np.minimum(M,3),(0,0),2.2);v=np.clip((c-.45+.10*s.ed-.055*s.sp*(c<1.6))*6+.5,0,1);v=np.where(c<.12,0,np.where(c>1.92,1,v));im=bpy.data.images.new(f'm{s.n}{s.k}',s.W,s.H,float_buffer=False);im.colorspace_settings.name='Non-Color';s.k+=1;a=np.ones((s.H,s.W,4),'f4');a[...,:3]=v[::-1,:,None];im.pixels.foreach_set(a.reshape(-1));im.update();old=s.ti.image;s.ti.image=im
        if old:bpy.data.images.remove(old)
    def px(s,x,z):return (x+s.w/2)*PX,(s.h-z)*PX
def track(P,L):   # the first L metres of a path -> points
    o=[P[0]]
    for a,b in zip(P,P[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        if L<=d:o.append((a[0]+(b[0]-a[0])*L/max(d,1e-6),a[1]+(b[1]-a[1])*L/max(d,1e-6)));return o
        L-=d;o.append(b)
    return o
def plen(P):return sum(math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(P,P[1:]))
def stripe(M,w,P,wd,add=1.0):   # every vertical stroke = a rectangle as wide as the roller
    for a,b in zip(P,P[1:]):
        q=np.zeros_like(M);x0,x1=min(a[0],b[0])-wd/2,max(a[0],b[0])+wd/2;z0,z1=min(a[1],b[1])-.012,max(a[1],b[1])+.012;p,r=w.px(x0,z1),w.px(x1,z0);cv2.rectangle(q,(int(p[0]),int(p[1])),(int(r[0]),int(r[1])),1.0,-1);M+=q*add
    return M
SQ=(0,1.42,.40)   # centre x, centre z, size
def square():
    M=np.zeros_like(WB.base);h=SQ[2]/2
    for i,x in enumerate((-.10,.0,.10)):stripe(M,WB,[(SQ[0]+x,SQ[1]-h+(.008,-.006,.004)[i]),(SQ[0]+x,SQ[1]+h+(-.004,.007,-.008)[i])],.20,.9)
    return M
# ------------------------------------------------------------------ A the room
CA=setcol('A');RM=empty('rm')
WB=Wall('B',2.8,2.5,(0,0,0),0,RM);WL=Wall('L',3.6,2.5,(-1.4,-1.8,0),pi/2,RM);WR=Wall('R',3.6,2.5,(1.4,-1.8,0),-pi/2,RM)
crm=mat('crm','#fdfaf3',.38,coat=.2);oakm=[woodm('oak%d'%i,c,'y',.8,.38,.2,.80) for i,c in enumerate(('#e2b987','#dcb07c','#e8c494'))]
SHD=[]
for o in(box('ce',(2.8,3.6,.06),(0,-1.8,2.53),mat('ceil','#fbf7ef',.9),RM,0),box('c1',(2.8,.045,.05),(0,-.02,2.475),crm,RM,.012),WL.o,WR.o):o.visible_shadow=False
for o in(box('sk',(2.8,.018,.11),(0,-.009,.055),crm,RM,.004),box('sk',(.018,3.6,.11),(-1.391,-1.8,.055),crm,RM,.004),box('sk',(.018,3.6,.11),(1.391,-1.8,.055),crm,RM,.004)):pass
random.seed(5)
for i in range(-10,11):
    y0=-4.0+random.random()
    for k in range(5):box('fl',(.138,1.18,.02),(i*.14,y0+k*1.2-1,-.010),oakm[(i*7+k*3)%3],RM,.0015)
# ---- the cot: beech, end panel towards the picture
beech=woodm('beech','#e9c08c','z',.9,.40,.25,.82);beechx=woodm('beechx','#e9c08c','x',.9,.40,.25,.82);CT=empty('ct',(-.93,-.38,0),RM)
CX,CY=.52,.32
for x in(-CX,CX):
    for y in(-CY,CY):box('cp',(.046,.046,.98),(x,y,.49),beech,CT,.010);ball('kn',.030,(x,y,.995),beech,CT,24)
for y in(-CY,CY):
    box('cr',(2*CX,.026,.055),(0,y,.90),beechx,CT,.010);box('cr',(2*CX,.026,.045),(0,y,.30),beechx,CT,.008)
    for i in range(9):tube('cb',[(-CX+.104*(i+1),y,.32),(-CX+.104*(i+1),y,.88)],.010,beech,CT)
for x in(-CX,CX):
    box('cr',(.026,2*CY,.055),(x,0,.90),beechx,CT,.010);box('cr',(.026,2*CY,.045),(x,0,.30),beechx,CT,.008)
    for i in range(5):tube('cb',[(x,-CY+.107*(i+1),.32),(x,-CY+.107*(i+1),.88)],.010,beech,CT)
box('mt',(2*CX-.04,2*CY-.04,.12),(0,0,.40),mat('matt','#fff8ea',.9,sheen=.3),CT,.03)
def bl(u,v):   # knitted blanket over the rail
    a=v*.52;return((u-.5)*.40,-(CY+.020+.006*math.sin(u*17)) if a>.0 else 0,.935-a+.006*math.sin(u*6))
o=grid('bk',bl,40,40,mat('blank','#ff8d4d',.95,sheen=.5,bump=1.0,scale=70,kind='knit',c2='#f57a37'),CT);o.modifiers.new('s','SOLIDIFY').thickness=.010
# ---- mobile over the cot: felt stars, a moon, a cloud
MO=empty('mo',(-.80,-.40,1.98),RM);tube('mh',[(0,0,.55),(0,0,0)],.0015,beech,MO)
for a in(0,pi/2):tube('ma',[(-.20*math.cos(a),-.20*math.sin(a),0),(.20*math.cos(a),.20*math.sin(a),0)],.006,beechx,MO)
def felt(n,P,c,th=.022):o=poly(n,P,th,mat('felt'+c,c,.95,sheen=.5,bump=.3,scale=300),None);q=o.modifiers.new('b','BEVEL');q.width=.007;q.segments=3;return o
MOB=[]
for i,(kind,c,l) in enumerate((('star','#ffc62e',.22),('moon','#ff8a5c',.32),('star','#ff5d6c',.27),('cloud','#6cc4ee',.18))):
    if kind=='star':P=[((.060 if k%2==0 else .028)*math.cos(pi/2+k*pi/5),(.060 if k%2==0 else .028)*math.sin(pi/2+k*pi/5)) for k in range(10)]
    elif kind=='moon':P=[(.060*math.cos(a),.060*math.sin(a)) for a in np.linspace(.9,2*pi-.9,20)]+[(.030+.047*math.cos(a),.047*math.sin(a)) for a in np.linspace(2*pi-1.55,1.55,14)]
    else:P=[(.075*math.cos(a)*(1+.10*abs(math.sin(2.5*a))),.042*math.sin(a)*(1+.32*abs(math.sin(2.5*a)))) for a in np.linspace(0,2*pi,41)[:-1]]
    e=empty('mb',(.20*math.cos(i*pi/2),.20*math.sin(i*pi/2),0),MO);tube('ms',[(0,0,0),(0,0,-l)],.0010,crm,e);o=felt('f%d'%i,P,c);o.parent=e;o.location=(0,.011,-l-.05);MOB.append(e)
# ---- the frame: fat, gold, carved
gold=mat('gold','#e8ab35',.26,metal=1,bump=.25,scale=45);brs=mat('brass','#dba544',.18,metal=1)
FR=empty('fr',(SQ[0],0,SQ[1]),RM)
def frame(w,h,prof,m,parent):   # prof = (how far outwards, how far off the wall)
    n=len(prof);v=[];C_=((-1,-1),(1,-1),(1,1),(-1,1))
    for sx,sz in C_:
        for d,o_ in prof:v.append((sx*(w/2+d),-o_,sz*(h/2+d)))
    o=mesh('frame',v,[(c*n+i,c*n+i+1,((c+1)%4)*n+i+1,((c+1)%4)*n+i) for c in range(4) for i in range(n-1)],m,parent,True);q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.9;return o
FI=.452;frame(FI,FI,[(0,.0),(0,.014),(.008,.020),(.014,.016),(.020,.018),(.034,.034),(.052,.046),(.066,.048),(.074,.040),(.080,.042),(.090,.034),(.094,.0)],gold,FR)
for s in range(4):   # beads along the inner edge, leaves in the corners
    a=s*pi/2;e=empty('fe',(0,0,0),FR);e.rotation_euler=(0,a,0)
    for i in range(21):ball('bd',.0072,(-.225+i*.0225,-.020,-FI/2-.012),gold,e,10)
    for k in range(-3,4):c=empty('cl',(FI/2+.045,-.040,-FI/2-.045),e);c.rotation_euler=(0,pi/4+k*.42,0);ball('lf',(.013,.012,.040),(0,0,-.030-.010*(3-abs(k))*.8),gold,c,16)
    ball('cb',.018,(FI/2+.045,-.052,-FI/2-.045),gold,e,20)
    for k in(-1,1):ball('md',(.040,.012,.014),(k*.045,-.046,-FI/2-.056),gold,e,18)
    ball('md',(.020,.018,.020),(0,-.050,-FI/2-.056),gold,e,18)
# picture light
PLT=empty('pl',(SQ[0],0,SQ[1]+FI/2+.13),RM);lathe('pb',[(0,0),(.030,0),(.030,.008),(.012,.014),(0,.014)],brs,(0,0,0),PLT,32).rotation_euler=(pi/2,0,0);tube('pa',[(0,-.01,0),(0,-.08,.055),(0,-.17,.050),(0,-.185,.010)],.0065,brs,PLT)
o=grid('ph',lambda u,v:((u-.5)*.36,-.185+.030*math.cos(pi*(v*1.15-.07)),.004+.030*math.sin(pi*(v*1.15-.07))),2,16,brs,PLT);o.modifiers.new('s','SOLIDIFY').thickness=.002
for k in(-1,1):o=lathe('pc',[(0,0),(.030,0),(.030,.003),(0,.003)],brs,(k*.18,-.185,.004),PLT,28);o.rotation_euler=(0,pi/2,0)
PBm=emi_=mat('pbulb','#ffe6b0',.4,emit=1);PBm.cycles.emission_sampling='NONE';o=lathe('pbu',[(.010,-.165),(.010,.165)],PBm,(0,-.185,.010),PLT,16);o.rotation_euler=(0,pi/2,0);PL_=area('pll',(SQ[0],-.185,SQ[1]+FI/2+.135),(SQ[0],-.02,SQ[1]),0,.05,'#ffd698');PL_.data.shape='RECTANGLE';PL_.data.size=.30;PL_.data.size_y=.03
# label
def card(png,w,h,loc,parent,th=.006):e=empty('cd',loc,parent);box('cb',(w,th,h),(0,-th/2,0),crm,e,.0015);q=quad('cq',w-.002,h-.002,imgmat('m'+png,I(png),0,.7),e);q.location=(0,-th-.0004,-h/2+.001);return e
LBx,LBz=.445,1.305;LB=card('label.png',.208,.160,(LBx,0,LBz),RM);LO=card('old.png',.208,.160,(LBx,0,LBz),RM)
# rope
def post(x,y):
    e=empty('po',(x,y,0),RM);lathe('pp',[(0,0),(.150,0),(.152,.010),(.140,.020),(.060,.030),(.026,.050),(.021,.070),(.021,.84),(.034,.852),(.034,.875),(.022,.885),(.022,.905),(.030,.915)],brs,(0,0,0),e,48);ball('pk',.042,(0,0,.950),brs,e,32);lathe('ph',[(.036,.855),(.044,.862),(.036,.869)],brs,(0,0,0),e,32);return e
PSX=(-.48,.48);PSY=-.62;P1=post(PSX[0],PSY);P2=post(PSX[1],PSY)
vel=mat('velv','#c0121f',.75,sheen=1.0,bump=.12,scale=200);RP=empty('rp',(0,PSY,0),RM)
rope=tube('ro',[(PSX[0]+(PSX[1]-PSX[0])*u,0,.862-.20*(1-(2*u-1)**2)) for u in np.linspace(0,1,13)],.021,vel,RP)
for k,x in((-1,PSX[0]),(1,PSX[1])):
    e=empty('rc',(x-k*.050,0,.836),RP);e.rotation_euler=(0,-k*2.35,0);lathe('rc',[(0,-.028),(.026,-.028),(.026,.030),(.012,.040),(0,.040)],brs,(0,0,0),e,28)
# a second rope from the left post back to the wall
rope2=tube('r2',[(PSX[0]-(.0),PSY+(.62)*u,.862-.13*(1-(2*u-1)**2)) for u in np.linspace(0,1,9)],.021,vel,RM);rope3=tube('r3',[(PSX[1],PSY+(.62)*u,.862-.13*(1-(2*u-1)**2)) for u in np.linspace(0,1,9)],.021,vel,RM);RQ=[]
for x in PSX:RQ.append(lathe('rq',[(0,0),(.036,0),(.036,.008),(.014,.014),(.014,.030),(0,.030)],brs,(x,0,.862),RM,28));RQ[-1].rotation_euler=(pi/2,0,0)
# sign in a brass frame on the right post
SGN=empty('sgn',(PSX[1],PSY,1.14),RM);SGN.scale=(.92,.92,.92);q=quad('sq',.224,.304,imgmat('sgnm',I('sign.png'),0,.45),SGN);q.location=(0,-.013,-.152);frame(.222,.302,[(0,.012),(0,.017),(.012,.017),(.014,.0)],brs,SGN);box('sb',(.246,.012,.326),(0,-.004,0),brs,SGN,.002);tube('st',[(0,0,-.19),(0,0,-.16)],.012,brs,SGN)
# ---- stool with the tin (later: the gift shop)
ST=empty('st',(.26,-.30,0),RM);SH=.66;box('top',(.36,.30,.030),(0,0,SH-.015),woodm('stoolw','#f0d3a4','x',.9,.45,.2,.85),ST,.012)
for x in(-1,1):
    for y in(-1,1):o=tube('lg',[(x*.125,y*.10,SH-.03),(x*.165,y*.135,0)],.015,beech,ST)
for z,k in((.22,.150),(.42,.138)):tube('rg',[(-k,-.118,z),(k,-.118,z)],.010,beechx,ST)
tin=mat('tin','#cfd3d8',.22,metal=1);wetg=mat('wetg',GRN,.10,coat=1);dry_=mat('dryg',GRN,.6,bump=.4,scale=60)
def paint_tin(parent,loc,rz=0,s=1,open_=True):
    e=empty('tn',loc,parent);e.rotation_euler=(0,0,rz);e.scale=(s,s,s);R0,H0=.083,.172
    N=72;v=[(R0*math.cos(2*pi*j/N),R0*math.sin(2*pi*j/N),z) for z in(.006,H0-.008) for j in range(N+1)];o=mesh('tl',v,[(j,j+1,N+1+j+1,N+1+j) for j in range(N)],imgmat('tinl%d'%len(bpy.data.materials),I('tin.png'),0,.35),e);uv=o.data.uv_layers.new()
    for l in o.data.loops:k=l.vertex_index;uv.data[l.index].uv=((k%(N+1))/N,k//(N+1))
    lathe('tr',[(R0-.001,0),(R0+.003,.002),(R0+.003,.006),(R0,.008)],tin,(0,0,0),e,64);lathe('tr',[(R0,H0-.010),(R0+.0035,H0-.008),(R0+.0035,H0-.001),(R0,H0+.001),(R0-.012,H0),(R0-.013,H0-.012),(R0-.004,H0-.013),(R0-.004,.01)],tin,(0,0,0),e,64)
    for k in(-1,1):o=lathe('er',[(0,0),(.013,0),(.013,.004),(.006,.006),(0,.006)],tin,(k*R0,0,.128),e,20);o.rotation_euler=(0,k*pi/2,0)
    tube('hd',[(-R0-.004,0,.128),(-R0-.012,-.03,.090),(-.055,-R0-.030,.052),(0,-R0-.040,.043),(.055,-R0-.030,.052),(R0+.012,-.03,.090),(R0+.004,0,.128)],.0016,tin,e)
    if open_:lathe('pn',[(0,H0-.030),(R0-.004,H0-.030)],wetg,(0,0,0),e,48)
    rn=random.Random(3)
    for i in range(7):   # drips over the label
        a=-pi/2+rn.uniform(-1.3,1.3);L=rn.uniform(.018,.060);tube('dr',[((R0+.0035)*math.cos(a),(R0+.0035)*math.sin(a),H0-.001),((R0+.0035)*math.cos(a),(R0+.0035)*math.sin(a),H0-.012),((R0+.0012)*math.cos(a),(R0+.0012)*math.sin(a),H0-.012-L)],.0042,wetg,e,[.8,.9,1.25])
    return e
TN=paint_tin(ST,(.055,.02,SH),.35)
# roller. origin = middle of the sleeve, axis along x, y=-0.03 off the wall; the pole goes down towards the viewer
def roller(parent,wd=.20,pole=1.3):
    e=empty('rl',(0,0,0),parent);r=.030;nap=mat('nap',GRN,.45,bump=1.0,scale=260,coat=.5);sl=empty('sl',(0,0,0),e);o=lathe('nap',[(0,-wd/2),(r-.004,-wd/2),(r,-wd/2+.004),(r,wd/2-.004),(r-.004,wd/2),(0,wd/2)],nap,(0,0,0),sl,40);o.rotation_euler=(0,pi/2,0)
    x=wd/2;tube('wi',[(x,0,0),(x+.022,0,0),(x+.026,-.006,-.012),(x+.026,-.050,-.090),(x+.010,-.070,-.120),(.012,-.084,-.140),(0,-.090,-.150),(0,-.106,-.176)],.0042,tin,e,res=8);d=V((0,-.52,-.85)).normalized();a=V((0,-.104,-.172));hm=mat('hndl','#ff7a1c',.35,coat=.4)
    tube('ha',[a,a+d*.02,a+d*.06,a+d*.13],.0165,hm,e,[.75,1.0,.88,1.0])
    if pole:tube('pl',[a+d*.12,a+d*(.12+pole)],.0125,woodm('polew','#edd2a4','y',.8,.5,.1,.85),e)
    return e
RL=roller(RM);RS=roller(ST,.16,0);RS.location=(-.090,.03,SH+.034);RS.rotation_euler=(-1.03,0,.35)
# gift shop on the same stool
GF=empty('gf',(0,0,SH),ST);box('gb',(.30,.012,.120),(0,-.128,.030),beechx,GF,.002);q=quad('gq',.296,.116,imgmat('gfm',I('gift.png'),0,.7),GF);q.location=(0,-.1345,-.028)
for i in range(4):
    q=quad('pc',.150,.107,imgmat('pcm%d'%i,I('postcard.png'),0,.6),GF);q.location=(-.075+.152*(i%2),-.02+.06*(i//2),.035+.075*(i//2)+.004);q.rotation_euler=(-.22,0,(-.05,.04,.03,-.03)[i])
for i in range(2):box('rk',(.31,.020,.020),(0,-.015+.06*i,.025+.075*i),beechx,GF,.003)
# ---- visitors: a teddy and a rabbit on a bench, seen from behind
BN=empty('bn',(.0,-1.02,0),RM);box('bt',(.86,.24,.035),(0,0,.36),woodm('benchw','#c98d55','x',.9,.45,.2,.75),BN,.008)
for x in(-.36,.36):box('bl',(.05,.20,.345),(x,0,.1725),MC['benchw'],BN,.006)
class Plush:
    def __init__(s,x,c1,c2,ears,h=1.0,q=9000):
        s.r=empty('pl',(x,.0,.378),BN);s.r.scale=(h,h,h);m=furmat('pf'+c1,c1,c2,.7);sk=mat('ps'+c1,c1,.95);B=[((0,0,.095),(.092,.080,.100)),((-.075,.055,.030),(.036,.070,.034)),((.075,.055,.030),(.036,.070,.034)),((-.095,.020,.125),(.030,.034,.062)),((.095,.020,.125),(.030,.034,.062))]
        for c_,r_ in B:ball('b',r_,c_,sk,s.r,24)
        fur('b',B,q,.017,(0,-.15,-1),m,s.r,3,.62,.004,.45,r=.00055,drop=.2);s.h=empty('ph',(0,.004,.205),s.r);H=[((0,0,.070),(.082,.074,.076))]+([((k*.070,0,.140),(.032,.018,.032)) for k in(-1,1)] if ears=='bear' else [((k*.034,-.005,.215),(.021,.013,.092)) for k in(-1,1)])
        for c_,r_ in H:ball('h',r_,c_,sk,s.h,24)
        fur('h',H,int(q*.8),.016,(0,-.15,-1),m,s.h,5,.62,.004,.45,r=.00055,drop=.2)
PL1=Plush(-.17,'#a8642c','#dc9c58','bear',1.10);PL2=Plush(.15,'#d8cfc4','#fffaf2','rab',.98)
o=lathe('bow',[(.060,-.006),(.066,0),(.060,.006)],mat('bowr','#e3342c',.6,sheen=.5),(0,.004,.205),PL1.r,40);o=lathe('bow',[(.055,-.006),(.061,0),(.055,.006)],mat('bowb','#ff9b2f',.6,sheen=.5),(0,.004,.205),PL2.r,40)
# ---- things along the side walls: shelf with toys (left), chest of drawers + lamp (right)
CH=empty('ch',(1.14,-.95,0),RM);CH.rotation_euler=(0,0,-pi/2);chw=woodm('chw','#efd2a6','x',.9,.45,.2,.86);box('cb',(.80,.42,.74),(0,.04,.41),chw,CH,.012)
for i in range(3):box('dw',(.75,.020,.215),(0,-.178,.165+i*.235),crm,CH,.008);[ball('kn',.016,(k*.19,-.200,.165+i*.235),mat('knob','#ff7a3c',.35,coat=.5),CH,18) for k in(-1,1)]
RNG=empty('rng',(-.22,.05,.78),CH);tube('rp',[(0,0,0),(0,0,.20)],.010,beech,RNG)
for i,(r,c) in enumerate(((.078,'#ff5d4c'),(.066,'#ffb02e'),(.054,'#38b6e8'),(.042,'#ff8ac0'))):z=.022+i*.040;tube('ri',[(r*.72*math.cos(a),r*.72*math.sin(a),z) for a in np.linspace(0,2*pi,13)[:-1]],.020-.001*i,mat('rn'+c,c,.35,coat=.5),RNG,cyc=True)
ball('rb',.022,(0,0,.20),mat('rn#ff5d4c','#ff5d4c',.35,coat=.5),RNG,24)
for i,(w_,c) in enumerate(((.030,'#e8483c'),(.024,'#2f8fd0'),(.036,'#ffb52e'),(.026,'#7a5cc8'))):box('bo',(w_,.16,.20-.02*(i%2)),(.12+.033*i,.05,.88-.01*(i%2)),mat('book%d'%i,c,.6),CH,.002)
# ------------------------------------------------------------------ light
su=bpy.data.lights.new('sun','SUN');su.angle=.018;SU=bpy.data.objects.new('sun',su);col.objects.link(SU);SUd=V((.42,1,-.46))
GOB=empty('gob');gm=mat('gob','#000000',1)
def ghost(o):
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    return o
def gb(x0,x1,z0,z1):return ghost(box('gb',(x1-x0,.01,z1-z0),((x0+x1)/2,0,(z0+z1)/2),gm,GOB,0))
gb(-5,-.78,-4,4);gb(.86,5,-4,4);gb(-1,1,1.02,4);gb(-1,1,-4,-1.20);gb(.02,.066,-3,3);gb(-1,1,.10,.145)
LV=[];random.seed(11)
for i in range(40):
    x=.86-abs(random.gauss(0,.22));z=1.0-abs(random.gauss(0,.42));L=random.uniform(.05,.10);r=random.uniform(0,6.28);n=10;P=[(L*(t-.5)*1.8,L*.42*math.sin(pi*t)) for t in np.linspace(0,1,n)]+[(L*(t-.5)*1.8,-L*.42*math.sin(pi*t)) for t in np.linspace(1,0,n)[1:-1]]
    me=bpy.data.meshes.new('lv');me.from_pydata([(p*math.cos(r)-q*math.sin(r),0,p*math.sin(r)+q*math.cos(r)) for p,q in P],[],[tuple(range(len(P)))]);o=ghost(link(bpy.data.objects.new('lv',me),GOB,gm));o.location=(x,.3,z);LV.append((o,x,z,random.uniform(0,6.28)))
FA=area('fa',(-.7,-3.2,2.0),(0,0,1.0),30,1.6,'#fff2e2');FB=area('fb',(1.0,-3.0,.9),(0,0,.8),10,1.2,'#ffe9d8');NL=point('nl',(0,-1,.5),0,'#ffb866',.007)
def day(t=0,at=(0,0,1.45),d=(.42,1,-.42),c='#ffe6bf',k=1,fill=1):   # sun through an invisible window that lands round the point `at`
    global SUd
    SUd=V(d);SU.rotation_euler=SUd.to_track_quat('-Z','Y').to_euler();s=2.3;GOB.location=V(at)-SUd*s;GOB.rotation_euler=(0,0,math.atan2(-d[0],d[1]) if abs(d[0])>abs(d[1]) else 0);su.energy=3.6*k;su.color=lin(c)[:3];FA.data.energy=24*fill;FA.data.color=lin('#fff0de')[:3];FB.data.energy=10*fill;FB.data.color=lin('#ffe9d8')[:3];NL.data.energy=0;world('#fff1e0',.42*fill);person(None);tree(GOB,True)
    for o,x,z,p in LV:o.location=(x+.012*math.sin(t*1.1+p),.3,z+.010*math.sin(t*1.5+p*2))
def piclight(k):PL_.data.energy=4.2*k;B_(PBm,'Emission Strength').default_value=.1+7*k
# ---- shadow people
SILM=mat('silm','#000000',1);SJ=json.load(open('sil.json'));SI={}
def silo(polys,parent):
    for q in polys:
        me=bpy.data.meshes.new('sl');me.from_pydata([(x,0,z) for x,z in q],[],[tuple(range(len(q)))]);me.update();ghost(link(bpy.data.objects.new('sl',me),parent,SILM))
GR_=empty('gr');silo(SJ['gran'],GR_);BB=empty('bb');BI=empty('bi',(0,0,0),BB);silo(SJ['baby'],BI);AR=empty('ar',(.082,0,.395),BI);AR.scale=(1.22,1,1.22);silo(SJ['arm'],AR);RA=empty('ra',(0,0,0),BB)
silo([[(-.62,.318),(.62,.318),(.62,.352),(-.62,.352)],[(-.62,-.4),(.62,-.4),(.62,-.37),(-.62,-.37)]]+[[(x-.010,-.4),(x+.010,-.4),(x+.010,.33),(x-.010,.33)] for x in np.linspace(-.52,.52,9)],RA)
def person(k,x=0,flip=1,YS=-1.25):
    tree(GR_,k=='gran');tree(BB,k=='baby')
    if k=='gran':s=-YS/SUd.y;GR_.location=(x-SUd.x*s,YS,-SUd.z*s*0+(-SUd.z*s)*1.0-0);GR_.scale=(flip,1,1)
def night(wall='B',a=.0,z=.0,h=.9,lamp=(0,1.3,.35),wave=0,bob=0,E=1.0,flip=1,moon=1,f=.30,c='#ffc98a',rail=1):
    # wall coordinates: a along the wall, distance from it, height. lamp = point light; the baby's shadow stands with its feet at (a,z) and is h tall
    tree(GOB,False);su.energy=0;NL.data.color=lin(c)[:3];NL.data.energy=52*E;FA.data.energy=5*moon;FA.data.color=lin('#6d86ff')[:3];FB.data.energy=1.0*moon;FB.data.color=lin('#7a6cff')[:3];world('#2a3a8c',.10*moon)
    M=dict(B=Matrix.Identity(4),L=Matrix.Translation((-1.4,-1.8,0))@Matrix.Rotation(pi/2,4,'Z'),R=Matrix.Translation((1.4,-1.8,0))@Matrix.Rotation(-pi/2,4,'Z'))[wall];L=V((lamp[0],-lamp[1],lamp[2]));NL.location=M@L;tree(GR_,False);tree(BB,True);tree(RA,rail);T=V((a,0,z));p=L.lerp(T,f);BB.matrix_world=M@Matrix.Translation(p)@Matrix.Diagonal((f*h/.74*flip,1,f*h/.74,1));BI.location=(0,0,bob);AR.rotation_euler=(0,.40+.27*wave,0)
VIS=dict(frame=[FR],plight=[PLT],label=[LB],old=[LO],rope=[P1,P2,RP,rope2,rope3]+RQ,sign=[SGN],stool=[ST],bench=[BN],cot=[CT],mobile=[MO],chest=[CH],roll=[RL],tin=[TN,RS],gift=[GF])
def show_(*on):
    for k,l in VIS.items():
        for o in l:tree(o,k in on)
    if 'stool' in on:
        for k in('tin','gift'):
            for o in VIS[k]:tree(o,k in on)
    PL_.hide_render='plight' not in on
def mob(t):
    MO.rotation_euler=(0,0,.35*math.sin(t*.35))
    for i,e in enumerate(MOB):e.rotation_euler=(.03*math.sin(t*1.1+i),0,.6*math.sin(t*.5+i*1.9))
def rollat(wall,x,z,spin=0,tilt=0):   # put the roller on a wall
    M=dict(B=Matrix.Identity(4),L=Matrix.Translation((-1.4,-1.8,0))@Matrix.Rotation(pi/2,4,'Z'),R=Matrix.Translation((1.4,-1.8,0))@Matrix.Rotation(-pi/2,4,'Z'))[wall];RL.matrix_world=M@Matrix.Translation((x,-.031,z))@Matrix.Rotation(tilt,4,'Y')
_st={}
def paint(w,key,fn):   # only rebuild the picture when it changes
    if _st.get(w.n)!=key:_st[w.n]=key;w.set(fn())
# ==================================================================== C the shelf at night (x=40)
CC=setcol('C');OC=V((40,0,0));box('tt',(1.2,.50,.03),OC+V((0,0,-.015)),woodm('shw','#efd2a6','x',.9,.45,.2,.82),None,.006);WC=box('wb',(3,.05,2),OC+V((0,.34,.5)),mat('wbn','#f7f1e6',.9,bump=.15,scale=60),None,0)
gq=box('gsq',(.34,.004,.34),OC+V((.02,.314,.44)),mat('gsq',GRN,.6),None,0)
PC,RC=phone(['chat1','chat2'],None,OC+V((0,-.055,0)))
nap_=mat('napm','#ffc23d',.55,emit=0);ML=empty('ml',OC+V((-.150,.070,0)));mw=mat('mwhite','#fff3df',.4,emit=1.4);mw.cycles.emission_sampling='NONE'   # mushroom night light
capm=mat('mcap','#ff5a3c',.35,coat=.4,emit=.9);capm.cycles.emission_sampling='NONE';lathe('ms',[(0,0),(.030,0),(.032,.006),(.024,.030),(.022,.070),(.024,.080)],mw,(0,0,0),ML,40);lathe('mc',[(.024,.078),(.056,.074),(.066,.082),(.062,.105),(.044,.128),(.020,.139),(0,.141)],capm,(0,0,0),ML,48)
for a,z,r in((-1.2,.108,.011),(-2.1,.095,.008),(-.4,.097,.009),(-1.7,.127,.008)):q=.058 if z<.1 else .054 if z<.12 else .040;ball('md',(r,r,r*.7),(q*math.cos(a),q*math.sin(a),z),mw,ML,16)
MLp=point('mlp',(.0,-.075,.075),.9,'#ffa860',.03,ML)
DU=empty('du',OC+V((.115,-.020,.012)));DU.rotation_euler=(.0,0,.5);du1=mat('dum1','#46c0b2',.35,coat=.4);du2=mat('dum2','#ffd9a0',.3,coat=.5)   # dummy (pacifier)
o=lathe('d1',[(0,0),(.018,0),(.021,.003),(.018,.006),(0,.006)],du1,(0,0,0),DU,40);o.scale=(1.15,.85,1);ball('d2',(.0085,.0085,.014),(0,0,-.004),du2,DU,24);tube('d3',[(.012*math.cos(a),.0,.008+.013*math.sin(a)) for a in np.linspace(0,2*pi,11)[:-1]],.0022,mat('dum3','#ff7a5c',.3,coat=.5),DU,cyc=True)
q=quad('cht',.068,.150,imgmat('chtm',I('chart.png'),0,.6),None,True);q.location=OC+V((-.098,-.075,.0012));q.rotation_euler=(0,0,.22)
C1=area('c1',OC+V((.6,-.5,.9)),OC,2.6,.5,'#7f92ff');C2=area('c2',OC+V((-.5,-.3,.7)),OC,2.4,.25,'#ffb878')
def shelf():world('#24327a',.14)
# ==================================================================== D dust sheet on the floor, Saturday (x=60)
CD=setcol('D');OD=V((60,0,0))
def cloth(u,v):x,y=(u-.5)*1.6,(v-.5)*1.6;d=min(1,math.hypot(x*1.1,y)/.13)**2;return(x,y,d*(.013*nz.noise(V((x*5,y*4,1)))+.022*abs(nz.noise(V((x*2.6+y*2,y*2.1-x,4))))**.8-.006))
o=grid('cl',cloth,150,150,mat('clothd','#fbf4e6',.95,bump=.25,scale=500,sheen=.3),None);o.location=OD
rn=random.Random(8)
for i in range(46):
    x,y=rn.uniform(-.24,.24),rn.uniform(-.34,.30);r=rn.choice((.002,.003,.004,.007,.011))
    if abs(x)<.05 and abs(y)<.10:continue
    z=cloth(x/1.6+.5,y/1.6+.5)[2];ball('sp',(r,r*rn.uniform(.8,1.2),.0018),OD+V((x,y,z+.0008)),wetg,None,14)
PD,RD=phone(['lockA'],None,OD+V((0,0,.004)));TD=paint_tin(None,OD+V((.128,.150,0)),2.0);RD_=roller(None,.20,0);RD_.location=OD+V((-.120,-.135,.034));RD_.rotation_euler=(-1.02,0,-.55)
D1=area('d1',OD+V((-.6,.5,.85)),OD,13,.30,'#ffeccc');D2=area('d2',OD+V((.6,-.6,.8)),OD,5,.7,'#e8f0ff')
def dust():world('#fff3e4',.35)
# ==================================================================== E the ticket (x=80)
CE=setcol('E');OE=V((80,0,0))
for i in range(-3,4):box('eb',(1.4,.118,.02),OE+V((0,i*.12,-.010)),woodm('ebw%d'%(i%2),('#8a5230','#935a35')[i%2],'x',.9,.42,.3,.62),None,.002)
tk=empty('tk',OE+V((0,0,.001)));TKm=alpha('tkm','ticket.png',.75);o=grid('tq',lambda u,v:((u-.5)*.150,(v-.5)*.0738,.0012+.006*(2*u-1)**2*(.6+.4*v)),20,4,TKm,tk,True);tk.rotation_euler=(0,0,.10)
def coin(x,y,rz,z=0):
    e=empty('cn',OE+V((x,y,z)));e.rotation_euler=(0,0,rz);P=[(.0128*math.cos(2*pi*(k+.5)/12),.0128*math.sin(2*pi*(k+.5)/12)) for k in range(12)];mesh('ce',[(a,b,0) for a,b in P]+[(a,b,.0028) for a,b in P],[(k,(k+1)%12,12+(k+1)%12,12+k) for k in range(12)]+[tuple(range(12,24))],mat('coine','#d8a63a',.28,metal=1),e,False,0,.0004);m=alpha('cnf','coin.png',.30) if 'cnfm' not in MC else MC['cnfm'];MC['cnfm']=m;B_(m,'Metallic').default_value=.75;q=quad('cf',.0256,.0256,m,e,True);q.location=(0,0,.0030)
coin(-.034,-.062,.2);coin(-.006,-.068,-.4)
# grandma's glasses on a chain, a mint
gls=mat('gls','#dff2ff',.02);B_(gls,'Transmission Weight').default_value=1;gfr=mat('gfr','#c23a7a',.25,coat=.6);GG=empty('gg',OE+V((.020,.078,.010)));GG.rotation_euler=(0,0,-.18)
for k in(-1,1):tube('gr',[(k*.031+.024*math.cos(a),.018*math.sin(a),0) for a in np.linspace(0,2*pi,15)[:-1]],.0019,gfr,GG,cyc=True);tube('ga',[(k*.055,.004,0),(k*.058,.030,.0),(k*.050,.075,-.004)],.0016,gfr,GG)
tube('gn',[(-.008,.004,0),(0,.007,.002),(.008,.004,0)],.0018,gfr,GG)
for i in range(46):u=i/45;ball('be',.0022,OE+V((.070-.02*u+.030*math.sin(u*5),.080-.170*u,.0022)),mat('pearl','#fff4e4',.18,coat=1),None,10)
for x,y,c in((.052,-.066,'#ff5d6c'),(-.070,.070,'#7fd0f0')):
    e=empty('sw',OE+V((x,y,.007)));e.rotation_euler=(0,0,x*20);ball('sw',(.010,.0085,.007),(0,0,0),mat('sw'+c,c,.25,coat=.8),e,20);[mesh('sf',[(k*.009,0,0)]+[(k*(.020),.009*math.sin(a),.004*math.cos(a*2)) for a in np.linspace(-1,1,7)],[(0,j+1,j+2) for j in range(6)],mat('sw'+c,c,.25),e,False) for k in(-1,1)]
E1=area('e1',OE+V((-.35,.35,.45)),OE,4.2,.12,'#ffe6b8');E2=area('e2',OE+V((.35,-.3,.4)),OE,1.6,.4,'#dfe8ff')
def table():world('#fff0dc',.30)
# ==================================================================== the fourth wall = the lens (lives in A, hangs in front of the camera)
col=CA;LZ=empty('lz');LW,LH=.40,.70;LMm=bpy.data.materials.new('lensm');LMm.use_nodes=True;_N,_L=nodes(LMm);_b=next(q for q in _N if q.type=='BSDF_PRINCIPLED');LT=_N.new('ShaderNodeTexImage');LT.extension='CLIP';_L.new(LT.outputs[0],_b.inputs['Alpha']);_b.inputs['Base Color'].default_value=lin('#4c9a22');_b.inputs['Emission Color'].default_value=lin('#5fb42a');_b.inputs['Emission Strength'].default_value=.05;_b.inputs['Roughness'].default_value=.75;_b.inputs['Specular IOR Level'].default_value=.1;LMm.cycles.emission_sampling='NONE'
LQ=quad('lq',LW,LH,LMm,LZ,True);LQ.visible_shadow=False;LR=roller(LZ,.20,1.0);_rl=np.random.default_rng(4);LS=cv2.GaussianBlur(_rl.normal(size=(840,480)).astype('f4'),(0,0),sigmaX=1.6,sigmaY=14);LS/=LS.std();LK=0
def lens(P,L,wd=.155):   # P = path in lens coordinates (x right, y up), L = metres done; None = off
    global LK
    tree(LZ,P is not None)
    if P is None:return
    T=track(P,L);M=np.zeros((840,480),'f4');W_=type('w',(),dict(px=staticmethod(lambda x,y:((x+LW/2)*1200,(LH/2-y)*1200))));stripe(M,W_,T,wd);c=cv2.GaussianBlur(np.minimum(M,2),(0,0),2.5);v=np.clip((c-.45-.11*LS*(c<1.5))*5+.5,0,1);im=bpy.data.images.new('ln%d'%LK,480,840);im.colorspace_settings.name='Non-Color';LK+=1;a=np.ones((840,480,4),'f4');a[...,:3]=v[::-1,:,None];im.pixels.foreach_set(a.reshape(-1));im.update();old=LT.image;LT.image=im
    if old:bpy.data.images.remove(old)
    LZ.matrix_world=Matrix.Translation(co.location)@co.rotation_euler.to_matrix().to_4x4()@Matrix.Translation((0,0,-.62));s=wd/.20;LR.scale=(s,s,s);dy=1 if T[-1][1]>=T[-2][1] else -1;LR.location=(T[-1][0],T[-1][1]+.020*dy,-.031*s);LR.scale=(s,-s,s);LR.rotation_euler=(-pi/2,0,0)
lens(None,0) if 0 else tree(LZ,False)
