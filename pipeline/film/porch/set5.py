# ONE BULB (metres). Four small sets, each bulb hangs at the set's origin so shots can match-cut on it.
# A fire station (x=0) | B Dad's porch at night (x=20) | C my kitchen counter (x=40, counter top z=0) | D Dad's armchair table (x=60, table top z=0)
# Reusable: Bulb (old carbon-filament bulb, dims and fades), gooseneck lamp, fire engine front, wet porch with door/letterbox/wellies, food box with roast potatoes, alarm clock clockset(h,m), sticky(), keys, armchair, crossword, glasses
exec(open('pup.py').read().split('class Pup')[0])
import os,sys
from mathutils import noise as nz
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
CUR=None
def setcol(n):
    global col,CUR;c=bpy.data.collections.new(n);S.collection.children.link(c);col=c;CUR=c;return c
def lathe(n,prof,m,loc=(0,0,0),parent=None,N=48):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def spl(p,k=5):   # smooth profile
    out=[];n=len(p)
    for i in range(n-1):
        a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in(0,1)))
    out.append(p[-1]);return [(max(0,r),z) for r,z in out]
def quad(n,w,h,m,parent=None,flat=False):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2 if flat else 0,0),(w/2,-h/2 if flat else 0,0),(w/2,h/2 if flat else 0,0 if flat else h),(-w/2,h/2 if flat else 0,0 if flat else h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
def glassm(name,tint='#ffffff',refl=1.0,rough=.03):   # thin glass: clear + reflections, no refraction, no noise
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new
    t=N('ShaderNodeBsdfTransparent');t.inputs[0].default_value=lin(tint);g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=rough;w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.22;mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=refl;mx=N('ShaderNodeMixShader');o=N('ShaderNodeOutputMaterial')
    nt.links.new(w.outputs['Fresnel'],mu.inputs[0]);nt.links.new(mu.outputs[0],mx.inputs[0]);nt.links.new(t.outputs[0],mx.inputs[1]);nt.links.new(g.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0]);return m
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
brass=mat('brass','#b98a3c',.28,metal=1,bump=.05,scale=120);blk=mat('blk','#131315',.35,coat=.4);chrome=mat('chrome','#dcdcdc',.10,metal=1);white=mat('white','#efece4',.45,coat=.2)
# ------------------------------------------------------------------ the bulb
bglass=glassm('bglass','#fff4e2',.9);stemg=glassm('stemg','#f7ead2',.6)
class Bulb:
    def __init__(s,at,parent=None):
        s.e=empty('bulb',at,parent);P=spl([(0,-.066),(.0022,-.064),(.0050,-.0585),(.014,-.053),(.0245,-.040),(.0300,-.020),(.0305,.000),(.0265,.022),(.0195,.040),(.0145,.052),(.0132,.060)]);g=lathe('glass',P,bglass,(0,0,0),s.e,56);g.visible_shadow=False
        lathe('sock',spl([(.0133,.058),(.0165,.058),(.0172,.062),(.0172,.088),(.0150,.094),(.0085,.099),(.0060,.104),(0,.104)],3),brass,(0,0,0),s.e,40)
        for k in range(3):lathe('rg',[(.0170,.066+k*.008),(.0184,.0675+k*.008),(.0170,.069+k*.008)],brass,(0,0,0),s.e,40)
        o=lathe('stem',spl([(.0095,.056),(.0055,.044),(.0042,.028),(.0050,.022),(0,.019)]),stemg,(0,0,0),s.e,24);o.visible_shadow=False
        wi=mat('wire','#6a4a30',.4,metal=.8)
        for q in(-1,1):tube('w',[(q*.002,0,.022),(q*.008,0,.018),(q*.0105,0,.014)],.0006,wi,s.e).visible_shadow=False
        s.m=mat('fil%d'%len(MC),'#ff9a3c',.5,emit=1);s.m.cycles.emission_sampling='NONE'
        pts=[];n=90
        for i in range(n+1):   # one long hairpin, up and down around the stem
            u=i/n;a=-pi+2*pi*u*.985;z=-.011+.0235*math.cos(5*2*pi*u*.5*2);r=.0125+.0035*math.sin(z*60);pts.append((-r*math.cos(a+pi)*1.0,r*math.sin(a+pi),z))
        s.f=tube('fil',pts,.00072,s.m,s.e,res=4);s.f.visible_shadow=False
        l=bpy.data.lights.new('bl','POINT');l.shadow_soft_size=.022;s.l=l;s.lo=link(bpy.data.objects.new('bl',l),s.e);s.lo.location=(0,0,-.012);s.lo.visible_camera=False
    def lit(s,k,W,t=0,c='#ffad5c'):   # k 1 = full, falling to 0: the filament goes orange, red, dark
        k=max(0,k);fl=1+.015*math.sin(t*31)+.012*math.sin(t*19);B_(s.m,'Emission Color').default_value=lin('#ffb866') if k>.75 else tuple(a+(b-a)*(k/.75) for a,b in zip(lin('#c41a04'),lin('#ffb866')))
        B_(s.m,'Emission Strength').default_value=26*k**1.3*fl;B_(s.m,'Base Color').default_value=lin('#2a1c16');s.l.energy=W*k**2.2*fl;s.l.color=lin(c)[:3]
