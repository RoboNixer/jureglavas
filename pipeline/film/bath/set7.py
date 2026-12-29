# THE DOG IN THE BATH (metres). A (x=0): emerald bathroom, roll-top bath, window with frosted fireworks | B (x=40): snowy park path, day -> dusk -> night, fireworks, bench | C (x=60): table top with the phone
# Reusable: Dog() real strands of fur, seen from behind, head / ears / tail move; fur(); wall of glazed tiles; roll-top bath; frosted window with fireworks behind it; Burst() rockets in the sky; lead + collar + name tag
exec(open('pup.py').read().split('class Pup')[0])
import os,sys,json,cv2
from mathutils import noise as nz
pi=math.pi
def I(p):return os.path.abspath(p)
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def nn(x,y,s,z=3.1):return nz.noise(V((x*s,y*s,z)))
def setcol(n):
    global col;c=bpy.data.collections.new(n);S.collection.children.link(c);col=c;return c
def lathe(n,prof,m,loc=(0,0,0),parent=None,N=40):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def grid(n,f,nu,nv,m,parent=None):
    v=[f(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];return mesh(n,v,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],m,parent)
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def emi(n,c,k):m=mat(n,c,.6,emit=k);m.cycles.emission_sampling='NONE';return m
def quad(n,w,h,m,parent,flat=False):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)] if flat else [(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
def vary(m,k=.18):   # every object its own shade
    nt=m.node_tree;oi=nt.nodes.new('ShaderNodeObjectInfo');hs=nt.nodes.new('ShaderNodeHueSaturation');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=1-k;mr.inputs[4].default_value=1+k;nt.links.new(oi.outputs['Random'],mr.inputs[0]);nt.links.new(mr.outputs[0],hs.inputs['Value']);hs.inputs['Color'].default_value=B_(m,'Base Color').default_value;nt.links.new(hs.outputs[0],B_(m,'Base Color'))
# ================================================================== FUR
def furmat(n,root,tip,rough=.55):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');h=nt.nodes.new('ShaderNodeHairInfo');r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(root);r.color_ramp.elements[1].color=lin(tip);r.color_ramp.elements[0].position=.0;r.color_ramp.elements[1].position=.95
    hs=nt.nodes.new('ShaderNodeHueSaturation');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.62;mr.inputs[4].default_value=1.30;nt.links.new(h.outputs['Intercept'],r.inputs[0]);nt.links.new(h.outputs['Random'],mr.inputs[0]);nt.links.new(mr.outputs[0],hs.inputs['Value']);nt.links.new(r.outputs[0],hs.inputs['Color']);nt.links.new(hs.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.35;b.inputs['Sheen Weight'].default_value=.25;return m
def fur(n,ell,count,L,flow,m,parent,seed=1,lift=.55,curl=.006,clump=.7,ncl=None,r=.00050,drop=.25,keep=None):
    # ell = [(centre, radii)]: hair grows on the outside of all of them together; flow(p) = which way it is combed
    R=np.random.default_rng(seed);C=np.array([e[0] for e in ell],'f8');Q=np.array([e[1] for e in ell],'f8');ar=(Q[:,0]*Q[:,1]+Q[:,1]*Q[:,2]+Q[:,0]*Q[:,2]);k=R.choice(len(ell),int(count*1.9),p=ar/ar.sum());d=R.normal(size=(len(k),3));d/=np.linalg.norm(d,axis=1)[:,None];P=C[k]+d*Q[k]
    f=np.stack([(np.linalg.norm((P-C[i])/Q[i],axis=1)-1)*Q[i].min() for i in range(len(ell))],1);ok=f.min(1)>-.004
    if keep is not None:ok&=keep(P)
    P=P[ok][:count];f=f[ok][:count];w=np.exp(-f/.012);w/=w.sum(1)[:,None];N=sum(w[:,i:i+1]*((P-C[i])/Q[i]**2)/np.linalg.norm((P-C[i])/Q[i]**2,axis=1)[:,None] for i in range(len(ell)));N/=np.linalg.norm(N,axis=1)[:,None]
    F=np.array([flow(p) for p in P]) if not isinstance(flow,tuple) else np.tile(np.array(flow,'f8'),(len(P),1));F-=N*(F*N).sum(1)[:,None];F/=np.linalg.norm(F,axis=1)[:,None]+1e-6
    n=len(P);ncl=ncl or n//22;G=P[R.choice(n,ncl,replace=False)];from scipy.spatial import cKDTree;gi=cKDTree(G).query(P)[1];T=7;ln=L*R.uniform(.65,1.15,n)*(R.uniform(.85,1.15,ncl)[gi]);ph=R.uniform(0,6.28,ncl)[gi]+R.normal(0,.35,n);fr=R.uniform(.8,1.5,ncl)[gi];side=np.cross(N,F)
    gN=np.zeros((ncl,3));gF=np.zeros((ncl,3));np.add.at(gN,gi,N);np.add.at(gF,gi,F);gN/=np.linalg.norm(gN,axis=1)[:,None]+1e-6;gF/=np.linalg.norm(gF,axis=1)[:,None]+1e-6
    X=np.zeros((n,T,3));X[:,0]=P-N*.002;D=N*lift+F*(1-lift)+R.normal(0,.10,(n,3))
    for i in range(1,T):
        u=i/(T-1);D=D+F*.18+np.array([0,0,-drop*u]);D/=np.linalg.norm(D,axis=1)[:,None];X[:,i]=X[:,i-1]+D*(ln/(T-1))[:,None]
    GD=gN*lift+gF*(1-lift);GD/=np.linalg.norm(GD,axis=1)[:,None]
    for i in range(1,T):
        u=i/(T-1);tgt=G[gi]+GD[gi]*(ln*u)[:,None]*.95+gF[gi]*(ln*u*u*.25)[:,None];tgt[:,2]-=drop*ln*u*u*.5;q=(clump*u**1.2)*R.uniform(.55,1,n);X[:,i]=X[:,i]*(1-q)[:,None]+tgt*q[:,None]
        a=ph+u*6.28*fr;X[:,i]+=(side*np.sin(a)[:,None]+N*np.cos(a)[:,None]*.6)*(curl*u)
    h=bpy.data.hair_curves.new(n if isinstance(n,str) else 'fur');h.add_curves([T]*len(P));h.attributes['position'].data.foreach_set('vector',X.reshape(-1).astype('f4'));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(r*np.array([1,1,.95,.85,.7,.5,.2]),len(P)).astype('f4'));h.update_tag();o=bpy.data.objects.new('fur',h);link(o,parent);h.materials.append(m);return o
class Dog:
    def __init__(s,parent,loc,wet=False,q=1.0):
        w=.72 if wet else 1;s.root=empty('dog',loc,parent);fm=furmat('fur'+str(wet),'#8a5a2c' if not wet else '#4a2a12','#f3cf96' if not wet else '#a87238',.55 if not wet else .28);sk=mat('dogs'+str(wet),'#a87c4c' if not wet else '#553216',.9);s.body=empty('db',(0,0,0),s.root);cu=.007 if not wet else .004;cl=.72 if not wet else .92
        B=[((0,0,.125),(.140*w**.3,.140,.135)),((-.100,.03,.080),(.068,.115,.080)),((.100,.03,.080),(.068,.115,.080)),((0,.045,.265),(.108*w**.3,.108,.175)),((0,.072,.405),(.070,.072,.085))]
        for c_,r_ in B:ball('b',r_,c_,sk,s.body,28)
        def fl(p):return (p[0]*.9,-.25-.5*max(0,.12-p[2])/.12,-1.0)
        fur('body',B,int(15000*q),.040*w,fl,fm,s.body,2,.42,cu,cl,drop=.45)
        s.head=empty('dh',(0,.085,.445),s.root);H=[((0,.012,.060),(.080,.086,.074)),((0,.105,.035),(.040,.062,.036)),((-.045,.055,.030),(.040,.045,.040)),((.045,.055,.030),(.040,.045,.040))]
        for c_,r_ in H:ball('h',r_,c_,sk,s.head,28)
        ball('nose',(.020,.015,.015),(0,.170,.048),mat('dn','#141013',.25,coat=.6),s.head,20)
        fur('head',H,int(9000*q),.034*w,lambda p:(p[0]*2.2,-.9 if p[2]>.05 else -.3,-.35 if p[2]>.09 else -1),fm,s.head,3,.58,cu,cl,drop=.30)
        s.ear={}
        for k in(-1,1):
            e=empty('ear',(k*.070,.004,.098),s.head);E=[((k*.016,0,-.048),(.013,.040,.058)),((k*.020,.002,-.088),(.012,.036,.034))]
            for c_,r_ in E:ball('e',r_,c_,sk,e,20)
            fur('ear',E,int(4200*q),.046*w,(k*.12,-.10,-1.0),fm,e,5+k,.26,cu*1.15,cl+.08,drop=.5);s.ear[k]=e
        s.tail=empty('dt',(0,-.120,.055),s.root);TL=[((0,-.03-.036*i,.004+.010*i+.0035*i*i),(.021-.0012*i,.030,.021-.0012*i)) for i in range(6)]
        for c_,r_ in TL:ball('t',r_,c_,sk,s.tail,16)
        fur('tail',TL,int(4200*q),.052*w,(0,-1.0,-.25),fm,s.tail,9,.38,cu,cl,drop=.55)
        # collar: red webbing, brass buckle ring at the back
        s.col=empty('dc',(0,.072,.402),s.root);s.col.rotation_euler=(.18,0,0);cm=mat('colr','#d8232f',.5,sheen=.3,bump=.3,scale=300);lathe('c',[(.093,-.011),(.097,-.011),(.097,.011),(.093,.011),(.093,-.011)],cm,(0,0,0),s.col,48);rg=tube('rg',[(.013*math.cos(a),-.100-.004,.013*math.sin(a)-.006) for a in np.linspace(0,2*pi,9)[:-1]],.0022,BRS(),s.col,cyc=True)
        s.hat=empty('hat',(0,-.004,.138),s.head);s.hat.rotation_euler=(-.16,.13,0);lathe('ht',[(.062,0),(.0005,.165)],hatmat(),(0,0,0),s.hat,40);ps=mat('pom','#ffd23c',.8,sheen=.5);R=np.random.default_rng(3)
        for i in range(60):d=V(R.normal(size=3)).normalized();tube('pm',[(0,0,.165),V((0,0,.165))+d*.024],.0028,ps,s.hat,res=1)
        lathe('hb',[(.0625,-.001),(.0645,.004),(.062,.010)],mat('hbn','#ffd23c',.4,metal=0),(0,0,0),s.hat,40)
        s.pose()
    def pose(s,turn=0,nod=0,tilt=0,ear=0,flick=0,wag=0,sink=0,breath=0,tuck=0):
        s.head.rotation_euler=(nod,tilt,turn);s.head.location=(0,.085,.445-sink*.10)
        for k,e in s.ear.items():e.rotation_euler=(-.10+.25*ear,k*(-.16-.55*ear)-k*flick*(1 if k>0 else 0),k*.12)
        s.tail.rotation_euler=(-.10+.5*tuck,0,wag);s.body.scale=(1+breath,1+breath,1+breath*.4)
def BRS():return mat('brass','#d9a441',.22,metal=1)
def hatmat():
    if 'hatm' in MC:return MC['hatm']
    m=mat('hatm','#e8364a',.45,coat=.2);nt=m.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');at=nt.nodes.new('ShaderNodeMath');at.operation='ARCTAN2';mu=nt.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=8/(2*pi)*1.0;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=22;fr=nt.nodes.new('ShaderNodeMath');fr.operation='FRACT';gt=nt.nodes.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.5;mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA'
    nt.links.new(tc.outputs['Object'],sp.inputs[0]);nt.links.new(sp.outputs[0],at.inputs[0]);nt.links.new(sp.outputs[1],at.inputs[1]);nt.links.new(at.outputs[0],mu.inputs[0]);nt.links.new(sp.outputs[2],ad.inputs[0]);nt.links.new(mu.outputs[0],ad.inputs[2]);nt.links.new(ad.outputs[0],fr.inputs[0]);nt.links.new(fr.outputs[0],gt.inputs[0]);nt.links.new(gt.outputs[0],mx.inputs[0]);mx.inputs[6].default_value=lin('#1d7fd6');mx.inputs[7].default_value=lin('#fff4dc');nt.links.new(mx.outputs[2],B_(m,'Base Color'));return m
# ================================================================== A the bathroom
CA=setcol('A');A_=empty('A',(0,0,0));random.seed(4)
em_=['#0b6a4c','#0f7a58','#0a5a44','#138a62'];tm=[mat('tl%d'%i,c,.12,bump=.18,scale=26,coat=.7) for i,c in enumerate(em_)]
def tiles(x0,x1,z0,z1,fn,s=.105,hole=None):   # hand-made glazed tiles: every tile sits a little differently, so each one catches the light in its own way
    vs=[[],[],[],[]];fs=[[],[],[],[]];g=.0035;q=s-g
    for i in range(int((x1-x0)/s)+1):
        for j in range(int((z1-z0)/s)+1):
            x=x0+i*s;z=z0+j*s
            if hole and x+q>hole[0] and x<hole[1] and z+q>hole[2] and z<hole[3]:continue
            k=random.randrange(4);a=random.gauss(0,.028);b=random.gauss(0,.028);d=random.uniform(0,.002);n=len(vs[k]);e=.006
            P=[(x,z,.006),(x+q,z,.006),(x+q,z+q,.006),(x,z+q,.006),(x+e,z+e,0),(x+q-e,z+e,0),(x+q-e,z+q-e,0),(x+e,z+q-e,0)]
            vs[k]+=[fn(px,pz,py+d+(a*(px-x-q/2)+b*(pz-z-q/2) if py==0 else 0)) for px,pz,py in P];fs[k]+=[(n+4,n+5,n+6,n+7),(n,n+1,n+5,n+4),(n+1,n+2,n+6,n+5),(n+2,n+3,n+7,n+6),(n+3,n,n+4,n+7)]
    for k in range(4):mesh('tl',vs[k],fs[k],tm[k],A_,False)
YW=1.30;XW=1.02;WN=(-.42,.42,1.06,2.08)
tiles(-XW,XW,0,2.75,lambda x,z,d:(x,YW+d,z),hole=(WN[0]-.03,WN[1]+.03,WN[2]-.03,WN[3]+.03));tiles(-3,YW,0,2.75,lambda y,z,d:(-XW-d,y,z));tiles(-3,YW,0,2.75,lambda y,z,d:(XW+d,y,z))
gr=mat('grout','#d8d2c0',.9)
for a,b in(((2.2,.02,1.03),(0,YW+.017,.515)),((2.2,.02,.8),(0,YW+.017,2.48)),((.60,.02,1.2),(-.75,YW+.017,1.55)),((.60,.02,1.2),(.75,YW+.017,1.55))):box('gw',a,b,gr,A_,0)
for k in(-1,1):box('gs',(.02,4.4,2.8),(k*(XW+.017),-.8,1.4),gr,A_,0)
box('ceil',(2.2,4.4,.05),(0,-.8,2.86),mat('ceil','#f3ead8',.9),A_,0)
fa=mat('fla','#f4ead4',.25,bump=.06,scale=14,coat=.35);fb=mat('flb','#d9835f',.25,bump=.06,scale=14,coat=.35)
for i in range(-6,6):
    for j in range(-15,7):box('f',(.197,.197,.02),(i*.2+.1,j*.2+.1,-.010),fa if (i+j)%2 else fb,A_,.0025)
box('fg',(2.2,4.6,.01),(0,-.8,-.012),gr,A_,0)
wh=mat('whp','#f8f3e8',.28,coat=.4)
for x in(WN[0]-.03,0,WN[1]+.03):box('wf',(.055 if x else .030,.07,1.10),(x,YW+.01,1.57),wh,A_,.005)
for z in(WN[2]-.03,1.74,WN[3]+.03):box('wf',(.95,.07,.055 if z!=1.74 else .030),(0,YW+.011,z),wh,A_,.005)
box('sil',(1.02,.13,.035),(0,YW-.03,WN[2]-.065),wh,A_,.008)
# frosted glass: what's behind it is a blurred picture that changes on every frame
WI=bpy.data.images.new('win',108,132,float_buffer=True);WM=imgmat('winm',I('mascot.png'),emit=1.0,rough=.35);[setattr(q,'image',WI) for q in WM.node_tree.nodes if q.type=='TEX_IMAGE']
for l in list(WM.node_tree.links):
    if l.to_socket.name=='Base Color':WM.node_tree.links.remove(l)
B_(WM,'Base Color').default_value=(0,0,0,1);WM.cycles.emission_sampling='NONE';wq=quad('wg',.84,1.02,WM,A_);wq.location=(0,YW+.03,1.57)
_r=np.random.default_rng(5);_dx=cv2.GaussianBlur(_r.normal(size=(132,108)).astype('f4'),(0,0),1.3)*3.2;_dy=cv2.GaussianBlur(_r.normal(size=(132,108)).astype('f4'),(0,0),1.3)*3.2;_X,_Y=np.meshgrid(np.arange(108,dtype='f4'),np.arange(132,dtype='f4'))
def hexc(h):return np.array(lin(h)[:3],'f4')
WL=area('wl',(0,YW-.06,1.57),(0,0,.9),0,.8,'#ffffff')
_wk=0
def window(bursts,k=1.0,amb=1.0):   # bursts: (u,v,colour,age,size)
    a=np.zeros((132,108,3),'f4');yy=np.arange(132)[:,None]/131;a[:]=(hexc('#10205c')*(1-yy)+hexc('#3b3f8e')*yy)[:,None,:]*.75*amb;tot=np.zeros(3)
    for u,v,c,age,sz in bursts:
        if age<0 or age>1.5:continue
        r=sz*(1-math.exp(-age*4.5))*58;fd=max(0,1-age/1.5)**1.2;cx,cy=u*108,v*132;q=np.zeros((132,108),'f4');rn=np.random.default_rng(int(u*997))
        for R_,n_,g_ in((1.0,22,1.0),(.70,17,.8),(.40,11,.7)):
            o_=rn.random()*6.28
            for i in range(n_):an=o_+6.283*i/n_+rn.normal()*.05;rr=r*R_*(1+rn.normal()*.05);px,py=cx+rr*math.cos(an),cy+rr*math.sin(an)+age*age*9;b_=np.zeros_like(q);cv2.circle(b_,(int(px*8),int(py*8)),int(8*(1.0+.9*age)),g_*(.75+.5*rn.random()),-1,cv2.LINE_AA,3);q+=b_;ix,iy=cx+rr*.60*math.cos(an),cy+rr*.60*math.sin(an)+age*age*6;cv2.line(b_,(int(ix*8),int(iy*8)),(int(px*8),int(py*8)),.75*g_,1,cv2.LINE_AA,3);q=np.maximum(q,b_*.8)
        q+=.45*np.exp(-(np.hypot(_X-cx,_Y-cy)/(r*.6+8))**2)*max(.12,1-age*2.2);a+=q[...,None]*hexc(c)*fd*2.6;tot+=hexc(c)*fd*sz
    a=cv2.GaussianBlur(a,(0,0),.85)*1.5;a=cv2.remap(a,_X+_dx,_Y+_dy,1,borderMode=2)*k;global WI,_wk
    old=WI;_wk+=1;WI=bpy.data.images.new('win%d'%_wk,108,132,float_buffer=True);WI.pixels.foreach_set(np.concatenate([a[::-1],np.ones((132,108,1),'f4')],2).reshape(-1));WI.update()
    for q in WM.node_tree.nodes:
        if q.type=='TEX_IMAGE':q.image=WI
    bpy.data.images.remove(old);m=max(tot.max(),1e-6);WL.data.energy=(1.0*amb+34*m)*k;c=(tot+hexc('#3b4fae')*.25*amb);WL.data.color=tuple(c/c.max())
# curtains for the good ending: thick linen, the bangs only just glow through
CUR=empty('cur',(0,0,0),A_);cum=mat('curt','#f0b07a',.95,sheen=.4,bump=.3,scale=160);cue=B_(cum,'Emission Color');cue.default_value=lin('#ff9a50')
for k in(-1,1):grid('cu',lambda u,v,k=k:(k*(.005+.60*u),YW-.150+.022*math.sin(u*40+k)*(1-.25*v)+.012*math.sin(u*17+2*k),.955+1.30*v),90,8,cum,CUR)
tube('rail',[(-.72,YW-.15,2.265),(.72,YW-.15,2.265)],.011,BRS(),CUR)
# two brass wall lamps with opal globes
LG=emi('opal','#ffd8a0',5.0);LMP=[]
for k in(-1,1):
    lathe('lb',[(0,0),(.045,0),(.045,.012),(.012,.02),(.010,.06)],BRS(),(k*.72,YW-.002,1.72),A_).rotation_euler=(pi/2,0,0);ball('gl',.072,(k*.72,YW-.12,1.72),LG,A_,32);l=bpy.data.lights.new('pl','POINT');l.energy=15;l.shadow_soft_size=.075;l.color=lin('#ffc684')[:3];o=bpy.data.objects.new('pl',l);col.objects.link(o);o.location=(k*.72,YW-.22,1.72);LMP.append(o)
# fairy lights round the window
fy=[emi('fy%d'%i,c,9) for i,c in enumerate(('#ffd070','#ff5a4a','#5ac8ff','#7dff8a'))];FY=empty('fy',(0,0,0),A_);fp=[(-.52+1.04*i/22,YW-.03-.005*(i%2),2.20-.055*abs(math.sin(i/22*pi*3))) for i in range(23)];tube('fw',fp,.0022,mat('wire','#1d3b2c',.6),FY)
for i,p in enumerate(fp):ball('fb',(.008,.008,.012),V(p)+V((0,-.004,-.014)),fy[i%4],FY,10)
# the bath: loft of super-ellipses, thick rolled rim, claw feet
enm=mat('enam','#fbf7ee',.10,coat=1.0);BL,BW=.84,.365;ZR=.60
def se(a,l,w,n=2.6):c,s=math.cos(a),math.sin(a);return w*math.copysign(abs(c)**(2/n),c),l*math.copysign(abs(s)**(2/n),s)
def shell(n,rows,m,N=96):
    v=[]
    for l,w,z,y0 in rows:
        for j in range(N):x,y=se(2*pi*j/N,l,w);v.append((x,y+y0,z+(.045*abs(y/BL)**3 if z>.5 else 0)))
    return mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(rows)-1) for j in range(N)],m,A_)
