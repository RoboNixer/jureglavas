exec(open("keys.py").read())
def vlog(n):return bpy.data.objects[n]
# ---------- materials that know how far away they are (air between us and the mountains)
HZ=[]
def haze(m,D,mx=.9):
    N,L=nodes(m);out=next(q for q in N if q.type=='OUTPUT_MATERIAL');src=out.inputs[0].links[0].from_socket;c=N.new('ShaderNodeCameraData');a=N.new('ShaderNodeMath');a.operation='MULTIPLY';a.inputs[1].default_value=-1/D;L.new(c.outputs['View Distance'],a.inputs[0]);e=N.new('ShaderNodeMath');e.operation='EXPONENT';L.new(a.outputs[0],e.inputs[0]);o=N.new('ShaderNodeMath');o.operation='SUBTRACT';o.inputs[0].default_value=1;L.new(e.outputs[0],o.inputs[1]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=mx;L.new(o.outputs[0],k.inputs[0])
    em=N.new('ShaderNodeEmission');mix=N.new('ShaderNodeMixShader');L.new(k.outputs[0],mix.inputs[0]);L.new(src,mix.inputs[1]);L.new(em.outputs[0],mix.inputs[2]);L.new(mix.outputs[0],out.inputs[0]);HZ.append(em);m.cycles.emission_sampling='NONE';return m
CN=setcol('N');N_=empty('N_')
# ---------- sky
SKY={}
for k,e in(('sun',1.15),('rain',.95)):q=quad('sky',2300,1180,screenm('sky_%s.png'%k,e),N_);q.location=(0,1500,-40);SKY[k]=q;q.data.materials[0].cycles.emission_sampling='NONE';[setattr(q,a_,False) for a_ in('visible_diffuse','visible_shadow')]
# ---------- mountains: ridged noise, rock where it's steep, snow where it's flat and high
def ridged(x,y,o=7,s=0):
    v=0;a=1;f=1;w=1
    for k in range(o):n_=1-abs(nz.noise(V((x*f,y*f,s+k*3.1)))*1.9);n_=max(0,n_)**2*w;v+=n_*a;w=min(1,n_*1.7);a*=.5;f*=2.03
    return v
NX,NY=420,190;_X=np.linspace(-640,640,NX);_Y=np.linspace(330,1250,NY);_H=np.zeros((NY,NX))
for j,y in enumerate(_Y):
    for i,x in enumerate(_X):
        v=(y-330)/920;r=ridged(x/300+3.3,y/330,8,1.7);pk=1.25*math.exp(-((x+175)/120)**2-((y-880)/230)**2)+.86*math.exp(-((x-235)/165)**2-((y-1000)/240)**2)+.62*math.exp(-((x-20)/150)**2-((y-1130)/160)**2)+.26;_H[j,i]=(r*.52+.24)*pk*235*sm(v*1.6)-6
vs=[(float(x),float(y),float(_H[j,i])) for j,y in enumerate(_Y) for i,x in enumerate(_X)];fs=[(j*NX+i,j*NX+i+1,(j+1)*NX+i+1,(j+1)*NX+i) for j in range(NY-1) for i in range(NX-1)]
MT=mat('mount','#6c6f7c',.95);N,L=nodes(MT);at=N.new('ShaderNodeVertexColor');at.layer_name='c';L.new(at.outputs[0],B_(MT,'Base Color'));_tc=N.new('ShaderNodeTexCoord');_tx=N.new('ShaderNodeTexNoise');_tx.inputs['Scale'].default_value=.045;_tx.inputs['Detail'].default_value=8;_tx.inputs['Roughness'].default_value=.58;L.new(_tc.outputs['Object'],_tx.inputs['Vector']);_bp=N.new('ShaderNodeBump');_bp.inputs['Strength'].default_value=1;_bp.inputs['Distance'].default_value=20;L.new(_tx.outputs[0],_bp.inputs['Height']);L.new(_bp.outputs[0],B_(MT,'Normal'));haze(MT,2300,.75)
MO=mesh('mount',vs,fs,MT,N_);gy,gx=np.gradient(_H,_Y[1]-_Y[0],_X[1]-_X[0]);sl=np.hypot(gx,gy);hn=_H+30*np.array([[nz.noise(V((x/60,y/60,5))) for x in _X] for y in _Y]);snow=np.clip((hn-74)/30,0,1)*np.clip((1.9-sl)/.7,0,1);wood=np.clip((60-hn)/25,0,1);C0=np.array(lin('#77727c')[:3]);C1=np.array(lin('#f4f7ff')[:3]);C2=np.array(lin('#2c4a34')[:3]);c=C0*(1-wood[...,None])+C2*wood[...,None];c=c*(1-snow[...,None])+C1*snow[...,None]
ca=MO.data.color_attributes.new('c','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.concatenate([c,np.ones((NY,NX,1))],2).astype('f4').reshape(-1))
# ---------- a real spruce: whorls of drooping branches, every twig a fan of needles
def spruce(n,H,wh,nb,tw,ln,wd,seed):
    R=np.random.default_rng(seed);v=[];f=[];mi=[]
    def quad_(p,d,s,l,w):o=len(v);v.extend([p-s*w*.5,p+s*w*.5,p+d*l+s*w*.18,p+d*l-s*w*.18]);f.append((o,o+1,o+2,o+3))
    for k in range(wh):
        z=H*(.10+.88*(k/wh)**.92);Rk=H*.235*(1-(z/H))**.80+.04*H*.3;m=nb if k<wh*.8 else nb-2;a0=R.uniform(0,6.28)
        for b in range(m):
            a=a0+6.283*b/m+R.normal(0,.16);r=Rk*R.uniform(.72,1.12);dr=np.array([math.cos(a),math.sin(a),0]);sd=np.array([-dr[1],dr[0],0])
            for t in range(tw):
                u=(t+.5)/tw;p=dr*r*u+np.array([0,0,z-.34*r*u+.20*r*u*u+R.normal(0,.01)*H*.1]);s=1 if t%2 else -1;spread=(1-u)*.9+.15;d=dr*(.55+.5*u)+sd*s*spread+np.array([0,0,-.30+R.normal(0,.12)]);d/=np.linalg.norm(d);L_n=ln*H*(1.15-.65*u)*R.uniform(.75,1.2);up=np.cross(d,[0,0,1.]);up/=np.linalg.norm(up)+1e-6;tl=R.normal(0,.5);w_=up*math.cos(tl)+np.cross(up,d)*math.sin(tl);quad_(p,d,w_,L_n,wd*H);mi.append(int(R.integers(0,3)))
    nf=len(f);N1=10
    for i in range(N1):
        for (z0,r0),(z1,r1) in(((0,.018*H),(H*.5,.011*H)),((H*.5,.011*H),(H*.98,.002*H))):
            a,b=6.283*i/N1,6.283*(i+1)/N1;o=len(v);v.extend([np.array([r0*math.cos(a),r0*math.sin(a),z0]),np.array([r0*math.cos(b),r0*math.sin(b),z0]),np.array([r1*math.cos(b),r1*math.sin(b),z1]),np.array([r1*math.cos(a),r1*math.sin(a),z1])]);f.append((o,o+1,o+2,o+3));mi.append(3)
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,p)) for p in v],[],f)
    for m in SPM:me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);return me