def cloth_cord(p,parent):tube('cord',p,.0032,mat('cord','#5d4630',.9,bump=.6,scale=700),parent,res=6)
# ================================================================== A fire station
CA=setcol('A');A=empty('A');BA=Bulb((0,0,0),A);cloth_cord([(0,0,.102),(.002,0,.3),(0,0,.62),(0,0,1.4)],A)
red=mat('engred','#c0131a',.16,coat=1,bump=.015,scale=3);gold=mat('gold','#e0b252',.25,metal=1)
EN=empty('eng',(.02,1.55,-.62),A)   # front of an old fire engine, origin between the lamps
box('hood',(.92,1.0,.78),(0,.62,.10),red,EN,.10);box('hood2',(.70,.9,.20),(0,.62,.50),red,EN,.09)
box('grf',(.56,.05,.66),(0,.10,.10),chrome,EN,.03);box('gri',(.49,.052,.59),(0,.095,.10),blk,EN,.02)
for i in range(15):box('sl',(.014,.03,.57),(-.224+i*.032,.070,.10),chrome,EN,.004)
box('grc',(.03,.04,.66),(0,.062,.10),chrome,EN,.008)
hl=mat('hlens','#fff2d8',.08,coat=1,emit=.55);MC['hlens'].cycles.emission_sampling='NONE'
for q in(-1,1):
    h=empty('hl',(q*.43,-.02,.12),EN);h.rotation_euler=(pi/2,0,0);lathe('hb',spl([(.02,-.20),(.085,-.14),(.125,-.04),(.133,.0),(.128,.016),(.118,.014)]),chrome,(0,0,0),h);lathe('hg',spl([(0,.030),(.06,.026),(.105,.014),(.119,.004)]),hl,(0,0,0),h)
    tube('fen',[(q*.50,.9,-.05),(q*.66,.55,.02),(q*.70,.25,-.06),(q*.68,.10,-.30)],.13,red,EN,rad=[1,1,1,.8])
    lathe('bc',[(0,.0),(.055,0),(.055,.03),(.045,.09),(.0,.115)],mat('beac','#ff2a1a',.1,coat=1,emit=1.4) if q<0 else mat('beac2','#ffb01a',.1,coat=1,emit=1.1),(q*.42,.75,1.12),EN)
box('bmp',(1.50,.09,.15),(0,-.10,-.34),chrome,EN,.04);box('cab',(1.35,.5,.62),(0,1.05,.82),red,EN,.08);box('ws',(1.14,.03,.40),(0,.79,.86),mat('dglass','#0f1a22',.05,coat=1),EN,.03);box('wsd',(.03,.05,.42),(0,.775,.86),chrome,EN,.005)
bell=lathe('bell',spl([(.0,.13),(.035,.125),(.05,.09),(.06,.04),(.09,.0),(.084,.0)]),gold,(.0,.32,.63),EN);lathe('bs',[(.02,0),(.02,.05)],chrome,(0,.32,.59),EN)
brk=mat('brick','#8a4a32',.95,bump=.4,scale=40,c2='#6f3725')
box('mort',(5,.1,4),(0,3.42,.3),mat('mort','#3d2a22',.95),A,0);random.seed(4)
for r_ in range(26):
    for k in range(15):box('br',(.225,.05,.072),(-1.75+k*.245+(.12 if r_%2 else 0),3.36+random.uniform(-.006,.006),-1.1+r_*.088),brk,A,.006)
