# GRAN'S GOLD DRESS (metres). A dressmaker's shop window | B work table: gift box, mending, phone | C Gran's living room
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
def rbox(n,w,d,z0,z1,r,m,parent,taper=0,cap=True):
    pts=[]
    for cx,cy,a0 in((w/2-r,d/2-r,0),(-w/2+r,d/2-r,pi/2),(-w/2+r,-d/2+r,pi),(w/2-r,-d/2+r,1.5*pi)):
        for k in range(7):a=a0+k/6*pi/2;pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    n_=len(pts);v=[(x*(1-taper),y*(1-taper),z0) for x,y in pts]+[(x,y,z1) for x,y in pts];f=[(i,(i+1)%n_,n_+(i+1)%n_,n_+i) for i in range(n_)]+([tuple(range(n_))[::-1],tuple(range(n_,2*n_))] if cap else [tuple(range(n_))[::-1]]);o=mesh(n,v,f,m,parent,False);return o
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

# ------------------------------------------------------------------ sequins, gown, dress forms
def nodes(m):return m.node_tree.nodes,m.node_tree.links
def sequin(name,c='#f2b440',dark='#8a5210',size=.0075,tilt=.95,rough=.20):
    m=mat(name,c,rough,metal=1);N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    uv=N.new('ShaderNodeUVMap');v=N.new('ShaderNodeTexVoronoi');v.voronoi_dimensions='2D';v.inputs['Scale'].default_value=1/size;v.inputs['Randomness'].default_value=.35;L.new(uv.outputs[0],v.inputs['Vector'])
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeVectorMath');s.operation='SUBTRACT';s.inputs[1].default_value=(.5,.5,.5);L.new(v.outputs['Color'],s.inputs[0])
    k=N.new('ShaderNodeVectorMath');k.operation='SCALE';k.inputs['Scale'].default_value=tilt;L.new(s.outputs[0],k.inputs[0]);a=N.new('ShaderNodeVectorMath');a.operation='ADD';L.new(g.outputs['Normal'],a.inputs[0]);L.new(k.outputs[0],a.inputs[1]);z=N.new('ShaderNodeVectorMath');z.operation='NORMALIZE';L.new(a.outputs[0],z.inputs[0]);L.new(z.outputs[0],b.inputs['Normal'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c);r.color_ramp.elements[0].position=.40;r.color_ramp.elements[1].color=lin(dark);r.color_ramp.elements[1].position=.66;L.new(v.outputs['Distance'],r.inputs['Fac']);L.new(r.outputs[0],b.inputs['Base Color']);m['tilt']=0;return m
SEQ=sequin('seq');SEQb=sequin('seqb',size=.006)
def grid(n,f,nu,nv,m,parent=None,uvf=None,cyc=True):   # surface f(u,v) -> point, u,v in 0..1
    U=[i/nu for i in range(nu+1)];vs=[f(u,j/nv) for j in range(nv+1) for u in U];fs=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);l=me.uv_layers.new();uvf=uvf or (lambda u,v:(u,v))
    for q in me.loops:i=q.vertex_index;l.data[q.index].uv=uvf(U[i%(nu+1)],(i//(nu+1))/nv)
    me.polygons.foreach_set('use_smooth',[True]*len(fs));return link(bpy.data.objects.new(n,me),parent,m)
def itp(T,z):
    for a,b in zip(T,T[1:]):
        if z<=b[0]:
            u=sm((z-a[0])/(b[0]-a[0])) if 0 else max(0,(z-a[0])/(b[0]-a[0]));return tuple(p+(q-p)*u for p,q in zip(a[1:],b[1:]))
    return T[-1][1:]
def smoothT(T,k=6):
    out=[];n=len(T)
    for i in range(n-1):
        a,b,c,d=T[max(0,i-1)],T[i],T[i+1],T[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in range(len(b))))
    return out+[T[-1]]
GT=smoothT([(.0,.335,.300),(.10,.295,.262),(.25,.232,.200),(.45,.186,.152),(.70,.176,.136),(.88,.182,.139),(1.0,.153,.116),(1.10,.125,.098),(1.20,.147,.118),(1.28,.160,.124),(1.36,.160,.112)])
def gown(a,v,twist=0,flare=1.0,t=0,top=True):
    d=abs((a+pi/2+pi)%(2*pi)-pi);zt=1.345-.050*math.exp(-(d/.16)**2)-.075*sm((d-.75)/1.3);z=.015+(zt-.015)*v;rx,ry=itp(GT,z);k=max(0,(.72-z)/.72);aa=a+twist*k*k*1.2
    fo=1+(.20*k**1.25)*(math.sin(9*aa+1.1*math.sin(2*aa+.7))*.62+.38*math.sin(14*aa+2.2+t))+(flare-1)*k**1.4
    b=.022*math.exp(-((z-1.255)/.055)**2)*math.exp(-((d-.42)/.30)**2);r=1.0;return((rx*fo*r+b*.2)*math.cos(a),(ry*fo*r+b)*math.sin(a),z+(.02*(flare-1)*k*math.sin(9*aa)))
def guv(u,v):return(u*1.05,v*1.45)
def gownmesh(parent,m=SEQ,nu=220,nv=110,**k):return grid('gown',lambda u,v:gown(-pi/2+2*pi*u+pi,v,**k),nu,nv,m,parent,guv)
def regown(o,nu=220,nv=110,off=0,**k):
    me=o.data;co_=[c for j in range(nv+1) for i in range(nu+1) for c in gown(-pi/2+2*pi*i/nu+pi,j/nv,**k)];me.vertices.foreach_set('co',co_);me.update()
linen=mat('linen','#e6d6bd',.85,bump=.25,scale=420);wood=mat('formwood','#5b2f18',.28,bump=.05,scale=6,kind='wood',c2='#43200f',coat=.6)
TT=smoothT([(.78,.05,.04),(.80,.148,.112),(.90,.166,.126),(1.0,.137,.104),(1.10,.111,.088),(1.20,.133,.104),(1.28,.147,.112),(1.38,.152,.092),(1.435,.118,.072),(1.465,.066,.056),(1.50,.050,.049),(1.56,.047,.047)])
def loft(T,m,parent,nu=64,sq=1.0):return grid('loft',lambda u,v:(lambda p,z:(p[0]*math.copysign(abs(math.cos(2*pi*u))**sq,math.cos(2*pi*u)),p[1]*math.copysign(abs(math.sin(2*pi*u))**sq,math.sin(2*pi*u)),z))(T[int(round(v*(len(T)-1)))][1:],T[int(round(v*(len(T)-1)))][0]),nu,len(T)-1,m,parent)
def stand(e,h=.80,z=1.56,r=.047):
    lathe('nc',spl([(r+.002,z-.004),(r+.006,z+.002),(r+.004,z+.012),(.02,z+.018),(.010,z+.026),(.022,z+.045),(.016,z+.064),(0,z+.070)]),wood,(0,0,0),e,40);lathe('po',[(.016,.12),(.016,h+.05)],wood,(0,0,0),e,20)
    for k in range(3):a=pi/2+k*2*pi/3;tube('tl',[(0,0,.20),(.10*math.cos(a),.10*math.sin(a),.16),(.22*math.cos(a),.22*math.sin(a),.012)],.013,wood,e)
def quadv(n,w,h,png,parent,m=None):return quad(n,w,h,m or imgmat('i'+png,os.path.abspath(png),0,.45),parent)
card=mat('cardb','#c9a676',.9)
def hangsign(png,parent,z,y,w=.30,h=.24,ny=.05,tilt=.05,ribz=1.47):
    e=empty('hs',(0,y,z),parent);e.rotation_euler=(-.05,tilt,0);box('b',(w,.005,h),(0,.004,0),card,e,.002);q=quadv('q',w-.004,h-.004,png,e);q.location=(0,0,-h/2+.002)
    for s in(-1,1):tube('rb',[(s*w*.40,.0,h/2-.01),(s*w*.30,.03,h/2+.5*(ribz-z-h/2)),(s*ny,-y*.75,ribz-z)],.0022,mat('ribbon','#c3122f',.4,sheen=.5),e)
    return e
# ================================================================== A the shop window (floor z=0, dress form at the origin, street towards -y)
CA=setcol('A');A=empty('A')
vel=mat('vel','#8c0b3c',.85,sheen=.35,bump=.05,scale=160);grid('cur',lambda u,v:(-1.9+3.8*u,.62+.045*math.sin(u*150+1.2*math.sin(u*21))+.02*math.sin(u*67),-.05+2.7*v),520,2,vel,A)
fm=mat('chk','#f1e4cf',.12,coat=.8);N_,L_n=nodes(fm);tc=N_.new('ShaderNodeTexCoord');ck=N_.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=1/.17;ck.inputs['Color1'].default_value=lin('#efe0ca');ck.inputs['Color2'].default_value=lin('#2a0c1c');L_n.new(tc.outputs['Object'],ck.inputs['Vector']);L_n.new(ck.outputs[0],B_(fm,'Base Color'))
quad('fl',3.8,1.5,fm,A,True).location=(0,.02,0)
bulbm=mat('bulbm','#ffbe6a',.4,emit=9);bulbm.cycles.emission_sampling='NONE';BLB=[]
for i,x in enumerate((-.86,-.52,-.20,.17,.50,.86,1.22)):
    for k in range(9):z=2.15-k*.235-(.11 if i%2 else 0);BLB.append(ball('bu',.0135,(x+.012*math.sin(k*2+i),.50,z),bulbm,A,12))
    tube('wi',[(x+.012*math.sin(k*2+i),.505,2.2-k*.235) for k in range(10)],.0015,blk,A)
plumw=mat('plumw','#3d0f2c',.25,coat=.8,bump=.03,scale=14)
for x in(-1.02,1.48):box('ps',(.20,.18,2.6),(x,-.66,1.05),plumw,A,.02)
box('tp',(2.9,.20,.40),(.23,-.66,2.32),plumw,A,.02);box('sl',(2.9,.26,.10),(.23,-.70,-.05),plumw,A,.02);box('lw',(2.7,.10,.7),(.23,-.64,-.45),plumw,A,.02)
for i in range(18):BLB.append(ball('bt',.022,(-.88+i*.13,-.60,2.05),bulbm,A,14))
# her: linen form, gold gown, straps
HER=empty('her',(0,0,0),A);loft(TT,linen,HER);stand(HER);G1=empty('g1',(0,0,0),HER);GW=gownmesh(G1)
for s in(-1,1):
    tube('st',[(s*.088,-.118,1.325),(s*.093,-.100,1.385),(s*.098,-.030,1.432),(s*.095,.045,1.415),(s*.085,.095,1.33)],.0055,SEQb,G1);lathe('ac',spl([(0,.010),(.030,.008),(.040,.0),(.036,-.008)]),wood,(s*.150,.0,1.372),HER,30).rotation_euler=(0,s*pi/2,0)
# party hat on the finial
def hat(parent,z,tilt,ca,cb):
    e=empty('hat',(0,0,z),parent);e.rotation_euler=(.10,tilt,0);m=mat('hat'+ca,ca,.35,coat=.5);lathe('h',[(.078,0),(.0,.21)],m,(0,0,0),e,40);m2=mat('hat'+cb,cb,.4)
    for k in range(4):tube('hs',[((.080*(1-u)+.001)*math.cos(u*5+k*pi/2),(.080*(1-u)+.001)*math.sin(u*5+k*pi/2),u*.205) for u in [j/16 for j in range(16)]],.005,m2,e)
    random.seed(5)
    for _ in range(40):d=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();tube('pm',[(0,0,.212),tuple(V((0,0,.212))+d*.026)],.0022,m2,e,res=3)
    return e
HAT=hat(HER,1.572,.22,'#12a59a','#ffe27a')
# hat boxes with the sign
HB=empty('hb',(-.345,-.17,0),A);ca_,cb_,cc_=mat('hb1','#f3b7c4',.5,coat=.3),mat('hb2','#1d7f86',.5,coat=.3),mat('hb3','#f7efe0',.5,coat=.3)
for r,z,h,m,l in((.175,0,.21,cb_,cc_),(.155,.222,.17,ca_,cb_),(.132,.405,.12,cc_,mat('hb4','#f2b632',.5,coat=.3))):
    lathe('hbx',[(0,z),(r,z),(r,z+h),(0,z+h)],m,(.0,.05,0),HB,64);lathe('hbl',spl([(r+.006,z+h-.045),(r+.007,z+h),(r-.004,z+h+.008),(0,z+h+.009)],3),l,(0,.05,0),HB,64)
SG=empty('sg',(.0,-.055,.540),HB);SG.rotation_euler=(-.16,0,.06);box('sb',(.365,.006,.292),(0,.006,.146),card,SG,.002);quadv('sq',.360,.288,'sign1.png',SG).location=(0,0,.002)
# little table with two glasses, streamers, confetti
TB=empty('tb',(.335,-.33,0),A);lathe('tt',spl([(0,.60),(.13,.60),(.138,.607),(.13,.616),(0,.616)],2),brass,(0,0,0),TB,48);lathe('tl',spl([(.10,.0),(.09,.012),(.012,.03),(.010,.3),(.012,.60)]),brass,(0,0,0),TB,24)
fgl=glassm('flg','#ffffff',1.3,.02);chm=glassm('champ','#ffce55',.5,.05)
def flute(x,y):
    e=empty('f',(x,y,.616),TB);lathe('g',spl([(0,.002),(.030,.002),(.031,.004),(.005,.010),(.0035,.02),(.0035,.075),(.012,.088),(.024,.125),(.027,.17),(.0235,.215)]),fgl,(0,0,0),e,32).visible_shadow=False;lathe('c',spl([(0,.086),(.011,.090),(.0225,.126),(.0255,.17),(0,.171)]),chm,(0,0,0),e,32).visible_shadow=False
    random.seed(3);[ball('b',.0012,(random.uniform(-.015,.015),random.uniform(-.015,.015),random.uniform(.10,.168)),mat('bub','#fff6da',.2,emit=1.5),e,6) for _ in range(26)];return e
FL1,FL2=flute(-.045,-.01),flute(.05,.02)
STR=empty('str',(0,0,0),A)
for k,(c_,x0,z0,x1,z1) in enumerate((('#12a59a',-.17,1.47,-.23,.72),('#ff5a7a',.15,1.45,.24,.80),('#fff0c8',-.05,1.56,-.12,.98))):
    tube('sr',[(x0+(x1-x0)*u+.022*math.cos(u*38),-.15+.022*math.sin(u*38)-.02*math.sin(u*3),z0+(z1-z0)*u) for u in [j/110 for j in range(111)]],.0050,mat('str%d'%k,c_,.5),STR,res=3)
random.seed(8);cf=[mat('cf%d'%i,c_,.4,metal=.3) for i,c_ in enumerate(('#ffd24a','#12a59a','#ff5a7a','#f7efe0'))]
for i in range(150):q=quad('cf',.014,.014,cf[i%4],STR,True);q.location=(random.uniform(-.8,1.3),random.uniform(-.55,.35),.003);q.rotation_euler=(random.uniform(-.3,.3),random.uniform(-.3,.3),random.uniform(0,3))
# him: the tuxedo
HIM=empty('him',(.60,.06,0),A);HIM.rotation_euler=(0,0,-.10);tux=mat('tux','#07080c',.72,sheen=.12,bump=.10,scale=500);sat=mat('satin','#08080c',.18,coat=.6);shirt=mat('shirt','#f7f5ef',.6,bump=.05,scale=300)
MT=smoothT([(.80,.205,.140),(.95,.194,.134),(1.08,.180,.126),(1.22,.200,.134),(1.36,.216,.124),(1.45,.196,.100),(1.505,.115,.078),(1.535,.072,.066),(1.56,.062,.060)]);loft(MT,tux,HIM,72);TN=smoothT([(1.535,.050,.050),(1.62,.050,.050)]);loft(TN,linen,HIM);stand(HIM,.85,1.62,.050)
def fr(x,z,off):   # point on the front of the jacket
    rx,ry=itp(MT,z);x=max(-rx*.98,min(rx*.98,x));return(x,-ry*math.sqrt(max(0,1-(x/rx)**2))-off,z)
def patch(n,x0,x1,z0,z1,off,m,nv=24,nu=8):return grid(n,lambda u,v:(lambda z:fr(x0(z)+(x1(z)-x0(z))*u,z,off))(z0+(z1-z0)*v),nu,nv,m,HIM)
vw=lambda z:.078*max(0,(z-1.03)/.45)**.9
patch('shirt',lambda z:-vw(z),lambda z:vw(z),1.03,1.50,.003,shirt)
for s in(-1,1):
    lw=lambda z,s=s:s*(vw(z)+.012+.062*math.sin(pi*min(1,max(0,(z-1.03)/.40))**.8)*(1 if z<1.36 else max(.35,1-(z-1.36)*5)));patch('lap',lambda z,s=s:s*(vw(z)-.001),lw,1.03,1.49,.007,sat);tube('le',[fr(lw(z),z,.007) for z in [1.03+.46*j/20 for j in range(21)]],.0018,sat,HIM)
    patch('col',lambda z,s=s:s*.010,lambda z,s=s:s*.062,1.495,1.545,.006,shirt,6);bw=[(s*.006,-.0),(s*.055,.028),(s*.060,-.0),(s*.055,-.028)];o=mesh('bw',[(x,-.098-(.010 if k==1 else 0),1.500+z) for k in(0,1) for x,z in bw],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5)],mat('bow','#8a0016',.3,sheen=.4,coat=.4),HIM,False);o.modifiers.new('b','BEVEL').width=.005
    lathe('ac',spl([(0,.010),(.030,.008),(.040,.0),(.036,-.008)]),wood,(s*.21,0,1.39),HIM,30).rotation_euler=(0,s*pi/2,0)