SPM=[]
for i,c in enumerate(('#1e3a24','#2a4d2c','#16301f','#4a3628')):
    m=mat('spr%d'%i,c,.75);N,L=nodes(m)
    if i<3:
        oi=N.new('ShaderNodeObjectInfo');hs=N.new('ShaderNodeHueSaturation');mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.65;mr.inputs[4].default_value=1.45;L.new(oi.outputs['Random'],mr.inputs[0]);L.new(mr.outputs[0],hs.inputs['Value']);hs.inputs['Color'].default_value=lin(c);L.new(hs.outputs[0],B_(m,'Base Color'))
    haze(m,1500,.80);SPM.append(m)
FAR=[spruce('far%d'%i,1,34,8,12,.060,.013,i) for i in range(3)];NEAR=[spruce('near%d'%i,1,52,13,44,.046,.0062,20+i) for i in range(2)]
_r=random.Random(5)
def put(me,x,y,z,h,rz=None):o=bpy.data.objects.new('t',me);link(o,N_);o.location=(x,y,z);o.scale=(h*_r.uniform(.85,1.15),)*2+(h,);o.rotation_euler=(0,0,rz if rz is not None else _r.uniform(0,6.28));return o
# far shore: a wooded slope
BKM=haze(mat('bank','#24382a',.95),900,.85);grid('fs',lambda u,v:(-330+660*u,(lambda s:150+190*v+18*math.sin(u*17)+9*math.sin(u*41))(0),-.6+46*v**1.5+6*nz.noise(V((u*9,v*3,2)))*v),90,14,BKM,N_,None,False)
def shore(x):u=(x+330)/660;return 150+18*math.sin(u*17)+9*math.sin(u*41)
for i in range(1500):
    x=_r.uniform(-190,190);d=_r.random()**1.5;y=shore(x)+2+150*d;v=max(0,(y-shore(x))/190);put(FAR[i%3],x,y,-.6+46*v**1.5,_r.uniform(6,13)*(1+.1*d)*(1.5 if i%23==0 else 1))
