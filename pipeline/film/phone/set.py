exec(open('pup.py').read().split('class Pup')[0])
import os,sys
pi=math.pi
TMP=empty('T')
wood=mat('wood','#7a4a29',.34,bump=.06,scale=3.2,kind='wood',c2='#653a1e',coat=.3)
wd=mat('wd2','#7b4d2b',.5,bump=.3,scale=14,kind='wood',c2='#5c371d')
wall=mat('wallp','#c9b48f',.92,bump=.25,scale=90)
def lathe(n,prof,m,loc,parent=None,N=48):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
# room
box('floor',(8,8,.1),(0,0,-.05),wd,None,0);box('w1',(1.55,.12,3),(-1.475,1.25,1.5),wall,None,0);box('w2',(1.55,.12,3),(1.475,1.25,1.5),wall,None,0);box('w3',(1.4,.12,1.0),(0,1.25,.45),wall,None,0);box('w4',(1.4,.12,.7),(0,1.25,2.75),wall,None,0)
flo=mat('flw','#b0755f',.9);lea=mat('lfw','#8d9468',.9);random.seed(2)
for i in range(130):   # wallpaper flowers
    x=random.choice((-1,1))*random.uniform(.82,2.1);z=random.uniform(1,2.95)
    for k in range(4):ball('w',(.011,.002,.011),(x+.011*math.cos(k*1.57),1.188,z+.011*math.sin(k*1.57)),flo,None,8)
    ball('w',(.02,.002,.006),(x+.02,1.188,z-.02),lea,None,8)
box('wains',(6,.03,1.0),(0,1.18,.42),mat('wains','#7f8f7d',.6,bump=.1),None,0)
box('rail',(6,.05,.05),(0,1.17,.94),mat('white','#efe8d8',.5),None,.01)
for i in range(24):box('pn',(.012,.035,.9),(-2.3+i*.2,1.178,.42),mat('wainsd','#6f7f6e',.7),None,0)
wh=mat('white','#efe8d8',.5)
for x in(-.70,.70):box('f',(.08,.16,1.55),(x,1.2,1.68),wh,None,.008)
for z in(.95,2.42):box('f',(1.48,.16,.08),(0,1.2,z),wh,None,.008)
box('sill',(1.6,.28,.04),(0,1.10,.935),wh,None,.01);box('mv',(.035,.05,1.45),(0,1.22,1.68),wh,None,.005);box('mh',(1.36,.05,.035),(0,1.22,1.80),wh,None,.005)
cur=mat('cur','#efe6d2',.95,sss=.0,sheen=.3)
for s in(-1,1):
    v=[];f=[];N=60;M=14
    for a in range(M+1):
        for b in range(N+1):
            u=b/N;q=a/M;w=.42-.13*math.sin(pi*q)**2;x=s*(.80-w*u);v.append((x,1.06+.028*math.sin(u*30+q*1.5),2.55-1.45*q))
    for a in range(M):
        for b in range(N):i=a*(N+1)+b;f.append((i,i+1,i+N+2,i+N+1))
    mesh('cur',v,f,cur)