ball('bk',(.012,.010,.014),(0,-.108,1.500),mat('bow','#8a0016'),HIM,16)
for z in(1.10,1.18,1.26,1.34):ball('sb',.0050,fr(0,z,.004),mat('stud','#111111',.2,coat=1),HIM,12)
ball('jb',.009,fr(.004,1.015,.004),sat,HIM,12);mesh('ps',[fr(.105,1.300,.010),fr(.150,1.300,.010),fr(.146,1.345,.012),fr(.128,1.328,.012),fr(.112,1.350,.012)],[(0,1,2,3,4)],mat('psq','#f2b632',.4,sheen=.3),HIM,False)
def sleeve(pts):
    p0=pts[0];tube('sv',[(p0[0]*.62,p0[1],p0[2]+.045),(p0[0]*.98,p0[1],p0[2]+.012)]+pts[1:],.060,tux,HIM,rad=[.50,1.0,1.04,.94,.85,.80]);a,b=V(pts[-2]),V(pts[-1]);d=(b-a).normalized();tube('cf',[tuple(b-d*.02),tuple(b+d*.030)],.043,shirt,HIM)
ARM=empty('arm',(0,0,0),HIM)
_c=HIM;HIM_=HIM;HIM=ARM;sleeve([(-.195,.0,1.40),(-.250,-.055,1.28),(-.320,-.135,1.185),(-.400,-.178,1.140),(-.470,-.190,1.130)]);HIM=HIM_
glv=mat('glove','#fbf7ee',.6,bump=.05,scale=300);hd=ball('palm',(.050,.022,.040),(-.535,-.188,1.128),glv,ARM,28);hd.rotation_euler=(0,.10,.25)
for k in range(4):z=1.158-k*.021;tube('fg',[(-.560,-.182,z),(-.598,-.170,z-.004-.003*k),(-.632,-.140+.004*abs(k-1),z-.010-.005*k),(-.650,-.110,z-.016-.007*k)],.0125,glv,ARM,rad=[1.05,1,.92,.80])
tube('th',[(-.520,-.196,1.155),(-.545,-.190,1.190),(-.572,-.168,1.212)],.0135,glv,ARM,rad=[1.1,1,.85])
ARM2=empty('arm2',(0,0,0),HIM);HIM=ARM2;sleeve([(-.198,.0,1.40),(-.232,.0,1.25),(-.240,-.01,1.08),(-.232,-.03,.92),(-.225,-.045,.80)]);HIM=HIM_
sleeve([(.198,.0,1.40),(.232,.0,1.25),(.240,-.01,1.08),(.232,-.03,.92),(.225,-.045,.80)])
HAT2=hat(HIM,1.637,-.20,'#ff5a7a','#fff0c8')
GONE=hangsign('sign2.png',HER,1.16,-.135);TOM=hangsign('sign3.png',HIM,1.12,-.155,.32,.256,.06,-.03,1.53)
# WE'RE SHUT, on the inside of the glass
SH=empty('sh',(-.04,-.56,1.62),A);box('b',(.40,.005,.224),(0,.004,-.20),card,SH,.002);quadv('q',.396,.220,'shut.png',SH).location=(0,0,-.31);[tube('r',[(s*.15,0,-.09),(0,0,.05)],.0020,brass,SH) for s in(-1,1)];tube('r2',[(0,0,.05),(0,0,.4)],.002,brass,SH)
# bolts of cloth and giant spools
for i,(x,c_,r,h) in enumerate(((-.80,'#1d7f86',.050,1.15),(-.69,'#f2b632',.044,.95),(-.90,'#5a2a7a',.05,1.3),(1.10,'#f3b7c4',.05,1.2),(1.21,'#1d7f86',.047,1.0))):o=lathe('bo',spl([(0,h),(r*.4,h),(r,h-.004),(r*1.03,h*.5),(r,0)]),mat('bolt%d'%i,c_,.8,sheen=.5,bump=.1,scale=200),(x,.33,0),A,28);o.rotation_euler=(-.08,.03*(-1)**i,0)
# ================================================================== B the work table (x=20: gift box | x=21: strap | x=22: phone)
CB=setcol('B');Bo=empty('B',(20,0,0));quad('tb',4.6,1.6,mat('tbw','#2a8f8c',.40,bump=.04,scale=14,coat=.3),Bo,True).location=(1,.1,0)
bx=mat('gbox','#f7e9d6',.7);BX=empty('bx',(0,0,0),Bo)
for x,y,w_,d_ in((0,-.155,.46,.006),(0,.155,.46,.006),(-.227,0,.006,.31),(.227,0,.006,.31)):box('w',(w_,d_,.085),(x,y,.0425),bx,BX,.001)
tis=mat('tis','#fffaf4',.8);tis.use_backface_culling=False
def tissue(u,v,s,h):x,y=(u-.5)*.54,(v-.5)*.40;e_=max(abs(x)/.27,abs(y)/.20);return(x,y,.048+.075*sm((e_-.62)/.4)*(1+.5*math.sin(x*60+s)*math.sin(y*47+s))+.014*nz.noise(V((x*22,y*22,s))))
grid('t1',lambda u,v:tissue(u,v,1,0),90,60,tis,BX)
def fold(u,v):
    x,y=(u-.5)*.36,(v-.5)*.235;e_=max(abs(x)/.18,abs(y)/.1175);r=.030*nz.noise(V((x*9+3,y*13,.3)))+.012*math.sin((x*.8+y)*46+2.5*nz.noise(V((x*8,y*8,2))))+.004*nz.noise(V((x*50,y*50,1)));return(x+.012*nz.noise(V((y*20,x*5,5))),y+.012*nz.noise(V((x*20,y*5,7))),.050+(.030+r)*sm((1-e_)/.22)+.004)
