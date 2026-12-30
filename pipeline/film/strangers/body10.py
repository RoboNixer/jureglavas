def img(name,png,rough=.7,alpha=False,sx=1,sy=1,sheen=0,obj=False):
    m=imgmat(name,os.path.abspath(png),0,rough);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE')
    if sx!=1 or sy!=1 or obj:
        tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(tc.outputs['UV'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector'])
    if alpha:L.new(t.outputs['Alpha'],B_(m,'Alpha'))
    if sheen:B_(m,'Sheen Weight').default_value=sheen
    return m
def wood_(name,c,sc=1.0,rough=.55,coat=.1,rot=0,lo=.45):
    m=mat(name,c,rough,coat=coat);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);mp.inputs['Rotation'].default_value=(0,0,rot);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('grain.png'),check_existing=True);t.projection='BOX';t.projection_blend=.1;L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);r=N.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.45;r.color_ramp.elements[0].color=tuple(q*lo for q in k[:3])+(1,);r.color_ramp.elements[1].color=k;L.new(t.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
def paperm(name,png,back):   # picture in front, plain paper behind, a little light shines through
    m=img(name,png,.8);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE');ge=N.new('ShaderNodeNewGeometry');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin(back);L.new(ge.outputs['Backfacing'],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],B_(m,'Base Color'));return m
def recalc(o):
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def extr(n,pts,h,m,parent,bev=.002):   # flat shape in xz, thickness h towards -y
    k=len(pts);o=mesh(n,[(x,0,z) for x,z in pts]+[(x,-h,z) for x,z in pts],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],m,parent,False,0,bev);return recalc(o)

def tiled(n,w_,h_,m,rep,parent):
    o=quad(n,w_,h_,m,parent)
    for l,u in zip(o.data.uv_layers.active.data,((0,0),(1,0),(1,1),(0,1))):l.uv=(u[0]*w_/rep,u[1]*h_/rep)
    return o
def card_(png,w,h,parent,m=None,t=.0008):   # stiff card standing on its lower edge
    e=empty('cd',(0,0,0),parent);quad('q',w,h,m or img('c_'+png,png,.75),e);box('b',(w,t,h),(0,t*.6,h/2),mat('cback','#f2ead8',.9),e,0);return e
def tent(png,w,h,parent):
    e=card_(png,w,h,parent);e.rotation_euler=(-.22,0,0);return e
tapem=mat('tape','#fff3c8',.35);B_(tapem,'Alpha').default_value=.6
gold=mat('goldf','#c98a2c',.24,metal=1,bump=.10,scale=90);goldd=mat('goldd','#8a5a18',.35,metal=1,bump=.10,scale=70);wce=mat('wceram','#f6f1e6',.2,coat=.8);wht=mat('whitep','#f3efe6',.38,coat=.25,bump=.02,scale=25)
def frame(parent,w,h,prof,m,m2,corner=True):   # mitred picture frame round an opening w x h (centre at the origin), prof = [(out from the opening, towards the room)]
    e=empty('frm',(0,0,0),parent);k=len(prof);v=[];C=((-1,-1),(1,-1),(1,1),(-1,1))
    for sx,sz in C:v+=[(sx*(w/2+o),-d,sz*(h/2+o)) for o,d in prof]
    f=[(c*k+i,((c+1)%4)*k+i,((c+1)%4)*k+i+1,c*k+i+1) for c in range(4) for i in range(k-1)];o=mesh('fr',v,f,m,e,False);recalc(o)
    n=lambda L:max(6,int(L/.016))
    for sx,sz in((0,-1),(0,1),(-1,0),(1,0)):   # a row of beads along the inner edge
        L=(w if sx==0 else h);q=n(L)
        for i in range(q):t_=(-.5+(i+.5)/q)*L;x,z=(t_,sz*(h/2+.007)) if sx==0 else (sx*(w/2+.007),t_);ball('bd',(.0052,.0042,.0052),(x,-prof[1][1]-.001,z),m2,e,10)
    return e