tube('rod',[(-1,1.05,2.57),(1,1.05,2.57)],.014,mat('brass','#b08d45',.25,metal=1))
# outside
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],em.inputs['Color']);nt.links.new(em.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE'
box('sky',(14,.05,9),(0,7,3),sky,None,0).visible_shadow=False
gr=mat('ground','#6a7a45',.95,bump=.6,scale=20);box('gr',(14,6,.1),(0,4.6,.25),gr,None,0)
for i in range(9):h=random.uniform(.5,1.1);ball('hill',(1.4,.5,h),(-4+i,6.4,.4),mat('hill','#5d6d52',.95),None,24)
br=mat('bark','#3c2a20',.95,bump=.8,scale=30);LV=[]
def branch(p,d,l,r,k):
    q=p+d*l;tube('b',[p,p.lerp(q,.5)+V((random.uniform(-.05,.05),0,random.uniform(-.03,.03))),q],r,br,rad=[1,.85,.65],res=3)
    if k==0:
        for _ in range(9):LV.append(q+V((random.gauss(0,.13),random.gauss(0,.1),random.gauss(0,.11))))
        return
    for s in(-1,1,random.choice((-1,1))*.3):e=V((d.x+s*random.uniform(.45,.7),random.uniform(-.2,.2),d.z+random.uniform(-.1,.25))).normalized();branch(q,e,l*random.uniform(.68,.8),r*.62,k-1)
random.seed(11);branch(V((.42,3.4,.3)),V((-.06,0,1)),.75,.075,4)
lf=mat('leaf','#d9822b',.8,sss=.0);LO=[]
for g_ in range(3):   # three batches of leaves so they can thin out
    vs=[];fs=[]
    for p in LV[g_::3]:
        a=random.uniform(0,6.28);b=random.uniform(-.8,.8);u=V((math.cos(a),.3*b,math.sin(a)))*.055;w=V((-math.sin(a),b,math.cos(a)))*.032;i=len(vs);vs+=[p-u,p+w,p+u,p-w];fs.append((i,i+1,i+2,i+3))
    LO.append(mesh('lv',[tuple(v) for v in vs],fs,lf))
SN=[ball('snow',(random.uniform(.007,.016),)*3,(0,0,0),mat('snowf','#ffffff',.9,emit=.6),None,8) for _ in range(90)];SP=[(random.uniform(-1.6,1.6),random.uniform(1.6,3.6),random.random(),random.uniform(.6,1.3)) for _ in SN]
snowsill=box('ss',(1.36,.12,.05),(0,1.30,1.0),mat('snowm','#f4f8ff',.85,bump=.3),None,.02)
MC['snowf'].cycles.emission_sampling='NONE'
# table
lathe('top',[(0,.75),(.60,.75),(.612,.742),(.612,.725),(.60,.717),(0,.717)],wood,(0,0,0),N=96);lathe('leg',[(.05,.72),(.045,.5),(.07,.42),(.04,.3),(.06,.12),(.25,.03),(.25,0)],wood,(0,0,0))
lace=mat('lace','#f5efe0',.95,sheen=.3,bump=.5,scale=120);lathe('dl',[(0,.7515),(.20,.7515),(.205,.7505)],lace,(0,-.02,.002),N=64)
for i in range(26):a=i/26*2*pi;ball('sc',(.021,.021,.0018),(.205*math.cos(a),-.02+.205*math.sin(a),.7525),lace,None,14)
por=mat('por','#f6f1e7',.12,coat=.8);rimb=mat('rimb','#35608f',.2,coat=.8);sil=mat('sil','#c9c9c9',.18,metal=1)
def plate(x,y,s=1):
    lathe('pl',[(0,.004),(.075,.004),(.085,.007),(.128,.017),(.130,.020),(.084,.011),(0,.0085)],por,(x,y,.751)).scale=(s,s,1);tube('r',[(x+.121*s*math.cos(a/16*6.283),y+.121*s*math.sin(a/16*6.283),.751+.0178) for a in range(16)],.0016,rimb,cyc=True,res=6)
def cup(x,y,tea=1,rot=0):
    e=empty('cup',(x,y,.751));e.rotation_euler=(0,0,rot);lathe('sa',[(0,.003),(.045,.004),(.075,.014),(.077,.016),(.045,.008),(0,.006)],por,(0,0,0),e);lathe('cu',[(0,.012),(.022,.012),(.024,.018),(.036,.04),(.042,.066),(.0435,.068),(.0415,.067),(.034,.042),(.02,.022),(0,.02)],por,(0,0,0),e);tube('ha',[(.038,0,.058),(.062,0,.062),(.066,0,.042),(.036,0,.032)],.0036,por,e);tube('r',[(.0428*math.cos(a/14*6.283),.0428*math.sin(a/14*6.283),.0676) for a in range(14)],.0011,rimb,e,cyc=True)
    if tea:lathe('te',[(0,.055),(.0385,.055)],mat('tea','#6b2f0c',.05,coat=1),(0,0,0),e)
    return e
def fork(x,y,k=0,r=0):
    e=empty('fk',(x,y,.7535));e.rotation_euler=(0,0,r);tube('h',[(0,-.09,0),(0,0,.003),(0,.04,.002)],.0035,sil,e,rad=[1.4,.8,1])
    if k:ball('kb',(.008,.055,.0015),(0,.08,.002),sil,e,16)
    else:
        ball('fb',(.011,.018,.002),(0,.05,.002),sil,e,16)
        for q in(-1,0,1):tube('t',[(q*.007,.06,.003),(q*.0075,.10,.004)],.0014,sil,e)
PX=.36
plate(-PX,-.06);cL=cup(-.31,.21,1,2.4);fork(-PX-.155,-.06);fork(-PX+.150,-.06,1)
plate(PX,-.06);cR=cup(.31,.21,1,.7);fork(PX-.155,-.06);fork(PX+.150,-.06,1)
nap=mat('nap','#b7473c',.95,sheen=.4,bump=.5,scale=100)
NP=[]
for s in(-1,1):NP.append(box('np',(.09,.15,.008),(s*PX,-.055,.768),nap,None,.003,(0,0,s*.2)))
# cake
CK=empty('cake',(.02,.30,.751));lathe('st',[(0,.055),(.12,.055),(.123,.052),(.02,.045),(.016,.02),(.06,.004),(.06,0)],por,(0,0,0),CK)
N=60
def cakemesh(n,r,z0,z1,m,a0,a1):
    v=[(0,0,z0),(0,0,z1)];f=[]
    for j in range(N+1):a=a0+(a1-a0)*j/N;v+=[(r*math.cos(a),r*math.sin(a),z0),(r*math.cos(a),r*math.sin(a),z1)]
    for j in range(N):b=2+2*j;f+=[(b,b+2,b+3,b+1),(0,b+2,b),(1,b+1,b+3)]
    f+=[(0,2,3,1),(0,1,3+2*N,2+2*N)];return mesh(n,v,f,m,CK,smooth=False)
sp_=mat('sponge','#c98f45',.95,bump=.9,scale=120,c2='#a86f2c');crm=mat('cream','#fbf1dd',.5,sss=.3,bump=.2,scale=30);jam=mat('jam','#8c1420',.2,coat=.7)
FULL=[cakemesh('k',.092,.056,.078,sp_,0,6.283),cakemesh('k',.094,.078,.084,jam,0,6.283),cakemesh('k',.092,.084,.106,sp_,0,6.283),cakemesh('k',.097,.106,.114,crm,0,6.283)]
CUTC=[cakemesh('c',.092,.056,.078,sp_,.1,4.1),cakemesh('c',.094,.078,.084,jam,.1,4.1),cakemesh('c',.092,.084,.106,sp_,.1,4.1),cakemesh('c',.097,.106,.114,crm,.1,4.1)]
CH=[]
for i in range(8):
    a=i/8*6.283+.3;b=ball('chy',.0125,(.07*math.cos(a),.07*math.sin(a),.125),mat('cherry','#c0121f',.08,coat=1),CK,18);CH.append((a,b))
SL=[]
for s in(-1,1):   # eaten slices for the ending
    e=empty('sl',(s*PX+.01,-.05,.762));
    for z0,z1,m in((0,.02,sp_),(.02,.025,jam),(.025,.045,sp_),(.045,.053,crm)):
        v=[(0,0,z0),(0,0,z1)];
        for j in range(5):a=pi/2+s*.3+(-.28+.14*j);r=.055+.006*(j%2);v+=[(r*math.cos(a),r*math.sin(a),z0),(r*math.cos(a),r*math.sin(a),z1)]
        SL.append(mesh('s',v,[(2+2*j,4+2*j,5+2*j,3+2*j) for j in range(4)]+[(0,4+2*j,2+2*j) for j in range(4)]+[(1,3+2*j,5+2*j) for j in range(4)]+[(0,2,3,1),(0,1,11,10)],m,e,smooth=False))
    for i in range(12):SL.append(ball('cr',random.uniform(.0015,.004),(random.uniform(-.07,.07),random.uniform(-.07,.05),.002),sp_,e,8))
# chairs
def chair(x,y,r):
    e=empty('ch',(x,y,0));e.rotation_euler=(0,0,r);box('s',(.42,.42,.04),(0,0,.45),wood,e,.015)
    for a in(-1,1):
        for b in(-1,1):tube('l',[(a*.17,b*.17,.45),(a*.19,b*.20,0)],.018,wood,e)
        tube('p',[(a*.18,.19,.45),(a*.185,.23,.75),(a*.175,.27,1.0)],.017,wood,e)
    tube('tp',[(-.2,.27,.98),(0,.31,1.02),(.2,.27,.98)],.024,wood,e)
    for k in range(5):tube('sp',[(-.12+.06*k,.19,.46),(-.12+.06*k,.24,.75),(-.115+.0575*k,.295,1.0)],.0085,wood,e)
    return e
cL_=chair(-.70,.42,.95);cR_=chair(.70,.42,-.95)
# drawing by a child, framed
def picture(png,w,h,loc,fw=.03):
    box('fr',(w+2*fw,.03,h+2*fw),loc,wood,None,.006);me=bpy.data.meshes.new('p');x,y,z=loc;y-=.0165;me.from_pydata([(x-w/2,y,z-h/2),(x+w/2,y,z-h/2),(x+w/2,y,z+h/2),(x-w/2,y,z+h/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    link(bpy.data.objects.new('pic',me),None,imgmat('pic',os.path.abspath(png),0,.7))
picture('draw.png',.36,.44,(-1.02,1.17,1.62))
# lamp above the table
LP=empty('lamp',(0,.12,1.98));lathe('sh',[(.03,.20),(.06,.19),(.10,.10),(.19,.0),(.187,.0),(.095,.098),(.0,.18)],mat('shade2','#2f6b5a',.3,coat=.6),(0,0,0),LP);tube('cd',[(0,0,.2),(0,0,1.2)],.005,mat('blk','#111111'),LP);BU=ball('bulb',.035,(0,0,.055),mat('bulb','#ffd59a',.5,emit=1),LP,20);MC['bulb'].cycles.emission_sampling='NONE'
bl=bpy.data.lights.new('bl','SPOT');bl.spot_size=2.5;bl.spot_blend=.5;bl.shadow_soft_size=.05;bl.color=lin('#ffbe74')[:3];bo=bpy.data.objects.new('bl',bl);col.objects.link(bo);bo.location=(0,.12,2.02)
# ---------- red telephone
red=mat('red','#a80f12',.16,coat=1,bump=.02,scale=60);blk=mat('blk2','#141214',.2,coat=.7);chrome=mat('chr','#dddddd',.08,metal=1)
PH=empty('phone',(0,-.06,.7535));BD=empty('bd',(0,0,0),PH)
sec=[(-.105,.012,.112),(-.112,.022,.120),(-.095,.045,.112),(-.045,.082,.095),(.0,.112,.080),(.03,.120,.074),(.062,.112,.076),(.092,.06,.095),(.105,.02,.108),(.104,.012,.106)]
# body: loft of rounded slices along y -> build as bevelled box shaped by function
v=[];f=[];A=44;B=26
for i in range(B+1):
    t_=i/B;y=-.108+.212*t_
    top=.022+.098*(1/(1+math.exp(-(y+.058)*62)))*(1-1/(1+math.exp(-(y-.092)*120)))
    wd_=.118-.040*(1/(1+math.exp(-(y+.02)*60)))
    for j in range(A):
        a=2*pi*j/A;c=math.cos(a);s_=math.sin(a);e_=.42;x=wd_*abs(c)**e_*(1 if c>0 else -1);z=.008+top/2+top/2*abs(s_)**e_*(1 if s_>0 else -1);x*=1+.12*max(0,1-(z/.05)) if z<.05 else 1;v.append((x,y,z))
for i in range(B):
    for j in range(A):f.append((i*A+j,i*A+(j+1)%A,(i+1)*A+(j+1)%A,(i+1)*A+j))
f.append(tuple(range(A))[::-1]);f.append(tuple(B*A+j for j in range(A)));mesh('body',v,f,red,BD,sub=1)
DL=empty('dial',(0,-.0625,.073),BD);DL.rotation_euler=(.98,0,0)
lathe('dp',[(0,0),(.052,0),(.054,.004),(.050,.007),(0,.007)],mat('cream2','#f3ead2',.35),(0,0,0),DL)
FW=empty('fw',(0,0,.009),DL);r1=lathe('ring',[(.050,.002),(.0525,.004),(.050,.006),(.028,.006),(.026,.004),(.028,.002)],chrome,(0,0,0),FW)
for i in range(10):
    a=math.radians(60-i*29);x,y=.0395*math.cos(a),.0395*math.sin(a);lathe('ho',[(0,.0068),(.0078,.0068)],mat('cream2','#f3ead2'),(x,y,0),FW,18);tube('hr',[(x+.0082*math.cos(q/10*6.283),y+.0082*math.sin(q/10*6.283),.0068) for q in range(10)],.0010,chrome,FW,cyc=True)
lathe('ct',[(0,.0095),(.018,.0095),(.022,.006)],red,(0,0,0),FW)
for s in(-1,1):
    for q in(-1,1):tube('crd',[(s*.052,.02+q*.018,.105),(s*.054,.02+q*.024,.142)],.0065,red,BD)
HS=empty('hs',(0,.02,.150),PH);tube('hb',[(-.098,0,.0),(-.07,0,.022),(0,0,.030),(.07,0,.022),(.098,0,0)],.0135,red,HS)
for s in(-1,1):o=lathe('cp',[(0,.012),(.020,.012),(.028,.0),(.0305,-.014),(.029,-.020),(0,-.018)],red,(s*.100,0,.002),HS,32);o.rotation_euler=(0,s*.30,0)
def coil(p0,p1,p2,n=46,R=.0062):
    pts=[]
    for i in range(n*6):
        u=i/(n*6-1);p=V(p0)*(1-u)**2+V(p1)*2*u*(1-u)+V(p2)*u*u;a=i/6*2*pi;pts.append(p+V((0,math.cos(a),math.sin(a)))*R)
    return pts
CO=tube('coil',coil((-.105,.02,.145),(-.20,.03,-.02),(-.09,.09,.02)),.0021,blk,PH,res=2)
dust=[]
# his phone (desk at night) far away from the set
OX=V((30,0,0));box('desk',(1.6,1.2,.05),OX+V((0,0,-.03)),mat('dw','#2b1d14',.35,bump=.05,scale=4,kind='wood',c2='#20150e',coat=.4),None,.01)
MB=empty('mob',OX+V((0,0,.004)));box('mbb',(.078,.160,.008),(0,0,0),mat('mbk','#0c0d10',.15,coat=.8),MB,.006)
me=bpy.data.meshes.new('ms');me.from_pydata([(-.0355,-.0765,.0046),(.0355,-.0765,.0046),(.0355,.0765,.0046),(-.0355,.0765,.0046)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
SCR=imgmat('scr',os.path.abspath('ui.png'),emit=1.0,rough=.1);link(bpy.data.objects.new('ms',me),MB,SCR);SB=next(n for n in SCR.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
tube('pen',[OX+V((.13,-.08,.006)),OX+V((.16,.08,.006))],.0045,mat('pen','#22314a',.3,coat=.6));e=lathe('mg',[(0,0),(.038,0),(.041,.005),(.041,.09),(.038,.09),(.037,.01),(0,.01)],mat('mug','#d8d4cc',.3,coat=.5),OX+V((-.12,.10,0)))
box('kb',(.32,.11,.012),OX+V((.02,.23,.006)),mat('kbk','#30343c',.5),None,.004);random.seed(1)
for i in range(12):
    for j in range(4):box('ky',(.020,.020,.006),OX+V((-.12+.0245*i,.195+.0245*j,.015)),mat('key','#4a505c',.5),None,.002)
# lights
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
WL=area('win',(0,1.45,1.75),(0,-.3,.8),30,1.35,'#ffffff');WL.data.shape='SQUARE';WL.visible_camera=False
su=bpy.data.lights.new('sun','SUN');su.angle=.02;SU=bpy.data.objects.new('sun',su);col.objects.link(SU)
FL=area('fil',(-.8,-2.2,1.9),(0,0,.8),7,1.6,'#c8d4ff');DK=area('dk',OX+V((-.5,.4,.6)),OX,1.2,.4,'#7f9dff')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#8090b0');bg.inputs[1].default_value=.16
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=600,h=1068,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
def skyc(top,bot,e):
    rp.color_ramp.elements[0].color=lin(bot);rp.color_ramp.elements[0].position=.30;rp.color_ramp.elements[1].color=lin(top);rp.color_ramp.elements[1].position=.62;em.inputs['Strength'].default_value=e
