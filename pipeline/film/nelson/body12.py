# ================================================================== THE CAT, from behind: strands of fur, stripes, ears, whiskers, and a tail that acts
def I(p):return os.path.abspath(p)
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
def L_(a,b,u):return V(a).lerp(V(b),u)
def emi(n,c,k):m=mat(n,c,.6,emit=k);m.cycles.emission_sampling='NONE';return m
def fnode(N,op,a=None,b=None):
    q=N.new('ShaderNodeMath');q.operation=op
    if a is not None:q.inputs[0].default_value=a
    if b is not None:q.inputs[1].default_value=b
    return q
def tabby(n,root,tip,droot,dtip,kind):   # ginger fur; darker stripes come from where on the cat a strand grows
    m=furmat(n,root,tip,.5);N,L=nodes(m);r=next(q for q in N if q.type=='VALTORGB');hs=next(q for q in N if q.type=='HUE_SAT');h=next(q for q in N if q.type=='HAIR_INFO')
    r2=N.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].color=lin(droot);r2.color_ramp.elements[1].color=lin(dtip);L.new(h.outputs['Intercept'],r2.inputs[0]);tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Object'],sp.inputs[0]);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=14;L.new(tc.outputs['Object'],no.inputs['Vector'])
    ab=fnode(N,'ABSOLUTE');L.new(sp.outputs[0],ab.inputs[0]);nf=no.outputs[0];mu=fnode(N,'MULTIPLY',b=9);L.new(nf,mu.inputs[0])
    if kind=='body':   # bands that sag towards the spine, and a dark line down the back
        z=fnode(N,'MULTIPLY',b=118);L.new(sp.outputs[2],z.inputs[0]);x=fnode(N,'MULTIPLY',b=58);L.new(ab.outputs[0],x.inputs[0]);s=fnode(N,'ADD');L.new(z.outputs[0],s.inputs[0]);L.new(x.outputs[0],s.inputs[1])
    else:   # head: lines that run back from the forehead
        s=fnode(N,'MULTIPLY',b=205);L.new(ab.outputs[0],s.inputs[0])
    s2=fnode(N,'ADD');L.new(s.outputs[0],s2.inputs[0]);L.new(mu.outputs[0],s2.inputs[1]);si=fnode(N,'SINE');L.new(s2.outputs[0],si.inputs[0]);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.05;mr.inputs[2].default_value=.55;L.new(si.outputs[0],mr.inputs[0]);f=mr.outputs[0]
    if kind=='body':
        sm_=N.new('ShaderNodeMapRange');sm_.inputs[1].default_value=.016;sm_.inputs[2].default_value=.008;L.new(ab.outputs[0],sm_.inputs[0]);mx_=fnode(N,'MAXIMUM');L.new(f,mx_.inputs[0]);L.new(sm_.outputs[0],mx_.inputs[1]);f=mx_.outputs[0]
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(f,mx.inputs[0]);L.new(r.outputs[0],mx.inputs[6]);L.new(r2.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],hs.inputs['Color']);return m
class Cat:
    LT=('#b8682c','#f9c078');DK=('#74340f','#cc7430')
    def __init__(s,parent,loc,q=1.0):
        s.root=empty('cat',loc,parent);sk=mat('cats','#c8702a',.9);bm=tabby('fb',*s.LT,*s.DK,'body');hm=tabby('fh',*s.LT,*s.DK,'head')
        s.body=empty('cb',(0,0,0),s.root)
        B=[((0,0,.105),(.132,.122,.108)),((-.088,.012,.076),(.066,.108,.078)),((.088,.012,.076),(.066,.108,.078)),((0,.022,.200),(.099,.094,.120)),((0,.040,.285),(.075,.070,.085)),((0,.052,.340),(.060,.056,.052))]
        for c_,r_ in B:ball('b',[k*.985 for k in r_],c_,sk,s.body,28)
        fur('body',B,int(21000*q),.026,lambda p:(p[0]*2.0,-.10-.6*max(0,.07-p[2])/.07,-1.0),bm,s.body,2,.36,.0022,.55,r=.00042,drop=.35)
        s.head=empty('ch',(0,.060,.392),s.root);s.head.scale=(1.20,1.12,1.12)
        H=[((0,0,.004),(.071,.063,.057)),((-.038,.020,-.014),(.041,.036,.034)),((.038,.020,-.014),(.041,.036,.034)),((0,.056,-.014),(.030,.024,.021))]
        for c_,r_ in H:ball('h',[k*.98 for k in r_],c_,sk,s.head,28)
        fur('head',H,int(11000*q),.017,lambda p:(p[0]*2.4,-.9,-.55 if p[2]>.02 else -1.0),hm,s.head,3,.42,.0014,.45,r=.00038,drop=.22)
        s.ear={};ein=mat('earin','#f2a48c',.7,sss=.4);em=furmat('fe','#b8682c','#f2ac62',.5)
        for k in(-1,1):
            e=empty('ear',(k*.044,-.002,.040),s.head);E=[((k*.0004*i,0,.0085*i),(.0275*(1-(i/8.2)**1.25)+.002,.0085*(1-i/11),.0085)) for i in range(8)]
            for c_,r_ in E:ball('e',r_,c_,sk,e,16)
            fur('ear',E,int(2600*q),.0085,(k*.10,-.12,1.0),em,e,5+k,.22,.0006,.3,r=.00036,drop=.0);s.ear[k]=e
        wm=mat('whk','#ffffff',.3)
        for k in(-1,1):
            for i in range(5):a=-.32+.17*i;tube('wk',[(k*.055,.055,-.012-.004*i),(k*.095,.052,-.010+.030*a),(k*(.150+.006*(i%2)),.040,-.020+.105*a)],.00042,wm,s.head,rad=[1,.8,.25],res=4)
        # tail: short rings of fur, each one its own object, strung along a curve
        s.T=[];lt=furmat('ftl',*s.LT,.5);dk=furmat('ftd',*s.DK,.5);wt=furmat('ftw','#e9c79c','#fff4e0',.5);s.N=19
        for i in range(s.N):
            e=empty('ts',(0,0,0),parent);rr=.0165*(1.12-.35*i/s.N) if i<s.N-1 else .010;ball('t',(rr,.017,rr),(0,0,0),sk,e,14);fur('t',[((0,0,0),(rr,.017,rr))],int(720*q),.022,(0,1.0,-.10),wt if i>=s.N-2 else dk if i%4 in(2,3) else lt,e,20+i,.42,.0016,.5,r=.00042,drop=.25);s.T.append(e)
        s.pose();s.tail((.05,.0,.03),(.17,-.03,.02),(.27,.03,.02),(.35,.10,.05))
    def pose(s,turn=0,nod=0,tilt=0,ear=0,flick=0,fl2=0,breath=0,lean=0):
        s.head.rotation_euler=(nod,tilt,turn);s.root.rotation_euler=(0,lean,0)
        for k,e in s.ear.items():q=(flick if k>0 else fl2);e.rotation_euler=(-.12+.25*ear-.25*q,k*(.30-.18*ear)+k*.35*q,-k*(.35+.9*q))
        s.body.scale=(1+breath,1+breath,1+breath*.3)
    def tail(s,p0,p1,p2,p3):
        P=[V(q) for q in(p0,p1,p2,p3)];f=lambda u:P[0]*(1-u)**3+P[1]*3*u*(1-u)**2+P[2]*3*u*u*(1-u)+P[3]*u**3;X=[f(i/60) for i in range(61)];D=[0]
        for a,b in zip(X,X[1:]):D.append(D[-1]+(b-a).length)
        st=.0205;end=(X[-1]-X[-3]).normalized()
        for i,e in enumerate(s.T):
            d=i*st
            if d>=D[-1]:p=X[-1]+end*(d-D[-1]);t=end
            else:u=float(np.interp(d,D,np.linspace(0,1,61)));p=f(u);t=(f(min(1,u+.02))-f(max(0,u-.02))).normalized()
            e.location=p;e.rotation_mode='QUATERNION';e.rotation_quaternion=t.to_track_quat('Y','Z')
