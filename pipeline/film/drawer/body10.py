random.seed(1)
# ---------------------------------------------------------------- materials
teal=mat('teal','#0eb0ab',.85,bump=.35,scale=60,c2='#14b6b0');orange=mat('orange','#f2620f',.42,bump=.05,scale=90,coat=.15);old=wood_('oldw','#8a4a1e',2.2,.42,.35);oldd=wood_('oldd','#6b3514',2.2,.45,.3);pale=wood_('pale','#d9ae74',2.6,.6,.05);dark=mat('dk','#120a06',.9)
soilm=mat('soil','#2b170c',.98,bump=1.0,scale=70,c2='#4a2c18');wool=mat('wool','#f7f3ea',.95,sheen=.6,bump=.8,scale=90);kraft=mat('kraft','#b98850',.88,bump=.35,scale=55,c2='#c9995f')
def V3(*a):return V(a)
def drawer(parent,w,d,h,fw,fh,fm,im_,th=.012,knob='bar'):   # open box behind a front panel; root = middle of the lower front edge, inside reaches towards +y
    e=empty('drw',(0,0,0),parent);box('fr',(fw,.020,fh),(0,-.010,fh/2),fm,e,.004)
    for s in(-1,1):box('sd',(th,d,h),(s*(w/2-th/2),d/2,h/2+.012),im_,e,.002)
    box('bk',(w,th,h),(0,d-th/2,h/2+.012),im_,e,.002);box('bt',(w-.004,d-.004,.008),(0,d/2,.014),im_,e,0)
    if knob=='bar':
        for s in(-1,1):lathe('kn',[(.0045,0),(.0045,.026)],brass,(s*.07,-.020,fh*.62),e,16).rotation_euler=(pi/2,0,0)
        tube('hb',[(-.092,-.046,fh*.62),(.092,-.046,fh*.62)],.0062,brass,e)
    return e
def paperq(png,w,h,parent,loc,rot,bend=.0,n=14,back='#e9dcc0',m=None):   # lying sheet with a gentle curl
    m=m or img('p'+png,png,.75);o=grid('pq',lambda u,v:((u-.5)*w,(v-.5)*h,bend*((2*u-1)**2+.6*(2*v-1)**3)+.0004),n,n,m,parent,None,False);o.location=loc;o.rotation_euler=rot;return o
# ================================================================ A the old cabinet and the palm (wall y=0, cabinet front y=-.44)
CA=setcol('A');A=empty('A');grid('wall',lambda u,v:(-1.8+3.6*u,.002*nz.noise(V((u*30,v*30,1))),-.2+3.4*v),60,60,teal,A)
quad('flA',6,5,wood_('flo','#8f5426',1.2,.5,.2),A,True).location=(0,-2.4,-.28);CW,CD,CT=1.08,.42,1.02;yF=-.44
box('cb',(CW,CD-.03,1.3),(0,-.02-(CD-.03)/2,CT-.67),oldd,A,.006);box('top',(CW+.05,CD+.05,.030),(0,-.235,CT+.004),old,A,.008)
LBL=mat('plate','#c39a4a',.3,metal=1,bump=.1,scale=60)
def lab(png,e,z,w=.150):
    h=w*.467;box('lp',(w+.018,.004,h+.018),(0,-.0215,z),LBL,e,.002);q=quad('lq',w,h,img('l'+png,png,.7),e);q.location=(0,-.0240,z-h/2)
def knb(e,z):lathe('k',spl([(0,.030),(.010,.029),(.0135,.022),(.010,.012),(.006,.006),(.009,0)]),brass,(0,-.020,z),e,24).rotation_euler=(pi/2,0,0)
FWd,FHt=.335,.180;k=0;DA=None
for j in range(6):
    for i in(-1,0,1):
        z=CT-.030-(j+1)*(FHt+.012)
        if i==0 and j==0:
            box('hole',(FWd-.03,.004,FHt-.02),(0,yF+.004+.026,z+FHt/2),dark,A,0);DA=drawer(A,FWd-.03,.36,FHt-.045,FWd,FHt,old,pale,knob=None);DA.location=(0,yF,z);lab('seed.png',DA,.112,.215);knb(DA,.036);continue
        e=empty('fd',(i*(FWd+.014),yF,z),A);box('ff',(FWd,.022,FHt),(0,-.010,FHt/2),old,e,.004);lab(f'lab{k%6}.png',e,.112);knb(e,.036);k+=1
# things on top: books, a jar of shells, a lens
bz=CT+.019
for q,(w_,d_,h_,c_) in enumerate(((.25,.17,.036,'#8c1f2b'),(.22,.16,.030,'#e8a21c'),(.20,.15,.040,'#23406e'))):
    z0=bz+(0,.036,.066)[q];e=empty('bk',(-.385,-.24,z0),A);e.rotation_euler=(0,0,(.10,-.12,.05)[q]);m=mat('bk'+c_,c_,.55,coat=.1);box('c',(w_,d_,.004),(0,0,.002),m,e,.001);box('c',(w_,d_,.004),(0,0,h_-.002),m,e,.001);box('s',(w_,.004,h_),(0,-d_/2,h_/2),m,e,.0015);box('p',(w_-.010,d_-.012,h_-.008),(0,.002,h_/2),mat('pages','#efe2c2',.9,bump=.6,scale=200),e,0);[box('g',(.004,.0012,h_*.9),(x,-d_/2-.002,h_/2),LBL,e,0) for x in(-w_*.33,w_*.33)]
gls=glassm('glj','#f4fffb',1.2,.02);J=empty('jar',(.39,-.22,bz),A);lathe('j',spl([(0,.003),(.060,.004),(.066,.012),(.066,.165),(.056,.180),(.058,.186)],4),gls,(0,0,0),J,48).visible_shadow=False;lathe('ld',spl([(.060,.184),(.062,.196),(.050,.202),(.012,.205),(.010,.215),(.016,.226),(0,.234)],4),brass,(0,0,0),J,40)
random.seed(4)
for q in range(46):
    a,r_=random.uniform(0,6.28),.048*random.random()**.5;o=ball('dt',(.0085,.0085,.017),(r_*math.cos(a),r_*math.sin(a),.014+q*.0026),mat('date%d'%(q%3),('#5a2a12','#7a3d18','#3f1c0c')[q%3],.35,coat=.4),J,12);o.rotation_euler=(random.uniform(0,3),random.uniform(0,3),0)
# cotton wool and the seed
grid('cw',lambda u,v:((u-.5)*(FWd-.058),.014+v*.325,.036+.016*nz.noise(V((u*7,v*8,2)))+.008*nz.noise(V((u*22,v*22,5)))-.020*math.exp(-(((u-.5)/.10)**2+((v-.42)/.10)**2))),50,50,wool,DA)
PALM0=V((0,.150,.034));SEED=empty('seed',PALM0,DA);ball('sd',1,(0,0,.010),mat('sdm','#6b3a18',.5,bump=.4,scale=160,c2='#3f1f0c'),SEED,28,lambda d:(d[0]*.0085*(1-.18*(d[2]>.6)),d[1]*.0085,d[2]*.021)).rotation_euler=(.2,1.35,.5)
# the palm: feather fronds rebuilt on every frame
def leafy(name,c1,c2,tr=.30,rough=.35):
    m=bpy.data.materials.new(name);m.use_nodes=True;N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED');b.inputs['Roughness'].default_value=rough;oi=N.new('ShaderNodeObjectInfo');r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c1);r.color_ramp.elements[1].color=lin(c2);L.new(oi.outputs['Random'],r.inputs['Fac']);L.new(r.outputs[0],b.inputs['Base Color']);t=N.new('ShaderNodeBsdfTranslucent');L.new(r.outputs[0],t.inputs[0]);ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=tr;o=next(n for n in N if n.type=='OUTPUT_MATERIAL');L.new(b.outputs[0],ms.inputs[1]);L.new(t.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],o.inputs['Surface']);return m
