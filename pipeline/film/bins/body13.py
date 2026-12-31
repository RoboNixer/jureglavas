from scipy.interpolate import CubicSpline
def I(p):return os.path.abspath(p)
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
def nn(x,y,s,z=3.1):return nz.noise(V((x*s,y*s,z)))
def rnd(a,b):return random.uniform(a,b)
def emi(n,c,k):m=mat(n,c,.6,emit=k);m.cycles.emission_sampling='NONE';return m
def boxm(name,png,h,sx,sz,rough=.85,bump=.6,dist=.006):   # tiled picture projected from all sides (metres)
    m=imgmat(name,I(png),0,rough);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE');tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/sx,1/sx,1/sz);L.new(tc.outputs['Object'],mp.inputs['Vector']);t.projection='BOX';t.projection_blend=.05;L.new(mp.outputs[0],t.inputs['Vector'])
    if h:
        th=N.new('ShaderNodeTexImage');th.image=bpy.data.images.load(I(h));th.image.colorspace_settings.name='Non-Color';th.projection='BOX';th.projection_blend=.05;L.new(mp.outputs[0],th.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=dist;L.new(th.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],B_(m,'Normal'))
    return m
def wood_(name,c,sc=1.0,rough=.55,coat=.1,rot=0,lo=.45):
    m=mat(name,c,rough,coat=coat);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);mp.inputs['Rotation'].default_value=(0,0,rot);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(I('grain.png'),check_existing=True);t.projection='BOX';t.projection_blend=.1;L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);r=N.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.45;r.color_ramp.elements[0].color=tuple(q*lo for q in k[:3])+(1,);r.color_ramp.elements[1].color=k;L.new(t.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
def leaves(name,ell,n,s,cols,parent,seed=1,sss=0):
    R=np.random.default_rng(seed);k=R.integers(0,len(ell),n);C=np.array([e[0] for e in ell]);Q=np.array([e[1] for e in ell]);d=R.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];P=C[k]+d*Q[k]*(R.uniform(.70,1.06,n)[:,None]);u=np.cross(d,R.normal(size=(n,3)));u/=np.linalg.norm(u,axis=1)[:,None];nn_=d+R.normal(size=(n,3))*.45;v=np.cross(nn_,u);v/=np.linalg.norm(v,axis=1)[:,None];sz=s*R.uniform(.7,1.3,n)[:,None];q=np.stack([P-u*sz,P+v*sz*.5,P+u*sz,P-v*sz*.5],1);me=bpy.data.meshes.new(name);me.from_pydata(q.reshape(-1,3).tolist(),[],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(n)]);o=link(bpy.data.objects.new(name,me),parent)
    for i,c_ in enumerate(cols):me.materials.append(mat(name+c_,c_,.55,sss=sss))
    me.polygons.foreach_set('material_index',R.integers(0,len(cols),n));return o
def strandsob(X,r,m,parent):
    n,k=X.shape[:2];h=bpy.data.hair_curves.new('s');h.add_curves([k]*n);h.attributes['position'].data.foreach_set('vector',X.reshape(-1).astype('f4'));ra=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT');ra.data.foreach_set('value',np.tile(np.array(r,'f4'),n));h.materials.append(m);return link(bpy.data.objects.new('s',h),parent)
#FURMAT
#KNIT
#SLIPPER
def slip2(parent,side=1):   # an old man's tartan slipper with a fleece lining, toe towards -y
    e=empty('sl2',(0,0,0),parent);cl=imgmat('tartan',I('tartan.png'),0,.95) if 'tartan' not in bpy.data.materials else bpy.data.materials['tartan'];fl=mat('fleece','#fff0d6',.98,sheen=.9,bump=1.0,scale=240);so=mat('slso','#3a2a22',.8)
    Y=lambda s_:.130-.275*s_
    def hw(s_):return float(np.interp(s_,[0,.03,.08,.18,.40,.62,.78,.88,.95,.985,1],[0,.018,.029,.036,.036,.046,.047,.040,.027,.015,0]))
    cx=lambda s_:side*.008*sm((s_-.4)/.4)
    P=[(cx(q)+hw(q),Y(q)) for q in np.linspace(0,1,40)]+[(cx(q)-hw(q),Y(q)) for q in np.linspace(1,0,40)][1:-1];N=len(P);mesh('so',[(x*1.06,y*1.02,z) for z in(0,.013) for x,y in P],[tuple(range(N))[::-1],tuple(range(N,2*N))]+[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],so,e,False);mesh('in',[(x*.96,y*.98,.0165) for x,y in P],[tuple(range(N))],fl,e,False)
    H=lambda s_:float(np.interp(s_,[.40,.50,.65,.80,.92,.98,1],[.074,.070,.058,.046,.032,.016,.002]))
    def up(u,v):s_=.40+.60*v;a=pi*u;return(cx(s_)+hw(s_)*1.07*math.copysign(abs(math.cos(a))**.75,math.cos(a)),Y(s_)*1.02-.0*math.sin(a),.010+H(s_)*math.sin(a)**.62)
    grid('up',up,40,36,cl,e,lambda u,v:(u*.62,v*.62),False)
    def wall(u,v):
        q=2*u-1;s_=.42*abs(q)**.9*1.0;x=math.copysign(hw(max(.001,s_)),q)*1.05;return(cx(s_)+x*(1+.05*math.sin(pi*v)),Y(s_)*1.02,.010+(.030+.016*abs(q)**2)*v)
    grid('wl',wall,48,8,cl,e,lambda u,v:(u*1.0,v*.14),False)
    ring=[(cx(.42*abs(q)**.9)+math.copysign(hw(max(.001,.42*abs(q)**.9)),q)*1.03,Y(.42*abs(q)**.9)*1.02,.042+.016*abs(q)**2) for q in np.linspace(-1,1,17)]+[(cx(.41)+hw(.41)*1.04*math.cos(pi*u),Y(.405)-.004*math.sin(pi*u),.022+.066*math.sin(pi*u)**.62) for u in(.10,.22,.36,.5,.64,.78,.90)]
    tube('rg',ring,.0098,fl,e,cyc=True);return e