grid('fd',fold,130,90,SEQb,BX,lambda u,v:(u*.40,v*.27));NT=empty('nt',(-.02,-.02,.128),BX);NT.rotation_euler=(.03,-.02,.13);box('nb',(.175,.161,.0012),(0,0,-.0008),mat('npap','#fffaf0',.8),NT,.0004);q=quad('nq',.174,.160,imgmat('ignote',os.path.abspath('gnote.png'),0,.85),NT,True)
LID=empty('ld',(.30,.20,0),BX);LID.rotation_euler=(0,0,.35);box('l',(.47,.32,.03),(.12,.10,.015),mat('gboxl','#c3122f',.45,coat=.3),LID,.003)
# strap being mended
ST=empty('st',(1.0,0,0),Bo);grid('mat',lambda u,v:((u-.5)*.60,(v-.5)*.44,.002),2,2,mat('cmat','#123f38',.7),ST)
for i in range(-14,15):tube('g',[(i*.02,-.21,.0024),(i*.02,.21,.0024)],.00025 if i%5 else .0006,mat('gridl','#d9c26a',.7),ST,res=2)
for i in range(-10,11):tube('g',[(-.29,i*.02,.0024),(.29,i*.02,.0024)],.00025 if i%5 else .0006,mat('gridl','#d9c26a'),ST,res=2)
grid('cl',lambda u,v:(lambda x,y:(x,y,.004+max(0,.030+.018*math.sin(x*52+3*nz.noise(V((x*9,y*9,1))))+.02*nz.noise(V((x*14,y*14,4))))*sm(min(u,1-u)*7)*sm(v*5)))(-.26+.34*u,.02+.26*v),130,90,SEQb,ST,lambda u,v:(u*.40,v*.32))
SP_=[(-.10,.055,.030),(-.075,-.02,.012),(-.02,-.062,.008),(.05,-.052,.008),(.085,-.005,.018),(.070,.055,.036)]
def ribbon(pts,w_,m,parent):
    P=[];n=len(pts)
    for i in range(n-1):
        a,b,c,d=[V(pts[max(0,min(n-1,i+k))]) for k in(-1,0,1,2)]
        for j in range(12):f=j/12;P.append(.5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3))
    def g(u,v):i=min(len(P)-2,int(v*(len(P)-1)));t_=(P[i+1]-P[i]).normalized();s=t_.cross(V((0,0,1))).normalized();return tuple(P[i]+s*(u-.5)*w_+V((0,0,.004*math.sin(pi*u))))
    return grid('rib',g,6,len(P)-1,m,parent,lambda u,v:(u*w_,v*.36))
