import bpy,math,random,numpy as np
from mathutils import Vector as V, Matrix, Euler, Quaternion
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;col=S.collection
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
MC={}
def mat(name,colr,rough=.6,sss=0,sheen=0,bump=0,scale=60,kind='noise',emit=0,metal=0,coat=0,c2=None):
    if name in MC:return MC[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
    c=lin(colr);b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.12,.05,.03);b.inputs['Subsurface Scale'].default_value=.6
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4
    if coat:b.inputs['Coat Weight'].default_value=coat
    if emit:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=emit
    if bump or c2:
        tc=nt.nodes.new('ShaderNodeTexCoord')
        if kind=='knit':
            t=nt.nodes.new('ShaderNodeTexWave');t.bands_direction='DIAGONAL';t.inputs['Scale'].default_value=scale;t.inputs['Distortion'].default_value=2.5;t.inputs['Detail'].default_value=2
        elif kind=='wood':
            t=nt.nodes.new('ShaderNodeTexWave');t.inputs['Scale'].default_value=scale;t.inputs['Distortion'].default_value=6;t.inputs['Detail'].default_value=3
        else:
            t=nt.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=4
        nt.links.new(tc.outputs['Object'],t.inputs['Vector']);f=t.outputs['Factor'] if 'Factor' in t.outputs else t.outputs['Fac']
        if bump:
            bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.02;nt.links.new(f,bp.inputs['Height']);nt.links.new(bp.outputs['Normal'],b.inputs['Normal'])
        if c2:
            r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=c;r.color_ramp.elements[1].color=lin(c2);r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;nt.links.new(f,r.inputs['Fac']);nt.links.new(r.outputs['Color'],b.inputs['Base Color'])
    MC[name]=m;return m
def imgmat(name,path,emit=0,rough=.3):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(path)
    nt.links.new(t.outputs['Color'],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if emit:nt.links.new(t.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emit;b.inputs['Base Color'].default_value=(0,0,0,1)
    return m
def link(o,parent=None,m=None):
    col.objects.link(o)
    if parent:o.parent=parent
    if m:o.data.materials.append(m)
    return o
def empty(n,loc=(0,0,0),parent=None):
    o=bpy.data.objects.new(n,None);o.location=loc;return link(o,parent)
def mesh(n,v,f,m,parent=None,smooth=True,sub=0,bev=0):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);me.update()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=link(bpy.data.objects.new(n,me),parent,m)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=4
    if sub:
        q=o.modifiers.new('s','SUBSURF');q.levels=sub;q.render_levels=sub
    return o
def ball(n,r,loc,m,parent=None,seg=40,fn=None):
    rx,ry,rz=(r,r,r) if not hasattr(r,'__len__') else r;v=[];f=[];R=seg//2
    for i in range(R+1):
        th=math.pi*i/R
        for j in range(seg):
            ph=2*math.pi*j/seg;d=(math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th));p=(d[0]*rx,d[1]*ry,d[2]*rz)
            v.append(fn(d) if fn else p)
    for i in range(R):
        for j in range(seg):
            a=i*seg+j;b=i*seg+(j+1)%seg;f.append((a,a+seg,b+seg,b))
    o=mesh(n,v,f,m,parent);o.location=loc;return o
def box(n,s,loc,m,parent=None,bev=.03,rot=(0,0,0)):
    x,y,z=[q/2 for q in s];v=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)]
    o=mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,parent,bev>0,0,bev);o.location=loc;o.rotation_euler=rot;return o
def tube(n,pts,r,m,parent=None,rad=None,res=6,cyc=False):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.resolution_u=res;c.use_fill_caps=True
    s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=min(4,len(pts));s.use_cyclic_u=cyc
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=rad[i] if rad else 1
    return link(bpy.data.objects.new(n,c),parent,m)
def setpts(o,pts):
    for i,p in enumerate(pts):o.data.splines[0].points[i].co=(*p,1)
def strands(n,lst,r,m,parent):   # yarn / hair locks in one curve object
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.resolution_u=4;c.use_fill_caps=True
    for pts in lst:
        s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.use_endpoint_u=True;s.order_u=min(4,len(pts))
        for i,p in enumerate(pts):s.points[i].co=(*p,1);k=i/(len(pts)-1);s.points[i].radius=.55+.45*math.sin(math.pi*min(1,.25+k*.8))
    return link(bpy.data.objects.new(n,c),parent,m)
