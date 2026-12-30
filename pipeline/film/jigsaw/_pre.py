# DAD'S JIGSAW (metres). A orange dining table with a real 13 x 18 jigsaw, seen from above | B red duffel coat with pocket and phone (x=20) | C newspaper with the hoover's contents (x=40) | D gutted sofa (x=60) | E X-ray light box (x=80) | F doormat in three seasons (x=100) | G car seat (x=120)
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

import cv2,json
def nodes(m):return m.node_tree.nodes,m.node_tree.links
def grid(n,f,nu,nv,m,parent=None,uvf=None,cyc=True):   # surface f(u,v) -> point, u,v in 0..1
    U=[i/nu for i in range(nu+1)];vs=[f(u,j/nv) for j in range(nv+1) for u in U];fs=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);l=me.uv_layers.new();uvf=uvf or (lambda u,v:(u,v))
    for q in me.loops:i=q.vertex_index;l.data[q.index].uv=uvf(U[i%(nu+1)],(i//(nu+1))/nv)
    me.polygons.foreach_set('use_smooth',[True]*len(fs));return link(bpy.data.objects.new(n,me),parent,m)
def smoothT(T,k=6):
    out=[];n=len(T)
    for i in range(n-1):
        a,b,c,d=T[max(0,i-1)],T[i],T[i+1],T[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in range(len(b))))
    return out+[T[-1]]
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o

def img(name,png,rough=.7,alpha=False,sx=1,sy=1,sheen=0,obj=False):
    m=imgmat(name,os.path.abspath(png),0,rough);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE')
    if sx!=1 or sy!=1 or obj:
        tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(tc.outputs['UV'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector'])
    if alpha:L.new(t.outputs['Alpha'],B_(m,'Alpha'))
    if sheen:B_(m,'Sheen Weight').default_value=sheen
    return m
def welly(parent,c,k=1.0,c2='#f3e6c8'):   # toe towards -y, stands on z=0; turns round its toe
    p=empty('wp',(0,0,0),parent);p.scale=(k,k,k);e=empty('we',(0,.150,0),p);m=mat('we'+c,c,.18,coat=.8);so=mat('ws'+c2,c2,.6);T=np.array([(.0,.046,.110,-.052),(.03,.047,.112,-.052),(.065,.045,.095,-.035),(.095,.045,.066,-.008),(.13,.047,.053,.004),(.20,.052,.056,.004),(.27,.057,.060,.004),(.30,.058,.061,.004)]);TT=smoothT([tuple(q) for q in T],4)
    grid('b',lambda u,v:(lambda q:(q[1]*math.cos(2*pi*u),q[3]+q[2]*math.sin(2*pi*u)*(1 if math.sin(2*pi*u)<0 else .75),.014+q[0]))(TT[int(round(v*(len(TT)-1)))]),44,len(TT)-1,m,e)
    lathe('in',[(0,.27),(.054,.27)],mat('dk','#15100c',.9),(0,.004,.0),e,40);tube('rm',[(.058*math.cos(a),.004+(.061 if math.sin(a)<0 else .046)*math.sin(a),.314) for a in [k_*2*pi/24 for k_ in range(24)]],.0045,m,e,cyc=True)
    grid('so',lambda u,v:(.050*math.cos(2*pi*u),-.052+(.118 if math.sin(2*pi*u)<0 else .090)*math.sin(2*pi*u),.018*v),44,2,so,e);mesh('sb',[(.049*math.cos(a),-.052+(.117 if math.sin(a)<0 else .089)*math.sin(a),.018) for a in [k_*2*pi/40 for k_ in range(40)]],[tuple(range(40))],so,e,False);return p
def cush(n,w,d,h,loc,rot=(0,0,0),r=.05,m=None,p=None,puff=.02):
    def f(u,v):
        a=2*pi*u;b=pi*(v-.5);n1,n2=.28,.22;s=lambda x,k:math.copysign(abs(x)**k,x);x,y,z=s(math.cos(b),n1)*s(math.cos(a),n2)*w/2,s(math.cos(b),n1)*s(math.sin(a),n2)*d/2,s(math.sin(b),n1)*h/2;return(x*(1+puff*math.cos(z*6)),y,z+puff*(1-(2*x/w)**2)*(1-(2*y/d)**2)*(1 if z>0 else 0))
    o=grid(n,f,72,36,m,p);o.location=loc;o.rotation_euler=rot;return o