grn=mat('tubo','#f3a48c',.35,coat=.3)
shell('out',[(.50,.20,.135,0),(.60,.255,.15,0),(.69,.30,.21,0),(.75,.328,.32,0),(.79,.343,.45,0),(.815,.352,.575,0)],grn)
shell('in',[(.815,.352,.592,0),(.77,.325,.45,0),(.71,.29,.30,0),(.62,.25,.215,0),(.45,.17,.185,0),(.02,.01,.18,0)],enm)
rimr=.024
rm=[];M_=12;N=96
for j in range(N):
    x,y=se(2*pi*j/N,BL,BW);n_=V((x/BW**2,y/BL**2,0)).normalized();z0=ZR+.045*abs(y/BL)**3
    for i in range(M_):a=2*pi*i/M_;rm.append((x+n_.x*rimr*1.25*math.cos(a),y+n_.y*rimr*1.25*math.cos(a),z0+rimr*math.sin(a)))
mesh('rim',rm,[(j*M_+i,((j+1)%N)*M_+i,((j+1)%N)*M_+(i+1)%M_,j*M_+(i+1)%M_) for j in range(N) for i in range(M_)],enm,A_)
for x in(-1,1):
    for y in(-1,1):
        tube('ft',[(x*.22,y*.50,.17),(x*.29,y*.56,.13),(x*.30,y*.57,.07),(x*.31,y*.60,.03)],.024,BRS(),A_,rad=[1.3,1.1,.8,.9]);ball('fb',(.034,.034,.028),(x*.31,y*.60,.028),BRS(),A_,20)
