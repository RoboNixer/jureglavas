# ================================================================== B the park
CB=setcol('B');P_=empty('P',(40,0,0));random.seed(9)
snm=mat('sno','#eef3fb',.7,sss=.12,bump=.35,scale=55);snd=mat('snd','#e6edf8',.8)
PWX=[]   # paw prints that run away
for i in range(26):
    a=i/25;x=.10+1.9*a**1.6;y=.05+4.6*a;PWX.append((x+(.075 if i%2 else -.075)*(1-.4*a),y,math.atan2(1.9*1.6*max(a,.02)**.6,4.6)))
def h_s(x,y,pr=False):
    x0=x;d=abs(x-.10*math.sin(y*.5))/.95;h=.10*sm((d-.75)/.6)+.030*nn(x,y,.9)+.016*nn(x,y,3)+.005*nn(x,y,11)*(1+d)
    if pr:
        for px,py,r in PWX:
            dx,dy=x-px,y-py
            if dx*dx+dy*dy<.03:
                c_,s_=math.cos(r),math.sin(r);u=(dx*c_-dy*s_)/1.45;v=(dx*s_+dy*c_)/1.45
                for ax,ay,ar in((0,-.012,.030),(-.028,.020,.013),(-.010,.034,.013),(.012,.034,.013),(.030,.020,.013)):h-=.058*math.exp(-(((u-ax)**2+(v-ay)**2)/ar**2)**2)
    return h
def den(u,v):return -2.6+10.6*v**1.5
GRD=empty('gr',(0,0,0),P_);GRP=empty('grp',(0,0,0),P_)
grid('g',lambda u,v:((u-.5)*6,den(u,v),h_s((u-.5)*6,den(u,v))),150,170,snm,GRD);grid('g',lambda u,v:((u-.5)*6,den(u,v),h_s((u-.5)*6,den(u,v),True)),420,420,snm,GRP)
grid('g2',lambda u,v:((u-.5)*60,7.3+v*30,-.06+.16*sm(v*9)+.12*nn((u-.5)*60,v*30,.5)*sm(v*9)),60,30,snd,P_)
for k in(-1,1):grid('g3',lambda u,v,k=k:(k*(2.95+u*20),-3+v*11.5,.10+.10*nn(u*20,v*11,.8)),30,30,snd,P_)
def firtree(seed):   # a real-looking fir: 260 drooping branches full of needles, all strands, snow on the tips
    R=np.random.default_rng(seed);cv=[]
    for i in range(330):
        u=(i+R.random())/330;u=u**1.25*.97;z=.10+.90*u;L=(1-u)*.30*R.uniform(.72,1.1)+.012;a=i*2.39996+R.normal()*.2;d=np.array([math.cos(a),math.sin(a),0]);s_=np.array([-d[1],d[0],0]);pt=lambda q:d*L*q+np.array([0,0,z-L*.42*q*q+L*.10*q]);cv.append([pt(q) for q in(0,.33,.66,1)]);m=int(9+L*52)
        for k in range(m):q=.18+.82*(k+R.random())/m;p=pt(q);l=.050*(1-.35*q)*R.uniform(.7,1.2);v=s_*(1 if k%2 else -1)*.8+d*.65+np.array([0,0,R.uniform(-.45,.25)]);v/=np.linalg.norm(v);cv.append([p,p+v*l*.33,p+v*l*.66-np.array([0,0,.004]),p+v*l-np.array([0,0,.010])])
    for k in range(170):
        z=.90+.17*R.random();a=R.random()*6.28;v=np.array([math.cos(a)*.8,math.sin(a)*.8,.75]);v/=np.linalg.norm(v);l=.012+.30*max(0,1.07-z);p=np.array([0,0,z]);cv.append([p,p+v*l*.33,p+v*l*.66,p+v*l])
    X=np.array(cv,'f4');h=bpy.data.hair_curves.new('fir');h.add_curves([4]*len(X));h.attributes['position'].data.foreach_set('vector',X.reshape(-1));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array([.0040,.0036,.0030,.0012],'f4'),len(X)));h.materials.append(FM);return h