#PLANTS
white=mat('wpaint','#f6f1ea',.45,coat=.2);iron=mat('iron','#17191d',.4,coat=.4)
# ================================================================== A the street (x along the pavement, y to the houses, kerb y=-.30, wall y=1.25, house fronts y=4)
CA=setcol('A');A=empty('A')
PINK=mat('pinkw','#f58fb1',.9,bump=.10,scale=70);BLUE=mat('bluew','#74aef0',.9,bump=.10,scale=70);CRM=mat('crmw','#fbe3b4',.9);MNT=mat('mntw','#9fdcc0',.9)
TEAL=mat('teald','#0b7f88',.28,coat=.8);YEL=mat('yeld','#ffbe0b',.28,coat=.8)
def dig(k,h,parent,loc,c=None,rot=(0,0,0)):
    q=quad('dg'+k,h*.75,h,img('dg_'+k,f'd_{k}.png',.5,True),parent);q.location=loc;q.rotation_euler=rot;return q
WIN={}
def window(p,x,z,w,h,key=None):
    e=empty('win',(x,3.98,z),p);t=.07
    for a in(-1,1):box('wf',(t,.12,h+2*t),(a*(w/2+t/2),0,h/2),white,e,.008);box('wf',(w,.12,t),(0,0,(h+t/2 if a>0 else -t/2)),white,e,.008)
    box('wm',(.035,.09,h),(0,.0,h/2),white,e,.004);box('wm',(w,.09,.035),(0,0,h*.62),white,e,.004);box('ws',(w+.30,.24,.07),(0,-.05,-t-.02),white,e,.012)
    q=quad('wd',w,h,imgmat('wday',I('w_day.png'),0,.15) if 'wday' not in bpy.data.materials else bpy.data.materials['wday'],e);q.location=(0,.02,0)
    L={'day':q}
    for n_,png,k in(('dark','w_dark.png',.10),('lit',key or 'w_dark.png',2.2 if key else .10)):
        nm=n_+png
        if nm not in bpy.data.materials:m=imgmat(nm,I(png),k,.2);m.cycles.emission_sampling='NONE'
        o=quad('wl',w,h,bpy.data.materials[nm],e);o.location=(0,.02,0);L[n_]=o
    WIN.setdefault(p.name,[]).append(L);return e
def shut():   # drawn curtains, a warm glow behind them
    m=imgmat('shut',I('w_shut.png'),.10,.8);m.cycles.emission_sampling='NONE';L=WIN['HO'][0];q=quad('wl',1.20,1.45,m,L['day'].parent);q.location=(0,.02,0);L['shut']=q
def wins(p,k):
    for L in WIN.get(p.name,[]):
        for q,o in L.items():o.hide_render=q!=k
def door(p,x,m,num,parts=None):
    e=empty('door',(x,3.97,.18),p);box('d',(.92,.06,2.02),(0,0,1.01),m,e,.006)
    for a in(-1,1):box('jb',(.10,.18,2.60),(a*.52,-.01,1.28),white,e,.010);box('pn',(.30,.03,.55),(a*.20,-.03,.42),m,e,.014);box('pn',(.30,.03,.70),(a*.20,-.03,1.42),m,e,.014)
    box('jt',(1.14,.18,.10),(0,-.01,2.60),white,e,.010);box('jt2',(.94,.16,.06),(0,-.01,2.07),white,e,.006);fl_=imgmat('fan'+num,I('w_wal.png'),0,.2) if 0 else None
    fan=box('fan',(.94,.02,.44),(0,.02,2.33),emi('fan_'+num,'#ffc46a',1.6),e,0);fand=box('fand',(.94,.02,.44),(0,.018,2.33),mat('fandk','#4a6076',.15,coat=1),e,0);[box('fb',(.03,.05,.44),(a*.17,0,2.33),white,e,.002) for a in(-1,1)]
    box('lb',(.27,.02,.065),(0,-.036,.92),brass,e,.006);b=ball('kn',.036,(.36,-.075,1.02),brass,e,28);tube('kns',[(.36,-.02,1.02),(.36,-.07,1.02)],.013,brass,e);dig(num,.24,e,(0,-.048,1.72));return e,fan,fand
stone=mat('stone','#c9c2b6',.85,bump=.3,scale=30);roofm=mat('roof','#7a4b52',.8,bump=.6,scale=14)
def house(c,m,dx,num,dm,key,name):
    p=empty(name,(0,0,0),A);box('hw',(3.5,.3,5.6),(c,4.17,2.8),m,p,0);box('hq',(.09,.34,5.6),(c-1.75,4.15,2.8),white,p,.01);box('hb',(3.5,.05,.18),(c,4.0,.09),mat('plinth','#5d5560',.9),p,0)
    box('ev',(3.6,.36,.16),(c,3.92,5.62),white,p,.02);mesh('ro',[(c-1.78,3.70,5.68),(c+1.78,3.70,5.68),(c+1.78,6.4,7.9),(c-1.78,6.4,7.9)],[(0,1,2,3)],roofm,p,False);box('ch',(.62,.5,1.5),(c+1.2,5.6,8.0),brk,p,.01);[lathe('cp',spl([(.09,0),(.11,.3),(.09,.34)],2),mat('pot','#c46a44',.8),(c+1.05+.3*i,5.6,8.75),p,20) for i in(0,1)]
    D=door(p,dx,dm,num) if num else None
    window(p,c+.80,1.02,1.20,1.45,key);window(p,c+.80,3.55,1.05,1.30,None);window(p,c-.80,3.55,1.05,1.30,None)
    if num:box('stp',(1.35,.62,.17),(dx,3.66,.085),stone,p,.015)
    else:window(p,c-.8,1.02,1.2,1.45,None)
    return p,D
brk=boxm('brk','brick.png','brick_h.png',.9,.6)
XO,XW=-1.85,1.65   # the two gates and doors
HO,DO_=house(-1.0,PINK,XO,'8',TEAL,'w_nur.png','HO');HW_,DW=house(2.5,BLUE,XW,'6',YEL,'w_wal.png','HW')
HL,_1=house(-4.5,CRM,0,None,None,None,'HL');HR,_2=house(6.0,MNT,0,None,None,None,'HR');HL2,_3=house(-8.0,BLUE,0,None,None,None,'HL2');HR2,_4=house(9.5,PINK,0,None,None,None,'HR2')
shut()
# garden wall with gaps for the gates
GAP=.52;segs=[(-9,XO-GAP),(XO+GAP,XW-GAP),(XW+GAP,10)]
for a,b in segs:box('gw',(b-a,.20,.60),((a+b)/2,1.25,.30),brk,A,.006);box('gc',(b-a+.06,.27,.055),((a+b)/2,1.25,.627),stone,A,.012)
for x in(XO-GAP,XO+GAP,XW-GAP,XW+GAP):box('gp',(.24,.26,.86),(x,1.25,.43),brk,A,.006);box('gt',(.31,.33,.06),(x,1.25,.885),stone,A,.012);ball('gb',.105,(x,1.25,1.01),stone,A,28)
# pavement, kerb, road, paths, lawn
pav=[mat('pav%d'%i,c_,.9,bump=.25,scale=45) for i,c_ in enumerate(('#cfc6bb','#c4bbb0','#d9d1c6'))];r_=random.Random(5);GRN=empty('grn',(0,0,0),A)
for i in range(24):
    for j in range(3):box('pv',(.592,.47,.05),(-6.6+i*.60+.3*(j%2),-.03+j*.478,-.025),pav[r_.randrange(3)],GRN,.006)
