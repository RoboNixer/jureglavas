#HELP
#LIGHT
#FURMAT
#FUR
#KNIT
#KUV
def recalc(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def decal(png,w,h,parent,loc,rot=(0,0,0),rough=.6,alpha=True):
    m=img('dc_'+png,png,rough,alpha) if 'dc_'+png not in bpy.data.materials else bpy.data.materials['dc_'+png];o=quad('dc',w,h,m,parent);o.location=loc;o.rotation_euler=rot;return o
def paperq(png,w,h,parent,curl=.012):   # a note that stands, its corners curl
    m=img('pq_'+png,png,.85);e=empty('pq',(0,0,0),parent)
    grid('pq',lambda u,v:((u-.5)*w,-curl*((2*u-1)**2*.6+max(0,v-.55)**2*3),v*h),16,16,m,e);return e
# ================================================================== THE 46 TUBS (metres, origin = middle of the base)
KIND=[(.176,.126,.062,.024),(.126,.126,.078,.022),(.134,.094,.052,.018),(.118,.118,.072,None),(.100,.100,.102,None),(.216,.150,.080,.026)]
def rr(w,d,r,n=6):return [(cx+r*math.cos(a0+k/(n-1)*pi/2),cy+r*math.sin(a0+k/(n-1)*pi/2)) for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,pi/2),(-w/2+r,-d/2+r,pi),(w/2-r,-d/2+r,1.5*pi)) for k in range(n)]
def tubmesh(k,lid=True,body=True):
    w,d,h,r=KIND[k];P=rr(w,d,r) if r else [(w/2*math.cos(2*pi*j/40),d/2*math.sin(2*pi*j/40)) for j in range(40)];N=len(P);V_=[];F_=[];M_=[]
    def ring(s,z,s2=None):V_.extend((x*s,y*(s2 or s),z) for x,y in P);return len(V_)//N-1
    def skin_(a,b,m):
        for j in range(N):F_.append((a*N+j,a*N+(j+1)%N,b*N+(j+1)%N,b*N+j));M_.append(m)
    def cap(a,m,up=True):F_.append(tuple(a*N+j for j in(range(N) if up else range(N-1,-1,-1))));M_.append(m)
    zl=h-.013
    if body:
        b0=ring(.80,0);b1=ring(.835,.002);b2=ring(.85,.006);b3=ring(.905,zl*.74);b4=ring(.94,zl-.002);cap(b0,0,False);skin_(b0,b1,2);skin_(b1,b2,2);skin_(b2,b3,2);skin_(b3,b4,0)
    if lid:
        z0=zl-.004;q=[ring(.955,z0),ring(1.0,z0),ring(1.0,h-.0035),ring(.985,h-.0008),ring(.955,h),ring(.925,h),ring(.905,h-.0045),ring(.78,h-.0045),ring(.765,h-.0030)]
        for a,b in zip(q,q[1:]):skin_(a,b,1)
        cap(q[-1],1)
    me=bpy.data.meshes.new('tub%d'%k);me.from_pydata(V_,[],F_);me.polygons.foreach_set('use_smooth',[True]*len(F_));me.polygons.foreach_set('material_index',M_);me.set_sharp_from_angle(angle=math.radians(38));return me
def plast(n,c,ro=.30):return mat(n,c,ro,sss=.12,coat=.25)
LIDC=['#e8192c','#0aa5b8','#ffb800','#2f9e44','#ff6a13','#1f4fd8','#ff5fa2','#8a3ffc','#c3e01f','#fff3df']
BODC=['#f3efe6','#dff0f2','#fdeec9','#e4f2dc','#fbe0cf','#dfe6fb','#fbdfe9','#e9dffb','#f1f5cf','#f3efe6']
FOOD=[('stew','#8a3f16','#5b230b'),('crumb','#d99b45','#a7601f'),('roast','#e0a336','#b26a14'),('lasag','#d8472a','#f0c56a'),('pea','#6f9c2c','#4f7a1c'),('gravy','#6b3414','#552608'),('curry','#e39a12','#c06a08'),('sprou','#5a9a35','#8cc255'),('rice','#fbeccb','#efd9a8'),('trif','#e84a6a','#ffd9c0'),('goul','#b5331a','#7a1a0c'),('soup','#f0631e','#d9480f')]
FM=[mat('f_'+n,c,.45,coat=.35,c2=c2,scale=34,bump=.3) for n,c,c2 in FOOD]
LM=[plast('lid%d'%i,c) for i,c in enumerate(LIDC)];BM=[plast('bod%d'%i,c,.38) for i,c in enumerate(BODC)]
TM=[tubmesh(k) for k in range(6)];LMESH=[tubmesh(k,True,False) for k in range(6)]
NT=46;_q=random.Random(7)
_K=[0]*11+[1]*11+[2]*8+[3]*7+[4]*5+[5]*4;_q.shuffle(_K);TK=_K;TC=[(i*7+_q.randrange(3))%10 for i in range(NT)];TF=[(i*5+_q.randrange(2))%12 for i in range(NT)]
class Tub:   # i = which one of the 46
    def __init__(s,i,parent,full=False,me=None,label=False):
        s.k=TK[i];o=bpy.data.objects.new('T%d'%i,me or TM[s.k]);col.objects.link(o);o.parent=parent;s.o=o
        if len(o.data.materials)==0:
            for _ in range(3):o.data.materials.append(LM[0])
        for sl,m in zip(o.material_slots,(BM[TC[i]],LM[TC[i]],FM[TF[i]] if full else BM[TC[i]])):sl.link='OBJECT';sl.material=m
        s.w,s.d,s.h,_=KIND[s.k];s.lab=None
        if label:
            ww=min(.098,s.w*.74);q=decal(f'tp{TF[i]}.png',ww,ww*.276,o,(0,0,0),rough=.9)
            if KIND[s.k][3]:q.location=(0,-s.d/2*.890-.0016,s.h*.15);q.rotation_euler=(-.10 if s.k!=2 else -.09,0,0)
            else:
                bpy.data.objects.remove(q,do_unlink=True);r=s.w/2*.905+.0010;a=ww/2/r;q=grid('dc',lambda u,v:(r*math.sin(a*(2*u-1)),-(r-.003+.005*v)*math.cos(a*(2*u-1)),s.h*.28+ww*.276*v),16,2,bpy.data.materials[f'dc_tp{TF[i]}.png'],o)
            s.lab=q
def stack_shelves(X0,X1,shelves,rows,fill,seed=3,order=None,gap=.004):   # (z, clear height) per shelf -> placed tubs [(i,x,y,z,rz)]
    r=random.Random(seed);left=list(order or range(NT));out=[]
    for y in rows:
        for z,hh in shelves:
            x=X0
            while left:
                pick=None
                for i in left[:14]:
                    if x+KIND[TK[i]][0]<=X1:pick=i;break
                if pick is None:break
                w=KIND[TK[pick]][0];zz=z;base=pick;n=0
                while True:
                    c=[i for i in left if KIND[TK[i]][0]<=w+.002 and KIND[TK[i]][0]>w*.62 and zz+KIND[TK[i]][2]<=z+hh]
                    i=pick if n==0 else (c[0] if c else None)
                    if i is None:break
                    out.append((i,x+w/2+r.uniform(-.004,.004)*(n>0),y+r.uniform(-.006,.006),zz,r.uniform(-.05,.05)));zz+=KIND[TK[i]][2]+.0004;left.remove(i);n+=1
                    if n>=fill:break
                x+=w+gap+r.uniform(0,.004)
    return out,left
