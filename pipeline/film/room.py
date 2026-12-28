exec(open('pup.py').read())
import os
FR=Pup('Frank',dict(loc=(-.57,.10,1.95),male=1,skin='#e8a583',lid='#d98f70',cheek='#f09c82',nose=(.105,.11,.10),nosec='#e08868',iris='#4f86b8',knit='#d99a2b',knit2='#b97c1c',shirt='#dfe9f2',btn='#5a3216',browc='#f0ece4',lipc='#b8604f',frame='#c9a24a',hair='#f4f1ea',hair2='#d9d4ca',seed=3))
RO=Pup('Rose',dict(loc=(.57,0,1.86),male=0,skin='#f0b795',lid='#c98fa0',cheek='#f8a298',nose=(.07,.075,.065),nosec='#ea9a80',iris='#5a8f55',knit='#c93f63',knit2='#a82c4e',shirt='#fff1e2',btn='#ffe9c9',browc='#9a918c',lipc='#c2334a',frame='#1f7f86',hair='#cfcdd2',hair2='#a9a6b0',seed=8))
R=empty('room')
wall=mat('wall','#2f6b66',.9,bump=.1,scale=30);box('wall',(9,.1,6),(0,1.6,2.6),wall,R,0)
stripe=mat('stripe','#397a73',.9)
for i in range(14):box('st',(.16,.02,6),(-4.2+i*.64,1.54,2.6),stripe,R,0)
box('floor',(9,8,.1),(0,-1.5,-.05),mat('floor','#7a4a2a',.45,bump=.2,scale=3,kind='wood',c2='#5f3820'),R,0)
so=mat('sofa','#8a3b2e',.95,sheen=.7,bump=.35,scale=70);box('back',(3.5,.55,1.35),(0,.72,1.15),so,R,.2);box('seat',(3.5,1.3,.5),(0,.1,.45),so,R,.16)
for s in(-1,1):box('ar',(.42,1.4,.95),(s*1.75,.08,.62),so,R,.18)
box('cus',(.75,.25,.75),(1.28,.38,1.35),mat('cus','#e8c25a',.9,sheen=.6,bump=.8,scale=30,kind='knit'),R,.12,(-.2,.2,-.2))
# window: night + snow + moon
wx,wz=-1.55,3.55
box('wf',(1.7,.12,1.9),(wx,1.52,wz),mat('wf','#f3e8d6',.5),R,.03);sk=mat('night','#1d2f66',.9,emit=.8);box('sky',(1.46,.05,1.66),(wx,1.455,wz),sk,R,0)
for a in((.05,1.7),(1.5,.05)):box('mu',(a[0],.06,a[1]),(wx,1.42,wz),mat('wf','#f3e8d6'),R,.01)
ball('moon',(.17,.01,.17),(wx+.38,1.425,wz+.42),mat('moon','#fff2c4',.9,emit=5),R)
random.seed(5)
for i in range(38):ball('sn',.013+.012*random.random(),(wx+random.uniform(-.68,.68),1.40,wz+random.uniform(-.78,.78)),mat('snow','#ffffff',.9,emit=1.6),R,8)
cu=mat('curt','#d98a3a',.95,sheen=.5,bump=.3)
for s in(-1,1):
    for k in range(5):tube('c',[(wx+s*(.80+k*.085),1.36-.03*(k%2),4.7),(wx+s*(.80+k*.09),1.36-.05*(k%2),3.4),(wx+s*(.84+k*.10),1.36,1.8)],.065,cu,R)
