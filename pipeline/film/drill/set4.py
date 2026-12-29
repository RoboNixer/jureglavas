# GRAN'S WORKSHOP (metres; bench top z=0, tool board at y=0, camera looks +y) + a coral HALLWAY at x=40 + a PHONE table at x=30.
exec(open('pup.py').read().split('class Pup')[0])
import os,sys
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def lathe(n,prof,m,loc,parent=None,N=48):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def loft(n,secs,m,parent=None,ax='z',N=40,cap=True):   # secs: (centre, half a, half b, exponent): superellipse slices. ax z: a=x b=y; ax x: a=z b=y
    v=[];f=[]
    for c,a,b,e in secs:
        for j in range(N):
            q=2*pi*j/N;C,S_=math.cos(q),math.sin(q);p=a*abs(C)**e*(1 if C>0 else -1);r=b*abs(S_)**e*(1 if S_>0 else -1);v.append((c[0]+p,c[1]+r,c[2]) if ax=='z' else (c[0],c[1]+r,c[2]+p))
    for i in range(len(secs)-1):
        for j in range(N):f.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
    if cap:f+=[tuple(range(N))[::-1],tuple((len(secs)-1)*N+j for j in range(N))]
    o=mesh(n,v,f,m,parent);o.data.polygons[-1].use_smooth=False if cap else True
    if cap:o.data.polygons[-2].use_smooth=False
    return o
def chai(l):
    for _ in range(3):l=[p for a,b in zip(l,l[1:]+l[:1]) for p in((a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75))]
    return l
def flat(n,loops,th,m,parent=None,bev=.0008,rot=(pi/2,0,0),loc=(0,0,0),smooth=False):   # cut-out plate: 2D loops (first = outside, rest = holes) in x,z
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=th/2-bev;c.bevel_depth=bev;c.bevel_resolution=2
    for l in loops:
        if smooth:l=chai(l)
        s=c.splines.new('POLY');s.points.add(len(l)-1);s.use_cyclic_u=True
        for i,(x,y) in enumerate(l):s.points[i].co=(x,y,0,1)
    o=link(bpy.data.objects.new(n,c),parent,m);o.rotation_euler=rot;o.location=loc;return o
def uvmesh(n,v,NU,NV,m,parent=None):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],[(i*(NV+1)+j,i*(NV+1)+j+1,(i+1)*(NV+1)+j+1,(i+1)*(NV+1)+j) for i in range(NU) for j in range(NV)]);uv=me.uv_layers.new();k=0
    for i in range(NU):
        for j in range(NV):
            for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j)):uv.data[k].uv=(b/NV,a/NU);k+=1
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return link(bpy.data.objects.new(n,me),parent,m)
def quad(n,w,h,loc,m,parent=None,rot=(0,0,0)):
    o=uvmesh(n,[(-w/2,0,0),(w/2,0,0),(-w/2,0,h),(w/2,0,h)],1,1,m,parent);o.location=loc;o.rotation_euler=rot;return o
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
def alphamat(name,png,rough=.8):
    m=imgmat(name,os.path.abspath(png),0,rough);nt=m.node_tree;t=next(n for n in nt.nodes if n.type=='TEX_IMAGE');nt.links.new(t.outputs['Alpha'],B_(m,'Alpha'));return m
