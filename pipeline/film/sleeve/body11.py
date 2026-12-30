from scipy.interpolate import CubicSpline
# ================================================================== KNITTING: any tube of knitted wool along any path
def knitm(name,png=None,c=None,bump=.9,uvr=(5,1)):   # uv0.x = round the tube, uv0.y = metres along / .06 ; uv1 = stripes
    m=bpy.data.materials.new(name);m.use_nodes=True;N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=.92;b.inputs['Specular IOR Level'].default_value=.15;b.inputs['Sheen Weight'].default_value=.35;b.inputs['Sheen Roughness'].default_value=.45
    u=N.new('ShaderNodeUVMap');u.uv_map='knit';ts=N.new('ShaderNodeTexImage');ts.image=bpy.data.images.load(I('knit_s.png'),check_existing=True);th=N.new('ShaderNodeTexImage');th.image=bpy.data.images.load(I('knit_h.png'),check_existing=True);th.image.colorspace_settings.name='Non-Color';ts.image.colorspace_settings.name='Non-Color';L.new(u.outputs[0],ts.inputs[0]);L.new(u.outputs[0],th.inputs[0])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(ts.outputs[0],mx.inputs[7])
    if png:
        u2=N.new('ShaderNodeUVMap');u2.uv_map='stripe';tc=N.new('ShaderNodeTexImage');tc.image=bpy.data.images.load(I(png),check_existing=True);tc.interpolation='Closest';L.new(u2.outputs[0],tc.inputs[0]);L.new(tc.outputs[0],mx.inputs[6])
    else:mx.inputs[6].default_value=lin(c)
    L.new(mx.outputs[2],b.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;L.new(th.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def I(p):return os.path.abspath(p)
KM=knitm('km','st_main.png');KS=knitm('ks','st_sock.png');KC=knitm('kc',c='#7a1f52');LEN=11.5
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
class Path:   # smooth curve through points, by arc length
    def __init__(s,P,n=1600):
        P=np.array(P,'f8');k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];c=CubicSpline(k,P);q=c(np.linspace(0,k[-1],n));l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];s.q,s.l,s.L=q,l,l[-1]
    def at(s,d):d=np.atleast_1d(d);return np.stack([np.interp(d,s.l,s.q[:,i]) for i in range(3)],1)