for i in range(3):   # helmets on hooks at the back
    h=empty('hm',(-1.15+i*.38 if i<2 else 1.05,3.20,.92),A);y=mat('helm','#f0b21a',.3,coat=.7);lathe('h1',spl([(0,.15),(.07,.135),(.11,.08),(.118,.02),(.17,-.02),(.165,-.025)]),y,(0,0,0),h);box('hb',(.09,.02,.10),(0,-.135,.06),mat('red2','#b0161c',.4),h,.01)
fl=box('fl',(6,7,.1),(0,1,-1.55),mat('conc','#6e6a64',.25,bump=.08,scale=3,coat=.4),A,0)
# ================================================================== B Dad's porch
CB=setcol('B');Bp=empty('B',(20,0,0));BB=Bulb((0,0,0),Bp)
tealw=mat('boards','#2d6670',.50,bump=.12,scale=9,coat=.15);WY=.27;random.seed(9)
for i in range(30):b_=box('bd',(4.4,.030,.128),(0,WY+.022,-2.0+i*.118),tealw,Bp,.004,(.085,0,0))
lampg=mat('lampg','#e8e4d6',.25,coat=.8);irn=mat('iron','#17191c',.4,metal=.7,bump=.05,scale=90)
lathe('sh',spl([(.0165,.104),(.030,.110),(.040,.100),(.075,.078),(.128,.060),(.140,.052),(.1405,.049)]),mat('shade','#14363c',.22,coat=.9),(0,0,0),Bp,64);lathe('shi',spl([(.0165,.100),(.030,.104),(.040,.094),(.074,.072),(.127,.055),(.1395,.049)]),lampg,(0,0,0),Bp,64)
tube('gn',[(0,0,.10),(0,0,.19),(0,.03,.255),(0,.11,.285),(0,.20,.262),(0,.262,.225)],.0095,irn,Bp,res=10);pl=lathe('wp',spl([(0,.024),(.03,.022),(.046,.008),(.048,0)]),irn,(0,WY+.006,.225),Bp);pl.rotation_euler=(pi/2,0,0)
# the door, red, a brass 7, letterbox, knob
dr=mat('door','#c3281f',.28,coat=.7,bump=.03,scale=20);DX=.66;frm=mat('frame','#ece7da',.4,coat=.3)
box('dr',(.86,.05,2.05),(DX,WY+.0,-.985),dr,Bp,.004)
for x in(-.20,.20):
    for z,h in((-.42,.62),(-1.40,.80)):box('pn',(.30,.03,h),(DX+x,WY-.020,z),mat('door2','#a81f18',.28,coat=.7),Bp,.012);box('pi',(.24,.03,h-.06),(DX+x,WY-.030,z),dr,Bp,.014)
for x in(-.49,.49):box('jf',(.115,.12,2.25),(DX+x,WY-.01,-.93),frm,Bp,.006)
box('jt',(1.10,.13,.13),(DX,WY-.015,.115),frm,Bp,.008);box('lb',(.27,.020,.075),(DX,WY-.036,-.86),brass,Bp,.006);box('lb2',(.21,.012,.036),(DX,WY-.050,-.862),mat('brass2','#8d6a2c',.35,metal=1),Bp,.003)
ball('kn',(.032,.032,.032),(DX-.355,WY-.075,-.93),brass,Bp,24);lathe('kp',[(0,.01),(.035,.008),(.038,0)],brass,(DX-.355,WY-.028,-.93),Bp).rotation_euler=(pi/2,0,0)
def digit(ch,at,size,m,parent):
    cu=bpy.data.curves.new('t','FONT');cu.body=ch;cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');cu.size=size;cu.extrude=.005;cu.bevel_depth=.0014;cu.align_x='CENTER';o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.materials.clear();d=link(bpy.data.objects.new('dg',me),parent,m);d.rotation_euler=(pi/2,0,0);d.location=at;return d
digit('7',(DX,WY-.040,-.40),.20,brass,Bp)
# window with a lit blind, somebody still up
WX=-.80;box('wo',(.92,.09,1.16),(WX,WY-.0,-.62),frm,Bp,.008);wlit=mat('wlit','#ffb350',.6,emit=1.6);MC['wlit'].cycles.emission_sampling='NONE';box('wl',(.76,.02,1.0),(WX,WY-.045,-.62),wlit,Bp,0)
curt=mat('curt','#c96a28',.9,bump=.2,scale=80,emit=.6);MC['curt'].cycles.emission_sampling='NONE'
for q in(-1,1):
    v=[];f=[];N=24
    for a in range(2):
        for b in range(N+1):u=b/N;v.append((WX+q*(.38-.17*u-(.05*u*(1-a))),WY-.062+.010*math.sin(u*22),-.12-1.0*a))
    for b in range(N):f.append((b,b+1,b+N+2,b+N+1))
    mesh('cu',v,f,curt,Bp)