FM=furmat('firm','#143a2c','#dfe9f2',.8);next(q for q in FM.node_tree.nodes if q.type=='VALTORGB').color_ramp.elements[0].position=.30;trm=mat('trm','#3a2a22',.9);FT_=[firtree(1),firtree(2)]
for i,(x,y,H) in enumerate(((-2.7,6.0,3.6),(-4.4,9.0,5.6),(-2.4,12.0,4.6),(3.5,8.3,4.6),(2.7,13.0,5.0),(5.0,11.5,6.4),(-5.8,13.5,6.6),(6.6,15.5,6.6),(-3.9,16.5,5.6),(1.6,18,4.3))):o=bpy.data.objects.new('fir',FT_[i%2]);link(o,P_);o.location=(x,y,0);o.scale=(H*1.12,H*1.12,H);o.rotation_euler=(0,0,i*1.3);tube('tr',[(x,y,0),(x,y,H*.9)],.05,trm,P_,rad=[1.4,.2])
# iron lamp by the path
irn=mat('irn','#1b2230',.4,metal=.6);LX,LY=1.18,3.4;tube('pp',[(LX,LY,0),(LX,LY,1.2),(LX,LY,2.42)],.034,irn,P_,rad=[1.5,1,.85]);lathe('ph',[(.05,0),(.13,.05),(.13,.07),(.0,.20)],irn,(LX,LY,2.72),P_,8);LGB=emi('lgb','#ffc474',8);lathe('pg',[(.045,0),(.095,.26),(0,.26)],LGB,(LX,LY,2.46),P_,8);lathe('psn',[(.13,.075),(.09,.12),(0,.225)],snd,(LX,LY,2.72),P_,8)
l=bpy.data.lights.new('lampb','POINT');l.shadow_soft_size=.09;l.color=lin('#ffb765')[:3];LB=bpy.data.objects.new('lampb',l);col.objects.link(LB);LB.location=(40+LX-.16,LY-.18,2.50)
# far houses with lit windows
hwm=mat('hwm','#5c4a5e',.9);hwl=emi('hwl','#ffb04a',3.4)
for x,y,w_,h_ in((-7.5,23,4,3.4),(-2.2,25,3.4,3.0),(3.0,24,3.8,3.6),(8.2,25,4,3.2)):
    box('ho',(w_,2,h_),(x,y,h_/2),hwm,P_,0);mesh('ro',[(x-w_/2-.2,y-1.1,h_),(x+w_/2+.2,y-1.1,h_),(x+w_/2+.2,y+.3,h_+1.5),(x-w_/2-.2,y+.3,h_+1.5)],[(0,1,2,3)],snd,P_,False)
    for i in range(3):
        for j in range(2):
            if (i*3+j*5+int(x))%4:box('wi',(.55,.02,.7),(x-w_/3+i*w_/3,y-1.02,.9+j*1.35),hwl,P_,0)
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];sem=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],sem.inputs['Color']);nt.links.new(sem.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE'
box('sky',(130,.05,100),(0,42,45),sky,P_,0).visible_shadow=False;rp.color_ramp.elements[0].position=.05;rp.color_ramp.elements[1].position=.30;e3=rp.color_ramp.elements.new(.125)
sul=bpy.data.lights.new('sunb','SUN');sul.angle=.03;sul.color=lin('#ff9f4a')[:3];SULo=bpy.data.objects.new('sunb',sul);col.objects.link(SULo);SULo.rotation_euler=V((1.0,-.95,-.42)).to_track_quat('-Z','Y').to_euler()
SUb=area('sub',(33,12,3.2),(40,.5,.3),0,1.2,'#ffb060');SKb=area('skb',(38.5,-4,6),(40,1.5,0),200,6,'#9fc0ff');STM=emi('stm','#ffffff',4);STR=empty('str',(0,0,0),P_)
for i in range(60):ball('st',random.uniform(.03,.07),(random.uniform(-26,26),40,random.uniform(7,34)),STM,STR,6)
def cmix(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))
KH=[(0,('#ffa742','#ffb27a','#7f9fe0'),1.05,1500,'#ff9d4a',210,'#a9c4ff',.42,'#9ab4e8',0,0),(1,('#ff7a4a','#c96a9a','#3c4fae'),.80,250,'#ff6a4a',150,'#7f98ee',.34,'#6f80d8',.6,0),(2,('#3b3f9a','#232c7c','#0c1446'),.62,0,'#ff6a4a',85,'#5d78e8',.26,'#3a4cac',1,1)]
def park(u,flash=None,lamp=None):   # u 0 = golden afternoon, 1 = sunset, 2 = night
    i=min(1,int(u));f=u-i;A,B=KH[i],KH[i+1]
    for el,x,y in zip((rp.color_ramp.elements[0],rp.color_ramp.elements[1],rp.color_ramp.elements[2]),A[1],B[1]):el.color=cmix(x,y,f)
    mx=lambda j:A[j]+(B[j]-A[j])*f
    sem.inputs[1].default_value=mx(2);SUb.data.energy=mx(3);SUb.data.color=cmix(A[4],B[4],f)[:3];SKb.data.energy=mx(5);SKb.data.color=cmix(A[6],B[6],f)[:3];bg.inputs[1].default_value=mx(7);bg.inputs[0].default_value=cmix(A[8],B[8],f)
    sul.energy=7.5*max(0,1-u/.9);sul.color=lin('#ff9f4a')[:3]
    k=mx(9) if lamp is None else lamp;LB.data.energy=105*k;B_(LGB,'Emission Strength').default_value=.25+8*k;B_(hwl,'Emission Strength').default_value=.5+3.2*mx(9);tree(STR,u>1.6)