PROF=[(0,.012),(.004,.020),(.013,.020),(.018,.026),(.030,.034),(.044,.036),(.052,.030),(.055,.022),(.060,.020),(.062,.006),(.062,0)]
# ==== A the living room wall: y=0 wall, mantelpiece top z=ZM, frame centre z=ZF
CA=setcol('A');Ao=empty('A',(0,0,0));ZM=1.20;ZF=1.60;PWI,PHE=.36,.45
wp=img('wallm','x_wallp.png',.8);tiled('wall',3.6,2.8,wp,.60,Ao).location=(.06,0,.10)
FR=empty('FR',(0,-.004,ZF),Ao);frame(FR,PWI,PHE,PROF,gold,goldd)
pstk=img('pstk','x_stock.jpg',.30);pus=img('pus','x_usc.jpg',.30);B_(pstk,'Coat Weight').default_value=.35;B_(pus,'Coat Weight').default_value=.35
P1=quad('p1',PWI+.004,PHE+.004,pstk,FR);P1.location=(0,-.010,-PHE/2-.002);P2=quad('p2',PWI+.004,PHE+.004,pus,FR);P2.location=(0,-.0115,-PHE/2-.002)
PLQ=empty('plq',(0,-.040,-PHE/2-.030),FR);PLQ.rotation_euler=(-.10,0,0);bp_=box('pb',(.215,.004,.040),(0,.002,0),mat('plqm','#f0c566',.22,metal=1,bump=.03,scale=200),PLQ,.0015);q=quad('pt',.206,.036,img('plqt','plaque.png',.5,True),PLQ);q.location=(0,-.0008,-.018)
for s in(-1,1):ball('sc',(.0026,.0015,.0026),(s*.101,-.0006,0),goldd,PLQ,12)
WHO=empty('who',(.0,-.0135,PHE/2-.075),FR);WHO.rotation_euler=(0,.035,0);quad('w',.290,.0957,img('whom','x_n_who.png',.8),WHO).location=(0,0,-.048)
for x in(-.135,.135):o=box('tp',(.045,.0003,.018),(x,-.001,.046),tapem,WHO,0);o.rotation_euler=(0,.6*(1 if x<0 else -1),0)
USN=empty('usn',(-.0,-.0135,PHE/2-.062),FR);USN.rotation_euler=(0,-.04,0);quad('w',.215,.0887,img('usm','x_n_us.png',.8),USN).location=(0,0,-.044)
for x in(-.098,.098):o=box('tp',(.045,.0003,.018),(x,-.001,.043),tapem,USN,0);o.rotation_euler=(0,.6*(1 if x<0 else -1),0)
# mantelpiece
MT=empty('mt',(0,0,0),Ao)
box('m1',(1.56,.235,.034),(0,-.1175,ZM-.017),wht,MT,.006);box('m2',(1.50,.20,.022),(0,-.10,ZM-.045),wht,MT,.006);box('m3',(1.46,.17,.020),(0,-.085,ZM-.066),wht,MT,.008);box('fz',(1.42,.13,.34),(0,-.065,ZM-.246),wht,MT,.004)
box('fp',(.90,.008,.21),(0,-.133,ZM-.236),wht,MT,.004)
for k in range(60):x=-.70+k*1.40/59;box('dt',(.012,.012,.012),(x,-.150,ZM-.086),wht,MT,.002)
for s in(-1,1):
    box('pl',(.20,.13,1.0),(s*.61,-.065,.425),wht,MT,.004);[box('fl',(.014,.010,.72),(s*.61+dx,-.133,.45),wht,MT,.004) for dx in(-.055,-.02,.02,.055)]
    box('pt',(.22,.145,.05),(s*.61,-.072,.90),wht,MT,.005)
tl=mat('tilec','#ff7a2a',.12,coat=1,bump=.04,scale=30);random.seed(3)
for s in(-1,1):
    for j in range(8):o=box('t',(.118,.010,.118),(s*.450,-.050,.86-j*.122),tl,MT,.003);o.rotation_euler=(random.uniform(-.02,.02),0,random.uniform(-.02,.02))
