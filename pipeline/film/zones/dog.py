# ================================================================== NORMAN, a real short-haired dachshund. Local: nose to +x, left side to +y, floor z=0, metres
from scipy.spatial import cKDTree
def furmat2(n,root,tip,tan=None,rough=.38):   # short glossy coat; colour comes from where the strand grows (tan points)
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;N_,L_=nt.nodes,nt.links;b=next(q for q in N_ if q.type=='BSDF_PRINCIPLED');h=N_.new('ShaderNodeHairInfo');r=N_.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=lin(root);r.inputs[7].default_value=lin(tip);L_.new(h.outputs['Intercept'],r.inputs[0])
    hs=N_.new('ShaderNodeHueSaturation');mr=N_.new('ShaderNodeMapRange');mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.22;L_.new(h.outputs['Random'],mr.inputs[0]);L_.new(mr.outputs[0],hs.inputs['Value']);L_.new(r.outputs[2],hs.inputs['Color'])
    at=N_.new('ShaderNodeAttribute');at.attribute_type='GEOMETRY';at.attribute_name='shade';mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';L_.new(at.outputs['Fac'],mx.inputs[0]);L_.new(hs.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=lin(tan or '#e9a862');L_.new(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.45;b.inputs['Sheen Weight'].default_value=.10;return m
def coat(o,count,L,flow,m,parent,seed=1,r=.00055,lift=.24,shade=None,bald=None,wv=.0012):   # grow short combed hair on any mesh
    me=o.data;nv=len(me.vertices);P_=np.zeros(nv*3,'f8');me.vertices.foreach_get('co',P_);P_=P_.reshape(-1,3);Nn=np.zeros(nv*3,'f8');me.vertices.foreach_get('normal',Nn);Nn=Nn.reshape(-1,3);me.calc_loop_triangles();tr=np.zeros(len(me.loop_triangles)*3,'i4');me.loop_triangles.foreach_get('vertices',tr);tr=tr.reshape(-1,3)
    A_,B_2,C_=P_[tr[:,0]],P_[tr[:,1]],P_[tr[:,2]];ar=np.linalg.norm(np.cross(B_2-A_,C_-A_),axis=1);R=np.random.default_rng(seed);k=R.choice(len(tr),count,p=ar/ar.sum());u=R.random((count,2));u[u.sum(1)>1]=1-u[u.sum(1)>1];w=np.c_[1-u.sum(1),u][:,:,None];P=(np.stack([A_[k],B_2[k],C_[k]],1)*w).sum(1);N=(Nn[tr[k]]*w).sum(1);N/=np.linalg.norm(N,axis=1)[:,None]
    if bald is not None:q=~bald(P);P,N=P[q],N[q]
    F=flow(P);F=F-N*(F*N).sum(1)[:,None];F/=np.linalg.norm(F,axis=1)[:,None]+1e-6;n=len(P);T=5;ln=L*R.uniform(.7,1.2,n);D=N*lift+F+R.normal(0,.07,(n,3));X=np.zeros((n,T,3));X[:,0]=P-N*.0004;ph=6.28*nz.noise(V((0,0,0)))+P[:,0]*60+P[:,2]*40
    for i in range(1,T):D=D/np.linalg.norm(D,axis=1)[:,None]-N*(.10*lift)*i;X[:,i]=X[:,i-1]+D*(ln/(T-1))[:,None]
    h=bpy.data.hair_curves.new('coat');h.add_curves([T]*n);h.attributes['position'].data.foreach_set('vector',X.reshape(-1).astype('f4'));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(r*np.array([1,1,.9,.7,.25]),n).astype('f4'))
    sh=h.attributes.new('shade','FLOAT','CURVE');sh.data.foreach_set('value',(shade(P) if shade else np.zeros(n)).astype('f4'));h.update_tag();q=bpy.data.objects.new('coat',h);link(q,parent);h.materials.append(m);return q