# ================================================================== A: my kitchen. Worktop top z=0, wall y=.30, viewer towards -y
CA=setcol('A');A=empty('A')
PLUM=mat('plum','#6a1f52',.38,coat=.35,bump=.03,scale=200);PLI=mat('plumin','#ffe7c9',.55)
TIL=boxm('tile','tile.png','tile_h.png',.62,.31,.22,.7,.004);B_(TIL,'Coat Weight').default_value=.8;B_(TIL,'Coat Roughness').default_value=.08
box('wal',(2.6,.04,.62),(0,.32,.24),TIL,A,0);box('wal2',(2.6,.04,1.0),(0,.325,1.05),mat('wpl','#ffd9c4',.9),A,0)
TER=imgmat('terr',I('terr.png'),0,.22);o=box('top',(2.6,.66,.036),(0,-.01,-.018),TER,A,.006);o.data.uv_layers.new()
_l=o.data.uv_layers[0]
for q in o.data.loops:c_=o.data.vertices[q.vertex_index].co;_l.data[q.index].uv=((c_.x+1.3)/1.0,(c_.y+.33+c_.z*2)/.70)
def shaker(w,h,loc,parent,m=PLUM,d=.020,fr=.050):   # cupboard door / drawer front, origin = centre of the front face
    e=empty('sh',loc,parent);box('p',(w,d*.6,h),(0,d*.5,0),m,e,.001)
    for a in(-1,1):box('s',(fr,d,h),(a*(w/2-fr/2),0+.004,0),m,e,.0025);box('r',(w-2*fr,d,fr),(0,.004,a*(h/2-fr/2)),m,e,.0025)
    return e
def knob(parent,loc,r=.014):
    e=empty('kn',loc,parent);lathe('k',spl([(.006,0),(.006,.010),(r,.016),(r*1.02,.022),(r*.8,.027),(0,.028)],4),brass,(0,0,0),e,28).rotation_euler=(pi/2,0,0);return e
for x in(-.99,-.33,.33,.99):
    box('un',(.655,.55,.8),(x,.04,-.45),mat('und','#3a0f2c',.7),A,0);s_=shaker(.640,.200,(x,-.262,-.150),A);knob(s_,(0,-.006,.0));shaker(.640,.40,(x,-.262,-.46),A)
CB0,CB1,CX_,CYF,CYB=.470,1.080,.330,-.040,.300;SHZ=[(.488,.192),(.692,.180),(.884,.180)]
CUP=empty('cupb',(0,0,0),A)
for a in(-1,1):box('cs',(.018,.335,.610),(a*(CX_-.009),.132,.775),PLUM,CUP,.001);box('csi',(.002,.320,.58),(a*(CX_-.019),.138,.775),PLI,CUP,0)
box('cb',(.66,.335,.018),(0,.132,.479),PLUM,CUP,.001);box('cbi',(.624,.322,.002),(0,.138,.4885),PLI,CUP,0);box('ct',(.66,.335,.018),(0,.132,1.071),PLUM,CUP,.001);box('bk',(.64,.004,.60),(0,.288,.775),PLI,CUP,0)
for z in(.683,.875):box('sf',(.624,.300,.016),(0,.138,z),PLI,CUP,.002)
for x in(-.99,.99):box('nb',(.655,.335,.61),(x,.132,.775),PLUM,A,.001);s_=shaker(.645,.600,(x,-.050,.775),A);knob(s_,(-.27 if x>0 else .27,-.006,-.235))
DL=empty('dl',(-.327,-.040,.775),A);DRR=empty('dr',(.327,-.040,.775),A);s_=shaker(.325,.600,(.163,-.010,0),DL);knob(s_,(.128,-.006,-.235));s_=shaker(.325,.600,(-.163,-.010,0),DRR);knob(s_,(-.128,-.006,-.235))
def doors(a,b=None):DL.rotation_euler=(0,0,-a);DRR.rotation_euler=(0,0,a if b is None else b)   # 0 shut, ~1.9 wide open
RBM=mat('rband','#2fb344',.45,sss=.2);RBD=[tube('rb',[(0,0,0)]*16,.0030,RBM,A,cyc=True) for _ in range(2)]
def band(on,a=0,stretch=1.0,seed=0):   # rubber band round the two knobs; follows the doors
    for i,o in enumerate(RBD):
        o.hide_render=not on
        if not on:continue
        kl=V((-.327+.291*math.cos(a)+.0*math.sin(a)-.026*math.sin(a),-.040-.291*math.sin(a)-.026*math.cos(a),.540));kr=V((-kl.x,kl.y,.540));P=[];R_=.0095+.002*i;dy=.0045*(i-.5)*2
        for k in range(16):
            u=2*pi*k/16;c=kr if math.cos(u)>0 else kl;P.append((c.x+R_*math.cos(u)*1.1+ (0 if abs(math.cos(u))>.4 else 0),c.y+dy,c.z+R_*math.sin(u)*(1.0 if abs(math.cos(u))>.3 else .92)))
        setpts(o,P)
FLYB=tube('flyb',[(.030*math.cos(k*pi/6)*(1+.35*math.sin(k*pi/3)),.004*math.sin(k*2.1),.017*math.sin(k*pi/6)) for k in range(12)],.0030,RBM,A,cyc=True)
LAY,LEFT=stack_shelves(-.306,.306,[(SHZ[0][0]+.0012,.186),(SHZ[1][0]+.0002,.176),(SHZ[2][0]+.0002,.176)],(.035,.185),4,5)
TA=[Tub(i,A) for i in range(NT)]
_L={i:(x,y,z,r) for i,x,y,z,r in LAY}
LIDS=[]   # loose lids that fly out too
for j in range(9):
    o=bpy.data.objects.new('L%d'%j,LMESH[(j*5+1)%6]);col.objects.link(o);o.parent=A;o['k']=(j*5+1)%6
    if len(o.data.materials)==0:[o.data.materials.append(LM[0]) for _ in range(3)]
    for sl in o.material_slots:sl.link='OBJECT';sl.material=LM[(j*3+2)%10]
    LIDS.append(o)
def tubs_home():
    for i in range(NT):
        o=TA[i].o;o.hide_render=i not in _L
        if i in _L:x,y,z,r=_L[i];o.location=(x,y,z);o.rotation_mode='XYZ';o.rotation_euler=(0,0,r)
    for o in LIDS:o.hide_render=True
def tubs_off():
    for o in [q.o for q in TA]+LIDS:o.hide_render=True
