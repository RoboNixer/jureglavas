# ================================================================== HIDE AND SEEK (metres). A living room: curtain at y=0, floor z=0, camera towards +y | D her den behind the curtain, seen by her (x=20) | G a Greek column (x=40) | P a table with a phone (x=60)
#HELP
#FURMAT
#FUR
#FOOT
#LIGHT
def ptl(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1,P2,P3=ptl('p1'),ptl('p2'),ptl('p3',.05)
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
def off():
    for p in(P1,P2,P3):point(p)
    for f in(FL,F2,F3):fill(f,(0,0,1),(0,0,0),0,1,'#ffffff')
    day(0,'#ffffff',(0,0,0),230,40)
def recalc(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def ext(n,P,y0,y1,m,parent,bev=0):
    k=len(P);v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];return recalc(mesh(n,v,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],m,parent,False,0,bev))
def ghost(o):[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')];return o
SMX=mat('silm','#000000',1)
exec(open('sil.py').read())
# ================================================================== A the living room
CA=setcol('A');A_=empty('A');WY=.16
wallm=mat('wallp','#9fcf86',.85,bump=.10,scale=130);skm=mat('skirt','#fbf4e4',.45,coat=.3)
quad('w',12,3,wallm,A_).location=(-2,WY,0);box('sk',(12,.03,.15),(-2,WY-.015,.075),skm,A_,.006);box('sk2',(12,.016,.02),(-2,WY-.02,.16),skm,A_,.006)
flm=imgb('floorm','floor.png','floor_h.png',.33,.35,.004,punch=1.12);B_(flm,'Coat Weight').default_value=.25
grid('fl',lambda u,v:(-8+12*u,-6+6.2*v,0),2,2,flm,A_,lambda u,v:((-8+12*u)/1.15,(-6+6.2*v)/1.15))
# --- the curtain: velvet, rebuilt whenever somebody moves behind it
cum=mat('curt','#c00a58',.88,sheen=.30,bump=.12,scale=260);B_(cum,'Specular IOR Level').default_value=.15
_N,_L=nodes(cum);GLT=_N.new('ShaderNodeTexImage');_L.new(GLT.outputs[0],B_(cum,'Emission Color'));cum.cycles.emission_sampling='NONE'
GLI={k:bpy.data.images.load(I(f'gl_{k}.png')) for k in('torch','eat','read','none')};GLT.image=GLI['none']
CNU,CNZ=460,84;CU=grid('cu',lambda u,v:(u,v,0),CNU,CNZ,cum,A_,lambda u,v:(u,v*2.35/2.4));_U=np.linspace(0,1,CNU+1)[None].repeat(CNZ+1,0);_V=(np.linspace(0,1,CNZ+1)**1.35)[:,None].repeat(CNU+1,1)
_l=CU.data.uv_layers[0]
for q in CU.data.loops:i=q.vertex_index;_l.data[q.index].uv=(_U[0,i%(CNU+1)],_V[i//(CNU+1),0]*2.35/2.4)
def curt(bulge=((0,1.02,1.0),),legs=0,t=0,sway=0,hem=.122,pins=()):   # pins = [(x, y of the shin's front)]: the cloth always hangs in front of an ankle
      # bulge = [(x, height, strength)]: who stands behind it
    x=-.64+1.28*_U+.0;z=hem+(2.36-hem)*_V;ph=2*pi*(10.5*_U+.33*np.sin(6.0*_U+1)+.17*np.sin(15*_U));ph=ph+.30*np.sin(z*1.5+_U*7)+sway*(1-_V)*np.sin(t*2.2+_U*5)
    B=np.zeros_like(x);S_=np.zeros_like(x)
    for bx,h,k in bulge:
        q=np.clip((h+.05-z)/.24,0,1);prof=np.sqrt(np.clip(1-(1-q)**2,0,1))*np.clip(q*3,0,1);hd=np.where(z>h-.30,.82,1.0);w=.135*hd;g=np.exp(-((x-bx)/w)**2)*prof;B=np.maximum(B,k*g)
    s=np.sin(ph);fold=s*(1.12-.12*s*s);amp=(.020+.024*(1-_V))*(1-.50*B)
    y=-.030-amp*fold-.115*B-.006*np.sin(3*ph+z*4)*(1-B);x=x+.010*np.cos(ph)*(1-.4*B)
    hz=np.clip(1-_V*9,0,1);z=z+.006*np.sin(ph*1.0+1)*hz
    if legs:lg=np.exp(-((_U*1.28-.64)/.135)**4)*legs;z=np.maximum(z,hem+.085*lg*np.clip(1-_V*5,0,1)+(z-hem));y=y-.05*lg*np.clip(1-_V*4,0,1)
    if sway:y=y+sway*.018*np.sin(t*2.6+_U*8)*(1-_V)**2
    for px,py in pins:g=np.exp(-((x-px)/.062)**4)*np.clip((.56-z)/.22,0,1);y=y*(1-g)+np.minimum(y,py-.014)*g
    CU.data.vertices.foreach_set('co',np.stack([x,y,z],2).reshape(-1).astype('f4'));CU.data.update()
    global _CY;_CY=(x,y,z)
def glow(k,img_='none'):
    GLT.image=GLI[img_];B_(cum,'Emission Strength').default_value=k
def cy(x,z):   # front of the curtain at (x,z)
    X,Y,Z=_CY;j=int(np.argmin(abs(Z[:,CNU//2]-z)));k=abs(X[j]-x)<.05;return float(Y[j][k].min())
curt()
tube('pole',[(-1.0,-.03,2.40),(1.0,-.03,2.40)],.016,brass,A_)
# --- feet. stand(): toes to the camera, sit(): legs stretched out under the hem, toes up
def stand(f,x,y,yaw=0,lift=0,tip=0,curl=0,roll=0):
    f.leg.hide_render=True
    f.pose(0,0,curl,0);f.e.rotation_euler=(-pi/2-tip-.15,0,pi+yaw);f.r.location=(0,0,0);f.at(x,y,.0575*f.k+lift+.205*f.k*math.sin(max(0,tip)))
def sit(f,x,y,z=0,flex=.12,roll=0,yaw=0,curl=0):f.leg.hide_render=False;f.pose(flex,roll,curl);f.e.rotation_euler=(0,0,pi+yaw);f.at(x,y,z)
E1,E2=Foot(A_,'sa',.86,-1,'kid',legl=.50),Foot(A_,'sb',.86,1,'kid',legl=.50)
FAM={'dad':[Foot(A_,'dad',1.12,s,'dad',legl=.45) for s in(-1,1)],'mum':[Foot(A_,'mum',.94,s,'mum',legl=.45) for s in(-1,1)],'bro':[Foot(A_,'bro',.80,s,'bro',legl=.45) for s in(-1,1)]}
GRS=[slip2(A_,s) for s in(-1,1)];GRL=[]
for i,e in enumerate(GRS):
    lathe('lg',[(.034,.03),(.035,.095)],mat('stk','#d8a98a',.7,sheen=.3),(0,.085,0),e,28)
# two paws and a tail
DOG=empty('dog',(0,0,0),A_);dfm=furmat('dfur','#8a5a2c','#f3cf96');dsk=mat('dsk','#a87c4c',.9);PAWS=[]
for s in(-1,1):
    e=empty('paw',(s*.082,-.055,0),DOG);PL=[((0,.05,.030),(.030,.10,.028)),((0,-.040,.027),(.036,.046,.027)),((-.020,-.078,.020),(.014,.022,.018)),((0,-.085,.020),(.014,.022,.019)),((.020,-.078,.020),(.014,.022,.018))]
    for c_,r_ in PL:ball('pw',r_,c_,dsk,e,20)
    fur('pawf',PL,5200,.011,(0,-.6,-.6),dfm,e,3+s,.36,.002,.4,r=.0006,drop=.3)
    for q in(-.010,.010):tube('tl',[(q,-.108,.026),(q,-.100,.010)],.0018,mat('toe','#3a2210',.9),e)
    PAWS.append(e)
SNT=empty('snt',(0,0,0),DOG);PL=[((0,.03,.066),(.062,.085,.058)),((0,-.055,.060),(.042,.062,.038)),((-.022,-.088,.050),(.024,.030,.028)),((.022,-.088,.050),(.024,.030,.028))]
for c_,r_ in PL:ball('sn',r_,c_,dsk,SNT,24)
fur('snf',PL,8000,.013,(0,.7,-.35),dfm,SNT,7,.40,.002,.4,r=.0006,drop=.25);ball('nose',(.022,.015,.017),(0,-.120,.074),mat('dn','#0e0b0c',.18,coat=1),SNT,28);tube('mt',[(0,-.120,.058),(0,-.116,.042)],.0022,mat('toe','#3a2210'),SNT)
TAIL=empty('tail',(0,-.03,.10),DOG);TL=[((0,-.012*i,.030*i),(.022-.001*i,.024,.026)) for i in range(7)]
for c_,r_ in TL:ball('t',r_,c_,dsk,TAIL,16)
fur('tailf',TL,4200,.045,(0,-.5,.8),dfm,TAIL,9,.45,.006,.7,drop=.4)
def family(on):
    for v in FAM.values():
        for f in v:tree(f.e,on)
    for e in GRS:tree(e,on)
    tree(DOG,on);DOG.hide_render=not on
# --- yellow stool with the clock or the telly on it
STO=empty('sto',(-.46,-.30,0),A_);yel=mat('yel','#ffc21a',.30,coat=.7);lathe('top',spl([(0,.335),(.135,.335),(.150,.345),(.150,.360),(.135,.370),(0,.370)]),yel,(0,0,0),STO,64)
for k in range(3):a=k*2*pi/3+.5;tube('lg',[(.095*math.cos(a),.095*math.sin(a),.34),(.145*math.cos(a),.145*math.sin(a),0)],.014,yel,STO)
#CLOCK
CK.location=(-.46,-.375,.370+.112);CK.scale=(.30,)*3;CK.rotation_euler=(-.08,0,.14)
_b=empty('ckf',(-.46,-.33,.370),A_);[tube('ft',[(s*.055,-.01,.045),(s*.085,-.02,.0)],.009,navy,_b) for s in(-1,1)]
TV_=empty('tv',(-.455,-.30,.370),A_);TV_.scale=(1.22,)*3;TV_.rotation_euler=(0,0,.30);ot=mat('tvo','#ff6a1c',.22,coat=.7);box('tv',(.330,.215,.250),(0,.02,.143),ot,TV_,.030);box('tf',(.300,.02,.222),(0,-.086,.143),mat('tvd','#231d2c',.35,coat=.3),TV_,.018)
TVM=[screenm(f'tv{k}.png',1.6) for k in range(4)];TVS=quad('ts',.222,.180,TVM[0],TV_);TVS.location=(-.026,-.0975,.054)
for z,c in((.19,'#ffd23c'),(.14,'#fff1d6')):ball('kn',(.013,.012,.013),(.118,-.100,z),mat('kn'+c,c,.3,coat=.5),TV_,18)
for s in(-1,1):tube('an',[(0,.03,.265),(s*.12,.03,.44)],.0028,chrome,TV_);ball('ab',.006,(s*.12,.03,.44),chrome,TV_,12)
for s in(-1,1):box('tl',(.03,.12,.018),(s*.11,.02,.009),mat('tvd','#231d2c'),TV_,.003)
def onstool(k):tree(CK,k=='clock');tree(_b,k=='clock');tree(TV_,k=='tv')
# --- cushion
CSM=mat('cus','#e25600',.95,sheen=.7,bump=.5,scale=160);CSH=empty('csh',(0,0,0),A_);cush('cs',.44,.34,.12,(0,0,.06),(0,0,0),.05,CSM,CSH);[tube('ts',[(sx*.20,sy*.15,.06),(sx*.235,sy*.17,.03)],.007,mat('tas','#fff0d0',.9),CSH) for sx in(-1,1) for sy in(-1,1)]
# --- sandwiches on a plate, then crusts
PLT=empty('plt',(0,0,0),A_);lathe('pl',spl([(0,.004),(.070,.004),(.082,.010),(.115,.017),(.118,.020),(.114,.021),(.080,.014),(.068,.009),(0,.009)]),mat('plate','#f6fbff',.12,coat=1),(0,0,0),PLT,72);lathe('rim',[(.099,.0165),(.106,.0185)],mat('prim','#2456c8',.2,coat=1),(0,0,0),PLT,72)
brd=mat('brd','#fff0cc',.9,sss=.1,bump=.8,scale=170,c2='#f2d8a2');cru=mat('cru','#a8611f',.8,bump=.5,scale=120);SND=empty('snd',(0,0,.010),PLT);CRS=empty('crs',(0,0,.010),PLT)
def tri(s,z0,z1,m,e,j=0):P=[(-.052*s,-.030*s),(.052*s,-.030*s),(0,.050*s)];n=3;return recalc(mesh('tr',[(x+j,y,z0) for x,y in P]+[(x+j,y,z1) for x,y in P],[(2,1,0),(3,4,5)]+[(i,(i+1)%3,3+(i+1)%3,3+i) for i in range(3)],m,e,False,0,.002))
for i,(x,y,r_) in enumerate(((-.036,.004,.15),(.040,.010,pi+.1),(.0,-.030,.5))):
    e=empty('sn',(x,y,.0 if i<2 else .043),SND);e.rotation_euler=(0,0,r_)
    for z0,z1,m,s in((0,.014,brd,1),(.0142,.018,mat('ham','#f08a8a',.6),1.06),(.018,.021,mat('let','#5fc23a',.6),1.12),(.021,.025,mat('chs','#ffc42a',.5),1.05),(.0252,.039,brd,1)):tri(s,z0,z1,m,e)
for i,(x,y,r_) in enumerate(((-.035,.02,.4),(.030,.030,2.0),(.02,-.03,-.5),(-.02,-.035,1.1))):o=tube('cr',[(-.034,0,.008),(-.030,.006,.008),(.0,.010,.008),(.032,.004,.008)],.0075,cru,CRS);o.location=(x,y,0);o.rotation_euler=(0,0,r_)
random.seed(4)
for i in range(26):a=rnd(0,6.28);r_=.09*math.sqrt(rnd(0,1));ball('cm',rnd(.0012,.003),(r_*math.cos(a),r_*math.sin(a),.002),brd,CRS,6)
# --- the house: doormat, letterbox, name sign, doorbell, milk, plant, wellies, lights
HS=empty('hs',(0,0,0),A_);MAT_=empty('mat_',(0,-.46,0),HS);mm=imgb('matm','mat.png','mat_h.png',.98,1.0,.006);box('mt',(.56,.327,.016),(0,0,.008),mat('matb','#8a6234',.98,bump=1,scale=300),MAT_,.004);quad('mq',.555,.322,mm,MAT_,True).location=(0,0,.0165)
PB=empty('pb',(.30,0,.52),HS);redm=mat('pred','#e01f26',.35,coat=.5);PBP=[(-.085,0),(.085,0),(.085,.17)]+[(.085*math.cos(a),.17+.06*math.sin(a)) for a in np.linspace(0,pi,18)]+[(-.085,.17)];ext('pb',PBP,-.075,0,redm,PB,.006);box('sl',(.140,.006,.017),(0,-.0765,.165),mat('dkk','#0a0606',1),PB,.001);box('sl2',(.152,.010,.006),(0,-.080,.178),redm,PB,.002);q=quad('pq',.120,.0515,img('postm','post.png',.8),PB);q.location=(0,-.0775,.050)
SG=empty('sg',(0,0,1.00),HS);q=quad('sq',.30,.168,img('housem','house.png',.85),SG);q.location=(0,0,-.168);tube('ss',[(-.12,0,-.005),(-.03,0,.075),(0,0,.085),(.03,0,.075),(.12,0,-.005)],.0018,mat('twine','#c89a5a',.9),SG)
BL=empty('bl',(-.235,0,.60),HS);o=lathe('bb',spl([(0,.012),(.030,.012),(.036,.006),(.036,0)]),brass,(0,0,0),BL,40);o.rotation_euler=(pi/2,0,0);BTN=lathe('bt',spl([(0,.022),(.010,.021),(.014,.016),(.014,.010)]),mat('btn','#fff6e0',.2,coat=1),(0,0,0),BL,28);BTN.rotation_euler=(pi/2,0,0)
MK=empty('mk',(.315,-.30,0),HS);lathe('mb',spl([(0,0),(.033,0),(.036,.008),(.036,.095),(.030,.120),(.019,.142),(.018,.165),(.021,.170),(.018,.172)]),mat('milk','#fffaf0',.08,coat=1),(0,0,0),MK,40);lathe('cp',[(.0215,.163),(.0215,.176),(0,.178)],mat('foil','#d8dee6',.22,metal=1),(0,0,0),MK,32)
PT=empty('pt',(.455,-.24,0),HS);lathe('p',spl([(0,0),(.055,0),(.060,.01),(.078,.105),(.084,.108),(.084,.128),(.074,.128),(.068,.10),(0,.10)]),mat('terra','#d0683a',.8,bump=.3,scale=90),(0,0,0),PT,48);lfm=mat('leaf','#3f9a3a',.45,coat=.2,c2='#256f2c',scale=30)
random.seed(8)
for i in range(30):
    a=i*2.4;l=rnd(.10,.20);h=rnd(.10,.30);p0=V((0,0,.10));p2=V((math.cos(a)*l*.6,math.sin(a)*l*.6,.12+h));p3=V((math.cos(a)*l,math.sin(a)*l,.10+h*.75));grid('lf',lambda u,v,p0=p0,p2=p2,p3=p3,a=a:tuple(p0*(1-v)**2+p2*2*v*(1-v)+p3*v*v+V((-math.sin(a),math.cos(a),0))*(u-.5)*.050*math.sin(pi*min(1,v*1.02))**.7),4,10,lfm,PT)
WL_=empty('wl',(-.27,-.38,0),HS)
for i,(x,r_) in enumerate(((-.0,.12),(.095,-.10))):w=welly(WL_,'#ffd21a',.56,'#ffffff');w.location=(x,0,0);w.rotation_euler=(0,0,r_)
LT=empty('lt',(0,0,0),HS);fy=[emi('fy%d'%i,c,9) for i,c in enumerate(('#ffd070','#ff7a5a','#7ad0ff','#9cf07a'))];LB=[]
_p=[(-.50+1.0*i/30,0,1.25+.0-.10*abs(math.sin(i/30*pi*3))) for i in range(31)];LTW=tube('lw',_p,.0022,mat('wire','#2f5a34',.6),LT)
for i,p in enumerate(_p):LB.append(ball('lb',(.010,.010,.015),(p[0],p[1],p[2]-.014),fy[i%4],LT,12))
def lightson():
    P=[]
    for i,(x,_,z) in enumerate(_p):y=cy(x,z)-.012;P.append((x,y,z));LB[i].location=(x,y-.004,z-.014)
    setpts(LTW,P)
LET=quad('let',.128,.081,img('letm','letter.png',.8),A_)
def home(ks):   # {name: 0..1 pop}
    for k,e in(('mat',MAT_),('post',PB),('sign',SG),('bell',BL),('milk',MK),('plant',PT),('wel',WL_),('lights',LT)):
        v=ks.get(k,0);tree(e,v>.02)
        if v>.02:e.scale=(v,v,v)
    if ks.get('lights'):LT.scale=(1,1,1)
    if ks:PB.location.y=min(cy(.30,.55),cy(.30,.70),cy(.26,.6))-.002;SG.location.y=min(cy(0,.90),cy(.1,.75),cy(-.1,.75),cy(0,.75))-.010;BL.location.y=cy(-.235,.60)-.004;lightson()
# --- arrows on the floor, the sign STILL IN HERE
ARR=empty('arr',(0,0,0),A_)
def flatq(png,w,h,parent,loc,rz,bend=.02):
    m=img('fl_'+png,png,.9,True);o=grid('fq',lambda u,v:((u-.5)*w,(v-.5)*h,.004+bend*((2*u-1)**2*.35+(v-.5)**2*1.6*(.3+.7*u))),12,14,m,parent);o.location=loc;o.rotation_euler=(0,0,rz);return o
for p,x,y,r_ in(('ar1.png',.02,-2.55,.10),('ar2.png',-.06,-1.72,-.12),('ar3.png',.05,-.92,.08)):flatq(p,.38,.49,ARR,(x,y,0),r_,.03)
STL=quad('stl',.335,.214,img('stillm','still.png',.9),A_);PIN=ball('pin',.010,(0,0,0),mat('pinr','#ffd21a',.2,coat=1),A_,20)
def still(on,sw=0):
    STL.hide_render=not on;PIN.hide_render=not on
    if on:y=min(cy(0,.50),cy(.12,.40),cy(-.12,.40),cy(0,.36))-.012;STL.location=(.012,y,.330);STL.rotation_euler=(0,.05+sw,0);PIN.location=(.012,y-.008,.528)
# --- the other end of the wall: a little table with the phone, three pictures
W0=-3.6;TBL=empty('tbl',(W0+.18,-.05,0),A_);tl=mat('tealt','#1d8f8a',.35,coat=.5);lathe('tt',spl([(0,.655),(.165,.655),(.175,.665),(.175,.680),(.165,.688),(0,.688)]),tl,(0,0,0),TBL,72);tube('tl',[(0,0,.66),(0,0,.03)],.018,tl,TBL);TBL.scale=(1,1,1.42);lathe('tb',spl([(0,.03),(.05,.03),(.12,.012),(.13,0)]),tl,(0,0,0),TBL,56)
PHW=empty('phw',(W0+.18,-.10,.688),A_);PCw,RCw=phone(['call','idle'],PHW);PHW.rotation_euler=(1.18,0,-.06);PHW.location=(W0+.185,-.095,1.100);PHW.scale=(1.65,)*3
PST=box('st',(.07,.03,.03),(W0+.185,-.10,.990),mat('stand','#fff1d6',.4),A_,.005)
LMPB=empty('lmpb',(0,0,0),A_)
SHW=[]
def shadows(L,d,x0,c=.40):   # L = [(outline points, dx, dz, scale x)] on the wall round x0; d = towards the wall
    global col
    for o in SHW:bpy.data.objects.remove(o,do_unlink=True)
    SHW.clear();c_=col;col=CA;t=c/d.y;of=d*(-t)
    for P,dx,dz,sx in L:
        for q in P:
            m_=bpy.data.meshes.new('ws');m_.from_pydata([(a*sx,0,z) for a,z in q],[],[tuple(range(len(q)))]);o=link(bpy.data.objects.new('ws',m_),A_,SMX);o.location=V((x0+dx,WY,dz))+of;ghost(o);SHW.append(o)
    col=c_
# --- her place on the sofa: pouf, feet up, popcorn
SOF=empty('sof',(0,-1.72,0),A_);pf=mat('pouf','#1d7f86',.95,sheen=.6,bump=.8,scale=120);ball('pf',1,(0,0,.17),pf,SOF,64,lambda d:(math.copysign(abs(d[0])**.7,d[0])*.36,math.copysign(abs(d[1])**.7,d[1])*.27,math.copysign(abs(d[2])**.45,d[2])*.17));BWL=empty('bwl',(.225,.02,.335),SOF)
lathe('b',spl([(0,0),(.04,0),(.045,.008),(.085,.05),(.095,.075),(.090,.075),(.040,.012),(0,.010)]),mat('bowlm','#ffd21a',.25,coat=.9),(0,0,0),BWL,48);pcm=mat('popc','#fff0c4',.8,sss=.2,bump=.6,scale=140,c2='#ffd98a')
for i in range(80):a=rnd(0,6.28);r_=.080*math.sqrt(rnd(0,1));ball('pc',rnd(.009,.014),(r_*math.cos(a),r_*math.sin(a),.060+.034*(1-(r_/.08)**2)+rnd(-.004,.004)),pcm,BWL,8).scale=(rnd(.8,1.2),rnd(.8,1.2),rnd(.7,1.1))
PTY=empty('pty',(0,0,0),A_);_pc=[mat('pc%d'%i,c,.7) for i,c in enumerate(('#ffd21a','#12a6b8','#ff5fa8','#7ee04a','#ff7a1a'))];random.seed(14)
for i in range(70):
    o=quad('cf',.016,.012,_pc[i%5],PTY,True);o.location=(rnd(-.62,.62),rnd(-1.05,-.30),.003);o.rotation_euler=(rnd(-.2,.2),rnd(-.2,.2),rnd(0,3))
for i,(x,y,r_) in enumerate(((-.40,-.62,.4),(.12,-.50,-.5),(.40,-.72,1.0))):o=tube('sr',[(.030*math.cos(k*.8)+.013*k-.1,.030*math.sin(k*.8),.022+.018*math.sin(k*.8)) for k in range(22)],.0028,_pc[(i*2)%5],PTY);o.location=(x,y,0);o.rotation_euler=(0,0,r_)
G1,G2=Foot(SOF,'sa',.74,-1,'kid',legl=1.35),Foot(SOF,'sb',.74,1,'kid',legl=1.35)
# ================================================================== D her den: she sits, the curtain in front of her
CD=setcol('D');D0=empty('D',(20,0,0));dcu=mat('dcurt','#a30d3c',.9,sheen=.6,bump=.12,scale=260);DN,DL=nodes(dcu);B_(dcu,'Emission Color').default_value=lin('#ff2a3a');dcu.cycles.emission_sampling='NONE'
DCU=[]
for s in(-1,1):DCU.append(grid('dc',lambda u,v:(u,v,0),150,30,dcu,D0))
def dopen(o,t=0):   # 0 shut .. 1 pulled wide open
    DWI.hide_render=o>.02
    for l_,p in DLB:l_.location.x=math.copysign(.95-(.95-.60*o)*(.95-abs(p[0]))/.95,p[0])
    for s,g in zip((-1,1),DCU):
        U=np.linspace(0,1,151)[None].repeat(31,0);Vz=np.linspace(0,1,31)[:,None].repeat(151,1);x0=.95;x1=.0+.60*o;x=s*(x0+(x1-x0)*U-.012*(1-o)*(U>.9)*(.5+.5*np.sin(t*9)));ph=2*pi*8*U+.5*np.sin(5*U+s)+.3*np.sin(Vz*4);y=1.05+(.030+.030*o)*np.sin(ph)+.04*o*(1-Vz)*np.sin(t*7+s);g.data.vertices.foreach_set('co',np.stack([x,y,-.02+2.0*Vz],2).reshape(-1).astype('f4'));g.data.update()
rom=bpy.data.materials.new('room');rom.use_nodes=True
RMQ=quad('rq',3.2,2.4,screenm('room.png',2.1),D0);RMQ.location=(0,2.6,-.1)
MUMS=[]
q=arms_open()
for P in q:o=ext('mu',P,1.72,1.73,mat('msil','#7a1f3c',1,emit=.10),D0);MUMS.append(o)
box('df',(2.2,2.2,.02),(0,.1,-.01),mat('dfl','#b98a4e',.6),D0,0)
for s in(-1,1):box('dw',(.02,2.2,2.2),(s*.62,0,1.0),mat('dwl','#e9dcc0',.9),D0,0)
D1,D2=Foot(D0,'sa',.74,-1,'kid',legl=1.35),Foot(D0,'sb',.74,1,'kid',legl=1.35)
dfy=[(-.60+1.2*i/22,1.00-.0,1.02-.12*abs(math.sin(i/22*pi*2))) for i in range(23)];DWI=tube('dw_',dfy,.002,mat('wire','#2f5a34'),D0)
DLB=[(ball('dl',(.011,.011,.016),(p[0],p[1]-.01,p[2]-.014),fy[i%4],D0,12),p) for i,p in enumerate(dfy)]
cush('dc',.50,.40,.12,(0,.10,.03),(0,0,0),.05,CSM,D0)
for i,(x,z,r_,p) in enumerate(((-.60,.62,0,'house.png'),)):pass
PLD=empty('pld',(-.33,.56,.0),D0);lathe('pl',spl([(0,.004),(.070,.004),(.115,.017),(.118,.020),(.080,.014),(0,.009)]),mat('plate','#f6fbff'),(0,0,0),PLD,56);[tube('cr',[(-.034,0,.016),(.0,.010,.016),(.032,.004,.016)],.0075,cru,PLD).__setattr__('rotation_euler',(0,0,a)) for a in(.3,2.0)]
# ================================================================== G a column in the sun
CG=setcol('G');G0=empty('G',(40,0,0));mrb=img('marb','marble.png',.62,sx=1.6,sy=1.6);_N,_L=nodes(mrb);_h=_N.new('ShaderNodeHueSaturation');_h.inputs['Value'].default_value=.80;_h.inputs['Saturation'].default_value=1.7;_L.new(next(q for q in _N if q.type=='TEX_IMAGE').outputs[0],_h.inputs['Color']);_L.new(_h.outputs[0],B_(mrb,'Base Color'))
CR_=.27
def colf(u,v,R=CR_):
    a=2*pi*u;k=(u*20)%1;fl=.055*math.sin(pi*k)**.8;z=4.2*v;r=R*(1-.10*v)*(1-fl);return(r*math.cos(a),r*math.sin(a),z)
grid('col',colf,400,10,mrb,G0,lambda u,v:(u*1.7,v*4.2/1.7*1.6))
for i,(w_,z0,z1) in enumerate(((2.3,-.16,0),(3.1,-.34,-.16),(4.2,-.54,-.34))):box('sp',(w_*1.6,w_*.82,z1-z0),(0,.25,(z0+z1)/2),mrb,G0,.010)
o=grid('col2',lambda u,v:colf(u,v),300,4,mrb,G0,lambda u,v:(u*1.7,v*3));o.location=(1.55,2.1,0);o=grid('col3',lambda u,v:colf(u,v),300,4,mrb,G0,lambda u,v:(u*1.7,v*3));o.location=(-1.5,3.0,0)
SEA_=quad('sea',11,13.75,screenm('sea.png',1.0),G0);SEA_.location=(0,9,-4.0-.0)
box('gd',(14,5,.05),(0,3.5,-.58),mat('sand','#e2c48e',.95,bump=.6,scale=30,c2='#cfae78'),G0,0)
skn=mat('skin','#d98f62',.55,sss=.2);lea=mat('leath','#7a3f1a',.6,bump=.3,scale=80)
def sfoot(x,y,yaw,s):   # a bare little foot in a sandal, toe to -y
    e=empty('sf',(x,y,.012),G0);e.rotation_euler=(0,0,yaw)
    P=smoothT([(.075,.026,.044),(.055,.029,.050),(.02,.030,.052),(-.02,.032,.042),(-.055,.037,.030),(-.080,.036,.022),(-.092,.026,.015)],5);n=len(P)-1
    grid('f',lambda u,v:(lambda q:(q[1]*math.cos(2*pi*u)+s*.004,q[0],max(0,q[2]*.5+q[2]*.62*math.sin(2*pi*u))))(P[int(round(v*n))]),36,n,skn,e);ball('hl',(.027,.026,.026),(0,.072,.024),skn,e,28);lathe('an',spl([(.027,.03),(.025,.075),(.030,.13),(.040,.22),(.042,.30)]),skn,(0,.055,0),e,32)
    for i in range(5):r_=.0135-.0016*i;ball('t',(r_*.86,r_*1.35,r_*.9),(s*(.0245-.0132*i),-.099+.0050*i+.0012*i*i,r_*.85),skn,e,18)
    Q=[(.047*math.cos(a)*(1.0 if math.sin(a)<0 else .82),-.012+.112*math.sin(a)) for a in [k*2*pi/40 for k in range(40)]];mesh('so',[(a,b,z) for z in(-.012,.001) for a,b in Q],[tuple(range(40))[::-1],tuple(range(40,80))]+[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)],lea,e,False)
    for y0,h,w in((-.058,.036,.041),(-.022,.052,.038)):tube('st',[(-w,y0,.0),(-w*.8,y0,h*.72),(0,y0,h*1.06),(w*.8,y0,h*.72),(w,y0,.0)],.0050,lea,e)
    tube('st2',[(.031*math.cos(a),.055+.031*math.sin(a),.078) for a in [k*2*pi/16 for k in range(16)]],.0048,lea,e,cyc=True);tube('st3',[(0,-.022,.054),(0,.012,.066),(0,.024,.078)],.005,lea,e);return e
GF=[sfoot(-.325,-.05,-.50,-1),sfoot(.325,-.05,.50,1)]
SKC=empty('skc',(0,0,0),G0);SKF=[sfoot(-.062,0,.55,-1),sfoot(.062,0,.75,1)]
for q in SKF:q.parent=SKC
tun=mat('tunic','#fff4dc',.9,sheen=.4,bump=.3,scale=120);tbl_=mat('tband','#2f6fd0',.8)
for s in(-1,1):
    def tf(u,v,s=s):a=s*(.10+.24*u);z=.30+.55*v;return(s*(.20+.205*(1-.45*v)*u+.010*math.sin(u*22+s)),.10+.022*math.sin(u*20+v*2),z+.012*math.sin(u*13)*(1-v))
    grid('tn',tf,40,12,tun,G0);grid('tb',lambda u,v,s=s:(lambda p:(p[0]+s*.001,p[1]-.003,p[2]))(tf(u,.03+.09*v,s)),40,2,tbl_,G0)
grid('stn',lambda u,v:((.150-.045*v+.012*math.sin(2*pi*u*9)*(1-v))*math.cos(2*pi*u),.04+(.120-.030*v+.012*math.sin(2*pi*u*9+1)*(1-v))*math.sin(2*pi*u),.285+.62*v+.008*math.sin(2*pi*u*5)*(1-v)),90,16,mat('tunic2','#e8893a',.9,sheen=.4,bump=.3,scale=120),SKC);grid('stb',lambda u,v:((.1505-.045*(.03+.09*v)+.012*math.sin(2*pi*u*9)*(1-(.03+.09*v)))*1.01*math.cos(2*pi*u),.04+(.121-.030*(.03+.09*v)+.012*math.sin(2*pi*u*9+1)*(1-(.03+.09*v)))*1.01*math.sin(2*pi*u),.285+.62*(.03+.09*v)+.008*math.sin(2*pi*u*5)),90,2,mat('tband2','#fff1d0',.8),SKC)
# a toy horse on wheels
TH=empty('th',(.40,-.62,0),G0);TH.rotation_euler=(0,0,-.45);TH.scale=(1.05,)*3;wd=wood_('toyw','#b5702f',3,.6);ext('hb',[(-.075,.060),(-.060,.030),(-.040,.030),(-.034,.062),(.030,.062),(.036,.030),(.056,.030),(.060,.078),(.074,.120),(.108,.112),(.112,.130),(.078,.158),(.062,.156),(.040,.116),(-.050,.112),(-.082,.100)],-.014,.014,wd,TH,.004);box('hp',(.16,.06,.012),(0,0,.026),wd,TH,.003)
for x in(-.055,.055):
    for y in(-.034,.034):o=lathe('hw',[(0,-.006),(.021,-.006),(.021,.006),(0,.006)],mat('rdw','#c23b22',.6),(x,y,.021),TH,28);o.rotation_euler=(pi/2,0,0)
tube('hs',[(.08,0,.03),(.14,-.02,.004),(.20,.03,.003),(.27,.0,.003)],.0022,mat('twine','#c89a5a'),TH)
GSH=[]
def gshadow(x,on=True,k=0):   # the other child comes round: only the shadow, thrown on the steps and the column
    global col
    for o in GSH:bpy.data.objects.remove(o,do_unlink=True)
    GSH.clear()
    if not on:return
    c_=col;col=CG
    for P in seeker(k):
        m_=bpy.data.meshes.new('gs');m_.from_pydata([(a,0,z) for a,z in P],[],[tuple(range(len(P)))]);o=link(bpy.data.objects.new('gs',m_),G0,SMX);o.location=(x-40,-.92,-.10);ghost(o);GSH.append(o)
    col=c_
# ================================================================== P a table: the score of the game, crayons, the phone
CP=setcol('P');P0=empty('P',(60,0,0));quad('tp',.132,.244,img('scorem','score.png',.9),P0,True).location=(.0,.008,0);SC_=quad('tpb',4,4,mat('tabl','#f28a3c',.6,bump=.05,scale=50),P0,True);SC_.location=(0,0,-.004)
PH=empty('ph',(0,0,.002),P0);PCc,SC=phone(['c0','c1','c2','l0','l1'],PH)
for i,(x,y,r_,c) in enumerate(((-.056,-.015,.12,'#d0202e'),(-.060,-.115,-.1,'#2f5fa8'),(.058,-.105,.10,'#ffb300'),(.062,-.01,-.14,'#12a6b8'))):
    o=lathe('cr',[(0,0),(.0055,.0),(.0055,.072),(.0018,.086),(0,.087)],mat('cr'+c,c,.5,coat=.2),(x,y,.0058),P0,18);o.rotation_euler=(pi/2,0,r_)