# rockets
FL=bpy.data.lights.new('fwl','POINT');FL.shadow_soft_size=1.0;FLo=bpy.data.objects.new('fwl',FL);col.objects.link(FLo);FLo.location=(40,6,8)
class Burst:
    def __init__(s,at,c,size=3.2,n=70,seed=0,c2=None):
        s.at=V(at);s.c=c;s.R=np.random.default_rng(seed);d=s.R.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];s.d=d*s.R.uniform(.82,1.05,n)[:,None]*size;s.n=n;m=bpy.data.materials.new('fw');m.use_nodes=True;s.m=m;B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Emission Color').default_value=lin(c);m.cycles.emission_sampling='NONE'
        cu=bpy.data.curves.new('bu','CURVE');cu.dimensions='3D';cu.bevel_depth=.045;cu.bevel_resolution=0;s.cu=cu
        for i in range(n):q=cu.splines.new('POLY');q.points.add(3)
        s.o=link(bpy.data.objects.new('bu',cu),P_,m);cu2=bpy.data.curves.new('tr','CURVE');cu2.dimensions='3D';cu2.bevel_depth=.05;cu2.bevel_resolution=0;q=cu2.splines.new('POLY');q.points.add(5);s.tr=link(bpy.data.objects.new('tr',cu2),P_,m);s.set(-9)
    def set(s,age,rise=.7):
        s.tr.hide_render=not(-rise<age<.02);s.o.hide_render=not(0<=age<1.7)
        if -rise<age<.02:
            u=1+age/rise
            for i,p in enumerate(s.tr.data.splines[0].points):v=min(1,max(0,u-.16*(1-i/5)));p.co=(s.at.x+.15*math.sin(v*7),s.at.y,1.0+(s.at.z-1.0)*(1-(1-v)**1.7),1);p.radius=.15+.85*i/5
            B_(s.m,'Emission Strength').default_value=6;return 0
        if 0<=age<1.7:
            f=lambda a:1-math.exp(-3.2*max(0,a))
            for i,q in enumerate(s.cu.splines):
                for j,p in enumerate(q.points):a=age-.20*(1-j/3)*min(1,age*4);x=s.at+V(s.d[i])*f(a);p.co=(x.x,x.y,x.z-.9*a*a,1);p.radius=(.15+.85*j/3)*(1-.55*age/1.7)
            k=max(0,1-age/1.7)**1.1;B_(s.m,'Emission Strength').default_value=11*k*(.75+.5*s.R.random() if age>.7 else 1);return k
        return 0