# ---------------------------------------------------------------- the hot-water bottle, the bowl, the soup
BOT=empty('bot',(0,0,0),A);KB=knitm('kbot','st_bot.png');KRB=knitm('krb',c='#0a7f8c');RUB=mat('rubr','#d3162b',.42,coat=.3)
RUB=mat('rubber','#1257d6',.40,coat=.25,sss=.05);RUB2=mat('rubber2','#0d45b0',.42,coat=.2)
def bw(z):return float(np.interp(z,[0,.004,.012,.026,.045,.19,.214,.232,.246,.262,.30],[.062,.082,.096,.104,.107,.107,.100,.082,.056,.030,.028]))
def bt(z):return float(np.interp(z,[0,.010,.03,.06,.12,.19,.225,.25,.27,.30],[.004,.010,.020,.027,.030,.027,.020,.017,.0165,.0165]))
def botf(u,v):   # flat body: ribs on the big panel, smooth border, a moulded edge all round
    z=.280*v;a=2*pi*u;c,s=math.cos(a),math.sin(a);W_=bw(z);x=math.copysign(abs(c)**.80,c)*W_;q=abs(x)/W_;y=math.copysign(abs(s)**.55,s)*bt(z)
    pan=sm((.080-abs(x))/.004)*sm((z-.030)/.004)*sm((.200-z)/.004);y+=math.copysign(1,s)*pan*(.0026*(max(0,math.cos(x*2*pi/.0098)))**.7+.0006);return(x,y,z)
grid('btl',botf,520,150,RUB,BOT)
def edgep(k):return [(sg*(bw(z)+.0015),0,z) for sg,z in k]
_e=[(1,z) for z in np.linspace(.004,.246,40)]+[(-1,z) for z in np.linspace(.246,.004,40)]
grid('rim',lambda u,v:(lambda p,q:(p[0]+math.copysign(1,p[0])*.0045*math.cos(2*pi*v),.0030*math.sin(2*pi*v),p[2]))(edgep([_e[min(79,int(u*79+.5))]])[0],0),79,10,RUB2,BOT)
tabm=RUB2   # the little hanging tab with its hole
grid('tab',lambda u,v:((.0085+.0105*(.5+.5*math.cos(2*pi*v)))*math.cos(2*pi*u)*1.25,.0028*math.sin(2*pi*v),-.010+(.0085+.0105*(.5+.5*math.cos(2*pi*v)))*math.sin(2*pi*u)),48,12,RUB2,BOT)
for z in(.268,.279,.290):tube('nr',[(.0295*math.cos(a),.0185*math.sin(a),z) for a in [k*2*pi/24 for k in range(24)]],.0024,RUB2,BOT,cyc=True)
lathe('nk',spl([(.028,.270),(.0255,.300),(.026,.314),(.034,.330),(.0365,.338),(.0340,.340),(.024,.322),(.020,.300)],5),RUB,(0,0,0),BOT,56).scale=(1.0,.72,1)
STP=empty('stp',(0,0,.318),BOT);wst=mat('stopw','#fff3df',.35,coat=.5);lathe('s1',spl([(.016,-.01),(.016,.018),(.021,.020),(.021,.028),(0,.030)],3),wst,(0,0,0),STP,36);cush('s2',.040,.010,.026,(0,0,.042),(0,0,0),.05,wst,STP,.0)
TAG=empty('tag',(0,0,0),A);TGQ=paperq('n_new.png',.074,.0876,TAG,.004);TGQ.location=(0,0,-.100);TGS=tube('tgs',[(0,0,0)]*4,.0009,mat('string','#c33a2a',.8),A)
BWL=empty('bwl',(-.012,-.150,0),A);cer=mat('cer','#fff8ee',.14,coat=1);cob=mat('cob','#1f49c4',.14,coat=1)
lathe('bw',spl([(0,.006),(.030,.006),(.036,0),(.042,.001),(.044,.010),(.070,.026),(.088,.052),(.093,.070),(.0905,.071),(.084,.053),(.066,.030),(.030,.014),(0,.012)],5),cer,(0,0,0),BWL,72);tube('bwr',[(.0918*math.cos(a),.0918*math.sin(a),.0705) for a in [k*2*pi/40 for k in range(40)]],.0023,cob,BWL,cyc=True)
SOUPM=mat('soupm','#ea330c',.30,coat=.25,sss=.15);SOUP=grid('soup',lambda u,v:(v*math.cos(2*pi*u),v*math.sin(2*pi*u),0),96,40,SOUPM,BWL);SOUPM2=mat('soups','#ef3f12',.10,coat=1)
STR=tube('str',[(0,0,0)]*9,.0085,SOUPM2,A,rad=[1.25,1.15,1.05,.95,.88,.82,.78,.8,1.1],res=6)
LEAFM=mat('basil','#2f8f2a',.4,coat=.3,sss=.2);BAS=[]
for k,(r_,a_) in enumerate(((.050,2.4),(.058,3.3),(.040,4.2),(.062,.9))):
    o=ball('bs',1,(0,0,0),LEAFM,BWL,20,lambda d:(d[0]*.0085,d[1]*.013*(1-.3*d[1]),d[2]*.0012+.004*d[0]*d[0]));o['r']=r_;o['a']=a_;BAS.append(o)
CRT=[]
for k,(r_,a_) in enumerate(((.034,2.9),(.066,2.0),(.060,4.9),(.071,3.9),(.045,.3))):o=box('ct',(.013,.013,.010),(0,0,0),mat('crou','#d9952f',.85,bump=.8,scale=300,c2='#b86e18'),BWL,.002);o['r']=r_;o['a']=a_;CRT.append(o)
DRP=[ball('dp',.0022,(0,0,0),SOUPM2,A,12) for _ in range(9)]
def soup(level,t,hit=(.010,.0),pour=1):   # level 0..1
    z0=.026+.034*level;R_=float(np.interp(z0,[.014,.030,.053,.066],[.030,.066,.084,.0885]))-.0006;me=SOUP.data;n=(96+1);co_=np.zeros(((40+1)*n,3),'f4')
    for j in range(41):
        for i in range(n):
            a=2*pi*i/96;r=R_*j/40;x,y=r*math.cos(a),r*math.sin(a);d=math.hypot(x-hit[0],y-hit[1]);co_[j*n+i]=(x,y,z0+pour*(.0026*math.sin(d*330-t*30)*math.exp(-d*26)+.004*math.exp(-(d/.010)**2)))
    me.vertices.foreach_set('co',co_.ravel());me.update()
    for o in BAS+CRT:
        r_=o['r']/.086*R_;a_=o['a']+.35*math.sin(t*.7+o['a']);o.location=(r_*math.cos(a_),r_*math.sin(a_),z0+.0015+.0012*math.sin(t*9+a_*3)*pour);o.rotation_euler=(.1*math.sin(t*8+a_),0,a_*2+t*.4)
    return z0