class Sleeve:   # material coordinate d = metres from the cuff; the cuff lies at path length `end`
    def __init__(s,parent,path,L=LEN,m=KM,rx=.088,rz=.034,nu=64,step=.022,stripe0=0,cuff=True,seed=1,slen=LEN,rows=.06):
        s.p,s.rx,s.rz,s.nu,s.seed=path,rx,rz,nu,seed;s.d=np.r_[np.linspace(.09,0,5),np.arange(0.0,L,step)];s.inn=np.r_[np.full(5,.84),np.ones(len(s.d)-5)];s.cuff=cuff;n=len(s.d)
        v=np.zeros((n*(nu+1),3));f=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(n-1) for i in range(nu)];me=bpy.data.meshes.new('sleeve');me.from_pydata(v.tolist(),[],f);u1=me.uv_layers.new(name='knit');u2=me.uv_layers.new(name='stripe');vi=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);dd=s.d[vi//(nu+1)]
        circ=2*pi*math.sqrt((rx*rx+rz*rz)/2);rp=max(1,round(circ/.085));a=np.stack([vi%(nu+1)/nu*rp,-dd/rows],1).astype('f4');u1.data.foreach_set('uv',a.reshape(-1));a=np.stack([np.full(len(vi),.5),(dd+stripe0)/slen],1).astype('f4');u2.data.foreach_set('uv',a.reshape(-1));me.polygons.foreach_set('use_smooth',[True]*len(f));s.o=link(bpy.data.objects.new('sleeve',me),parent,m);r=np.random.default_rng(seed);s.w=[(r.uniform(4,26),r.uniform(0,6.3),r.uniform(.3,1)) for _ in range(7)]
    def set(s,end,flat=1.0,lift=0,up=None):
        d=s.d;sp=np.clip(end-d,0,s.p.L);P=s.p.at(sp);T=s.p.at(np.clip(sp+.03,0,s.p.L))-s.p.at(np.clip(sp-.03,0,s.p.L));T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
        U=np.tile(np.array(up if up is not None else (0,0,1.)),(len(d),1));Sd=np.cross(T,U);nr=np.linalg.norm(Sd,axis=1)[:,None];Sd=np.where(nr>.05,Sd/np.maximum(nr,1e-6),[1,0,0]);Nn=np.cross(Sd,T)
        a=np.linspace(0,2*pi,s.nu+1);ca,sa=np.cos(a),np.sin(a);w=sum(g*np.sin(d*k+p) for k,p,g in s.w)/3.0
        c_=1-.20*np.exp(-(np.maximum(d,0)/.075)**6) if s.cuff else np.ones(len(d));rx=s.rx*c_*(1+.07*w)*s.inn;rz=s.rz*(1+.25*w*flat+.1*(1-flat))*(s.inn**2);hid=(end-d<=0);rx=np.where(hid,.0005,rx);rz=np.where(hid,.0005,rz)
        rib=1+(.030*np.sign(np.sin(a*16))[None,:]*(d<.085)[:,None] if s.cuff else 0)
        X=(np.sign(ca)*abs(ca)**.85)[None,:]*rx[:,None]*rib;Z=(np.sign(sa)*abs(sa)**.9)[None,:]*rz[:,None]*rib;Z=Z+(.006*np.sin(a*3+1)[None,:]*np.sin(d*9)[:,None]+.005*np.sin(a*2)[None,:]*np.sin(d*23+2)[:,None])*(s.inn>.9)[:,None]*(~hid)[:,None]
        Q=P[:,None,:]+Sd[:,None,:]*X[...,None]+Nn[:,None,:]*(Z+lift)[...,None];s.o.data.vertices.foreach_set('co',Q.reshape(-1).astype('f4'));s.o.data.update();return P[4]
def scarf(parent,r,z,m=KM,off=0,rx=.05,rz=.022,hang=.34,a0=-pi/2,sq=1,side=1):   # wound once round something, one end hanging at angle a0 (towards the viewer)
    R=r+rz*.9;e=empty('scf',(0,0,z),parent)
    ring=Path([(R*math.cos(a0+t),R*sq*math.sin(a0+t),.012*math.sin(t+1)) for t in np.linspace(-.35,2*pi+.35,40)],500);o=Sleeve(e,ring,ring.L,m,rx,rz,40,.014,off,False,3);o.set(ring.L,.4,up=None)
    # stand the band upright: swap so that the wide side is vertical
    d=o.d;P=ring.at(np.clip(ring.L-d,0,ring.L));C=np.zeros(len(o.o.data.vertices)*3,'f4');o.o.data.vertices.foreach_get('co',C);Q=C.reshape(len(d),-1,3);rel=Q-P[:,None];ang=np.arctan2(P[:,1]/sq,P[:,0]);n=np.stack([np.cos(ang),np.sin(ang),0*ang],1);t=np.stack([-np.sin(ang),np.cos(ang),0*ang],1);a=(rel*n[:,None]).sum(2);b=rel[...,2];cc=(rel*t[:,None]).sum(2);Q=P[:,None]+n[:,None]*b[...,None]+t[:,None]*cc[...,None]+np.array([0,0,1.])*a[...,None];o.o.data.vertices.foreach_set('co',Q.reshape(-1).astype('f4'));o.o.data.update()
    fx,fy=math.cos(a0),math.sin(a0)
    for k,(da,h,oo) in enumerate(((-.10*side,hang,.5),(.24*side,hang*.72,1.4))):
        x,y=(R+.012)*math.cos(a0+da),(R+.012)*sq*math.sin(a0+da);p=Path([(x*.97,y*.97,.03),(x*1.05,y*1.05,-.02),(x*1.06,y*1.06,-h*.5),(x*1.05+.012*side*(k*2-1),y*1.05,-h)],300);q=Sleeve(e,p,p.L,m,rx*.95,rz*.75,40,.014,off+oo,False,5+k);q.set(p.L,.4,up=(-fx,-fy,.0001))
        for j in range(9):u=(j-4)/4.4*rx*.9;tube('fr',[(x*1.05+.012*side*(k*2-1)-fy*u,y*1.05+fx*u,-h+.01),(x*1.05-fy*u*1.08,y*1.05+fx*u*1.08,-h-.028),(x*1.05-fy*u*1.1,y*1.05+fx*u*1.1,-h-.050)],.0035,mat('frg','#fff3dc',.9),e,res=3)
    return e
def grey(c,k):return tuple(x*k for x in lin(c)[:3])+(1,)
cream=mat('cream','#fbf1dc',.5);oak=wood_('oak','#c98e4e',1.1,.42,.25,0,.62);oakd=wood_('oakd','#8a5428',1.6,.45,.2,0,.6);iron=mat('iron','#23262c',.45,metal=.6)
# ================================================================== A Grandad's room (wall y=1.55, he faces it, we sit behind him)
CA=setcol('A');A=empty('A');wallm=mat('wallm','#ffb52b',.86,bump=.05,scale=240)
quad('uf',16,30,mat('uf','#7a4a24',1),A,True).location=(0,-6,-.03);quad('wl',14,9,wallm,A).location=(0,1.55,0);box('sk',(14,.03,.16),(0,1.53,.08),cream,A,.006);box('rl',(14,.03,.05),(0,1.53,2.42),cream,A,.008)
for i in range(38):   # floorboards, along y
    x=-3.4+i*.19;b=box('fb',(.187,3.4,.02),(x,-.2+(i%3)*.5,-.01),oak,A,.002);b2=box('fb',(.187,8,.02),(x,-5.93+(i%3)*.5,-.01),oak,A,.002)
rug=mat('rug','#f6ead0',.95,sheen=.4,bump=.5,scale=160);lathe('rg',[(0,.014),(1.02,.014),(1.03,.004),(1.03,0)],rug,(0,.05,0),A,96);lathe('rg2',[(.92,.0155),(.97,.0155)],mat('rug2','#e2452f',.95,sheen=.4),(0,.05,0),A,96)
# blueprints on the wall
def pinned(png,x,z,w=.80,h=1.0,par=None):
    e=empty('bp',(x,1.535,z),par or A);e.rotation_euler=(0,.012,0);box('bb',(w+.05,.012,h+.05),(0,.004,h/2),cream,e,.004);q=quad('bq',w,h,img('i'+png,png,.6),e);q.location=(0,-.004,0)
    for a in(-1,1):ball('pn',.014,(a*w*.46,-.012,h*.97),mat('pinr','#e2231a',.25,coat=.6),e,16)
    return e
BQ,B61,BS=pinned('bp_q.png',0,1.36),pinned('bp_61.png',0,1.36),pinned('bp_sock.png',0,1.36)
# armchair, low back
CH=empty('ch',(0,0,0),A);tv=mat('teal','#0b7f86',.8,sheen=.5,bump=.10,scale=330)
def cush(n,w,d,h,loc,rot=(0,0,0),r=.05,m=tv,p=CH,puff=.02):
    def f(u,v):
        a=2*pi*u;b=pi*(v-.5);n1,n2=.28,.22;s=lambda x,k:math.copysign(abs(x)**k,x);x,y,z=s(math.cos(b),n1)*s(math.cos(a),n2)*w/2,s(math.cos(b),n1)*s(math.sin(a),n2)*d/2,s(math.sin(b),n1)*h/2;return(x*(1+puff*math.cos(z*6)),y,z+puff*(1-(2*x/w)**2)*(1-(2*y/d)**2)*(1 if z>0 else 0))
    o=grid(n,f,72,36,m,p);o.location=loc;o.rotation_euler=rot;return o
cush('st',.62,.66,.20,(0,.06,.40));cush('bk',.80,.17,.52,(0,-.33,.58),(.10,0,0))
for a in(-1,1):cush('am',.13,.74,.15,(a*.42,.0,.555));cush('as',.10,.68,.34,(a*.42,.0,.38));[tube('lg',[(a*.36,yy_,.24),(a*.41,yy_*1.08,.0)],.020,oakd,CH,rad=[1.2,.7]) for yy_ in(-.30,.36)]
# Grandad, from behind
G=empty('gd',(0,0,0),A);BD=empty('gb',(0,0,.5),G);skin=mat('skin','#dc9468',.5,sss=.2);skin2=mat('skin2','#cf7f58',.5,sss=.2)
TOR=[(-.05,.185,.13),(.12,.195,.14),(.27,.212,.142),(.38,.215,.130),(.45,.185,.112),(.50,.120,.088),(.535,.070,.070),(.55,.064,.064)]
def torso(u,v):
    k=v*(len(TOR)-1);i=min(len(TOR)-2,int(k));f=sm(k-i) if 0 else k-i;z,rx,ry=(TOR[i][j]+(TOR[i+1][j]-TOR[i][j])*f for j in range(3));a=2*pi*u;w=.004*math.sin(z*60+3*math.sin(a*2));return(rx*math.copysign(abs(math.cos(a))**.85,math.cos(a))+w,-.05+ry*math.sin(a)+w,z)
def kuv(o,su,sv):
    me=o.data;l=me.uv_layers[0];l.name='knit';n=len(l.data);a=np.zeros(n*2,'f4');l.data.foreach_get('uv',a);a[0::2]*=su;a[1::2]*=sv;l.data.foreach_set('uv',a);return o
kuv(grid('tor',torso,96,60,KC,BD),14,9)
lathe('col',spl([(.066,.0),(.074,.03),(.070,.055),(.058,.060)]),mat('shirt','#cfe4ff',.7),(0,-.045,.535),BD,48)
tube('nk',[(0,-.045,.50),(0,-.035,.63)],.052,skin2,BD);HD=empty('hd',(0,-.03,.62),BD)
def headf(d):
    x,y,z=d;return(x*.079*(1+.05*z),y*.100-.004*max(0,-z)*6*.02,z*.118*(1 if z>0 else .95))
ball('he',1,(0,.018,.100),skin,HD,56,headf)
for a in(-1,1):
    ball('ea',(.012,.026,.036),(a*.082,.022,.090),skin2,HD,24);ball('ei',(.007,.016,.024),(a*.090,.016,.092),mat('earin','#c97e5e',.6,sss=.2),HD,20)
    tube('gl',[(a*.080,.110,.112),(a*.084,.045,.116),(a*.086,.010,.112),(a*.084,-.008,.092)],.0030,mat('tort','#4a2412',.3,coat=.6),HD)
hm=furmat('whair','#e4e0da','#ffffff',.6)
fur('hr',[((0,.016,.092),(.081,.101,.100))],5200,.025,lambda p:(p[0]*3,(p[1]+.3)*-.4,-1.0),hm,HD,4,.42,.006,.72,r=.00042,drop=.35,keep=lambda P:(P[:,2]<.128+.02*np.sin(P[:,0]*60))&(P[:,2]>.052)&(P[:,1]<.050))
PE=empty('pe',(.092,.035,.118),HD);PE.rotation_euler=(pi/2+.10,0,-.10);lathe('pc',[(0,-.085),(.0036,-.072),(.0036,.060),(0,.060)],mat('penc','#ffcf1a',.4),(0,0,0),PE,8);lathe('pr',[(0,.060),(.0040,.060),(.0040,.072),(0,.072)],chrome,(0,0,0),PE,12);lathe('pk',[(0,.072),(.0038,.072),(.0036,.084),(0,.085)],mat('rubp','#f07a8a',.7),(0,0,0),PE,12)
ARM_={}
for a in(-1,1):
    o=tube('ar',[(a*.17,-.05,.42),(a*.235,-.055,.36),(a*.285,.0,.22),(a*.27,.14,.14),(a*.15,.27,.17)],.054,KC2 if 0 else mat('cardi','#6d1f4a',.9,sheen=.4,bump=.5,scale=260),BD,rad=[1.0,1.05,1.0,.9,.75]);ARM_[a]=o
    ARM_[a,'p']=ball('ep',(.024,.040,.048),(a*.305,-.030,.215),mat('patch','#c98a4e',.8,sheen=.4,bump=.3,scale=300),BD,24)
    nd_=tube('nd',[(0,0,0),(0,0,.34)],.0050,wood_('bam','#e8bd78',6,.3,.4),BD);ARM_[a,'n']=nd_;ARM_[a,'k']=ball('nk',.013,(0,0,0),mat('ndk','#e2231a',.25,coat=.6),BD,20)
def knit_(t,k=1.0):   # the work of knitting: elbows, needles, head
    for a in(-1,1):
        w=math.sin(t*9+(pi if a>0 else 0))*k;q=.016*w;setpts(ARM_[a],[(a*.17,-.05,.42),(a*(.235+q*.4),-.055,.36),(a*(.285+q),.0,.22+q*.6),(a*(.27+q*.5),.14,.14+q),(a*.15,.27,.17+q)]);ARM_[a,'p'].location=(a*(.308+q),-.034,.215+q*.6)
        A0,B0=V((a*.02,.30,.20+q)),V((a*(.40+q),.20,.40+q*2.0));setpts(ARM_[a,'n'],[tuple(A0),tuple(B0)]);ARM_[a,'k'].location=B0
    HD.rotation_euler=(-.10+.025*math.sin(t*4.5)*k,.03*math.sin(t*1.3),.04*math.sin(t*.9));BD.rotation_euler=(0,.008*math.sin(t*9)*k,0)
SCG=scarf(G,.082,1.055,KM,1.2,.040,.024,.30,-pi/2,1,1)   # his own scarf at the end
# side table, mug, balls of wool in a basket, lamp
ST=empty('st',(-.80,.35,0),A);lathe('tp',spl([(0,.52),(.215,.52),(.225,.53),(.215,.545),(0,.545)],2),oakd,(0,0,0),ST,64)
for k in range(3):a=k*2*pi/3+.5;tube('tl',[(.12*math.cos(a),.12*math.sin(a),.52),(.19*math.cos(a),.19*math.sin(a),0)],.014,oakd,ST)
MG=empty('mg',(.05,-.06,.545),ST);mg=mat('mug','#e2452f',.25,coat=.9);lathe('m',spl([(0,0),(.034,0),(.041,.008),(.043,.088),(.040,.094),(.037,.088),(.035,.014),(0,.012)],4),mg,(0,0,0),MG);tube('mh',[(-.040,0,.072),(-.070,0,.070),(-.070,0,.028),(-.040,0,.022)],.006,mg,MG)
def woolball(p,r,loc,c,seed):
    e=empty('wb',loc,p);m=mat('wo'+c,c,.95,sheen=.5);ball('w',r*.97,(0,0,0),m,e,30);random.seed(seed);L_=[]
    for k in range(34):M=Euler((random.uniform(0,3.1),random.uniform(0,3.1),0)).to_matrix();rr=r*random.uniform(1,1.03);L_.append([tuple(M@V((rr*math.cos(j*2*pi/14),rr*math.sin(j*2*pi/14),0))) for j in range(15)])
    c_=bpy.data.curves.new('y','CURVE');c_.dimensions='3D';c_.bevel_depth=r*.045;c_.bevel_resolution=2;c_.resolution_u=2
    for q in L_:
        s=c_.splines.new('POLY');s.points.add(len(q)-1)
        for i,pp in enumerate(q):s.points[i].co=(*pp,1)
    link(bpy.data.objects.new('y',c_),e,m);return e
BK=empty('bk',(.98,.55,0),A);wk=mat('wick','#d9a55c',.8,bump=.4,scale=60)
for i in range(11):rr=.185+.025*math.sin(i/10*pi*.9);tube('bw',[(rr*math.cos(j*2*pi/24),rr*math.sin(j*2*pi/24),.012+i*.024+.006*math.sin(j*pi+i*pi)) for j in range(24)],.0135,wk,BK,cyc=True,res=3)
for k,(x,y,z,c_) in enumerate(((-.08,-.06,.27,'#1f5fd0'),(.09,-.05,.28,'#ff6f9c'),(.0,.09,.29,'#ffc21f'),(.02,-.02,.37,'#d81f2a'),(-.09,.09,.27,'#12a594'))):woolball(BK,.082,(x,y,z),c_,k)
LP=empty('lp',(-1.05,.95,0),A);tube('lpp',[(0,0,.02),(0,0,1.45)],.011,brass,LP);lathe('lpb',spl([(0,0),(.15,0),(.15,.02),(.02,.035)]),brass,(0,0,0),LP);lsm=mat('lsm','#fff0cf',.8,emit=.55);lathe('lps',[(.13,1.72),(.22,1.42)],lsm,(0,0,0),LP,64)
# the endless sleeve: lap -> over the right arm of the chair -> floor -> snake across the room
PA=Path([(.06,.24,.66),(.28,.20,.70),(.43,.12,.675),(.545,.06,.50),(.60,.0,.22),(.62,-.12,.055),(.52,-.50,.036),(.20,-.82,.034),(-.28,-1.02,.034),(-.52,-1.36,.034),(-.22,-1.70,.034),(.28,-1.86,.034),(.54,-2.20,.034),(.28,-2.56,.034),(-.22,-2.72,.034),(-.52,-3.06,.034),(-.24,-3.42,.034),(.26,-3.58,.034),(.52,-3.92,.034),(.22,-4.28,.034),(-.26,-4.44,.034),(-.50,-4.80,.034),(-.2,-5.15,.034),(.3,-5.3,.034),(.6,-5.7,.034),(.3,-6.2,.034),(-.2,-6.6,.034)]);SA=Sleeve(A,PA,PA.L);SS=Sleeve(A,PA,PA.L,KS,slen=LEN);print('PA',PA.L)
TGF=empty('tgf',(0,0,0),A);q=quad('q',.24,.123,img('sf','s_FEB.png',.7),TGF);TGF.location=(.40,-2.42,.09);TGF.rotation_euler=(-.5,0,.10)
# Christmas: jumper on a wooden hanger, garland, lights (x = 3 on the same wall)
JM=empty('jm',(2.6,1.40,1.02),A)
JT=[(0,.262,.060),(.03,.262,.064),(.30,.255,.070),(.44,.262,.068),(.50,.245,.060),(.545,.170,.050),(.575,.105,.045)]
def jb(u,v):
    k=v*(len(JT)-1);i=min(len(JT)-2,int(k));f=k-i;z,rx,ry=(JT[i][j]+(JT[i+1][j]-JT[i][j])*f for j in range(3));a=2*pi*u;return(rx*math.copysign(abs(math.cos(a))**.7,math.cos(a)),ry*math.sin(a)*(1+.12*math.sin(z*17+a*3)),z+.010*math.sin(a*2+1)*(v<.1))
o=grid('jb',jb,96,80,KM,JM)
me=o.data;me.uv_layers[0].name='knit';a_=np.zeros(len(me.uv_layers[0].data)*2,'f4');me.uv_layers[0].data.foreach_get('uv',a_);u2=me.uv_layers.new(name='stripe');vi=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',vi);zz=np.array([v.co.z for v in me.vertices])[vi];b_=np.stack([np.full(len(vi),.5),(zz*2.6+.02)/LEN],1).astype('f4');u2.data.foreach_set('uv',b_.reshape(-1));a_[0::2]*=13;a_[1::2]=zz/.06;me.uv_layers[0 if me.uv_layers[0].name=='knit' else 1].data.foreach_set('uv',a_)
for a in(-1,1):p=Path([(a*.13,0,.455),(a*.225,.0,.435),(a*.305,.0,.27),(a*.345,-.01,.03),(a*.35,-.012,-.10)],300);q=Sleeve(JM,p,p.L,KM,.078,.046,64,.014,.0,True,4);q.set(p.L,.5,up=(0,-1,.0001))
ring=Path([(.092*math.cos(t),.048*math.sin(t),.580+.010*math.cos(t*2)) for t in np.linspace(0,2*pi,30)],300);q=Sleeve(JM,ring,ring.L,KM,.016,.020,32,.012,.05,False,3);q.set(ring.L,0)
tube('hg',[(-.21,.0,.50),(-.08,0,.575),(0,0,.60),(.08,0,.575),(.21,0,.50)],.012,oakd,JM);tube('hk',[(0,0,.60),(0,0,.66),(.028,0,.69),(.0,0,.72),(-.026,0,.70)],.0035,chrome,JM);lathe('pg',[(0,-.08),(.014,-.08),(.020,-.005),(.020,0)],oakd,(2.6,1.545,1.725),A,24).rotation_euler=(pi/2,0,0)
TG6=empty('tg6',(.17,-.115,.17),JM);q=quad('q',.27,.168,img('t6','t_61.png',.7),TG6);TG6.rotation_euler=(0,.10,0);tube('ts',[(-.11,-.003,.085),(-.10,.01,.17),(-.06,.05,.33)],.0022,mat('twine','#d8232f',.7),TG6)
fm_=furmat('garl','#1c5a34','#3f9a58',.7)
def garland(p0,p1,sag,parent,n=2600,cnt=16,sd=1):
    R=np.random.default_rng(sd);u=R.random(n);P=np.array(p0)*(1-u)[:,None]+np.array(p1)*u[:,None];P[:,2]-=sag*4*u*(1-u);D=R.normal(size=(n,3))*[.7,1,1];D/=np.linalg.norm(D,axis=1)[:,None];D[:,0]+=.8*np.sign(R.normal(size=n));l=R.uniform(.04,.085,n)[:,None];X=np.stack([P,P+D*l*.5,P+D*l-np.array([0,0,.008])],1).astype('f4');h=bpy.data.hair_curves.new('g');h.add_curves([3]*n);h.attributes['position'].data.foreach_set('vector',X.reshape(-1));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([.0017,.0015,.0005],'f4'),n));h.materials.append(fm_);link(bpy.data.objects.new('g',h),parent)
    B=[mat('bb%d'%i,c_,.18,metal=.3,coat=1) for i,c_ in enumerate(('#d81f2a','#1f5fd0','#ffc21f','#ff6f9c'))];lm=mat('fl_','#ffd58a',.4,emit=14);lm.cycles.emission_sampling='NONE'
    for i in range(cnt):
        f=(i+.5)/cnt;x=[p0[j]*(1-f)+p1[j]*f for j in range(3)];x[2]-=sag*4*f*(1-f)
        if i%3==1:ball('b',.028,(x[0],x[1]-.05,x[2]-.05),B[i%4],parent,24)
        else:ball('l',.0085,(x[0]+.01,x[1]-.065,x[2]+.02*math.sin(i*2)),lm,parent,10)