# ================================================================== A the window
CA=setcol('A');A=empty('A',(0,0,0));FZ=-.80
wl=mat('lilac','#c8a6f0',.85,bump=.10,scale=70);wh=mat('sash','#f7f2ea',.35,coat=.3,bump=.02,scale=40);WX,WZ=.36,1.10
for x_ in(-1,1):box('w',(2.0,.05,3.4),(x_*(1.0+WX+.02),.025,.85),wl,A,0)
box('w',(.7598,.05,.84),(0,.025,-.03-.42),wl,A,0);box('w',(.7598,.05,1.4),(0,.025,WZ+.72),wl,A,0)
for x_ in(-1,1):box('rv',(.02,.30,WZ+.1),(x_*(WX+.012),.19,WZ/2),wh,A,.002)
box('rv',(.80,.30,.02),(0,.19,WZ+.03),wh,A,.002)
SILL=box('sill',(1.02,.44,.036),(0,.115,-.018),wh,A,.010);box('apr',(.92,.02,.07),(0,-.008,-.072),wh,A,.006)
for x_ in(-1,1):box('sf',(.045,.045,WZ),(x_*(WX-.022),.335,WZ/2),wh,A,.005)
box('sf',(.629,.044,.055),(0,.335,.028),wh,A,.005);box('sf',(.629,.044,.05),(0,.335,WZ-.02),wh,A,.005);box('sf',(.629,.05,.040),(0,.33,.62),wh,A,.005);box('mu',(.018,.03,WZ),(0,.338,WZ/2),wh,A,.003)
pane=quad('pane',.70,WZ,glassm('pg',refl=.35),A);pane.location=(0,.342,0)
OUT={}
for k in('hook','jan','apr','aug','nov','xmas','nye'):
    m=imgmat('o_'+k,I(f'o_{k}.jpg'),emit=1.0,rough=1);m.cycles.emission_sampling='NONE';o=quad('o',1.9,2.85,m,A);o.location=(0,2.0,-.72);o.visible_shadow=False;o.visible_diffuse=False;OUT[k]=(o,m)
# curtains
cu=mat('curt','#ffb52e',.95,sheen=.35,bump=.25,scale=190)
for k in(-1,1):grid('cu',lambda u,v,k=k:(k*(.405+.30*u),-.055+.026*math.sin(u*34+k)*(1-.2*v)+.010*math.sin(u*15+2*k),-.74+2.3*v),70,8,cu,A)
# floor, skirting
ok=wood_('oak','#c98d52',1.6,.38,.25,0,.55)
for i in range(-9,10):
    for j in range(3):b=box('pl',(.128,1.25,.03),(i*.13,-.55-j*1.26+(i%3)*.4,FZ-.015),ok,A,.0015);b.rotation_euler=(0,0,0)
box('sk',(3.4,.022,.13),(0,-.011,FZ+.065),wh,A,.005)
US={}
for k in(0,1):
    m=imgmat('us%d'%k,I(f's_us{k}.png'),0,1);N,L=nodes(m);t=next(q for q in N if q.type=='TEX_IMAGE');L.new(t.outputs['Alpha'],B_(m,'Alpha'));B_(m,'Specular IOR Level').default_value=0;o=quad('us',.92,.70,m,A);o.location=(0,-.0035,FZ+.0);o.visible_shadow=False;US[k]=o
# ---- things to drop (origin = middle of the base)
gold=mat('gold','#f0b437',.20,metal=1,bump=.03,scale=60)
def png(n,p,w,h,m=None,rough=.6,emit=0):
    m=imgmat(n,I(p),emit,rough);N,L=nodes(m);t=next(q for q in N if q.type=='TEX_IMAGE')
    if p.endswith('.png'):L.new(t.outputs['Alpha'],B_(m,'Alpha'))
    return m