PG_=leafy('pg','#2f8a1e','#6cc22e');RACH=mat('rach','#8fb53a',.45,coat=.2)
NL=46;NR=16
class Frond:
    def __init__(s,parent,phi,elev,L,t0,seed):
        s.phi,s.elev,s.L,s.t0=phi,elev,L,t0;r=np.random.default_rng(seed);s.j=r.normal(size=(2,NL))*.06;s.o=None
        me=bpy.data.meshes.new('fr');n=2*NL*6;me.from_pydata([(0,0,0)]*n,[],[(q*6+a,q*6+b,q*6+c,q*6+d) for q in range(2*NL) for a,b,c,d in((0,1,3,2),(2,3,5,4))]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));s.o=link(bpy.data.objects.new('fr',me),parent,PG_);s.r=tube('ra',[(0,0,i*.01) for i in range(NR)],.0052,RACH,parent,rad=[1-.8*i/(NR-1) for i in range(NR)])
    def set(s,g,base,t=0):
        u=sm((g-s.t0)/.42);v=u>.01;s.o.hide_render=s.r.hide_render=not v
        if not v:return
        L=s.L*(.12+.88*u);op=sm((g-s.t0-.10)/.55);e0=1.50-(1.50-s.elev)*op;bend=(.20+.82*op)*(.75+.25*s.L/.8);sw=.020*math.sin(t*1.7+s.phi*3);cphi,sphi=math.cos(s.phi+sw),math.sin(s.phi+sw)
        x=z=0;P=[];T=[];n=60;an=lambda q:e0-bend*q**1.4+.01*math.sin(t*2.1+s.phi)
        for i in range(n+1):
            P.append((x,z));a=an(i/n);T.append(a);x+=L/n*math.cos(a);z+=L/n*math.sin(a)
        P=np.array(P);T=np.array(T);W=lambda p:np.stack([p[...,0]*cphi-p[...,1]*sphi,p[...,0]*sphi+p[...,1]*cphi,p[...,2]],-1)+np.array(base)
        ids=[int(round(i*n/(NR-1))) for i in range(NR)];setpts(s.r,[tuple(q) for q in W(np.stack([P[ids,0],np.zeros(NR),P[ids,1]],-1))])
        q=np.linspace(.13,.995,NL);px=np.interp(q,np.linspace(0,1,n+1),P[:,0]);pz=np.interp(q,np.linspace(0,1,n+1),P[:,1]);ta=np.interp(q,np.linspace(0,1,n+1),T);f=np.stack([np.cos(ta),0*ta,np.sin(ta)],-1);up=np.stack([-np.sin(ta),0*ta,np.cos(ta)],-1);O=np.stack([px,0*px,pz],-1);V_=[]
        ll=L*.36*np.sin(np.pi*(.10+.86*q))**.65*(.35+.65*op);ww=.0043*(.5+.5*op)*(L/.7)**.5
        for k_,sd in enumerate((-1,1)):
            side=np.array([0,sd,0]);fw=.62+s.j[k_]+.55*(1-op);d=f*fw[:,None]+side*(.80*op+.10)+up*(.30-.10*q[:,None]*0);d/=np.linalg.norm(d,axis=1)[:,None];d2=d-np.array([0,0,.42*op]);d2/=np.linalg.norm(d2,axis=1)[:,None];wv=np.cross(d,up+side*.3);wv/=np.linalg.norm(wv,axis=1)[:,None]
            a=O;b=O+d*(ll*.5)[:,None];c=b+d2*(ll*.5)[:,None];V_.append(np.stack([a-wv*ww*.6,a+wv*ww*.6,b-wv*ww,b+wv*ww,c-wv*ww*.08,c+wv*ww*.08],1))
        vv=W(np.concatenate(V_).reshape(-1,3)).astype('f4');s.o.data.vertices.foreach_set('co',vv.ravel());s.o.data.update()
PR=empty('palm',PALM0,DA);random.seed(9);FRO=[]
GA=2.39996
for q in range(17):FRO.append(Frond(PR,q*GA+.4,1.47-.053*q,.50+.012*q,.02+.34*(16-q)/16,q))
trk=mat('trk','#6e4522',.9,bump=.9,scale=70,c2='#4a2b14');TRK=empty('trk',(0,0,0),PR);lathe('tk',spl([(.040,0),(.048,.03),(.042,.12),(.037,.24),(.033,.31),(.012,.33),(0,.332)]),trk,(0,0,0),TRK,40);random.seed(5)
for q in range(92):
    a=q*GA;z=.012+q*.0033;rr=.045-.040*max(0,z-.05);o=mesh('sc',[(-.011,0,0),(.011,0,0),(.007,.012,.026),(-.007,.012,.026),(0,.003,.004)],[(0,1,2,3),(0,4,1)],mat('sca%d'%(q%2),('#8a5a2c','#5d3818')[q%2],.85,bump=.6,scale=90),TRK,False);o.location=(rr*math.cos(a),rr*math.sin(a),z);o.rotation_euler=(-.15,0,a-pi/2)
def palm(g,t=0):
    k=sm(g/.6);TRK.scale=(.25+.75*k,.25+.75*k,.02+.98*k);tree(TRK,g>.03);b=(0,0,.310*(.02+.98*k))
    for f in FRO:f.set(g*1.0,b,t)
# sun through an invisible window with leaves, on every teal wall
def gobo(parent,at,w=1.0):
    G=empty('gobo',at,parent);L=empty('lvg',(0,-.05,0),G);B=[];random.seed(12)
    for x in(-.80,-.27,.27,.80):B.append(box('g',(.030 if abs(x)<.5 else .09,.02,2.4),(x*w,0,0),dark,G,0))
    for z in(-1.05,-.36,.36,1.05):B.append(box('g',(1.7*w,.02,.030),(0,0,z),dark,G,0))
    for s,l_ in(((3,.02,5),(-2.3*w,0,0)),((3,.02,5),(2.3*w,0,0)),((1.8,.02,2),(0,0,2.05)),((1.8,.02,2),(0,0,-2.05))):B.append(box('g',s,l_,dark,G,0))
    for k in range(56):
        x=random.choice((-1,1))*random.uniform(.38,.80);z=random.uniform(-.1,1.05);s_=random.uniform(.035,.065);a=random.uniform(0,6);B.append(mesh('lf',[(x+s_*math.cos(a)*c-s_*.42*math.sin(a)*d,0,z+s_*math.sin(a)*c+s_*.42*math.cos(a)*d) for c,d in((1,0),(.4,1),(-.4,.9),(-1,0),(-.4,-.9),(.4,-1))],[tuple(range(6))],dark,L,False))
    for o in B:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
    G.scale=(1.35,1,1.35);return G,L