box('kb',(30,.16,.20),(0,-.37,-.10),mat('kerb','#aaa39a',.9,bump=.3,scale=30),A,.02);quad('rd',40,16,mat('road','#4a4f5a',.95,bump=.5,scale=90),A,True).location=(0,-8.45,-.12)
for x in(XO,XW):[box('pt',(.86,.50,.05),(x,1.50+k*.52,-.018),pav[(k+int(x))%3],GRN,.01) for k in range(4)]
gb_=mat('soil','#6a5a35',.95);quad('sl',30,3.0,gb_,GRN,True).location=(0,2.72,-.035)
RN=np.random.default_rng(5);n=26000;x=RN.uniform(-4.0,5.0,n);y=RN.uniform(1.42,3.9,n);ok=(abs(x-XO)>.46)&(abs(x-XW)>.46);x,y=x[ok],y[ok];n=len(x);L=RN.uniform(.04,.10,n);dx,dy=RN.normal(size=n)*.4,RN.normal(size=n)*.4;strandsob(np.stack([np.stack([x,y,0*x-.03],1),np.stack([x+dx*L*.4,y+dy*L*.4,L*.6-.02],1),np.stack([x+dx*L*1.1,y+dy*L*1.1,L-.02],1)],1),[.0032,.0026,.0006],furmat('grsm','#2f7a22','#8fd04a',.6),GRN)
HGC=['#2f7d2c','#3f9636','#57ab3f','#256a26']
def hedge(x,parent):box('hi',(.42,2.2,.95),(x,2.65,.48),mat('hgi','#1f5a20',1),parent,.1);leaves('hedge',[((x,1.7+i*.24,.55),(.25,.28,.52)) for i in range(9)],7000,.032,HGC,parent,abs(int(x*7))+9)
hedge(.75,A);hedge(-2.95,A);hedge(4.45,A)
# lamp post on the kerb between the two gates
LPX,LPY=.10,.02;lathe('lp',spl([(0,0),(.13,0),(.13,.12),(.085,.18),(.075,.55),(.05,.62),(.042,2.75),(.06,2.80),(.05,2.86),(0,2.88)],3),iron,(LPX,LPY,0),A,32);LAN=empty('lan',(LPX,LPY,2.88),A);tube('lx',[(-.24,0,-.12),(.24,0,-.12)],.016,iron,LAN)
for k in range(4):a=k*pi/2+pi/4;tube('lr',[(.09*math.cos(a),.09*math.sin(a),0),(.17*math.cos(a),.17*math.sin(a),.36)],.010,iron,LAN)
lathe('lt',[(.26,.35),(.20,.40),(.07,.52),(.04,.60),(0,.63)],iron,(0,0,0),LAN,4).rotation_euler=(0,0,0);LGL=lathe('lg',[(.115,.01),(.225,.35)],glassm('lgl','#fff6df',.8),(0,0,0),LAN,4);LBL=ball('lb',(.07,.07,.11),(0,0,.17),mat('lampoff','#f5efe0',.4),LAN,24);LBO=ball('lb2',(.075,.075,.115),(0,0,.17),emi('lampon','#ffc26a',9),LAN,24)
# tree in our garden: bare branches + one crown per season
TR=empty('tr',(-.55,2.35,0),A);bark=mat('bark','#5a4336',.95,bump=.8,scale=40);TIP=[];rb=random.Random(8)
def branch(p,d,l,r,k):
    q=p+d*l;m_=p.lerp(q,.5)+V((rb.uniform(-.05,.05),rb.uniform(-.05,.05),0))*l;tube('br',[p,m_,q],r,bark,TR,rad=[1,.86,.7],res=3)
    if k==0:TIP.append(q);return
    for i in range(3 if k>1 else 2):
        a=rb.uniform(0,6.28);s=rb.uniform(.45,.75);nd=(d+V((math.cos(a)*s,math.sin(a)*s,rb.uniform(.0,.25)))).normalized();branch(q,nd,l*rb.uniform(.62,.78),r*.62,k-1)
