# SUNNY HALLWAY DOOR POST (metres; wall front y=0, floor z=0, post x -.07..+.07, camera looks +y). People exist only as shadows: Sil(name) = invisible card, the sun throws it on the wall.
exec(open('pup.py').read().split('class Pup')[0])
import os,sys,json
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def lathe(n,prof,m,loc,parent=None,N=32):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
# ------------------------------------------------------------------ hall
pink=mat('wallc','#e8876f',.92,bump=.30,scale=70);crm=mat('crm','#f6eedd',.40,bump=.05,scale=22,coat=.12);post=mat('post','#f8f1e2',.62,bump=.12,scale=26);B_(post,'Specular IOR Level').default_value=.22
box('wl',(2.4,.12,3),(-1.27,.06,1.5),pink,None,0);box('wr',(1.2,.12,3),(1.60,.06,1.5),pink,None,0);box('wt',(1.2,.12,.8),(.55,.06,2.52),pink,None,0)
box('post',(.14,.030,2.06),(0,-.007,1.03),post,None,.004);box('jamb',(.022,.17,2.06),(.076,.070,1.03),crm,None,.003);box('stop',(.012,.04,2.06),(.092,.075,1.03),crm,None,.002)
box('top',(1.2,.030,.14),(.53,-.007,2.12),crm,None,.004);box('postr',(.14,.03,2.06),(1.06,-.007,1.03),crm,None,.004);box('jr',(.022,.17,2.06),(.985,.07,1.03),crm,None,.003)
box('sk',(2.4,.022,.13),(-1.271,-.010,.065),crm,None,.006);box('sk2',(2.4,.012,.018),(-1.271,-.010,.138),crm,None,.004)
oak=[mat('oak%d'%i,c,.38,bump=.10,scale=9,kind='wood',c2=d,coat=.18) for i,(c,d) in enumerate((('#c99a63','#b98853'),('#d2a56e','#c2935c'),('#bf8f58','#ae7f4b')))]
random.seed(5)
for i in range(-13,16):
    y0=-3.4+random.random()
    for k in range(5):box('fl',(.108,1.18,.02),(i*.11,y0+k*1.2,-.010),oak[(i*7+k*3)%3],None,.0015)
# light switch, a child's drawing would fight with the shadows: keep the wall clear
sw=empty('sw',(-.64,-.003,1.16));box('s',(.085,.012,.085),(0,0,0),mat('sw','#fbf8f0',.3,coat=.4),sw,.006);box('s',(.035,.010,.050),(0,-.007,.002),MC['sw'],sw,.004)
# ------------------------------------------------------------------ the child's room behind the door (out of focus)
bl=mat('rb','#8fc4d8',.9);box('rw',(5,.1,3),(.8,3.25,1.5),bl,None,0);box('rwr',(.1,3.2,3),(2.0,1.7,1.5),bl,None,0);box('rwl',(.1,3.0,3),(-1.2,1.75,1.5),bl,None,0);box('ce',(5,3.2,.1),(.8,1.7,2.95),crm,None,0)
skm=mat('skw','#ffffff',.9,emit=1);skm.cycles.emission_sampling='NONE';box('win',(.95,.02,1.15),(.70,3.18,1.55),skm,None,0)
for x in(.22,.70,1.18):box('wf',(.05,.05,1.2),(x,3.14,1.55),crm,None,0)
for z in(.98,1.55,2.12):box('wf',(1.0,.05,.05),(.70,3.14,z),crm,None,0)
tr=mat('trg','#6fae4a',.9,emit=.35);random.seed(3)
for i in range(16):ball('lf',random.uniform(.06,.15),(.35+random.random()*.8,3.10+.05*random.random(),1.0+random.random()*.45),tr,None,10).hide_render=True
curt=mat('curt','#ffd25e',.9,sheen=.3)
for x in(.10,1.30):box('cu',(.20,.06,1.6),(x,3.08,1.45),curt,None,.02)
bw=mat('bedw','#fbf5ea',.8);box('bed',(1.0,1.6,.30),(1.25,2.25,.30),bw,None,.05);box('duv',(1.04,1.2,.16),(1.25,2.0,.50),mat('duv','#f2b8c6',.95,bump=.4,scale=9),None,.07);box('pil',(.6,.35,.16),(1.25,2.85,.55),bw,None,.07)
KID=empty('kid');cs=('#e2452f','#f5b51d','#3aa856','#2c67d6','#8e3fc4')
for i in range(15):
    u=i/14;x=-.2+2.0*u;z=2.35-.30*math.sin(pi*u);me=mesh('bt',[(x-.055,2.6,z),(x+.055,2.6,z),(x,2.6,z-.14)],[(0,1,2)],mat('bt%d'%(i%5),cs[i%5],.8),KID,False)