CO=furmat2('coat','#6a240a','#dd7028');COE=furmat2('coatear','#3a1206','#9a3c12')
SKD=mat('skd','#6e2a0c',.75)
def ss(a,lo,hi):return np.clip((a-lo)/(hi-lo),0,1)**2*(3-2*np.clip((a-lo)/(hi-lo),0,1))
NO=empty('norman',(0,0,0));BOD=empty('bod',(0,0,0),NO)
backf=lambda P:np.stack([-np.ones(len(P)),P[:,1]*1.5,-.35*np.ones(len(P))],1)
def body(k):   # k 0 slim .. 1 after three dinners a day
    e=empty('bd%d'%int(k*10),(0,0,0),BOD);b=1+.55*k;rm=.066+.040*k;z=.178-.006*k
    C=[((.19,0,.182),(.06,0,z-.002),.082+.012*k,rm+.004),((.06,0,z-.002),(-.08,0,z),rm+.004,rm),((-.08,0,z),(-.20,0,.186),rm,.070+.014*k),((.205,0,.150),(.16,0,.145),.060+.008*k,.060+.010*k),((-.19,0,.165),(-.24,0,.180),.064+.010*k,.045+.008*k),((.18,0,.200),(.225,0,.226),.060+.004*k,.050)]
    for s in(-1,1):C+=[((-.195,s*.036,.165),(-.185,s*.044,.115),.054,.038),((.195,s*.036,.165),(.195,s*.046,.115),.048,.034)]
    if k>0:C.append(((.05,0,z-.030*k),(-.09,0,z-.030*k),.082*k+.01,.080*k+.01))
    o=sdfmesh('bdm',C,.022,SKD,e,res=.0052,pad=.06);coat(o,int(30000*(1+.25*k)),.0155,backf,CO,e,2,r=.00085,shade=lambda P:.75*ss(P[:,2],.125,.085)*ss(np.abs(P[:,0]),.10,.14)*0+.55*ss(P[:,0]-.9*(.25-P[:,2]),.205,.245)*ss(.24-P[:,2],.0,.05));return e
BDS={k:body(k) for k in(0,.5,1)}
# legs: short; each swings from the shoulder / hip and bends once
LGS=[]
for nm,x,s in(('fl',.195,1),('fr',.195,-1),('bl',-.190,1),('br',-.190,-1)):
    up=empty('up',(x,s*.050,.122),BOD);fr_=x>0
    o=sdfmesh('lu',[((0,0,.01),((-.004 if fr_ else .012),0,-.052),.034 if fr_ else .040,.0215)],.01,SKD,up,res=.0042);coat(o,3600,.011,lambda P:np.stack([-.5*np.ones(len(P)),P[:,1]*0,-np.ones(len(P))],1),CO,up,5,r=.0007)
    lo=empty('lo',((-.004 if fr_ else .012),0,-.050),up);C=[((0,0,0),((.004 if fr_ else -.010),0,-.048),.0205,.0165),((0,0,-.052),(.018,0,-.060),.0165,.0150)]+[((.014,y,-.0595),(.030,y*1.25,-.0620),.0085,.0078) for y in(-.0125,-.004,.004,.0125)]
    o=sdfmesh('ll',C,.005,SKD,lo,res=.0030);coat(o,4200,.0085,lambda P:np.stack([.6*ss(P[:,2],-.045,-.055)-.2,P[:,1]*0,-np.ones(len(P))+.9*ss(P[:,2],-.045,-.055)],1),CO,lo,6,r=.0006,shade=lambda P:.85*ss(-P[:,2],.020,.046))
    for y in(-.0135,-.0045,.0045,.0135):ball('nl',(.0055,.0026,.0030),(.0395,y*1.15,-.0665),mat('nail','#1d1412',.35,coat=.5),lo,10)
    LGS.append((nm,s,fr_,up,lo))