for x in(0,):box('mu',(.035,.03,1.0),(WX,WY-.072,-.62),frm,Bp,.004)
box('mh',(.76,.03,.035),(WX,WY-.072,-.50),frm,Bp,.004);box('sil',(1.02,.16,.05),(WX,WY-.07,-1.215),frm,Bp,.01)
wgl=glassm('wgl','#ffffff',.5,.06);quad('wg',.76,1.0,wgl,Bp).location=(WX,WY-.09,-1.12)
# floor: wet stone, a mat, boots, a bay tree
wet=mat('wet','#4a5358',.10,bump=.35,scale=5,c2='#343b40',coat=1);box('st',(4.4,1.5,.12),(0,-.45,-2.07),wet,Bp,.02);box('st2',(4.4,2.4,.12),(0,-2.35,-2.22),wet,Bp,.02)
for x in(-1.1,0,1.1):box('jt',(.012,1.5,.004),(x,-.45,-2.0095),mat('dkj','#1c2124',.6),Bp,0)
box('mat',(.80,.46,.022),(DX,-.06,-2.0),mat('coir','#8f6a3a',.98,bump=1,scale=160,c2='#7a5528'),Bp,.004)
def boot(x,y,rz,m,h=.30):
    e=empty('bt',(x,y,-2.01),Bp);e.rotation_euler=(0,0,rz);lathe('l',spl([(.050,.07),(.052,.12),(.058,.20),(.066,h),(.070,h+.005),(.062,h+.004),(.05,.16),(0,.15)]),m,(0,.05,0),e,28);ball('f',1,(0,-.035,.045),m,e,28,lambda d:(d[0]*.052,d[1]*.125,d[2]*.045+.0*d[1]));box('s',(.10,.27,.022),(0,-.03,.011),mat('sole','#1a1a18',.7),e,.01);tube('b',[(.071*math.cos(a/16*2*pi),.05+.071*math.sin(a/16*2*pi),h-.025) for a in range(16)],.004,mat('strap','#d8c26a',.5),e,cyc=True)
wg=mat('welly','#3f6b34',.18,coat=.9);boot(.06,-.02,.15,wg);boot(-.085,.0,-.08,wg);yw=mat('welly2','#f2b61c',.18,coat=.9)
PT=empty('pot',(-.60,-.02,-2.01),Bp);lathe('p',spl([(0,0),(.12,0),(.14,.02),(.175,.26),(.19,.27),(.19,.31),(.17,.31),(.16,.27),(0,.27)],3),mat('terra','#b5623a',.8,bump=.2,scale=40),(0,0,0),PT)
tube('tr',[(0,0,.25),(.005,0,.45),(0,0,.62)],.014,mat('bark','#4a382b',.9,bump=.8,scale=40),PT);lm=mat('bay','#3d6b3a',.35,coat=.4);random.seed(2);vs=[];fs=[]
for _ in range(900):
    d=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();p=V((0,0,.80))+d*random.uniform(.17,.235);a=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();u=(d*.6+a*.8).normalized()*.030;w_=u.cross(d).normalized()*.012;i=len(vs);vs+=[tuple(p-u),tuple(p+w_),tuple(p+u),tuple(p-w_)];fs.append((i,i+1,i+2,i+3))