circ=lambda r,n=24,cx=0,cy=0,a0=0,a1=2*pi:[(cx+r*math.cos(a0+(a1-a0)*i/n),cy+r*math.sin(a0+(a1-a0)*i/n)) for i in range(n)]
# ------------------------------------------------------------------ materials
stl=mat('steel','#b9bec6',.24,metal=1,bump=.02,scale=50);dkm=mat('dkm','#2b2d33',.35,metal=.8);blk=mat('blk','#17181b',.55,bump=.06,scale=400);blg=mat('blg','#101114',.25,coat=.4);wdh=mat('wdh','#c98d4e',.42,bump=.05,scale=9,kind='wood',c2='#b67a3e',coat=.35);brs=mat('brass','#c29a4a',.25,metal=1)
# ------------------------------------------------------------------ the drill: chuck points to -x, handle down, origin in the middle of the body
def drill(colr,png=None,parent=None,loc=(0,0,0)):
    e=empty('drill',loc,parent);c=mat('dr'+colr,colr,.36,coat=.35,bump=.015,scale=300);g=mat('drg'+colr,colr,.36,coat=.35)
    loft('mot',[((.092,0,.004),.012,.012,.8),((.089,0,.004),.024,.022,.8),((.078,0,.003),.031,.029,.75),((.05,0,.002),.0345,.0315,.75),((.0,0,0),.0340,.0305,.75),((-.020,0,0),.0325,.029,.8),((-.026,0,0),.0300,.027,.9)],c,e,'x')
    loft('gb',[((-.024,0,0),.0285,.0265,.95),((-.030,0,0),.0290,.027,1),((-.052,0,0),.0265,.0255,1),((-.056,0,0),.024,.024,1)],dkm,e,'x')
    o=lathe('cl',[(.0,.0),(.0255,0),(.0275,.002),(.0275,.016),(.0255,.018),(0,.018)],blk,(-.056,0,0),e,40);o.rotation_euler=(0,-pi/2,0)
    for k in range(20):a=k/20*2*pi;box('rg',(.013,.0032,.0022),(-.065,.0277*math.cos(a),.0277*math.sin(a)),blk,e,.0006,(-a+pi/2,0,0))
    o=lathe('chk',[(0,0),(.0205,0),(.0215,.002),(.0215,.018),(.0205,.020),(.0195,.022),(.0185,.034),(.0125,.046),(.008,.047),(0,.047)],blg,(-.075,0,0),e,40);o.rotation_euler=(0,-pi/2,0)
    for k in range(12):a=k/12*2*pi;box('rc',(.012,.0030,.0014),(-.085,.0216*math.cos(a),.0216*math.sin(a)),dkm,e,.0005,(-a+pi/2,0,0))
    tube('bit',[(-.12,0,0),(-.178,0,0)],.0030,stl,e);tube('bs',[(-.13+(-.040)*i/40,.0032*math.cos(i*.9),.0032*math.sin(i*.9)) for i in range(41)],.0009,stl,e,res=2)
    for k in range(5):box('vt',(.0028,.064,.024),(.050+k*.0065,0,.004),blk,e,.001)
    H=[((.018,0,-.022),.030,.0195,.8),((.021,0,-.040),.0225,.0180,.85),((.026,0,-.062),.0205,.0175,.9),((.032,0,-.088),.0200,.0175,.9),((.036,0,-.108),.0225,.0190,.8),((.034,0,-.120),.034,.0245,.65)]
    loft('hd',H,c,e);loft('gr',[((x+.0035,y,z),a*.93,b*1.045,q) for (x,y,z),a,b,q in H[1:5]],blk,e,cap=False)
    for k in range(6):z=-.052-k*.009;box('gl',(.030,.0375,.0018),(.0285-(z+.075)*.18,0,z),blg,e,.0006)
    box('trg',(.014,.017,.026),(-.003,0,-.049),blk,e,.005,(0,-.12,0));box('sel',(.012,.044,.006),(.004,0,-.031),blg,e,.002)
    loft('b0',[((.028,0,-.1195),.044,.029,.55),((.026,0,-.126),.047,.0315,.5),((.026,0,-.134),.047,.0315,.5)],blk,e);loft('bt',[((.024,0,-.1345),.050,.0335,.45),((.024,0,-.137),.0515,.035,.42),((.024,0,-.158),.0515,.035,.42),((.024,0,-.163),.049,.0325,.45)],blk,e);box('bs',(.070,.0712,.009),(.024,0,-.1475),g,e,.002);box('bl',(.012,.06,.012),(-.022,0,-.130),g,e,.002)
    for x,z in((.070,-.018),(.012,-.022),(.030,-.114)):
        o=lathe('sc',[(0,.0012),(.0028,.0010),(.0032,0)],dkm,(x,-.0262 if z>-.03 else -.0215,z),e,14);o.rotation_euler=(pi/2,0,0)
    if png:   # strip of masking tape round the body
        v=[];NU,NV=10,10
        for i in range(NU+1):
            a=-pi/2+(i/NU-.5)*1.55
            for j in range(NV+1):
                x=-.013+.060*j/NV;C,S_=math.cos(a+pi),math.sin(a);q=2*pi*0;hz,hy=.0340+.0007+.0005*x/.05,.0305+.0010+.0008*x/.05;th=(i/NU-.5)*1.45;v.append((x,-hy*abs(math.cos(th))**.75,.001+hz*abs(math.sin(th))**.75*(1 if th>0 else -1)))
        uvmesh('tape',v,NU,NV,imgmat('t_'+png,os.path.abspath(png),0,.85),e)
    return e
# ------------------------------------------------------------------ hanging tools (origin = where they hang on the board)
def peg(x,z,l=.045):
    tube('pg',[(x,.0,z),(x,-l,z),(x,-l-.004,z+.010)],.0024,stl)
def hammer(parent=None,loc=(0,0,0)):
    e=empty('hammer',loc,parent)
    loft('hh',[((0,0,-.205),.0135,.0105,.9),((0,0,-.200),.0165,.0125,.9),((0,0,-.12),.0140,.0110,.95),((0,0,-.03),.0110,.0085,1),((0,0,.06),.0125,.0090,.9),((0,0,.089),.0120,.0085,.9)],wdh,e)
    o=lathe('hf',[(0,0),(.0150,.0),(.0165,.002),(.0165,.012),(.0130,.016),(.0120,.030),(.0145,.036),(.0145,.040),(0,.040)],stl,(-.062,0,.070),e,40);o.rotation_euler=(0,pi/2,0)
    loft('hc',[((-.024,0,.070),.0165,.0135,.7),((0,0,.070),.0175,.0150,.6),((.022,0,.071),.0160,.0135,.7)],stl,e,'x')
    for s in(-1,1):
        v=[];f=[];n_=10
        for i in range(n_+1):
            u=i/n_;x=.018+.052*u;z=.076-.040*u*u;w=.0115*(1-.55*u);h=.0115*(1-.86*u);y0=s*(.0008+.0055*u);
            v+=[(x,y0,z-h),(x,y0+s*w,z-h),(x,y0+s*w,z+h*.6),(x,y0,z+h*.6)]
        for i in range(n_):
            for j in range(4):a=i*4+j;b=i*4+(j+1)%4;f.append((a,b,b+4,a+4))
        f+=[(0,1,2,3),(n_*4+3,n_*4+2,n_*4+1,n_*4)];mesh('cw',v,f,stl,e,True,1)
    knt=mat('knit','#f2799b',.95,sheen=.6);kn2=mat('knit2','#ffd34d',.95,sheen=.6)   # Gran's crocheted grip
    for k in range(17):
        z=-.190+k*.0072;r=.0165+.0008*math.sin(k*1.7);tube('kr',[(r*math.cos(a/14*2*pi)*1.05,.86*r*math.sin(a/14*2*pi),z+.0016*math.sin(a*3)) for a in range(14)],.0043,kn2 if k%5 in(2,) else knt,e,cyc=True,res=4)
    return e