# neck + head: NK turns at the shoulder, HD at the top of the neck
NK=empty('nk',(.235,0,.232),BOD);HD=empty('hd',(.088,0,.098),NK);HD.rotation_mode='ZYX'
o=sdfmesh('nkm',[((-.006,0,-.004),(.050,0,.050),.054,.048),((.050,0,.050),(.090,0,.098),.048,.046)],.012,SKD,NK,res=.005);coat(o,7000,.014,lambda P:np.stack([-np.ones(len(P)),P[:,1],-.9*np.ones(len(P))],1),CO,NK,7,r=.0007,shade=lambda P:.5*ss(P[:,0]-P[:,2],.010,.045))
HC=[((-.012,0,.020),(.022,0,.022),.0525,.050),((.022,0,.018),(.085,0,-.004),.044,.0285),((.085,0,-.004),(.150,0,-.014),.0275,.0215),((.030,0,-.022),(.120,0,-.030),.024,.0135)]+[((.030,s*.030,.006),(.055,s*.022,-.002),.022,.018) for s in(-1,1)]+[((.040,s*.023,.046),(.050,s*.022,.045),.0115,.0095) for s in(-1,1)]+[((.120,s*.010,-.020),(.146,s*.009,-.021),.0165,.0145) for s in(-1,1)]
o=sdfmesh('hdm',HC,.012,SKD,HD,res=.0034,pad=.04)
from mathutils.bvhtree import BVHTree
BV=BVHTree.FromPolygons([tuple(v.co) for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]);EYP=[]
for s in(-1,1):h_=BV.ray_cast(V((.075,s*.2,.072)),V((-.05,-s*1,-.20)).normalized());EYP.append(h_[0]-h_[1]*.0035)
def fh(P):q=ss(P[:,0],.02,.09);return np.stack([-np.ones(len(P)),P[:,1]*6*(1-q),.35*q-.35*(1-q)],1)
eyb=lambda P:np.minimum(np.linalg.norm(P-np.array(EYP[0]),axis=1),np.linalg.norm(P-np.array(EYP[1]),axis=1))<.0125
coat(o,15000,.0085,fh,CO,HD,8,r=.00060,lift=.16,bald=lambda P:eyb(P)|((P[:,0]>.160)&(P[:,2]>-.022)),shade=lambda P:np.maximum(.80*ss(P[:,0],.085,.125)*ss(-P[:,2],-.004,.012),.85*np.exp(-((P[:,0]-.066)**2+(np.abs(P[:,1])-.020)**2+(P[:,2]-.055)**2)/.00006)))
nsm=mat('nose','#15100f',.28,bump=.35,scale=420,coat=.6);ball('ns',1,(.168,0,-.006),nsm,HD,28,lambda d:(d[0]*.0130,d[1]*(.0165-.003*(d[2]<0)),d[2]*.0125-.002*abs(d[1])))
for s in(-1,1):ball('nh',(.0035,.0038,.0030),(.1785,s*.0072,-.0070),mat('nhl','#020101',.9),HD,10)
tube('mth',[(.172,0,-.018),(.170,0,-.026)],.0012,mat('mth','#1b0d0a',.6),HD)
for s in(-1,1):tube('mt2',[(.170,0,-.0265),(.150,s*.0150,-.0330),(.110,s*.0235,-.0310),(.070,s*.0330,-.0200),(.060,s*.0360,-.0130)],.0015,mat('mth','#1b0d0a',.6),HD)
TNG=empty('tng',(.128,0,-.036),HD);grid('tg',lambda u,v:(.006+.040*v,(u-.5)*.030*(.85+.15*v)*math.sqrt(max(0,1-max(0,(v-.62)/.38)**2)),-.003-.034*v**1.8+.16*(u-.5)**2*.030/.03*.12-.0025*math.exp(-((u-.5)/.10)**2)),16,24,mat('tong','#f0738a',.35,sss=.3,coat=.5),TNG)
JAW=sdfmesh('jaw',[((.045,0,-.034),(.128,0,-.038),.017,.0115)],.006,SKD,HD,res=.0032);JW=empty('jw',(0,0,0),HD);JAW.parent=JW;coat(JAW,2600,.008,lambda P:np.stack([-np.ones(len(P)),P[:,1]*0,-.2*np.ones(len(P))],1),CO,JW,9,r=.0005,shade=lambda P:.8*np.ones(len(P)))
# eyes: white ball that hardly shows, big brown iris that looks around, real lids
EY=[]
for s,p in zip((-1,1),EYP):
    e=empty('eye',p,HD);e.rotation_mode='ZYX';e.rotation_euler=(0,-.12,s*.80);ball('eb',.0118,(0,0,0),mat('ebw','#e9ded2',.12,coat=1),e,28);pe=empty('pe',(0,0,0),e);pe.rotation_mode='ZYX'
    def cap_(R_,a0,m,nn):return grid(nn,lambda u,v:(R_*math.cos(a0*v),R_*math.sin(a0*v)*math.cos(2*pi*u),R_*math.sin(a0*v)*math.sin(2*pi*u)),28,8,m,pe)
    cap_(.01198,1.08,mat('iris','#4a1f0a',.06,coat=1),'ir');cap_(.01212,.50,mat('pupl','#060303',.05,coat=1),'pp');g_=ball('gl',(.0011,.0021,.0021),(.01165,.0030*-s*-1,.0045),mat('glnt','#ffffff',.2,emit=3.0),e,10)
    def lid(u,v,q):a=pi*u;b=v*pi*.5;return(.0134*math.sin(a)*math.cos(b),.0138*math.cos(a),q*.0134*math.sin(a)*math.sin(b))
    u_=empty('lu',(0,0,0),e);l_=empty('ll',(0,0,0),e);LDM=mat('lidm','#6a2a0e',.55,coat=.1);grid('l1',lambda u,v:lid(u,v,1),24,12,LDM,u_);grid('l2',lambda u,v:lid(u,v,-1),24,12,LDM,l_);tube('rim',[(.0002,.0136*math.cos(a),.0136*math.sin(a)) for a in np.linspace(0,2*pi,20)[:-1]],.0011,mat('rimk','#140a07',.5),e,cyc=True);EY.append((s,e,pe,u_,l_))