P_={}
def prop(n):e=empty(n,(0,0,0),A);P_[n]=e;return e
def disc(n,r,m,parent,N=48):
    me=bpy.data.meshes.new(n);me.from_pydata([(r*math.cos(2*pi*i/N),0,r*math.sin(2*pi*i/N)) for i in range(N)],[],[tuple(range(N))]);uv=me.uv_layers.new()
    for i in range(N):uv.data[i].uv=(.5+.5*math.cos(2*pi*i/N),.5+.5*math.sin(2*pi*i/N))
    return link(bpy.data.objects.new(n,me),parent,m)
# red alarm clock, six o'clock
e=prop('clock');rd=mat('reds','#e3202e',.18,coat=.8);b=lathe('cb',spl([(0,-.028),(.056,-.028),(.064,-.020),(.064,.020),(.058,.028),(.054,.028)],4),rd,(0,0,.078),e);b.rotation_euler=(pi/2,0,0);f=disc('cf',.0545,png('cfm','d_red.png',1,1),e);f.location=(0,-.0262,.078);ink=mat('inkh','#2a1c3c',.4)
box('hh',(.0055,.002,.034),(0,-.0285,.078-.014),ink,e,.0008);box('hm',(.004,.002,.046),(0,-.030,.078+.019),ink,e,.0008);ball('hc',(.004,.002,.004),(0,-.031,.078),rd,e,14)
for k in(-1,1):
    q=lathe('bell',spl([(0,.024),(.014,.022),(.024,.012),(.027,0),(.025,0)],4),gold,(k*.036,0,.134),e);q.rotation_euler=(0,k*.52,0);tube('lg',[(k*.030,0,.034),(k*.046,0,.0)],.0055,gold,e,rad=[1,.7])
tube('hd',[(-.022,0,.155),(-.018,0,.176),(.018,0,.176),(.022,0,.155)],.0032,gold,e)
# cactus
e=prop('cactus');tc_=mat('terra','#d5673a',.85,bump=.15,scale=60);lathe('pot',[(0,0),(.034,0),(.044,.062),(.050,.062),(.051,.080),(.045,.080),(.043,.068),(0,.068)],tc_,(0,0,0),e);gc=mat('cact','#3f9d4e',.6,bump=.1,scale=50);spn=mat('spine','#fff2c8',.5)
def cact(p,r,h,rot):
    q=empty('c',p,e);q.rotation_euler=rot;ball('c',1,(0,0,h/2),gc,q,64,lambda d:(d[0]*r*(1+.09*math.cos(12*math.atan2(d[1],d[0]))),d[1]*r*(1+.09*math.cos(12*math.atan2(d[1],d[0]))),d[2]*h/2));L=[]
    for i in range(12):
        for j in range(1,8):
            a=2*pi*i/12;t_=pi*j/8.2;c_=V((r*1.08*math.sin(t_)*math.cos(a),r*1.08*math.sin(t_)*math.sin(a),h/2+h/2*math.cos(t_)))
            for s_ in(-.5,0,.5):L.append([c_,c_+V((math.cos(a+s_)*.009,math.sin(a+s_)*.009,.004*math.cos(j*3+s_*5)))])
    strands('sp',L,.00055,spn,q);return q
cact((0,0,.060),.034,.125,(0,0,0));cact((.034,0,.105),.017,.055,(0,.5,0));cact((-.033,0,.090),.016,.050,(0,-.55,0))
pk=mat('cfl','#ff5ca8',.6,sss=.3)
for i in range(9):q=ball('pf',(.0055,.003,.014),(.012*math.cos(i*.7),.012*math.sin(i*.7),.192),pk,e,12);q.rotation_euler=(-.5*math.sin(i*.7)*1.2,.5*math.cos(i*.7)*1.2,0)
# blue vase with tulips
e=prop('vase');lathe('vs',spl([(0,0),(.034,.001),(.050,.030),(.052,.060),(.034,.105),(.026,.125),(.034,.140),(.030,.139),(.022,.124),(.030,.10)],6),mat('vsb','#1f6fd8',.12,coat=1),(0,0,0),e)
st=mat('stem','#4d9a3c',.6)
for i,(a_,h_,c_) in enumerate(((0,.20,'#ff4a4a'),(2.1,.175,'#ffd02e'),(4.2,.185,'#ff7ab8'),(1.0,.155,'#ff8a2a'),(5.4,.150,'#ff4a4a'))):
    x_,y_=.060*math.cos(a_),.045*math.sin(a_);tube('s',[(0,0,.09),(x_*.35,y_*.35,.09+h_*.45),(x_,y_,.09+h_)],.0028,st,e);tm=mat('tu'+c_,c_,.55,sss=.25)
    for k in range(6):q=ball('tp',(.0125,.006,.026),(x_+.0095*math.cos(k*1.05),y_+.0095*math.sin(k*1.05),.09+h_+.020),tm,e,18);q.rotation_euler=(.16*math.sin(k*1.05),-.16*math.cos(k*1.05),k*1.05+pi/2)
    if i<3:q=ball('lf',(.011,.0022,.062),(x_*.8+.008,y_*.4,.175),st,e,18);q.rotation_euler=(0,.35*(1 if x_>0 else -1),a_)