def saw(parent=None,loc=(0,0,0)):
    e=empty('saw',loc,parent);T=[(-.215,-.018)];n_=70
    for i in range(n_):x=-.215+.315*i/n_;T+=[(x+.0012,-.0232-.050*i/n_),(x+.0045,-.0185-.050*i/n_)]
    flat('bl',[T+[(.100,-.070),(.110,.034),(-.205,.012)]],.0022,stl,e,.0002)
    flat('hd',[[(.085,.030),(.100,.046),(.128,.050),(.150,.040),(.172,.046),(.186,.034),(.182,.014),(.172,-.012),(.176,-.040),(.190,-.062),(.178,-.080),(.152,-.078),(.128,-.066),(.104,-.074),(.086,-.066),(.082,-.02)],[(.128,.020),(.146,.022),(.152,.006),(.147,-.022),(.152,-.046),(.136,-.050),(.122,-.038),(.118,-.006)][::-1]],.022,wdh,e,.004,smooth=True)
    for x,z in((.103,.018),(.100,-.030),(.110,-.052)):o=lathe('sb',[(0,.0015),(.005,.0012),(.0055,0)],brs,(x,-.0112,z),e,18);o.rotation_euler=(pi/2,0,0)
    return e
def screwdriver(c,l,parent=None,loc=(0,0,0),flw=False):
    e=empty('sd',loc,parent);m=mat('sd'+c,c,.12,coat=.8);v=[];N=36;f=[];pr=[(0,.0),(.010,.0005),(.0135,.005),(.0145,.02),(.0135,.055),(.0140,.080),(.0105,.092),(.0085,.098),(.0105,.104),(.0095,.108),(0,.108)]
    for r,z in pr:
        for j in range(N):a=2*pi*j/N;q=r*(1-.10*(.5+.5*math.cos(a*6)) if .004<z<.088 else 1);v.append((q*math.cos(a),q*math.sin(a),.108-z-.02))
    for i in range(len(pr)-1):
        for j in range(N):f.append((i*N+j,(i+1)*N+j,(i+1)*N+(j+1)%N,i*N+(j+1)%N))
    mesh('sh',v,f,m,e);tube('sf',[(0,0,-.02),(0,0,-.02-l)],.0030,stl,e);box('tip',(.0075,.0016,.012),(0,0,-.024-l),stl,e,.0004);return e
def spanner(L,parent=None,loc=(0,0,0)):
    e=empty('sp',loc,parent);R=.019*L/.2;h=L/2
    jaw=[(-R*.42,h+R*.95),(-R*.42,h+R*.05),(-R*.2,h-R*.18),(R*.2,h-R*.18),(R*.42,h+R*.05),(R*.42,h+R*.95),(R*.8,h+R*.75),(R*1.08,h),(R*.85,h-R*.8),(R*.42,h-R*1.35)]
    ring=circ(R*.92,18,0,-h,pi/2-.5,-3*pi/2+.5);flat('sp',[jaw+[(R*.34,0)]+ring+[(-R*.34,0)]+[(-R*.42,h-R*1.35),(-R*.85,h-R*.8),(-R*1.08,h),(-R*.8,h+R*.75)],circ(R*.52,6,0,-h)],.007,stl,e,.0012);return e
def pliers(c,parent=None,loc=(0,0,0)):
    e=empty('pl',loc,parent);m=mat('pl'+c,c,.5,coat=.2)
    for s in(-1,1):
        flat('ja',[[(0,.0),(s*.014,.004),(s*.0155,.022),(s*.012,.045),(s*.005,.066),(s*.0006,.066),(s*.0006,.0)] if s>0 else [(0,.0),(s*.0006,.066),(s*.005,.066),(s*.012,.045),(s*.0155,.022),(s*.014,.004)]],.009,stl,e,.0012)
        tube('hn',[(s*-.004,0,.004),(s*.013,0,-.018),(s*.022,0,-.05),(s*.023,0,-.09),(s*.016,0,-.120)],.0066,m,e,rad=[.7,.95,1.05,1,.9])
    o=lathe('pv',[(0,.007),(.0075,.0065),(.0085,.0)],dkm,(0,0,.010),e,24);o.rotation_euler=(pi/2,0,0);return e
def brush(parent=None,loc=(0,0,0)):
    e=empty('br',loc,parent);flat('bh',[[(-.007,.115),(-.010,.10),(-.0085,.07),(-.012,.045),(-.030,.018),(-.031,.0),(.031,.0),(.030,.018),(.012,.045),(.0085,.07),(.010,.10),(.007,.115)],circ(.0035,10,0,.104)[::-1]],.013,mat('brh','#e23b32',.25,coat=.7),e,.003,smooth=True);box('fe',(.064,.016,.030),(0,0,-.014),stl,e,.002)
    b=mat('bris','#e9cf9b',.9,bump=.9,scale=220);loft('bb',[((0,0,-.028),.030,.0070,.4),((0,0,-.060),.031,.0070,.4),((0,0,-.082),.029,.0040,.5)],b,e);loft('bp',[((0,0,-.066),.0314,.0074,.4),((0,0,-.084),.0288,.0042,.5)],mat('pnt','#ffffff',.4,coat=.4),e);return e