for i,(x,y,z) in enumerate(((.42,1.55,.06),(.56,1.62,.06),(.49,1.58,.18),(.34,1.75,.06))):box('blk',(.12,.12,.12),(x,y,z),mat('bt%d'%i,cs[i],.8),KID,.012,(0,0,i*.5))
ball('bal',.16,(.60,2.4,1.72),mat('bal','#ff5a4a',.25,coat=.6),KID,24,lambda d:(d[0]*.15,d[1]*.15,d[2]*(.19 if d[2]>0 else .21)));tube('bs',[(.60,2.4,1.52),(.62,2.4,1.1),(.58,2.4,.7)],.004,bw,KID)
TEEN=empty('teen');nm=mat('navy','#23315e',.85);box('po',(.50,.02,.70),(-.02,3.17,1.55),nm,TEEN,0);box('po2',(.36,.02,.28),(-.02,3.155,1.62),mat('pop','#ff7a4d',.8),TEEN,0)
fy=mat('fairy','#ffd98a',.5,emit=14);fy.cycles.emission_sampling='NONE'
for i in range(22):u=i/21;ball('fy',.016,(-.2+2.0*u,2.6,2.34-.16*abs(math.sin(pi*u*2.5))),fy,TEEN,6)
g=empty('gt',(.40,2.25,.02),TEEN);g.rotation_euler=(-.22,0,-.12);gw=mat('gtw','#d98a3a',.25,coat=.6);ball('g',(.19,.05,.21),(0,0,.22),gw,g,24);ball('g',(.145,.05,.16),(0,0,.46),gw,g,24);ball('g',.045,(0,-.045,.36),nm,g,16);box('g',(.05,.03,.62),(0,-.02,.86),mat('gtn','#5b3a22',.5),g,.006);box('g',(.075,.03,.13),(0,-.02,1.22),MC['gtn'],g,.01)
# ------------------------------------------------------------------ crayon marks: decals on the post
def decal(png,w,h,x,z,y=-.0228):   # z = height of the line (4 mm above the lower edge)
    m=imgmat('d'+png,os.path.abspath(png),0,.75);nt=m.node_tree;ti=next(n for n in nt.nodes if n.type=='TEX_IMAGE');nt.links.new(ti.outputs['Alpha'],B_(m,'Alpha'));B_(m,'Specular IOR Level').default_value=.15
    me=bpy.data.meshes.new(png);me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    o=link(bpy.data.objects.new(png,me),None,m);o.location=(x,y,z-.004);o['w']=w;return o
def reveal(o,r):   # drawn from left to right
    o.hide_render=r<=.01;r=min(1,max(.01,r));w=o['w'];me=o.data
    for i,s in((1,0),(2,0)):me.vertices[i].co.x=-w/2+w*r
    uv=me.uv_layers[0].data;uv[1].uv=(r,0);uv[2].uv=(r,1);me.update()