ribbon(SP_,.016,SEQb,ST);tm=mat('thr','#c3122f',.6,bump=.5,scale=900);TK=empty('tk',(.105,-.115,.004),ST);TK.rotation_euler=(0,0,.14);box('tb',(.176,.109,.0010),(0,0,0),mat('tkp','#ffe9a8',.8),TK,.0003);quad('tq',.175,.1085,imgmat('itk',os.path.abspath('ticket.png'),0,.85),TK,True).location=(0,0,.0009)
ND=empty('nd',(-.02,-.066,.014),ST);ND.rotation_euler=(0,-.42,.55);tube('n',[(-.024,0,0),(.0,0,0),(.024,0,0)],.0009,chrome,ND,rad=[.15,.8,1]);tube('th',[(-.004,-.056,.020),(.02,-.085,.012),(-.03,-.125,.004),(-.105,-.115,.004),(-.135,-.075,.006),(-.150,-.070,.030)],.00055,tm,ST,res=4)
SPO=empty('sp',(-.165,-.070,0),ST);lathe('s1',spl([(0,0),(.017,0),(.018,.004),(.011,.008)],2)+[(.011,.040)]+spl([(.018,.044),(.017,.048),(0,.048)],2),mat('spw','#d9a868',.5,bump=.1,scale=30,kind='wood'),(0,0,0),SPO,36);lathe('s2',[(.011,.008)]+[(.0148+.0006*math.sin(k*1.9),.008+k*.0008) for k in range(41)]+[(.011,.040)],tm,(0,0,0),SPO,36)
random.seed(6)
for i in range(9):x,y=random.uniform(-.24,-.12),random.uniform(-.19,-.13);a=random.uniform(0,6);tube('pin',[(x,y,.004),(x+.028*math.cos(a),y+.028*math.sin(a),.004)],.0004,chrome,ST,res=3);ball('ph',.0024,(x,y,.0045),mat('ph%d'%(i%3),('#ff5a7a','#f7efe0','#12a59a')[i%3],.2,coat=1),ST,12)
# phone on plum velvet, loose sequins, coffee
PHB=empty('phb',(2,0,0),Bo);pv=mat('pv','#4a1238',.95,sheen=.9,bump=.05,scale=300);grid('vv',lambda u,v:((u-.5)*.95,(v-.5)*.95,.003+.0045*nz.noise(V((u*5,v*5,2)))*sm((abs(u-.5)+abs(v-.5)-.16)/.2)),70,70,pv,PHB);random.seed(11)
def disc(x,y,z,r,m,parent,c=None):o=lathe('sq',[(0,.0),(r*.8,.0),(r,.0007)],m,(x,y,z),parent,14);o.rotation_euler=(random.uniform(-.2,.2),random.uniform(-.2,.2),0);return o
gl_=mat('goldd','#ffb22e',.38,metal=1)
for i in range(110):
    x,y=random.uniform(-.30,.30),random.uniform(-.32,.32)
    if abs(x)<.045 and abs(y)<.088:continue
    disc(x,y,.0065,.0036,gl_,PHB)