# brass mixer at the far end
tube('tp',[(.0,YW-.16,.0),(.0,YW-.16,.60),(.0,YW-.17,.86),(.0,YW-.27,.90),(.0,YW-.36,.85)],.013,BRS(),A_);lathe('tpb',[(0,0),(.045,0),(.045,.01),(.018,.02)],BRS(),(0,YW-.16,0),A_)
for k in(-1,1):tube('tc',[(0,YW-.16,.76),(k*.085,YW-.16,.76)],.009,BRS(),A_);ball('tk',(.012,.026,.026),(k*.088,YW-.16,.76),wh,A_,20)
# blanket: heaped in the bath, hangs over the rim on one side
blm=mat('blan','#f0b93e',.95,sheen=.8,bump=.5,scale=210)
def bz(x,y):
    q=(abs(x)/.29)**2.6+(abs(y)/.70)**2.6;return .245+.20*max(0,q-.35)**1.2+.055*(.35-abs(nn(x,y*.7,5.5,2)))*1.6+.035*nn(x,y,3.2,1)+.030*(.3-abs(nn(x*.8,y,11,7)))+.004*nn(x,y,40,4)-.02
def bg_(u,v):
    a=2*pi*u;r=.02+.98*v;x,y=se(a,.70*r,.292*r);return (x,y,bz(x,y))