# our side: frame of big trees
for x,y,h in((-4.7,4.6,10.5),(-6.4,2.0,13),(5.3,5.4,11.5),(7.0,2.2,14),(-9,9,12),(9.5,10,13),(6.2,-1.2,12)):put(NEAR[int(h)%2],x,y,-.05,h)
# ---------- ground, grass, stones
GNM=mat('gnd','#33421f',.95,bump=.8,scale=14,c2='#4a4526')
def gz(x,y):return -.42*sm((y-2.75)/2.4)*1.5+.035*nz.noise(V((x*.7,y*.7,1)))+0
grid('gr',lambda u,v:(lambda x,y:(x,y,gz(x,y)))(-14+28*u,-9+18*v),120,90,GNM,N_,None,False)
def gpatch(n,sz,h0,h1,seed,wd):
    r=np.random.default_rng(seed);x=r.uniform(-sz/2,sz/2,n);y=r.uniform(-sz/2,sz/2,n);h=r.uniform(h0,h1,n)*(1-.35*r.random(n));a=r.uniform(0,6.28,n);b=h*r.uniform(.25,1.0,n);X=np.zeros((n,5,3))
    for k in range(5):u=k/4;X[:,k]=np.stack([x+np.cos(a)*b*u**2,y+np.sin(a)*b*u**2,h*u*(1-.3*u*b/h)],1)
    cu=bpy.data.hair_curves.new('gp%d'%seed);cu.add_curves([5]*n);cu.attributes['position'].data.foreach_set('vector',X.reshape(-1).astype('f4'));ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile((wd*np.array([1,.95,.8,.5,.1])).astype('f4'),n));cu.materials.append(GBM[seed%2]);return cu
GBM=[furmat('gb0','#1f3a12','#86a84a',.45),furmat('gb1','#2a4415','#a8b45a',.45)];GP=[gpatch(5200,1.25,.05,.15,i,.0024) for i in range(4)]
for i in range(-7,8):
    for j in range(-7,5):
        x,y=i*1.1+_r.uniform(-.1,.1),j*1.0+_r.uniform(-.1,.1)
        o=bpy.data.objects.new('gp',GP[_r.randrange(4)]);link(o,N_);o.location=(x,y-.4,gz(x,y-.4)-.004);o.rotation_euler=(0,0,_r.uniform(0,6.28));o.scale=(1,1,_r.uniform(.75,1.35)*(1 if abs(x)<2.2 and y<2.6 else 1.5))
DS=ball('ds',1,(0,-60,0),mat('dsy','#ffffff',.6),N_,10,lambda d:(d[0],d[1],d[2]*.35)).data
for i in range(170):x=_r.uniform(-3.4,3.4);y=_r.uniform(-4.6,2.4);o=bpy.data.objects.new('ds',DS);link(o,N_);o.location=(x,y,gz(x,y)+_r.uniform(.08,.13));o.scale=(_r.uniform(.009,.015),)*3
STN=[mat('st%d'%i,c,.55,bump=.5,scale=9,coat=.15) for i,c in enumerate(('#77746e','#5b5d60','#8d867a'))];SME=[]
for i in range(4):o=ball('sto',1,(0,-50,0),STN[i%3],N_,20,lambda d,i=i:tuple(q*(1+.35*nz.noise(V(d)*1.4+V((i*7,0,0)))) for q in(d[0],d[1]*.8,d[2]*.55)));SME.append(o.data)
for i in range(620):
    x=_r.uniform(-9,9);y=_r.gauss(3.65,.42);o=bpy.data.objects.new('s',SME[i%4]);link(o,N_);s=_r.uniform(.03,.13)*(2.2 if i%29==0 else 1);o.location=(x,y,gz(x,y)+s*.2);o.scale=(s,)*3;o.rotation_euler=(0,0,_r.uniform(0,6))