# clock at 8, photos
clk=empty('clk',(.45,1.5,3.95),R);clk.rotation_euler=(math.pi/2,0,0)
ball('cf',(.36,.36,.05),(0,0,0),mat('cw','#6b3f22',.4,coat=.4),clk);ball('cd',(.30,.30,.06),(0,0,.006),mat('cface','#fff6e4',.6),clk)
HM=empty('hm',(0,0,.07),clk);HH=empty('hh',(0,0,.07),clk);box('m',(.022,.24,.01),(0,.11,0),mat('ink','#231815',.5),HM,0);box('h',(.03,.17,.01),(0,.075,.004),mat('ink','#231815'),HH,0)
for i in range(12):a=i*math.pi/6;box('tk',(.015,.045,.01),(.25*math.sin(a),.25*math.cos(a),.062),mat('ink','#231815'),clk,0,(0,0,-a))
def clock(h,m):HM.rotation_euler=(0,0,-2*math.pi*m/60);HH.rotation_euler=(0,0,-2*math.pi*(h%12+m/60)/12)
clock(8,0)
for x,z,w,h,c in((1.35,3.95,.6,.75,'#f0b38a'),(1.9,3.3,.45,.5,'#9cc4d6'),(1.25,3.05,.42,.42,'#e8c25a')):
    box('pf',(w+.12,.06,h+.12),(x,1.5,z),mat('gold','#b88a3a',.35,metal=.7),R,.02);box('pp',(w,.02,h),(x,1.462,z),mat('pp'+c,c,.7),R,0)
    for s in(-1,1):ball('ph',(.085,.012,.10),(x+s*.09,1.45,z+.02),mat('phs','#7a4a3a',.7),R,16);ball('pb',(.11,.01,.12),(x+s*.10,1.449,z-.17),mat('phb%d'%s,'#4a5a8a' if s<0 else '#b8405a',.7),R,16)
# coffee table
box('tb',(2.7,1.0,.09),(0,-1.75,.80),mat('tw','#8a5630',.35,bump=.15,scale=3,kind='wood',c2='#6d4122',coat=.4),R,.03)
ball('plate',(.36,.36,.03),(-.35,-1.75,.87),mat('pl','#f3efe6',.2,coat=.7),R)
for i in range(6):a=i*1.05;ball('ck',(.10,.10,.04),(-.35+.19*math.cos(a),-1.75+.17*math.sin(a),.92),mat('ck','#c98a45',.8,bump=.8,scale=25,c2='#7d4a1e'),R,20)
ball('cd',(.09,.09,.17),(.45,-1.75,.97),mat('wax','#fff0d0',.4,sss=.6),R);ball('fl',(.022,.022,.06),(.45,-1.75,1.21),mat('fl','#ffb040',.5,emit=22),R,14)
# lamp right
lx=2.0;tube('ls',[(lx,.9,0),(lx,.9,1.5),(lx,.9,2.9)],.03,mat('brass','#b88a3a',.3,metal=.9),R)
sh=[];f=[];N=40
for r,z in((.52,2.65),(.34,3.35)):sh+=[(r*math.cos(2*math.pi*j/N),r*math.sin(2*math.pi*j/N),z) for j in range(N)]
shade=mesh('shade',sh,[(j,(j+1)%N,N+(j+1)%N,N+j) for j in range(N)],mat('shade','#ffc878',.9,emit=2.6),R);shade.location=(lx,.9,0)
# phones
def phone(nm,png,c='#1a1a22'):
    e=empty(nm);box('b',(.36,.035,.74),(0,.012,0),mat(nm+'c',c,.35,coat=.4),e,.03)
    v=[(-.165,-.0075,-.355),(.165,-.0075,-.355),(.165,-.0075,.355),(-.165,-.0075,.355)];me=bpy.data.meshes.new('s');me.from_pydata(v,[],[(0,1,2,3)]);uv=me.uv_layers.new();
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    o=link(bpy.data.objects.new('scr',me),e,imgmat(nm+'s',os.path.abspath(png),emit=1.9));return e
# lights
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
key=area('key',(2.6,-2.6,4.2),(0,0,2.0),190,1.4,'#ffd2a0');fill=area('fill',(-3.2,-3.4,2.8),(0,0,2),75,2.6,'#9db8ff');rim=area('rim',(-1.6,1.2,4.6),(0,0,2.2),80,.9,'#a9c0ff')
pl=bpy.data.lights.new('lampl','POINT');pl.energy=85;pl.color=lin('#ffb060')[:3];pl.shadow_soft_size=.25;po=bpy.data.objects.new('lampl',pl);col.objects.link(po);po.location=(1.85,.75,3.0)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#38406a');bg.inputs[1].default_value=.28
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=24;cam.dof.use_dof=True
def look(loc,tgt,lens,f=None,fs=2.0):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=1;c.use_adaptive_sampling=True;c.adaptive_threshold=.06;c.sample_clamp_indirect=4;c.denoising_prefilter='FAST'
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [l.name for l in S.view_settings.bl_rna.properties['look'].enum_items] else 'None';S.view_settings.exposure=.25
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=360,h=640,spp=24):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