def sun(n):
    sl=bpy.data.lights.new(n,'SUN');sl.angle=.012;o=bpy.data.objects.new(n,sl);col.objects.link(o);return o
SA=sun('sa');GA_,LA=gobo(A,(-1.35,-1.35,2.75));A1=area('a1',(-1.4,-2.2,2.2),(0,-.2,1.3),26,1.2,'#fff1d8');A2=area('a2',(1.6,-2.2,1.6),(0,-.2,1.3),16,1.4,'#e4efff')
def aim(o,d):o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler()
def dayA(t,k=1.0):SA.data.energy=7.5*k;SA.data.color=lin('#ffe6bd')[:3];aim(SA,(.62,.62,-.62));LA.rotation_euler=(0,.03*math.sin(t*1.3),0);world('#fff3dc',.42)
# ================================================================ B the kitchen drawer from above (x=20). cabinet front y=0, worktop z=.90
CB=setcol('B');Bo=empty('B',(20,0,0));ZD=.735
stone=mat('stone','#f3ead8',.25,coat=.4,bump=.02,scale=40);box('wt',(2.4,.62,.032),(0,.285,.900),stone,Bo,.006);random.seed(2)
for q in range(170):
    o=ball('tz',(random.uniform(.004,.010),random.uniform(.003,.007),.0006),(random.uniform(-.5,.5),random.uniform(-.018,.30),.9162),mat('tz%d'%(q%4),('#f2620f','#0fa9a6','#d8a23a','#5a4a40')[q%4],.35),Bo,8);o.rotation_euler=(0,0,random.uniform(0,3))
for x in(-.62,.62):box('cf',(.60,.022,.165),(x,-.011,ZD+.082),orange,Bo,.004);box('cf',(.60,.022,.60),(x,-.011,ZD-.315),orange,Bo,.004)
box('cf',(.60,.022,.60),(0,-.011,ZD-.315),orange,Bo,.004);box('cav',(2.2,.02,.60),(0,.02,.40),dark,Bo,0);box('cav2',(2.2,.02,.20),(0,.075,.784),dark,Bo,0);grid('spl',lambda u,v:(-1.2+2.4*u,.598,.9+1.0*v),4,4,teal,Bo)
fl=mat('floor','#efe2c8',.3,coat=.35);N_,L_=nodes(fl);tc=N_.new('ShaderNodeTexCoord');ck=N_.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=1/.21;ck.inputs['Color1'].default_value=lin('#f3e7cf');ck.inputs['Color2'].default_value=lin('#1a9d9a');L_.new(tc.outputs['Object'],ck.inputs['Vector']);L_.new(ck.outputs[0],B_(fl,'Base Color'));quad('fl',4,3,fl,Bo,True).location=(.03,-1.0,0)
DRW,DRD=.50,.47
def kdrawer(parent):return drawer(parent,DRW,DRD,.125,.585,.165,orange,pale)
DK=kdrawer(Bo);DK.location=(0,0,ZD)
IT={k:empty('it'+k,(0,0,.019),DK) for k in('bag','bagopen','sep','oct','nov','dec','phone')}
def crum(x,y,s,a=1):return a*(.010*nz.noise(V((x*14,y*14,s)))+.006*nz.noise(V((x*34,y*30,s+4))))
def bag(parent,loc,rz,open_=False):   # a flat paper bag, top rolled over; bulbs make it bulge
    e=empty('bag',loc,parent);e.rotation_euler=(0,0,rz);W_,H_=.190,.275
    def f(u,v):
        a=2*pi*u;c,s=math.cos(a),math.sin(a);y=(v-.5)*H_;b=(math.sin(pi*min(1,max(0,v*1.08)))**.55)*(.034 if not open_ else .040)+.003;x=W_/2*math.copysign(abs(c)**.55,c);z=b*math.copysign(abs(s)**.75,s);lump=.007*math.exp(-((x-.04)/.03)**2-((y+.05)/.035)**2)+.008*math.exp(-((x+.035)/.03)**2-((y+.01)/.035)**2)+.006*math.exp(-((x-.02)/.03)**2-((y-.05)/.03)**2)
        q=crum(x,y,3 if s>0 else 9,1.1);return(x+crum(y,x,6,.6),y,max(.0006,.040+z+(lump if s>0 else 0)+(q if s>0 else 0)))
    grid('bg',f,72,60,kraft,e)
    if not open_:
        for j in range(3):o=grid('rl',lambda u,v,j=j:((u-.5)*W_*1.01,H_/2-.012-j*.001+.0105*math.cos(2*pi*v)*(1-.12*j),.044+.0105*math.sin(2*pi*v)*(1-.12*j)+.002*nz.noise(V((u*20,j,1)))),30,14,kraft,e)
    return e
BAG=bag(IT['bag'],(-.005,.205,0),.05)
nt=paperq('note.png',.150,.1034,BAG,(.0,-.038,.0885),(-.03,.0,-.06),.0045);TW=tube('tw',[(-.06,.040,.086),(-.03,.055,.090),(.0,.046,.089),(.03,.058,.090),(.062,.045,.084)],.0016,mat('twine','#c81e2c',.8),BAG)
# small things that end up in a drawer
def batt(p,x,y,z,rz,c='#111316',c2='#e8a21c',tilt=0):
    e=empty('bt',(x,y,z),p);e.rotation_euler=(0,tilt,rz);m1=mat('ba'+c,c,.25,coat=.6);m2=mat('ba'+c2,c2,.22,metal=.8);o=lathe('b',[(0,0),(.0068,0),(.0072,.001),(.0072,.032)],m1,(-.024,0,.0074),e,22);o.rotation_euler=(0,pi/2,0);o=lathe('b',[(.0072,.032),(.0072,.0475),(.0066,.0485),(.0028,.0487),(.0028,.0502),(0,.0503)],m2,(-.024,0,.0074),e,22);o.rotation_euler=(0,pi/2,0);return e
def tapr(p,x,y,z,c='#d9b45a'):
    e=empty('tr',(x,y,z),p);lathe('t',[(.018,0),(.031,0),(.031,.018),(.018,.018),(.018,0)],mat('tp'+c,c,.25,coat=.6),(0,0,0),e,44);lathe('t',[(.0165,.001),(.018,.001),(.018,.017),(.0165,.017),(.0165,.001)],mat('cdb','#a8794a',.9),(0,0,0),e,44);return e
def key(p,x,y,z,rz,c='#c9a24a'):
    e=empty('ky',(x,y,z),p);e.rotation_euler=(0,0,rz);m=mat('key'+c,c,.25,metal=1);tube('r',[(.012*math.cos(a),.012*math.sin(a),.002) for a in [k*pi/6 for k in range(12)]],.0026,m,e,cyc=True);box('s',(.036,.0045,.0028),(.030,0,.002),m,e,.0006);[box('q',(.003,.007,.0024),(.040+k*.005,-.005,.002),m,e,.0004) for k in range(2)];return e