# ---------- the lake: path-traced mirror with a little wind on it, rings when it rains
WA=mat('water','#0b2a30',.035);B_(WA,'Specular IOR Level').default_value=.6;N,L=nodes(WA);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1.5,1);L.new(tc.outputs['Object'],mp.inputs['Vector']);nA=N.new('ShaderNodeTexNoise');nA.noise_dimensions='4D';nA.inputs['Scale'].default_value=1.1;nA.inputs['Detail'].default_value=5;L.new(mp.outputs[0],nA.inputs['Vector']);WB=N.new('ShaderNodeBump');WB.inputs['Distance'].default_value=.05;L.new(nA.outputs[0],WB.inputs['Height'])
vo_=N.new('ShaderNodeTexVoronoi');vo_.inputs['Scale'].default_value=3.2;L.new(tc.outputs['Object'],vo_.inputs['Vector']);sp=N.new('ShaderNodeSeparateColor');L.new(vo_.outputs['Color'],sp.inputs[0]);PHA_=N.new('ShaderNodeMath');PHA_.operation='ADD';L.new(sp.outputs[0],PHA_.inputs[0]);fr_=N.new('ShaderNodeMath');fr_.operation='FRACT';L.new(PHA_.outputs[0],fr_.inputs[0]);q1=N.new('ShaderNodeMath');q1.operation='MULTIPLY';q1.inputs[1].default_value=.55;L.new(fr_.outputs[0],q1.inputs[0]);q2=N.new('ShaderNodeMath');q2.operation='SUBTRACT';L.new(vo_.outputs['Distance'],q2.inputs[0]);L.new(q1.outputs[0],q2.inputs[1]);q3=N.new('ShaderNodeMath');q3.operation='MULTIPLY';q3.inputs[1].default_value=16;L.new(q2.outputs[0],q3.inputs[0]);q4=N.new('ShaderNodeMath');q4.operation='POWER';q4.inputs[1].default_value=2;L.new(q3.outputs[0],q4.inputs[0]);q5=N.new('ShaderNodeMath');q5.operation='MULTIPLY';q5.inputs[1].default_value=-1;L.new(q4.outputs[0],q5.inputs[0]);q6=N.new('ShaderNodeMath');q6.operation='EXPONENT';L.new(q5.outputs[0],q6.inputs[0]);RB_=N.new('ShaderNodeBump');RB_.inputs['Distance'].default_value=.02;RB_.inputs['Strength'].default_value=0;L.new(q6.outputs[0],RB_.inputs['Height']);L.new(WB.outputs[0],RB_.inputs['Normal']);L.new(RB_.outputs[0],B_(WA,'Normal'))
LAKE=quad('lake',700,420,WA,N_,True);LAKE.location=(0,205,-.19)
# mist over the water
MI=[];MEM=[]
for i,(y,z,w,h) in enumerate(((60,-.2,240,7),(105,-.2,300,12),(146,0,420,20))):
    m=bpy.data.materials.new('mist%d'%i);m.use_nodes=True;N,L=nodes(m);out=next(q for q in N if q.type=='OUTPUT_MATERIAL');tc=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['UV'],sx.inputs[0]);no=N.new('ShaderNodeTexNoise');no.noise_dimensions='4D';no.inputs['Scale'].default_value=4;no.inputs['Detail'].default_value=5;L.new(tc.outputs['UV'],no.inputs['Vector']);a=N.new('ShaderNodeMath');a.operation='MULTIPLY';iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(sx.outputs[1],iv.inputs[1]);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=1.8;L.new(iv.outputs[0],pw.inputs[0]);ed=N.new('ShaderNodeMapRange');ed.inputs[1].default_value=.35;ed.inputs[2].default_value=.75;L.new(no.outputs[0],ed.inputs[0]);L.new(pw.outputs[0],a.inputs[0]);L.new(ed.outputs[0],a.inputs[1]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=.7;L.new(a.outputs[0],k.inputs[0]);tr=N.new('ShaderNodeBsdfTransparent');em=N.new('ShaderNodeEmission');mx=N.new('ShaderNodeMixShader');L.new(k.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(em.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0]);m.cycles.emission_sampling='NONE';MEM.append(em);q=quad('mist',w,h,m,N_);q.location=(0,y,z);MI.append((no,k));[setattr(q,a_,False) for a_ in('visible_diffuse','visible_shadow','visible_glossy')]
# ---------- THE TENT: ripstop cotton that lets the light through
TNT=empty('tent',(0,1.50,0),N_);TWd,TLn,THt=3.1,1.9,2.15
CAN=bpy.data.materials.new('canvas');CAN.use_nodes=True;N,L=nodes(CAN);out=next(q for q in N if q.type=='OUTPUT_MATERIAL');pb=next(q for q in N if q.type=='BSDF_PRINCIPLED');pb.inputs['Base Color'].default_value=lin('#ff6408');pb.inputs['Roughness'].default_value=.75;pb.inputs['Sheen Weight'].default_value=.2;tl=N.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=lin('#ff7410');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.55;L.new(pb.outputs[0],mx.inputs[1]);L.new(tl.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],out.inputs[0])
uvn=N.new('ShaderNodeTexCoord');mpp=N.new('ShaderNodeMapping');mpp.inputs['Scale'].default_value=(9,9,1);wi=N.new('ShaderNodeTexImage');wi.image=bpy.data.images.load(I('weave.png'));wi.image.colorspace_settings.name='Non-Color';L.new(uvn.outputs['UV'],mpp.inputs[0]);L.new(mpp.outputs[0],wi.inputs[0]);ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=3.2;ns.inputs['Detail'].default_value=3;L.new(uvn.outputs['Object'],ns.inputs['Vector']);b1=N.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.35;b1.inputs['Distance'].default_value=.06;L.new(ns.outputs[0],b1.inputs['Height']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=.25;b2.inputs['Distance'].default_value=.003;L.new(wi.outputs[0],b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],pb.inputs['Normal']);L.new(b2.outputs[0],tl.inputs['Normal'])
def slope(s):
    def f(u,v):   # u along the ridge, v ridge -> ground; the cloth hangs in a shallow curve between its ropes
        y=-TLn/2+TLn*u;sag=.07*math.sin(pi*u)*(1-v)+.13*math.sin(pi*v);x=(TWd/2)*v;z=THt*(1-v)-.0;n_=(THt,TWd/2);l=math.hypot(*n_);w=.016*math.sin(u*2*pi*5+1)*v*v+.012*nz.noise(V((u*6,v*5,s*3)));return(s*(x-sag*n_[0]/l*.9+w),y*(1+.05*v),max(.0,z-sag*n_[1]/l*.9-.07*math.sin(pi*u)*(1-v)*.5))
    return grid('sl',f,60,36,CAN,TNT)