def trowel(parent=None,loc=(0,0,0)):
    e=empty('tr',loc,parent);loft('th',[((0,0,.118),.006,.006,1),((0,0,.114),.0125,.0125,1),((0,0,.09),.0145,.0145,1),((0,0,.05),.0125,.0125,1),((0,0,.022),.0135,.0135,1),((0,0,.018),.009,.009,1)],mat('trh','#ffb000',.35,coat=.4),e)
    for k in range(9):   # painted daisies on the handle
        a=-pi/2+(k%3-1)*.62;z=.036+.027*(k//3)+.006*(k%2);x,y=.0142*math.cos(a),.0142*math.sin(a)
        for q in range(5):b=q/5*2*pi;ball('dp',(.0019,.0012,.0019),(x+.0028*math.cos(b),y+.0002,z+.0028*math.sin(b)),mat('dais','#ffffff',.5),e,8)
        ball('dc',.0014,(x,y-.0008,z),mat('daic','#e2486f',.5),e,8)
    tube('ts',[(0,0,.02),(0,-.004,0),(0,.0,-.015)],.0042,stl,e);v=[];NU,NV=14,10
    for i in range(NU+1):
        u=i/NU;w=.030*(1-max(0,(u-.55)/.45)**2.2)**.6*(.55+.45*min(1,u*5))+.0005
        for j in range(NV+1):q=(j/NV-.5)*2;v.append((w*q,-.004+.010*q*q*(w/.03),-.008-.125*u))
    o=uvmesh('tb',v,NU,NV,stl,e);d=o.modifiers.new('s','SOLIDIFY');d.thickness=.0015;return e
def level(parent=None,loc=(0,0,0)):
    e=empty('lv',loc,parent);y=mat('lvy','#ffb400',.35,coat=.4);box('lb',(.43,.020,.048),(0,0,0),y,e,.003);box('l2',(.38,.0215,.020),(0,0,0),mat('lvd','#d98f00',.4),e,.003)
    for s in(-1,1):box('le',(.012,.024,.052),(s*.218,0,0),blk,e,.002)
    vi=mat('vial','#c8f03a',.05,coat=1,emit=.25)
    for x,r in((0,0),(-.15,pi/2),(.15,pi/2)):
        box('vw',(.056,.0225,.030) if r==0 else(.034,.0225,.034),(x,0,0),blk,e,.003);tube('vi',[(-.020,0,0),(.020,0,0)] if r==0 else[(0,0,-.013),(0,0,.013)],.0065,vi,e).location=(x,-.0085,0);ball('bu',(.005,.0022,.0032),(x+.001,-.0148,.0012),mat('bub','#ffffff',.1,emit=.4),e,12)
    return e
# ------------------------------------------------------------------ workshop
BW,BH,BZ=1.0,1.24,.05
TL=dict(level=(0,-.012,1.035),saw=(.012,-.004,.885),sd1=(-.238,-.018,.70),sd2=(-.300,-.018,.70),hammer=(.262,-.018,.600),drill=(.035,-.042,.665),brush=(-.255,-.012,.310),trowel=(-.125,-.018,.330),pliers=(.030,-.010,.310),spanner=(.160,-.006,.295))
T={};T['level']=level(None,TL['level']);T['saw']=saw(None,TL['saw']);T['sd1']=screwdriver('#e2332b',.11,None,TL['sd1']);T['sd2']=screwdriver('#ffae00',.085,None,TL['sd2']);T['hammer']=hammer(None,TL['hammer']);T['drill']=drill('#ff5a00','tape.png' if os.path.exists('tape.png') else None,None,TL['drill']);T['drill'].scale=(1.2,)*3;T['brush']=brush(None,TL['brush']);T['trowel']=trowel(None,TL['trowel']);T['pliers']=pliers('#2fa84f',None,TL['pliers']);T['spanner']=spanner(.22,None,TL['spanner'])
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8,roll=0):
    co.location=loc;q=(V(tgt)-V(loc)).to_track_quat('-Z','Y');co.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
if len(sys.argv)>1 and sys.argv[1]=='masks':
    c.samples=2;c.use_denoising=False;S.render.film_transparent=True;cam.type='ORTHO';cam.ortho_scale=BH;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.resolution_x=1600;S.render.resolution_y=1984;cam.dof.use_dof=False;look((0,-2,BZ+BH/2),(0,0,BZ+BH/2),50);os.makedirs('mk',exist_ok=True)
    for k in T:
        for q in T:tree(T[q],q==k)
        S.render.filepath=os.path.abspath(f'mk/{k}.png');bpy.ops.render.render(write_still=True)
    sys.exit()