mesh('lv',vs,fs,lm,PT,False);ball('core',.17,(0,0,.80),mat('bayd','#1c331c',.9),PT,20)
UM=empty('um',(1.22,.12,-2.0),Bp);UM.rotation_euler=(.10,-.10,0);lathe('u',spl([(0,.0),(.008,.02),(.030,.10),(.038,.45),(.020,.66),(.007,.70)]),mat('umb','#e8b02a',.5,bump=.15,scale=60),(0,0,0),UM,10);tube('uh',[(0,0,.68),(0,0,.86),(.012,0,.90),(.045,0,.90),(.05,0,.86)],.010,mat('wdh','#7a4a26',.4,coat=.5),UM)
# ================================================================== C my kitchen counter
CC=setcol('C');C_=empty('C',(40,0,0));box('ct',(2.6,.62,.05),(0,.0,-.025),mat('ctop','#f1ede6',.22,bump=.02,scale=9,c2='#e2dcd2',coat=.6),C_,.012)
box('cb',(2.6,.56,.8),(0,.02,-.46),mat('cab','#e9b63c',.45,bump=.03),C_,.004)
tile=mat('tile','#5fae9c',.12,coat=1,bump=.05,scale=14);tl2=mat('tile2','#6dbba8',.12,coat=1,bump=.05,scale=14);box('gro',(2.6,.02,1.4),(0,.325,.66),mat('grout','#e9e4d8',.9),C_,0);random.seed(6)
for i in range(12):
    for j in range(19):box('t',(.128,.016,.064),(-1.22+j*.134+(.067 if i%2 else 0),.312,.036+i*.070),tile if random.random()<.6 else tl2,C_,.005)
# food box: clear sides, roast potatoes and peas, blue lid
FB=empty('fb',(0,0,0),C_);pg=glassm('plast','#eef4f4',.55,.10)
def rbox(n,w,d,z0,z1,r,m,parent,taper=0,cap=True):
    pts=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,pi/2),(-w/2+r,-d/2+r,pi),(w/2-r,-d/2+r,1.5*pi)):
        for k in range(7):a=a0+k/6*pi/2;pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    n_=len(pts);v=[(x*(1-taper),y*(1-taper),z0) for x,y in pts]+[(x,y,z1) for x,y in pts];f=[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)]+([tuple(range(n_))[::-1],tuple(range(n_,2*n_))] if cap else [tuple(range(n_))[::-1]]);o=mesh(n,v,f,m,parent,False);return o
side=rbox('bx',.232,.160,.002,.072,.028,pg,FB,.07,False);side.visible_shadow=False
lidm=mat('lid','#1f63d6',.32,coat=.5,sss=.05);l1=rbox('lid',.246,.174,.070,.082,.032,lidm,FB);l1.modifiers.new('b','BEVEL').width=.003;l2=rbox('lid2',.206,.134,.080,.0865,.022,lidm,FB);l2.modifiers.new('b','BEVEL').width=.002
for q in(-1,1):box('clip',(.016,.07,.026),(q*.124,0,.066),lidm,FB,.004)
rst=mat('roast','#d08a2c',.45,bump=.7,scale=70,c2='#a85c18',coat=.5);pea=mat('pea','#5fa32e',.3,coat=.4);car=mat('carr','#ea7414',.35,coat=.4);random.seed(12)
for i in range(26):
    x,y=random.uniform(-.088,.088),random.choice((-.052,-.05,.0,.05))+random.uniform(-.004,.004);p=ball('rp',(random.uniform(.017,.023),random.uniform(.013,.017),random.uniform(.012,.016)),(x,y,random.uniform(.018,.052)),rst,FB,14);p.rotation_euler=(random.uniform(0,3),random.uniform(0,3),random.uniform(0,3))
for i in range(60):ball('pe',.0044,(random.uniform(-.095,.095),random.choice((-1,-1,1))*random.uniform(.055,.066),random.uniform(.009,.030)),pea,FB,8)
for i in range(9):lathe('ca',[(0,-.004),(.010,-.004),(.010,.004),(0,.004)],car,(random.uniform(-.08,.08),-.064,random.uniform(.02,.05)),FB,14).rotation_euler=(pi/2+random.uniform(-.4,.4),0,0)
lab=quad('lab',.150,.033,imgmat('labm',os.path.abspath('label.png'),0,.8),FB);lab.location=(0,-.0806,.020);lab.rotation_euler=(-.07*1.0,0,0)
def sticky(png,parent):   # a note whose lower edge curls up
    W_=.092;v=[];f=[];N=12;me=bpy.data.meshes.new('st');uvs=[]
    for i in range(N+1):
        u=i/N
        for x in(-.5,.5):v.append((x*W_,(-.5+u)*W_,.0006+.016*(1-u)**2.6));uvs.append((x+.5,u))
    for i in range(N):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me.from_pydata(v,[],f);uv=me.uv_layers.new()
    for l in me.loops:uv.data[l.index].uv=uvs[l.vertex_index]
    me.polygons.foreach_set('use_smooth',[True]*N);return link(bpy.data.objects.new('sty',me),parent,imgmat('i'+png,os.path.abspath(png),0,.85))