def pour(t,at,tilt,level,on=1):   # `at` = where the mouth of the bottle is, tilt: 0 upright, pi/2 lying, neck to the left
    d=V((-math.sin(tilt),0,math.cos(tilt)));BOT.rotation_euler=(0,-tilt,0);BOT.location=V(at)-d*.337;STR.hide_render=not on;z0=soup(level,t,pour=on);m_=V(at)-d*.022+V((-.004,0,-.004));e=V((-.002,-.150,z0-.002));P=[]
    for k in range(9):u=k/8;x=m_.x+(e.x-m_.x)*(1-(1-u)**2);z=m_.z+(e.z-m_.z)*(.30*u+.70*u*u);P.append((x+.0012*math.sin(t*23+k*1.7)*u,m_.y+(e.y-m_.y)*u+.0012*math.cos(t*19+k*2.1)*u,z))
    setpts(STR,P)
    for k,o in enumerate(DRP):
        u=(t*2.6+k/9)%1;a=k*2.4+math.floor(t*2.6+k/9)*1.3;o.hide_render=not on;o.location=(e.x+.052*u*math.cos(a),e.y+.045*u*math.sin(a),e.z+.004+.10*u*(1-u)*(1+.4*math.sin(k)));s_=.55+.45*((k*7)%5)/4;o.scale=(s_,)*3
#MITT
def glove(loc,rot):GMT.location=loc;MA_.rotation_euler=rot
# ---------------------------------------------------------------- what Gran used instead
def put(e,p,rz=0,sq=0):e.location=p;e.rotation_euler=(0,0,rz);e.scale=(1+sq*.5,1+sq*.5,1-sq)
def tape_(parent,n,w,loc,r,rx=0):   # masking tape bent round something of radius r
    m=img(f'dc_tp{n}.png',f'tp{n}.png',.9,True) if f'dc_tp{n}.png' not in bpy.data.materials else bpy.data.materials[f'dc_tp{n}.png'];a=w/2/r;o=grid('tp',lambda u,v:(r*math.sin(a*(2*u-1)),-r*math.cos(a*(2*u-1)),w*.276*v),20,2,m,parent);o.location=loc;o.rotation_euler=(rx,0,0);return o
GLS=glassm('glsj','#f6fbfa',1.0)
JAR=empty('jar',(0,0,0),A);lathe('ji',spl([(0,.006),(.044,.006),(.049,.014),(.049,.112),(.0,.114)],3),mat('lentil','#f07a12',.35,coat=.4,c2='#d95a08',scale=70,bump=.15),(0,0,0),JAR,48);lathe('jo',spl([(.046,.001),(.053,.008),(.054,.110),(.052,.128),(.044,.142),(.044,.152)],4),GLS,(0,0,0),JAR,56)
def clothf(u,v):
    a=2*pi*u;w=math.sin(a*11)*max(0,v-.62)/.38;r=.0465*min(1,v/.50)**.9+max(0,v-.55)*.040+.0050*w;z=.166-.0*v if v<.5 else .166-.024*sm((v-.5)/.14)-.026*max(0,v-.62)/.38;return(r*math.cos(a),r*math.sin(a),z+.003*math.cos(min(1,v/.5)*pi/2))
grid('clo',clothf,176,30,img('ging','ging.png',.9,sheen=.3),JAR,lambda u,v:(.5+.47*v*math.cos(2*pi*u),.5+.47*v*math.sin(2*pi*u)));tube('cst',[(.0505*math.cos(a),.0505*math.sin(a),.1425) for a in [k*2*pi/36 for k in range(36)]],.0018,mat('twine','#c9a066',.9),JAR,cyc=True)
for q in(-1,1):tube('cb',[(.002*q,-.0505,.1425),(.014*q,-.056,.150),(.022*q,-.056,.142),(.012*q,-.055,.137),(.002*q,-.0505,.1425)],.0014,mat('twine','#c9a066',.9),JAR)
_jl=tape_(JAR,11,.082,(0,0,.040),.0548);_jl.data.materials.clear();_jl.data.materials.append(img('tpjam','tpjam.png',.9,True))
for v_ in _jl.data.vertices:v_.co.z*=1.75
TPO=empty('tpo',(0,0,0),A);TPO.scale=(1.25,)*3;tpm=mat('tpm','#1f55d6',.14,coat=.9);dot=mat('mdot','#fffaf0',.25,coat=.8);lathe('tb',spl([(0,0),(.045,0),(.050,.004),(.078,.04),(.082,.066),(.070,.098),(.045,.114),(.040,.115)],4),tpm,(0,0,0),TPO,64)
TLID=empty('tlid',(0,0,0),TPO);lathe('tl',spl([(.044,.114),(.040,.124),(.02,.132),(.006,.134),(.007,.140),(.012,.146),(.008,.153),(0,.154)],4),tpm,(0,0,0),TLID,48);tube('tsp',[(-.066,0,.045),(-.105,0,.060),(-.118,0,.095),(-.138,0,.112)],.0105,tpm,TPO,rad=[1.5,1.15,.85,.75]);tube('thd',[(.062,0,.095),(.108,0,.105),(.120,0,.065),(.076,0,.030)],.0065,tpm,TPO)
for j,(z,rz_,n_) in enumerate(((.030,.0705,11),(.090,.0745,11))):
    for k in range(n_):
        a=(k+.5*j)/n_*2*pi
        if j==0 or abs(((a+pi/2+pi)%(2*pi))-pi)>.0:ball('td',(.0085,.0085,.0085),((rz_-.0055)*math.cos(a),(rz_-.0055)*math.sin(a),z),dot,TPO,16)
tape_(TPO,5,.080,(0,0,.0485),.0835,.05)
VAS=empty('vas',(0,0,0),A)
def vr(z):return float(np.interp(z,[0,.015,.05,.09,.13,.17,.205,.23,.27],[.040,.045,.058,.064,.061,.051,.043,.046,.055]))
lathe('vg',spl([(.0,.0),(.044,.001)]+[(vr(z)+.004,z) for z in(.02,.07,.12,.17,.22,.265)]+[(vr(.265)+.001,.266)],3),GLS,(0,0,0),VAS,64)
for z0,z1,n,c,ro,k in((.012,.050,'sponge2','#e0ad5a',.95,.9),(.050,.092,'jelly','#d4102c',.08,0),(.092,.136,'custard','#ffc52b',.25,0),(.136,.158,'sponge2','#e0ad5a',.95,.9),(.158,.196,'jelly','#d4102c',.08,0),(.196,.232,'custard','#ffc52b',.25,0)):
    w_=lambda z,a:0
    lathe('vl',[(0,z0+.0005)]+[(vr(z0+(z1-z0)*q/5),z0+(z1-z0)*q/5+(.0005 if q==0 else -.0003 if q==5 else 0)) for q in range(6)]+[(0,z1)],mat(n,c,ro,bump=k,scale=130,coat=.6 if n!='sponge2' else 0,sss=.15 if n!='sponge2' else 0),(0,0,0),VAS,64)