g=lambda x,s:math.exp(-x*x/(2*s*s))
class Pup:
    def __init__(P,nm,o):
        P.o=o;P.nm=nm;P.root=empty(nm,o['loc']);P.fr=o['male']
        P.sk=mat(nm+'skin',o['skin'],.5,sss=.35,bump=.12,scale=14);sh=mat(nm+'lid',o['lid'],.5,sss=.3)
        kn=mat(nm+'knit',o['knit'],.9,sheen=.6,bump=.9,scale=26,kind='knit',c2=o['knit2'])
        P.kn=kn;P.torso=ball('torso',(.56,.44,.78),(0,0,-1.15),kn,P.root,fn=lambda d:(d[0]*(.60-.10*max(0,d[2])),d[1]*.44-(.06*g(d[2]+.2,.4) if d[1]<0 else 0),d[2]*.78))
        shirt=mat(nm+'shirt',o['shirt'],.8,sheen=.3,bump=.2,scale=50)
        ball('collar',(.29,.25,.13),(0,-.03,-.44),shirt,P.root);ball('neck',(.17,.16,.2),(0,0,-.40),P.sk,P.root)
        if P.fr: # shirt v + tie/bow
            bw=mat('bow','#a32638',.7,sheen=.5,bump=.3)
            for s in(-1,1):ball('bw',(.12,.05,.075),(s*.1,-.3,-.50),bw,P.root).rotation_euler=(0,s*.25,0)
            ball('bk',.045,(0,-.33,-.50),bw,P.root)
        else:
            pr=mat('pearl','#fff3e6',.18,sss=.3,coat=.6)
            for i in range(13):
                a=math.pi*(1.08+i/12*.84);ball('p',.032,(.27*math.cos(a),-.04+.31*math.sin(a),-.50-.06*g((i-6)/6,.5)),pr,P.root,seg=14)
        for i in range(3):ball('btn',(.035,.018,.035),(.0,-.475+.012*i,-.78-.2*i),mat('btn'+nm,o['btn'],.3,coat=.5),P.root,seg=16)
        P.head=empty('head',(0,0,-.30),P.root);P.hd=empty('hd',(0,-.02,.46),P.head)
        ball('skull',1,(0,0,0),P.sk,P.hd,seg=72,fn=P.surf)
        for s in(-1,1):
            ball('ear',(.06,.10,.13),(s*.505,.04,.0),P.sk,P.hd).rotation_euler=(0,s*.15,s*-.3)
            ball('chk',(.10,.022,.07),V(P.surfv(s*.31,-.135))+V((0,.0175,0)),mat(nm+'chk',o['cheek'],.6,sss=.4),P.hd,seg=24).rotation_euler=(0,0,s*.62)
        ball('nose',o['nose'],V(P.surfv(0,-.05))+V((0,-.03,0)),mat(nm+'nose',o['nosec'],.45,sss=.45,bump=.08,scale=14),P.hd)
        W=mat('eyew','#fbf7f0',.12,coat=1);I=mat(nm+'iris',o['iris'],.25);K=mat('pupil','#0a0708',.08,coat=1);G=mat('glint','#ffffff',.3,emit=6)
        P.eyes=[]
        for s in(-1,1):
            c=V((s*.175,-.375,.085));e=empty('eye',c,P.hd);ball('w',.118,(0,0,0),W,e)
            q=empty('gz',(0,0,0),e);ball('i',(.066,.022,.066),(0,-.106,0),I,q,24);ball('pp',(.037,.014,.037),(0,-.121,0),K,q,20);ball('gl',.0125,(.024,-.131,.026),G,e,10).name='glint'
            lids=[]
            for up in(1,-1):
                v=[];f=[];N=28;M=10
                for a in range(M+1):
                    th=math.pi/2*a/M
                    for j in range(N):ph=2*math.pi*j/N;v.append((.127*math.sin(th)*math.cos(ph),.127*math.sin(th)*math.sin(ph),up*.127*math.cos(th)))
                for a in range(M):
                    for j in range(N):x=a*N+j;y=a*N+(j+1)%N;f.append((x,x+N,y+N,y))
                l=mesh('lid',v,f,sh,e);md=l.modifiers.new('so','SOLIDIFY');md.thickness=.012;md.offset=1;lids.append(l)
            P.eyes.append((s,q,lids))
        P.brow=[tube('brow',[(0,0,0)]*5,.03 if P.fr else .017,mat(nm+'brow',o['browc'],.9,sheen=.5,bump=.6,scale=40),P.hd,rad=[.55,1.1,1.1,.8,.35]) for _ in(0,1)]
        P.lip=tube('lip',[(0,0,0)]*16,.017,mat(nm+'lip',o['lipc'],.4,sss=.3),P.hd,cyc=True)
        n=24;P.mn=n
        def fan(nm2,m):return mesh(nm2,[(0,0,0)]*(n*4+1),[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+r*n+i,1+(r+1)*n+i,1+(r+1)*n+(i+1)%n,1+r*n+(i+1)%n) for r in range(3) for i in range(n)],m,P.hd)
        P.mth=fan('mouth',mat('mouthin','#3a0b12',.6));P.ton=fan('tongue',mat('tongue','#d4606a',.45,sss=.3));P.tee=fan('teeth',mat('teeth','#fffaf0',.2,coat=.5))
        fr=mat(nm+'frame',o['frame'],.2,coat=.8,metal=.0 if not P.fr else .6);P.gl=empty('gl',(0,0,0),P.hd)
        R=.168
        for s in(-1,1):
            pts=[(s*.187+R*math.cos(a)*(1.05 if P.fr else 1.12),-.535+.05*abs(math.cos(a)) *(1 if s*math.cos(a)>0 else 0),.075+R*(.92 if P.fr else .9)*math.sin(a)+(.03*max(0,s*math.cos(a)) if not P.fr else 0)) for a in[2*math.pi*i/14 for i in range(14)]]
            tube('rim',pts,.0125 if P.fr else .021,fr,P.gl,cyc=True,res=8);tube('arm',[(s*.37,-.49,.10),(s*.5,-.3,.09),(s*.53,.05,.08)],.012,fr,P.gl)
        tube('br',[(-.035,-.54,.09),(0,-.555,.105),(.035,-.54,.09)],.012,fr,P.gl)
        random.seed(o['seed']);P.hair()
        P.arms={}
        for s in(-1,1):
            h=empty('hand',(0,0,0),P.root);ball('palm',(.095,.065,.11),(0,0,0),P.sk,h)
            for k in range(4):tube('f',[(-.065+.043*k,-.01,.06),(-.07+.047*k,-.03,.15),(-.066+.044*k,-.075,.19 if k in(1,2) else .17)],.027,P.sk,h)
            tube('th',[(-s*.07,-.02,-.02),(-s*.13,-.06,.05),(-s*.12,-.10,.10)],.029,P.sk,h)
            cf=ball('cuff',(.105,.085,.05),(0,0,-.10),kn,h)
            a=tube('arm',[(0,0,0)]*5,.135,kn,P.root,rad=[1.15,1.05,.95,.8,.66]);P.arms[s]=(a,h)
        P.st=dict(gx=0,gz=0,lid=.05,low=.15,by=0,bt=0,smile=.2,open=0,wide=1,ry=0,rx=0,rz=0,squash=0);P.apply()
    def surf(P,d):
        x,y,z=d;f=P.fr
        rx=.50+(.035 if f else .045)*g(z+.35,.3);ry=.46;rz=.55 if z>0 else .53
        p=[x*rx,y*ry,z*rz]
        if y<0:
            k=g(abs(p[0])-.27,.13)*g(p[2]+.15,.12);p[1]-=.035*k     # cheeks
            p[1]-=.04*g(p[0],.16)*g(p[2]+.42,.09)                     # chin
            p[1]+=.03*g(abs(p[0])-.175,.10)*g(p[2]-.085,.09)          # sockets
        return tuple(p)
    def surfv(P,x,z,off=0):     # front surface point at x,z
        lo,hi=None,None;y=-math.sqrt(max(.02,1-(x/.52)**2-(z/.54)**2))
        for _ in range(12):
            n=V((x/.5,y,z/.54)).normalized();q=P.surf(tuple(n));sx=q[0]-x;sz=q[2]-z
            # correct by nudging target
            x2=n[0]-sx/.5;z2=n[2]-sz/.54;y=-math.sqrt(max(.01,1-min(.98,x2*x2+z2*z2)));n=V((x2,y,z2)).normalized();q=P.surf(tuple(n))
            if abs(q[0]-x)+abs(q[2]-z)<.004:break
        return V((x,q[1]-off,z))
    def hair(P):
        o=P.o;m=mat(P.nm+'hair',o['hair'],.75,sheen=.5,bump=.7,scale=30,c2=o['hair2']);L=[]
        on=lambda th,ph,k:(lambda q:tuple(c*k for c in q))(P.surf((math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th))))
        if P.fr:
            for s in(-1,1):
                for i in range(46):
                    ph=(math.pi/2-s*math.pi/2)+s*random.uniform(-.25,1.45);th=random.uniform(1.12,1.85);a=on(th,ph,1.0);k=random.uniform(1.10,1.2);b=on(th+.12,ph+s*.12,k);c=on(th+.32,ph+s*.2,k*.99);L.append([a,b,c])
            strands('hair',L,.045,m,P.hd)
            for i in range(5): pass
            T=[]
            for i in range(5):x=-.10+.05*i;T.append([on(.35,-1.57+x*2,1.0),on(.15,-1.57+x*2,1.09),on(.25,1.57-x*2,1.06)])
            pass
            M=[]
            for s in(-1,1):
                for i in range(20):
                    u=random.random();x=s*(.012+.02*u);z=-.155-random.random()*.045;a=P.surfv(x,z,.045);b=P.surfv(s*(.10+.05*u),z-.035-.03*u,.055);c=P.surfv(s*(.19+.075*u),z-.03+.02*u,.022);M.append([a,b,c])
            P.mus=strands('mus',M,.024,m,P.hd)
        else:
            for i in range(120):
                ph=random.uniform(-math.pi*1.02,math.pi*.02)if i<75 else random.uniform(0,math.pi)
                # rows swept back from the hairline to the bun
                fr=1 if i<75 else 0
                th0=(.80+.55*abs(math.cos(ph))**1.5) if fr else random.uniform(.9,1.75)
                a=on(th0,ph,1.02);b=on(th0*.72,ph,1.135+random.random()*.03);c=on(th0*.4,ph,1.12+random.random()*.03);d=(0,.10,.60);L.append([a,b,c,d])
            strands('hair',L,.042,m,P.hd)
            B=[]
            for i in range(26):
                a0=random.uniform(0,6.28);t=random.uniform(-1,1);r=.17*math.sqrt(1-t*t*.8);B.append([(r*math.cos(a0+k*.7),.10+r*math.sin(a0+k*.7),.70+t*.11+.02*k) for k in range(5)])
            strands('bun',B,.04,m,P.hd);ball('bunc',.17,(0,.10,.70),m,P.hd)
            for s in(-1,1):
                strands('curl',[[(s*.47,-.16,.18),(s*.53,-.17,.05),(s*.50,-.19,-.10),(s*.53,-.17,-.16)]],.026,m,P.hd);ball('ering',.036,(s*.53,-.0,-.17),mat('pearl','#fff3e6'),P.hd,16)
    def arm(P,s,hand,rot=(0,0,0),elbow=None):
        a,h=P.arms[s];sh=V((s*.47,.0,-.66));h.location=hand;h.rotation_euler=rot;w=V(hand)+Euler(rot).to_matrix()@V((0,0,-.12))
        e=V(elbow) if elbow else V((s*.72,-.12,-1.28));setpts(a,[sh,sh.lerp(e,.55)+V((s*.05,0,.03)),e,e.lerp(w,.55),w])
    def set(P,**k):P.st.update(k)
    def apply(P):
        t=P.st;P.head.rotation_euler=(t['rx'],t['ry'],t['rz']);P.hd.scale=(1+t['squash']*.5,1+t['squash']*.5,1-t['squash'])
        for i,(s,q,l) in enumerate(P.eyes):
            q.rotation_euler=(-t['gz'],0,t['gx']);cl=t['lid'];[setattr(ch,'hide_render',cl>.55) for ch in q.parent.children if ch.name.startswith('glint')];l[0].rotation_euler=(math.radians(-30+cl*78-0),s*t['bt']*-.25,0);l[1].rotation_euler=(math.radians(58-t['low']*48-cl*8),0,0)
            z=.255+t['by']*.085+(.02 if P.fr else 0);pts=[]
            for k in range(5):
                u=k/4;x=s*(.055+.27*u);zz=z+.035*math.sin(math.pi*min(1,u*1.1))+t['bt']*(.085*(1-u)-.03*u);v=P.surfv(x,min(.46,zz),.035);pts.append(v)
            setpts(P.brow[i],pts)
        o=max(0,t['open']);sm=t['smile'];w=(.135 if not P.fr else .115)*t['wide'];cz=-.265 if not P.fr else -.285
        up=.010+.02*o;dn=.012+.115*o
        def pt(a,k,off,cx=0,sq=1,dz=0):
            x=w*math.cos(a)*k;z=(up if math.sin(a)>0 else dn)*math.sin(a)*k*sq;return P.surfv(x,cz+z+dz+sm*(.42*(abs(x)/.135)**1.8*.12)-sm*.012,off)
        setpts(P.lip,[pt(2*math.pi*i/16,1,.004) for i in range(16)])
        def fill(ob,kx,off,sq=1,dz=0,clipz=None):
            vs=[pt(0,0,off,sq=sq,dz=dz)]+[pt(2*math.pi*i/P.mn,(r+1)/4*kx,off,sq=sq,dz=dz) for r in range(4) for i in range(P.mn)]
            ob.data.vertices.foreach_set('co',[c for v in vs for c in v]);ob.data.update()
        fill(P.mth,.98,.0035);vis=o>.12
        for ob in(P.ton,P.tee):ob.hide_render=not vis
        if vis:fill(P.ton,.62,.0075,.45,-dn*.52);fill(P.tee,.74,.0078,.16,-.004+up*.3)