slope(-1);slope(1)
def back_(u,v):w=TWd/2*v;return((2*u-1)*w,TLn/2*(1+.05*v)+.05*math.sin(pi*u)*math.sin(pi*v),THt*(1-v))
grid('bk',back_,30,24,CAN,TNT)
def flap(s):   # a door half, rolled open
    def f(u,v):w=TWd/2*v;o=.52*sm(v*1.25);x=s*(w*(1-u)+w*o*u);return(x,-TLn/2*(1+.05*v)-.05*math.sin(u*9)*v*u-.10*u*v,THt*(1-v)+.0)
    grid('fl',f,26,30,CAN,TNT)
flap(-1);flap(1)
POL=wood_('poleW','#c98d4e',2,.5,.2);[tube('po',[(0,y,0),(0,y,1.0),(0,y,THt+.16)],.022,POL,TNT) for y in(-TLn/2-.02,TLn/2+.02)];tube('rdg',[(0,-TLn/2,THt+.01),(0,0,THt-.035),(0,TLn/2,THt+.01)],.018,POL,TNT);ROP=mat('rope','#f2e6c8',.9)
for s in(-1,1):
    for y in(-1,-.33,.33,1):p=(s*TWd/2*.96,y*TLn/2,.06);e_=(s*(TWd/2+.42),y*TLn/2*1.15,0);tube('ro',[p,((p[0]+e_[0])/2,(p[1]+e_[1])/2,.04),e_],.006,ROP,TNT);tube('pg',[(e_[0]+s*.03,e_[1],.08),(e_[0],e_[1],.02),(e_[0]-s*.03,e_[1],-.05)],.010,POL,TNT)
for s in(-1,1):tube('ro',[(0,s*TLn/2,THt+.12),(0,s*(TLn/2+.75),THt*.52),(0,s*(TLn/2+1.45),0)],.006,ROP,TNT) if s>0 else None
# fairy lights along the front edge, beds inside, a lantern
FLB=[];_fm=emi('fairy','#ffd88a',14)
for s in(-1,1):
    for k in range(9):v=.06+.90*k/8;FLB.append(ball('fy',.019,(s*(TWd/2*v+.01),-TLn/2*(1+.05*v)-.05,THt*(1-v)+.005-.0),_fm,TNT,12))
for i,c in enumerate(('#2f6fd0','#e8c02a','#d83a5a')):cush('sb',.52,1.7,.20,(-.62+.62*i,.15,.14),(0,0,0),.06,mat('sbq'+c,c,.7,sheen=.4),TNT,.02);cush('pw',.42,.30,.14,(-.62+.62*i,-.62,.20),(0,0,0),.05,mat('pww','#fff2dc',.9),TNT,.02)
LAN=empty('lan',(0,-.25,1.15),TNT);ball('lb',(.045,.045,.06),(0,0,0),emi('lanm','#ffc86a',16),LAN,24);tube('lr',[(0,0,.1),(0,0,.4),(0,0,.8)],.005,ROP,LAN);TL_=bpy.data.lights.new('tl','POINT');TL_.energy=0;TL_.color=lin('#ff9a3c')[:3];TL_.shadow_soft_size=.12;TLo=bpy.data.objects.new('tl',TL_);link(TLo,TNT);TLo.location=(0,-.1,1.05)
# ---------- the fire
FIR=empty('fir',(0,-1.55,0),N_)
for k in range(11):a=k*2*pi/11;o=bpy.data.objects.new('fs',SME[k%4]);link(o,FIR);o.location=(.33*math.cos(a),.33*math.sin(a),.03);o.scale=(.085,.085,.10);o.rotation_euler=(0,0,a)
LGM=mat('logm','#3a2418',.9,bump=.9,scale=30)
for a in(.3,1.4,2.5):tube('lg',[(.28*math.cos(a),.28*math.sin(a),.05),(0,0,.15),(-.06*math.cos(a),-.06*math.sin(a),.20)],.038,LGM,FIR)
FLA=[]
for k in range(13):
    R=random.Random(k);a=R.uniform(0,6.28);r=R.uniform(0,.12);h=R.uniform(.26,.50)*(1-r*3);c=('#ff4a08','#ff7a14','#ffb52e')[k%3];o=ball('fm',1,(r*math.cos(a),r*math.sin(a),.10),emi('fla%d'%(k%3),c,(1.5,2.4,3.6)[k%3]),FIR,16,lambda d,h=h:(d[0]*.060*(1-max(0,d[2])*.75),d[1]*.060*(1-max(0,d[2])*.75),(d[2]+1)*h*.5));FLA.append((o,R.uniform(0,6)))