for i in range(6):o=box('t',(.118,.010,.118),(-.305+i*.122,-.050,.86+.0),tl,MT,.003);o.rotation_euler=(random.uniform(-.02,.02),0,random.uniform(-.02,.02))
iron=mat('iron','#191a1d',.45,metal=.6,bump=.1,scale=80);box('bk',(1.2,.01,1.0),(0,-.02,.43),iron,MT,0);tube('ar',[(-.375,-.055,.0),(-.375,-.055,.55),(-.30,-.055,.74),(0,-.055,.79),(.30,-.055,.74),(.375,-.055,.55),(.375,-.055,0)],.012,iron,MT)
glow=mat('ember','#ff7a1e',.9,emit=0);box('em',(.50,.03,.10),(0,-.10,.34),glow,MT,.02)
FI=bpy.data.lights.new('fire','AREA');FI.energy=0;FI.size=.35;FI.color=lin('#ff8a3a')[:3];FIo=bpy.data.objects.new('fire',FI);col.objects.link(FIo);FIo.location=(0,-.22,.45);FIo.rotation_euler=(-pi/2-.5,0,0);FIo.visible_camera=False
def group(n):return empty(n,(0,-.115,ZM),Ao)
# always: blue-white jar with a spoonful of dried hydrangea? no: brass candlesticks left and right of the frame, at the edges
ALW=group('alw');cgr=mat('candle','#fff2dc',.5,sss=.3);CF=[]
flm=mat('flame','#ffb43a',.5,emit=14);MC['flame'].cycles.emission_sampling='NONE'
for x in(-.46,.46):
    e=empty('cs',(x,.02,0),ALW);lathe('c',spl([(0,0),(.042,0),(.045,.006),(.034,.012),(.012,.022),(.010,.05),(.016,.06),(.010,.07),(.009,.13),(.016,.145),(.020,.155),(.011,.158)],4),brass,(0,0,0),e);lathe('k',[(.0105,.150),(.0105,.33),(.008,.334),(0,.332)],cgr,(0,0,0),e,20);CF.append(ball('fl',(.0055,.0055,.014),(0,0,.350),flm,e,12))
# June: a jug of peonies, a card, torn wrapping paper with ribbon
JU=group('june');jg=empty('jg',(.250,.01,0),JU);lathe('j',spl([(0,0),(.034,0),(.044,.012),(.049,.045),(.040,.085),(.033,.100),(.037,.115),(.033,.115),(.029,.096),(.043,.04),(0,.02)],4),wce,(0,0,0),jg);tube('jh',[(.036,0,.095),(.066,0,.09),(.066,0,.05),(.047,0,.035)],.0055,wce,jg)
gst=mat('gst','#3f8f3a',.6)
def peony(p,x,y,z,r,c,seed):
    random.seed(seed);e=empty('po',(x,y,z),p);e.rotation_euler=(random.uniform(-.1,.5),random.uniform(-.4,.4),random.uniform(0,6));m=mat('pe'+c,c,.6,sss=.15,sheen=.2);tube('st',[(-x*.75,-y*.75,-z+.07),(-x*.3,-y*.3,-z*.45),(0,0,-.005)],.0022,gst,p).location=(x,y,z)
    for ring,(n,R0,tilt,sz) in enumerate(((7,.62,1.12,.62),(7,.44,.78,.56),(6,.27,.46,.48),(5,.12,.2,.36))):
        for k in range(n):
            a=k*2*pi/n+ring*.5+random.uniform(-.12,.12);t_=tilt+random.uniform(-.1,.1);s=sz*r*random.uniform(.92,1.1)
            def f(u,v,a=a,t_=t_,s=s,R0=R0):
                w=(u-.5)*2;l=v;wd=s*.78*math.sin(pi*min(1,.18+l*.72))**.8;x_=w*wd;h_=l*s*1.25;cup=.30*s*(w*w)+.25*s*l*l+.05*s*math.sin(w*9+l*7+k);out=R0*r*.35+h_*math.sin(t_)-cup*math.cos(t_);z_=h_*math.cos(t_)+cup*math.sin(t_)*.6-(.18*r*(1-ring*.1));return(out*math.cos(a)-x_*math.sin(a),out*math.sin(a)+x_*math.cos(a),z_)
            grid('p',f,8,7,m,e,None,False)
    ball('c',r*.16,(0,0,r*.12),mat('pcen','#ffd45e',.7,bump=.8,scale=300),e,12)
for i,(x,y,z,r,c) in enumerate(((-.030,-.030,.150,.050,'#ff7aa8'),(.036,-.022,.172,.052,'#ffd3e0'),(.0,.02,.205,.048,'#ff5a8e'),(-.050,.01,.198,.042,'#fff0ea'),(.060,.02,.215,.040,'#ff7aa8'))):peony(jg,x,y,z,r,c,i+3)
for k in range(9):a=k*.7;tube('lf',[(0,0,.10),(.035*math.cos(a),.022*math.sin(a),.135),(.068*math.cos(a),.036*math.sin(a),.145+.012*(k%3))],.0055,gst,jg,rad=[.7,1,.15])
BC=card_('n_bday.png',.118,.149,JU);BC.location=(-.250,.035,0);BC.rotation_euler=(-.14,0,.10)
def crump(n,w,h,m,parent,seed,amp=.022,f=9):
    def F(u,v):x,y=(u-.5)*w,(v-.5)*h;p=V((x*f+seed,y*f,seed*.37));return(x+.3*amp*nz.noise(p+V((5,0,0))),y+.3*amp*nz.noise(p+V((0,5,0))),.004+amp*(abs(nz.noise(p))*1.3+.5*abs(nz.noise(p*2.3))))
    return grid(n,F,46,46,m,parent,None,False)