grid('bl',bg_,220,80,blm,A_)
BLH=empty('blh',(0,0,0),A_)   # the corner that hangs out over the near end
def hang(u,v):
    x=.005+.155*(u-.5)*2*(1-.10*v)+.012*math.sin(v*7+u*3);s=v;w_=.012*math.sin(u*19)*min(1,v*2)+.006*math.sin(u*37)
    if s<.30:k=s/.30;y=-.60-.215*k;z=.44+.205*k**.8
    elif s<.45:k=(s-.30)/.15;y=-.815-.075*k;z=.645+.020*math.sin(pi*k)
    else:k=(s-.45)/.55;y=-.892-.006*k-abs(w_);z=.645-.24*k
    return (x+w_*.3,y+w_*(s<.45)*.3,z+w_*.5)
grid('blg',hang,60,50,blm,BLH);fr_=mat('blan','');
for i in range(34):x=.005-.138+.276*i/33;tube('fg',[(x,-.900,.405),(x+.004*math.sin(i),-.903,.382),(x+.006*math.sin(i*2.1),-.900,.355)],.0032,blm,BLH,res=2)
# rubber duck
def duck(parent,loc,rz,k=1):
    e=empty('duck',loc,parent);e.rotation_euler=(0,0,rz);e.scale=(k,k,k);y=mat('dky','#ffc81a',.28,coat=.7,sss=.2);ball('b',1,(0,0,.034),y,e,32,lambda d:(d[0]*.036*(1-.15*d[1]),d[1]*.050,d[2]*.034+(.022*max(0,-d[1]-.35))));ball('h',(.026,.027,.026),(0,.024,.080),y,e,28);bk=mat('dkb','#ff6a1a',.35,coat=.4);ball('k',(.013,.016,.005),(0,.052,.078),bk,e,16);ball('k',(.011,.013,.004),(0,.050,.072),bk,e,16);d_=mat('dke','#111111',.15,coat=1)
    for s in(-1,1):ball('ey',.0042,(s*.0135,.0445,.088),d_,e,12);ball('wg',(.010,.026,.017),(s*.033,-.006,.040),y,e,20)
    return e