ST1=sticky('stick1.png',FB);ST2=sticky('stick2.png',FB)
for s_ in(ST1,ST2):s_.location=(.0,.0,.0870);s_.rotation_euler=(0,0,.10)
# keys with a red fob
KY=empty('ky',(0,0,0),C_);kmt=mat('kmet','#c9c4b8',.22,metal=1);tube('kr',[(.015*math.cos(a/20*2*pi),.015*math.sin(a/20*2*pi),.003) for a in range(20)],.0012,kmt,KY,cyc=True)
for a,mm,L in((.5,kmt,.048),(1.15,brass,.044),(1.8,kmt,.040)):
    k=empty('k',(0,0,.003),KY);k.rotation_euler=(0,0,a);lathe('kh',[(.0045,-.0011),(.0125,-.0011),(.0125,.0011),(.0045,.0011),(.0045,-.0011)],mm,(.026,0,0),k,24);box('kb',(L,.0062,.0020),(.036+L/2,0,0),mm,k,.0006)
    for q in range(4):box('kt',(.0035,.0032,.0020),(.036+L*.45+q*.006,-.004-.0008*(q%2),0),mm,k,.0003)
FO=empty('fo',(0,0,.004),KY);FO.rotation_euler=(0,0,-1.9);tube('fs',[(.014,0,0),(.028,0,.001)],.002,kmt,FO);hm=ball('ht',1,(.048,0,.002),mat('fob','#d3222e',.3,coat=.7),FO,28,lambda d:((.022*(d[0]*1.0+.32*abs(d[1])**1.2)),.020*d[1],.0052*d[2]))
MU=empty('mu',(0,0,0),C_);lathe('m',[(0,0),(.034,0),(.039,.006),(.041,.088),(.0395,.090),(.037,.088),(.035,.010),(0,.010)],mat('mugc','#e8604a',.25,coat=.8),(0,0,0),MU);tube('mh',[(.039,0,.070),(.064,0,.070),(.066,0,.035),(.038,0,.022)],.0055,mat('mugc','#e8604a'),MU);lathe('mt',[(0,.074),(.0365,.074)],mat('coffee','#3a1c0c',.08,coat=1),(0,0,0),MU)
LE=empty('le',(.52,.17,0),C_);lathe('bo',spl([(0,.0),(.05,0),(.06,.01),(.115,.055),(.125,.075),(.120,.076),(.055,.014),(0,.012)],3),mat('bowl','#f6f2ea',.2,coat=.7),(0,0,0),LE);[ball('lm',1,p,mat('lemon','#f2cf1f',.4,bump=.25,scale=160,coat=.3),LE,22,lambda d:(d[0]*.040+.006*d[0]**9,d[1]*.031,d[2]*.031)) for p in((-.035,.0,.062),(.04,.02,.064),(.0,-.035,.075))]
def screenm(png,g=1.25):
    m=imgmat('m_'+png,os.path.abspath(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names,parent):
    e=empty('mob',(0,0,0),parent);box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk','#0c0d10',.15,coat=.8),e,.006);o=quad('gl',.071,.153,mat('scr','#050608',.06,coat=1),e,True);o.location=(0,0,.0084);R={None:o}
    for q in names:o=quad('ms',.071,.153,screenm(q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
PC,SC=phone(['chat1','chat2','lock','list','dad1','dad2'],C_)
# ================================================================== D Dad's armchair table
CD=setcol('D');D_=empty('D',(60,0,0));tw=mat('walnut','#6b3d20',.30,bump=.05,scale=5,kind='wood',c2='#54301a',coat=.5)
lathe('tt',spl([(0,-.028),(.24,-.028),(.262,-.020),(.262,-.008),(.255,0)],2)+[(0,0)],tw,(0,0,0),D_,80);lathe('tl',spl([(.045,-.03),(.03,-.12),(.045,-.3),(.03,-.5)]),tw,(0,0,0),D_)
CLK=empty('ck',(.055,.105,0),D_);CLK.rotation_euler=(0,0,-.18);cg=empty('cg',(0,0,.066),CLK);cg.rotation_euler=(pi/2,0,0);mint=mat('clk','#d8432e',.22,coat=.9)
lathe('cb',spl([(0,-.045),(.040,-.044),(.052,-.034),(.056,-.010),(.0565,.004)]),mint,(0,0,0),cg);lathe('cr',spl([(.0565,.002),(.0590,.006),(.0565,.0115),(.0525,.009),(.0520,.004)]),chrome,(0,0,0),cg,64)
fc=quad('fa',.104,.104,imgmat('facem',os.path.abspath('face.png'),0,.6),cg,True);fc.location=(0,0,.0038);me=fc.data
import bmesh
N=48;v=[(0,0,0)]+[(.0522*math.cos(2*pi*j/N),.0522*math.sin(2*pi*j/N),0) for j in range(N)];me=bpy.data.meshes.new('fa');me.from_pydata(v,[],[(0,1+j,1+(j+1)%N) for j in range(N)]);uv=me.uv_layers.new()
for l in me.loops:p=v[l.vertex_index];uv.data[l.index].uv=(.5+p[0]/.104*.97,.5+p[1]/.104*.97)
fc.data=me;me.materials.append(bpy.data.materials['facem'])
HH_=empty('hh',(0,0,.0055),cg);HM_=empty('hm',(0,0,.0068),cg);hk=mat('hand','#141519',.4);box('h',(.0052,.031,.0010),(0,.0115,0),hk,HH_,.0008);box('m',(.0036,.044,.0010),(0,.0180,0),hk,HM_,.0008);ball('hc',(.0036,.0036,.0016),(0,0,.0076),mat('hred','#c8202c',.3),cg,14)
cgl=lathe('cgl',spl([(0,.0135),(.03,.0125),(.0525,.0085)]),glassm('cgl','#ffffff',.55,.02),(0,0,0),cg);cgl.visible_shadow=False
for q in(-1,1):b=lathe('be',spl([(0,.022),(.014,.019),(.021,.008),(.022,0)]),chrome,(q*.030,.006,.126),CLK,28);b.rotation_euler=(0,q*.42,0);tube('ft',[(q*.034,.0,.022),(q*.046,-.004,.0)],.0045,chrome,CLK)
tube('hd',[(-.018,.006,.140),(-.012,.006,.166),(.012,.006,.166),(.018,.006,.140)],.0024,chrome,CLK)
def clockset(h,m):HH_.rotation_euler=(0,0,-2*pi*((h%12)+m/60)/12);HM_.rotation_euler=(0,0,-2*pi*m/60)
MD=empty('md',(-.120,.045,0),D_);en=mat('mugd','#f3efe4',.2,coat=.8);lathe('m',[(0,0),(.034,0),(.040,.006),(.041,.080),(.0395,.083),(.037,.080),(.035,.010),(0,.010)],en,(0,0,0),MD);tube('mh',[(-.039,0,.064),(-.062,0,.064),(-.064,0,.034),(-.038,0,.020)],.0052,en,MD);tube('ms',[(.0412*math.cos(a/20*2*pi),.0412*math.sin(a/20*2*pi),.066) for a in range(20)],.0022,mat('band','#2f6f8f',.3,coat=.6),MD,cyc=True)
tea=lathe('mt',[(0,.0),(.0365,.0)],mat('tea','#8a4310',.06,coat=1),(0,0,.072),MD)
CWm=imgmat('cwm',os.path.abspath('cross.png'),0,.9);NP=quad('np',.170,.221,CWm,D_,True);NP.location=(-.085,-.115,.0012);NP.rotation_euler=(0,0,.24);tube('pen',[(-.030,-.165,.006),(-.100,-.090,.006)],.0038,mat('pen','#1f55b8',.25,coat=.7),D_)
GLS=empty('gl',(-.035,-.045,.0015),D_);gm=mat('gls','#5a2a1a',.2,coat=.7)
def glasses(e,m):
    for s in(-1,1):tube('gr',[(s*.031+.024*math.cos(a/14*2*pi),0,.018+.0185*math.sin(a/14*2*pi)) for a in range(14)],.0021,m,e,cyc=True);tube('ga',[(s*.055,0,.026),(s*.057,.05,.024),(s*.055,.105,.010)],.0018,m,e)
    tube('gb',[(-.008,0,.024),(0,-.001,.027),(.008,0,.024)],.0019,m,e)
glasses(GLS,gm);PD_,SD=phone(['none','three','got'],D_)
vel=mat('velvet','#2f6b4c',.9,sheen=.8,bump=.06,scale=200);AC=empty('ac',(-.36,.30,.02),D_);AC.rotation_euler=(0,0,-.35);box('ar',(.22,.80,.30),(.02,-.05,-.02),vel,AC,.09);box('ab',(.70,.26,1.1),(-.35,.42,.22),vel,AC,.12);box('as',(.5,.7,.22),(-.32,-.05,-.12),vel,AC,.08)
bl=mat('knit','#e2a32c',.95,sheen=.5,bump=1,scale=60,kind='knit');box('bk',(.245,.34,.018),(.02,-.10,.137),bl,AC,.008);box('bk2',(.018,.34,.26),(.137,-.10,.01),bl,AC,.008)
for i in range(16):tube('tas',[(.140,-.262+i*.0215,-.118),(.141,-.262+i*.0215,-.165)],.0032,bl,AC)
plum=mat('plum','#5c2b46',.92,bump=.2,scale=120);dw=WYD=.62
for x,w_,z,h in((-1.0,1.3,.4,2.6),(1.08,1.3,.4,2.6),(.04,.8,-.45,.9),(.04,.8,1.35,.7)):box('dw',(w_,.08,h),(x,dw+.04,z),plum,D_,0)
for x in(-.355,.435):box('wf',(.05,.09,1.05),(x,dw+.02,.50),frm,D_,.006)
for z in(-.01,1.01):box('wf',(.84,.09,.05),(.04,dw+.02,z),frm,D_,.006)
box('wm',(.028,.04,1.0),(.04,dw+.03,.5),frm,D_,.004);box('wh',(.76,.04,.028),(.04,dw+.03,.56),frm,D_,.004);box('ws',(.94,.14,.035),(.04,dw-.03,-.05),frm,D_,.008)
nsky=mat('nsky','#0a1c36',.9,emit=1);MC['nsky'].cycles.emission_sampling='NONE';box('ns',(6,.05,5),(0,5,1),nsky,D_,0)
PG=ball('pg',.05,(.42,2.3,.02),mat('pglow','#ff8a1e',.5,emit=3.2),D_,16);MC['pglow'].cycles.emission_sampling='NONE'   # the porch light, seen through the window
wd_=glassm('wetgl','#dfe9f2',.5,.05);quad('wg',.76,1.0,wd_,D_).location=(.04,dw+.01,0);random.seed(17);dm=glassm('drop','#cfe2f2',2.2,.02)
DRP=[ball('dp',(r_,r_*.5,r_*random.uniform(1.1,1.7)),(random.uniform(-.32,.40),dw+.002,random.uniform(.02,.98)),dm,D_,10) for r_ in [random.uniform(.0018,.0055) for _ in range(150)]]
SHD=empty('ld',(.40,.36,.62),D_);lathe('ls',[(.10,.16),(.17,-.04),(.168,-.04),(.099,.16)],mat('lsh','#f0c27a',.9,emit=.9),(0,0,0),SHD);MC['lsh'].cycles.emission_sampling='NONE';tube('lp',[(0,0,-1.4),(0,0,.1)],.010,brass,SHD)
# ------------------------------------------------------------------ light, camera
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
col=CA;A1=area('a1',(-1.0,-.4,1.4),(0,1.6,-.4),70,1.2,'#ffd9a8');A2=area('a2',(1.5,.6,.9),(0,1.7,-.3),22,.5,'#ff9a5c');A3=area('a3',(0,2.5,1.6),(0,3.3,.3),16,1.0,'#ffc890')
col=CB;B1=area('b1',(18.6,-2.6,1.6),(20.2,.2,-1.0),14,1.6,'#6f9cff');B2=area('b2',(21.8,-1.2,1.4),(20,.2,-.8),0,.25,'#9fc0ff')
col=CC;C1=area('c1',(39.0,-.5,.95),(40,0,0),14,.8,'#fff2dc');C2=area('c2',(40.7,.05,.62),(40,0,0),4,.30,'#ffcf96')
col=CD;D1=area('d1',(60.40,.30,.66),(60,-.02,0),5,.20,'#ffb868');D2=area('d2',(59.7,-.7,.7),(60,0,.05),1.1,.8,'#7f9fe0');D3=area('d3',(60.3,1.2,1.1),(60,0,0),0,.5,'#8fb4ff')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#5a6a90');bg.inputs[1].default_value=.10
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
def world(c,k):bg.inputs[0].default_value=lin(c);bg.inputs[1].default_value=k
SETS=dict(A=CA,B=CB,C=CC,D=CD)
def use(k):
    for q,c in SETS.items():
        if c.hide_render!=(q!=k):c.hide_render=q!=k
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