XA=empty('xa',(0,0,0),A);garland((1.7,1.50,2.12),(3.5,1.50,2.12),.13,XA,3600,17,1);garland((-1.3,1.50,2.55),(1.3,1.50,2.55),.10,XA,4200,20,2)
# light: sun through an invisible window (bars seen only by shadow rays)
SUNA=bpy.data.objects.new('sunA',bpy.data.lights.new('sunA','SUN'));col.objects.link(SUNA);SUNA.data.angle=.012;GO=empty('go',(-1.9,-1.4,2.3),A);blkm=mat('blkm','#000000')
for x_,z_,w_,h_ in((0,0,.05,2.2),(0,0,1.6,.05),(0,.55,1.6,.03),(0,-.55,1.6,.03)):b=box('gb',(w_,.02,h_),(x_,0,z_),blkm,GO,0);b.visible_camera=False;b.visible_diffuse=False;b.visible_glossy=False
for s_,w_,h_,x_,z_ in((0,3.4,6,-2.5,0),(0,3.4,6,2.5,0),(0,2,3,0,2.6),(0,2,3,0,-2.6)):b=box('gb',(w_,.02,h_),(x_,0,z_),blkm,GO,0);b.visible_camera=False;b.visible_diffuse=False;b.visible_glossy=False
GO.rotation_euler=(0,0,-.60)
AK=area('ak',(-1.6,-2.2,2.6),(0,.3,.7),40,1.6,'#fff0d6');AF=area('af',(1.9,-1.6,2.0),(0,.2,.7),16,1.4,'#e8eeff');AB_=area('ab',(0,-3.6,2.6),(0,-3.4,0),30,2.2,'#fff3dc')
def day(e=5,c='#ffe7bd',dx=0,dz=0,fill=1.0,cf='#fff0d6'):
    SUNA.data.energy=e;SUNA.data.color=lin(c)[:3];SUNA.rotation_euler=V((.52,.70,-.52)).to_track_quat('-Z','Y').to_euler();GO.location=(-1.35+dx,-1.0,2.10+dz);AK.data.energy=66*fill;AF.data.energy=34*fill;AB_.data.energy=44*fill;AK.data.color=lin(cf)[:3];world('#fff0d8',.62*fill)