SP2=empty('sp2',(.085,.085,.004),PHB);lathe('s1',spl([(0,0),(.017,0),(.018,.004),(.011,.008)],2)+[(.011,.040)]+spl([(.018,.044),(.017,.048),(0,.048)],2),mat('spw','#d9a868'),(0,0,0),SP2,36);lathe('s2',[(.011,.008)]+[(.0148+.0006*math.sin(k*1.9),.008+k*.0008) for k in range(41)]+[(.011,.040)],mat('thg','#e8a92e',.5,bump=.4,scale=900),(0,0,0),SP2,36)
MU=empty('mu',(-.105,.10,.004),PHB);lathe('m',[(0,0),(.034,0),(.039,.006),(.041,.088),(.0395,.090),(.037,.088),(.035,.010),(0,.010)],mat('mugc','#f0ead8',.25,coat=.8),(0,0,0),MU);tube('mh',[(-.039,0,.070),(-.064,0,.070),(-.066,0,.035),(-.038,0,.022)],.0055,mat('mugc','#f0ead8'),MU);lathe('mt',[(0,.074),(.0365,.074)],mat('coffee','#3a1c0c',.08,coat=1),(0,0,0),MU)
PC,SC=phone(['chat1','chat2','lock','gran'],PHB);PC.location=(0,0,.0055)
# ================================================================== C Gran's living room at midnight (x=40, floor z=0, wall y=1.5)
CC=setcol('C');C_=empty('C',(40,0,0));pm=imgmat('parq',os.path.abspath('parq.png'),0,.22);B_(pm,'Coat Weight').default_value=.5
def tiled(n,w_,h_,m,rep,flat):
    o=quad(n,w_,h_,m,C_,flat)
    for l,u in zip(o.data.uv_layers.active.data,((0,0),(1,0),(1,1),(0,1))):l.uv=(u[0]*w_/rep,u[1]*h_/rep)
    return o