DUCK=duck(A_,(.268,-.660,.646),2.3)
# fluffy slipper
def slipper(parent,loc,rot,c='#f07a9a',tip='#ffc2d0'):
    e=empty('sl',loc,parent);e.rotation_euler=rot;so=mat('slso','#f6ead6',.8);N=22
    def outl(u):return .036+.012*math.sin(pi*min(1,u*1.2))
    v=[]
    for z in(0,.014):
        for i in range(40):a=2*pi*i/40;v.append((.040*math.cos(a)*(1+.10*math.sin(a)),.115*math.sin(a),z))
    mesh('so',v,[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)]+[tuple(range(40)),tuple(range(40,80))],so,e,False);ball('ft',(.034,.095,.004),(0,-.01,.0155),mat('slin','#ffe3e8',.9,sheen=.5),e,24);sk=mat('slk',c,.9)
    v=[];f=[];NU,NV=24,12   # toe cap = half a tunnel
    for j in range(NV+1):
        q=j/NV;y=.000+.112*q;w=.043*math.sqrt(max(.02,1-(q*.985)**3));h=.052*math.sqrt(max(.02,1-(q*.985)**2.4))
        for i in range(NU+1):a=pi*i/NU;v.append((w*math.cos(a),y,.010+h*math.sin(a)))
    for j in range(NV):
        for i in range(NU):f.append((j*(NU+1)+i,j*(NU+1)+i+1,(j+1)*(NU+1)+i+1,(j+1)*(NU+1)+i))
    o=mesh('cap',v,f,sk,e);md=o.modifiers.new('s','SOLIDIFY');md.thickness=.004
    fur('sf',[((0,.045,.012),(.043,.068,.052))],3600,.020,(0,-.4,-.6),furmat('slf'+c,c,tip,.8),e,4,.75,.004,.45,r=.00055,drop=.2,keep=lambda P:P[:,2]>.014);return e