wrm=mat('wrap','#ffce2e',.35,coat=.4);c1_=crump('wr',.26,.13,wrm,JU,3.1);c1_.location=(-.045,-.045,0);RB=mat('ribr','#e8243f',.25,sheen=.4,coat=.5)
def strip(f,w,m,parent,n=60):   # flat satin ribbon standing on its edge along a path f(v) -> (x, y, z)
    return grid('rb',lambda u,v:(lambda p:(p[0],p[1]+.004*(u-.5),p[2]+(u-.5)*w))(f(v)),3,n,m,parent,None,False)
BW=empty('bw',(-.035,-.062,.022),JU);BW.rotation_euler=(-.25,0,.12)
for s_ in(-1,1):
    strip(lambda v,s_=s_:(s_*.070*math.sin(pi*v),.020*math.sin(2*pi*v)-.004,.016+.010*math.sin(pi*v)),.021,RB,BW)
    strip(lambda v,s_=s_:(s_*(.006+.105*v),-.010-.030*v+.008*math.sin(v*9),.010-.006*v+.004*math.sin(v*11)),.019,RB,BW)
ball('kn',(.011,.010,.013),(0,-.006,.016),RB,BW,20)
# the two name cards, August to December
NC=group('names');CSA=tent('n_san.png',.120,.060,NC);CSA.location=(-.078,-.045,0);CKE=tent('n_kei.png',.120,.060,NC);CKE.location=(.078,-.045,0);CSA.rotation_euler.z=.06;CKE.rotation_euler.z=-.06
# August: two cocktails, sunglasses, a shell
AU=group('aug');clg=glassm('clg','#ffffff',1.2,.02)
def cocktail(x,y,c1,c2,um,fl):
    e=empty('ct',(x,y,0),AU);lathe('g',spl([(0,.004),(.032,.004),(.034,.0),(.034,.006),(.010,.014),(.007,.03),(.012,.045),(.030,.062),(.038,.10),(.036,.150),(.0385,.175)],4),clg,(0,0,0),e,40).visible_shadow=False
    m=mat('cj'+c1,c1,.08,coat=1,emit=.35);B_(m,'Emission Color').default_value=lin(c2);lathe('l',spl([(0,.047),(.012,.049),(.0285,.064),(.0363,.10),(.0345,.146),(0,.1465)],4),m,(0,0,0),e,40)
    for k in range(3):o=box('ic',(.017,.017,.017),(.014*math.cos(k*2.1),.014*math.sin(k*2.1),.148),mat('ice','#eaf6ff',.05,coat=1),e,.003);o.rotation_euler=(.4*k,.5,k)
    tube('st',[(.004,-.008,.07),(.020,-.014,.17),(.036,-.020,.25)],.0032,mat('strw',fl,.4),e);tube('us',[(-.006,-.010,.10),(-.024,-.016,.232)],.0010,mat('stick','#d9b27a',.8),e)
    U=empty('u',(-.0245,-.0165,.234),e);U.rotation_euler=(.12,-.35,0);n=10;P=[(.043*math.cos(k*2*pi/n),.043*math.sin(k*2*pi/n),-.020) for k in range(n)]
    for k in range(n):mesh('up',[(0,0,.0),P[k],P[(k+1)%n]],[(0,1,2)],mat('um%d'%(k%2)+um,um if k%2 else '#fff3e0',.6),U,False)
    s=lathe('or',[(0,-.0022),(.027,-.0022),(.0285,0),(.027,.0022),(0,.0022)],mat('orng','#ff9a1e',.4,bump=.3,scale=160),(.036,-.004,.170),e,28);s.rotation_euler=(pi/2+.1,.1,.5)