ZM={'1':.755,'2':.860,'3':.950,'12':1.495};ZMUM=1.585;ZK=[1.503+i*.00818 for i in range(12)]
AG={k:decal(f'm{k}.png',.136,.066,0,z) for k,z in ZM.items()};MUM=decal('mum.png',.136,.050,0,ZMUM);ELL=decal('ella.png',.136,.050,-.002,.690)
KM=[decal(f'k{i}.png',.136,.0105,0,z+.001,-.0231-.00004*i) for i,z in enumerate(ZK)];HI=decal('hi.png',.136,.060,-.004,ZMUM+.050)
# ------------------------------------------------------------------ pencil on a string
PEN=empty('pen');yl=mat('yl','#f3b61c',.30,coat=.5);wdp=mat('wdp','#e6c08e',.7);rd_=mat('era','#e0567a',.6);mt=mat('fer','#c8ccd0',.25,metal=1);ld=mat('lead','#2b2f45',.4)
def hexp(r0,r1,z0,z1,m,N=6):return lathe('px',[(r0,z0),(r1,z1)],m,(0,0,0),PEN,N)
hexp(.0004,.0011,0,.004,ld,8);hexp(.0011,.0040,.004,.020,wdp,12);o=hexp(.0041,.0041,.020,.150,yl);o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons));hexp(.0043,.0043,.150,.160,mt,16);lathe('er',[(.0040,.160),(.0040,.170),(.003,.172),(0,.172)],rd_,(0,0,0),PEN,16)
NAIL=V((-.100,-.010,1.36));ball('nail',(.004,.004,.004),NAIL+V((0,-.004,0)),mt,None,12);STg=tube('str',[(0,0,0)]*6,.0009,mat('strg','#f2ead2',.9),None,res=6)
def pencil(tip=None,tilt=0,sway=0,yaw=0,rx=.42):   # None = hanging still on its string, point down
    if tip is None:
        top=NAIL+V((.004+sway*.6,-.010,-.20));PEN.location=top+V((sway*.4,0,-.166));PEN.rotation_euler=(0,-sway*1.2,0);end=PEN.location+V((0,0,.166));P=[NAIL+V((0,-.006,0))]+[NAIL.lerp(end,k/5)+V((.004*math.sin(k*1.3),-.006,0)) for k in(1,2,3,4)]+[end]
    else:
        PEN.location=tip;PEN.rotation_euler=(rx,tilt,yaw);PEN.rotation_mode='XYZ';bpy.context.view_layer.update();M=PEN.rotation_euler.to_matrix();end=V(tip)+M@V((0,0,.166));a=NAIL+V((0,-.006,0));d=(end-a).length;sag=.10 if d<.5 else .02;P=[a]+[a.lerp(end,k/5)+V((0,-.01,-sag*4*(k/5)*(1-k/5))) for k in(1,2,3,4)]+[end]
    setpts(STg,P)
def swing(frm,u,t0):   # after drawing: the pencil goes back to its string and swings out
    if u<1:
        k=sm(u);r_=NAIL+V((.004,-.020,-.366));p=V(frm).lerp(r_,k)+V((0,-.05*math.sin(pi*k),0));pencil(p,-.75*(1-k),yaw=.2*(1-k),rx=.42*(1-k))
    else:pencil(None,0,.05*math.sin(t0*8)*math.exp(-t0*2.2))
# cobweb between the nail and the post: nine years
WEB=empty('web');wm=mat('webm','#ffffff',.5,emit=.15);wc=NAIL+V((.004,-.012,-.27))
for k,(x,z) in enumerate(((-.030,.05),(.030,.055),(.034,-.030),(-.030,-.035),(.0,.085))):tube('wb',[wc,wc+V((x*.5,.002,z*.5-.003)),wc+V((x,.004,z))],.00022,wm,WEB)
for q in(.35,.6,.85):tube('wb',[wc+V((x*q,.002,z*q)) for x,z in((-.030,.05),(.0,.085),(.030,.055),(.034,-.030),(-.030,-.035))],.00018,wm,WEB,cyc=True)
# ------------------------------------------------------------------ shoes: loft along the length, toe to -x
def shoe(kind,L,c,c2,loc,rz):
    e=empty('shoe',loc);e.rotation_euler=(0,0,rz);m=mat('sh'+c,c,.45 if kind=='sn' else .22,coat=.1 if kind=='sn' else .6,bump=.05 if kind=='sn' else 0,scale=200);so=mat('so'+c2,c2,.6)
    def out(u):return L*(.150+.055*math.sin(pi*min(1,(1-u)*1.25))+.02*math.sin(pi*u*2))*(max(0,1-abs(2*u-1)**6))**.42
    N,M=18,14
    def loft(hf,wf,z0,mm):
        v=[];f=[]
        for i in range(N+1):
            u=i/N;x=L*(u-.72);w=out(min(.996,max(.004,u)))*wf;h=hf(u)
            for j in range(M):
                a=2*pi*j/M;y=w*math.copysign(abs(math.cos(a))**.7,math.cos(a));z=z0+h*(.5+.5*math.copysign(abs(math.sin(a))**.75,math.sin(a)));v.append((x,y,z))
        for i in range(N):
            for j in range(M):f.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
        f+= [tuple(range(M)),tuple(N*M+j for j in range(M))];return mesh('lo',v,f,mm,e)
    s0=L*.085
    loft(lambda u:s0*(1+.25*max(0,u-.6)),1.08,0,so)
    if kind=='sn':
        loft(lambda u:L*(.17+.24*sm((u-.28)/.45)),1.0,s0*.7,m)
        for k in range(4):u=.40+.075*k;z=s0*.7+L*(.17+.24*sm((u-.28)/.45));box('la',(L*.022,L*.17,L*.018),(L*(u-.72),0,z+L*.002),so,e,.001,(0,-.7,.25*(-1)**k))
        ball('op',(L*.15,L*.085,L*.02),(L*.08,0,s0*.7+L*.405),mat('dkin','#3a2f35',.9),e,16)
    else:
        loft(lambda u:L*(.20+.13*sm((u-.25)/.4)),1.0,s0*.7,m);lathe('sh',[(L*.165,L*.15),(L*.168,L*.45),(L*.185,L*.80),(L*.190,L*.80),(L*.190,L*.845),(L*.175,L*.845),(L*.170,L*.5)],m,(L*.075,0,0),e,28);lathe('shb',[(L*.192,L*.795),(L*.196,L*.80),(L*.196,L*.845),(L*.190,L*.85)],so,(L*.075,0,0),e,28)
    return e