BU=[Burst((-.9,17,6.9),'#ff3f8e',3.4,80,1),Burst((2.6,20,10.2),'#ffc23a',3.8,90,2),Burst((-4.2,21,11.2),'#49c0ff',3.4,80,3),Burst((1.0,18,11.0),'#8dff6a',2.8,70,4),Burst((4.8,22,8.4),'#ff6a3a',3.0,70,5),Burst((-1.8,19,12.4),'#ffe9b0',4.4,110,6)]
def fire(ages):   # {i: age}
    c=np.zeros(3);
    for i,b in enumerate(BU):k=b.set(ages.get(i,-9));c+=np.array(lin(b.c)[:3])*k
    m=c.max();FL.energy=2700*m;FL.color=tuple(c/m) if m>1e-4 else (1,1,1)
# lead, collar on the snow
DGB=Dog(P_,(.05,.35,.02));ldm=mat('ld','#d8232f',.55,bump=.5,scale=260);LEAD=tube('lead',[(0,0,0)]*9,.0062,ldm,P_);CLP=empty('clp',(0,0,0),P_);tube('cl',[(0,0,0),(0,-.012,.004),(0,-.034,.012)],.0055,BRS(),CLP);HND=tube('hnd',[(0,0,0)]*10,.0095,ldm,P_,cyc=True)
def lead(a,b,sag=.12):   # a = the dog's collar, b = my hand (P_ coordinates)
    a,b=V(a),V(b);d=(b-a).normalized();CLP.location=a;CLP.rotation_euler=(math.asin(d.z)*-1,0,math.atan2(d.y,d.x)+pi/2);c_=a+d*.036
    setpts(LEAD,[c_.lerp(b,i/8)+V((0,0,-4*sag*(i/8)*(1-i/8))) for i in range(9)]);setpts(HND,[b+V((.045*math.sin(i*.628)*.7,-.075*(1-math.cos(i*.628)),.05*(1-math.cos(i*.628)))) for i in range(10)])
CLR=empty('clr',(0,0,0),P_);cwm=mat('colr','#d8232f')
def strap():
    v=[];N=60
    for i in range(N+1):
        a=.35+(2*pi-.55)*i/N;r=.098+.010*math.sin(a*2+1);z=.013+.006*math.sin(a*1.5)
        for q in((-.0018,-.011),(.0018,-.011),(.0018,.011),(-.0018,.011)):v.append(((r+q[0]+.004*q[1]/.011*math.sin(a))*math.cos(a)*1.12,(r+q[0])*math.sin(a)*.86,z+q[1]-.004))
    return mesh('st',v,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(N) for j in range(4)]+[(0,1,2,3),(N*4,N*4+3,N*4+2,N*4+1)],cwm,CLR,False)
