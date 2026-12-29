# SPACE + A KITCHEN + A CAFE (metres). Voyager 1, five planets, star sky, signal rings, a phone that drifts; red gingham table with daffodils or mandarins; marble cafe table with a drawn napkin.
# Planet maps: Moon/Earth NASA, Mars/Jupiter/Saturn Solar System Scope (CC BY 4.0) from the npm package astraeus; clouds from three-globe. Credit them in the caption.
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
def screenm(png,g=1.25):
    m=imgmat('m_'+png,os.path.abspath(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names,parent):
    e=empty('mob',(0,0,0),parent);box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk','#0c0d10',.15,coat=.8),e,.006);o=quad('gl',.071,.153,mat('scr','#050608',.06,coat=1),e,True);o.location=(0,0,.0084);R={None:o}
    for q in names:o=quad('ms',.071,.153,screenm('s_'+q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o

import bmesh
def tex(m_nt,path,nc=False):
    t=m_nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(path),check_existing=True)
    if nc:t.image.colorspace_settings.name='Non-Color'
    return t
def usphere(n,r,m,parent=None,seg=128):   # sphere with map UVs (equirectangular), pole = z
    R=seg//2;v=[];f=[];uv=[]
    for i in range(R+1):
        th=pi*i/R
        for j in range(seg+1):ph=2*pi*j/seg;v.append((r*math.sin(th)*math.cos(ph),r*math.sin(th)*math.sin(ph),r*math.cos(th)));uv.append((j/seg,1-i/R))
    for i in range(R):
        for j in range(seg):a=i*(seg+1)+j;f.append((a,a+seg+1,a+seg+2,a+1))
    o=mesh(n,v,f,m,parent);u=o.data.uv_layers.new()
    for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
    return o
def planetm(n,path,rough=.95,bump=0,gain=1.0,sat=1.0):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');t=tex(nt,path);h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=gain
    nt.links.new(t.outputs['Color'],h.inputs['Color']);nt.links.new(h.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.15
    if bump:bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05;nt.links.new(t.outputs['Color'],bp.inputs['Height']);nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def halo(n,r,c,parent,k=1.6,pw=3.2):   # atmosphere: a thin shell that glows at the limb on the sunny side
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new
    g=N('ShaderNodeNewGeometry');sun=N('ShaderNodeVectorMath');sun.operation='DOT_PRODUCT';sun.inputs[1].default_value=SUND;nt.links.new(g.outputs['Normal'],sun.inputs[0]);a=N('ShaderNodeMapRange');a.inputs[1].default_value=-.25;a.inputs[2].default_value=.7;nt.links.new(sun.outputs['Value'],a.inputs[0])
    w=N('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;p=N('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=pw;nt.links.new(w.outputs['Facing'],p.inputs[0])
    q=N('ShaderNodeMath');q.operation='MULTIPLY';nt.links.new(a.outputs[0],q.inputs[0]);nt.links.new(p.outputs[0],q.inputs[1]);z=N('ShaderNodeMath');z.operation='MULTIPLY';z.inputs[1].default_value=k;nt.links.new(q.outputs[0],z.inputs[0])
    e=N('ShaderNodeEmission');e.inputs[0].default_value=lin(c);nt.links.new(z.outputs[0],e.inputs[1]);t=N('ShaderNodeBsdfTransparent');ad=N('ShaderNodeAddShader');o=N('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],ad.inputs[0]);nt.links.new(t.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE'
    o=usphere(n,r,m,parent,96);o.visible_shadow=False;return o
SUND=V((-.62,-.52,.58)).normalized()   # direction TO the sun, everywhere in space
def alpham(n,path,rough=.8,bright=1,emit=0):
    m=imgmat(n,os.path.abspath(path),0,rough);nt=m.node_tree;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');t=next(q for q in nt.nodes if q.type=='TEX_IMAGE');nt.links.new(t.outputs['Alpha'],b.inputs['Alpha']);return m
# ================================================================== PLANETS, one collection each, all at the origin of their own collection
def P_(name,fn):
    c=setcol(name);e=empty(name);fn(e);return c,e
def moon(e):o=usphere('mo',5,planetm('mom','moon-lroc-2k.jpg',1,.55,1.15,.6),e,160)
def mars(e):usphere('ma',5,planetm('mam','mars-2k.jpg',1,.25,.95,.95),e);halo('mah',5.09,'#ffb48a',e,.55,3.5)
def jup(e):usphere('ju',5,planetm('jum','jupiter-2k.jpg',1,0,1.05,1.15),e)
def ringobj(e,r):
    me=bpy.data.meshes.new('rg');n=160;v=[];f=[];uv=[]
    for i in range(n+1):
        a=2*pi*i/n
        for k,q in enumerate((1.15,2.30)):v.append((q*r*math.cos(a),q*r*math.sin(a),0));uv.append((k*.998+.001,.5))
    for i in range(n):f.append((2*i,2*i+1,2*i+3,2*i+2))
    me.from_pydata(v,[],f);u=me.uv_layers.new()
    for l in me.loops:u.data[l.index].uv=uv[l.vertex_index]
    m=alpham('rgm','rings.png',.9);b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');b.inputs['Transmission Weight'].default_value=0
    return link(bpy.data.objects.new('rg',me),e,m)
def sat(e):usphere('sa',5,planetm('sam','saturn-2k.jpg',1,0,1.0,1.2),e);ringobj(e,5)
def earth(e):
    o=usphere('ea',5,planetm('eam','earth-bmng-july-4k.jpg',.55,0,1.25,1.1),e,160);b=B_(o.data.materials[0],'Specular IOR Level');b.default_value=.35
    m=bpy.data.materials.new('clm');m.use_nodes=True;nt=m.node_tree;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');t=tex(nt,'clouds.png');r=nt.nodes.new('ShaderNodeMapRange');r.inputs[1].default_value=.12;r.inputs[2].default_value=.75;nt.links.new(t.outputs['Color'],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Alpha']);b.inputs['Base Color'].default_value=(.95,.96,1,1);b.inputs['Roughness'].default_value=1
    q=usphere('cl',5.035,m,e,160);q.visible_shadow=False;halo('eah',5.16,'#5aa8ff',e,2.6,2.6)
MOc,MO=P_('MO',moon);MAc,MA=P_('MA',mars);JUc,JU=P_('JU',jup);SAc,SA=P_('SA',sat);EAc,EA=P_('EA',earth)
# ================================================================== VOYAGER (dish radius 1, dish opens to +z)
VOc=setcol('VO');VO=empty('VO')
dishw=mat('dishw','#e9e6dc',.55,coat=.15,bump=.02,scale=9);dishb=mat('dishb','#b9b4a6',.7,bump=.05,scale=30);foil=mat('foil','#d99a34',.30,metal=1,bump=.9,scale=16);blkt=mat('blkt','#16161a',.42,bump=.9,scale=13,coat=.25);alu=mat('alu','#a7a9ac',.38,metal=1);strut=mat('strut','#d8d4c8',.5);rtg=mat('rtgm','#2b2a2c',.55,metal=.4,bump=.1,scale=40)
z_=lambda r:.30*r*r
o=lathe('dish',[(r/30,z_(r/30)) for r in range(0,31)]+[(1.0,.312),(.985,.312)],dishw,(0,0,0),VO,96);o2=lathe('dishb',[(r/30,z_(r/30)-.018) for r in range(0,31)]+[(1.004,.296),(1.004,.312)],dishb,(0,0,0),VO,96)
for q in(.36,.70):lathe('ring',[(q,z_(q)+.001),(q+.006,z_(q)+.004),(q+.012,z_(q+.012)+.001)],mat('seam','#c9c4b4',.6),(0,0,0),VO,96)
for i in range(12):a=2*pi*i/12;tube('rib',[(r*math.cos(a),r*math.sin(a),z_(r)-.030) for r in(.22,.45,.7,.97)],.011,dishb,VO)
lathe('feed',[(0,.0),(.10,.02),(.095,.16),(.055,.24),(.052,.30),(0,.30)],foil,(0,0,0),VO,32);lathe('sub',[(0,.70),(.10,.715),(.155,.745),(.158,.765),(.10,.79),(0,.80)],dishw,(0,0,0),VO,48);lathe('feed2',[(0,.80),(.045,.80),(.03,.88),(0,.88)],dishb,(0,0,0),VO,24)
for i in range(3):a=2*pi*i/3+.4;[tube('st',[(.80*math.cos(a+q),.80*math.sin(a+q),z_(.8)),(.14*math.cos(a),.14*math.sin(a),.755)],.010,strut,VO) for q in(-.07,.07)]
# ten-sided bus with blankets, louvres and the golden record
BU=empty('bus',(0,0,-.30),VO);N10=[(.46*math.cos(2*pi*(i+.5)/10),.46*math.sin(2*pi*(i+.5)/10)) for i in range(10)]
def prism(n,s,z0,z1,m,bev=.008):
    v=[(x*s,y*s,z0) for x,y in N10]+[(x*s,y*s,z1) for x,y in N10];return mesh(n,v,[(i,(i+1)%10,10+(i+1)%10,10+i) for i in range(10)]+[tuple(range(10))[::-1],tuple(range(10,20))],m,BU,False,0,bev)
prism('b0',1.0,-.13,.13,blkt,.02);prism('b1',.93,-.15,-.12,foil);prism('b2',.95,.12,.15,alu)
for i in range(10):
    a=2*pi*(i+1)/10-0;e=empty('pn',(.437*math.cos(a),.437*math.sin(a),0),BU);e.rotation_euler=(0,0,a)
    if i%3==0:box('p',(.02,.22,.19),(.004,0,0),foil,e,.008)
    elif i%3==1:[box('l',(.012,.20,.014),(.008,0,-.075+k*.022),alu,e,.002).__setattr__('rotation_euler',(0,.5,0)) for k in range(8)]
    else:box('p',(.03,.17,.13),(.006,0,.0),blkt,e,.012)
for i in range(10):a=2*pi*(i+.5)/10;tube('tr',[(.45*math.cos(a),.45*math.sin(a),.14),(.50*math.cos(a+.31),.50*math.sin(a+.31),.30+z_(.5)-.03)],.009,alu,BU);tube('tr',[(.45*math.cos(a),.45*math.sin(a),.14),(.50*math.cos(a-.31),.50*math.sin(a-.31),.30+z_(.5)-.03)],.009,alu,BU)
ball('tank',.20,(0,0,-.17),mat('tank','#33343a',.35,metal=.6,coat=.3),BU,32);[ball('th',.02,(.40*math.cos(a),.40*math.sin(a),-.17),alu,BU,10) for a in(.4,1.9,3.5,5.1)]
REC=empty('rec',(0,-.445,.0),BU);REC.rotation_euler=(pi/2,0,0);gd=mat('gold','#f0b54a',.18,metal=1);lathe('rr',[(0,.0),(.150,0),(.156,.006),(.150,.018),(0,.018)],gd,(0,0,0),REC,64)
v=[(0,0,.0195)]+[(.149*math.cos(2*pi*j/64),.149*math.sin(2*pi*j/64),.0195) for j in range(64)];me=bpy.data.meshes.new('rc');me.from_pydata(v,[],[(0,1+j,1+(j+1)%64) for j in range(64)]);uv=me.uv_layers.new()
for l in me.loops:p=v[l.vertex_index];uv.data[l.index].uv=(.5+p[0]/.31,.5+p[1]/.31)
rm=imgmat('recm',os.path.abspath('record.png'),0,.24);B_(rm,'Metallic').default_value=1;link(bpy.data.objects.new('rc',me),REC,rm)
def truss(a,b,w,n,m,parent,r=.007):   # triangular lattice boom
    a,b=V(a),V(b);d=(b-a).normalized();u=d.orthogonal().normalized();v_=d.cross(u);c=[(u*math.cos(q)+v_*math.sin(q))*w for q in(0,2*pi/3,4*pi/3)];L=[]
    for k in c:L.append([tuple(a+k),tuple((a+b)/2+k),tuple(b+k)])
    for i in range(n):
        p0=a+(b-a)*i/n;p1=a+(b-a)*(i+1)/n
        for k in range(3):L.append([tuple(p0+c[k]),tuple((p0+c[k]+p1+c[(k+1)%3])/2),tuple(p1+c[(k+1)%3])]);L.append([tuple(p0+c[k]),tuple((p0+c[k]+p0+c[(k+1)%3])/2),tuple(p0+c[(k+1)%3])])
    cu=bpy.data.curves.new('ts','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=1
    for q in L:
        s=cu.splines.new('POLY');s.points.add(2)
        for i,p in enumerate(q):s.points[i].co=(*p,1)
    return link(bpy.data.objects.new('ts',cu),parent,m)
truss((.44,.02,-.30),(1.62,.10,-.36),.055,9,strut,VO);SCP=empty('scp',(1.72,.10,-.40),VO)   # science boom
box('i1',(.20,.17,.16),(0,0,0),blkt,SCP,.02);box('i2',(.12,.22,.10),(-.05,.05,.12),foil,SCP,.012);c1=lathe('cam',[(0,0),(.055,0),(.055,.26),(.045,.26),(.045,.2),(0,.2)],strut,(.04,-.06,-.06),SCP,28);c1.rotation_euler=(pi/2+.2,0,.3);c2=lathe('cam2',[(0,0),(.034,0),(.036,.30),(.028,.30),(0,.22)],blkt,(.12,-.05,-.03),SCP,24);c2.rotation_euler=(pi/2+.2,0,.3)
lathe('ir',[(0,0),(.07,0),(.10,.12),(.095,.12),(0,.03)],foil,(-.06,-.10,.05),SCP,28).rotation_euler=(pi/2,0,-.2);box('i3',(.11,.10,.12),(-.42,-.02,.10),foil,SCP,.012);box('i4',(.09,.11,.09),(-.72,-.02,.09),blkt,SCP,.012)
truss((-.44,.0,-.34),(-.80,-.02,-.40),.05,3,strut,VO)   # three nuclear batteries
for k in range(3):
    e=empty('rt',(-.86-.27*k,-.03-.01*k,-.41-.045*k),VO);e.rotation_euler=(0,-pi/2-.165,0);lathe('r',[(0,0),(.062,0),(.068,.01),(.068,.235),(.062,.245),(0,.245)],rtg,(0,0,0),e,24)
    for j in range(6):box('f',(.055,.006,.22),(.088*math.cos(j*pi/3),.088*math.sin(j*pi/3),.123),rtg,e,.001,(0,0,j*pi/3))
truss((-.20,.40,-.36),(-1.7,3.6,-.62),.045,34,mat('magb','#cfae66',.4,metal=.6),VO,.0045);box('mg',(.07,.07,.09),(-1.70,3.62,-.62),blkt,VO,.01)
for s in(-1,1):tube('ant',[(.18*s,-.30,-.46),(1.1*s,-1.2,-1.6),(2.3*s,-2.4,-3.1)],.0075,alu,VO)
LED=ball('led',.016,(.27,-.40,-.20),mat('ledm','#ff4a3a',.4,emit=0),VO,12)
# signal rings: rise from the dish
def sigm(i):
    m=bpy.data.materials.new(f'sig{i}');m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new;e=N('ShaderNodeEmission');e.inputs[0].default_value=lin('#ffd27a');t=N('ShaderNodeBsdfTransparent');a=N('ShaderNodeAddShader');o=N('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],a.inputs[0]);nt.links.new(t.outputs[0],a.inputs[1]);nt.links.new(a.outputs[0],o.inputs[0]);m.cycles.emission_sampling='NONE';return m,e.inputs[1]
SGc=setcol('SG');SG=empty('SG');RG=[]
for i in range(6):
    m,k=sigm(i);o=tube('sr',[(math.cos(a/32*2*pi),math.sin(a/32*2*pi),0) for a in range(32)],.012,m,SG,cyc=True,res=4);o.visible_shadow=False;RG.append((o,k))
def signal(kind,r,at,axis,R0=.9,spread=.10,L=6,v=4.0,gain=5,n=4,gap=.35):   # r = seconds since the first ring; 'out' leaves the dish, 'in' arrives
    SG.location=at;SG.rotation_euler=V(axis).to_track_quat('Z','Y').to_euler()
    for i,(o,k) in enumerate(RG):
        q=(r-i*gap)*v;ok=i<n and 0<q<L;o.hide_render=not ok
        if ok:d=q if kind=='out' else L-q;o.location=(0,0,.3+d);s=R0*(1+spread*d);o.scale=(s,s,s);f=1-q/L if kind=='out' else min(1,q/L*1.6)*min(1,(L-q)/.5);k.default_value=gain*max(0,f)
# ================================================================== the phone that drifts
PHc=setcol('PH');PH,SP=phone(['drift'],None)
def ph(at,rot,s=1,scr='drift'):PH.location=at;PH.rotation_euler=rot;PH.scale=(s,s,s);show(SP,scr)
# ================================================================== K my kitchen table, red gingham (x=100)
Kc=setcol('K');K_=empty('K',(100,0,0))
clo=imgmat('cloth',os.path.abspath('gingham.png'),0,.92);B_(clo,'Sheen Weight').default_value=.3
def clothgrid(n,w,d,N,parent,m,uvk):
    v=[];f=[];uv=[]
    for i in range(N+1):
        for j in range(N+1):x=(j/N-.5)*w;y=(i/N-.5)*d;v.append((x,y,.0016*nz.noise(V((x*5,y*5,1)))+.0010*nz.noise(V((x*16,y*16,3)))-.0012));uv.append((x*uvk,y*uvk))
    for i in range(N):
        for j in range(N):a=i*(N+1)+j;f.append((a,a+1,a+N+2,a+N+1))
    o=mesh(n,v,f,m,parent);u=o.data.uv_layers.new()
    for l in o.data.loops:u.data[l.index].uv=uv[l.vertex_index]
    return o
clothgrid('cloth',1.7,1.1,90,K_,clo,2.05)
wall=mat('kwall','#e8b58a',.95,bump=.03,scale=20);box('kw',(5,.05,3),(0,1.75,.8),wall,K_,0)
winm=mat('kwin','#fff1d2',.9,emit=2.4);MC['kwin'].cycles.emission_sampling='NONE';wp=mat('wpaint','#f6f1e6',.4,coat=.2);box('kwi',(.95,.02,1.25),(-.42,1.70,.95),winm,K_,0)
for x in(-.90,-.42,.06):box('m',(.05,.06,1.3),(x,1.67,.95),wp,K_,.004)
for z in(.32,.95,1.58):box('m',(1.05,.06,.054),(-.42,1.655,z),wp,K_,.004)
box('shelf',(.9,.2,.03),(.95,1.62,.78),mat('shw','#8a5530',.5,bump=.05,scale=6,kind='wood',c2='#6f4224'),K_,.004)
for i,(x,c_,h) in enumerate(((.65,'#2f6fb0',.16),(.82,'#f1c232',.12),(.99,'#e9e4d8',.2),(1.17,'#3f8f6a',.14))):lathe('jr',spl([(0,0),(.05,0),(.055,.02),(.055,h),(.045,h+.02),(0,h+.025)],3),mat('jr%d'%i,c_,.2,coat=.7),(x,1.60,.795),K_,24)
SPR=empty('spr',(0,0,0),K_)   # spring: daffodils in an enamel jug
jg=empty('jug',(.115,.200,0),SPR);ena=mat('ena','#f7f4ec',.15,coat=.9);bln=mat('blrim','#1f4fae',.2,coat=.8);lathe('j',spl([(0,0),(.044,0),(.052,.008),(.058,.05),(.050,.10),(.040,.135),(.046,.165),(.050,.170)]),ena,(0,0,0),jg,56);tube('jr',[(.050*math.cos(a/24*2*pi),.050*math.sin(a/24*2*pi),.170) for a in range(24)],.0030,bln,jg,cyc=True);tube('jh',[(.045,0,.155),(.095,0,.150),(.100,0,.085),(.054,0,.055)],.0065,bln,jg)
lathe('jw',[(0,.150),(.043,.150)],mat('wat','#3b5a4a',.1,coat=1),(0,0,0),jg)
pm=mat('dafp','#ffe03a',.55,sss=.2,sheen=.2);cm=mat('dafc','#ff9a12',.5,sss=.2);gm_=mat('dafs','#4f8a34',.5,coat=.2)
def daff(base,tip,face,s=1):
    b,t=V(base),V(tip);tube('ds',[tuple(b),tuple(b.lerp(t,.55)+V((0,0,.02))),tuple(t+V((0,0,.012))),tuple(t)],.0030,gm_,jg);e=empty('df',tip,jg);e.rotation_euler=V(face).to_track_quat('Z','Y').to_euler();e.scale=(s,s,s)
    for k in range(6):
        a=k*pi/3+(.12 if k%2 else 0);v=[];f=[]
        for i in range(8):
            u=i/7;w=.0155*math.sin(pi*min(1,u*.93+.06))**.75
            for j in(-1,-.5,0,.5,1):r=.006+.038*u;v.append((r*math.cos(a)-j*w*math.sin(a),r*math.sin(a)+j*w*math.cos(a),.003+(.006 if k%2 else 0)-.004*math.sin(u*3)+.004*abs(j)**2+.002*math.sin(u*9+k)))
        for i in range(7):
            for j in range(4):q=i*5+j;f.append((q,q+1,q+6,q+5))
        mesh('dp',v,f,pm,e)
    n=40;v=[];f=[]
    for i,(r,z) in enumerate(((.0065,.002),(.0085,.008),(.0100,.018),(.0125,.026),(.0165,.0305))):
        for j in range(n):a=2*pi*j/n;w=1+(.10*math.sin(a*10)*(i/4)**2);v.append((r*w*math.cos(a),r*w*math.sin(a),z+(.0015*math.sin(a*10+1) if i==4 else 0)))
    for i in range(4):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    mesh('dc',v,f,cm,e)
    lathe('dk',[(0,.0045),(.0082,.0045)],mat('dafi','#d9700a',.7),(0,0,0),e,20);[tube('sm',[(.002*math.cos(q),.002*math.sin(q),.004),(.0032*math.cos(q),.0032*math.sin(q),.021)],.0009,pm,e) for q in(0,1.3,2.5,3.8,5.0)]
random.seed(8)
for (x,y,z),fc in (((-.075,-.030,.262),(-.55,-1,.15)),((-.012,-.050,.305),(-.1,-1,.10)),((.060,-.030,.268),(.35,-1,.1)),((.020,.020,.350),(.2,-1,.35)),((-.060,.030,.335),(-.5,-1,.4)),((.095,.030,.325),(.7,-1,.3))):daff((x*.25,y*.2,.15),(x,y,z),fc,1.12)
for i in range(7):a=random.uniform(0,6.28);tube('dl',[(.02*math.cos(a),.02*math.sin(a),.15),(.035*math.cos(a),.035*math.sin(a),.24),(.08*math.cos(a),.05*math.sin(a),.30)],.0042,gm_,jg,rad=[1,1,.25])
def mug2(e,x,y,c,rz,liq):
    q=empty('mug',(x,y,0),e);q.rotation_euler=(0,0,rz);m=mat('mg'+c,c,.18,coat=.8);lathe('mb',[(0,0),(.036,0),(.039,.003),(.041,.03),(.0415,.088),(.0405,.090),(.0385,.088),(.037,.02),(0,.012)],m,(0,0,0),q);tube('mh',[(.039,0,.074),(.060,0,.078),(.070,0,.055),(.062,0,.028),(.040,0,.020)],.0052,m,q);lathe('mt',[(0,.076),(.0385,.076)],mat('liq'+liq,liq,.06,coat=1),(0,0,0),q);return q
mug2(SPR,-.135,.145,'#1f4fae',2.5,'#8a4312')
pl=empty('pl',(-.165,-.030,0),SPR);lathe('p',spl([(0,.004),(.050,.004),(.060,.007),(.092,.016),(.094,.019),(.060,.010),(0,.008)],3),ena,(0,0,0),pl,56);tube('pr',[(.0925*math.cos(a/28*2*pi),.0925*math.sin(a/28*2*pi),.0182) for a in range(28)],.0014,bln,pl,cyc=True)
def toast(e,at,rz,jam):   # a slice with a bite taken out
    pts=[(-.046,-.045),(.046,-.045),(.047,.020),(.050,.034),(.036,.048),(0,.050),(-.036,.048),(-.050,.034),(-.047,.020)];pts=[pts[0],pts[1],(.047,-.012),(.030,-.006),(.024,.010),(.034,.022),(.048,.030)]+pts[4:] if jam else pts;n=len(pts);v=[(x,y,0) for x,y in pts]+[(x,y,.011) for x,y in pts];o=mesh('ts',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],mat('toast','#c98a45',.9,bump=.8,scale=170,c2='#a8652a'),e,False,0,.003);o.location=at;o.rotation_euler=(0,0,rz)
    if jam:j=[(x*.80,y*.80,.0135+random.uniform(0,.002)) for x,y in pts];q=mesh('jm',j,[tuple(range(n))],mat('jam','#b5122b',.12,coat=1,bump=.6,scale=60),e,False);q.location=at;q.rotation_euler=(0,0,rz)
toast(pl,(.004,.004,.012),.3,True)
random.seed(3);crm=mat('crumb','#b97a3a',.9)
for _ in range(16):ball('cb',random.uniform(.0010,.0024),(-.075+random.gauss(0,.03),-.085+random.gauss(0,.022),.0012),crm,SPR,6)
WIN_=empty('wi',(0,0,0),K_)   # December: mandarins, a fir twig, a candle glass
om=mat('mand','#f2830f',.42,bump=.35,scale=240,coat=.35)
for x,y,r in((.135,.150,.030),(.078,.178,.029),(.112,.205,.030)):o=ball('mn',(r,r,r*.84),(x,y,r*.84),om,WIN_,28);ball('mt',(.004,.004,.002),(x+.003,y-.004,r*1.66),mat('mstem','#4f6b2a',.7),WIN_,8)
for k in range(5):a=k*1.25;v=[(.010*q*math.cos(a+w),.010*q*math.sin(a+w),.004+.010*(q/3.2)**2) for q,w in((0.6,0),(2.4,-.42),(3.3,0),(2.4,.42))];mesh('pe',v,[(0,1,2,3)],mat('peel','#f0901f',.6,bump=.3,scale=200),WIN_,False).location=(.150,.060,0)
fir=mat('fir','#2f6b3a',.6,coat=.2);random.seed(4);L=[]
def twig(p0,p1,n,l):
    p0,p1=V(p0),V(p1);d=(p1-p0).normalized();tube('tw',[tuple(p0),tuple((p0+p1)/2+V((0,0,.004))),tuple(p1)],.0022,mat('bark','#5a3b22',.9),WIN_)
    for i in range(n):
        p=p0.lerp(p1,(i+.5)/n);a=random.uniform(-1.3,1.3)+(pi if i%2 else 0);s=d.cross(V((0,0,1))).normalized();q=(s*math.cos(a)+V((0,0,1))*abs(math.sin(a))*.55+d*.8).normalized()*l*random.uniform(.8,1.1);L.append([tuple(p),tuple(p+q*.5),tuple(p+q)])
twig((-.245,.055,.006),(-.085,.215,.010),150,.021);twig((-.185,.115,.006),(-.205,.220,.010),70,.018);twig((-.150,.150,.006),(-.050,.155,.010),70,.018);strands('fn',L,.0008,fir,WIN_)
for x,y in((-.105,.125),(-.165,.180)):ball('bry',.0075,(x,y,.010),mat('berry','#d1132a',.15,coat=.9),WIN_,16)
mug2(WIN_,-.120,.055+.12,'#e9b63c',2.4,'#5a2c12') if 0 else None
cg=lathe('cg',[(.030,0),(.032,.055),(.0305,.055),(.0285,.004),(0,.004)],glassm('cgl','#fff0d8',.8),(.028,.255,0),WIN_);cg.visible_shadow=False;lathe('cw',[(0,.032),(.028,.032),(.028,.005)],mat('wax','#fff3da',.5,sss=.6,emit=.25),(.028,.255,0),WIN_);FLM=ball('fl',1,(.028,.255,.046),mat('flame','#ffb347',.5,emit=22),WIN_,14,lambda d:(.0042*d[0]*(1-.5*max(0,d[2])),.0042*d[1]*(1-.5*max(0,d[2])),.0105*d[2]))
MC['flame'].cycles.emission_sampling='NONE'
PK,SK=phone(['nina','drift','chat1','chat2','lock','n0','n1','n2'],K_)
SLc=setcol('SLK');K2=empty('K2',(100,0,0));random.seed(11)   # fairy lights out of focus, only at night
for i in range(16):ball('fy',.013,(-1.0+i*.135,1.58,1.45-.16*math.sin(i*.9)-.10*math.cos(i*.37)),mat('fy%d'%(i%2),('#ffb24a','#ff7a3a')[i%2],.5,emit=9),K2,10);MC['fy%d'%(i%2)].cycles.emission_sampling='NONE'
# ================================================================== F the cafe (x=140): marble table, two cups, one napkin
Fc=setcol('F');F_=empty('F',(140,0,0))
mar=mat('marble','#f4f1ec',.12,coat=.8,c2='#e4e1dc',scale=3.2);lathe('mt',[(0,0),(.330,0),(.338,-.006),(.338,-.020),(0,-.020)],mar,(0,0,0),F_,96);lathe('mr',[(.337,-.001),(.342,-.004),(.342,-.024),(.337,-.026)],brass,(0,0,0),F_,96);lathe('ml',[(.03,-.02),(.03,-.7)],blk,(0,0,0),F_,24)
flo=mat('cfl','#6b4128',.55);box('fl',(5,5,.05),(0,.8,-.72),flo,F_,0);box('cw',(5,.05,3),(0,2.0,.6),mat('cwall','#2f6a58',.9),F_,0)
box('cwin',(1.7,.02,1.7),(.25,1.95,.85),mat('cwin','#fff6e2',.9,emit=3.0),F_,0);MC['cwin'].cycles.emission_sampling='NONE'
for x in(-.60,.25,1.10):box('cm',(.06,.05,1.75),(x,1.92,.85),mat('cfr','#23362f',.5),F_,.004)
for q in(-1,1):   # two chairs
    e=empty('ch',(q*.36,.42,-.25),F_);e.rotation_euler=(0,0,-q*.55);wd=mat('chw','#a4632e',.35,coat=.5);tube('cb',[(-.17,0,-.1),(-.18,.03,.28),(-.10,.04,.40),(.10,.04,.40),(.18,.03,.28),(.17,0,-.1)],.014,wd,e,res=10);[tube('cs',[(x,0,-.1),(x*1.05,.03,.385)],.007,wd,e) for x in(-.07,0,.07)];lathe('cst',[(0,-.1),(.20,-.1),(.205,-.115),(0,-.12)],wd,(0,-.18,0),e)
cof=mat('must','#e8a01f',.2,coat=.8);cor=mat('coral','#e2553f',.2,coat=.8)
def cup(x,y,rz,c,art):
    e=empty('cup',(x,y,0),F_);e.rotation_euler=(0,0,rz);lathe('sa',spl([(0,.004),(.030,.004),(.040,.007),(.072,.015),(.0745,.018),(.040,.0105),(0,.0085)],3),c,(0,0,0),e,64);lathe('cu',spl([(0,.010),(.024,.010),(.028,.014),(.040,.036),(.0475,.062),(.0480,.066),(.0460,.066),(.0385,.038),(.026,.018),(0,.016)],4),c,(0,0,0),e,64);tube('ch',[(.044,0,.056),(.066,0,.060),(.070,0,.040),(.040,0,.030)],.0046,c,e)
    v=[(0,0,.0595)]+[(.0452*math.cos(2*pi*j/64),.0452*math.sin(2*pi*j/64),.0590) for j in range(64)];me=bpy.data.meshes.new('la');me.from_pydata(v,[],[(0,1+j,1+(j+1)%64) for j in range(64)]);uv=me.uv_layers.new()
    for l in me.loops:p=v[l.vertex_index];uv.data[l.index].uv=(.5+p[0]/.0904,.5+p[1]/.0904)
    link(bpy.data.objects.new('la',me),e,imgmat('la'+art,os.path.abspath(f'latte_{art}.png'),0,.35));tube('sp',[(.052,-.040,.021),(.030,-.066,.020),(.0,-.082,.021)],.0022,chrome,e);sp=ball('spb',(.010,.006,.003),(-.006,-.084,.022),chrome,e,14);sp.rotation_euler=(0,0,.2);return e
cup(-.085,.130,2.6,cor,'heart');cup(.095,.135,.35,cof,'planet')
nap=imgmat('nap',os.path.abspath('napkin.png'),0,.95);v=[];f=[];uv=[];n=26;W_=.190
for i in range(n+1):
    for j in range(n+1):x=j/n-.5;y=i/n-.5;c_=max(0,(x+y)-.72)*.10+max(0,(-x-y)-.80)*.10;v.append((x*W_,y*W_,.0012+c_+.0010*nz.noise(V((x*4,y*4,0)))+.0006*(abs(x)<.004)));uv.append((x+.5,y+.5))
for i in range(n):
    for j in range(n):a=i*(n+1)+j;f.append((a,a+1,a+n+2,a+n+1))
NAP=mesh('nap',v,f,nap,F_);u=NAP.data.uv_layers.new()
for l in NAP.data.loops:u.data[l.index].uv=uv[l.vertex_index]
NAP.location=(0,-.060,0);NAP.rotation_euler=(0,0,.07)
tube('pen',[(.118,-.150,.0045),(.135,-.020,.0045)],.0040,mat('pen','#1c3aa8',.22,coat=.8),F_);tube('pen2',[(.1165,-.162,.0045),(.118,-.150,.0045)],.0018,chrome,F_)
def star(x,y,r,rz):   # a gingerbread star
    pts=[((r if k%2==0 else r*.52)*math.cos(k*pi/5+rz),(r if k%2==0 else r*.52)*math.sin(k*pi/5+rz)) for k in range(10)];v=[(a,b,0) for a,b in pts]+[(a,b,.008) for a,b in pts];o=mesh('gs',v,[(i,(i+1)%10,10+(i+1)%10,10+i) for i in range(10)]+[tuple(range(10))[::-1],tuple(range(10,20))],mat('ging','#9a5a24',.85,bump=.3,scale=160,c2='#86491a'),F_,True,0,.0035);o.location=(x,y,.001);tube('ic',[(a*.80+x,b*.80+y,.0098) for a,b in pts],.0011,mat('ice','#fffaf0',.4),F_,cyc=True)
star(-.150,-.010,.036,.3);star(-.140,-.085,.034,.9)

# ------------------------------------------------------------------ light, camera
def sun(n,d,e,ang,c):
    l=bpy.data.lights.new(n,'SUN');l.energy=e;l.angle=ang;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.rotation_euler=(-V(d)).to_track_quat('-Z','Y').to_euler();return o
Lc=setcol('LS');SUN=sun('sun',SUND,5.2,.009,'#fff4e4');RIM=sun('rim',(.8,.55,-.15),.55,.2,'#4f86ff')
Sc=setcol('LF');PF=area('pf',(0,-1,0),(0,0,0),0,.5,'#cfe0ff')
col=Kc;K1=area('k1',(99.2,.95,.95),(100,0,0),16,.5,'#fff0d4');K3=area('k3',(100.8,-.7,.7),(100,0,0),2.6,.9,'#cfe0ff');K4=area('k4',(100.42,.10,.62),(100,-.02,0),0,.16,'#ffd3a0')
kpt=bpy.data.lights.new('cnd','POINT');kpt.shadow_soft_size=.01;kpt.color=lin('#ff9a3c')[:3];kpt.energy=0;kpo=link(bpy.data.objects.new('cnd',kpt),WIN_);kpo.location=(.028,.255,.062)
col=Fc;F1=area('f1',(140.75,.95,.85),(140,0,0),17,.32,'#ffe9c4');F2=area('f2',(139.2,-.7,.8),(140,0,0),3.0,.9,'#cfe2ff')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#5a6a90');bg.inputs[1].default_value=.10
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
def world(c,k):bg.inputs[0].default_value=lin(c);bg.inputs[1].default_value=k
ALL=dict(MO=MOc,MA=MAc,JU=JUc,SA=SAc,EA=EAc,VO=VOc,SG=SGc,PH=PHc,LS=Lc,LF=Sc,K=Kc,KN=SLc,F=Fc)
def use(*k):
    for q,c in ALL.items():
        h=q not in k
        if c.hide_render!=h:c.hide_render=h
wn=w.node_tree;env=wn.nodes.new('ShaderNodeTexEnvironment');env.image=bpy.data.images.load(os.path.abspath('sky.png'));emp=wn.nodes.new('ShaderNodeMapping');etc=wn.nodes.new('ShaderNodeTexCoord');wn.links.new(etc.outputs['Generated'],emp.inputs['Vector']);wn.links.new(emp.outputs['Vector'],env.inputs['Vector'])
lpn=wn.nodes.new('ShaderNodeLightPath');bg2=wn.nodes.new('ShaderNodeBackground');wmx=wn.nodes.new('ShaderNodeMixShader');wo=next(n for n in wn.nodes if n.type=='OUTPUT_WORLD');wn.links.new(lpn.outputs['Is Camera Ray'],wmx.inputs[0]);wn.links.new(bg.outputs[0],wmx.inputs[1]);wn.links.new(bg2.outputs[0],wmx.inputs[2]);wn.links.new(wmx.outputs[0],wo.inputs[0]);wn.links.new(env.outputs['Color'],bg2.inputs[0])
def sky(k,rot=(0,0,0),amb=.05):   # k = brightness of the stars; k 0 = a room
    bg2.inputs[1].default_value=k;emp.inputs['Rotation'].default_value=rot;world('#5a78b8',amb)
w.cycles.sampling_method='NONE'
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=10;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