def cand(p,x,y,z,rz,c):
    e=empty('cd',(x,y,z),p);e.rotation_euler=(0,0,rz);tube('c',[(-.030,0,.003),(.030,0,.003)],.0028,mat('cn'+c,c,.5,sss=.1),e);tube('w',[(.030,0,.003),(.035,.001,.0035)],.0006,blk,e)
    for k in range(6):tube('s',[(-.028+k*.010+.0032*0,.0030*math.cos(a),.003+.0030*math.sin(a)) if 0 else (-.028+k*.010+a*.0009,.0030*math.cos(a),.003+.0030*math.sin(a)) for a in [j*pi/4 for j in range(9)]],.0006,white,e,res=2)
def tmeas(p,x,y,z,rz):
    e=empty('tm',(x,y,z),p);e.rotation_euler=(0,0,rz);box('b',(.056,.052,.026),(0,0,.013),mat('tmb','#f7c51e',.35,coat=.4),e,.009);lathe('d',[(0,.0268),(.017,.0268),(.017,.026)],blk,(0,0,0),e,30);paperq('lab0.png',.060,.014,e,(.055,-.020,.004),(0,0,0),.002,m=mat('tpy','#fbe77a',.4))
def matches(p,x,y,z,rz):
    e=empty('mt',(x,y,z),p);e.rotation_euler=(0,0,rz);box('b',(.056,.036,.013),(0,0,.0065),mat('mtb','#c81e2c',.6),e,.001);box('b',(.044,.024,.0004),(0,0,.0133),mat('mty','#ffd45e',.6),e,0)
    for k in range(4):q=empty('m',(.045+.004*k,-.01+.008*k,.002),e);q.rotation_euler=(0,0,.4*k-.6);box('s',(.040,.002,.002),(0,0,0),pale,q,0);ball('h',(.003,.002,.002),(.021,0,0),mat('mh','#8c1420',.6),q,10)
def lbulb(p,x,y,z,rz):
    e=empty('lb',(x,y,z+.028),p);e.rotation_euler=(pi/2-.05,0,rz);lathe('g',spl([(.012,.0),(.013,.012),(.022,.030),(.029,.050),(.027,.068),(.014,.082),(0,.086)]),mat('lbg','#fff7ea',.15,coat=1),(0,0,0),e,40);lathe('s',[(0,-.026),(.006,-.025),(.012,-.020)]+[(.0125+.001*(k%2),-.019+k*.0024) for k in range(9)],chrome,(0,0,0),e,30)
def rband(p,x,y,z,c,r_=.022,ph=0):tube('rb',[((r_+.006*math.sin(3*a+ph))*math.cos(a)+x,(r_*.7+.005*math.sin(2*a+ph))*math.sin(a)+y,z+.002+.002*math.sin(2*a)) for a in [k*2*pi/16 for k in range(16)]],.0013,mat('rb'+c,c,.5),p,cyc=True)
def ballstr(p,x,y,z,c='#f3ead8',r_=.028):
    e=empty('bs',(x,y,z+r_),p);m=mat('str'+c,c,.95,bump=.5,scale=300);ball('c',r_*.96,(0,0,0),m,e,24);random.seed(3)
    for k in range(9):q=empty('w',(0,0,0),e);q.rotation_euler=(random.uniform(0,3),random.uniform(0,3),0);[tube('t',[(r_*math.cos(a),r_*math.sin(a),(j-1.5)*.0042) for a in [i*pi/7 for i in range(14)]],.0018,m,q,cyc=True) for j in range(4)]
def pencil(p,x,y,z,rz,c):
    e=empty('pn',(x,y,z+.0035),p);e.rotation_euler=(0,pi/2,rz);lathe('b',[(.0036,0),(.0036,.10)],mat('pn'+c,c,.4,coat=.4),(0,0,0),e,6);lathe('w',[(.0036,.10),(.0010,.114)],pale,(0,0,0),e,12);lathe('l',[(.0010,.114),(0,.118)],blk,(0,0,0),e,8);lathe('r',[(0,-.008),(.0034,-.007),(.0034,0)],mat('rbp','#f28a9a',.7),(0,0,0),e,12)
def bauble(p,x,y,z,c,r_=.030):
    e=empty('bb',(x,y,z+r_),p);e.rotation_euler=(1.2,.3,.5);ball('b',r_,(0,0,0),mat('bb'+c,c,.12,metal=.7,coat=1),e,40);lathe('cp',[(.007,r_*.96),(.0075,r_*1.18),(0,r_*1.2)],brass,(0,0,0),e,20);tube('lp',[(0,-.003,r_*1.2),(0,-.006,r_*1.4),(0,.006,r_*1.4),(0,.003,r_*1.2)],.0007,brass,e)
def cracker(p,x,y,z,rz):
    e=empty('ck',(x,y,z+.020),p);e.rotation_euler=(0,pi/2,rz);m=mat('ckr','#14853b',.3,metal=.5,coat=.4);g_=mat('ckg','#e9b53a',.22,metal=1);P=[(.018,-.095),(.019,-.075),(.007,-.056),(.0175,-.048),(.0175,.048),(.007,.056),(.019,.075),(.018,.095)];grid('c',lambda u,v:(lambda r_,z_:((r_*(1+(.10*math.sin(9*2*pi*u) if abs(z_)>.05 else 0)))*math.cos(2*pi*u),(r_*(1+(.10*math.sin(9*2*pi*u) if abs(z_)>.05 else 0)))*math.sin(2*pi*u),z_))(*P[int(round(v*7))]),60,7,m,e)
    for z_ in(-.040,.040):lathe('b',[(.0180,z_-.004),(.0180,z_+.004)],g_,(0,0,0),e,30)
    for z_ in(-.056,.056):tube('r',[(.0085*math.cos(a),.0085*math.sin(a),z_) for a in [k*pi/5 for k in range(10)]],.002,g_,e,cyc=True)
FAI=[]
def fairy(p,pts,n=16):
    tube('w',pts,.0011,mat('fw','#0d4a22',.5),p);cs=('#ffd45e','#ff4a4a','#4ac8ff','#66e07a');c=[mat('fa'+c_,c_,.3,emit=5) for c_ in cs]
    for q in c:q.cycles.emission_sampling='NONE'
    for k in range(n):
        u=k/(n-1)*(len(pts)-1);i=min(len(pts)-2,int(u));f=u-i;x,y,z=(pts[i][w_]*(1-f)+pts[i+1][w_]*f for w_ in range(3));FAI.append(ball('f',(.0036,.0036,.0062),(x,y,z+.004),c[k%4],p,12))