SLI=slipper(A_,(-.255,-.685,.647),(.0,.0,.75))
WPR=empty('wpr',(0,0,0),A_);wpm=mat('wpm','#7a5a44',.04,coat=1);B_(wpm,'Alpha').default_value=.55
def paw(parent,x,y,rz,m,k=1,z=.0015,dz=.0):
    e=empty('pw',(x,y,z),parent);e.rotation_euler=(0,0,rz);e.scale=(k,k,1)
    for px,py,rx,ry in((0,-.010,.021,.017),(-.024,.012,.0085,.012),(-.009,.024,.0088,.0125),(.009,.024,.0088,.0125),(.024,.012,.0085,.012)):ball('p',(rx,ry,.0012 if not dz else dz),(px,py,0),m,e,16)
    return e
for i in range(13):
    y=-3.0+i*.165;k=(-1)**i;paw(WPR,.10+.065*k+.16*math.sin(i*.45),y,.12*math.sin(i*1.7)-.15*math.cos(i*.45),wpm,1.25)
random.seed(8)
for i in range(26):
    ball('dr',(random.uniform(.004,.012),)*2+(.0012,),(.10+random.gauss(0,.13)+.16*math.sin(i*.22),-3+random.random()*2.1,.0012),wpm,WPR,12)
# the good ending: my legs and my socks at the far end of the bath, the champagne on the rim
ME=empty('me',(0,0,0),A_);pj=mat('pj','#5d79c9',.9,sheen=.4,bump=.35,scale=90);sk=mat('sock','#d3122b',.9,sheen=.12,bump=.7,scale=70,kind='knit',c2='#a80d20');sk2=mat('sockw','#fff3dd',.95,sheen=.1,bump=.9,scale=95,kind='knit',c2='#efe0c4')
def lap(u,v):   # the blanket over my legs, the dog sits between them
    y=-.62+1.24*v;x=(u-.5)*.70;h=.40+.16*v+.05*math.sin(pi*v);g=max(math.exp(-(((x-k_*(.185+.02*v))/(.082-.012*v))**2)) for k_ in(-1,1));z=.285+(h+.075-.285)*g+.05*max(0,abs(x)-.26)/.09*(1-g);t_=sm((-.055-y)/.10);z=max(z,z*(1-t_)+t_*(.520-.16*sm((-.16-y)/.4)-.9*max(0,abs(x)-.08)**2*4+.018*nn(x,y,9,8)));return (x,y+.012*nn(x,y,9),z+.05*(.3-abs(nn(x,y*.6,8,2)))+.022*(.3-abs(nn(x*.7,y,15,5))))