CRMM=mat('cream','#fff8ea',.45,sss=.25,coat=.2)
grid('crc',lambda u,v:((.056*(1-v)**.8*(1+.09*math.sin(2*pi*u*7+v*7)))*math.cos(2*pi*u),(.056*(1-v)**.8*(1+.09*math.sin(2*pi*u*7+v*7)))*math.sin(2*pi*u),.234+.052*v**.75),112,24,CRMM,VAS)
ball('chr',.0135,(.004,-.012,.290),mat('cherry','#d00a26',.10,coat=1),VAS,28);tube('chs',[(.004,-.012,.302),(.008,-.014,.314),(.018,-.014,.326)],.0010,mat('chst','#4d7a1f',.6),VAS)
def daisy(p,c0,c1,tl):
    e=empty('dai',p[-1],VAS);e.rotation_euler=tl;tube('ds',p,.0022,mat('stemg','#3f9a3a',.5),VAS)
    for k in range(13):
        a=2*pi*k/13;o=ball('dp',1,(.020*math.cos(a),.020*math.sin(a),.002),mat(c0,c0,.6,sss=.3),e,14,lambda d:(d[0]*.0150,d[1]*.0056,d[2]*.0014+.002*d[0]*d[0]));o.rotation_euler=(0,-.12,a)
    ball('dc',(.0090,.0090,.0055),(0,0,.003),mat(c1,c1,.8,bump=1,scale=300),e,20)
daisy([(-.012,.004,.24),(-.030,.0,.31),(-.052,-.004,.365)],'#fffaf0','#ffbe1e',(1.15,-.35,0));daisy([(.014,.012,.24),(.030,.012,.32),(.040,.006,.395)],'#ff7fb0','#ffd23a',(1.20,.30,0))
tape_(VAS,9,.080,(0,0,.100),.0565,-.05)
GBW=empty('gbw',(0,0,0),A)
def gr(z):return math.sqrt(max(0,.112**2-(z-.100)**2))
lathe('gg',spl([(0,.0005),(.050,.001)]+[(gr(z),z) for z in(.012,.035,.07,.10,.13,.158,.176)]+[(.083,.184),(.088,.190)],4),GLS,(0,0,0),GBW,80);tube('ggr',[(.0875*math.cos(a),.0875*math.sin(a),.190) for a in [k*2*pi/36 for k in range(36)]],.0022,GLS,GBW,cyc=True)
r_=random.Random(9)
for k in range(230):
    a=r_.uniform(0,6.28);z=r_.uniform(.006,.034);R0=(gr(z)-.007)*(1 if r_.random()<.75 else r_.random());o=ball('gv',(.0062,.0052,.0045),(R0*math.cos(a),R0*math.sin(a),z),mat(*(('gv1','#18b4d8',.4),('gv2','#1f7be0',.4),('gv3','#ff6fb0',.4),('gv4','#c8f2ff',.4))[k%4]),GBW,8);o.rotation_euler=(a,z*50,0)
SPA=mat('spag','#ffb636',.34,coat=.45,sss=.15);SAU=mat('sauce','#d61f0a',.20,coat=.8,bump=.8,scale=60,c2='#a81206');r_=random.Random(3);lathe('sq',spl([(0,.012)]+[(gr(z)-.020,z) for z in(.016,.035,.07,.10,.13,.155,.172)]+[(.05,.190),(0,.196)],4),mat('spb','#e8a02c',.5,bump=1.2,scale=70),(0,0,0),GBW,48);_s=[]
for k in range(330):   # every noodle runs along the inside of the glass
    n_=V((r_.gauss(0,1),r_.gauss(0,1),r_.gauss(0,1.2))).normalized();a_=n_.orthogonal().normalized();b_=n_.cross(a_);p0=r_.uniform(0,6.28);L__=r_.uniform(1.2,2.6);h0=r_.uniform(-.75,.75);P=[]
    for q in range(12):
        w_=p0+L__*q/11;d=(a_*math.cos(w_)+b_*math.sin(w_))*math.sqrt(1-h0*h0)+n_*h0;d=(d+V((.10*math.sin(q*1.7+k),.10*math.cos(q*1.3+k),.06*math.sin(q+k)))).normalized();p=d*r_.uniform(.0955,.0985);p.z=min(p.z+.100,.182+.012*math.sin(k+q));P.append(tuple(p))
    if min(p[2] for p in P)>.036:_s.append(P)
for k in range(46):
    a=r_.uniform(0,6.28);x0,y0=.045*math.cos(a),.045*math.sin(a);R0=r_.uniform(.02,.055);_s.append([(x0*.45+R0*math.cos(a+q*.6),y0*.45+R0*math.sin(a+q*.6),.184+.022*math.sin(pi*q/11)*(1-R0/.09)+r_.uniform(0,.006)) for q in range(12)])
strands('spg',_s,.0034,SPA,GBW)
for k in range(15):
    a=r_.uniform(0,6.28) if k>4 else -pi/2+(k-2)*.55;z=r_.uniform(.07,.15);R_=gr(z)-.010;o=ball('sc',1,(R_*math.cos(a),R_*math.sin(a),z),SAU,GBW,20,lambda d:(d[0]*.026*(1+.2*math.sin(d[2]*6)),d[1]*.007,d[2]*.019));o.rotation_euler=(0,r_.uniform(-.8,.8),a+pi/2)
ball('sct',(.052,.050,.012),(-.022,.012,.204),SAU,GBW,28)
for x,y,z in((-.048,-.012,.216),(-.020,-.038,.214),(-.026,.018,.222)):ball('mb',(.0195,.0195,.0185),(x,y,z),mat('meat','#a34f22',.55,bump=1.3,scale=150,coat=.25),GBW,24)
CAS=empty('cas',(.034,-.022,.196),GBW);csm=mat('castle','#ff7fb0',.55,bump=.4,scale=120)
for x,h_ in((-.020,.050),(.020,.050),(0,.034)):
    lathe('tw',[(.0115 if x else .013,0),(.0105 if x else .012,h_),(.013,h_+.002),(.013,h_+.008),(0,h_+.008)],csm,(x,0,0),CAS,20)
    if x:lathe('tr',[(.014,h_+.008),(.0,h_+.030)],mat('cast2','#7a3ffc',.4,coat=.4),(x,0,0),CAS,20)
ball('cd',(.006,.003,.010),(0,-.013,.010),mat('cdk','#3a1030',.6),CAS,14)
for a_ in(.3,1.5):o=ball('bs2',1,(-.036+.012*a_,-.030,.236),LEAFM,GBW,20,lambda d:(d[0]*.010,d[1]*.017*(1-.3*d[1]),d[2]*.0012+.005*d[0]*d[0]));o.rotation_euler=(.4,.2,a_)
NTE={k:paperq(k+'.png',w,h,A,.010) for k,w,h in(('n_jan',.150,.114),('n_jan2',.150,.114),('n_jan3',.150,.114),('n_fish',.150,.123))}
PEG=mat('pegw','#d9a86a',.7)
for e in NTE.values():box('pg',(.010,.010,.040),(0,-.012,.112),PEG,e,.001)
SLIP=bpy.data.objects.new('slip',LMESH[0]);col.objects.link(SLIP);SLIP.parent=A
for sl in SLIP.material_slots:sl.link='OBJECT';sl.material=LM[8]
SLIP.location=(-.052,-.075,.68);SLIP.rotation_euler=(0,pi/2,.12)
PROP=dict(BOT=BOT,TAG=TAG,BWL=BWL,JAR=JAR,TPO=TPO,VAS=VAS,GBW=GBW,GMT=GMT,**NTE)
def only(*k):
    for n,e in PROP.items():tree(e,n in k)
    for o in [STR,TGS,FLYB]+DRP:o.hide_render=True
    if 'BOT' in k:STR.hide_render=False;TGS.hide_render=False;[setattr(o,'hide_render',False) for o in DRP]