branch(V((0,0,0)),V((.03,-.02,1)),1.35,.075,3)
CROWN=[((t.x,t.y,t.z),(.42,.40,.34)) for t in TIP]
SEA={k:empty(k,(0,0,0),A) for k in('jan','apr','jul','oct','snow')}
def crown(k,cols,n,s):o=leaves('cr'+k,CROWN,n,s,cols,SEA[k],3,.1);o.location=TR.location;return o
crown('apr',['#ffb3cf','#ff8fba','#ffd9e6','#ff9cc4'],12000,.036);crown('jul',['#4f9f3c','#6cb944','#3c8634','#8acb52'],11000,.052);crown('oct',['#f08a1d','#e2531c','#ffc02e','#c93a1e'],8500,.050)
B=SEA['apr']
for i in range(16):tulip(XO+(.56+.12*(i%4)+rb.uniform(-.03,.03))*(1 if i%2 else -1),1.55+.20*(i//4)+rb.uniform(-.05,.05),rb.uniform(.26,.38),rb.choice(('#ff3d6e','#ffd21f','#ff8a1f','#fff3e6')),i)
leaves('pet',[((XO+.8,1.6,.01),(1.6,1.6,.02))],420,.016,['#ffb3cf','#ff8fba'],SEA['apr'],7)
B=SEA['jul']
for i,(x_,y_,h_,s_) in enumerate(((XO+.72,1.55,1.05,1.0),(XO+1.02,1.85,1.35,1.1),(XO-.72,1.62,1.20,1.05),(XO-1.0,2.0,.95,.9))):sunflower(x_,y_,h_,s_,-pi/2+(.2 if i%2 else -.2),i)
leaves('fl',[((XO+.7,.9,.012),(2.2,1.5,.02))],1500,.045,['#f08a1d','#e2531c','#ffc02e','#c93a1e'],SEA['oct'],9)
def pumpkin(x,y,z,r,p):
    om=mat('pump','#f0761a',.4,coat=.4)
    def f(u,v):a=2*pi*u;b=pi*v;k=1-.13*abs(math.cos(a*5))**.6*math.sin(b)-.0;return(r*k*math.sin(b)*math.cos(a),r*k*math.sin(b)*math.sin(a),r*.80*math.cos(b)-.10*r*math.exp(-((math.sin(b))/.25)**2)*(1 if v<.5 else 0))
    e=empty('pm',(x,y,z+r*.76),p);grid('pk',f,80,30,om,e);tube('ps',[(0,0,r*.6),(.01,0,r*.92),(.04,.0,r*1.08)],r*.10,mat('pst','#5d7a34',.8),e)
pumpkin(XO+GAP+.42,1.25,.655,.17,SEA['oct']);pumpkin(XO+GAP+.80,1.25,.655,.12,SEA['oct']);pumpkin(XO-.50,3.50,.17,.20,SEA['oct'])
# ---- the bins
BGRN=mat('bing','#1fa04a',.38,coat=.25,bump=.05,scale=300);BLID=mat('bingl','#17873d',.36,coat=.3,bump=.05,scale=300)
SNM=mat('sno','#eef3fd',.75,sss=.12,bump=.30,scale=70)
class Bin:
    def __init__(s,num,parent):
        s.e=empty('bin'+num,(0,0,0),parent);s.t=empty('bt',(0,.27,.10),s.e);b=empty('bb',(0,-.27,-.10),s.t);s.b=b
        o=rbox('bd',.56,.60,.06,.98,.07,BGRN,b,.17);rbox('rm',.62,.66,.945,.995,.08,BGRN,b,0)
        for a in(-1,1):box('rib',(.035,.03,.74),(a*.165,-.279,.52),BGRN,b,.012,(.052,0,0))
        box('rb2',(.36,.03,.035),(0,-.292,.90),BGRN,b,.01,(.05,0,0));cush('ld',.655,.72,.13,(0,-.012,1.035),(-.03,0,0),.05,BLID,b,.012);box('lp',(.24,.07,.03),(0,-.375,1.025),BLID,b,.012);tube('hd',[(-.24,.36,.985),(-.24,.41,.985),(.24,.41,.985),(.24,.36,.985)],.018,BLID,b);s.W=[]
        tube('ax',[(-.29,.27,.10),(.29,.27,.10)],.012,iron,b)
        for a in(-1,1):
            w=empty('wh',(a*.285,.27,.10),b);o=lathe('w',spl([(0,-.022),(.05,-.022),(.06,-.012),(.085,-.022),(.10,-.018),(.103,0),(.10,.018),(.085,.022),(.06,.012),(.05,.022),(0,.022)],2),mat('tyre','#1b1c1f',.7),(0,0,0),w,36);o.rotation_euler=(0,pi/2,0);[box('sp',(.050,.10,.014),(0,0,0),mat('spk','#55585e',.5),w,.002,(k*pi/3,0,0)) for k in range(3)];s.W.append(w)
        dig(num,.40,b,(0,-.2785,.36),rot=(.054,0,0))
        s.cap=empty('cap',(0,0,0),b);cush('sc',.63,.69,.17,(0,-.01,1.125),(-.03,.01,0),.05,SNM,s.cap,.02)
    def at(s,x,y,tilt=0,roll=0,yaw=0,snow=False,z=0):
        s.e.location=(x,y,z);s.e.rotation_euler=(0,0,yaw);s.t.rotation_euler=(-tilt,0,0);tree(s.cap,snow)
        for w in s.W:w.rotation_euler=(roll,0,0)
B8,B6=Bin('8',A),Bin('6',A)
# ---- snow
def solef(px,py):return None
RES=.0125;GX0,GX1,GY0,GY1=-4.4,5.4,-.42,3.98;NX,NY=int((GX1-GX0)/RES)+1,int((GY1-GY0)/RES)+1
def pic(shape,s):return cv2.GaussianBlur(shape.astype('f4'),(0,0),s)
def soles(H,x,y,ang,kind,res,ox,oy,dep,side=0):   # stamps one sole into a height picture; ang 0 = toe to +x
    N=int(.42/res)|1;c=N//2;yy,xx=np.mgrid[0:N,0:N];u=(xx-c)*res;v=(yy-c)*res;a,b=u*math.cos(ang)+v*math.sin(ang),-u*math.sin(ang)+v*math.cos(ang)
    if kind=='stick':m=np.clip((.021-np.hypot(u,v))/.006+.5,0,1);e=np.exp(-((np.hypot(u,v)-.032)/.008)**2)*.10
    else:
        l,w=(.140,.047) if kind=='slip' else (.155,.052);q=np.where(a>0,w*(1.0-.0*a),w*.80);wa=np.where(abs(a)<.045,q*(.80+.20*(abs(a)/.045)),q);r=np.sqrt((np.clip(abs(a)-l+w,0,9)/1.0)**2+(b-.006*side*np.sign(a)*(a>0))**2);sd=wa-r;m=np.clip(sd/.010+.5,0,1);e=np.exp(-((sd+.012)/.010)**2)*.20
        if res<.008:m*=(1-.05*((np.sin(a*2*pi/.014)>.55)&(np.sin(b*2*pi/.014)>.55))*(sd>.012)) if kind=='slip' else (1-.30*((np.sin(a*2*pi/.030)>.0)^(np.abs(b)<.010))*(sd>.008))
    i0=int(round((x-ox)/res))-c;j0=int(round((y-oy)/res))-c;h,w_=H.shape
    y0,y1,x0,x1=max(0,j0),min(h,j0+N),max(0,i0),min(w_,i0+N)
    if y0<y1 and x0<x1:M,E=m[y0-j0:y1-j0,x0-i0:x1-i0],e[y0-j0:y1-j0,x0-i0:x1-i0];H[y0:y1,x0:x1]=np.minimum(H[y0:y1,x0:x1],H[y0:y1,x0:x1]*0+(HB_[y0:y1,x0:x1]-dep)*M+(1-M)*9)+E*dep*(M<.5)
def line(H,pts,wd,dep,res,ox,oy):
    M=np.zeros(H.shape,'f4');P=np.array([[(x-ox)/res*8,(y-oy)/res*8] for x,y in pts]).astype(np.int32);cv2.polylines(M,[P.reshape(-1,1,2)],False,1,max(1,int(wd/res)),cv2.LINE_AA,3);M=np.clip(cv2.GaussianBlur(M,(0,0),.8),0,1);E=np.clip(cv2.GaussianBlur(M,(0,0),2.5)-M,0,1);H[:]=H-dep*M+E*dep*.35
def field(name,H,ox,oy,res,parent,zf=None):
    h,w_=H.shape;xx,yy=np.meshgrid(np.arange(w_)*res+ox,np.arange(h)*res+oy);co_=np.stack([xx,yy,H],-1).reshape(-1,3).astype('f4');i=(np.arange(h-1)[:,None]*w_+np.arange(w_-1)[None]).reshape(-1);F_=np.stack([i,i+1,i+w_+1,i+w_],1).astype('i4');me=bpy.data.meshes.new(name);me.vertices.add(len(co_));me.vertices.foreach_set('co',co_.reshape(-1));me.loops.add(F_.size);me.loops.foreach_set('vertex_index',F_.reshape(-1));me.polygons.add(len(F_));me.polygons.foreach_set('loop_start',np.arange(0,F_.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F_),4,'i4'));me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(F_),bool));return link(bpy.data.objects.new(name,me),parent,SNM)