S_,O_,N_v,D_=IT['sep'],IT['oct'],IT['nov'],IT['dec']
batt(S_,.170,.070,0,.3);batt(S_,.172,.090,0,.25);key(S_,-.195,.40,0,-1.0);pencil(S_,-.215,.07,0,1.45,'#f7c51e');ballstr(S_,.185,.385,0);rband(S_,-.185,.310,0,'#2f9de0')
menu=lambda p,png,x,y,z,rz,b=.006:paperq(png,.115,.164,p,(x,y,z),(0,0,rz),b)
menu(O_,'menu1.png',.155,.215,.010,-.28,.010);tapr(O_,-.185,.215,.0);[batt(O_,-.15+.012*k,.045+.018*k,.0+.0*k,.9+.35*k,'#1f57c9','#f2f2f2') for k in range(3)];cand(O_,.10,.415,.055,.4,'#ff5fa2');cand(O_,.11,.400,.055,.1,'#4ac8ff');rband(O_,.10,.075,.075,'#e0341c',.022,1)
menu(N_v,'menu2.png',-.120,.330,.098,.32,.008);tmeas(N_v,.075,.055,.030,.35);lbulb(N_v,-.120,.105,.055,.8);matches(N_v,.150,.330,.040,-.5);pencil(N_v,.030,.385,.098,-.5,'#e0341c');tapr(N_v,.185,.140,.022,'#e9e4d6');[batt(N_v,.03-.02*k,.115+.022*k,.094,.2+.5*k,'#c81e2c','#f0f0f0') for k in range(2)];rband(N_v,-.05,.23,.105,'#33a04a',.024,2)
bauble(D_,.095,.205,.098,'#d0142c');bauble(D_,-.165,.215,.090,'#e9b53a',.024);CRK=empty('crk',(0,0,0),D_);cracker(CRK,.040,.300,.106,.35);fairy(D_,[(-.20,.13,.075),(-.13,.17,.115),(-.10,.12,.110),(-.04,.16,.118),(-.02,.10,.105),(.05,.13,.112),(.09,.10,.100),(.13,.15,.095),(.17,.20,.080),(.19,.27,.07)],18);[batt(D_,-.055+.05*k,.038+.012*(k%2),.062,1.2-.7*k,'#111316','#e8a21c') for k in range(3)]
PB,SCB=phone(['gran1','gran2','chat1','chat2'],IT['phone'])
# feet: striped pyjamas, fluffy slippers
FT=empty('feet',(0,-.60,0),Bo);pj=img('pj','pj.png',.9,sx=1,sy=1,sheen=.2);slp=mat('slp','#ff7fa8',.95,sheen=.9,bump=1.0,scale=220);slt=mat('slt','#ffd9e4',.98,sheen=1,bump=1.0,scale=180)
for s in(-1,1):
    e=empty('ft',(s*.085,0,0),FT);e.rotation_euler=(0,0,-s*.12);ball('s',1,(0,.030,.030),slp,e,40,lambda d:(d[0]*.052*(1+.10*d[1]),d[1]*.125,max(-.028,d[2]*.045)));tube('fz',[(.040*math.cos(a),-.030+.052*math.sin(a),.062+.006*math.sin(a)) for a in [k*2*pi/20 for k in range(20)]],.017,slt,e,cyc=True)
    grid('lg',lambda u,v:((.062+.016*v+.004*math.sin(6*pi*u))*math.cos(2*pi*u),-.035-.42*v-.03*math.sin(pi*v)+(.060+.016*v+.004*math.sin(6*pi*u+1))*math.sin(2*pi*u),.080+.86*v+.012*math.sin(v*60+math.sin(2*pi*u))*(v<.25)),40,40,pj,e)
SE=[empty('se%d'%k,((-.035,.040,-.03,0)[k],(-.075,-.085,-.07,-.07)[k],.916),Bo) for k in range(4)]
apm=mat('apple','#d3202a',.25,coat=.6,bump=.02,scale=20,c2='#e8a82a');mnd=mat('mand','#ff7d0a',.42,coat=.3,bump=.22,scale=500);pkm=mat('pump','#f07a12',.45,coat=.2)
def apple(p,x,y,r_,rz=0):o=ball('ap',1,(0,0,0),apm,p,32,lambda d:(lambda q:(d[0]*r_*q,d[1]*r_*q,d[2]*r_*.92-.35*r_*math.exp(-(d[0]**2+d[1]**2)/.06)*(1 if d[2]>0 else -.6)))(1));o.location=(x,y,r_*.9);o.rotation_euler=(.2,.1,rz);tube('s',[(x,y,r_*1.4),(x+.004,y,r_*1.9)],.0016,mat('stk','#4a2e14',.8),p)
apple(SE[0],-.17,.11,.037);apple(SE[0],-.10,.16,.036,2);apple(SE[0],-.185,.20,.035,4)
pk=empty('pk',(.15,.17,.0),SE[1]);ball('p',1,(0,0,.060),pkm,pk,60,lambda d:(lambda a:(d[0]*.082*(1-.10*abs(math.cos(4.5*a))**6*(1-abs(d[2]))),d[1]*.082*(1-.10*abs(math.cos(4.5*a))**6*(1-abs(d[2]))),d[2]*.060-.016*math.exp(-(d[0]**2+d[1]**2)/.05)*(1 if d[2]>0 else 0)))(math.atan2(d[1],d[0])));tube('s',[(0,0,.10),(.004,.004,.125),(.018,.006,.140)],.008,mat('pst','#5d7a2a',.8),pk,rad=[1.3,.9,1.0])
mg=empty('mg',(-.15,.14,0),SE[2]);mgm=mat('mug','#1f57c9',.2,coat=.8);lathe('m',spl([(0,.003),(.038,.003),(.042,.010),(.042,.088),(.0385,.090),(.0375,.080),(.0375,.012),(0,.012)],3),mgm,(0,0,0),mg,48);lathe('t',[(0,.072),(.0378,.072)],mat('choc','#6b3516',.12,coat=1),(0,0,0),mg,40);tube('h',[(.038,0,.074),(.066,0,.070),(.070,0,.045),(.060,0,.024),(.038,0,.020)],.006,mgm,mg);[ball('mm',(.008,.008,.006),(-.012+.013*k,.010-.012*(k%2),.074),white,mg,14) for k in range(3)]
for x,y in((.12,.12),(.19,.13),(.155,.185)):ball('md',(.032,.032,.029),(x,y,.029),mnd,SE[3],32)
firm=mat('fir','#1f6b34',.7);random.seed(3)
for bx,by,rz in((-.17,.14,.3),(-.12,.17,-.5),(-.20,.19,1.0)):
    q=empty('fi',(bx,by,.010),SE[3]);q.rotation_euler=(0,0,rz);tube('t',[(-.09,0,0),(.09,0,.006)],.0022,mat('stk','#4a2e14'),q);strands('n',[[(x,0,.003),(x+.012,s_*.013,.006+random.uniform(-.004,.006)),(x+.022,s_*.026,.006+random.uniform(-.006,.010))] for x in [-.09+.0032*k for k in range(56)] for s_ in(-1,1)],.0010,firm,q)
bauble(SE[3],-.10,.10,0,'#d0142c',.026)
B1=area('b1',(19.35,-.55,2.1),(20,-.25,.8),16,.5,'#fff0d8');B2=area('b2',(20.8,-.9,1.9),(20,-.25,.8),9,.8,'#e8f1ff');SB=sun('sb');GBo,LB=gobo(Bo,(-.9,-1.2,2.2),.8)
PL=bpy.data.lights.new('pl','POINT');PL.energy=0;PL.shadow_soft_size=.05;PL.color=lin('#ffc27a')[:3];PLO=bpy.data.objects.new('pl',PL);col.objects.link(PLO);PLO.location=(20.18,-.42,1.62)
def kitchen(mode,t=0):   # day | night (a warm lamp over the worktop) | xmas
    d=mode=='day';SB.data.energy=4.6 if d else 0;SB.data.color=lin('#ffe6bd')[:3];aim(SB,(.55,.45,-.95));B1.data.energy=22 if d else 6;B2.data.energy=12 if d else 4;B1.data.color=lin('#fff0d8' if d else '#ffc98a')[:3];B2.data.color=lin('#e8f1ff' if d else '#7f9dff')[:3];PL.energy=0 if d else 26;world('#fff3dc' if d else '#5a6fd0',.42 if d else .20)
