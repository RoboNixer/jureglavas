# GRANDAD'S GARDEN CHESS TABLE (metres; table top z=0, camera looks +y, ivory near, red far). Reusable: chess pieces + game(q) that plays any PGN, season(u) Aug->Dec, snow(s) piling on every piece, falling leaves, lantern, chalkboard sign, mug, phones, garden
exec(open('pup.py').read().split('class Pup')[0])
import os,sys,chess
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def lathedata(n,prof,m,N=40):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];me=bpy.data.meshes.new(n);me.from_pydata(v,[],[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if m:me.materials.append(m)
    return me
def lathe(n,prof,m,loc,parent=None,N=48):o=link(bpy.data.objects.new(n,lathedata(n,prof,m,N)),parent);o.location=loc;return o
def smooth_prof(p,k=4):   # Catmull-Rom through the profile points, None = hard corner
    out=[];seg=[];S_=[]
    for q in p:
        if q is None:S_.append(seg);seg=[seg[-1]]
        else:seg.append(q)
    S_.append(seg)
    for s in S_:
        for i in range(len(s)-1):
            a,b,c,d=s[max(0,i-1)],s[i],s[i+1],s[min(len(s)-1,i+2)]
            for j in range(k):
                f=j/k;out.append(tuple(max(0 if w==0 else -9,.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3)) for w in(0,1)))
    out.append(S_[-1][-1]);return out
# ------------------------------------------------------------------ pieces
ivm=mat('ivory','#e8d9b4',.28,coat=.5,sss=.05,bump=.03,scale=300);rdm=mat('redp','#a01420',.24,coat=.7,bump=.03,scale=300);felt=mat('felt','#3a3a32',.95)
def foot(w):return[(0,0),(w,0),None,(w,.0025),(w*.98,.006),(w*.80,.009),None,(w*.84,.0105),(w*.80,.0125),(w*.55,.015)]
PR=dict(
P=foot(.0125)+[(.0052,.024),(.0044,.031),None,(.0085,.0325),(.0085,.0345),(.0048,.0360),None,(.0068,.0385),(.0082,.0425),(.0070,.0472),(.0035,.0498),(0,.0504)],
R=foot(.0140)+[(.0078,.026),(.0072,.038),None,(.0105,.0400),(.0105,.0420),(.0088,.0432),None,(.0102,.0470),(.0106,.0545),None,(.0076,.0545),None,(.0074,.0500),(0,.0500)],
B=foot(.0140)+[(.0062,.029),(.0050,.042),None,(.0098,.0440),(.0098,.0462),(.0054,.0478),None,(.0072,.0510),(.0086,.0565),(.0066,.0630),(.0026,.0672),None,(.0031,.0688),(.0024,.0712),(0,.0722)],
Q=foot(.0152)+[(.0068,.034),(.0056,.050),None,(.0108,.0522),(.0108,.0545),(.0064,.0562),None,(.0070,.0610),(.0098,.0700),(.0112,.0722),None,(.0088,.0722),(.0074,.0745),(.0030,.0775),None,(.0036,.0790),(.0028,.0812),(0,.0822)],
K=foot(.0156)+[(.0072,.036),(.0060,.054),None,(.0114,.0562),(.0114,.0586),(.0068,.0602),None,(.0076,.0650),(.0106,.0755),None,(.0098,.0770),(.0062,.0800),(.0022,.0820),(0,.0822)],
N=foot(.0140)+[(.0098,.016),None,(.0105,.018),(.0098,.0200),(0,.0200)])
HT=dict(P=(.0504,.0070),R=(.0545,.0100),B=(.0700,.0070),Q=(.0740,.0105),K=(.0790,.0100),N=(.0560,.0085))
HK=[(-.0085,.018),(-.0100,.027),(-.0098,.037),(-.0075,.046),(-.0035,.0530),(-.0008,.0590),(.0012,.0545),(.0050,.0520),(.0090,.0465),(.0128,.0405),(.0136,.0370),(.0118,.0345),(.0090,.0355),(.0062,.0372),(.0036,.0368),(.0058,.0310),(.0082,.0250),(.0088,.018)]
PD={}
def horse(m):
    cu=bpy.data.curves.new('hc','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=.0016;cu.bevel_depth=.0042;cu.bevel_resolution=4;cu.resolution_u=6;s=cu.splines.new('BEZIER');s.bezier_points.add(len(HK)-1);s.use_cyclic_u=True
    cx,cz=0,.037
    for b,(x,z) in zip(s.bezier_points,HK):b.co=(x*.70,z*.93+.002,0);b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('hk',cu);col.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.transform(Matrix.Rotation(pi/2,4,'X'));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.clear();me.materials.append(m);return me
for c_,m in(('w',ivm),('b',rdm)):
    for k,p in PR.items():PD[c_+k]=lathedata(c_+k,smooth_prof(p),m)
    PD[c_+'H']=horse(m)
def piece(c_,k):
    m=ivm if c_=='w' else rdm;e=empty('pc');link(bpy.data.objects.new(c_+k,PD[c_+k]),e)
    if k=='N':
        h=link(bpy.data.objects.new('hh',PD[c_+'H']),e);h.rotation_euler=(0,0,0);[ball('ey',.0011,(.0042,s*.0056,.0470),mat('eye','#14100c',.2),e,8) for s in(-1,1)]
        for i in range(5):ball('mn',(.0022,.0020,.0042),(-.0072+.0011*i,0,.030+.0058*i),m,e,10)
    if k=='R':
        for i in range(6):a=i*pi/3;box('cr',(.0034,.0062,.0052),(.0089*math.cos(a),.0089*math.sin(a),.0565),m,e,.0008,(0,0,a))
    if k=='Q':
        for i in range(9):a=i*2*pi/9;ball('qb',.0019,(.0100*math.cos(a),.0100*math.sin(a),.0728),m,e,10)
    if k=='K':box('kv',(.0032,.0028,.0125),(0,0,.0880),m,e,.0006);box('kh',(.0100,.0028,.0030),(0,0,.0892),m,e,.0006)
    return e
SQ=.04
def sqp(s):return V(((chess.square_file(s)-3.5)*SQ,(chess.square_rank(s)-3.5)*SQ,0))
PCS=[];b_=chess.Board();rr=random.Random(6)
for s,p in b_.piece_map().items():
    c_='w' if p.color else 'b';e=piece(c_,p.symbol().upper());PCS.append(dict(e=e,c=c_,k=p.symbol().upper(),s=s,rz=(pi/2 if p.color else -pi/2)+rr.uniform(-.12,.12)+(({1:-1.15,6:1.15}.get(s,0)+{57:1.15,62:-1.15}.get(s,0)) if p.symbol().upper()=='N' else 0),j=V((rr.uniform(-.0022,.0022),rr.uniform(-.0022,.0022),0))))
OPERA="e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5 Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+ Nxb8 Rd8#".split()
at={p['s']:p for p in PCS};TR={id(p):[(0,sqp(p['s']))] for p in PCS};nc=dict(w=0,b=0)
for k,mv in enumerate(OPERA):
    m=b_.parse_san(mv);cs=m.to_square
    if b_.is_capture(m):
        q=at.pop(cs);i=nc[q['c']];nc[q['c']]+=1;TR[id(q)].append((k,V(((.205 if q['c']=='b' else -.205)+(i//5)*(.032 if q['c']=='b' else -.032),-.075+.036*(i%5),0))))
    if b_.is_castling(m):r=at.pop(chess.A1);at[chess.D1]=r;TR[id(r)].append((k,sqp(chess.D1)))
    p=at.pop(m.from_square);at[cs]=p;TR[id(p)].append((k,sqp(cs)));b_.push(m)
KING=next(p for p in PCS if p['k']=='K' and p['c']=='b')
def game(q,fall=0,arc=.030):   # q = plies played (float); move k runs from q=k to k+1
    for p in PCS:
        P=TR[id(p)][0][1];z=0
        for k,to in TR[id(p)][1:]:
            u=min(1,max(0,q-k))
            if u>0:
                a=sm(u);d=(to-P).length;h=(arc if p['k']=='N' or abs(to.x)>.17 else .010)*(1 if d>.03 else .6);z=h*4*a*(1-a);P=P.lerp(to,a)
        e=p['e'];e.location=P+p['j']+V((0,0,z));e.rotation_euler=(0,0,p['rz'])
    if fall>0:
        e=KING['e'];ax=V((1,-.45,0)).normalized();ang=min(1,fall)**2*1.45;R=Matrix.Rotation(ang,4,ax)   # tips over the edge of its foot, towards the camera
        piv=e.location+V((-.45,-1,0)).normalized()*.0150;e.location=piv+R@(e.location-piv);e.rotation_euler=(R@Matrix.Rotation(KING['rz'],4,'Z')).to_euler()
# ------------------------------------------------------------------ table
stone=mat('stone','#9d968a',.85,bump=.55,scale=38,c2='#7d776c');TBR=.345
lathe('top',[(0,-.05),(TBR-.03,-.05),(TBR-.008,-.044),(TBR,-.030),(TBR,-.012),(TBR-.006,-.003),(TBR-.016,0),(.25,0),(.12,0),(.001,0)],stone,(0,0,0),None,96);lathe('leg',smooth_prof([(.24,-.05),(.11,-.10),(.075,-.22),(.085,-.42),(.14,-.62),(.20,-.72)]),stone,(0,0,0))
box('frame',(.342,.342,.004),(0,0,-.0004),mat('frm','#5c574d',.7,bump=.3,scale=60),None,.001)
def quad(n,w,h,m,parent=None,flat=False):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2 if flat else 0,0),(w/2,-h/2 if flat else 0,0),(w/2,h/2 if flat else 0,0 if flat else h),(-w/2,h/2 if flat else 0,0 if flat else h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
bdm=imgmat('board',os.path.abspath('board.png'),0,.22);B_(bdm,'Coat Weight').default_value=.3;quad('bd',.32,.32,bdm,None,True).location=(0,0,.0018)
for p in PCS:p['j'].z=.0018
# ------------------------------------------------------------------ snow on everything
snw=mat('snw','#eaf1ff',.8,bump=.35,scale=260);SB=.0
def blob(R,H,seed):
    r=random.Random(seed);a1,a2=r.uniform(0,6),r.uniform(0,6);N=20;M=8;v=[];f=[]
    for i in range(M+1):
        t=i/M;ra=R*1.10*math.sin(t*pi*.58)/math.sin(pi*.5);z=H*math.cos(t*pi*.58)
        for j in range(N):a=2*pi*j/N;w=1+.10*math.sin(a*2+a1)*t+.07*math.sin(a*3+a2)*t;v.append((ra*w*math.cos(a),ra*w*math.sin(a),z*(1+.08*math.sin(a+a1)*t)))
    for i in range(M):
        for j in range(N):f.append((i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N))
    me=bpy.data.meshes.new('blob');me.from_pydata(v,[],f);me.polygons.foreach_set('use_smooth',[True]*len(f));me.materials.append(snw);return me
CAPS=[]
for i,p in enumerate(PCS):
    z,R=HT[p['k']];c=link(bpy.data.objects.new('cap',blob(R*1.05,R*(1.55 if p['k'] in'KQ' else 1.35),i)),p['e']);c.location=((0 if p['k']!='N' else -.0005),0,z-R*.05);CAPS.append((c,rr.uniform(0,.25)))
def field(R,fn,NR=80,NA=190):
    v=[(0,0,fn(0,0))];f=[]
    for i in range(1,NR+1):
        r=R*i/NR
        for j in range(NA):a=2*pi*j/NA;x,y=r*math.cos(a),r*math.sin(a);v.append((x,y,fn(x,y)))
    for j in range(NA):f.append((0,1+j,1+(j+1)%NA))
    for i in range(NR-1):
        for j in range(NA):a,b=1+i*NA+j,1+i*NA+(j+1)%NA;f.append((a,a+NA,b+NA,b))
    return mesh('field',v,f,snw)
from mathutils import noise as nz
def nn(x,y,s):return nz.noise(V((x*s,y*s,3.1)))
P4=[(TR[id(p)][0][1] if p['s']!=chess.E2 else sqp(chess.E4)) for p in PCS]
def h_old(x,y):
    r=math.hypot(x,y);h=.0105+.0045*nn(x,y,22)+.0025*nn(x,y,60);d=min(math.hypot(x-q.x,y-q.y) for q in P4);h*=.30+.70*sm((d-.010)/.014);h+=.004*math.exp(-((d-.0205)/.005)**2)
    return h*min(1,max(0,(TBR+.0005-r)/.022))**.5
def h_new(x,y):
    r=math.hypot(x,y);m=max(abs(x),abs(y));return (.0085+.005*nn(x,y,22))*sm((m-.180)/.03)*sm((abs(x)-.0)/.02+1)*min(1,max(0,(TBR+.0005-r)/.022))**.5*(0 if abs(x)>.17 and abs(y)<.13 else 1)
FO,FN_=field(TBR,h_old),field(TBR,h_new)
def pile(s,new=0):   # snow depth 0..1 on the table; new=1: this year's table, board swept
    for o,on in((FO,not new),(FN_,new)):o.hide_render=not on or s<.02;o.scale=(1,1,max(.01,s));o.location=(0,0,-.0042*(1-s)+.0004)
    for c,d in CAPS:q=min(1,max(0,(s-d)/(1-d)));c.hide_render=bool(new) or q<.05;c.scale=(.55+.45*q,.55+.45*q,max(.05,q))
random.seed(8)
flk=mat('flake','#ffffff',.9,emit=.5);MC['flake'].cycles.emission_sampling='NONE'
SN=[ball('sn',(random.uniform(.0014,.0040),)*3,(0,0,0),flk,None,6) for _ in range(170)];SPn=[(random.uniform(-1,1),random.uniform(-.45,1.9),random.random(),random.uniform(.16,.34)) for _ in SN]
def flakes(t,k=1):
    for i,(o,(x,y,p,v)) in enumerate(zip(SN,SPn)):o.hide_render=i>=k*len(SN);w=.28+(y+.6)*.35;o.location=(x*w+.02*math.sin(t*1.3+p*9),y,.75-((p*.95+t*v)%.95));o.scale=(1+max(0,y)*1.3,)*3
# ------------------------------------------------------------------ leaves
def leafm(n,c):m=mat(n,c,.6,bump=.2,scale=200);return m
LMS=[leafm('l%d'%i,c) for i,c in enumerate(('#d9701a','#e6a21c','#b8371a','#c98a24','#8f3a1c'))]
def leafmesh(seed,m):
    r=random.Random(seed);S_=r.uniform(.028,.042);out=[];lob=[(0,1.0),(.30,.56),(.62,.90),(.95,.54),(1.32,.74),(1.75,.46),(2.35,.46),(2.95,.20)];pts=[(a,q) for a,q in lob]+[(-a,q) for a,q in lob[:0:-1]]
    v=[(0,0,0)]
    for ring in(.5,1):
        for a,q in pts:rad=S_*(q if ring==1 else min(q,.55)*.62);x,y=rad*math.sin(a),rad*math.cos(a);v.append((x,y,.55*(x*x*18+y*y*5)*(1+.5*math.sin(a*2+seed))))
    n=len(pts);f=[(0,1+(j+1)%n,1+j) for j in range(n)]+[(1+j,1+(j+1)%n,1+n+(j+1)%n,1+n+j) for j in range(n)]
    e=empty('lf');o=mesh('lm',v,f,m,e);sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.0006;tube('st',[(0,0,.001),(0,-S_*.5,.002),(.003,-S_*.95,.006)],.0006,m,e);return e
random.seed(14)
REST=[(-.115,-.125,.012,.1,.1),(.09,.055,.014,.2,-.1),(.02,-.045,.010,-.1,.1),(-.055,.045,.012,.1,.2),(.128,-.13,.060,.25,.2),(-.20,-.06,.004,0,0),(.235,.02,.004,0,.1),(-.02,-.215,.004,0,0),(.12,-.225,.004,.1,0),(-.17,-.215,.004,0,.1),(.205,-.155,.004,0,0),(-.235,.075,.004,0,0),(-.02,.10,.078,.3,.1),(.07,.0,.010,.1,0),(-.12,.02,.010,0,.1),(.215,.13,.004,0,0),(.0,-.27,.004,0,.1),(-.10,-.265,.004,.1,0)]
LVS=[(leafmesh(i,LMS[i%5]),p,random.uniform(0,6.28)) for i,p in enumerate(REST)]
def leaves(q,t=0,only=None,s=0):   # s = snow depth: leaves lying flat get buried   # q: 0..1 how much of the autumn has fallen; every leaf spins down in its own moment
    for i,(e,(x,y,z,a,b),rz) in enumerate(LVS):
        t0=.04+.80*((i*7)%18)/18;u=(q-t0)/.10;on=u>0 and (only is None or i in only) and not(s>.45 and (z<.02 or i in(1,4)))
        for c in e.children:c.hide_render=not on
        if not on:continue
        u=min(1,u);d=1-u;e.location=(x+.10*d*math.sin(5*d+i),y+.05*d*math.cos(4*d+i),z+.45*d-.012*sm(s/.45)*(z<.02));e.rotation_euler=(a+1.2*d*math.sin(9*d+i),b+1.3*d*math.cos(8*d),rz+4*d)
# ------------------------------------------------------------------ sign, lantern, mug, phones, chair
wd=mat('wd','#8a5c34',.6,bump=.25,scale=9,kind='wood',c2='#6d4526');SG=empty('sign',(.045,.262,.0));SGZ=.030;SG.rotation_euler=(-.20,0,0);SW,SH=.215,.1634;SGI=[]
for f in('sign1.png','sign2.png','sign3.png'):q=quad('sg',SW,SH,imgmat('i'+f,os.path.abspath(f),0,.9),SG);q.location=(0,-.0062,.012+SGZ);SGI.append(q)
box('sb',(SW+.004,.008,SH+.004),(0,0,.012+SGZ+SH/2),mat('slate','#1f2a2c',.9),SG,0)
for s in(-1,1):box('fv',(.013,.014,SH+.026),(s*(SW/2+.0055),0,.012+SGZ+SH/2),wd,SG,.002);box('fh',(SW+.024,.0142,.013),(0,0,SGZ+(.0055 if s<0 else SH+.0185)),wd,SG,.002);tube('lg',[(s*.07,.006,.14+SGZ),(s*.085,.085,.0)],.005,wd,SG)
SGS=link(bpy.data.objects.new('sgs',blob(.013,.012,99)),SG);SGS.location=(0,0,.183+SGZ);[tube('fl',[(s*.095,0,-.004),(s*.095,0,SGZ+.02)],.006,wd,SG) for s in(-1,1)]
def sign(k,s=0):
    for i,o in enumerate(SGI):o.hide_render=i!=k
    SGS.hide_render=s<.05;SGS.scale=((SW+.024)/.0145*.5,.62,max(.05,s))
irn=mat('iron','#1d1f22',.45,metal=.8,bump=.1,scale=90);LT=empty('lantern');gls=mat('gls','#ffffff',.02);B_(gls,'Alpha').default_value=.10
box('lb',(.072,.072,.010),(0,0,.005),irn,LT,.002);box('lt',(.076,.076,.006),(0,0,.128),irn,LT,.002);lathe('lr',[(.050,.131),(.020,.160),(.010,.163),(.010,.172),(0,.174)],irn,(0,0,0),LT,4).rotation_euler=(0,0,pi/4);tube('lh',[(-.020,0,.158),(-.024,0,.195),(0,0,.212),(.024,0,.195),(.020,0,.158)],.0018,irn,LT)
for x in(-1,1):
    for y in(-1,1):box('lp',(.006,.006,.12),(x*.032,y*.032,.068),irn,LT,.001)
    box('lg',(.0008,.058,.115),(x*.032,0,.068),gls,LT,0)
wax=mat('wax','#f3e6c6',.5,sss=.2);lathe('cw',[(0,.010),(.017,.010),(.0172,.056),(.0155,.060),(.010,.057),(0,.056)],wax,(0,0,0),LT,28);flm=mat('flame','#ff9a2e',.5,emit=9);MC['flame'].cycles.emission_sampling='NONE'
FLM=ball('fl',1,(0,0,.068),flm,LT,18,lambda d:(d[0]*.0052*max(.02,1-max(0,d[2])),d[1]*.0052*max(.02,1-max(0,d[2])),(.020*d[2] if d[2]>0 else .006*d[2])))
fp=bpy.data.lights.new('fp','POINT');fp.color=lin('#ff9a45')[:3];fp.shadow_soft_size=.016;FP=bpy.data.objects.new('fp',fp);link(FP,LT);FP.location=(0,0,.080)
def lantern(loc,lit,t=0):
    on=loc is not None
    for o in LT.children:
        if o.type in('MESH','CURVE'):o.hide_render=not on
    if on:LT.location=loc
    PRL.data.energy=1.5*lit if on else 0
    FLM.hide_render=not(on and lit>.02);FLM.scale=(1,1,.95+.10*math.sin(t*11)+.06*math.sin(t*23));fp.energy=(1.0+.06*math.sin(t*11)+.04*math.sin(t*19))*lit*2.6 if on else 0
enm=mat('enamel','#f2efe6',.18,coat=.8);blu=mat('ebl','#1f4e8c',.2,coat=.8);MG=empty('mug');lathe('mg',[(0,0),(.034,0),(.037,.003),(.037,.072),(.0385,.074),(.0365,.075),(.035,.072),(.034,.008),(0,.008)],enm,(0,0,0),MG);tube('mr',[(.0378*math.cos(a/16*2*pi),.0378*math.sin(a/16*2*pi),.0742) for a in range(16)],.0014,blu,MG,cyc=True);tube('mh',[(.036,0,.060),(.060,0,.062),(.062,0,.030),(.037,0,.018)],.0042,enm,MG);lathe('te',[(0,.060),(.0355,.060)],mat('tea','#8a4310',.05,coat=1),(0,0,0),MG)
BK=empty('bk');lathe('pl',[(0,.003),(.040,.003),(.056,.010),(.057,.0115),(.040,.006),(0,.006)],enm,(0,0,0),BK);bis=mat('bis','#c98f46',.9,bump=.6,scale=120);[lathe('bi',[(0,.0),(.020,.0),(.0215,.003),(.020,.0062),(0,.0068)],bis,(x,y,z),BK,24) for x,y,z in((-.012,.008,.006),(.016,-.006,.0062),(.002,.004,.0130))]
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
def put(e,loc,rz=0):
    tree(e,loc is not None)
    if loc is not None:e.location=loc;e.rotation_euler=(0,0,rz)
def screenm(png,g=1.3):   # a screen only glows
    m=imgmat('m_'+png,os.path.abspath(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names):
    e=empty('mob');box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk','#0c0d10',.15,coat=.8),e,.006);R={}
    for q in names:o=quad('ms',.071,.153,screenm(q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
MO,SM=phone(['chat1','chat2','lockm']);GP,SGp=phone(['lockg','quiet','call'])
tl=mat('teal','#2b7f8c',.5,bump=.15,scale=30);CHR=empty('chair',(0,.80,-.72))
for s in(-1,1):tube('cl',[(s*.20,.06,0),(s*.20,.10,.45),(s*.195,.16,.98)],.013,tl,CHR);tube('cf',[(s*.20,-.32,0),(s*.20,-.30,.45)],.013,tl,CHR)
for i in range(4):box('cs',(.42,.075,.016),(0,.06-.095*i,.455),tl,CHR,.003)
for z in(.66,.78,.92):box('cb',(.40,.016,.055),(0,.125+(z-.66)*.13,z),tl,CHR,.003,(-.12,0,0))
CHS=link(bpy.data.objects.new('chs',blob(.02,.02,55)),CHR);CHS.location=(0,.160,.945);CHS2=link(bpy.data.objects.new('chs2',blob(.2,.05,56)),CHR);CHS2.location=(0,-.08,.46)
# ------------------------------------------------------------------ garden
def dyn(name,rough=.95,bump=.5,scale=6):return mat(name,'#777777',rough,bump=bump,scale=scale)
grs=dyn('grass',.95,.8,30);box('gr',(40,24,.1),(0,10.5,-.77),grs,None,0);hdg=dyn('hedge',.95,1,9);box('hedge',(16,.7,1.15),(0,5.6,-.2),hdg,None,.12);hds=box('hs',(16,.74,.14),(0,5.6,.42),snw,None,.05);random.seed(3)
def scatter(n,N,fn,size,m,up=0):
    vs=[];fs=[]
    for _ in range(N):
        p=V(fn());a=random.uniform(0,6.28);k=size*random.uniform(.6,1.3)
        if up:u=V((random.uniform(-.25,.25),0,1))*k;w=V((.10,0,0))*k
        else:b=random.uniform(-.8,.8);u=V((math.cos(a),.4*b,math.sin(a)))*k;w=V((-math.sin(a),b,math.cos(a)))*k*.6
        i=len(vs);vs+=[p-u*(0 if up else 1)-w*(1 if up else 0),p+w,p+u,p-w*(0 if up else 1)];fs.append((i,i+1,i+2,i+3))
    return mesh(n,[tuple(v) for v in vs],fs,m)
hd2=dyn('hedge2',.7,0,1);gr2=dyn('grass2',.8,0,1)
scatter('hl',5200,lambda:(random.uniform(-4,4),5.25-random.random()*.12,random.uniform(-.7,.45)),.07,hd2);scatter('hlt',900,lambda:(random.uniform(-4,4),random.uniform(5.2,5.8),.42+random.random()*.08),.07,hd2)
scatter('gb',7000,lambda:((lambda y:(random.uniform(-1,1)*(.8+y*.42),y,-.72))(random.uniform(1.0,5.1))),.075,gr2,1)
GLV=[scatter('gl',260,lambda:((lambda y:(random.uniform(-1,1)*(.8+y*.42),y,-.70))(random.uniform(1.0,5.0))),.055,LMS[i]) for i in(0,1,2)]
stw=mat('cstone','#c4a878',.9,bump=.6,scale=5,c2='#a58a60');box('house',(4.4,3,2.9),(-3.0,9.5,.7),stw,None,.02);slt=dyn('slate2',.8,.4,8)
mesh('roof',[(-5.4,7.8,2.05),(-.6,7.8,2.05),(-.6,9.5,3.7),(-5.4,9.5,3.7)],[(0,1,2,3)],slt,None,False);box('chim',(.5,.5,1.2),(-1.5,9.2,3.7),stw,None,.02)
wlit=mat('wlit','#ffb54a',.5,emit=1);MC['wlit'].cycles.emission_sampling='NONE'
for x in(-3.6,-1.35):box('wf',(.86,.06,1.0),(x,7.98,.85),mat('wfr','#efe8d8',.5),None,0);box('ww',(.70,.06,.84),(x,7.95,.85),wlit,None,0);box('wb',(.05,.08,.84),(x,7.92,.85),MC['wfr'],None,0)
box('door',(.8,.06,1.7),(-2.45,7.97,.10),mat('door','#2a5f9e',.5),None,0)
br=mat('bark','#4a382b',.95,bump=.9,scale=25);LV=[]
def branch(p,d,l,r,k):
    q=p+d*l;tube('b',[p,p.lerp(q,.5)+V((random.uniform(-.06,.06),0,random.uniform(-.04,.04))),q],r,br,rad=[1,.85,.65],res=3)
    if k==0:
        for _ in range(16):LV.append(q+V((random.gauss(0,.22),random.gauss(0,.18),random.gauss(0,.18))))
        return
    for s in(-1,1,random.choice((-1,1))*.3):e=V((d.x+s*random.uniform(.45,.75),random.uniform(-.25,.25),d.z+random.uniform(-.15,.2))).normalized();branch(q,e,l*random.uniform(.70,.82),r*.62,k-1)
random.seed(21);branch(V((1.25,4.0,-.75)),V((-.05,0,1)),1.05,.13,4)
tlf=dyn('treeleaf',.8,0,1);LO=[]
for g_ in range(6):
    vs=[];fs=[]
    for p in LV[g_::6]:a=random.uniform(0,6.28);b=random.uniform(-.8,.8);u=V((math.cos(a),.3*b,math.sin(a)))*.095;w=V((-math.sin(a),b,math.cos(a)))*.06;i=len(vs);vs+=[p-u,p+w,p+u,p-w];fs.append((i,i+1,i+2,i+3))
    LO.append(mesh('tl',[tuple(v) for v in vs],fs,tlf))
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],em.inputs['Color']);nt.links.new(em.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE'
box('sky',(60,.05,30),(0,24,6),sky,None,0).visible_shadow=False;rp.color_ramp.elements[0].position=.30;rp.color_ramp.elements[1].position=.62
hil=dyn('hill',.95,0,1);random.seed(5)
for i in range(9):ball('hill',(3.4,1.5,random.uniform(1.4,2.8)),(-12+i*3,20,-.9),hil,None,20)
# Mia's own desk, far away: pink cloth, one red pawn
OA=V((30,0,0));box('desk',(1.8,1.6,.04),OA+V((0,.1,-.02)),mat('clo','#e9a08c',.95,sheen=.5,bump=.18,scale=260),None,.004);mp=piece('b','P');mp.location=OA+V((-.062,.055,0));mp2=piece('b','K');mp2.location=OA+V((.066,.10,0))
# ------------------------------------------------------------------ light
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
su=bpy.data.lights.new('sun','SUN');su.angle=.03;SU=bpy.data.objects.new('sun',su);col.objects.link(SU);SF=area('soft',(-.6,-.5,1.6),(0,0,0),10,1.3,'#ffffff');BKL=area('back',(.5,1.5,1.0),(0,0,.05),5,.8,'#ffffff');PRL=area('porch',(-.55,-.62,.42),(.05,.0,.03),0,.25,'#ff9a50');DK=area('dk',OA+V((-.45,.40,.6)),OA,2.1,.45,'#fff0dc')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def mix(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))
# u -> sky top, bottom, strength | sun energy, colour, direction | soft, back energy, soft colour | world strength | grass, hedge, tree leaf, roof, hill | tree leaves left | window glow
SE=[(0,'#5f9fd8','#ffe9b8',1.25,8.5,'#ffd08a',(.85,-.45,-.60),2.6,3,'#dfeaff',.42,'#6c7f45','#3d5c34','#5a8040','#6b5a55','#7d9a68',1,.0),
(.42,'#7fa6cc','#ffd49a',1.1,7.5,'#ffb060',(.9,-.42,-.42),2.6,3.5,'#dfe6ff',.38,'#8f9440','#5a6a30','#d9801e','#6b5a55','#a08a58',.85,.6),
(.68,'#5a6f9e','#f0a070',.75,1.3,'#ff8a4a',(.95,-.25,-.24),4,5,'#b9c8ee',.38,'#7a7440','#54582f','#b8541c','#5b5055','#7a6a60',.34,2.2),
(.84,'#33508c','#b98aa0',.48,0,'#ff8a4a',(.95,-.25,-.2),3.6,4.5,'#9db8f0',.30,'#a9b2b4','#5c6a5c','#8a4a20','#9aa4b8','#7f8aa8',.10,3.4),
(1,'#16296a','#5a78b8',.42,0,'#ff8a4a',(.95,-.25,-.2),4.2,6.5,'#86a8f0',.26,'#dfe9ff','#6f8080','#8a4a20','#dfe9ff','#8fa6d8',0,4.6)]
def season(u,s=None):
    i=0
    while i<len(SE)-2 and u>SE[i+1][0]:i+=1
    a,b=SE[i],SE[i+1];k=min(1,max(0,(u-a[0])/(b[0]-a[0])));f=lambda j:a[j]+(b[j]-a[j])*k;c=lambda j:mix(a[j],b[j],k)
    rp.color_ramp.elements[1].color=c(1);rp.color_ramp.elements[0].color=c(2);em.inputs['Strength'].default_value=f(3);su.energy=f(4);su.color=c(5)[:3];d=V(a[6]).lerp(V(b[6]),k);SU.rotation_euler=d.to_track_quat('-Z','Y').to_euler();SF.data.energy=f(7);BKL.data.energy=f(8);SF.data.color=BKL.data.color=c(9)[:3];bg.inputs[0].default_value=c(9);bg.inputs[1].default_value=f(10)
    for o in GLV:o.hide_render=not(.30<u<.93)
    B_(MC['hedge2'],'Base Color').default_value=tuple(q*1.5 for q in c(12)[:3])+(1,);B_(MC['grass2'],'Base Color').default_value=tuple(q*1.12 for q in c(11)[:3])+(1,)
    for n_,j in(('grass',11),('hedge',12),('treeleaf',13),('slate2',14),('hill',15)):
        # these materials use a plain colour
        B_(MC[n_],'Base Color').default_value=c(j)
    for i_,o in enumerate(LO):o.hide_render=i_>=round(f(16)*6)
    B_(MC['wlit'],'Emission Strength').default_value=f(17)
    q=sm((u-.76)/.22) if s is None else s
    for o in(hds,CHS,CHS2):o.hide_render=q<.05
    hds.scale=(1,1,max(.05,q));CHS.scale=(10,.8,max(.05,q));CHS2.scale=(1,.72,max(.05,q))
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