# biro
e=prop('pen');bl_=mat('bir','#1646d8',.2,coat=.7);q=empty('q',(0,0,.0052),e);q.rotation_euler=(0,pi/2,0);lathe('pb',[(0,-.072),(.0012,-.072),(.004,-.056),(.0048,-.050),(.0048,.040),(.0052,.040),(.0052,.068),(0,.070)],mat('birc','#eef6ff',.12,coat=.7),(0,0,0),q,12);lathe('pc',[(0,.020),(.0060,.020),(.0060,.070),(0,.074)],bl_,(0,0,0),q,20);box('cl',(.003,.0025,.036),(-.0075,0,.050),bl_,q,.001);lathe('pt',[(0,-.073),(.0036,-.058),(.0049,-.050),(.0049,-.044)],bl_,(0,0,0),q,20)
# mug of tea, yellow with a white band
e=prop('mug');my=mat('mugy','#ffd21f',.16,coat=.9);mw=mat('mugw','#fffaf0',.16,coat=.9);lathe('mg',spl([(0,0),(.036,0),(.040,.006),(.041,.050),(.041,.094),(.0385,.096),(.037,.092),(.0365,.012),(0,.010)],3),my,(0,0,0),e);lathe('mb',[(.0413,.036),(.0418,.038),(.0418,.062),(.0413,.064)],mw,(0,0,0),e);tube('hn',[(.039,0,.078),(.066,0,.082),(.072,0,.050),(.062,0,.022),(.039,0,.024)],.0062,my,e);TEA=lathe('tea',[(0,.082),(.0366,.082)],mat('teal','#a8622a',.06,coat=.6),(0,0,0),e)
# darts trophy
e=prop('troph');box('tb',(.085,.062,.052),(0,0,.026),mat('mar','#26212b',.12,coat=.8,bump=.02),e,.004);q=quad('tl',.070,.033,png('ttl','t_troph.png',1,1,rough=.25),e);q.location=(0,-.0318,.009);lathe('tc',spl([(0,.052),(.028,.052),(.026,.060),(.010,.072),(.008,.105),(.013,.116),(.030,.132),(.050,.170),(.056,.225),(.060,.232),(.057,.234),(.050,.225),(.044,.172),(0,.140)],5),gold,(0,0,0),e)
for k in(-1,1):tube('th',[(k*.050,0,.215),(k*.088,0,.222),(k*.094,0,.185),(k*.070,0,.158),(k*.036,0,.146)],.0052,gold,e)
# little orange telly with an aerial
e=prop('telly');ot=mat('tvo','#ff6a1c',.22,coat=.7);box('tv',(.330,.215,.250),(0,.02,.143),ot,e,.030);box('tf',(.300,.02,.222),(0,-.086,.143),mat('tvd','#231d2c',.35,coat=.3),e,.018);TVS=quad('ts',.205,.166,png('tvs','t_tv.png',1,1,emit=1.5),e);TVS.location=(-.036,-.0975,.060)
TVS.data.materials[0].cycles.emission_sampling='NONE'
for i in range(2):q=lathe('kn',spl([(0,.016),(.013,.016),(.015,.010),(.016,0)],3),chrome,(.108,-.096,.200-.046*i),e,30);q.rotation_euler=(pi/2,0,0)
for i in range(6):box('sl',(.036,.003,.004),(.108,-.0965,.118-.010*i),chrome,e,.001)
for x_ in(-.11,.11):
    for y_ in(-.05,.09):lathe('ft',[(0,0),(.012,0),(.014,.020),(0,.020)],blk,(x_,y_,0),e,20)
ball('ab',(.022,.022,.012),(0,.03,.272),blk,e,20)
for k in(-1,1):tube('ar',[(0,.03,.275),(k*.115,.035,.445)],.0018,chrome,e);ball('at',.0045,(k*.115,.035,.445),chrome,e,12)
# plasters on everything afterwards
def plaster(n,loc,rot,L=.052):
    q=empty('pla',loc,P_[n]);q.rotation_euler=rot;m=mat('plas','#f2c49a',.7,bump=.12,scale=500);grid('pl',lambda u,v:((u-.5)*L,-.0012,(v-.5)*.017),10,3,m,q);box('pd',(.016,.0016,.0145),(0,-.0014,0),mat('plas2','#fae0c4',.8,bump=.2,scale=700),q,.0006);PLA.append(q)
PLA=[]
plaster('clock',(.0,-.0335,.105),(0,.6,0),.046);plaster('mug',(-.014,-.0432,.070),(0,.5,0),.040);plaster('mug',(.012,-.0432,.040),(0,-.7,0),.036);plaster('troph',(.004,-.0555,.196),(-.12,-.55,0),.056);plaster('telly',(-.10,-.0985,.214),(0,-.7,0),.075);plaster('telly',(.108,-.0985,.090),(0,.6,0),.058);plaster('cactus',(.0,-.0465,.040),(.16,.5,0),.050);plaster('vase',(.0,-.0535,.050),(0,-.6,0),.052)
# his midnight: a mast from a skewer, a cork, a lolly stick, and one red bauble
e=prop('mast');lathe('ck',[(0,0),(.036,0),(.034,.034),(0,.034)],mat('cork','#c89058',.9,bump=.5,scale=120),(0,0,0),e);sk_=wood_('skew','#e6bf85',9,.6,.05,0,.7);tube('ms',[(0,0,.02),(0,0,.44)],.0032,sk_,e);b=box('ls',(.092,.0022,.011),(0,-.004,.405),sk_,e,.001)
for k,h_ in((-1,'N'),(1,'S')):ball('le',.0052,(k*.046,-.004,.405),gold,e,12)
q=empty('stq',(0,0,.44),e)
for i in range(5):a_=i*2*pi/5+pi/2;mesh('star',[(0,-.004,0),(0,.004,0),(.026*math.cos(a_),0,.026*math.sin(a_)),(.011*math.cos(a_+pi/5),0,.011*math.sin(a_+pi/5)),(.011*math.cos(a_-pi/5),0,.011*math.sin(a_-pi/5))],[(0,2,3),(0,4,2),(1,3,2),(1,2,4)],gold,q,False)
BAU=empty('bau',(0,-.0,.35),e);bm_=mat('baub','#e0101f',.10,metal=.35,coat=1);ball('bb',.043,(0,0,0),bm_,BAU,48);lathe('bc',[(.008,.040),(.0115,.041),(.0115,.053),(.006,.055)],gold,(0,0,0),BAU,24);q=quad('sg',.190,.089,png('sgn','t_sign.png',1,1,rough=.9),e);q.location=(-.0,-.0385,.002);SGN=q
# the bowl on the floor, biscuits, bits
BO=empty('bowl',(.03,-.30,FZ),A);cy=mat('bowlc','#18b3a6',.15,coat=.9);lathe('bw',spl([(0,.004),(.085,.002),(.098,.0),(.088,.030),(.080,.056),(.076,.058),(.071,.050),(.064,.020),(0,.016)],5),cy,(0,0,0),BO,64)
def bent(png_,w,h,r0,r1,z0,z1,par,m):   # writing round the outside of the bowl
    return grid('nel',lambda u,v:((r0+(r1-r0)*v+.0012)*math.sin((u-.5)*w),-(r0+(r1-r0)*v+.0012)*math.cos((u-.5)*w),z0+(z1-z0)*v),40,6,m,par)