def pair(kind,L,c,c2,x,y=-.135,rz=.25):
    p=empty('pair',(x,y,0));a=shoe(kind,L,c,c2,(0,.050,0),rz);b=shoe(kind,L,c,c2,(.02,-.055-L*.12,0),rz-.35);a.parent=b.parent=p;return p
SH={'w':pair('we',.150,'#f5c21b','#fff3cf',-.20),'a':pair('sn',.170,'#e2452f','#fdf6ea',-.22),'b':pair('sn',.190,'#8e3fc4','#fdf6ea',-.23),'c':pair('sn',.210,'#1c93bd','#fdf6ea',-.23),'t':pair('sn',.245,'#fbf8f2','#2c67d6',-.24)}
SLP=pair('sn',.24,'#7b3350','#f0dcc6',-.56,-.14,.2)
def shoes(*k):
    for n,e in SH.items():tree(e,n in k)
    tree(SLP,'mum' in k)
# ------------------------------------------------------------------ shadow people
D=json.load(open('sil.json'));SM_=mat('silm','#000000',1);SI={}
SDIR=[0,0,0]
def silmesh(k):
    e=empty('S'+k)
    for q in D[k]:
        me=bpy.data.meshes.new('sl');me.from_pydata([(x,0,z) for x,z in q],[],[tuple(range(len(q)))]);me.update();o=link(bpy.data.objects.new('sl',me),e,SM_)
        for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
        o.hide_render=True
    return e
for k in D:SI[k]=silmesh(k)
YS=-.055
def person(k,x,flip=1,dz=0,tilt=0):   # x = where the back of the head falls on the wall
    d=SU_d;s=-YS/d.y;e=SI[k];e.location=(x-d.x*s,YS,dz-d.z*s);e.scale=(flip,1,1);e.rotation_euler=(0,tilt,0);tree(e,True)
def nobody():
    for e in SI.values():tree(e,False)
# ------------------------------------------------------------------ light: a tall window behind the camera, leaves moving outside
su=bpy.data.lights.new('sun','SUN');su.angle=.018;SU=bpy.data.objects.new('sun',su);col.objects.link(SU);SU_d=V((-.22,1,-.40))
GOB=empty('gob')
def ghost(o):
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    return o
gm=mat('gob','#000000',1);YG=-2.0
def gb(x0,x1,z0,z1):ghost(box('gb',(x1-x0,.01,z1-z0),((x0+x1)/2,0,(z0+z1)/2),gm,GOB,0))
gb(-3,-.98,-1,3.6);gb(.60,3,-1,3.6);gb(-1,.62,2.02,3.6);gb(-1,.62,-1,-.6)      # the opening, given where it lands on the wall
gb(-.50,-.455,-.6,2.1);gb(-1,.62,.42,.465);gb(-1,.62,1.235,1.275)
LVS=[];random.seed(11);lfg=[]
for i in range(70):
    a=random.random();x=.62-abs(random.gauss(0,.24));z=2.0-abs(random.gauss(0,.38)) if i<46 else random.uniform(.0,1.0);x=x if i<46 else -.98+abs(random.gauss(0,.12))
    L=random.uniform(.05,.085);r=random.uniform(0,6.28);n=10;P=[(L*(t-.5)*2*.9,L*.42*math.sin(pi*t)) for t in np.linspace(0,1,n)]+[(L*(t-.5)*2*.9,-L*.42*math.sin(pi*t)) for t in np.linspace(1,0,n)[1:-1]]
    me=bpy.data.meshes.new('lv');me.from_pydata([(p*math.cos(r)-q*math.sin(r),0,p*math.sin(r)+q*math.cos(r)) for p,q in P],[],[tuple(range(len(P)))]);o=ghost(link(bpy.data.objects.new('lv',me),GOB,gm));o.location=(x,.35,z);LVS.append((o,x,z,random.uniform(0,6.28)))
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
FL=area('fil',(.9,-1.7,2.1),(0,0,.9),9,1.2,'#dfeaff');SCO=bpy.data.collections.new('sco')
for e in SI.values():
    for o in e.children:SCO.objects.link(o)