strap();box('bk',(.012,.004,.030),(.112,.030,.014),BRS(),CLR,.0015,(0,0,.35));box('bk',(.010,.006,.026),(.103,-.022,.012),mat('bkb','#15171c',.4),CLR,.002,(0,0,-.2))
def tag(parent,loc,rot,k=1):   # a brass bone with his name
    e=empty('tag',loc,parent);e.rotation_euler=rot;e.scale=(k,k,k);P=[]
    for i in range(80):
        a=2*pi*i/80;x,y=.021*math.cos(a),.0085*math.sin(a);P.append((x,y))
    from shapely.geometry import Point,box as bx;from shapely.ops import unary_union
    g=unary_union([bx(-.017,-.0068,.017,.0068)]+[Point(sx*.0180,sy*.0062).buffer(.0076,24) for sx in(-1,1) for sy in(-1,1)]).buffer(.0015).buffer(-.0015);R=list(g.exterior.coords)[:-1];n=len(R);mesh('bn',[(x,y,0) for x,y in R]+[(x,y,.0016) for x,y in R],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],BRS(),e,False)
    c=bpy.data.curves.new('tx','FONT');c.body='BISCUIT';c.font=bpy.data.fonts.load(FONT);c.size=.0098;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.0002;o=link(bpy.data.objects.new('tx',c),e,mat('eng','#3a2208',.6));o.location=(0,0,.0017);tube('jr',[(.0052*math.cos(a),.0145+.0052*math.sin(a),.0008+.002*math.sin(a)) for a in np.linspace(0,2*pi,9)[:-1]],.0009,BRS(),e,cyc=True);return e