nm=png('nel','t_nelson.png',1,1);q=bent('',1.25,0,.0952,.0835,.0075,.0445,BO,nm)
R_=np.random.default_rng(11);BI=[];bic=[mat('bis%d'%i,c,.85,bump=.3,scale=300) for i,c in enumerate(('#b5662a','#d08a44','#8f4a1c'))]
def ring_(m,par):
    v=[];f=[];n,k_=16,8
    for i in range(n):
        a=2*pi*i/n;R0=.0066+.0014*math.cos(3*a)
        for j in range(k_):b_=2*pi*j/k_;v.append(((R0+.0032*math.cos(b_))*math.cos(a),(R0+.0032*math.cos(b_))*math.sin(a),.0030*math.sin(b_)))
    return mesh('bi',v,[(i*k_+j,((i+1)%n)*k_+j,((i+1)%n)*k_+(j+1)%k_,i*k_+(j+1)%k_) for i in range(n) for j in range(k_)],m,par)
BM=[ring_(m,None) for m in bic]
for i in range(230):
    r=.062*math.sqrt(R_.random());a=R_.random()*6.28;lv=i/230;o=bpy.data.objects.new('b',BM[i%3].data);col.objects.link(o);BI.append((o,V((.03+r*math.cos(a),-.30+r*math.sin(a),FZ+.020+lv*.046*(1.15-(r/.075)**2)+.004*R_.random())),lv*1.05+.04*R_.random(),R_.uniform(-3,3,3),R_.normal(0,.010,2)))
[setattr(o,'hide_render',True) for o in BM]
def biscuits(t,on=True):   # t = seconds since the pouring began (None: bowl is full)
    for o,p,t0,rt,j in BI:
        o.hide_render=not on
        if not on:continue
        if t is None:k=1
        else:
            b=t-t0;o.hide_render=b<0;fl=.36;k=min(1,max(0,b/fl))
        h=.62*(1-k*k);o.location=p+V((j[0]*(1-k)*4+.02*(1-k),j[1]*(1-k)*4,h));o.rotation_euler=[rt[i]+(1-k)*8*(i-.7) for i in range(3)]
BITS=empty('bits',(0,0,0),A);random.seed(6)
def shard(m,p,s,rot):
    n=random.randint(4,6);A_=sorted(random.uniform(0,6.28) for _ in range(n));P=[(s*random.uniform(.6,1.1)*math.cos(a),s*random.uniform(.5,1.0)*math.sin(a)) for a in A_];f=lambda x,y:.35*(x*x+y*y)/s;v=[(x,y,f(x,y)) for x,y in P]+[(0,0,0)]+[(x,y,f(x,y)+.0035) for x,y in P]+[(0,0,.0035)]
    F=[];
    for i in range(n):j=(i+1)%n;F+=[(i,n,j),(n+1+i,n+1+j,2*n+1),(i,j,n+1+j,n+1+i)]
    o=mesh('sh',v,F,m,BITS,False);o.location=p;o.rotation_euler=rot;return o
vb=MC['vsb'];
for i in range(11):shard([vb,vb,MC['terra'],vb,MC['mugy']][i%5],(random.choice((-1,1))*random.uniform(.13,.30),-.30+random.uniform(-.16,.20),FZ+.010),random.uniform(.016,.034),(random.uniform(-.5,.5),random.uniform(-.5,.5),random.random()*6))
for i,(x_,y_,c_) in enumerate(((-.19,-.40,'#ff4a4a'),(.21,-.20,'#ffd02e'))):
    q=empty('tl',(x_,y_,FZ+.014),BITS);q.rotation_euler=(0,0,[2.2,.6][i]);tube('s',[(0,0,0),(.08,.012,.002),(.17,.0,.0)],.0028,st,q)
    for k in range(6):w_=ball('tp',(.0125,.006,.026),(-.018,.0095*math.cos(k*1.05),.0095*math.sin(k*1.05)),MC['tu'+c_],q,16);w_.rotation_euler=(0,-pi/2,0)
# teaspoon that lands in the bowl
SP=empty('spoon',(0,0,0),A);ball('sb',(.017,.024,.005),(0,0,0),chrome,SP,24);tube('sh',[(0,.022,.002),(0,.07,.007),(0,.125,.004)],.0028,chrome,SP,rad=[.8,.8,1.5])
CAT=Cat(A,(-.02,.135,0))
# light
WIN=area('win',(0,.30,.55),(0,-1,.0),20,.75,'#8fb0ff');WIN.data.shape='RECTANGLE';WIN.data.size=.66;WIN.data.size_y=1.0;WIN.location=(0,.325,.55)
KEY=area('key',(-1.15,-1.55,1.15),(.05,.05,.08),30,.45,'#ffcf94');FIL=area('fil',(1.3,-1.7,.5),(0,0,-.1),8,1.4,'#ffe6d0');FLR=area('flr',(.5,-1.1,.35),(.03,-.28,FZ),0,.35,'#ffdcb0')
SUN=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));col.objects.link(SUN);SUN.data.angle=.03;SUN.data.energy=0
BNG=area('bng',(0,.9,1.1),(0,0,.1),0,.9,'#ff5a90')
def when(k,win=20,wc='#8fb0ff',key=30,kc='#ffcf94',fil=8,sun=0,sd=(-.35,-.75,-.55),sc='#ffd896',em=1.0,wd=.30):
    for q,(o,m) in OUT.items():
        o.hide_render=q!=k
        if q==k:B_(m,'Emission Strength').default_value=em
    WIN.data.energy=win;WIN.data.color=lin(wc)[:3];KEY.data.energy=key;KEY.data.color=lin(kc)[:3];FIL.data.energy=fil;SUN.data.energy=sun;SUN.data.color=lin(sc)[:3];SUN.rotation_euler=V(sd).to_track_quat('-Z','Y').to_euler();world('#b9a6e6',wd);BNG.data.energy=0;FLR.data.energy=0