def room(mode,end,t,k=1.0):   # 'q' | '61' | 'sock' | 'jumper'
    knit_(t,k);tree(BQ,mode=='q');tree(B61,mode=='61');tree(BS,mode=='sock');SA.o.hide_render=mode in('sock','jumper');SS.o.hide_render=mode!='sock';tree(SCG,mode=='sock');tree(XA,mode in('sock','jumper'));tree(JM,mode=='jumper');tree(TGF,False)
    (SS if mode=='sock' else SA).set(end)
# ================================================================== B cat flap -> garden -> bus stop (x offset 40, the path runs along +x)
CB=setcol('B');B=empty('B',(40,0,0));gr=mat('grs','#4f9a34',.95,bump=.4,scale=30);quad('gd',60,60,gr,B,True).location=(20,0,-.012);RN=np.random.default_rng(5)
def strandsob(X,r,m,parent):
    n,k=X.shape[:2];h=bpy.data.hair_curves.new('s');h.add_curves([k]*n);h.attributes['position'].data.foreach_set('vector',X.reshape(-1).astype('f4'));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array(r,'f4'),n));h.materials.append(m);return link(bpy.data.objects.new('s',h),parent)
n=52000;x=RN.uniform(-.0,4.75,n);y=RN.uniform(.30,1.75,n)*RN.choice([-1,1],n);L=RN.uniform(.035,.085,n);dx,dy=RN.normal(size=n)*.35,RN.normal(size=n)*.35;X=np.stack([np.stack([x,y,0*x],1),np.stack([x+dx*L*.4,y+dy*L*.4,L*.6],1),np.stack([x+dx*L*1.1,y+dy*L*1.1,L],1)],1);strandsob(X,[.0022,.0018,.0004],furmat('grsm','#2f7a22','#8fd04a',.6),B)
stone=[mat('stn%d'%i,c_,.85,bump=.3,scale=40) for i,c_ in enumerate(('#e9dcc2','#dfd0b4','#f1e6d0'))]
for i in range(8):box('pv',(.58,.56,.05),(.33+i*.60,.012*math.sin(i*3),-.012),stone[i%3],B,.012,(0,0,.02*math.sin(i*5)))
# the front door from inside, with the cat flap open
DR=empty('dr',(0,0,0),B);dm=mat('door','#0b7f86',.4,coat=.3);w_,h_=.30,.30
for s in(((-.45-w_/2)/2-.0,.45-w_/2,2.0),((.45+w_/2)/2,.45-w_/2,2.0)):box('d',(.05,s[1],2.0),(0,s[0],1.0),dm,DR,.004)
box('d',(.05,w_,2.0-h_-.03),(0,0,.03+h_+(2.0-h_-.03)/2),dm,DR,.004);box('d',(.05,w_,.03),(0,0,.015),dm,DR,.004)
for yy_,zz_,a,b in((0,.03+h_+.012,w_+.06,.03),(0,.018,w_+.06,.03),(-w_/2-.012,.18,.03,.33),(w_/2+.012,.18,.03,.33)):
    for xx_ in(-.032,.032):box('cf',(.014,a,b),(xx_,yy_,zz_),white,DR,.003)