FL_=bpy.data.lights.new('fl','POINT');FL_.energy=0;FL_.color=lin('#ff8a3a')[:3];FL_.shadow_soft_size=.10;FLo=bpy.data.objects.new('fl',FL_);link(FLo,FIR);FLo.location=(0,0,.42);SPK=[ball('sp',.0032,(0,0,0),emi('spk','#ff8a20',9),FIR,6) for _ in range(26)]
def fire(t,k=1):
    tree(FIR,k>0);FL_.energy=k*58*(1+.10*math.sin(t*13)+.07*math.sin(t*29+1));FLo.location=(.02*math.sin(t*17),.02*math.sin(t*23),.42)
    for o,p in FLA:o.scale=(1+.16*math.sin(t*9+p),1+.14*math.sin(t*8+p),1+.26*math.sin(t*11+p*2)+.12*math.sin(t*23+p));o.rotation_euler=(.10*math.sin(t*6+p),.14*math.sin(t*7+p),0)
    for i,o in enumerate(SPK):u=(t*.55+i*.137)%1;q=i*2.4;o.location=(.08*math.cos(q)+.16*math.sin(u*5+i)*u,.08*math.sin(q)+.12*math.cos(u*4+i*2)*u,.25+1.7*u);o.scale=(1.2*(1-u)+.2,)*3
# ---------- four friends: real people (human.py)
#HUMAN
W_D='/root/vid/tent/'
def cloth5(n,f,o,wet):return mcloth(n,W_D+f,f'outfit_male_{o}_normal.jpg',None,.85-.30*wet,val=1-.28*wet,sat=1+.1*wet)
def crew(wet,tag):
    return dict(mia=Human(N_,'female','asian',.45,.42,.45,'skin_young_asian_female.jpg','toigo_blunt_bob_with_bangs','#2a1c18','male_casualsuit01',outm=cloth5('om'+tag,'o_mia.png','casualsuit01',wet),wet=wet),
    ben=Human(N_,'male','african',.62,.5,.50,'skin_young_african_male.jpg','afro01','#ffffff','male_casualsuit03',outm=cloth5('ob'+tag,'o_ben.png','casualsuit03',wet),wet=wet,eyes='eyes_darkbrown.png'),
    tom=Human(N_,'male','caucasian',.58,.5,.52,'skin_young_caucasian_male.jpg','short01','#9a4a18','male_casualsuit05',outm=cloth5('ot'+tag,'o_tom.png','casualsuit05',wet),wet=wet,brow='#6a3a1a',eyes='eyes_blue.png',tweak=TOMF),
    zoe=Human(N_,'female','caucasian',.45,.45,.50,'skin_young_caucasian_female.jpg','long01','#a8742e','male_casualsuit05',outm=cloth5('oz'+tag,'o_zoe.png','casualsuit05',wet),wet=wet,brow='#8a5a2a',eyes='eyes_green.png'))
TOMF={}
RA=crew(.9,'r');SU=crew(0,'s')
# ---------- the phone: glass, a thin black bezel, rounded titanium, side keys
def sqc(w,h,r,n=12,k=2.35):   # corners with a continuous curve
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,pi/2),(-w/2+r,-h/2+r,pi),(w/2-r,-h/2+r,1.5*pi)):
        for i in range(n+1):a=a0+i/n*pi/2;c,s_=math.cos(a),math.sin(a);P.append((cx+r*math.copysign(abs(c)**(2/k),c),cy+r*math.copysign(abs(s_)**(2/k),s_)))
    return P