MOOD=dict(hook=dict(win=26,wc='#ffa890',key=30,em=1.0),jan=dict(win=16,wc='#8fb0ff',key=30,em=.9),apr=dict(win=60,wc='#dff0ff',key=16,kc='#fff0dc',fil=14,sun=2.4,sd=(-.5,-.62,-.6),sc='#fff0d2',em=1.05,wd=.55),aug=dict(win=60,wc='#ffe0a8',key=14,kc='#fff0dc',fil=14,sun=5,sd=(-.42,-.70,-.46),sc='#ffcf80',em=.95,wd=.55),nov=dict(win=9,wc='#8f9fd0',key=32,kc='#ffc07a',em=.9),xmas=dict(win=15,wc='#7f98ff',key=7,kc='#ffbe80',fil=2.0,em=.95,wd=.16),nye=dict(win=14,wc='#a0a8ff',key=26,kc='#ffcb90',fil=7,em=.95,wd=.28))
def scene(k,items=(),us=None,bits=False,pl=False,**kw):   # items = {name:(x,y,z,rx,ry,rz)}
    when(k,**{**MOOD[k],**kw})
    for n,e in P_.items():
        v=n in items;tree(e,v)
        if v:e.location=items[n][:3];e.rotation_euler=items[n][3:] or (0,0,0)
    for q in PLA:
        tree(q,pl and q.parent.name.split('.')[0] in items)
    for q,o in US.items():o.hide_render=q!=us
    tree(BITS,bits);tree(SP,False);biscuits(None,False)
EDGE=-.098
def drop(t,t0,x,y0=-.01,rz=0,spin=5,side=0,T=.26,slow=1.0):   # pushed to the edge, tips over, falls
    a=(t-t0)
    if a<=0:return(x,y0,0,0,0,rz)
    if a<T:u=(a/T)**1.6;return(x,y0+(EDGE-y0)*u,0,.10*max(0,u-.7)/.3,0,rz)
    b=(a-T)*slow;return(x+side*b*.3,EDGE-.55*b,-4.9*b*b-.02*min(1,b*8),.10+spin*b,side*b*2,rz+side*b)
# ================================================================== B London 1833
CB=setcol('B');B=empty('B',(40,0,0));HZ='#e9cfa4'
def hz(c,k):a,b=np.array(lin(c)[:3]),np.array(lin(HZ)[:3]);m=mat(f'hz{c}{k:.2f}','#ffffff',.9);B_(m,'Base Color').default_value=(*(a*(1-k)+b*k),1);return m
for y_,rz in((230,0),(-190,pi)):
    m=imgmat('ls%d'%y_,I('lsky.jpg'),emit=1.05,rough=1);m.cycles.emission_sampling='NONE';o=quad('ls',1000,620,m,B);o.location=(0,y_,-40);o.rotation_euler=(0,0,rz);o.visible_shadow=False
for p_,y_,w_,h_,z_ in(('sl1.png',205,230,40,-4.5),('sl2.png',165,190,24,-4.2)):
    m=png('sk'+p_,p_,1,1,rough=1);N,L=nodes(m);t=next(q for q in N if q.type=='TEX_IMAGE');L.new(t.outputs[0],B_(m,'Emission Color'));B_(m,'Emission Strength').default_value=.62;m.cycles.emission_sampling='NONE';o=quad('sk',w_,h_,m,B);o.location=(6,y_,z_);o.visible_shadow=False
wm_=mat('thames','#5f8f92',.10,bump=.0,metal=.0);N,L=nodes(wm_);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.16,.55,1);no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.0;no.inputs['Detail'].default_value=5;bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.5;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector']);L.new(no.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],B_(wm_,'Normal'))
o=quad('riv',440,190,wm_,B,True);o.location=(0,113,-4.2)
gr_=mat('green','#7fa04a',.95,bump=.4,scale=2);grid('hill',lambda u,v:(-90+180*u,-60+92*v,-4.4-1.2*max(0,v-.93)*14+ (4.4-.4)*math.exp(-(((-90+180*u)/34)**2+((-60+92*v+4)/22)**2))),40,30,gr_,B)
# observatory roof: brick house, white balustrade, a little lead-capped turret, the mast
bk=mat('brick','#b9603c',.9,bump=.35,scale=9);cr=mat('stone','#f6ecd8',.7,bump=.08,scale=6);ld=mat('lead','#8b98a2',.5,metal=.35,bump=.1,scale=5)
box('hs',(11,8,9),(0,0,-1.0),bk,B,.05);box('cor',(11.6,8.6,.42),(0,0,3.6),cr,B,.10);box('rf',(11,8,.2),(0,0,3.86),ld,B,.02)
for y_ in(-4.03,4.03):
    for x_ in(-3.9,-1.95,0,1.95,3.9):
        for z_ in(.2,2.1):box('hw',(.95,.08,1.3),(x_,y_,z_),cr,B,.02);box('hg',(.75,.12,1.1),(x_,y_,z_),mat('wgl0','#33506a',.1,coat=.6),B,.01)
rt=random.Random(5)
for i in range(26):
    x_=rt.choice((-1,1))*rt.uniform(8.5,30);y_=rt.uniform(2,17);g_=mat('tre%d'%(i%3),('#4f7a36','#6a9140','#3f6a34')[i%3],.95,bump=.8,scale=1.2);h_=rt.uniform(1.6,3.0)
    zz=-4.4+4.0*math.exp(-((x_/34)**2+((y_+4)/22)**2))
    for k in range(5):ball('tr',(h_*rt.uniform(.5,.8),)*3,(x_+rt.uniform(-1,1)*h_*.6,y_+rt.uniform(-.6,.6)*h_,zz+h_*rt.uniform(.6,1.5)),g_,B,14)
for sx,sy,L_x in((0,-4.1,1),(0,4.1,1),(-5.6,0,0),(5.6,0,0)):
    ln=11.2 if L_x else 8.2;s_=(ln,.24,.16) if L_x else (.24,ln,.16);box('bt',s_,(sx,sy,4.95),cr,B,.03);box('bb',s_,(sx,sy,4.05),cr,B,.03);n=int(ln/.42)
    for i in range(n+1):
        a=-ln/2+ln*i/n;lathe('bl',spl([(.055,0),(.075,.10),(.105,.28),(.06,.52),(.05,.62),(.075,.76)],3),cr,(a if L_x else sx,sy if L_x else a,4.12),B,14)