# full tubs on the worktop (January)
JTI=[]
for k_ in(5,0,1,0,3,2,1,4):JTI.append(next(i for i in range(NT) if TK[i]==k_ and i not in JTI and TF[i] not in [TF[j] for j in JTI]))
JT=[Tub(i,A,True,None,True) for i in JTI]
JTL=[]
# ================================================================== B: Gran's cupboard (x=20): two empty shelves, shelf paper, one egg cup
CB=setcol('B');B=empty('B',(20,0,0));OB=V((20,0,0));DUK=mat('duck','#7fc4c0',.42,coat=.3,bump=.05,scale=90);CRI=mat('crin','#fff1d8',.6,bump=.05,scale=60)
box('bk',(.70,.02,.80),(0,.330,.36),CRI,B,0)
for a in(-1,1):box('sd',(.022,.36,.80),(a*.345,.150,.36),CRI,B,0);box('fr',(.050,.024,.90),(a*.368,-.040,.36),DUK,B,.003);box('ot',(.7,.02,1.4),(a*.742,-.030,.36),DUK,B,.002)
box('fb',(.80,.024,.050),(0,-.040,-.062),DUK,B,.003);box('ft',(.80,.024,.060),(0,-.040,.780),DUK,B,.003);box('fbb',(2,.02,.5),(0,-.030,-.33),DUK,B,0);box('ftt',(2,.02,.5),(0,-.030,1.05),DUK,B,0)
for i,z in enumerate((-.030,.240,.510)):
    box('sh',(.670,.360,.018),(0,.150,z-.010),CRI,B,.002);q=quad('sp',.664,.352,img(f'sp{i}',f'sp{i}.png',.8),B,True);q.location=(0,.148,z+.0002);q=quad('lc',.664,.062,img('lace','lace.png',.85,True),B);q.location=(0,-.0325,z-.0615)
GDR=empty('gdr',(-.343,-.052,.36),B);s_=shaker(.686,.80,(.343,-.010,0),GDR,DUK,.022,.070);knob(s_,(.300,-.006,-.05),.018)
EGG=empty('egg',(.060,.060,-.030),B);lathe('eg',spl([(0,.001),(.021,.001),(.022,.004),(.010,.012),(.0085,.020),(.013,.027),(.021,.036),(.0245,.050),(.0245,.056),(.0230,.056),(.020,.040),(.010,.031),(0,.029)],5),mat('egc','#ffd23a',.18,coat=.9),(0,0,0),EGG,48)
for z,r_1 in((.040,.0226),(.047,.0243)):tube('es',[(r_1*math.cos(a),r_1*math.sin(a),z) for a in [k*2*pi/28 for k in range(28)]],.0011,mat('egb','#1f49c4',.2,coat=.8),EGG,cyc=True)
# ================================================================== C: the bath (x=40), seen from straight above. One goldfish
CC=setcol('C');C_=empty('C',(40,0,0));OC=V((40,0,0));ena=mat('enam','#fffaf2',.10,coat=1);t1=mat('ft1','#ffb7a6',.35,coat=.4);t2=mat('ft2','#fff1e2',.35,coat=.4)
for i in range(-6,7):
    for j in range(-8,9):box('tl',(.196,.196,.02),(i*.2,j*.2,-.01),t1 if (i+j)%2 else t2,C_,.003)
def se_(a,l,w,n=2.6):c,s=math.cos(a),math.sin(a);return(math.copysign(abs(c)**(2/n),c)*w,math.copysign(abs(s)**(2/n),s)*l)
def bathf(rows,m,N=96):
    v=[]
    for l,w,z in rows:v+=[(*se_(2*pi*j/N,l,w),z) for j in range(N)]
    return mesh('bt',v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(rows)-1) for j in range(N)]+[tuple(range(N))],m,C_)
bathf([(.02,.012,.099),(.12,.05,.099),(.30,.115,.0995),(.44,.160,.10),(.56,.225,.115),(.62,.255,.17),(.665,.275,.30),(.70,.292,.50),(.715,.302,.545),(.735,.318,.560),(.760,.338,.558),(.772,.348,.540),(.765,.342,.515)],ena)
WTR=bpy.data.materials.new('wtr');WTR.use_nodes=True;nt=WTR.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new;t_=N('ShaderNodeBsdfTransparent');t_.inputs[0].default_value=lin('#c4f6f8');g_=N('ShaderNodeBsdfGlossy');g_.inputs['Roughness'].default_value=.03;fz=N('ShaderNodeFresnel');fz.inputs[0].default_value=1.33;mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=1.7;mx=N('ShaderNodeMixShader');ou=N('ShaderNodeOutputMaterial');wv=N('ShaderNodeTexNoise');wv.noise_dimensions='4D';wv.inputs['Scale'].default_value=7;wv.inputs['Detail'].default_value=2;tc=N('ShaderNodeTexCoord');bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.03
L_n=nt.links.new;L_n(tc.outputs['Object'],wv.inputs['Vector']);L_n(wv.outputs[0],bp.inputs['Height']);L_n(bp.outputs[0],g_.inputs['Normal']);L_n(bp.outputs[0],fz.inputs['Normal']);L_n(fz.outputs[0],mu.inputs[0]);L_n(mu.outputs[0],mx.inputs[0]);L_n(t_.outputs[0],mx.inputs[1]);L_n(g_.outputs[0],mx.inputs[2]);L_n(mx.outputs[0],ou.inputs[0])
mesh('wt',[(*[q*k/12 for q in se_(2*pi*j/96,.694,.289)],.44) for k in range(13) for j in range(96)],[(i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j) for i in range(12) for j in range(96)],WTR,C_,False)
CAU=imgmat('cau',I('tile_h.png'),0,1) if 0 else None
FSH=empty('fsh',(0,0,.40),C_);fo=mat('fish','#ff6a0a',.22,coat=.8,sss=.2,c2='#ff8f1f',scale=30);fw=mat('fishw','#ffe9d0',.4,coat=.4)
ball('fb',1,(0,0,0),fo,FSH,32,lambda d:(d[0]*.026*(1-.35*max(0,-d[1])),d[1]*.052,d[2]*.030));ball('fbk',(.008,.040,.031),(0,0,.001),mat('fishd','#e84a00',.3,coat=.6),FSH,24)
for s in(-1,1):ball('fe',.0075,(s*.022,.032,.010),fw,FSH,16);ball('fp',.0045,(s*.0265,.034,.013),mat('pupil','#0a0a0a',.1,coat=1),FSH,12);o=ball('ff',(.020,.010,.002),(s*.034,.006,-.002),mat('fin','#ffa552',.4,sss=.3),FSH,16);o.rotation_euler=(0,0,s*-.6)
TAIL=empty('tail',(0,-.046,0),FSH)
for s in(-1,1):o=ball('ft',(.014,.034,.004),(s*.012,-.028,0),mat('fin','#ffa552'),TAIL,16);o.rotation_euler=(0,.5*s,s*.42)
#DUCK
DUCK=duck(C_,(-.10,.36,.425),2.4,1.35);FSH.scale=(1.55,)*3
chrt=chrome;tube('tap',[(0,.80,.56),(0,.78,.70),(0,.70,.72),(0,.645,.66)],.017,chrt,C_);[lathe('tph',spl([(0,.0),(.03,0),(.03,.02),(.012,.03),(.012,.05),(.026,.055),(.026,.065),(0,.068)],3),chrt,(a*.12,.745,.555),C_,28) for a in(-1,1)]
lathe('plg',spl([(.036,.0),(.036,.006),(.028,.008),(.026,.004),(0,.004)],3),chrome,(0,0,.100),C_,36);ball('plk',.008,(0,0,.111),chrome,C_,16);box('mat',(.42,.62,.014),(-.60,-.35,.006),mat('bmat','#ffd23a',.98,sheen=.6,bump=1.4,scale=70),C_,.006)
# ================================================================== D: my phone among the lids (x=60)
CD=setcol('D');D_=empty('D',(60,0,0));OD=V((60,0,0));q=quad('dt',1.4,1.0,TER,D_,True)
PH,SC=phone(['c0','c1','c2','r0','r1'],D_);LDD=[]
for j,(x,y,k,c,r) in enumerate(((-.122,.098,1,0,.12),(.124,.112,3,2,0),(-.116,-.034,2,5,1.50),(.128,-.024,0,3,1.62),(.122,-.158,3,6,0),(-.124,-.168,1,4,.1),(-.03,.166,2,8,.12),(.02,-.190,2,7,.1))):
    o=bpy.data.objects.new('ld',LMESH[k]);col.objects.link(o);o.parent=D_;o.location=(x,y,-KIND[k][2]+.0175);o.rotation_euler=(0,0,r)
    for sl in o.material_slots:sl.link='OBJECT';sl.material=LM[c]