def smooth_noise(h,w,cell,sd):r=np.random.default_rng(sd);return cv2.resize(r.normal(size=(max(2,int(h/cell)+2),max(2,int(w/cell)+2))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def base(h,w,res,sd=1):return .055+.010*smooth_noise(h,w,.7/res,sd)+.0045*smooth_noise(h,w,.17/res,sd+1)+.0016*smooth_noise(h,w,.05/res,sd+2)
def walk(H,pts,kind,res,ox,oy,stride,w,dep,stick=0,sd=1,phase=0):
    p=np.array(pts,'f8');k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];c=CubicSpline(k,p);L=k[-1];s=phase;i=0;q=random.Random(sd);out=[]
    while s<L:
        a=c(s);d=c(min(L,s+.02))-c(max(0,s-.02));an=math.atan2(d[1],d[0]);sd_=1 if i%2 else -1;n_=(-math.sin(an),math.cos(an));soles(H,a[0]+n_[0]*w*sd_+q.uniform(-.01,.01),a[1]+n_[1]*w*sd_,an+sd_*.13+q.uniform(-.05,.05),kind,res,ox,oy,dep,sd_);out.append((a,an))
        if stick and i%2==0:t=c(min(L,s+.10));soles(H,t[0]-n_[0]*(w+.17),t[1]-n_[1]*(w+.17),0,'stick',res,ox,oy,dep*1.25)
        s+=stride;i+=1
    return out
BX8=(-1.28,.20);BX6=(1.30,.20)
WPATH=[(-1.28,.62),(-.75,.66),(0,.58),(.75,.63),(1.30,.74),(1.60,1.15),(1.66,1.8),(1.64,2.5),(1.65,3.15)]
SNA=empty('sna',(0,0,0),SEA['snow']);SNB=empty('snb',(0,0,0),SEA['snow']);SNC=empty('snc',(0,0,0),SEA['snow'])
def road():
    r2=.04;h,w_=int(7/r2)+1,int(16/r2)+1;H=-.115+.09+.012*smooth_noise(h,w_,20,5)+.006*smooth_noise(h,w_,5,6)
    for y in(-2.1,-3.6,-5.4,-6.9):Y=int((y+7.45)/r2);H[Y-3:Y+3]-=.030
    H[-1]=-.0;H[-2]=-.02;return field('rs',cv2.GaussianBlur(H,(0,0),.7),-8,-7.42,r2,SEA['snow'])
RSN=road()
mk=np.ones((NY,NX),'f4');XX,YY=np.meshgrid(np.arange(NX)*RES+GX0,np.arange(NY)*RES+GY0)
hill=.075*(1/(1+np.exp(-(YY-1.42)/.05)))*(1/(1+np.exp(-(abs(XX-XO)-.50)/.05)))*(1/(1+np.exp(-(abs(XX-XW)-.50)/.05)))
HB_=base(NY,NX,RES)+hill;HB_[:3]=np.linspace(-.06,0,3)[:,None]+.02
Ha=HB_.copy();
for a in(-.285,.285):line(Ha,[(XO+a,3.3),(XO+a*1.0,1.6),(-1.62+a,.95),(-1.28+a,.42)],.055,.034,RES,GX0,GY0)
walk(Ha,WPATH,'slip',RES,GX0,GY0,.36,.085,.062,1,3,.05);OA=field('oa',cv2.GaussianBlur(Ha,(0,0),.75),GX0,GY0,RES,SNA)
Hb=HB_.copy()
for X0,X1 in((XO,BX8[0]),(XW,BX6[0])):
    for a in(-.285,.285):line(Hb,[(X0+a,3.3),(X0+a,1.6),((X0+X1)/2+a,.95),(X1+a,.42)],.05,.026,RES,GX0,GY0)
walk(Hb,[(XO+.14,3.2),(XO+.1,1.9),(-1.35,.92),(-.4,.75),(.6,.80),(1.35,1.0),(1.55,1.6),(1.50,2.4),(1.52,3.2)],'boot',RES,GX0,GY0,.42,.09,.030,0,5);walk(Hb,[(XO-.12,3.2),(XO-.12,1.9),(-1.5,.70),(-.4,.50),(.6,.52),(1.45,.72),(1.80,1.5),(1.80,2.4),(1.80,3.2)],'boot',RES,GX0,GY0,.46,.10,.034,0,6,.2);OB_=field('ob',cv2.GaussianBlur(Hb,(0,0),.75),GX0,GY0,RES,SNB)
def cap(x0,x1,y,z,d,h,parent,sd=1):
    L=x1-x0;nu=max(6,int(L/.06))
    def f(u,v):x=x0+L*u;a=pi*v;e=min(1,(min(u,1-u)*L)/.07+.02)**.5;r=1+.13*nn(x,sd,2.2)+.06*nn(x,sd+5,7);return(x,y-math.copysign(abs(math.cos(a))**.6,math.cos(a))*d/2*(1+.05*nn(x,sd+9,3)),z+h*r*e*math.sin(a)**.55)
    return grid('cap',f,nu,14,SNM,parent,None,False)
for i,(a,b) in enumerate(segs):cap(a,b,1.25,.652,.25,.085,SEA['snow'],i)
for x in(XO-GAP,XO+GAP,XW-GAP,XW+GAP):ball('gs',(.098,.098,.055),(x,1.25,1.085),SNM,SEA['snow'],24);cush('gq',.30,.32,.05,(x,1.25,.925),(0,0,0),.02,SNM,SEA['snow'],.006)
for x in(.75,-2.95,4.45):cush('hs',.62,2.5,.28,(x,2.66,1.02),(0,0,0),.05,SNM,SEA['snow'],.03)
for c in(-8,-4.5,-1,2.5,6,9.5):
    for x,z,w_ in((c+.8,.985,1.42),(c+.8,3.515,1.27),(c-.8,3.515,1.27)):cap(x-w_/2,x+w_/2,3.86,z-.06,.16,.075,SEA['snow'],int(c*3)+int(z))
    o=grid('rs',lambda u,v,c=c:(c-1.82+3.64*u,3.60+2.8*v+.0,5.70+2.22*v+.12+.02*nn(u*9,v*9,1)-.12*(v<.02)),40,20,SNM,SEA['snow'],None,False);cap(c-1.82,c+1.82,3.68,5.66,.26,.19,SEA['snow'],int(c)+20);cap(c+.86,c+1.54,5.6,8.74,.5,.10,SEA['snow'],3)
for x in(XO,XW):cush('sc1',.26,.62,.10,(x-.55,3.65,.175),(0,0,0),.02,SNM,SEA['snow'],.01);cush('sc2',.24,.62,.10,(x+.56,3.65,.175),(0,0,0),.02,SNM,SEA['snow'],.01);cap(x-.60,x+.60,3.86,2.82,.22,.06,SEA['snow'],8)
lathe('ls',spl([(.30,.40),(.27,.43),(.12,.56),(.05,.66),(0,.68)],2),SNM,(LPX,LPY,2.88),SEA['snow'],24)
for t in TIP:ball('ts',(.09,.09,.035),V(TR.location)+t+V((0,0,.02)),SNM,SEA['snow'],14)
sky={}
for k in('dawn','day','night'):
    m=imgmat('sk'+k,I(f'sk_{k}.png'),1.0,1);m.cycles.emission_sampling='NONE';q=quad('sk'+k,70,46,m,A);q.location=(0,34,-6);q.visible_shadow=False;q.visible_diffuse=False;sky[k]=q
# the houses across the road (seen from our kitchen window)
FAR=empty('far',(0,0,0),A)
for i,m in enumerate((CRM,MNT,PINK,BLUE,CRM)):
    x=-7.2+i*3.6;box('fh',(3.5,.3,5),(x,-15.2,2.5),m,FAR,0);mesh('fr',[(x-1.8,-15,5),(x+1.8,-15,5),(x+1.8,-18,7.2),(x-1.8,-18,7.2)],[(0,1,2,3)],SNM,FAR,False)
    for a,z in((-.8,1.2),(.8,3.4),(-.8,3.4)):box('fw',(1.2,.1,1.4),(x+a,-15.0,z+.6),white,FAR,.01);box('fg',(1.0,.1,1.2),(x+a,-14.97,z+.6),emi('fgl','#ffb85c',1.4),FAR,0);box('fk',(1.0,.1,1.2),(x+a,-14.975,z+.6),mat('fgk','#3c5268',.2),FAR,0)
    box('fd',(.95,.1,2.1),(x+.8,-14.98,1.05),[TEAL,YEL][i%2],FAR,.01)
tree(FAR,False)
# things on the doorsteps
BAL=empty('bal',(XO+.36,3.72,.18),A)
def bf(d):x,y,z=d;return(x*.24*(1+.02*math.cos(z*6)),y*.13,z*.24)
bmt=mat('foil','#ff3f86',.16,metal=.35,coat=1);ball('b',.24,(0,0,1.95),bmt,BAL,48,bf);q=quad('bq',.40,.40,img('balp','balloon.png',.3,True),BAL);q.location=(0,-.137,1.75);tube('bs',[(0,0,1.71),(.02,-.02,1.4),(-.02,.03,1.1),(0,.02,1.02)],.003,white,BAL)
WSTP=empty('wstp',(XW,3.62,.172),A);box('mat',(.78,.44,.018),(0,-.02,.008),mat('dmat','#a8702c',.98,bump=1,scale=190,c2='#7d4f1b'),WSTP,.004)
SLP=[slip2(WSTP,1),slip2(WSTP,-1)]
for k,s_ in enumerate(SLP):s_.location=(-.115+k*.125,-.02+k*.035,.018);s_.rotation_euler=(0,0,(.38,.62)[k]);s_.scale=(1.12,)*3;cush('ss',.050,.050,.016,(0,-.095,.050),(-.42,0,0),.01,SNM,s_,.002);[ball('sb',(q_,q_*.9,q_*.5),(rb.uniform(-.055,.055),rb.uniform(-.17,-.13),.002),SNM,s_,12) for q_ in [rb.uniform(.004,.009) for _ in range(5)]]
stk=wood_('stkw','#8a4a1f',3,.35,.5,0,.5);STK=empty('stk',(.30,.235,.0),WSTP);tube('s',[(0,-.10,0),(0,0,.45),(0,.02,.82),(0,.02,.88),(-.012,.02,.925),(-.05,.02,.945),(-.09,.02,.925),(-.098,.02,.885)],.0125,stk,STK);lathe('sf',[(0,0),(.018,0),(.016,.05),(.013,.055)],mat('rub','#17181b',.7),(0,-.10,0),STK,20);cush('sts',.05,.05,.03,(0,-.09,.035),(0,0,0),.01,SNM,STK,.004)
OSTP=empty('ostp',(XO,3.60,.172),A);box('mat2',(.78,.44,.018),(0,-.02,.008),mat('dmat','#a8702c',.98),OSTP,.004);WL=[]
for k,(c_,s_) in enumerate((('#1d4fa8',1.12),('#1d4fa8',1.12),('#ff9a1f',.98),('#ff9a1f',.98))):w=welly(OSTP,c_,s_);WL.append(w);w.location=((-.25,-.125,.085,.195)[k],-.16,.018);w.rotation_euler=(0,0,(-.10,.08,-.06,.12)[k])
# Walter's biscuit tin on the lid of his bin
TIN=empty('tin',(0,-.02,1.0),A);TINB=empty('tinb',(.125,.02,0),TIN);TINB.scale=(1.22,1.22,1.45);tm=imgmat('tinm',I('tin.png'),0,.25);B_(tm,'Coat Weight').default_value=.6;grid('ts',lambda u,v:(.135*math.cos(2*pi*u),.135*math.sin(2*pi*u),.10*v),72,2,tm,TINB,lambda u,v:(u,v));lathe('tl',spl([(0,.128),(.120,.128),(.137,.122),(.140,.112),(.140,.090)],3),mat('tinr','#c3132a',.25,coat=.6),(0,0,0),TINB,72);lathe('tg',[(.1405,.090),(.1405,.097)],brass,(0,0,0),TINB,72)
CARD=empty('card',(-.075,-.160,.0),TIN);CARD.rotation_euler=(0,0,-.06);cq=grid('cq',lambda u,v:((u-.5)*.30,-.012*math.sin(pi*u)-.020*(1-v),.25*v),16,8,img('ncw','n_wal.png',.85),CARD,None,False);rib=mat('rib','#ffcf3f',.35,sheen=.5)
SUN=bpy.data.objects.new('sunA',bpy.data.lights.new('sunA','SUN'));col.objects.link(SUN);SUN.data.angle=.03
AF1=area('af1',(-1.5,-5,4),(0,1,1),0,3.5,'#ffffff');LMP=bpy.data.objects.new('lmp',bpy.data.lights.new('lmp','POINT'));LMP.data.shadow_soft_size=.10;LMP.data.color=lin('#ffb45c')[:3];LMP.location=(LPX,LPY-.0,3.0);col.objects.link(LMP)
SPT=bpy.data.objects.new('spt',bpy.data.lights.new('spt','SPOT'));SPT.data.color=lin('#ffb868')[:3];SPT.data.shadow_soft_size=.05;SPT.data.spot_blend=.7;col.objects.link(SPT)
def street(k,sea,sun,c,d,amb,wc,wn='day',lamp=0,far=False,fill=0,fc='#cfdcff'):
    use('A')
    for n_,q in sky.items():q.hide_render=n_!=k
    for n_,p in SEA.items():tree(p,n_==sea)
    tree(GRN,sea!='snow');SUN.data.energy=sun;SUN.data.color=lin(c)[:3];SUN.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler();world(wc,amb)
    for p in(HO,HW_,HL,HR,HL2,HR2):wins(p,wn)
    for D in(DO_,DW):D[1].hide_render=wn!='lit';D[2].hide_render=wn=='lit'
    LMP.data.energy=lamp;LBO.hide_render=lamp<=0;LBL.hide_render=lamp>0;SPT.data.energy=0;tree(FAR,far);AF1.data.energy=fill;AF1.data.color=lin(fc)[:3]
    tree(BAL,False);tree(WSTP,sea=='snow');tree(OSTP,False);tree(TIN,False);tree(B8.e,True);tree(B6.e,False)
def snowv(k):tree(SNA,k=='a');tree(SNB,k=='b')
# Walter's shadow: a card only the lamp sees
SMX=mat('silm','#000000',1);SHW=[None];exec(open('sil.py').read().split("def birds")[0])
def wshadow(x,ph,y=3.45,on=True):
    if SHW[0]:bpy.data.objects.remove(SHW[0],do_unlink=True);SHW[0]=None
    if not on:return
    vs,fs=[],[]
    for q in walter(ph):b=len(vs);vs+=[(a,0,z) for a,z in q];fs.append(tuple(range(b,len(vs))))
    global col
    col=CA;me=bpy.data.meshes.new('ws');me.from_pydata(vs,[],fs);o=link(bpy.data.objects.new('ws',me),A,SMX);o.location=(x,y,.27)
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    SHW[0]=o
# ================================================================== N our front door from inside: two sticky notes (x=20)
CN=setcol('N');N_=empty('N',(20,0,0));TL2=mat('teald2','#0e8a92',.35,coat=.5,bump=.04,scale=90);box('d',(1.6,.06,2.4),(0,.03,0),TL2,N_,0)
for x,w_ in((-.42,.62),(.42,.62)):
    for a in(-1,1):box('m',(.022,.022,.95),(x+a*w_/2,-.006,0),TL2,N_,.007)
    for a in(-1,1):box('m',(w_,.022,.022),(x,-.006,a*.475),TL2,N_,.007)
def sticky(png,parent):
    e=empty('sk',(0,0,0),parent);o=grid('s',lambda u,v:((u-.5)*.20,-.002-.034*(1-v)**2.2,(v-1)*.20),14,14,img('st'+png,png,.9),e,None,False);return e,o
def curl(o,k,w=0):
    me=o.data
    for i,v in enumerate(me.vertices):u=(i%15)/14;q=(i//15)/14;me.vertices[i].co=((u-.5)*.20,-.002-k*(1-q)**2.0-w*(u-.5)*(1-q),(q-1)*.20*(1-k*.8*(1-q)))
    me.update()
S1,O1=sticky('n_me.png',N_);S2,O2=sticky('n_ben.png',N_)
SUNN=bpy.data.objects.new('sunN',bpy.data.lights.new('sunN','SUN'));col.objects.link(SUNN);SUNN.data.angle=.02;SUNN.data.energy=4.5;SUNN.data.color=lin('#ffe6c0')[:3];SUNN.rotation_euler=V((.62,.80,-.42)).to_track_quat('-Z','Y').to_euler();GN=empty('gn',(19.62,-.85,.72));blkm=mat('blkm','#000000')
for s_,w_,h_,x_,z_ in((0,.03,2,0,0),(0,2,.03,0,.05),(0,3,4,-2.0,0),(0,3,4,2.0,0),(0,3,3,0,2.1),(0,3,3,0,-2.1)):b=box('gb',(w_,.01,h_),(x_,0,z_),blkm,GN,0);b.visible_camera=False;b.visible_diffuse=False;b.visible_glossy=False
area('nf',(20.6,-1.6,.8),(20,0,0),20,1.2,'#dfe8ff')
# ================================================================== W kitchen window sill with two mugs, the street outside (x=40, sill top z=0)
CW=setcol('W');W_=empty('W',(40,0,0));SILL=mat('sill','#fbf4e8',.35,coat=.4);box('sl',(2.4,.42,.05),(0,0,-.025),SILL,W_,.012);box('und',(2.4,.04,1),(0,.12,-.55),mat('kwall','#f6b13c',.9),W_,0)
for a in(-1,1):box('wf',(.09,.07,1.7),(a*.56,.22,.83),SILL,W_,.008)
box('wf',(1.2,.07,.07),(0,.22,.035),SILL,W_,.008);box('wm',(.035,.06,1.6),(0,.22,.85),SILL,W_,.004);box('wm2',(1.2,.06,.035),(0,.22,.60),SILL,W_,.004)
VW={}
for k in('day','eve'):
    if os.path.exists(f'v_{k}.jpg'):m=imgmat('vw'+k,I(f'v_{k}.jpg'),1.15 if k=='day' else 1.5,1);m.cycles.emission_sampling='NONE';q=quad('vw',1.9,1.9*16/9,m,W_);q.location=(0,1.3,-1.0);VW[k]=q
def mug(txt,c,x,parent):
    e=empty('mg',(x,0,0),parent);m=mat('mug'+c,c,.22,coat=.9);lathe('m',spl([(0,0),(.040,0),(.047,.008),(.049,.10),(.046,.106),(.043,.10),(.041,.014),(0,.012)],4),m,(0,0,0),e,64);s=1 if txt=='ME' else -1;tube('mh',[(s*.046,0,.084),(s*.080,0,.082),(s*.080,0,.030),(s*.046,0,.024)],.0068,m,e)
    lathe('tea',[(0,.090),(.044,.090)],mat('tea','#7a3c14',.12,coat=.8),(0,0,0),e,40);grid('ml',lambda u,v:(.0494*math.sin((u-.5)*1.75),-.0494*math.cos((u-.5)*1.75),.030+.043*v),30,2,img('ml'+txt,f'mug_{txt}.png',.3,True),e);return e
MH,MM=mug('HIM','#8fd0ff',-.075,W_),mug('ME','#ffd23f',.075,W_)
PWA,SWA=phone(['me0','me'],W_);PWB,SWB=phone(['ben0','ben'],W_)
WL1=area('w1',(39.2,-1.2,1.0),(40,0,.05),24,.8,'#ffe6c4');WL2=area('w2',(40.5,.7,.9),(40,0,0),9,.5,'#ffffff')
# ================================================================== P the chat on the baby's blanket (x=60)
CP=setcol('P');P_=empty('P',(60,0,0));KB=knitm('kb',c='#fff0dc');KB2=knitm('kb2',c='#ff9fc0')
bl=grid('bl',lambda u,v:((u-.5)*.72,(v-.5)*.72,.010*nn(u*4,v*4,1)+.014*math.sin(u*7+v*3)*(abs(u-.5)>.18)-.004),150,150,KB,P_,lambda u,v:(u*.72*24/2,v*.72*24/2),False);bl.data.uv_layers[0].name='knit'
def dummy(p):
    e=empty('dm',(0,0,0),p);pk=mat('dmp','#ff5c93',.25,coat=.7);cl=mat('dmc','#fff6ee',.3,coat=.5);grid('sh',lambda u,v:(.026*v*math.cos(2*pi*u)*(1-.16*abs(math.sin(2*pi*u))),.019*v*math.sin(2*pi*u),.006+.006*v*v),60,8,pk,e);lathe('bt',spl([(0,.013),(.010,.013),(.012,.006),(.011,.003)],3),cl,(0,0,0),e,30);tube('rg',[(.020*math.cos(a),.004*math.cos(a)-.0+.0,.016+.0+.018*math.sin(a)+.004) for a in [k*2*pi/22 for k in range(22)]],.0024,cl,e,cyc=True).rotation_euler=(1.25,0,0);return e
DM=dummy(P_);DM.location=(.070,.066,.016);DM.scale=(1.25,)*3;DM.rotation_euler=(0,0,.6)
def bsock(x,y,rz):
    e=empty('bs',(x,y,.012),P_);C=CubicSpline([0,.35,.6,1],[(0,.075,.014),(0,.026,.014),(.004,.000,.014),(.040,-.018,.012)])
    def f(u,v):
        s=1-(1-v)**1.0;p=C(s);d=C(min(1,s+.02))-C(max(0,s-.02));an=math.atan2(d[1],d[0]);r=.021*math.sqrt(max(0,1-max(0,(v-.80)/.20)**2));a=2*pi*u;return(p[0]-math.sin(an)*r*math.cos(a),p[1]+math.cos(an)*r*math.cos(a),p[2]+.013*(r/.021)*math.sin(a))
    o=grid('bsk',f,40,50,KB2,e,lambda u,v:(u*2,v*2.2));o.data.uv_layers[0].name='knit';e.rotation_euler=(0,0,rz);return e
BS1=bsock(-.100,.055,.15);BS2=bsock(-.098,-.055,-.25);BS1.scale=BS2.scale=(.85,)*3
PP,SP=phone(['chat0','chat1','chat2'],P_)
PL1=area('p1',(59.5,.45,.8),(60,0,0),5.5,.35,'#ffc98a');PL2=area('p2',(60.6,-.6,.9),(60,0,0),3.6,.7,'#a9b8ff')
# ================================================================== F one footprint, close up (x=80)
CF=setcol('F');F_=empty('F',(80,0,0));fr=.0045;fw,fh=int(1.5/fr),int(2.2/fr);HB_=base(fh,fw,fr,11)*1.0+.004*smooth_noise(fh,fw,6,20)*.3;Hf=HB_.copy()
for i,(x,y,s) in enumerate(((-.09,-.62,-1),(.09,-.30,1),(-.09,.04,-1),(.09,.38,1),(-.08,.74,-1))):soles(Hf,x,y,pi/2-s*.10,'slip',fr,-.75,-1.1,.038,s)
for x,y in((.245,-.52),(.235,.16),(.24,.86)):soles(Hf,x,y,0,'stick',fr,-.75,-1.1,.052)
Hf=cv2.GaussianBlur(Hf,(0,0),1.5);field('sf',Hf,-.75,-1.1,fr,F_)
SUNF=bpy.data.objects.new('sunF',bpy.data.lights.new('sunF','SUN'));col.objects.link(SUNF);SUNF.data.angle=.03;SUNF.data.energy=4.0;SUNF.data.color=lin('#ffc59a')[:3];SUNF.rotation_euler=V((.90,.25,-.36)).to_track_quat('-Z','Y').to_euler()
area('ff',(79.2,.6,1.4),(80,0,0),3.5,1.4,'#88a8ff')

FSL=slip2(F_,-1);FSL.rotation_euler=(0,0,pi+.10);FST=empty('fst',(0,0,0),F_);tube('s',[(0,0,.0),(0,0,.45),(0,0,.80),(0,.0,.88),(-.03,0,.925),(-.08,0,.925)],.0145,stk,FST);lathe('sf',spl([(0,0),(.0215,0),(.020,.045),(.0155,.055)],3),mat('rub','#17181b',.7),(0,0,0),FST,24)