FL.light_linking.blocker_collection=SCO
for q in SCO.collection_objects:q.light_linking.link_state='EXCLUDE'
RL=area('rl',(.6,2.7,1.7),(.6,.3,.7),26,1.0,'#fff6e6')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#cfd9ee');bg.inputs[1].default_value=.30
def light(sun=5.2,az=-.22,el=-.40,c='#ffdfae',fill=9,cool=0,t=0,leaf=1):   # sun = strength; clouds: sun -> 0
    global SU_d
    SU_d=V((az,1,el));SU.rotation_euler=SU_d.to_track_quat('-Z','Y').to_euler();su.energy=sun;su.color=lin(c)[:3];s=YG;GOB.location=(az*s,YG,el*s)
    FL.data.energy=fill;RL.data.energy=26*(1-.55*cool);B_(skm,'Emission Strength').default_value=1.5*(1-.45*cool);bg.inputs[1].default_value=.30*(1-.25*cool);FL.data.color=mixc('#e6ecff','#b9cdf5',cool)
    for o,x,z,p in LVS:o.location=(x+.012*math.sin(t*1.1+p),.35,z+.010*math.sin(t*1.5+p*2));o.rotation_euler=(0,.10*math.sin(t*1.3+p),0);o.hide_render=not leaf
def mixc(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))[:3]
# ------------------------------------------------------------------ phone on the white-painted hall table, crayons around it
def screenm(png):
    m=imgmat('m_'+png,os.path.abspath(png),emit=1.3,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
OA=V((30,0,0));tb=mat('tbl','#58b0ae',.42,bump=.10,scale=6,kind='wood',c2='#4ea3a1',coat=.2)
for i in range(-4,5):box('bd',(.115,1.6,.03),OA+V((i*.118,.2,-.0155)),tb,None,.002)
MO=empty('mob',OA+V((0,0,.004)));box('mbb',(.078,.160,.008),(0,0,0),mat('mbk','#0c0d10',.15,coat=.8),MO,.006);SC=[]
for q in('chat1.png','chat2.png','lock.png'):
    me=bpy.data.meshes.new('ms');me.from_pydata([(-.0355,-.0765,.0046),(.0355,-.0765,.0046),(.0355,.0765,.0046),(-.0355,.0765,.0046)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    SC.append(link(bpy.data.objects.new('ms',me),MO,screenm(q)))
def show(k):
    for i,o in enumerate(SC):o.hide_render=i!=k
def cray(x,y,rz,c,L=.082):
    e=empty('cr',OA+V((x,y,.0052)));e.rotation_euler=(0,pi/2,rz);m=mat('cr'+c,c,.55,coat=.1);p=mat('crp'+c,c,.9);b=mat('crb','#22222a',.8);lathe('c',[(.0012,0),(.0018,.001),(.0034,.010),(.0042,.0105),(.0042,L),(0,L)],m,(0,0,0),e,20)
    for z in(.016,L-.008):lathe('c',[(.00428,z),(.00428,z+.002)],b,(0,0,0),e,20)
CR=('#e2452f','#f5941d','#f2c51a','#4fae3a','#1c93bd','#5a49d2','#d42f86')
for i,c in enumerate(CR):cray(-.079-.0135*(i%4)+.003*math.sin(i*2),(.082 if i<4 else -.050)-.020*(i%4)+.01*math.sin(i*3),1.2+.35*math.sin(i*2.3),c)
for x,y,r,c in((.058,.098,.35,'#e2452f'),(.064,-.078,-.5,'#4fae3a'),(.080,.02,1.9,'#f2c51a'),(.100,-.02,1.4,'#1c93bd')):cray(x,y,r,c)
TK=area('tk',OA+V((-.45,.40,.6)),OA,2.8,.35,'#fff0d6');TF=area('tf',OA+V((.6,-.3,.7)),OA,1.1,.8,'#dfeaff')
# ------------------------------------------------------------------ camera, render
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transparent_max_bounces=20;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.35;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=600,h=1068,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