# ================================================================== E: Gran's hall (x=80): the door opens, a tower of tubs comes in
CE=setcol('E');E=empty('E',(80,0,0));OE=V((80,0,0));HWM=boxm('hallw','hall.png',None,.60,.60,.60);white2=mat('wpaint','#f6f1ea',.45,coat=.2)
for a in(-1,1):box('hw',(1.2,.12,2.9),(a*1.06,.06,1.45),HWM,E,0);box('jb',(.075,.16,2.10),(a*.480,.02,1.05),white2,E,.006);box('sk',(1.2,.03,.16),(a*1.11,-.015,.08),white2,E,.006)
box('hw',(.918,.12,.9),(0,.06,2.55),HWM,E,0);box('jt',(1.10,.17,.085),(0,.02,2.115),white2,E,.006)
fl_=wood_('oakf','#c98b4e',1.5,.40,.25)
for i in range(-9,10):box('pl',(.118,4,.02),(i*.12,-1.6,-.01),fl_,E,.002)
q=quad('st',3.4,5.44,img('street','street.png',1),E);q.location=(0,4.2,-1.65);m_=bpy.data.materials['street'];N,L=nodes(m_);ti=next(n for n in N if n.type=='TEX_IMAGE');L.new(ti.outputs[0],B_(m_,'Emission Color'));B_(m_,'Emission Strength').default_value=1.15;m_.cycles.emission_sampling='NONE'
box('snw',(3,3.6,.05),(0,1.95,-.045),mat('snow','#f6faff',.8,sss=.2,bump=.5,scale=9),E,.01);q=quad('mt',.80,.47,img('mat_','mat.png',.98,sheen=.4),E,True);q.location=(0,-.36,.004)
COR=mat('coral','#ff5a3c',.28,coat=.8);HDR=empty('hdr',(-.440,-.01,0),E);box('d',(.88,.045,2.06),(.44,0,1.035),COR,HDR,.004)
for z,h_ in((.50,.62),(1.38,.78)):[box('pn',(.29,.02,h_),(.44+a*.19,-.026,z),COR,HDR,.012) for a in(-1,1)]
ball('kn',.030,(.80,-.075,1.0),brass,HDR,24);tube('kns',[(.80,-.02,1.0),(.80,-.07,1.0)],.011,brass,HDR)
for x,c in((.70,'#ffc21f'),(.86,'#2f7a3d')):pass
ME=empty('me',(0,0,0),E);TW=empty('tw',(0,0,.80),ME)
order=sorted(range(NT),key=lambda i:-KIND[TK[i]][0]*KIND[TK[i]][1]);TS=[]
PL_=[[-.128,0.,[]],[.128,0.,[]],[0.,0.,[]]]   # two fat piles at the back, a slim one in front
for i in order:p=PL_[0 if PL_[0][1]<=PL_[1][1] else 1] if (KIND[TK[i]][0]>.13 and min(PL_[0][1],PL_[1][1])<1.02) else PL_[2] if PL_[2][1]<1.06 else min(PL_,key=lambda q:q[1]);p[2].append((i,p[1]));p[1]+=KIND[TK[i]][2]
for q_,(x,_,L_l) in enumerate(PL_):
    for i,z in L_l:T_=Tub(i,TW);T_.x,T_.z,T_.y=x,z,(.02 if q_<2 else -.112);T_.r=0;T_.j=random.Random(i).uniform(-.010,.010);TS.append(T_)
TWH=max(t.z+t.h for t in TS)
RM=knitm('mr',c='#d8152c');coatm=mat('coat2','#1b4fd0',.92,sheen=.6,bump=.55,scale=140)
def mitten(parent,loc,rot,flip=1):
    e=empty('mi',loc,parent);e.rotation_euler=rot;e.scale=(flip*1.25,1.25,1.25)
    kuv(grid('mf',mf,48,32,RM,e),4,2.2);kuv(grid('tf',tf,24,18,RM,e),2,1.2);kuv(grid('cf',cf,64,12,knitm('mw',c='#fff4e0') if 'mw' not in bpy.data.materials else bpy.data.materials['mw'],e),6,1);return e
ARM=[]
for s in(-1,1):
    mitten(TW,(s*.150,-.075,-.030),(.35,s*-1.05,0),-s);ARM.append(tube('arm',[(s*.255,-.030,-.085),(s*.330,.03,-.050),(s*.370,.10,.06),(s*.335,.17,.28),(s*.300,.20,.46),(s*.20,.225,.545),(s*.06,.24,.56)],.062,coatm,TW,rad=[.85,1,1.08,1.15,1.25,1.3,1.3]))
