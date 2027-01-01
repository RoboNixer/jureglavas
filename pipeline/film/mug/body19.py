# ================================================================== THE QUESTION AT THE BOTTOM OF THE MUG (metres) | A yellow car on the road (x=0) | B breakfast table (x=20, table top z=0, wall y=.62) | C wardrobe (x=40) | D fridge (x=60) | F sink (x=80) | P phone on the cloth (x=100) | E the cloth from straight above (x=120)
#HELP
#WOOD
#FURMAT
#KNIT
#KUV
#MITT
#TULIP
#LIGHT
from skimage.measure import marching_cubes
def ptl(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1,P2=ptl('p1'),ptl('p2')
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
def off():
    for p in(P1,P2):point(p)
    for f in(FL,F2,F3):fill(f,(0,0,1),(0,0,0),0,1,'#ffffff')
    day(0,'#ffffff',(0,0,0),230,40)
def sdfmesh(n,caps,k,m,parent,res=.0022,pad=.012,sc=None):   # smooth union of capsules (a,b,ra,rb) -> one rubbery mesh. Hands, paws, dough
    C=[(np.array(a,'f4'),np.array(b,'f4'),ra,rb) for a,b,ra,rb in caps];lo=np.min([np.minimum(a,b)-max(ra,rb) for a,b,ra,rb in C],0)-pad;hi=np.max([np.maximum(a,b)+max(ra,rb) for a,b,ra,rb in C],0)+pad
    ax=[np.arange(l,h,res,dtype='f4') for l,h in zip(lo,hi)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);s=0
    for a,b,ra,rb in C:
        d=b-a;u=np.clip(((X-a)@d)/max(1e-9,float(d@d)),0,1);s=s+np.exp(-(np.linalg.norm(X-a-u[...,None]*d,axis=-1)-(ra+(rb-ra)*u))/k)
    D_=-k*np.log(np.maximum(s,1e-30));v,f,_,_=marching_cubes(D_,0);return mesh(n,(v*res+lo).tolist(),[tuple(int(j) for j in q) for q in f],m,parent)
# ------------------------------------------------------------------ THE CUPS: one family, five sizes. Real absorption: what lies deeper under the tea is darker
RED=mat('redg','#e0182d',.16,coat=.9);BLU=mat('blug','#1b62d8',.16,coat=.9)
GEO={'mug':([(0,0),(.036,0),(.042,.003),(.0452,.012),(.0456,.05),(.0456,.094),(.0444,.0975)],[(0,.008),(.034,.008),(.0385,.0105),(.0405,.018),(.041,.05),(.0415,.094),(.0428,.0975)],.0385),
 'tea':([(0,0),(.022,0),(.0225,.004),(.021,.006),(.032,.011),(.041,.024),(.0472,.042),(.0506,.058),(.0502,.0600)],[(0,.008),(.022,.008),(.031,.013),(.0385,.025),(.0442,.042),(.0478,.0575),(.0490,.0598)],.0345),
 'esp':([(0,0),(.016,0),(.0165,.003),(.0155,.005),(.0225,.009),(.0268,.018),(.0298,.034),(.0316,.048),(.0313,.0500)],[(0,.007),(.0155,.007),(.0205,.011),(.0243,.019),(.0272,.034),(.0291,.0475),(.0300,.0498)],.0215),
 'egg':([(0,0),(.020,0),(.0210,.003),(.0125,.008),(.0075,.016),(.0085,.023),(.0165,.030),(.0215,.038),(.0247,.050),(.0254,.066),(.0250,.0675)],[(0,.0315),(.0100,.0318),(.0160,.0365),(.0198,.044),(.0224,.054),(.0231,.0655),(.0240,.0673)],.0170),
 'thm':([(0,0),(.0052,0),(.0068,.0012),(.0078,.004),(.0088,.012),(.0099,.0215),(.0106,.0222),(.0104,.0232)],[(0,.0026),(.0048,.0026),(.0064,.0040),(.0075,.012),(.0088,.0215),(.0094,.0230)],.0062)}
TINT={'tea':((.70,.43,.17),'#8a3a10'),'cof':((.10,.045,.015),'#3a1c0c')}
def val(nt,v=0):x=nt.nodes.new('ShaderNodeValue');x.outputs[0].default_value=v;return x
def dimple():
    m=mat('thim','#eef0f4',.30,metal=1);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=620;L.new(tc.outputs['Object'],v.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.9;b.inputs['Distance'].default_value=.0009;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[1].position=.45;L.new(v.outputs['Distance'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
class Cup:
    def __init__(s,kind,parent,loc=(0,0,0),rz=0,out=None,word='w_marry.png',drink='tea',tag=False,k=1.0):
        s.kind=kind;s.e=empty('cup',loc,parent);s.e.rotation_euler=(0,0,rz);s.e.scale=(k,)*3;O_,I_,rw=GEO[kind];out=out or (dimple() if kind=='thm' else RED);N_=72
        o_=spl(O_,5);i_=spl(I_,5);lathe('co',o_+[i_[-1]],out,(0,0,0),s.e,N_)
        m=bpy.data.materials.new('in');m.use_nodes=True;nt=m.node_tree;N,L=nodes(m);b=B_(m,'Base Color');B_(m,'Roughness').default_value=.16;B_(m,'Coat Weight').default_value=.6
        tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0])
        def M(op,a,b_=None,cl=False):
            x=N.new('ShaderNodeMath');x.operation=op;x.use_clamp=cl
            for i,q in enumerate((a,b_)):
                if q is None:continue
                if hasattr(q,'outputs'):L.new(q.outputs[0],x.inputs[i])
                elif isinstance(q,(int,float)):x.inputs[i].default_value=q
                else:L.new(q,x.inputs[i])
            return x
        s.L,s.sx,s.sy,s.k,s.rip,s.tm=[val(nt,v) for v in(0,0,0,1,0,0)]
        h=M('ADD',M('ADD',s.L,M('MULTIPLY',s.sx,sp.outputs[0])),M('MULTIPLY',s.sy,sp.outputs[1]));dp=M('MAXIMUM',M('SUBTRACT',h,sp.outputs[2]),0.0)
        ns=N.new('ShaderNodeTexNoise');ns.noise_dimensions='4D';ns.inputs['Scale'].default_value=55/max(.3,rw/.0385);ns.inputs['Detail'].default_value=1;L.new(tc.outputs['Object'],ns.inputs['Vector']);L.new(s.tm.outputs[0],ns.inputs['W']);nc=ns.outputs['Color'];sc_=N.new('ShaderNodeVectorMath');sc_.operation='SUBTRACT';sc_.inputs[1].default_value=(.5,.5,.5);L.new(nc,sc_.inputs[0]);sm_=N.new('ShaderNodeVectorMath');sm_.operation='SCALE';L.new(sc_.outputs[0],sm_.inputs[0]);L.new(M('MULTIPLY',s.rip,M('MULTIPLY',dp,1/.08,True)).outputs[0],sm_.inputs['Scale'])
        mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.5/rw,.5/rw,1);mp.inputs['Location'].default_value=(.5,.5,0);L.new(tc.outputs['Object'],mp.inputs['Vector']);ad=N.new('ShaderNodeVectorMath');L.new(mp.outputs[0],ad.inputs[0]);L.new(sm_.outputs[0],ad.inputs[1])
        ti=N.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(I(word),check_existing=True);ti.extension='CLIP';L.new(ad.outputs[0],ti.inputs['Vector'])
        mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('#fffaf0');L.new(ti.outputs[0],mx.inputs[7]);L.new(ti.outputs['Alpha'],mx.inputs[0])
        ga=N.new('ShaderNodeGamma');ga.inputs[0].default_value=(*TINT[drink][0],1);L.new(M('MAXIMUM',M('MULTIPLY',M('MULTIPLY',dp,s.k),100.0),.001).outputs[0],ga.inputs[1])
        mu=N.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L.new(mx.outputs[2],mu.inputs[6]);L.new(ga.outputs[0],mu.inputs[7]);L.new(mu.outputs[2],b)
        lathe('ci',i_,m,(0,0,0),s.e,N_);s.P=np.array(i_);s.zb=s.P[0,1];s.H=s.P[-1,1];s.rw=rw
        # the surface
        nr,na=26,72;s.nr,s.na=nr,na;q=(np.arange(nr+1)/nr)**.8;a=np.arange(na)*2*pi/na;s.R0=q[:,None]*np.ones(na);s.CA_=np.cos(a);s.SA_=np.sin(a);v=[(0,0,0)]*((nr+1)*na);f=[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(nr) for j in range(na)]
        ms=bpy.data.materials.new('srf');ms.use_nodes=True;nt=ms.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new;L=nt.links
        t=N('ShaderNodeBsdfTransparent');d=N('ShaderNodeBsdfDiffuse');d.inputs[0].default_value=lin(TINT[drink][1]);at=N('ShaderNodeAttribute');at.attribute_name='op';m1=N('ShaderNodeMixShader');L.new(at.outputs['Fac'],m1.inputs[0]);L.new(t.outputs[0],m1.inputs[1]);L.new(d.outputs[0],m1.inputs[2])
        g_=N('ShaderNodeBsdfGlossy');g_.inputs['Roughness'].default_value=.04;fr=N('ShaderNodeFresnel');fr.inputs[0].default_value=1.33;m2=N('ShaderNodeMixShader');mm=N('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=1.4;L.new(fr.outputs[0],mm.inputs[0]);L.new(mm.outputs[0],m2.inputs[0]);L.new(m1.outputs[0],m2.inputs[1]);L.new(g_.outputs[0],m2.inputs[2]);o=N('ShaderNodeOutputMaterial');L.new(m2.outputs[0],o.inputs[0])
        s.S=mesh('srf',v,f,ms,s.e);s.S.data.attributes.new('op','FLOAT','POINT');s.coi=s.P
        # handle, saucer, tea bag tag
        if kind=='mug':tube('ch',[(.0445,0,.078),(.066,0,.080),(.0755,0,.062),(.0735,0,.036),(.060,0,.020),(.0445,0,.020)],.0062,out,s.e)
        if kind=='tea':tube('ch',[(.047,0,.050),(.064,0,.053),(.070,0,.040),(.060,0,.027),(.041,0,.024)],.0040,out,s.e)
        if kind=='esp':tube('ch',[(.0295,0,.041),(.040,0,.043),(.0435,0,.033),(.037,0,.022),(.0265,0,.020)],.0028,out,s.e)
        s.tag=None
        if tag:s.mktag()
        s.set(0)
    def mktag(s,a=-.9,drop=None,size=.026):
        r=s.P[-1,0]+.003;h=s.H;d=drop if drop is not None else min(.045,h*.60);e=empty('tg',(0,0,0),s.e);e.rotation_euler=(0,0,a);tube('ts',[(r*.55,0,h*.80),(r*.9,0,h+.001),(r+.0008,0,h+.0022),(r+.0045,0,h-.004),(r+.0045,.0,h-d)],.00055,mat('thr','#ffffff',.9),e)
        q=quad('tq',size*.87,size,img('tagm','tag.png',.8),e);q.rotation_euler=(0,0,pi/2);q.location=(r+.0052,0,h-d-size*.97);s.tag=e
    def rin(s,z):return np.interp(z,s.P[:,1],s.P[:,0])
    def set(s,L=0,sx=0,sy=0,t=0,clear=0,rip=.0,wob=0):   # L = height of the tea (m), sx/sy = slope of its surface, clear 1 = X-ray
        on=L>s.zb*1.0+.0001;s.S.hide_render=not on
        for n_,v in((s.L,L),(s.sx,sx),(s.sy,sy),(s.k,1-.90*clear),(s.rip,rip),(s.tm,t)):n_.outputs[0].default_value=v
        if not on:s.L.outputs[0].default_value=-1;return
        r=s.R0*.05
        for _ in range(5):
            x,y=r*s.CA_,r*s.SA_;h=L+sx*x+sy*y;r=s.R0*s.rin(np.clip(h,s.zb,s.H))[-1][None]*1.0
        x,y=r*s.CA_,r*s.SA_;h=L+sx*x+sy*y+wob*.0012*(np.sin(x*160+t*9)+np.sin(y*190-t*11+x*60));dz=h-np.interp(np.hypot(x,y),s.P[:,0],s.P[:,1]);op=np.clip((1-np.exp(-np.maximum(0,dz)/.030))*.42*(1-.95*clear),0,1);h=np.where(dz<-.0002,np.interp(np.hypot(x,y),s.P[:,0],s.P[:,1])-.0006,h)
        me=s.S.data;me.vertices.foreach_set('co',np.stack([x,y,h],-1).reshape(-1).astype('f4'));me.attributes['op'].data.foreach_set('value',op.reshape(-1).astype('f4'));me.update()
    def at(s,loc,rot=None,k=None):
        s.e.location=loc
        if rot is not None:s.e.rotation_euler=rot
        if k is not None:s.e.scale=(k,)*3
    def show(s,v):
        h=s.S.hide_render;tree(s.e,v)
        if h:s.S.hide_render=True
def saucer(parent,loc,r,m=None):return lathe('sc',spl([(0,.003),(r*.45,.003),(r*.5,.006),(r*.85,.011),(r,.016),(r*1.0,.0175),(r*.84,.0135),(r*.5,.0085),(r*.4,.006),(0,.006)],4),m or RED,loc,parent,64)
GING=boxm('ging','ging.png','ging_h.png',.30,.30,.92,.35,.0008);TEALM=mat('tealp','#0fa39a',.45,coat=.2);CREAM=mat('cream','#fff3d6',.8)
ghost=lambda o:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
#SETA
#SETB
#SETCD
#SETF
#SETP