FLP=empty('flp',(0,0,.03+h_),DR);box('fl',(.008,w_-.02,h_-.01),(0,0,-h_/2),glassm('flg','#dff2ff',1.4,.03),FLP,.003)
hw=mat('hw','#f7dfb0',.9);box('hwl',(.06,3,3),(0,2.0,1.5),hw,B,0);box('hwl',(.06,3,3),(0,-2.0,1.5),hw,B,0);box('hwl',(.06,1.2,1),(0,0,2.5),hw,B,0);HF=box('hf',(3,3,.03),(-1.5,0,-.015),oak,B,0)
ren=mat('ren','#fff0d2',.9,bump=.12,scale=90)   # outside of the house: cream render, window, tiled roof
for a,b,c_,d in((2.45,.10,4.0,1.55),(-2.45,.10,4.0,1.55)):box('hs',(.05,3.9,3.2),(.035,a,1.6),ren,B,0)
box('hs',(.05,1.4,1.12),(.05,0,2.62),ren,B,0);box('df',(.07,1.06,.08),(.05,0,2.05),white,B,.01)
for a in(-.52,.52):box('df',(.07,.08,2.05),(.05,a,1.02),white,B,.01)
for a in(-1.9,1.9):box('wf',(.08,1.1,1.2),(.05,a,1.45),white,B,.01);box('wg',(.09,.96,1.06),(.052,a,1.45),mat('wgl','#5b86a8',.08,coat=1),B,.004);box('wb',(.10,.04,1.06),(.054,a,1.45),white,B,0);box('wb',(.10,.96,.04),(.054,a,1.6),white,B,0);box('wx',(.22,1.1,.18),(.18,a,.76),mat('wbx','#d8432c',.7),B,.01)
rf=mat('roof','#b8452c',.8,bump=.5,scale=16);box('rf',(3.0,9,.08),(-1.1,0,3.62),rf,B,.0,(0,-.62,0));lathe('kn',spl([(0,0),(.018,0),(.018,.02),(.032,.035),(.030,.055),(0,.062)]),brass,(.03,-.33,1.02),B,24).rotation_euler=(0,pi/2,0)
def leaves(name,ell,n,s,cols,parent,seed=1):   # bushes, hedges, trees: thousands of small folded leaves
    R=np.random.default_rng(seed);k=R.integers(0,len(ell),n);C=np.array([e[0] for e in ell]);Q=np.array([e[1] for e in ell]);d=R.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];P=C[k]+d*Q[k]*(R.uniform(.80,1.06,n)[:,None]);u=np.cross(d,R.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None];nn_=d+R.normal(size=(n,3))*.45;v=np.cross(nn_,u);v/=np.linalg.norm(v,axis=1)[:,None];sz=s*R.uniform(.7,1.3,n)[:,None];q=np.stack([P-u*sz,P+v*sz*.5,P+u*sz,P-v*sz*.5],1);me=bpy.data.meshes.new(name);me.from_pydata(q.reshape(-1,3).tolist(),[],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(n)]);o=link(bpy.data.objects.new(name,me),parent)
    for i,c_ in enumerate(cols):me.materials.append(mat(name+str(i),c_,.55,sss=0))
    me.polygons.foreach_set('material_index',R.integers(0,len(cols),n));return o
HG=['#2f7d2c','#3f9636','#57ab3f','#256a26']
for a in(-1,1):
    box('hgb',(4.5,.45,.80),(2.35,a*1.95,.42),mat('hgi','#1f5a20',1),B,.1);leaves('hedge',[((.35+i*.36,a*1.95,.50),(.26,.30,.46)) for i in range(13)],15000,.032,HG,B,3+a)
# gate and picket fence at x = 4.75
for a in(-1,1):
    box('gp',(.10,.10,1.05),(4.78,a*.52,.52),white,B,.008);ball('gb',.062,(4.78,a*.52,1.09),white,B,20)
    for i in range(12):yy_=a*(.66+i*.125);box('pk',(.022,.075,.80),(4.78,yy_,.44),white,B,.004);mesh('pt',[(4.769,yy_-.037,.84),(4.769,yy_+.037,.84),(4.791,yy_+.037,.84),(4.791,yy_-.037,.84),(4.78,yy_,.90)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],white,B,False)
    for z_ in(.28,.66):box('pr',(.03,1.5,.06),(4.80,a*1.35,z_),white,B,.004)