ball('tor',1,(0,.235,.18),coatm,TW,40,lambda d:(d[0]*.285*(1-.10*abs(d[2])),d[1]*.130,math.copysign(abs(d[2])**.8,d[2])*.47));ball('hood',(.135,.13,.15),(0,.24,.76),coatm,TW,32)
HTE=empty('hte',(0,.20,.0),TW);KH=knitm('kh',c='#ffb400');KH2=knitm('kh2',c='#fff0d2')
def hatf(u,v):a=2*pi*u;r=.108*(1-max(0,v-.12)**2.2)**.5*(1+.012*math.sin(a*14)*(v>.1)) if v<.999 else 0;return(r*math.cos(a),r*math.sin(a),.150*v)
kuv(grid('hf',hatf,72,30,KH,HTE),7,2.2)
def brim(u,v):a=2*pi*u;b=2*pi*v;return((.108+.014*math.cos(b))*math.cos(a),(.108+.014*math.cos(b))*math.sin(a),.010+.028*math.sin(b))
kuv(grid('hb',brim,72,16,KH2,HTE),8,1);BOB=fur('bob',[((0,0,.170),(.038,.038,.038))],3000,.028,(0,0,1),furmat('bobm','#e8dcc4','#ffffff',.8),HTE,3,.95,.004,.2,None,.0014,.05)
jea=mat('jean','#2f4f8f',.9,bump=.5,scale=500);LEG=[]
for s in(-1,1):
    e=empty('leg',(s*.105,.20,0),ME);tube('lg',[(0,0,.26),(0,.005,.50),(0,.01,.84)],.082,jea,e,rad=[.80,.95,1.1]);w_=welly(e,'#ffb400',1.05);w_.location=(0,-.150,0);LEG.append(e)
# ================================================================== F: my fridge (x=100)
CF=setcol('F');F_=empty('F',(100,0,0));OF=V((100,0,0));MIN=mat('mint','#fff2dc',.22,coat=.9);FIN=mat('frin','#fbfdff',.25,coat=.5)
box('wl',(3,.04,3),(0,.62,.6),mat('plw','#6a1f52',.85),F_,0)
for a in(-1,1):box('fs',(.045,.56,1.268),(a*.3225,.30,.625),MIN,F_,.012);box('fsi',(.006,.54,1.25),(a*.299,.305,.632),FIN,F_,0)
box('fbi',(.60,.54,.012),(0,.30,-.008),FIN,F_,0);box('ft',(.69,.56,.05),(0,.30,1.285),MIN,F_,.014);box('fb',(.69,.56,.07),(0,.30,-.045),MIN,F_,.014);box('fbk',(.60,.01,1.27),(0,.56,.62),FIN,F_,0)
FSZ=[(.000,.265),(.290,.172),(.478,.172),(.666,.172),(.854,.172),(1.042,.20)]
gls=mat('fshg','#dff3f4',.10,coat=1)
for z,_h in FSZ[1:]:box('gs',(.594,.40,.007),(0,.335,z-.0045),gls,F_,.002);box('gsf',(.594,.010,.013),(0,.132,z-.005),FIN,F_,.002)
FDR=empty('fdr',(-.345,.010,.62),F_)
# rounded door: a slab with big soft corners
P_o=[(x+.345,z) for x,z in rr(.690,1.40,.055,8)];n_=len(P_o);Y_=[(-.050,.86),(-.058,.94),(-.052,.985),(-.030,1.0),(.0,1.0)]
v=[];[v.extend((.345+(x-.345)*(1-(1-k)*.35),y,z*(1-(1-k)*.18)) for x,z in P_o) for y,k in Y_];recalc(mesh('fd',v,[(i*n_+j,i*n_+(j+1)%n_,(i+1)*n_+(j+1)%n_,(i+1)*n_+j) for i in range(4) for j in range(n_)]+[tuple(range(n_)),tuple(range(4*n_,5*n_))],MIN,FDR))
tube('hdl',[(.610,-.052,.10),(.612,-.100,.09),(.612,-.105,-.02),(.612,-.105,-.12),(.612,-.100,-.23),(.610,-.052,-.24)],.012,chrome,FDR);[box('ds',(.58,.10,.05),(.345,.055,z),FIN,FDR,.008) for z in(-.50,-.10,.28)]
FT,FLEFT=stack_shelves(-.292,.292,[(z,h-.004) for z,h in FSZ[1:]],(.225,.375),4,9)
FTB=[]
for i,x,y,z,r in FT:
    T_=Tub(i,F_,True,None,y<.3);T_.o.location=(x,y,z);T_.o.rotation_euler=(0,0,r*.6);T_.p=(x,y,z,r*.6);FTB.append(T_)
def dup(e,parent,loc,k=1,rz=0):   # a copy of a prop (same meshes) in this set
    n=empty('dup',loc,parent);n.scale=(k*e.scale[0],)*3;n.rotation_euler=(0,0,rz)
    def go(a,b):
        for c in a.children:
            o=c.copy();col.objects.link(o);o.parent=b;o.hide_render=False;go(c,o)
    go(e,n);return n
FX=[dup(JAR,F_,(-.225,.24,0),1,.1),dup(TPO,F_,(-.06,.27,0),.86,.15),dup(VAS,F_,(.105,.25,0),.86,.1),dup(GBW,F_,(.222,.33,0),.72,0)]
DNT=paperq('n_jan.png',.185,.141,FDR,.004);DNT.location=(.300,-.064,.02);DNT.rotation_euler=(0,-.05,0);box('mg2',(.030,.012,.030),(0,-.012,.128),mat('magn2','#0aa5b8',.25,coat=.7),DNT,.006)
for x_,z_,c_ in((.12,-.10,'#ffb800'),(.42,-.27,'#e8192c'),(.20,-.34,'#2f9e44')):o=ball('mgb',(.022,.010,.022),(x_,-.066,z_),mat('mgb'+c_,c_,.2,coat=.8),FDR,24)
FNO=paperq('n_end.png',.250,.221,F_,.006);FNO.location=(0,-.02,.45);box('mg',(.030,.012,.030),(0,-.014,.205),mat('magn','#e8192c',.25,coat=.7),FNO,.006)
FLI=bpy.data.lights.new('fli','AREA');FLI.energy=6;FLI.size=.5;FLI.color=lin('#fff4e0')[:3];FLO=link(bpy.data.objects.new('fli',FLI),F_);FLO.location=(0,.18,1.24);FLO.visible_camera=False
FL3=bpy.data.lights.new('fl3','AREA');FL3.energy=3;FL3.size=.5;FL3.color=lin('#fff4e0')[:3];FLO3=link(bpy.data.objects.new('fl3',FL3),F_);FLO3.location=(0,-.10,.60);FLO3.rotation_euler=(pi/2,0,0);FLO3.visible_camera=False
print('cupboard',len(LAY),'left',LEFT,'fridge',len(FT),'left',FLEFT,'tower',round(TWH,2),flush=True)