tiled('fl',5.2,4.0,pm,1.3,True).location=(0,0,0);WL=1.5;wp=tiled('wl',5.2,3.4,imgmat('wallp',os.path.abspath('wallp.png'),0,.7),.85,False);wp.location=(0,WL,0)
crm=mat('cream','#efe4cf',.45,coat=.3);box('sk',(5.2,.03,.16),(0,WL-.015,.08),crm,C_,.006);box('dado',(5.2,.03,.03),(0,WL-.015,2.62),crm,C_,.006)
CK=empty('ck',(.0,WL-.03,2.15),C_);cg=empty('cg',(0,0,0),CK);cg.rotation_euler=(pi/2,0,0);lathe('cb',spl([(0,0),(.150,0),(.165,.012),(.160,.035),(.143,.040),(.140,.022)]),brass,(0,0,0),cg,64);lathe('cf',[(0,.020),(.142,.020)],mat('cface','#fbf3df',.5),(0,0,0),cg,64)
for i in range(12):a=i*pi/6;box('tk',(.010 if i%3 else .016,.026 if i%3 else .036,.002),(.115*math.sin(a),.115*math.cos(a),.022),blk,cg,0).rotation_euler=(0,0,-a)
HH_=empty('hh',(0,0,.026),cg);HM_=empty('hm',(0,0,.029),cg);box('h',(.012,.075,.002),(0,.034,0),blk,HH_,.001);box('m',(.008,.108,.002),(0,.050,0),blk,HM_,.001)
def clockset(h,m):HH_.rotation_euler=(0,0,-2*pi*((h%12)+m/60)/12);HM_.rotation_euler=(0,0,-2*pi*m/60)
# sideboard with a record player
SB=empty('sb',(1.02,1.20,0),C_);wal=mat('walnut','#6b3d20',.30,bump=.05,scale=5,kind='wood',c2='#54301a',coat=.5);box('c',(1.0,.42,.46),(0,0,.42),wal,SB,.012);[box('l',(.04,.04,.2),(x,y,.1),wal,SB,.004) for x in(-.44,.44) for y in(-.16,.16)];box('rp',(.42,.32,.09),(-.22,-.02,.70),mat('rpc','#c3122f',.3,coat=.7),SB,.02)
REC=lathe('rec',[(0,.0),(.128,.0),(.130,.002),(.128,.004),(0,.004)],mat('vinyl','#0c0c0e',.2,coat=.7),(-.26,-.02,.750),SB,64);LAB=lathe('lab',[(0,.0045),(.042,.0045)],mat('rlab','#ffb52e',.5),(-.26,-.02,.7505),SB,32)
LP=empty('lp',(.28,.02,.65),SB);lathe('b',spl([(.07,0),(.06,.02),(.02,.04),(.015,.20)]),brass,(0,0,0),LP);lathe('s',[(.085,.40),(.150,.20),(.149,.20),(.084,.40)],mat('lsh','#ffc67a',.9,emit=2.0),(0,0,0),LP);MC['lsh'].cycles.emission_sampling='NONE'
# the dancers' hems and shoes
EL=empty('el',(0,0,0),C_);GH=gownmesh(EL,SEQ,240,60);GR=empty('gr',(0,0,0),C_);pvel=mat('pvel','#7a1f5e',.8,sheen=1,bump=.05,scale=160)
def skirt2(a,z,tw,fl):   # soft velvet skirt with deep folds and a hem that lifts
    k=max(0,1-z/.84);aa=a+tw*k*k;w=math.sin(9*aa+1.2*math.sin(2*aa+.5));w2=math.sin(16*aa+1.7+tw);r=.118+.205*k**1.15*fl+k**.8*(.040*w+.014*w2);return(r*math.cos(a),r*.92*math.sin(a),.125+z+.018*k*k*w+.02*(fl-1)*k)