grid('lap',lap,130,170,blm,ME)
for k in(-1,1):
    f=empty('ft',(k*.200,.735,.690),ME);f.rotation_euler=(-.10,k*.22,0);f.scale=(1.22,1.22,1.22);ball('hl',(.040,.046,.042),(0,.0,.0),sk2,f,28);tube('an',[(0,-.115,-.028),(0,-.055,-.012),(0,0,.0)],.040,sk,f,rad=[1.02,.98,1]);tube('cf',[(0,-.135,-.036),(0,-.100,-.024)],.044,sk2,f)
    tube('an2',[(0,-.24,-.075),(0,-.12,-.03)],.041,sk,f);ball('fo',1,(0,.004,.095),sk,f,40,lambda d:(d[0]*(.050+.008*d[2]),d[1]*(.040-.010*d[2])+.010*d[2],d[2]*.105));ball('to',(.0505,.030,.034),(0,.012,.172),sk2,f,28)
    [tube('sp',[((.0475+.008*(z/.1-.95))*math.cos(a),.001+.0385*math.sin(a),z) for a in np.linspace(0,2*pi,13)[:-1]],.0065,sk2,f,cyc=True) for z in(.045,.085)]
def flute(parent,loc):
    e=empty('fl',loc,parent);g=glassm();lathe('g',[(.028,0),(.028,.002),(.004,.006),(.0035,.075),(.010,.085),(.021,.115),(.024,.155),(.021,.200)],g,(0,0,0),e,40);w_=mat('wine','#f6c65a',.05,coat=.5,emit=.25);lathe('w',[(0,.088),(.009,.0875),(.0195,.115),(.0222,.150),(.0215,.170),(0,.170)],w_,(0,0,0),e,32)
    for i in range(16):ball('bu',.0011,(random.uniform(-.013,.013),random.uniform(-.013,.013),random.uniform(.10,.168)),emi('bub','#fff2c8',1.5),e,8)
    return e
def glassm():
    if 'gls' in MC:return MC['gls']
    m=bpy.data.materials.new('gls');m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];o=nt.nodes.new('ShaderNodeOutputMaterial');t=nt.nodes.new('ShaderNodeBsdfTransparent');g=nt.nodes.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.05;f=nt.nodes.new('ShaderNodeFresnel');f.inputs[0].default_value=1.6;mx=nt.nodes.new('ShaderNodeMixShader');nt.links.new(f.outputs[0],mx.inputs[0]);nt.links.new(t.outputs[0],mx.inputs[1]);nt.links.new(g.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs['Surface']);MC['gls']=m;return m
FLT=flute(ME,(.375,.30,.622))
AF=area('af',(-.5,-2.2,2.4),(0,.2,.7),44,1.3,'#ffe6c4');AK=area('ak',(.95,-.7,1.9),(0,-.2,.8),10,.4,'#ffd9a8')
DGA=Dog(A_,(0,-.30,.265));DGW=Dog(A_,(0,-.30,.265),True)