cocktail(-.255,.0,'#ff5a1e','#ffb01e','#ff3f7a','#1fb0a4');cocktail(.255,.0,'#ff3f5e','#ff9a1e','#1fb0d8','#ffd21f')
# October: a cake with candles, a card, bunting
OCT=group('oct');CK=empty('ck',(.250,-.0,0),OCT);lathe('pl',spl([(0,0),(.030,0),(.034,.004),(.010,.012),(.009,.038),(.020,.046),(.088,.050),(.092,.056),(0,.056)],3),wce,(0,0,0),CK);cr=mat('cream','#fff3ea',.5,sss=.1,bump=.08,scale=40);pk=mat('pinki','#ff5d86',.35,coat=.4)
lathe('c1',spl([(0,.056),(.070,.056),(.073,.062),(.073,.112),(.068,.119),(0,.120)],3),cr,(0,0,0),CK,56)
v=[(.0745*math.cos(j*2*pi/64),.0745*math.sin(j*2*pi/64),.104-.020*(.5+.5*math.sin(j*2*pi/64*8))*(.6+.4*math.sin(j*2*pi/64*3+1))) for j in range(64)]
mesh('dr',v+[(.0748*math.cos(j*2*pi/64),.0748*math.sin(j*2*pi/64),.116) for j in range(64)]+[(.069*math.cos(j*2*pi/64),.069*math.sin(j*2*pi/64),.1220) for j in range(64)]+[(0,0,.1225)],[(j,(j+1)%64,64+(j+1)%64,64+j) for j in range(64)]+[(64+j,64+(j+1)%64,128+(j+1)%64,128+j) for j in range(64)]+[(128+j,128+(j+1)%64,192) for j in range(64)],pk,CK);CND=[]
for k in range(5):a=k*2*pi/5+.3;x,y=.042*math.cos(a),.042*math.sin(a);lathe('cd',[(0,0),(.0030,0),(.0030,.042),(0,.043)],mat('cdl%d'%(k%3),('#1c4fa0','#ffd21f','#12a59a')[k%3],.4),(x,y,.122),CK,12);CND.append(ball('fl',(.0038,.0038,.0090),(x,y,.177),flm,CK,12))
for k in range(9):a=k*2*pi/9;ball('ch',.0080,(.062*math.cos(a),.062*math.sin(a),.128),mat('cherry','#c8102e',.12,coat=1),CK,16)
AC=card_('n_ann.png',.135,.1705,OCT,img('annm','x_n_ann.png',.75));AC.location=(-.250,.030,0);AC.rotation_euler=(-.14,0,.10)
BU=empty('bunt',(0,-.03,2.02),OCT);BU.parent=OCT;BU.location=(0,.085,2.055-ZM);fgc=('#ff5a3c','#ffd21f','#fff3e0','#ff5d86','#12a59a')
def sag(x):return -.085*(1-(x/.62)**2)
tube('bs',[(x,0,sag(x)) for x in [-.75+i*.075 for i in range(21)]],.0018,mat('twine','#fff3e0',.9),BU)
FLG=[]
for i in range(11):x=-.55+i*.110;e=empty('fg',(x,-.002,sag(x)),BU);extr('f',[(-.046,0),(.046,0),(0,-.095)],.0012,mat('fg%d'%(i%5),fgc[i%5],.8),e,.0002);FLG.append(e)
# December: fir garland with lights, stockings
DE=group('dec');L_f=[];random.seed(3);GP=[]
for i in range(261):
    x=-.78+1.56*i/260;GP.append((x,-.105-.010*math.sin(i*.5),.016+.010*math.sin(i*.33)))
for i,(x,y,z) in enumerate(GP):
    for k in range(14):
        q=random.uniform(0,2*pi);r_=random.uniform(.026,.052);d_=random.choice((-1,1))*random.uniform(.01,.03);L_f.append([(x,y,z),(x+d_*.6,y+r_*.55*math.cos(q),z+r_*.55*math.sin(q)),(x+d_,y+r_*math.cos(q),z+r_*math.sin(q)-.006)])