for x_ in(-5.6,5.6):
    for y_ in(-4.1,4.1):box('pi',(.62,.62,1.25),(x_,y_,4.55),cr,B,.04);ball('pb',.30,(x_,y_,5.45),cr,B,24)
TUR=empty('tur',(0,0,3.9),B);gl_=mat('wgl','#26394a',.08,coat=.8);oc=[(1.55*math.cos(pi/8+k*pi/4),1.55*math.sin(pi/8+k*pi/4)) for k in range(8)];mesh('oct',[(x,y,z) for z in(0,2.5) for x,y in oc],[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)],cr,TUR,False)
for k in range(8):
    a=k*pi/4;q=empty('wf',(1.44*math.cos(a),1.44*math.sin(a),0),TUR);q.rotation_euler=(0,0,a+pi/2);box('g',(.62,.04,1.35),(0,-.01,1.35),gl_,q,.02);[box('m',(.035,.06,1.35),(x_,-.02,1.35),cr,q,.005) for x_ in(-.10,.10)];[box('m',(.62,.06,.035),(0,-.02,z_),cr,q,.005) for z_ in(.95,1.35,1.75)];box('m',(.76,.08,.09),(0,-.02,2.06),cr,q,.01);box('m',(.76,.08,.09),(0,-.02,.66),cr,q,.01)
lathe('cap',spl([(1.85,2.5),(1.88,2.62),(1.55,2.85),(.95,3.25),(.42,3.62),(.26,3.85),(.30,3.95),(.0,3.96)],5),ld,(0,0,0),TUR,8*6)
mst=mat('mast','#f4efe2',.4,coat=.3);tube('ms',[(0,0,3.8),(0,0,8.9)],.075,mst,TUR);gd=mat('gilt','#f2b53a',.22,metal=1);ball('mb',.15,(0,0,8.98),gd,TUR,24);tube('mv',[(0,0,9.0),(0,0,9.75)],.035,gd,TUR)
for a in range(4):q=empty('va',(0,0,9.25),TUR);q.rotation_euler=(0,0,a*pi/2+.5);tube('v',[(0,0,0),(.52,0,0)],.024,gd,q);box('vb',(.05,.05,.20),(.58,0,0),gd,q,.01)
q=empty('ar',(0,0,9.66),TUR);q.rotation_euler=(0,0,.95);tube('a',[(-.55,0,0),(.55,0,0)],.028,gd,q);mesh('ah',[(.85,0,0),(.52,0,.15),(.52,0,-.15)],[(0,1,2)],gd,q,False);mesh('at',[(-.5,0,0),(-.85,0,.2),(-.78,0,0),(-.85,0,-.2)],[(0,1,2,3)],gd,q,False)
TB=empty('tball',(0,0,7.9),TUR);tr=mat('tbr','#bd141b',.34,coat=.5,bump=.06,scale=7);ball('tb',.80,(0,0,0),tr,TB,72)
for k in range(8):tube('rb',[(.807*math.cos(a)*math.cos(k*pi/8),.807*math.cos(a)*math.sin(k*pi/8),.807*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]],.014,mat('tbs','#9c1218',.4),TB,cyc=True)
lathe('tcl',[(.10,.78),(.17,.79),(.17,.90),(.08,.92)],gd,(0,0,0),TB,30);lathe('tcl',[(.08,-.92),(.17,-.90),(.17,-.79),(.10,-.78)],gd,(0,0,0),TB,30)
def tball(h):TB.location=(0,0,4.86+3.06*h)   # 1 = top of the mast
# tall ships
def ship(x,y,s,rz,k,seed):
    e=empty('ship',(x,y,-4.2),B);e.scale=(s,)*3;e.rotation_euler=(0,0,rz);hl=hz('#3a2a22',k);bn=hz('#e6d2a2',k);sp=hz('#5a4028',k);sl=hz('#fbf0d8',k*.8)
    def hu(u,v):
        q=u*2-1;w=2.3*(1-abs(q)**3.2)*(.55+.45*v)+.02;return(q*11.5+1.4*max(0,q)*v,0,0) if False else (q*11.5+1.6*max(0,q)**2*v,w*(1 if True else 0),-.4+3.0*v+.9*abs(q)**2.4*v)
    for sg in(-1,1):grid('h',lambda u,v,sg=sg:(lambda p:(p[0],sg*p[1],p[2]))(hu(u,v)),30,6,hl,e);grid('hb',lambda u,v,sg=sg:(lambda p:(p[0],sg*(p[1]+.05),p[2]))(hu(u,.62+.16*v)),30,2,bn,e)
    grid('dk',lambda u,v:(lambda p:(p[0],p[1]*(2*v-1),p[2]-.15))(hu(u,1.0)),30,4,sp,e);tube('bs',[(12.4,0,3.3),(19.0,0,6.0)],.16,sp,e,rad=[1,.4]);R=[]
    for mx_,mh in((-6.8,15.5),(.0,19.5),(6.8,17.0)):
        tube('m',[(mx_,0,1.5),(mx_,0,mh)],.20,sp,e,rad=[1.1,.4])
        for f,w in((.36,4.6),(.58,3.7),(.77,2.7)):
            z=mh*f+1.4;box('y',(.16,w*2,.16),(mx_+.25,0,z),sp,e,.03);ball('fs',(.30,w*.92,.26),(mx_+.30,0,z+.18),sl,e,24)
        for sy in(-1,1):R+=[[(mx_+o_,sy*2.1,2.6),(mx_,0,mh*.72)] for o_ in(-1.2,-.4,.4,1.2)]
        R+=[[(mx_,0,mh*.95),(min(18.5,mx_+8.2),0,3.6 if mx_<5 else 5.6)]]
    strands('rg',R,.035,sp,e);fl=grid('fl',lambda u,v:(-6.8-2.4*u,.22*math.sin(u*6+seed),15.6+1.2*v),12,3,mat('ensg'+str(seed),['#c8242a','#2a4fa0','#e6b43a'][seed%3],.8),e);return e