for x,z in((-.17,1.062),(.17,1.062),(-.10,.905),(.108,.90),(-.238,.700),(-.300,.700),(.247,.652),(.277,.652),(.070,.62),(-.255,.413),(-.125,.352),(.023,.316),(.160,.183)):peg(x,z)
tube('pgd',[(.070,0,.62),(.070,-.066,.62)],.0026,stl)
bdm=imgmat('board',os.path.abspath('board.png'),0,.55);B_(bdm,'Coat Weight').default_value=.12
quad('board',BW,BH,(0,0,BZ),bdm);fr_=mat('frm','#e9b872',.5,bump=.08,scale=5,kind='wood',c2='#d9a25a')
for x in(-1,1):box('bf',(.030,.030,BH+.06),(x*(BW/2+.015),-.004,BZ+BH/2),fr_,None,.004)
for z in(BZ-.015,BZ+BH+.015):box('bf',(BW,.030,.030),(0,-.004,z),fr_,None,.004)
wl=mat('wl','#efe3cf',.9,bump=.2,scale=60)
for i in range(18):box('pl',(.158,.02,2.6),(-1.36+i*.16,.035,.4),wl,None,.004)
bn=mat('bench','#d9a463',.45,bump=.10,scale=4.5,kind='wood',c2='#c58c49',coat=.2)
for i in range(4):box('bt',(2.4,.150,.045),(0,-.075-.152*i,-.0225),bn,None,.004)
FY=-.612;brn=mat('benf','#f1ead9',.6,bump=.05)
box('ap',(2.4,.03,.05),(0,FY+.02,-.07),brn,None,.003)
for x in(-.80,.80):box('fr',(1.14,.03,.21),(x,FY+.02,-.15),brn,None,.003)
box('fb',(2.4,.03,.9),(0,FY+.02,-.70),brn,None,.003)
# drawer
DW=.44;DR=empty('drawer',(0,FY,0));df=mat('drf','#ff8f6b',.45,coat=.2,bump=.04);box('df',(DW,.022,.155),(0,0,-.172),df,DR,.004);box('dp',(DW-.07,.006,.10),(0,-.012,-.172),mat('drf2','#f57f5a',.45,coat=.2),DR,.003)
for s in(-1,1):box('ds',(.014,.56,.115),(s*(DW/2-.012),.285,-.180),bn,DR,.002)
box('dbk',(DW-.03,.014,.115),(0,.555,-.180),bn,DR,.002);box('dbt',(DW-.03,.55,.008),(0,.285,-.232),bn,DR,0);box('felt',(DW-.045,.54,.004),(0,.285,-.226),mat('felt','#2d7f63',.98,sheen=.5,bump=.4,scale=260),DR,0)
lathe('kn',[(0,.024),(.010,.024),(.0165,.018),(.0165,.013),(.007,.008),(.006,0)],mat('knob','#fdf8ef',.12,coat=1),(0,-.014,-.172),DR,32).rotation_euler=(pi/2,0,0)
for q in range(5):b=q/5*2*pi;o=ball('kd',(.0036,.0012,.0036),(.0062*math.cos(b),-.0385,-.172+.0062*math.sin(b)),mat('kdp','#3a66c9',.3,coat=.5),DR,12)
ball('kc',(.003,.0016,.003),(0,-.0386,-.172),mat('kdc','#ffcf3a',.3),DR,12)
D3=[]
for i,(cl,x,y,rz) in enumerate((('#18a999',.022,.142,.05),('#e5263c',.010,.314,-.04),('#8a4fd0',.020,.484,.03))):
    h=empty('dh',(x,y,-.188),DR);h.rotation_euler=(-pi/2,0,rz);dr_=drill(cl,f'spare{i+1}.png' if os.path.exists('spare1.png') else None,h,(0,0,.055));h.scale=(.88,)*3;D3.append(h)
rib=mat('rib','#ffd84a',.35,sheen=.3,coat=.3)   # a bow on the first one
# ------------------------------------------------------------------ tea for two on the bench
TEA=empty('tea',(0,-.30,0));por=mat('por','#fbf5ea',.12,coat=.8);tm=mat('tea_','#8a4312',.05,coat=1)
def mug(x,y,c,rz,parent):
    e=empty('mug',(x,y,0),parent);e.rotation_euler=(0,0,rz);m=mat('mg'+c,c,.18,coat=.8);lathe('mb',[(0,.0),(.036,.0),(.039,.003),(.041,.03),(.0415,.088),(.0405,.090),(.0385,.088),(.037,.02),(0,.012)],m,(0,0,0),e);tube('mh',[(.039,0,.074),(.060,0,.078),(.070,0,.055),(.062,0,.028),(.040,0,.020)],.0052,m,e);lathe('mt',[(0,.076),(.0385,.076)],tm,(0,0,0),e)
    for k in range(8):
        a=k/8*2*pi;ball('md',(.0065,.0065,.0065),(.0372*math.cos(a),.0372*math.sin(a),.048),mat('mdot','#ffffff',.2,coat=.6),e,14)
    return e