import glob;FONT=[p for p in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Bold' in p and 'Italic' not in p and ('Inter' in p or 'DejaVuSans-' in p or 'Liberation' in p)][0]
TAG=tag(CLR,(.012,-.112,.012),(.35,0,.12),1.25)
# bench with my phone and a torch
BN=empty('bn',(6.0,1.0,0),P_);wd=mat('bwd','#8a5836',.6,bump=.3,scale=14,kind='wood',c2='#6e4328')
for i in range(5):box('bs',(1.7,.085,.032),(0,i*.105,.45),wd,BN,.005)
for i in range(3):box('bb',(1.7,.030,.085),(0,.50+.03*i,.62+.13*i),wd,BN,.005)
grid('bsn',lambda u,v:((u-.5)*1.7,-.03+.50*v,.468+max(0,.034+.030*nn(u*1.7,v*.5,6)-.09*math.exp(-(((u-.5)*1.7/.13)**2+((-.03+.5*v-.17)/.15)**2)))),120,50,snm,BN)
def screenm(png,g=1.3):
    m=imgmat('m_'+png,I(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names,parent,c='#0c0d10'):
    e=empty('mob',(0,0,0),parent);box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk'+c,c,.15,coat=.8),e,.006);R={}
    for q in names:o=quad('ms',.071,.153,screenm(q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
P2,SC2=phone(['ben'],BN);P2.location=(0,.17,.474);P2.rotation_euler=(.0,0,.06)
TRC=empty('trc',(.118,.150,.500),BN);TRC.rotation_euler=(0,pi/2,1.75);lathe('t',[(0,0),(.016,0),(.017,.006),(.017,.105),(.026,.125),(.027,.155),(.024,.157)],mat('trcm','#f2b91d',.35,coat=.4),(0,0,0),TRC,28);lathe('tl',[(0,.152),(.0235,.152)],emi('trl','#fff0c8',12),(0,0,0),TRC,24)
sl=bpy.data.lights.new('spt','SPOT');sl.energy=5;sl.spot_size=1.1;sl.spot_blend=.6;sl.color=lin('#ffdf9a')[:3];sl.shadow_soft_size=.02;SPT=bpy.data.objects.new('spt',sl);col.objects.link(SPT);SPT.location=(46.118,1.31,.53);SPT.rotation_euler=(V((-.2,1,-.18))).to_track_quat('-Z','Y').to_euler()
glv=mat('glv','#2f7f8f',.95,sheen=.6,bump=.9,scale=120,kind='knit',c2='#276d7c');GL=empty('gl',(-.112,.090,.486),BN);GL.rotation_euler=(0,0,.5);ball('g',1,(0,0,.012),glv,GL,32,lambda d:(d[0]*.040,d[1]*.058,d[2]*.018));tube('gt',[(.030,-.01,.010),(.052,.02,.012),(.055,.042,.012)],.013,glv,GL)
for i in range(4):tube('gf',[(-.030+.020*i,.04,.012),(-.033+.022*i,.075,.013),(-.034+.023*i,.100+.010*(i in(1,2)),.012)],.0115,glv,GL)
tube('gc',[(0,-.050,.012),(0,-.085,.014)],.036,mat('glc','#f1e4c8',.95,bump=.9,scale=120,kind='knit',c2='#e2d2b0'),GL).scale=(1,1,.5)
BLt=area('blt',(45.4,.3,1.6),(46,1.17,.47),14,.5,'#6f92ff')
# ================================================================== C the hall table
CC=setcol('C');C_=empty('C',(60,0,0));tbm=mat('tbl','#f0dfc4',.4,bump=.06,scale=7,kind='wood',c2='#e6d2b2',coat=.25)
for i in range(-5,6):box('bd',(.115,1.6,.03),(i*.118,.2,-.0155),tbm,C_,.002)
P3,SC3=phone(['chat1','chat2','lock'],C_);P3.location=(0,0,.002)
ln=[];
for i in range(150):a=i*.33;r=.050+.0125*(a/6.283)*.55;ln.append((.118+r*math.cos(a)*.62,.095+r*math.sin(a)*.62,.006+.0045*(i%19==0)+.00012*i))
tube('ldc',ln[:110],.0056,ldm,C_);tube('lde',[ln[109],(.16,-.02,.006),(.115,-.105,.006),(.10,-.17,.006),(.13,-.30,.006)],.0056,ldm,C_)
CL2=empty('cl2',(-.125,.135,0),C_)
for o in list(CLR.children):
    if o.type=='MESH':q=bpy.data.objects.new('c2',o.data);link(q,CL2);q.location=o.location;q.rotation_euler=o.rotation_euler;[setattr(q.modifiers.new('b','BEVEL'),'width',.0015) if o.modifiers else None]
CL2.scale=(.85,.85,.85);TG2=tag(CL2,(.045,-.122,.004),(.0,0,-.15),1.35)
bsm=mat('bsc','#c98842',.8,bump=.5,scale=120,c2='#b57434')
def bone(parent,loc,rz,k=1):
    from shapely.geometry import Point,box as bx;from shapely.ops import unary_union
    g=unary_union([bx(-.017,-.0068,.017,.0068)]+[Point(sx*.0190,sy*.0070).buffer(.0088,20) for sx in(-1,1) for sy in(-1,1)]).buffer(.002).buffer(-.002);R=list(g.exterior.coords)[:-1];n=len(R);o=mesh('bi',[(x,y,0) for x,y in R]+[(x,y,.008) for x,y in R],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],bsm,parent,False);q=o.modifiers.new('b','BEVEL');q.width=.002;q.segments=3;q.limit_method='ANGLE';o.location=loc;o.rotation_euler=(0,0,rz);o.scale=(k,k,k)
for x,y,r in((-.085,-.095,.5),(-.115,-.045,-.8),(-.075,-.150,-.25),(.085,-.03,1.1)):bone(C_,(x,y,0),r,1.0)
C1=area('c1',(59.5,.5,.7),(60,0,0),7,.35,'#fff0d8');C2=area('c2',(60.6,-.4,.6),(60,0,0),2.2,.6,'#bcd2ff')
dl=bpy.data.lights.new('dfl','SPOT');dl.spot_size=.36;dl.spot_blend=1.0;dl.shadow_soft_size=.10;dl.color=lin('#ffd2a0')[:3];DFL=bpy.data.objects.new('dfl',dl);CB.objects.link(DFL);_c=bpy.data.collections.new('dfl');[_c.objects.link(o) for o in DGB.root.children_recursive if o.type!='EMPTY'];DFL.light_linking.receiver_collection=_c;DFL.location=(39.62,-2.2,1.9);DFL.rotation_euler=(V((40.05,.35,.42))-DFL.location).to_track_quat('-Z','Y').to_euler();dl.energy=0