# ears: long, hang, swing
ERS=[]
for s in(-1,1):
    e=empty('ear',(-.010,s*.054,.050),HD);e.rotation_mode='XYZ'
    def ef(u,v,s=s):
        w=.034*math.sin(pi*min(1,.20+.80*v)**.9)**.62;a=2*pi*u;th=.0052*(1-.35*v);z=-.132*v;return(-.004+.012*v+w*math.cos(a),s*(.010*math.sin(pi*min(1,v*1.15))+.004)+s*th*math.sin(a)+s*.006*math.cos(a)*v,z+.010*(1-v))
    o=grid('ef',ef,36,30,SKD,e);coat(o,7600,.0125,lambda P:np.stack([-.15*np.ones(len(P)),P[:,1]*0,-np.ones(len(P))],1),COE,e,11+s,r=.0006,lift=.14);ERS.append((s,e))
# tail: seven links
TLK=[];p_=BOD
for i in range(8):
    e=empty('tl%d'%i,(-.262,0,.192) if i==0 else (-.030,0,0),p_);e.rotation_mode='ZYX';o=sdfmesh('tm',[((.004,0,0),(-.030,0,0),.0165-.0017*i,.0150-.0017*i)],.003,SKD,e,res=.0030);coat(o,1500-90*i,.014,lambda P:np.stack([-np.ones(len(P)),P[:,1]*0,0*P[:,0]],1),CO,e,20+i,r=.0006,lift=.12);TLK.append(e);p_=e
# red collar with a brass name tag
COLR=empty('clr',(.052,0,.055),NK);COLR.rotation_euler=(0,.78,0);clm=mat('clm','#1466e0',.45,coat=.35,bump=.2,scale=260);lathe('cl',[(.0540,-.0105),(.0615,-.0105),(.0630,0),(.0615,.0105),(.0540,.0105)],clm,(0,0,0),COLR,56);TAGE=empty('tage',(.060,0,-.004),COLR);TAGE.rotation_euler=(0,-.78,0);lathe('tg',[(0,-.0011),(.0150,-.0011),(.0155,0),(.0150,.0011),(0,.0011)],brass,(0,0,0),TAGE,36).rotation_euler=(pi/2,0,0);TAGE.location=(.068,0,-.018)
def norman(x=0,y=-.85,yaw=0,z=0,fat=0,gait=None,neck=0,nyaw=0,head=0,hyaw=0,roll=0,look=(0,0),lid=.12,ear=0,earsw=0,wag=0,tail=.9,chew=0,tong=0,br=0,sit=0,crouch=0,on=True):
    """gait = phase in turns (None: he stands); neck/head pitch (+ = down), nyaw/hyaw (+ = to his left); look=(side, up) of the eyes; lid 0 wide open .. 1 shut; sit 0..1"""
    tree(NO,on)
    if not on:return
    for k,e in BDS.items():tree(e,k==min(BDS,key=lambda q:abs(q-fat)))
    tree(TNG,tong>0);NO.location=(x,y,z);NO.rotation_euler=(0,0,yaw);b=0;rl=0;pt=0
    if gait is not None:b=.008*abs(math.sin(2*pi*gait));pt=.030*math.sin(4*pi*gait+.6);rl=.035*math.sin(2*pi*gait)
    BOD.rotation_euler=(rl,pt-.44*sit,0);BOD.location=(0,0,b+.012*sit-crouch);BOD.scale=(1+.004*br,1+.014*br,1+.010*br)
    for nm,s,f,up,lo in LGS:
        if gait is not None:
            p=gait+(0 if (nm in('fl','br')) else .5);a=2*pi*p;up.rotation_euler=(0,-.62*math.sin(a)*1.0,0);lo.rotation_euler=(0,(.95 if f else .80)*max(0,math.cos(a))**1.0,0)
        elif f:up.rotation_euler=(0,.44*sit,0);lo.rotation_euler=(0,0,0)
        else:up.rotation_euler=(0,-.95*sit,0);lo.rotation_euler=(0,1.39*sit,0)
    for nm,s,f,up,lo in LGS:up.location.z=.122-(.0 if f else 0);up.location.x=(.195 if f else -.190+.02*sit);up.scale=(1,1,1+(.66*sit if f else 0))
    NK.rotation_euler=(0,neck+.45*sit,nyaw);HD.rotation_euler=(roll,head-neck*.55+.10*sit,hyaw);JW.rotation_euler=(0,.16*abs(math.sin(chew*pi))+.16*min(1,tong),0);JW.location=(0,0,0);TNG.rotation_euler=(0,.10,0)
    for s,e,pe,u_,l_ in EY:pe.rotation_euler=(0,-look[1],look[0]);u_.rotation_euler=(0,-(1-lid)*1.05,0);l_.rotation_euler=(0,(1-lid*.5)*.95,0)
    for s,e in ERS:e.rotation_euler=(s*(.05+.60*ear),earsw+.25*neck*.6+HD.rotation_euler[1]*.0,0)
    for i,e in enumerate(TLK):e.rotation_euler=(0,(tail if i==0 else .07*tail),wag*(1 if i==0 else .22))