def phone6(names,par,uiw=393,uih=852):
    e=empty('mob',(0,0,0),par);w,h,t=.0716,.1480,.0082;TI=mat('titan','#8d8984',.30,metal=1);GLB=mat('gbk','#08090b',.04,coat=1)
    prof=[(-.0012,0),(-.0003,.0006),(0,.0018),(0,t-.0018),(-.0003,t-.0006),(-.0012,t)];v=[];f=[];N=None
    for d,z in prof:P=sqc(w+2*d,h+2*d,.0125+d);N=len(P);v+=[(x,y,z) for x,y in P]
    for i in range(len(prof)-1):f+=[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for j in range(N)]
    mesh('fr',v,f,TI,e);P=sqc(w-.0024,h-.0024,.0113);mesh('gl',[(x,y,t) for x,y in P],[tuple(range(len(P)))],GLB,e,False);mesh('bk',[(x,y,0) for x,y in P],[tuple(range(len(P)))[::-1]],mat('bkg','#3a3d44',.25,coat=.5),e,False)
    for x,y,l in((w/2,.018,.017),(-w/2,.030,.009),(-w/2,.015,.009),(-w/2,.043,.005)):box('key',(.0009,l,.0028),(x,y,t/2),TI,e,.0004)
    box('cb',(.030,.030,.002),(.016,.052,-.001),mat('bkg','#3a3d44'),e,.0008)
    for cx,cy in((.0095,.0585),(.0225,.0455)):o=lathe('ln',spl([(0,-.0022),(.0056,-.0022),(.0062,-.0016),(.0062,0)],3),TI,(cx,cy,-.0005),e,32);ball('le',(.0042,.0042,.0006),(cx,cy,-.0029),GLB,e,24)
    R={None:None};sw,sh=w-.0052,h-.0052;P=sqc(sw,sh,.0098)
    for q in names:
        m=screenm(q+'.png',1.0);B_(m,'Coat Weight').default_value=.0;B_(m,'Roughness').default_value=.08;B_(m,'Specular IOR Level').default_value=.35;o=mesh('ms',[(x,y,t+.00008) for x,y in P],[tuple(range(len(P)))],m,e,False);l=o.data.uv_layers.new();[setattr(l.data[k_.index],'uv',(.5+P[k_.vertex_index][0]/sw,.5+P[k_.vertex_index][1]/sh)) for k_ in o.data.loops];R[q]=o
    R.pop(None);return e,R
PHN=empty('phn',(0,-.50,.52),N_);PH,SCR=phone6(KEYS+['m0'],PHN)
# logs to sit on
LGM2=mat('logm2','#5a4230',.9,bump=.9,scale=22,c2='#3a2a1e');LOGS=[]
for (x,y,l,rz) in((0,-.62,2.5,0),):
    o=lathe('log',spl([(0,-l/2),(.165,-l/2+.01),(.185,-l/4),(.175,0),(.19,l/4),(.17,l/2-.01),(0,l/2)],6),LGM2,(x,y,.165),N_,40);o.rotation_euler=(0,pi/2,rz);LOGS.append(o)
# bags on the ground: everything came along, only the tent did not
BAGS=empty('bags',(0,0,0),N_);RK=mat('rk1','#2f7a6a',.75,sheen=.3,bump=.3,scale=300);RK2=mat('rk2','#c9a23a',.75,sheen=.3,bump=.3,scale=300)
def rucksack(x,y,rz,m,k=1):
    e=empty('rs',(x,y,0),BAGS);e.scale=(k,)*3;e.rotation_euler=(-.10,0,rz);cush('b',.34,.24,.52,(0,0,.27),(0,0,0),.05,m,e,.02);cush('p',.26,.10,.24,(0,-.15,.20),(0,0,0),.05,m,e,.02);cush('l',.35,.26,.12,(0,-.005,.54),(.08,0,0),.05,m,e,.02);o=lathe('mt',[(0,-.25),(.065,-.25),(.065,.25),(0,.25)],mat('mtr','#5a86c8',.95),(0,0,.66),e,24);o.rotation_euler=(0,pi/2,0)
    for s in(-1,1):tube('st',[(s*.08,-.14,.58),(s*.08,-.205,.42),(s*.08,-.205,.24),(s*.08,-.16,.06)],.009,blk,e);box('bu',(.03,.012,.02),(s*.08,-.212,.36),blk,e,.003)
    return e