SH=[ship(-13,62,1.0,.25,.10,0),ship(15,84,1.0,-.3,.24,1),ship(-31,104,1.0,.1,.36,2),ship(3,128,1.05,.35,.48,3),ship(38,118,1.0,-.15,.42,4),ship(-52,140,1.0,.2,.55,5),ship(29,58,1.0,2.7,.10,6)]
# on board: rail, ship's clock in its box, telescope (looks back at the house)
D_=empty('deck',(0,46,-1.6),B);mah=wood_('mah','#8a3f1e',1.3,.25,.6,0,.45);brs=mat('brs','#e0a43c',.18,metal=1,bump=.02,scale=80)
box('rail',(6,.24,.07),(0,0,0),wood_('rail','#b87a45',.9,.4,.3,0,.5),D_,.02)
for i in range(-6,7):lathe('rp',spl([(.035,-.9),(.055,-.7),(.035,-.35),(.05,-.12),(.035,-.03)],3),mah,(i*.45,0,0),D_,18)
CR=empty('chr',(0,.0,.035),D_)
for a,s_ in(((0,-.092,.045),(.20,.014,.09)),((0,.092,.045),(.20,.014,.09)),((-.093,0,.045),(.014,.18,.09)),((.093,0,.045),(.014,.18,.09)),((0,0,.005),(.19,.18,.010))):box('bx',s_,a,mah,CR,.003)
lathe('gm',[(.083,.074),(.088,.074),(.088,.082),(.083,.082),(.083,.074)],brs,(0,0,0),CR,60);CF=empty('cf',(0,0,.075),CR);CF.rotation_euler=(.32,0,pi);lathe('cas',spl([(.064,-.055),(.070,-.05),(.070,.012),(.076,.014),(.076,.022),(.068,.024),(.066,.016)],3),brs,(0,0,0),CF,60)
f=disc('df',.0665,png('dfm','d_ship.png',1,1),CF,64);f.rotation_euler=(-pi/2,0,0);f.location=(0,0,.013);blu=mat('blus','#1c2f6e',.2,metal=.8)
def hand(L,w,z,m=blu):o=mesh('hd',[(-w,-L*.18,0),(w,-L*.18,0),(w*.5,L*.75,0),(0,L,0),(-w*.5,L*.75,0)],[(0,1,2,3,4)],m,CF,False);o.location=(0,0,z);return o
HH=hand(.034,.0030,.0145);HM=hand(.054,.0022,.0155);HS=hand(.050,.0007,.0165,mat('sec','#c01822',.4))
def chrono(sec):HS.rotation_euler=(0,0,-2*pi*sec/60);m_=sec/60;HM.rotation_euler=(0,0,-2*pi*m_/60);HH.rotation_euler=(0,0,-2*pi/12)
TL=empty('tel',(-.0,0,.20),D_);lathe('ts',spl([(.045,-.165),(.05,-.16),(.016,-.13),(.013,-.02),(.018,0)],3),brs,(0,0,0),TL,30);TT=empty('tt',(0,0,.02),TL)
for r_,a,b_,m_ in((.034,-.30,.12,mat('leath','#6a3018',.6,bump=.25,scale=140)),(.0375,.10,.15,brs),(.0365,-.32,-.29,brs),(.028,-.52,-.31,brs),(.030,-.53,-.505,brs),(.023,-.68,-.52,brs),(.029,-.70,-.675,brs)):o=lathe('tu',[(r_-.004,a),(r_,a),(r_,b_),(r_-.004,b_)],m_,(0,0,0),TT,40);o.rotation_euler=(pi/2,0,0)
SB=bpy.data.objects.new('sunB',bpy.data.lights.new('sunB','SUN'));col.objects.link(SB);SB.data.angle=.02;SB.data.energy=5.0;SB.data.color=lin('#ffdba0')[:3]
def london(d=(.62,.42,-.40),e=5.0):use('B');SB.data.energy=e;SB.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();world('#86bfe0',.95)
# ================================================================== C the phone on the blanket, popcorn, the remote
CC=setcol('C');Co=empty('C',(60,0,0));bk_=img('blank','t_blan.png',.95,'t_blan.png',.5,14,14,sheen=.5)
o=grid('blk',lambda u,v:((u-.5)*1.1,(v-.5)*1.3,.010*math.sin(u*9+2*v)*(1-math.exp(-((u-.5)**2+(v-.5)**2)*70))+.012*nn(u*1.1,v*1.3,6)*(1-math.exp(-((u-.5)**2+(v-.5)**2)*90)) if False else .010*math.sin(u*9+2*v)*(1-math.exp(-((u-.5)**2+(v-.5)**2)*70))),80,80,bk_,Co)
if not o.data.uv_layers:
    uv=o.data.uv_layers.new()
    for l in o.data.loops:p=o.data.vertices[l.vertex_index].co;uv.data[l.index].uv=(p.x/1.1+.5,p.y/1.3+.5)
PC,SCR=phone(['chat0','chat1','chat2','lock0','lock'],Co);PC.location=(0,0,.001);random.seed(3);pcm=[mat('pop0','#fff6dc',.85,sss=.2),mat('pop1','#ffe29a',.85,sss=.2)]
for i in range(16):
    a=random.random()*6.28;r=random.uniform(.10,.24);x_,y_=(random.choice((-1,1))*random.uniform(.062,.13),random.uniform(-.13,.14));q=empty('pc',(x_,y_,.010),Co);q.rotation_euler=[random.random()*6 for _ in range(3)]
    for k in range(7):d=V((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized();ball('p',random.uniform(.0045,.0075),d*.0065,pcm[k==0],q,14)
C1=area('c1',(59.55,.45,.6),(60,0,0),9,.35,'#ffd9a8');C2=area('c2',(60.6,.1,.5),(60,0,0),4,.4,'#c9b2ff')