def items(level,bag_='shut',ph=None):   # level 0 empty, 1 Sept, 2 Oct, 3 Nov, 4 Dec
    for i,k in enumerate(('sep','oct','nov','dec')):tree(IT[k],level>i);tree(SE[i],level==i+1)
    tree(IT['bag'],bag_=='shut');tree(IT['bagopen'],bag_=='open');tree(IT['phone'],ph is not None)
    if ph:show(SCB,ph)
# bulbs with little green noses, and the torn-open bag
skm=img('skin','skin.png',.62);tl_=leafmat_=None
def tintm(name,png,rough,tr):
    m=imgmat(name,os.path.abspath(png),0,rough);N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED');t=next(n for n in N if n.type=='TEX_IMAGE');oi=N.new('ShaderNodeObjectInfo');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(t.outputs[0],mx.inputs[6]);L.new(oi.outputs['Color'],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color']);tl=N.new('ShaderNodeBsdfTranslucent');ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=tr;o=next(n for n in N if n.type=='OUTPUT_MATERIAL');L.new(mx.outputs[2],tl.inputs[0]);L.new(b.outputs[0],ms.inputs[1]);L.new(tl.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],o.inputs['Surface']);return m
PET=tintm('pet','petal.png',.42,.38);TLF=tintm('tlf','tleaf.png',.45,.22);STEM=mat('tstem','#7fae4e',.5);NOSE=leafy('nose','#7cc93a','#a6dc52',.25,.35);rt=mat('roots','#e9dcc0',.8)
def bulb(parent,loc,rot,s=1.0,sh=.02):   # returns the shoot, scale.z = how far it is out
    e=empty('bu',loc,parent);e.rotation_euler=rot;e.scale=(s,)*3;grid('b',lambda u,v:(lambda q,z:(q*(1+.05*math.sin(2*pi*u*2+1))*math.cos(2*pi*u),q*math.sin(2*pi*u)*(.92 if math.sin(2*pi*u)<0 else 1),z))(.0208*float(np.interp(v,[0,.05,.15,.32,.5,.66,.8,.9,1],[.36,.66,.92,1,.88,.62,.36,.20,.12])),.060*v),36,24,skm,e);strands('r',[[(.007*math.cos(a),.007*math.sin(a),.002),(.012*math.cos(a+.3),.012*math.sin(a+.3),-.007),(.014*math.cos(a+.7),.014*math.sin(a+.7),-.012)] for a in [k*.7 for k in range(9)]],.0007,rt,e)
    n=empty('ns',(0,0,.051),e)
    for k,(a,h,w_) in enumerate(((0,1.0,.0062),(2.2,.80,.0056),(4.2,.62,.0052))):o=grid('n',lambda u,v:(w_*(1-v**2.2)*math.cos(2*pi*u)+.0012*math.cos(a)*(1+2*v),w_*.8*(1-v**2.2)*math.sin(2*pi*u)+.0012*math.sin(a)*(1+2*v),h*v),14,12,NOSE,n)
    n.scale=(1,1,sh);return n
BO=IT['bagopen'];bag(BO,(-.02,.352,-.012),.10,True);grid('mouth',lambda u,v:((.086*(1-.25*v))*math.cos(2*pi*u)-.005,.222+.05*v,.032+(.030*(1-.4*v))*math.sin(2*pi*u)),40,4,mat('inbag','#4a2e16',.95),BO)
NS=[];random.seed(8)
for x,y,z,rx,ry,rz,s_,h_ in((-.056,.102,.022,-1.0,.15,.35,1.05,.044),(.012,.098,.022,-1.0,.0,-.08,1.15,.058),(.080,.104,.022,-1.0,.0,-.45,1.0,.038),(-.024,.036,.022,-1.0,.0,.12,.95,.046),(.048,.040,.022,-1.0,.0,-.2,.95,.040),(-.096,.046,.022,-1.0,.0,.55,.9,.030)):NS.append((bulb(BO,(x,y,z),(rx-.22,ry,rz*.8),s_*1.05,h_),h_))
nt2=paperq('note.png',.120,.0827,BO,(.135,.060,.012),(-.05,.05,-.35),.004)
# ================================================================ C outside (x=40): teal garden wall, stone step, the drawer full of soil
CC=setcol('C');Co=empty('C',(40,0,0));grid('gw',lambda u,v:(-2.2+4.4*u,.05+.004*nz.noise(V((u*24,v*24,7)))+.003*nz.noise(V((u*70,v*70,2))),-.1+3.4*v),120,90,teal,Co)
ter=mat('terr','#d9794a',.8,bump=.35,scale=30,c2='#c4653a');random.seed(6)
for i in range(-4,5):
    for j in range(5):o=box('pv',(.302,.302,.03),(i*.31+(.155 if j%2 else 0),-.11-j*.31,-.016+random.uniform(-.002,.002)),mat('pav%d'%random.randrange(3),('#d98a5a','#cf7c4c','#e09a6a')[random.randrange(3)],.75,bump=.3,scale=25),Co,.004);o.rotation_euler=(random.uniform(-.006,.006),random.uniform(-.006,.006),0)
box('mort',(3,2,.02),(0,-.7,-.022),mat('mort','#b9a58c',.95,bump=.4,scale=80),Co,0)
CR=empty('crate',(0,-.30,0),Co)
for z in(.035,.125,.215):
    for y in(-.20,.20):box('sl',(.62,.016,.075),(0,y,z+.005),pale,CR,.003)
for s in(-1,1):
    for y in(-.18,.18):box('ps',(.03,.03,.26),(s*.285,y,.13),pale,CR,.003)
    for z in(.035,.125,.215):box('sl',(.016,.40,.075),(s*.305,0,z+.005),pale,CR,.003)