mug(-.075,.02,'#3a66c9',2.6,TEA);mug(.075,.02,'#ff6f61',.55,TEA)
sp_=mat('sponge','#e0ad5a',.95,bump=.9,scale=130,c2='#c98f3f');crm=mat('cream','#fff6e6',.5,sss=.2);jam=mat('jam','#a3142a',.2,coat=.7);ici=mat('ici','#fffaf0',.6,sss=.2,bump=.3,scale=90)
def slicecake(x,y,rz):
    e=empty('sl',(x,y,.0),TEA);lathe('pl',[(0,.004),(.048,.004),(.056,.006),(.080,.014),(.0815,.0165),(.056,.0095),(0,.0075)],por,(0,0,0),e);tube('pr',[(.0790*math.cos(a/20*2*pi),.0790*math.sin(a/20*2*pi),.0158) for a in range(20)],.0012,mat('rimr','#ff8f6b',.2,coat=.6),e,cyc=True)
    h=empty('w',(0,.036,.0085),e);h.rotation_euler=(0,0,rz)
    for z0,z1,m,dr_ in((0,.024,sp_,0),(.024,.028,crm,.0015),(.028,.031,jam,.001),(.031,.054,sp_,0),(.054,.058,ici,.0015)):
        v=[(0,0,z0),(0,0,z1)];n_=8
        for j in range(n_+1):a=-pi/2+(-.40+.80*j/n_);r=.082+dr_;v+=[(r*math.cos(a),r*math.sin(a),z0),(r*math.cos(a),r*math.sin(a),z1)]
        mesh('s',v,[(2+2*j,4+2*j,5+2*j,3+2*j) for j in range(n_)]+[(0,4+2*j,2+2*j) for j in range(n_)]+[(1,3+2*j,5+2*j) for j in range(n_)]+[(0,2,3,1),(0,1,3+2*n_,2+2*n_)],m,h,smooth=False)
    ball('ras',(.009,.009,.010),(0,-.062,.066),mat('rasp','#d11f4a',.35,bump=1.2,scale=160,coat=.3),h,20)
    f=empty('fk',(.066,-.006,.0165),e);f.rotation_euler=(-.10,0,.12);tube('fh',[(0,-.075,0),(0,-.01,.003),(0,.028,.001)],.0023,stl,f,rad=[1.5,.8,1]);ball('ff',(.0085,.013,.0015),(0,.037,.001),stl,f,14);[tube('ft',[(q*.0052,.046,.001),(q*.0055,.074,.004)],.0011,stl,f) for q in(-1,0,1)]