rucksack(-1.22,-.55,.25,RK);rucksack(1.28,-.35,-.3,RK2,.95)
# mugs by the fire
MGS=[];[MGS.append(empty('mg',(0,0,0),N_)) for _ in range(4)]
for e,c in zip(MGS,('#e9e4d8','#2a7a8a','#c84a2a','#3a4a6a')):lathe('mu',spl([(0,0),(.036,0),(.040,.006),(.040,.085),(.036,.085),(.034,.02),(0,.016)],4),mat('mgc'+c,c,.25,coat=.7),(0,0,0),e,36);tube('mh',[(.038,0,.07),(.066,0,.064),(.064,0,.03),(.038,0,.022)],.006,mat('mgc'+c,c),e)
# ================================================================== H: Tom's hall, Friday at five (x=500)
CH_=setcol('H');H_=empty('H_',(500,0,0));HW=mat('hw','#e9dcc8',.9,bump=.12,scale=50);grid('hwall',lambda u,v:(-3+6*u,.95,2.9*v),2,2,HW,H_);q=quad('hfl',6,5,img('hflm','floor.png',.42,sx=3.2,sy=2.6),H_,True);q.location=(0,-1.4,0);box('hsk',(6,.03,.14),(0,.93,.07),mat('hskm','#fffaf0',.4,coat=.3),H_,.006)
OAKH=wood_('oakh','#b9783c',1.3,.4,.3);box('ht',(.95,.34,.04),(-.05,.74,.86),OAKH,H_,.008);[box('hl',(.035,.035,.84),(x,y,.42),OAKH,H_,.006) for x in(-.49,.39) for y in(.60,.88)];box('hs2',(.90,.30,.03),(-.05,.74,.30),OAKH,H_,.006)
PHH=empty('phh',(0,.66,.965),H_);PH2,SCR2=phone6(['l0','l1'],PHH);PH2.location=(0,0,0);box('pst',(.07,.05,.02),(0,.03,-.084),OAKH,PHH,.004)
KBW=empty('kbw',(-.17,.70,.88),H_);lathe('kb',spl([(0,.004),(.05,.004),(.085,.045),(.088,.05),(.080,.05),(.045,.012),(0,.01)],4),mat('kbc','#2aa6a0',.2,coat=.8),(0,0,0),KBW,40);tube('kk',[(.02*math.cos(a),.02*math.sin(a),.05) for a in np.linspace(0,6.28,13)[:-1]],.003,brass,KBW,cyc=True)
pl=empty('pl',(-.43,.80,.88),H_);lathe('pp',spl([(0,0),(.055,0),(.075,.11),(.078,.115),(.066,.115),(0,.10)],4),mat('ppm','#fffaf0',.3,coat=.5),(0,0,0),pl,40);leaves('plf',[((0,0,.24),(.13,.11,.13))],700,.040,('#2f8a4a','#4aa85a','#1f6a3a'),pl,4)
# the tent in its bag, leaning by the door
BGT=empty('bgt',(.0,0,0),H_);BGT.scale=(.56,)*3;CAN2=mat('canb','#e8641a',.62,sheen=.2,bump=.18,scale=420)
def sack(u,v):
    a=2*pi*u;nk=sm((v-.86)/.09);r=.155*min(1,(v/.045)**.5)*(1-.70*nk)+.02*sm((v-.95)/.05);w=.0075*nz.noise(V((math.cos(a)*2.2,math.sin(a)*2.2,v*7)))+.0055*abs(nz.noise(V((math.cos(a)*5,math.sin(a)*5,v*16))))+.010*math.sin(a*15+2*math.sin(v*5))*nk+.0035*math.sin(a*13+v*9)*(1-nk)*sm((v-.55)/.3);r+=w;return(r*math.cos(a)*1.06,r*.94*math.sin(a),.90*v)
grid('bt',sack,150,140,CAN2,BGT);tube('btr',[(.052*math.cos(a),.048*math.sin(a),.842) for a in np.linspace(0,6.28,17)[:-1]],.008,ROP,BGT,cyc=True);[tube('btp',[(x,.0,.84),(x*1.1,0,.93),(x*1.2,0,.99)],.011,POL,BGT) for x in(-.04,.04)]
def lab(u,v):a=-pi/2+(u-.5)*1.5;r=.1745;return(r*math.cos(a),r*math.sin(a),.17+.20*v)
grid('bl',lab,16,4,img('blm','tentlab.png',.9),BGT)
TH_=Human(H_,'male','caucasian',.58,.5,.52,'skin_young_caucasian_male.jpg','short01','#9a4a18','male_casualsuit05',outm=cloth5('ots','o_tom.png','casualsuit05',0),brow='#6a3a1a')
# the door, a coat and boots, so that it's a hall
box('dr',(.95,.05,2.1),(1.15,.935,1.05),mat('drh','#1f5a6a',.3,coat=.6),H_,.008);[box('drp',(.66,.02,h),(1.15,.905,z),mat('drh2','#1a4c5a',.3,coat=.6),H_,.012) for z,h in((.55,.70),(1.45,.85))];ball('drk',.032,(.80,.88,1.02),brass,H_,24)
for x in(-.75,-1.05):welly(H_,('#ffc62a','#d83a5a')[x<-.9],1.0).location=(x,.45,0)
col=CN