DO=kdrawer(Co);ZO=.262;DO.location=(0,-.535,ZO)
def soilz(x,y):return .118+.006*nz.noise(V((x*16,y*16,3)))+.004*nz.noise(V((x*45,y*45,8)))
SOIL=grid('so',lambda u,v:((u-.5)*(DRW-.03),.014+v*(DRD-.030),soilz((u-.5)*.47,v*.44)),90,80,soilm,DO)
random.seed(7)
for q in range(260):x,y=random.uniform(-.225,.225),random.uniform(.02,.44);r_=random.uniform(.002,.006);ball('cl',(r_,r_*.8,r_*.7),(x,y,soilz(x,y)+r_*.2),mat('cl%d'%(q%3),('#2b170c','#3d2413','#553520')[q%3],1),DO,8)
# tulips
def petm(n,L=.060,R=.0235,out=1.0):
    def f(u,v):
        q=2*u-1;r_=R*out*math.sin(pi*(.10+.70*v**.9))**.8*(1.0-.10*abs(q)**2*(v>.6));w_=1.20*(math.sin(pi*min(1,.13+.85*v**1.15))**.50)*(1-.12*v)+.02;a=q*w_;tip=L*v-.010*abs(q)**2*v**3;return(r_*math.cos(a)*(1+.05*q*q),r_*math.sin(a)*1.06,tip)
    vs=[];NU,NV=10,12;me=bpy.data.meshes.new(n);me.from_pydata([f(i/NU,j/NV) for j in range(NV+1) for i in range(NU+1)],[],[(j*(NU+1)+i,j*(NU+1)+i+1,(j+1)*(NU+1)+i+1,(j+1)*(NU+1)+i) for j in range(NV) for i in range(NU)]);l=me.uv_layers.new()
    for q in me.loops:i=q.vertex_index;l.data[q.index].uv=((i%(NU+1))/NU,(i//(NU+1))/NV)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(PET);return me
PM1,PM2=petm('p1'),petm('p2',.057,.0205)
def leafme(n,L,W_,arch):
    NU,NV=8,18;P=[]
    for j in range(NV+1):
        v=j/NV;a=1.45-arch*v**1.6;x=L*(v*.35*arch*v+.02*v);z=L*math.sin(1.45)*(v-.30*arch*v**2.6);w_=W_*(math.sin(pi*min(1,.12+.88*v**.75))**.75)*(1-.15*v)
        for i in range(NU+1):q=2*i/NU-1;P.append((x-.35*w_*(1-q*q)+.004*math.sin(9*v+3*q)*v,q*w_*.95,z+.10*w_*(1-abs(q))))
    me=bpy.data.meshes.new(n);me.from_pydata(P,[],[(j*(NU+1)+i,j*(NU+1)+i+1,(j+1)*(NU+1)+i+1,(j+1)*(NU+1)+i) for j in range(NV) for i in range(NU)]);l=me.uv_layers.new()
    for q in me.loops:i=q.vertex_index;l.data[q.index].uv=((i%(NU+1))/NU,(i//(NU+1))/NV)
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(TLF);return me
LM=[leafme('l%d'%k,L_,W_,a_) for k,(L_,W_,a_) in enumerate(((.205,.0235,.75),(.180,.0205,1.0),(.225,.0220,.55)))]
TC={'red':'#e00d22','pink':'#ff4f97','yel':'#ffc208','wht':'#fff4e4','pur':'#7d1fb0','org':'#ff6410'}
class Tulip:
    def __init__(s,parent,x,y,H,c,seed,t0):
        r=random.Random(seed);s.H,s.t0,s.seed=H,t0,seed;s.e=empty('tu',(x,y,soilz(x,y)-.004),parent);s.lean=(r.uniform(-.09,.09)+x*.45,r.uniform(-.07,.07)-(y-.22)*.35);b=r.uniform(-.018,.018);s.st=tube('st',[(0,0,0),(b*.5,0,.33),(b,0,.66),(b*.3,0,1.0)],.0038,STEM,s.e,rad=[1.1,1,.95,.9]);s.b=b;s.f=empty('fl',(0,0,0),s.e);s.f.rotation_euler=(r.uniform(-.10,.10),r.uniform(-.10,.10),r.uniform(0,6));s.P=[];c_=lin(TC[c]);j=r.uniform(.86,1.08)
        for k in range(6):
            h=empty('h',(0,0,0),s.f);h.rotation_euler=(0,0,k*pi/3);q=empty('q',(0,0,.002),h);o=link(bpy.data.objects.new('p',PM1 if k%2 else PM2),q);o.color=tuple(min(1,z*j*(1 if k%2 else .90)) for z in c_[:3])+(1,);o.location=(0,0,0);s.P.append((q,k%2,r.uniform(-.05,.05)))
        s.gr=c_;s.L=[]
        for k in range(3):
            h=empty('lh',(0,0,.0),s.e);h.rotation_euler=(0,0,seed*1.3+k*2.2+r.uniform(-.3,.3));o=link(bpy.data.objects.new('l',LM[(k+seed)%3]),h);v=r.uniform(.85,1.12);o.color=(v,v*1.02,v,1);s.L.append((h,o,r.uniform(.85,1.1)))
    def set(s,g,t=0):   # g 0 bulb asleep .. .45 leaves and bud .. 1 in full bloom
        q=min(1,max(0,(g-s.t0)/(1-.32)));on=q>.004;tree(s.e,on)
        if not on:return
        l=sm(q/.55);h=sm((q-.16)/.56);b=sm((q-.70)/.30);s.e.rotation_euler=(s.lean[1]*h+.012*math.sin(t*1.6+s.seed),s.lean[0]*h+.014*math.sin(t*1.9+s.seed*2),0)
        hh=.03+(s.H-.03)*h;s.st.scale=(1,1,hh);s.f.location=(s.b*.3,0,hh-.002);k=.20+.80*sm((q-.28)/.50);kk=k*1.18;s.f.scale=(kk*(.62+.38*sm((q-.5)/.4)),kk*(.62+.38*sm((q-.5)/.4)),kk);show_=q>.20;tree(s.f,show_)
        for e,o_,j in s.P:e.rotation_euler=(0,b*(.26 if o_ else .20)*(1+3*j)+.02*math.sin(t*2+s.seed)*b,0)
        for i,(e,o,z) in enumerate(s.L):w_=sm((q-.05*i)/.62);e.scale=(.35+.65*w_,.35+.65*w_,(.04+.96*w_)*z*(s.H/.36))
TU=[];random.seed(23);cs=['red','yel','pink','wht','org','pur'];k=0
for j,y in enumerate((.385,.300,.210,.120,.050)):
    n=(5,4,5,4,5)[j]
    for i in range(n):x=(i-(n-1)/2)*(.094 if n==5 else .100)+random.uniform(-.010,.010);TU.append(Tulip(DO,x,y+random.uniform(-.012,.012),(.40,.375,.34,.30,.255)[j]+random.uniform(-.022,.022),cs[(k*5+j*2)%6],k,random.uniform(.0,.30)));k+=1
def bloom(g,t=0):[q.set(g,t) for q in TU]
# bulbs waiting on top of the soil, one after another they sink in
BS=[]
for i,(x,y) in enumerate(((-.16,.10),(-.05,.075),(.07,.10),(.17,.085),(-.11,.20),(.01,.185),(.12,.205),(-.17,.30),(-.04,.30),(.07,.31),(.18,.30))):BS.append((bulb(DO,(x,y,soilz(x,y)-.012),(random.uniform(-.15,.15),random.uniform(-.15,.15),i),.95,.020+.004*(i%3)),x,y))
# Gran's label on a stick, wellies, trowel, watering can, bench phone
LAB=empty('lab',(.0,-.012,.0),DO);box('st',(.012,.003,.20),(0,.012,.17),pale,LAB,.001);LB2=empty('lb',(0,-.006,.215),LAB);LB2.rotation_euler=(-.10,-.05,0);box('b',(.176,.003,.102),(0,.0035,0),mat('labw','#fffaf0',.6),LB2,.004);quad('q',.170,.0952,img('lovely','lovely.png',.6),LB2).location=(0,.0015,-.0476)
def welly(x,y,rz,c='#e8b400',c2='#6b4a1a'):
    e=empty('we',(x,y,0),Co);e.rotation_euler=(0,0,rz);m=mat('we'+c,c,.20,coat=.7);so=mat('ws','#f3e6c8',.6);T=[(.0,.046,.110,-.052),(.03,.047,.112,-.052),(.065,.045,.095,-.035),(.095,.045,.066,-.008),(.13,.047,.053,.004),(.20,.052,.056,.004),(.27,.057,.060,.004),(.30,.058,.061,.004)]
    grid('b',lambda u,v:(lambda q:(q[1]*math.cos(2*pi*u),q[3]+q[2]*math.sin(2*pi*u)*(1 if math.sin(2*pi*u)<0 else .75),.014+q[0]))(T[int(round(v*7))] if 0 else tuple(np.array(T[min(6,int(v*7))])*(1-(v*7-min(6,int(v*7))))+np.array(T[min(6,int(v*7))+1])*(v*7-min(6,int(v*7))))),44,28,m,e)
    lathe('in',[(0,.29),(.054,.29)],dark,(0,.004,.0),e,40);tube('rm',[(.058*math.cos(a),.004+(.061 if math.sin(a)<0 else .046)*math.sin(a),.314) for a in [k*2*pi/24 for k in range(24)]],.0045,m,e,cyc=True)
    grid('so',lambda u,v:(.050*math.cos(2*pi*u),-.052+(.118 if math.sin(2*pi*u)<0 else .090)*math.sin(2*pi*u),.018*v),44,2,so,e);mesh('sb',[(.049*math.cos(a),-.052+(.117 if math.sin(a)<0 else .089)*math.sin(a),.018) for a in [k*2*pi/40 for k in range(40)]],[tuple(range(40))],so,e,False)
    return e
WL=empty('wl',(0,0,0),Co);W1,W2=welly(-.090,-.33,-.95),welly(.035,-.40,-.72);[setattr(o,'parent',WL) for o in(W1,W2)]
def trowel(parent,loc,rot):
    e=empty('tr',loc,parent);e.rotation_euler=rot;grid('b',lambda u,v:((u-.5)*.070*(1-v**2.5)*(.8+.4*v if v<.5 else 1),.012*((2*u-1)**2),-.02-.135*v),14,16,mat('trs','#c9ced4',.28,metal=1,bump=.05,scale=60),e);tube('n',[(0,.0,-.02),(0,-.012,.01),(0,0,.04)],.005,chrome,e);lathe('h',spl([(.008,.035),(.013,.05),(.015,.08),(.012,.12),(.014,.15),(0,.158)]),mat('trh','#e0341c',.35,coat=.5),(0,0,0),e,28);return e
TRW=trowel(Co,(.205,-.47,.012),(1.45,.25,.65));TRS=trowel(DO,(.195,.33,.21),(.18,.22,.4))
PC,SCR=phone(['lock0','lock'],Co);BGC=empty('bgc',(.165,-.25,0),Co);bg_=bag(BGC,(0,0,.137),0);bg_.rotation_euler=(pi/2-.10,0,.05);paperq('note.png',.120,.0827,bg_,(0,-.03,.088),(0,0,.04),.003)
# Gran's end of the garden: little round table, tea, glasses, her phone
TB=empty('tbl',(.50,-1.02,0),Co);lathe('t',spl([(0,.520),(.20,.520),(.212,.527),(.212,.533),(.20,.538),(0,.538)],2),mat('tbw','#ffffff',.3,coat=.5),(0,0,0),TB,64);lathe('l',[(.018,0),(.018,.52)],chrome,(0,0,0),TB,20)
PG,SCG=phone(['glock0','glock'],TB)
cm=mat('cup','#ffd45e',.2,coat=.8);CUP=empty('cup',(.105,.085,.538),TB);lathe('c',spl([(.0,.004),(.026,.004),(.030,.010),(.039,.040),(.042,.078),(.0395,.078),(.036,.040),(.0,.012)]),cm,(0,0,0),CUP,48);lathe('te',[(0,.068),(.0402,.068)],mat('tea','#a8501a',.08,coat=1),(0,0,0),CUP,40);tube('hd',[(.038,0,.062),(.062,0,.060),(.066,0,.036),(.050,0,.022),(.034,0,.022)],.0055,cm,CUP)
GLS=empty('gls',(-.115,.055,.5385),TB);GLS.rotation_euler=(0,0,.5);gm=mat('gfr','#c2183e',.2,coat=.8)
for s in(-1,1):tube('r',[(s*.030+.024*math.cos(a),0+.0,.020+.019*math.sin(a)) for a in [k*2*pi/18 for k in range(18)]],.0019,gm,GLS,cyc=True);tube('a',[(s*.054,0,.022),(s*.056,.05,.020),(s*.050,.095,.004)],.0016,gm,GLS)
tube('br',[(-.007,0,.024),(0,0,.029),(.007,0,.024)],.0017,gm,GLS)
def ginger(x,y,z=.538):
    e=empty('bi',(x,y,z),TB);lathe('p',spl([(0,.004),(.052,.004),(.062,.010),(.064,.013),(.052,.009),(0,.008)],3),white,(0,0,0),e,48)
    for k in range(3):o=lathe('b',spl([(0,.0),(.022,.0),(.024,.004),(.020,.008),(0,.009)],3),mat('bisc','#d99a4e',.8,bump=.4,scale=90),(.018*math.cos(k*2.1),.018*math.sin(k*2.1),.010+.007*k),e,30)
ginger(-.115,-.045)
SC=sun('sc');GCo,LC=gobo(Co,(-1.5,-1.5,2.3),1.15);C1=area('c1',(38.7,-2.0,1.8),(40,-.4,.5),20,1.2,'#fff1d8');C2=area('c2',(41.5,-2.2,1.5),(40,-.4,.5),14,1.4,'#e4efff')
def garden(m,t=0,az=0):   # m 0 winter morning .. 1 April
    q=lambda a,b:a+(b-a)*m;SC.data.energy=q(5.6,7.6);SC.data.color=[x+(y-x)*m for x,y in zip(lin('#ffe9cf')[:3],lin('#ffe9bf')[:3])];aim(SC,(.62+az,.66,-(.46+.16*m)));GCo.location=V((.10,-.30,.62))-V((.62+az,.66,-(.46+.16*m)))*1.6;LC.rotation_euler=(0,.03*math.sin(t*1.3),0);C1.data.energy=q(15,20);C2.data.energy=q(16,13);world('#fff3dc' if m>.5 else '#e4edff',.42)
def props(k):   # 'boots' | 'soil' | 'grow' | 'gran' | 'end'
    tree(WL,k=='boots');tree(TRW,k=='boots');tree(BGC,k=='boots');tree(PC,k=='boots');tree(CR,k!='boots');tree(DO,k!='boots')
    if k!='boots':tree(TRS,k=='soil');tree(LAB,k in('end',));bulbs_=k=='soil';[tree(e.parent,bulbs_) for e,_,_ in BS]
    tree(TB,k=='gran')