strands('fir',L_f,.00115,mat('fir2','#1f7a45',.6),DE)
FL_=[mat('fy%d'%i,c,.4,emit=9) for i,c in enumerate(('#ffcf6a','#ff6a5a','#6ad0ff','#ffcf6a'))];[setattr(m.cycles,'emission_sampling','NONE') for m in FL_];LB=[]
for i in range(6,261,9):x,y,z=GP[i];s=random.uniform(-.026,.024);LB.append(ball('fb',(.0062,.0062,.0092),(x,y-.040+abs(s)*.4,z+s),FL_[(i//9)%4],DE,12))
for i in range(12,261,30):x,y,z=GP[i];ball('bb',.0150,(x,y-.042,z-.022),mat('bb%d'%((i//30)%2),('#e8243f','#f2b21c')[(i//30)%2],.12,metal=.7,coat=1),DE,24)
def stocking(x,L,name,c,c2,nw,seed=1):   # knitted stocking of length L
    e=empty('stk',(x,-.232,ZM-.030),Ao);b=empty('b',(0,0,0),e);b.scale=(1,.42,1);w=L*.205;R=lambda s:1.0
    pts=[(0,0,-.02*L),(0,0,-.25*L),(0,0,-.50*L),(.01*L,0,-.68*L),(.06*L,0,-.82*L),(.20*L,0,-.90*L),(.33*L,0,-.895*L),(.39*L,0,-.89*L)];rad=[1.0,.97,.93,.98,1.12,.98,.80,.45]
    m=mat('knit'+c,c,.95,sheen=.35,bump=.32,scale=80,kind='knit');tube('s',pts,w,m,b,rad=rad,res=10);m2=mat('knit'+c2,c2,.95,sheen=.35,bump=.32,scale=80,kind='knit')
    tube('to',[(.27*L,0,-.897*L),(.34*L,0,-.893*L),(.395*L,0,-.888*L)],w*1.02,m2,b,rad=[.86,.80,.46],res=8);tube('he',[(-.055*L,0,-.74*L),(-.045*L,0,-.835*L),(.02*L,0,-.90*L)],w*.80,m2,b,rad=[.7,1,.75],res=8)
    for z in(.34,.44):tube('sr',[(0,0,-z*L+.018*L),(0,0,-z*L-.018*L)],w*1.0,m2,b,rad=[1.0,.985])
    cz=-.045*L;ch=max(.030,.105*L);o=ball('cu',1,(0,0,0),mat('cuff','#fbf5e8',.98,sheen=.6,bump=1.2,scale=170),e,48,lambda d:(lambda k:(d[0]*k*w*1.20,d[1]*k*w*.62,d[2]*k*ch*.80))(1/((abs(d[0])**4+abs(d[1])**4+abs(d[2])**4)**.25)));o.location=(0,0,cz)
    q=quad('nm',nw,nw*240/700,img('kn'+name,f'k_{name}.png',.8,True),e);q.location=(0,-w*.62-.003,cz-nw*120/700);tube('lp',[(w*.7,0,0),(w*.85,.012,.045),(w*.7,.02,.055),(w*.55,.01,.0)],.0028,mat('cuff','#fbf5e8'),e);return e
STK=[stocking(-.255,.40,'sandra','#e01b3a','#ffd21f',.142),stocking(-.055,.27,'mum','#12a59a','#fbf5e8',.082),stocking(.118,.40,'keith','#2458d8','#ffd21f',.130),stocking(.285,.115,'me','#f06400','#fbf5e8',.052)]
GRP=dict(june=JU,aug=AU,oct=OCT,dec=DE)
def deco(k,names=True,who=False,us=False,stk=None):
    for q,e in GRP.items():tree(e,q==k)
    tree(NC,names);tree(WHO,who);tree(USN,us)
    for s in STK:tree(s,k=='dec' if stk is None else stk)
def slide(p):   # the new photo comes down into the frame, p 0..1
    P2.hide_render=p<=0
    if 0<p<1:P2.location=(0,-.0115,-PHE/2-.002+(1-p)*(PHE+.01))
    else:P2.location=(0,-.0115,-PHE/2-.002)
    P2.data.vertices[0].co.z=P2.data.vertices[1].co.z=0;top=min(PHE+.004,(PHE+.004)-(1-p)*(PHE+.01)) if p>0 else PHE+.004   # only what is inside the opening
    top=max(.0005,top);[setattr(P2.data.vertices[i].co,'z',top) for i in(2,3)];l=P2.data.uv_layers[0].data;f=top/(PHE+.004);l[2].uv=(1,f);l[3].uv=(0,f);P2.data.update()
sl=bpy.data.lights.new('sunA','SUN');sl.angle=.012;SUNA=bpy.data.objects.new('sunA',sl);col.objects.link(SUNA)
GO=empty('gobo',(-1.2,-1.2,2.45),Ao);GB=[]
for x in(-.72,-.285,.325,.80):GB.append(box('g',(.032 if abs(x)<.5 else .09,.02,2.2),(x,0,0),blk,GO,0))
for z in(-.80,-.29,.47,.95):GB.append(box('g',(1.6,.02,.030),(0,0,z),blk,GO,0))
for s,l_ in((((3,.02,4)),(-2.24,0,0)),((3,.02,4),(2.30,0,0)),((1.7,.02,2),(0,0,1.95)),((1.7,.02,2),(0,0,-1.80))):GB.append(box('g',s,l_,blk,GO,0))
LVG=empty('lvg',(0,-.05,0),GO);random.seed(12)
for k in range(46):
    x=random.choice((-1,-1,1))*random.uniform(.33,.72);z=random.uniform(.15,.95);s_=random.uniform(.035,.06);a=random.uniform(0,6);GB.append(mesh('lf',[(x+s_*math.cos(a)*c-s_*.42*math.sin(a)*d,0,z+s_*math.sin(a)*c+s_*.42*math.cos(a)*d) for c,d in((1,0),(.4,1),(-.4,.9),(-1,0),(-.4,-.9),(.4,-1))],[tuple(range(6))],blk,LVG,False))
for o in GB:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
AK=area('ak',(-1.3,-1.9,2.3),(0,0,1.4),20,1.2,'#fff3dc');AF=area('af',(1.5,-2.2,1.5),(0,0,1.4),12,1.4,'#e8eeff');AN=area('an',(.42,-.60,1.50),(0,0,1.40),0,.22,'#ffc27a')
def day(e=5.0,c='#ffe9c4',dx=0,dz=0,t=0,fill=1.0,fire=0):
    SUNA.data.energy=e;SUNA.data.color=lin(c)[:3];SUNA.rotation_euler=V((.62,.62,-.48)).to_track_quat('-Z','Y').to_euler();GO.location=(-1.2+dx,-1.2,2.45+dz);LVG.rotation_euler=(0,.03*math.sin(t*1.3),0);AK.data.energy=19*fill;AF.data.energy=13*fill;AK.data.color=lin('#fff3dc')[:3];AF.data.color=lin('#e8eeff')[:3];AN.data.energy=0;world('#fff3dc',.40*fill);fireset(fire,t)
    for f in CF:f.hide_render=True
def fireset(k,t):
    f=k*(1+.12*math.sin(t*11)+.09*math.sin(t*17.3+1));FI.energy=9*f;B_(glow,'Emission Strength').default_value=9*f
def night(t):
    SUNA.data.energy=0;AK.data.energy=3.0;AK.data.color=lin('#7f9cff')[:3];AF.data.energy=2.0;AF.data.color=lin('#ffb878')[:3];AN.data.energy=3.6;world('#4a58a8',.34);fireset(1,t)
    for i,f in enumerate(CF):f.hide_render=False;f.scale=(1,1,1+.2*math.sin(t*13+i*2))
# ==== B the downstairs loo (x=20): jade wallpaper, white tiles, paper holder, a small frame, a little window
CB=setcol('B');Bo=empty('B',(20,0,0));tiled('w',2.6,2.2,img('loowm','x_loow.png',.75),.42,Bo).location=(0,0,.62)
tw_=mat('wtile','#fbf8f0',.10,coat=1,bump=.03,scale=25);random.seed(8)
for i in range(-8,8):
    for j in range(5):o=box('t',(.146,.008,.072),(i*.150+(.075 if j%2 else 0),-.004,.957-j*.076),tw_,Bo,.003);o.rotation_euler=(random.uniform(-.014,.014),0,random.uniform(-.014,.014))
box('gr',(2.6,.002,.5),(0,-.001,.77),mat('grout','#d6d0c0',.9),Bo,0);box('dr',(2.6,.020,.024),(0,-.010,1.006),tw_,Bo,.008)
F2=empty('F2',(0,-.004,1.365),Bo);F2.scale=(.60,)*3;frame(F2,PWI,PHE,PROF,mat('wframe','#f4ead6',.4,coat=.4),mat('wframe2','#e0cfae',.4,coat=.4));quad('p',PWI+.004,PHE+.004,pstk,F2).location=(0,-.010,-PHE/2-.002)
KN=empty('kn',(.0,-.010,1.148),Bo);KN.rotation_euler=(0,-.045,0);quad('w',.205,.1184,img('loom','x_n_loo.png',.8),KN).location=(0,0,-.059);o=box('tp',(.055,.0003,.020),(0,-.0012,.056),tapem,KN,0);o.rotation_euler=(0,.05,0)
RH=empty('rh',(.0,-.006,.925),Bo);chm_=mat('chr','#e8e8ea',.08,metal=1);[lathe('rs',spl([(0,0),(.022,0),(.022,.004),(.008,.010),(.006,.075)],3),chm_,(s*.082,0,.0),RH,30).__setattr__('rotation_euler',(pi/2,0,0)) for s in(-1,1)];tube('rb',[(-.082,-.072,0),(.082,-.072,0)],.0055,chm_,RH)
tp=mat('tpap','#ffffff',.95,bump=.25,scale=220);rl=lathe('rl',[(.020,-.055),(.054,-.055),(.056,-.052),(.056,.052),(.054,.055),(.020,.055),(.019,.0),(.020,-.055)],tp,(0,-.072,-.012),RH,60);rl.rotation_euler=(0,pi/2,0);TP=grid('sh',lambda u,v:((u-.5)*.108,-.072-.056-.006*math.sin(v*2.5),-.012-.115*v),8,10,tp,RH,None,False)
VS=empty('vs',(-.215,-.055,1.047),Bo);box('sf',(.62,.11,.016),(.215,.0,-.004),wht,VS,.004) if 0 else None
def loolight(t):B1L.data.energy=16;B2L.data.energy=7;world('#fff4e0',.42)
B1L=area('b1l',(19.35,-1.15,2.05),(20,0,1.2),16,.18,'#ffe9c4');B2L=area('b2l',(20.9,-1.5,1.3),(20,0,1.2),7,1.0,'#e8f2ff')
# ==== C phone on a chunky coral throw (x=40)
CC=setcol('C');Co=empty('C',(40,0,0))
crl=mat('corw','#ff5f45',.95,sheen=.5,bump=.7,scale=420)
def cable(x,y):   # knitted cables and ribs
    s=.024;u=(x/s)%1-.5;i=math.floor(x/s);k=max(0,math.cos(u*2*pi))**.6;br=.0062*k*(1+.45*math.sin(y*2*pi/.020+ (pi if i%2 else 0)+u*7));v=.0016*abs(math.sin((y+abs(u)*.03)*2*pi/.0075))*k;return br+v
def thr(u,v):
    x,y=(u-.5)*.62,(v-.5)*.62;q=min(1,max(0,(max(abs(x)/.050,abs(y)/.090)-1)/.5));sw=.018*nz.noise(V((x*6+2,y*6,1.7)))+.010*nz.noise(V((x*13,y*11,4)));return(x,y,-.008+cable(x,y)*(.15+.85*q)+sw*q)
grid('th',thr,360,420,crl,Co,None,False)
import json as _j
TJ=_j.load(open('thread.json'));HH=210;TH_=TJ['h']
PC,SCR=phone(['chat0','chat1','chat2','lock0','lock','ask1','ask2'],Co)
THR=quad('thr',.071,.153,screenm('thread.png'),PC,True);THR.location=(0,0,.0087);HDR=quad('hdr',.071,.153*HH/1551,screenm('hdr.png'),PC,True);HDR.location=(0,.153/2*(1-HH/1551),.0088)
def thread(y):   # y = pixel of the thread picture at the top of the screen
    show(SCR,'none');THR.hide_render=HDR.hide_render=False;v1=1-y/TH_;v0=1-(y+1551)/TH_
    for l,u in zip(THR.data.uv_layers[0].data,((0,v0),(1,v0),(1,v1),(0,v1))):l.uv=u
    THR.data.update()
def screen(k):THR.hide_render=HDR.hide_render=True;show(SCR,k)
# mug of tea, reading glasses, ball of wool
MG=empty('mg',(-.088,.105,0),Co);mgm=mat('mugw','#7f8ff5',.22,coat=.9);lathe('m',spl([(0,0),(.032,0),(.039,.006),(.041,.078),(.039,.084),(.036,.079),(.034,.012),(0,.012)],4),mgm,(0,0,0),MG);tube('mh',[(-.038,0,.066),(-.066,0,.064),(-.066,0,.026),(-.038,0,.020)],.0055,mgm,MG);lathe('t',[(0,.070),(.0355,.070)],mat('teaq','#8a4410',.05,coat=1),(0,0,0),MG)
WB=ball('wb',.040,(.098,.112,.034),mat('wool','#ffd21f',.95,sheen=.5),Co,36);random.seed(4)
def ringp(a,b,c,r):M=Euler((a,b,c)).to_matrix();return[tuple(M@V((r*math.cos(k*2*pi/16),r*math.sin(k*2*pi/16),0))) for k in range(16)]
for k in range(46):tube('yw',ringp(random.uniform(0,3.1),random.uniform(0,3.1),0,.0405+random.uniform(0,.002)),.0019,mat('wool','#ffd21f'),Co,cyc=True,res=3).location=(.098,.112,.034)
CK_=area('c1',(39.55,.40,.60),(40,0,0),4,.28,'#fff0d0');CF_=area('c2',(40.5,-.35,.5),(40,0,0),2,.4,'#e6eeff')