SK=grid('sk2',lambda u,v:skirt2(2*pi*u,v*.84,0,1),240,36,pvel,GR)
CDG=loft(smoothT([(.90,.150,.130),(.96,.158,.134),(1.06,.140,.118),(1.18,.158,.128),(1.30,.170,.120)]),mat('cardi','#1d7f86',.9,sheen=.5,bump=.6,scale=60,kind='knit'),GR,64)
for z_ in(.96,1.06,1.16):ball('cbt',(.010,.005,.010),(0,-.137 if z_<1 else -.121 if z_<1.1 else -.128,z_),mat('hb4','#f2b632'),GR,14)
def reskirt(tw,fl):SK.data.vertices.foreach_set('co',[c for j in range(37) for i in range(241) for c in skirt2(2*pi*i/240,j/36*.84,tw,fl)]);SK.data.update()
def shoe(m,parent,heel=.055):   # gold court shoe, toe towards -y
    e=empty('sho',(0,0,0),parent);P=[(-.125,.0,.030,.006),(-.10,.0,.040,.010),(-.05,.0,.042,.020),(.0,.012,.036,.030),(.05,.034,.030,.034),(.095,heel,.030,.040),(.118,heel,.018,.040)]
    def f(u,v):
        k=v*(len(P)-1);i=min(len(P)-2,int(k));q=k-i;p=[a+(b-a)*sm(q) if 0 else a+(b-a)*q for a,b in zip(P[i],P[i+1])];y,z0,w_,h_=p;a=2*pi*u;x=w_*math.cos(a);s=math.sin(a);op=(v>.26);return(x*(1 if s<.2 else 1-.10*s),y,z0+(h_*s if s>0 and not op else (h_*.95*min(1,s*1.6) if s>0 else .010*s))+.010)
    grid('up',f,40,40,m,e);grid('in',lambda u,v:(lambda y,w_,z:((u-.5)*2*w_*.90,y,z))(-.085+.20*v,.036-.010*v,.024+heel*sm((v-.25)/.65)),8,20,mat('insole','#e9c9a4',.7),e);lathe('hl',spl([(.013,heel+.004),(.010,.03),(.007,.0),(0,0)]),m,(0,.103,.0),e,20);return e
def slipper(parent,c1='#b01226',c2='#0f3226',c3='#f2d36a'):   # Gran's tartan slipper, toe towards -y
    e=empty('sl',(0,0,0),parent);red_=mat('tart'+c1,'#b3142a',.95,bump=.8,scale=300);N_,L_=nodes(red_);tc=N_.new('ShaderNodeTexCoord');sx=N_.new('ShaderNodeSeparateXYZ');L_.new(tc.outputs['Object'],sx.inputs[0]);cur=None
    for ax,sc in((0,46),(1,30)):
        mm=N_.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=sc;L_.new(sx.outputs[ax],mm.inputs[0]);fr_=N_.new('ShaderNodeMath');fr_.operation='FRACT';L_.new(mm.outputs[0],fr_.inputs[0]);gt=N_.new('ShaderNodeMath');gt.operation='LESS_THAN';gt.inputs[1].default_value=.36;L_.new(fr_.outputs[0],gt.inputs[0]);mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';L_.new(gt.outputs[0],mx.inputs['Factor']);mx.inputs[6].default_value=lin(c1) if cur is None else (0,0,0,1);mx.inputs[7].default_value=lin(c2) if cur is None else lin(c3)
        if cur is not None:L_.new(cur,mx.inputs[6])
        cur=mx.outputs[2]
    L_.new(cur,B_(red_,'Base Color'))
    ball('u',1,(0,-.045,.022),red_,e,36,lambda d:(d[0]*.049*(1-.12*max(0,d[1])),d[1]*.088,max(-.016,d[2]*.044)));sole=mat('slsole','#6b4a34',.8);P=[(.047*math.cos(a)*(1-.10*(math.sin(a)>0)),.0+.130*math.sin(a)-.002) for a in [k/40*2*pi for k in range(40)]];mesh('so',[(x,y,z) for z in(0,.014) for x,y in P],[tuple(range(40))[::-1],tuple(range(40,80))]+[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)],sole,e,False)
    fur=mat('fur','#f3e7d2',.98,sheen=.8,bump=1,scale=260);tube('fr',[(.040*math.cos(a),.050+.070*math.sin(a),.036+.012*(math.sin(a)<0)*abs(math.sin(a))) for a in [k/26*2*pi for k in range(26)]],.0125,fur,e,cyc=True);tube('bk',[(-.040,.06,.026),(-.030,.105,.028),(0,.122,.028),(.030,.105,.028),(.040,.06,.026)],.016,red_,e);return e