GT=empty('gt',(4.78,.47,-9),B)
for i in range(6):box('pk',(.022,.075,.80),(0,-.09-i*.145,.44),white,GT,.004)
for z_ in(.28,.66):box('pr',(.03,.86,.06),(.02,-.45,z_),white,GT,.004)
# plants that belong to a month
def tulip(x,y,h,c,sd):
    e=empty('tu',(x,y,0),B);r=random.Random(sd);l=r.uniform(-.03,.03);tube('ts',[(0,0,0),(l*.4,0,h*.5),(l,0,h)],.0042,mat('tst','#4d9a3c',.6),e);m=mat('tup'+c,c,.45,sss=.15,sheen=.2)
    for k in range(6):
        a=k*pi/3+(k%2)*.12;rr=.024 if k%2 else .021
        def pf(u,v,a=a,rr=rr):w=(u-.5)*1.5*math.sin(pi*(.08+.86*v))**.7;R_=rr*(math.sin(pi*min(1,.18+.62*v))**.8);return(l+R_*math.cos(a+w),R_*math.sin(a+w),h+.066*v-.004)
        grid('tp',pf,7,8,m,e,None,False)
    for k in range(2):
        a=r.uniform(0,6.3)
        def lf(u,v,a=a):w=(u-.5)*.034*math.sin(pi*(.1+.88*v));q=.018+.07*v*v;return(q*math.cos(a)-w*math.sin(a),q*math.sin(a)+w*math.cos(a),h*.72*v)
        grid('tl',lf,3,8,mat('tlf','#4f9f45',.5),e,None,False)
TU=empty('tu_',(0,0,0),B);r_=random.Random(2)
for i in range(46):tulip(1.45+r_.uniform(0,1.15),r_.choice((-1,1))*r_.uniform(.36,.80),r_.uniform(.24,.36),r_.choice(('#ff3d6e','#ffd21f','#ff8a1f','#ff3d6e','#fff3e6')),i)
def sunflower(x,y,h,s,rz,sd):
    e=empty('sf',(x,y,0),B);tube('ss',[(0,0,0),(.01,.01,h*.5),(0,0,h)],.013,mat('sst','#5a9a3a',.7),e);f=empty('ff',(0,0,h),e);f.rotation_euler=(0,-1.15,rz);lathe('sc',spl([(0,.020),(.05*s,.022),(.072*s,.008),(.070*s,-.01),(0,-.02)]),mat('sfc','#5a3214',.9,bump=1,scale=260),(0,0,0),f,40);R=random.Random(sd)
    for ly in range(2):
        for k in range(17):
            a=(k+ly*.5)*2*pi/17;L_=.105*s*R.uniform(.9,1.1);t_=.10+.22*ly+R.uniform(-.1,.1)
            def pf(u,v,a=a,L_=L_,t_=t_):w=(u-.5)*.052*s*math.sin(pi*(.12+.86*v))**.8;q=.062*s+L_*v;return(q*math.cos(a)-w*math.sin(a),q*math.sin(a)+w*math.cos(a),.004-t_*.10*v*v*s+.01*(1-ly))
            grid('sp',pf,3,6,mat('sfp%d'%(ly),('#ffb60a','#ffcf1f')[ly],.55,sss=.1),f,None,False)
    for k in range(5):
        a=k*2.4;zz_=h*(.25+.13*k)
        def lf(u,v,a=a,zz_=zz_):w=(u-.5)*.20*s*math.sin(pi*(.06+.90*v))**.8;q=.02+.22*s*v;return(q*math.cos(a)-w*math.sin(a),q*math.sin(a)+w*math.cos(a),zz_+.05*math.sin(v*2.6)-.05*v*v)
        grid('sl',lf,4,7,mat('sfl','#4a9438',.6),e,None,False)
for i,(x_,y_,h_,s_) in enumerate(((3.00,-.62,.86,1.0),(3.30,-.78,1.12,1.1),(4.22,-.56,.80,.9),(3.95,-.80,1.05,1.0),(3.20,.62,1.02,1.1),(3.55,.50,.70,.9),(3.85,.72,1.15,1.1),(4.2,.56,.82,.9))):sunflower(x_,y_,h_,s_,pi+(.25 if y_<0 else -.25)*(-1),i)
def stake(png,x,y,z=.34,w=.34,rz=0):
    e=empty('sk',(x,y,0),B);tube('sp',[(0,0,0),(0,0,z)],.010,oakd,e);b=box('sb',(.012,w+.02,w*.515+.02),(0,0,z),cream,e,.004);q=quad('sq',w,w*.515,img('st'+png,png,.6),e);q.location=(-.0072,0,z-w*.257);q.rotation_euler=(0,0,-pi/2);e.rotation_euler=(0,-.10,rz);return e
SM,SAU=stake('s_MAY.png',2.42,.33,.42,.34,-.10),stake('s_AUGUST.png',3.86,-.34,.46,.40,.10)
# the gnome
def gnome(loc,rz):
    e=empty('gn',loc,B);e.rotation_euler=(0,0,rz);bl=mat('gnb','#2f6fe0',.35,coat=.5);lathe('b',spl([(0,0),(.075,0),(.085,.02),(.082,.10),(.060,.17),(.0,.19)]),bl,(0,0,0),e,40);ball('h',(.052,.050,.050),(0,0,.205),skin,e,28);lathe('ht',spl([(.060,0),(.050,.03),(.026,.11),(.008,.17),(0,.178)]),mat('gnh','#e2231a',.35,coat=.5),(0,0,.225),e,36);bm=mat('gbd','#fbfaf5',.7)
    ball('bd',(.044,.030,.060),(0,-.040,.165),bm,e,28);ball('ns',.012,(0,-.056,.205),skin2,e,16)
    for a in(-1,1):ball('ey',.0055,(a*.018,-.047,.218),blk,e,12);ball('bo',(.030,.042,.020),(a*.034,-.03,.016),blk,e,20);ball('ms',(.018,.012,.009),(a*.013,-.058,.192),bm,e,16)
    return e
GN=gnome((2.75,.42,0),-1.25);GNS=scarf(GN,.060,.138,KM,.6,.022,.012,.10,-pi/2,1,1)
# pavement, kerb, road, bus stop, bench
pav=mat('pav','#cfc8bc',.9,bump=.2,scale=50);[box('ps',(.60,.60,.04),(5.18+i*.61,-6+j*.61,-.012),pav,B,.006) for i in range(3) for j in range(20)];box('kb',(.14,40,.10),(6.72,0,-.04),mat('kerb','#b9b2a6',.9),B,.01);quad('rd',5.5,60,mat('road','#5a5f69',.95,bump=.4,scale=120),B,True).location=(9.5,0,-.008)
for j in range(16):quad('rl',.10,1.2,white,B,True).location=(9.4,-16+j*2.2,-.004)
quad('pv2',2.4,60,pav,B,True).location=(13.4,0,.0)
PO=empty('po',(5.42,-.62,0),B);tube('pl',[(0,0,0),(0,0,2.5)],.030,mat('pole','#c8102e',.35,coat=.6),PO);ball('pb',.042,(0,0,2.52),white,PO,20)
fg=empty('fg',(0,.30,1.98),PO);box('fb',(.022,.50,.583),(0,0,0),white,fg,.006)
for a in(-1,1):q=quad('fq',.48,.56,img('fl'+str(a),'flag.png',.4),fg);q.location=(a*.013,0,-.28);q.rotation_euler=(0,0,a*pi/2)
BN=empty('bn',(5.75,.75,0),B);slat=wood_('slat','#b8743a',1.4,.5,.2,pi/2,.6)
for i in range(4):box('sl',(.085,1.55,.032),(-.16+i*.105,0,.44),slat,BN,.006)
for a in(-1,1):
    for x_ in(-.15,.15):tube('bl',[(x_,a*.62,.43),(x_*1.1,a*.62,0)],.020,iron,BN)
    tube('bl',[(-.18,a*.62,.415),(.18,a*.62,.415)],.016,iron,BN)