slicecake(-.092,-.125,.35);slicecake(.092,-.125,-.25)
# teapot
TP=empty('tp',(.012,.155,0),TEA);TP.rotation_euler=(0,0,.35);tpm=mat('tpm','#ffae00',.15,coat=.9);lathe('tb',[(0,0),(.045,0),(.050,.004),(.078,.04),(.082,.066),(.070,.098),(.045,.114),(.040,.115)],tpm,(0,0,0),TP);lathe('tl',[(.044,.114),(.040,.124),(.02,.132),(.006,.134),(.007,.140),(.012,.146),(.008,.153),(0,.154)],tpm,(0,0,0),TP);tube('tsp',[(-.066,0,.045),(-.105,0,.060),(-.118,0,.095),(-.138,0,.112)],.0105,tpm,TP,rad=[1.5,1.15,.85,.75]);tube('thd',[(.062,0,.095),(.108,0,.105),(.120,0,.065),(.076,0,.030)],.0065,tpm,TP)
for k in range(9):a=k/9*2*pi;[ball('tdt',(.0070,.0070,.0070),(.0757*math.cos(a),.0757*math.sin(a),.060),mat('mdot','#ffffff'),TP,14)]
# her reading glasses, folded on the bench
GL=empty('gl',(-.215,-.36,0));gm=mat('glm','#7b2ec4',.2,coat=.7)
for s in(-1,1):tube('gr',[(s*.031+.024*math.cos(a/16*2*pi),0,.022+.0195*math.sin(a/16*2*pi)) for a in range(16)],.0022,gm,GL,cyc=True);tube('ga',[(s*.055,0,.028),(s*.056,.05,.024),(s*.052,.115,.006)],.0018,gm,GL)
tube('gb',[(-.008,0,.026),(0,-.001,.031),(.008,0,.026)],.002,gm,GL)
# steam: soft noise on see-through sheets
def steammat(name,seed):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];N=nt.nodes.new;tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3.2,3.2,1.15);no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;no.inputs['Detail'].default_value=3;no.inputs['Distortion'].default_value=1.2;r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.50;r.color_ramp.elements[1].position=.78
    nt.links.new(tc.outputs['UV'],mp.inputs[0]);nt.links.new(mp.outputs[0],no.inputs[0]);nt.links.new(no.outputs[0],r.inputs[0]);sp=N('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['UV'],sp.inputs[0])
    def ma(op,a,b=None):
        q=N('ShaderNodeMath');q.operation=op
        for i,z in enumerate((a,b)):
            if z is None:continue
            if hasattr(z,'links'):nt.links.new(z,q.inputs[i])
            else:q.inputs[i].default_value=z
        return q.outputs[0]
    ux=ma('SINE',ma('MULTIPLY',sp.outputs[0],pi));uz=ma('MULTIPLY',ma('SINE',ma('MULTIPLY',ma('POWER',sp.outputs[1],.55),pi)),1.0);k=ma('MULTIPLY',ma('MULTIPLY',ma('MULTIPLY',r.outputs[0],ma('POWER',ux,2.0)),uz),.55)
    em=N('ShaderNodeEmission');em.inputs[0].default_value=(1,.93,.82,1);em.inputs[1].default_value=1.1;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');ou=N('ShaderNodeOutputMaterial');nt.links.new(k,mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0]);m.cycles.emission_sampling='NONE';return m,mp
STM=[]
for i,x in enumerate((-.075,.075)):
    m,mp=steammat(f'st{i}',i);o=quad('steam',.10,.20,(x,.02,.080),m,TEA);o.visible_shadow=False;STM.append((mp,i))
def steam(t):
    for mp,i in STM:mp.inputs['Location'].default_value=(i*3.7+.05*math.sin(t),i*2.1,-t*.42)
# paper tag on the empty hammer outline
TAG=empty('tagp',(.262,-.030,.655));TI=quad('tq',.115,.150,(0,0,-.160),imgmat('tagi',os.path.abspath('tag.png'),0,.85) if os.path.exists('tag.png') else blk,TAG);box('tbk',(.115,.0008,.150),(0,.0006,-.085),mat('tbk','#f4e6c8',.9),TAG,0);tube('tst',[(-.004,.004,.004),(0,.0,-.012),(.0,-.001,-.020)],.0009,mat('string','#d8433c',.7),TAG)
# dust in the sun
dst=mat('dust','#ffe9c0',.9,emit=1.5);MC['dust'].cycles.emission_sampling='NONE';random.seed(4);DS=[ball('du',random.uniform(.0006,.0014),(0,0,0),dst,None,6) for _ in range(46)];DP=[(random.uniform(-.4,.4),random.uniform(-.8,-.15),random.random(),random.uniform(.5,1),random.uniform(0,6)) for _ in DS]
def dust(t):
    for o,(x,y,p,v,h) in zip(DS,DP):o.location=(x+.03*math.sin(t*.5+h),y,.1+((p*1.1+t*.022*v)%1.1));o.visible_shadow=False
# ------------------------------------------------------------------ my hallway
HX=V((40,0,0));HL=empty('hall',HX);ok=mat('oak','#b9783f',.40,bump=.08,scale=3.2,kind='wood',c2='#a3652f',coat=.25);random.seed(3)
for i in range(-9,10):o=box('fl',(.118,3.2,.02),(i*.120,.2,-.0105),ok if i%3 else mat('oak2','#c98a4e',.4,bump=.08,scale=2.7,kind='wood',c2='#b4753b',coat=.25),HL,.0015)
cor=mat('coral','#f2917c',.9,bump=.12,scale=90);box('hw',(3.2,.05,2.4),(0,.90,1.2),cor,HL,0);wsk=mat('wsk','#fff4e6',.5);box('sk',(3.2,.02,.13),(0,.868,.065),wsk,HL,.004)
DOOR=empty('door',(-.13,.02,0),HL);DOOR.rotation_euler=(0,0,.62);dm=mat('door','#2f7f86',.45,coat=.2,bump=.03);box('dd',(.82,.040,2.0),(-.41,0,1.012),dm,DOOR,.004);box('dpn',(.56,.008,.62),(-.41,-.022,.46),mat('door2','#286f76',.45,coat=.2),DOOR,.006)
for z in(.15,.77):box('dm',(.60,.012,.018),(-.41,-.024,z),dm,DOOR,.004)
for x in(-.70,-.12):box('dm',(.018,.012,.62),(x,-.024,.46),dm,DOOR,.004)
HD=empty('hd',(.075,-.02,.1635),HL);HD.rotation_euler=(0,0,.10);HDR=drill('#ff5a00','tape.png' if os.path.exists('tape.png') else None,HD)
cwb=mat('cweb','#ffffff',.6,emit=.25);MC['cweb'].cycles.emission_sampling='NONE';WEB=empty('web',(0,0,0),HD)
A_=V((-.120,.0,.0));PTS=[V((-.180,.0,.150)),V((-.085,.0,.150)),V((-.018,-.0,.110)),V((.02,0,.036))]
A0=V((-.075,-.012,.030));WR=[V((-.205,-.010,.150)),V((-.130,-.012,.165)),V((-.050,-.012,.150)),V((.010,-.012,.115)),V((.045,-.012,.060)),V((.050,-.012,.037))]
strands('w',[[A0,A0.lerp(p,.5)+V((0,0,-.002)),p] for p in WR],.00042,cwb,WEB)
strands('w2',[[A0.lerp(a,k),A0.lerp(a,k).lerp(A0.lerp(b,k),.5)*.985+A0*.015,A0.lerp(b,k)] for k in(.25,.4,.55,.7,.85) for a,b in zip(WR,WR[1:])],.00034,cwb,WEB)
SPI=empty('spi',(-.040,-.018,.10),HD);sbm=mat('spb','#2b1a22',.5,sheen=.4);ball('s1',(.0075,.0065,.0085),(0,0,0),sbm,SPI,18);ball('s2',(.0045,.0042,.0045),(0,-.001,-.0105),sbm,SPI,14)
for s in(-1,1):
    for k in range(4):tube('sl',[(s*.003,0,-.008+.003*k*.8),(s*(.013+.001*k),-.004,.002+.006*(k-1.0)),(s*(.019+.001*(k%2)),.001,-.014+.012*k)],.0008,sbm,SPI)
    ball('se',.0013,(s*.0017,-.0045,-.0118),mat('eye','#ffffff',.2,emit=.6),SPI,8)
STH=tube('sth',[(-.040,-.014,.150),(-.040,-.016,.125),(-.040,-.018,.10)],.0003,cwb,HD)
for s,x,y,w_,h_,cc in((0,.42,.62,.34,.24,'#c8955c'),(1,.46,.60,.24,.17,'#d8a96e')):o=box('par',(w_,.26,h_),(x,y,h_/2+(.24 if s else 0)),mat('kr'+cc,cc,.85,bump=.2,scale=40),HL,.004,(0,0,.12-.3*s));box('pt',(.045,.262,h_+.002),(x,y,h_/2+(.24 if s else 0)),mat('ptape','#e7cfa0',.3,coat=.3),HL,.002,(0,0,.12-.3*s))
UM=empty('um',(.215,.80,0),HL);UM.rotation_euler=(-.08,.10,0);lathe('ub',[(0,.02),(.006,.05),(.020,.16),(.036,.46),(.030,.60),(.012,.66),(0,.66)],mat('umb','#ffc93c',.6,sheen=.3),(0,0,0),UM,20);tube('uh',[(0,0,.64),(0,0,.80),(.02,0,.85),(.055,0,.84),(.062,0,.80)],.009,wdh,UM);tube('ut',[(0,0,0),(0,0,.05)],.004,stl,UM)
# ------------------------------------------------------------------ phone table
def screenm(png):
    m=imgmat('m_'+png,os.path.abspath(png),emit=1.3,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
OA=V((30,0,0));tb=mat('tbw','#ffb09a',.55,bump=.12,scale=5,kind='wood',c2='#f9a38c')
for i in range(-5,6):box('bd',(.115,1.6,.03),OA+V((i*.118,.2,-.0155)),tb,None,.002)
MO=empty('mob',OA+V((0,0,.004)));box('mbb',(.078,.160,.008),(0,0,0),mat('mbk','#0c0d10',.15,coat=.8),MO,.006);SC={}
def scr(name,png,y0,y1,z=.0046):
    o=uvmesh('ms',[(-.0355,y0,z),(.0355,y0,z),(-.0355,y1,z),(.0355,y1,z)],1,1,screenm(png),MO);SC[name]=o;return o
for q in('chat1','chat2','lock','rec1','rec2','gran1','gran2'):scr(q,q+'.png',-.0765,.0765)
yh=.0765-.153*210/1540;scr('hdr','hdr.png',yh,.0765);scr('thread0','thread0.png',-.0765,yh);scr('thread','thread.png',-.0765,yh)
TH=bpy.data.images.load(os.path.abspath('thread.png')).size[1];VIEW=1330/TH
def scroll(p,last):   # p 0..1 through the whole thread
    v1=1-p*(1-VIEW);v0=v1-VIEW
    for n_ in('thread0','thread'):
        d=SC[n_].data.uv_layers[0].data
        for i,(u,w) in enumerate(((0,v0),(1,v0),(1,v1),(0,v1))):d[i].uv=(u,w)
    screen('thread' if last else 'thread0','hdr')
def screen(*n):
    for k,o in SC.items():o.hide_render=k not in n
mg_=mug(.105,.115,'#3a66c9',.4,None);mg_.location=OA+V((.105,.115,0))
KEY=empty('key',OA+V((-.078,.098,.004)));KEY.rotation_euler=(0,0,2.2);tube('kr',[(.011*math.cos(a/12*2*pi),.011*math.sin(a/12*2*pi),0) for a in range(12)],.0024,brs,KEY,cyc=True);tube('ks',[(.012,0,0),(.05,0,0)],.0022,brs,KEY);[box('kt',(.004,l,.002),(.040+.007*i,-l/2,0),brs,KEY,.0004) for i,l in enumerate((.010,.007))]
HM2=empty('hm2',OA+V((.040,-.076,.0305)));h_=hammer(HM2);h_.rotation_euler=(-pi/2,0,0);HM2.rotation_euler=(0,0,.72)
BOW=empty('bow',(0,0,.0),HM2)
for s in(-1,1):tube('b1',[(0,.036,.012),(s*.018,.052,.022),(s*.034,.040,.016),(s*.020,.030,.012),(0,.036,.012)],.0030,rib,BOW);tube('b2',[(0,.036,.012),(s*.012,.018,.010),(s*.016,.002,.006)],.0026,rib,BOW)
ball('bk',(.006,.006,.005),(0,.036,.014),rib,BOW,14)
# ------------------------------------------------------------------ lights
def area(n,loc,tgt,e,size,c_):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c_)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
su=bpy.data.lights.new('sun','SUN');su.angle=.012;SU=bpy.data.objects.new('sun',su);col.objects.link(SU);SD=V((.55,.95,-.62)).normalized();SU.rotation_euler=SD.to_track_quat('-Z','Y').to_euler()
# window bars that throw a pane pattern on the board (seen only by shadow rays)
gb=mat('gobo','#000000',1);GO=empty('gobo',V((.05,-.03,.62))-SD*2.2);GO.rotation_euler=(SD).to_track_quat('Y','Z').to_euler()
for s in(-1,1):box('g',(3,.02,6),(s*(1.5+.40),0,0),gb,GO,0);box('g',(3,.02,3),(0,0,s*(1.5+.52)),gb,GO,0)
box('g',(.045,.02,2),(-.21,0,0),gb,GO,0);box('g',(2,.02,.045),(0,0,.235),gb,GO,0)
for o in GO.children:o.visible_camera=False;o.visible_glossy=False;o.visible_diffuse=False
FL=area('fil',(-.9,-1.9,1.5),(0,0,.5),14,1.4,'#ffe9cf');RM=area('rim',(1.0,-.6,1.3),(0,-.1,.5),5,.5,'#9fc4ff');DK=area('dk',OA+V((-.45,.40,.6)),OA,2.8,.45,'#fff0de')
HK=area('hk',HX+V((-.95,-.9,1.2)),HX+V((.05,0,.1)),17,.55,'#ffe0b8');HF=area('hf',HX+V((1.1,-1.3,1.0)),HX+V((0,.2,.2)),7,1.2,'#cfe0ff')
TK=area('tk',(-.55,-.95,.62),(0,-.33,.05),0,.30,'#ffd9a3');DL=area('dl',(0,-1.0,.75),(0,-.85,-.2),0,.5,'#fff1dc')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#b8c4d8');bg.inputs[1].default_value=.22
cam.dof.use_dof=True;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';S.render.use_persistent_data=True
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