shg=mat('shog','#e3a93a',.22,metal=1,coat=.5);SE=[slipper(EL,'#14507a','#0c2038','#f0ead8'),slipper(EL,'#14507a','#0c2038','#f0ead8')];SGR=[slipper(GR),slipper(GR)]
MOR=empty('mor',(0,0,0),C_);NT2=empty('nt2',(0,0,0),MOR);box('nb',(.20,.0012,.176),(0,.001,.088),mat('npap','#fffaf0'),NT2,.0004);quad('nq',.199,.175,imgmat('ignote2',os.path.abspath('gnote2.png'),0,.85),NT2)
random.seed(21)
for i in range(130):disc(random.gauss(0,.35),random.gauss(-.05,.30),.0015,.0042,gl_,MOR)
# shadow dancers: outlines from tex-style limbs, rebuilt every frame, seen only by the lamp
exec(open('sil.py').read())
shm=mat('shcard','#000000',1);SHC=[]
def shadows(t):
    for o in SHC:bpy.data.objects.remove(o)
    SHC.clear()
    for q in dancers(t):
        me=bpy.data.meshes.new('sl');me.from_pydata([(x,0,z) for x,z in q],[],[tuple(range(len(q)))]);me.update();o=link(bpy.data.objects.new('sl',me),C_,shm);o.location=(-.02,1.10,0);o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False;SHC.append(o)
def noshadows():
    for o in SHC:bpy.data.objects.remove(o)
    SHC.clear()
# ------------------------------------------------------------------ light, camera
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o

col=CA;A1=area('a1',(-.55,-.50,1.98),(.05,0,.7),20,.35,'#ffd6a0');A2=area('a2',(.75,-.50,1.95),(.35,0,.9),14,.30,'#ffe2b8');A3=area('a3',(-.95,.25,1.2),(0,0,1.0),7,.5,'#ff5aa0');A4=area('a4',(1.3,.25,1.4),(.5,0,1.0),6,.5,'#7a8cff');A5=area('a5',(.2,-3.2,2.0),(.2,0,.8),0,2.0,'#dfeaff');A6=area('a6',(.2,-2.2,1.3),(.2,0,1.0),3,1.2,'#ffd9b8')
col=CB;B1=area('b1',(19.5,.45,.75),(20,0,0),7,.35,'#ffdcae');B2=area('b2',(20.5,-.45,.6),(20,0,.02),3,.5,'#ffffff');B3=area('b3',(20.6,.35,.3),(20,0,.05),2.5,.10,'#ffc27a')
col=CC
def spots(name,loc,c,e,scale,thr=.10,seed=0):   # mirror-ball light: a point light that only shines through a Voronoi pattern
    l=bpy.data.lights.new(name,'POINT');l.energy=e;l.shadow_soft_size=.004;l.color=lin(c)[:3];l.use_nodes=True;nt=l.node_tree;N=nt.nodes;L=nt.links;em=next(n for n in N if n.type=='EMISSION');tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');vo=N.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=scale;vo.inputs['Randomness'].default_value=.55;L.new(tc.outputs['Normal'],mp.inputs['Vector']);L.new(mp.outputs[0],vo.inputs['Vector']);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=thr;r.color_ramp.elements[0].color=(1,1,1,1);r.color_ramp.elements[1].position=thr+.05;r.color_ramp.elements[1].color=(0,0,0,1);L.new(vo.outputs['Distance'],r.inputs['Fac']);L.new(r.outputs[0],em.inputs['Strength'])
    o=bpy.data.objects.new(name,l);col.objects.link(o);o.location=loc;return o,mp
MB,MBm=spots('mb',(40.0,.15,1.05),'#ffd48a',160,11,.16)
C1=area('c1',(38.7,-1.2,1.7),(40,.6,.4),10,.6,'#ffc27a');C2=area('c2',(41.3,1.0,1.25),(40.4,.6,.6),4,.3,'#ffb060')
kl=bpy.data.lights.new('key','SPOT');kl.energy=0;kl.spot_size=1.5;kl.spot_blend=.6;kl.shadow_soft_size=.012;kl.color=lin('#ffc98a')[:3];KL=bpy.data.objects.new('key',kl);col.objects.link(KL);KL.location=(40.0,-1.9,.75);KL.rotation_euler=(V((40,1.5,1.0))-V(KL.location)).to_track_quat('-Z','Y').to_euler()
sl=bpy.data.lights.new('sun','SUN');sl.energy=0;sl.angle=.02;sl.color=lin('#ffdca8')[:3];SUN=bpy.data.objects.new('sun',sl);col.objects.link(SUN);SUN.rotation_euler=V((.75,.55,-.42)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#5a6a90');bg.inputs[1].default_value=.10
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
def world(c,k):bg.inputs[0].default_value=lin(c);bg.inputs[1].default_value=k
SETS=dict(A=CA,B=CB,C=CC)
def use(k):
    for q,c in SETS.items():
        if c.hide_render!=(q!=k):c.hide_render=q!=k
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