PSB=empty('psb',(5.55,-1.55,0),B);rm=mat('post','#d3121e',.28,coat=.9);lathe('p',spl([(0,0),(.235,0),(.235,.10),(.215,.13),(.215,1.18),(.245,1.21),(.250,1.27),(.225,1.31),(.12,1.38),(0,1.40)],3),rm,(0,0,0),PSB,64)
def pbx(ang,z,w,h,m,d=.012):b=box('pbx',(d,w,h),(.215*math.cos(ang),.215*math.sin(ang),z),m,PSB,.003);b.rotation_euler=(0,0,ang);return b
# scarves for everybody (Christmas)
SPO=scarf(PO,.030,1.52,KM,2.0,.065,.026,.46,pi*.98,1,1);SPB=scarf(PSB,.215,1.03,KM,3.1,.075,.030,.50,pi*.40,1,-1)
DOG=Dog(B,(5.72,.72,.458));DOG.root.rotation_euler=(0,0,-pi/2);tree(DOG.hat,False);tree(DOG.col,False);SDG=scarf(DOG.root,.098,.395,KM,4.2,.036,.020,.22,-pi/2,1,1);DOG.root.scale=(1.15,)*3
# the bus
BUS=empty('bus',(8.05,0,0),B);bm=mat('busr','#d8121c',.22,coat=1);gl=mat('busg','#2b3d52',.06,coat=1,metal=.2);box('b1',(2.3,8.6,3.7),(0,0,2.22),bm,BUS,.22);box('bs',(2.33,8.2,.14),(0,0,2.18),cream,BUS,.01)
for z_,n_ in((1.55,6),(3.15,7)):
    for i in range(n_):box('bw',(2.34,1.0,.80),(0,-3.5+i*(7.0/(n_-1)),z_),gl,BUS,.05)
for a in(-2.6,2.7):w=lathe('wh',spl([(0,.0),(.30,.0),(.46,.03),(.48,.10),(.48,.24),(0,.24)],2),blk,(-1.20,a,.48),BUS,40);w.rotation_euler=(0,pi/2,0);h=lathe('hb',[(0,-.012),(.22,-.012),(.24,.0)],chrome,(-1.20,a,.48),BUS,30);h.rotation_euler=(0,pi/2,0)
# across the road
BR=[mat('br%d'%i,c_,.9) for i,c_ in enumerate(('#e8795a','#ffd98a','#8fc7e8','#f4a6b8'))]
for i,y_ in enumerate((-21.7,-15.6,-9.5,-3.4,2.7,8.8)):
    i=i%4
    box('ho',(3,5.6,4.6),(19.0,y_,2.3),BR[i],B,0);mesh('ro',[(17.3,y_-2.95,4.6),(17.3,y_+2.95,4.6),(19.4,y_+2.95,6.6),(19.4,y_-2.95,6.6)],[(0,1,2,3)],rf,B,False);box('do',(.1,.9,2.0),(17.46,y_+1.2,1.0),[dm,rm,white,BR[2]][i],B,.02)
    for a,z_ in((-1.3,1.4),(-1.3,3.5),(1.3,3.5)):box('wf',(.1,1.3,1.2),(17.47,y_+a,z_),white,B,.01);box('wg',(.1,1.1,1.0),(17.44,y_+a,z_),mat('wgl','#5b86a8'),B,.01)
leaves('hedge',[((15.4,-13+i*.9,.45),(.35,.6,.55)) for i in range(30)],9000,.09,HG,B,9)
for i,(x_,y_,h_) in enumerate(((16.2,-6.4,3.6),(16.4,5.9,4.2),(15.9,12.0,3.8),(-1.2,-6.2,4.6),(3.6,-9.0,3.6),(15.8,-17,4.4),(4.2,-15,4.6))):tube('tr',[(x_,y_,0),(x_,y_+.1,h_)],.14,oakd,B,rad=[1.3,.6]);leaves('tree',[((x_+.5*math.cos(k*2.1),y_+.7*math.sin(k*2.1),h_+.2*k-.2),(.95,1.0,.85)) for k in range(5)],9000,.085,['#4f9f3c','#6cb944','#3c8634'],B,20+i)
for y_,c_ in((-12.5,BR[2]),(-19.5,BR[3])):box('ho',(3,5.6,4.4),(-.3,y_,2.2),c_,B,0);mesh('ro',[(1.4,y_-2.95,4.4),(1.4,y_+2.95,4.4),(-.7,y_+2.95,6.4),(-.7,y_-2.95,6.4)],[(0,1,2,3)],rf,B,False);mesh('rg',[(1.2,y_+2.8,4.4),(-1.8,y_+2.8,4.4),(-.7,y_+2.8,6.35)],[(0,1,2)],c_,B,False)
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(q) for q in list(nt.nodes)];em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs[0],em.inputs[0]);nt.links.new(em.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE';rp.color_ramp.elements[0].color=lin('#dff2ff');rp.color_ramp.elements[1].color=lin('#3f9cf0');rp.color_ramp.elements[1].position=.45;em.inputs[1].default_value=1.15
for y_ in(70,-70):box('sky',(100,.1,60),(8,y_,29),sky,B,0).visible_shadow=False
for x_ in(45,-30):box('sky',(.1,140,60),(x_,0,29),sky,B,0).visible_shadow=False
cl=mat('cloud','#ffffff',1,emit=1.25);cl.cycles.emission_sampling='NONE'
for i,(y_,z_,s_) in enumerate(((-13,16,1.0),(6,21,1.3),(19,13,.9),(-3,27,.9))):[ball('cl',(1.2,2.6*s_*(1-.18*abs(k)),1.25*s_*(1-.25*abs(k))),(42,y_+k*2.1*s_,z_+.25*(k%2)),cl,B,20) for k in range(-2,3)]
SUNB=bpy.data.objects.new('sunB',bpy.data.lights.new('sunB','SUN'));col.objects.link(SUNB);SUNB.data.angle=.02
BKL=area('bkl',(38.2,-.6,1.2),(39.9,0,.3),14,.8,'#ffe3b0')
def out(e=5.0,c='#ffe9c4',d=(.28,.55,-.62),amb=.95):SUNB.data.energy=e;SUNB.data.color=lin(c)[:3];SUNB.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();world('#bfe0ff',amb)
PB=Path([(-11,0,.036),(-8,0,.036),(-4,0,.036),(-1.2,0,.036),(-.30,0,.060),(0,0,.075),(.35,.0,.055),(1.0,.10,.052),(1.8,-.10,.052),(2.6,.10,.052),(3.4,-.10,.052),(4.2,.08,.052),(4.8,.02,.050),(5.14,.02,.056),(5.36,.05,.17),(5.47,.08,.42),(5.60,.16,.512),(5.72,.38,.500),(5.75,.75,.494),(5.76,1.15,.494),(5.77,1.5,.494)]);SBL=Sleeve(B,PB,PB.L-2.0);S0=float(np.interp(0,PB.q[:,0],PB.l));print('PB',PB.L,'door at',S0)
TGL=empty('tgl',(5.985,.74,.170),B);TGL.scale=(1.6,)*3;q=quad('q',.30,.21,img('tl','t_long.png',.7),TGL);TGL.rotation_euler=(0,.05,pi/2);tube('ts',[(-.123,-.004,.105),(-.10,.012,.20),(-.02,.10,.262),(.08,.18,.27)],.0025,mat('twine','#d8232f',.7),TGL)
XB=empty('xb',(0,0,0),B)
def street(xmas=False,tag=False,cat=None):
    for o in(GNS,SPO,SPB,SDG):tree(o,xmas)
    for k in(DOG.body,DOG.head,DOG.tail):tree(k,xmas)
    for o in B.children:
        if o.name.startswith(('tu','sf')):tree(o,not xmas)
    tree(SM,not xmas);tree(SAU,not xmas);tree(TGL,tag);tree(DOG.hat,False);SBL.o.hide_render=xmas
# ================================================================== C the phone, lying on the sleeve on the bench
CC=setcol('C');Co=empty('C',(60,0,0));[box('sl',(.105,1.6,.03),(-.24+i*.118,0,-.052),slat,Co,.008) for i in range(5)];pc=Path([(0,-.6,0),(.004,-.2,0),(-.004,.2,0),(0,.62,0)],400);SC_=Sleeve(Co,pc,pc.L,KM,.105,.036,96,.010,.36,False,6);SC_.set(pc.L,.5)
PC,SCR=phone(['gd0','gd1','gd2','st0','st1','st2','chat0','chat1','chat2'],Co);PCZ=.036;PC.location=(0,0,PCZ)
SUNC=bpy.data.objects.new('sunC',bpy.data.lights.new('sunC','SUN'));col.objects.link(SUNC);SUNC.data.angle=.05;SUNC.data.energy=2.6;SUNC.data.color=lin('#ffe2b0')[:3];SUNC.rotation_euler=V((.7,-.35,-.62)).to_track_quat('-Z','Y').to_euler()
area('c1',(59.5,.5,.7),(60,0,0),5,.4,'#e6f0ff')
# ================================================================== D my table at seven: denim sleeve, tape measure, lamp
CD=setcol('D');D=empty('D',(80,0,0));tb=wood_('tabl','#f2688f',1.3,.45,.25,pi/2,.86);[box('tb',(.23,3,.03),(-.92+i*.235,0,-.015),tb,D,.003) for i in range(9)]
den_=mat('denim','#5c92dc',.9,bump=.6,scale=700);dseam=mat('dseam','#e89a3c',.8)
def dn(u,v):
    a=2*pi*u;y_=-.50+1.19*v;k=min(1,max(0,(y_-.05)/.64));w=.105-.036*k+.35*max(0,(.05-y_)/.5)**1.4+.004*math.sin(y_*37);h=.030*(1+.18*math.sin(y_*48+a)+.12*math.sin(y_*89+2*a));return(-.125+w*math.copysign(abs(math.cos(a))**.8,math.cos(a))+.012*math.sin(k*3),y_,.030+h*math.copysign(abs(math.sin(a))**.85,math.sin(a)))
JK=empty('jk',(0,0,0),D);grid('dn',dn,72,240,den_,JK);grid('dc',lambda u,v:(-.113+.075*math.copysign(abs(math.cos(2*pi*u))**.7,math.cos(2*pi*u)),.652+.068*v,.032+.029*math.copysign(abs(math.sin(2*pi*u))**.8,math.sin(2*pi*u))),72,8,mat('denim2','#4a7fca',.9,bump=.6,scale=700),JK)
tube('se2',[(-.228+i*.0206,.05-.0009*(i-5)**2,.066-.0006*abs(i-5)**2.4*.35) for i in range(11)],.0018,dseam,JK)
for y_ in(.657,.714):tube('se',[(-.180+i*.0135,y_,.0625-.004*abs(i-5)**1.2*.3) for i in range(11)],.0013,dseam,JK)
lathe('bt',spl([(0,.006),(.007,.006),(.009,.003),(.009,0)]),mat('cop','#c9793c',.3,metal=1),(-.092,.686,.061),JK,24)
MTM=knitm('mtm',c='#e2262e')
def mitt(u,v):
    a=2*pi*u;q=v;w=(.040+.016*math.sin(pi*min(1,q*1.05)))*math.sqrt(max(0,1-max(0,(q-.55)/.45)**2.6));h=(.024+.008*math.sin(pi*min(1,q)))*math.sqrt(max(0,1-max(0,(q-.55)/.45)**2.6));return(-.110+w*math.cos(a),.700+.185*q,.034+h*math.sin(a))
kuv(grid('mt',mitt,60,40,MTM,JK),4,3)
def thumb(u,v):
    a=2*pi*u;k=math.sqrt(max(0,1-max(0,(v-.5)/.5)**2.4));c=V((-.068,.745,.030))+V((.045,.055,.0))*v;t=V((.63,.77,0));n=V((.77,-.63,0));return tuple(c+n*(.018*k*math.cos(a))+V((0,0,1))*(.017*k*math.sin(a)))
kuv(grid('mt2',thumb,40,24,MTM,JK),2,1.4)
TPM=img('tapei','tape.png',.35);TL=.80
def tapef(u,v,L_):y_=L_*v;x_=(u-.5)*.032;return(x_,y_,.0035+.0035*(2*(u-.5))**2)
TP_=[grid('tp',lambda u,v:tapef(u,v,TL),6,60,TPM,D,None,False)];TPE=empty('tpe',(.035,.055,0),D);TP_[0].parent=TPE
hook=box('hk',(.036,.003,.022),(0,0,.004),chrome,TPE,.001)
def tape(cm):   # the hook end stands at `cm`; numbers count from the case
    L_=cm/100;me=TP_[0].data
    for j in range(61):
        for i in range(7):x_,y_,z_=tapef(i/6,j/60,max(L_,.001));me.vertices[j*7+i].co=(x_,y_,z_)
    l=me.uv_layers[0]
    for q in me.loops:j=q.vertex_index//7;l.data[q.index].uv=((q.vertex_index%7)/6,j/60*max(L_,.001)/TL)
    me.update();hook.location=(0,L_+.001,.004)
CS=empty('cs',(.035,.012,0),D);ym=mat('tcase','#ffb800',.35,coat=.6);box('c',(.050,.088,.080),(0,-.002,.040),ym,CS,.012);box('c2',(.052,.060,.052),(0,-.004,.041),mat('tc2','#17181b',.5),CS,.012);lathe('c3',spl([(0,.004),(.019,.004),(.021,0)]),ym,(.026,-.004,.041),CS,32).rotation_euler=(0,pi/2,0)
PD=empty('pd',(.0,-.02,0),D);p2,SCD=phone(['lock0','lock'],PD);p2.location=(0,-.24,0)
LD=area('d1',(80.35,.55,.75),(80,.1,0),9,.22,'#ffc27a');LD2=area('d2',(79.4,-.5,.8),(80,0,0),3.5,.5,'#8fa6ff')
