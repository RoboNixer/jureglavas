# ================================================================== RAIN IN PEARL'S LIVING ROOM (metres, floor z=0, the armchair at 0,0 looks to +y, wall y=1.7, ceiling 2.50) | B under my bath (x=20) | P phone on a towel (x=60)
#HELP
#FURMAT
#FUR
#LIGHT
def ptl(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1,P2=ptl('p1'),ptl('p2')
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
def off():
    for p in(P1,P2):point(p)
    for f in(FL,F2,F3):fill(f,(0,0,1),(0,0,0),0,1,'#ffffff')
    day(0,'#ffffff',(0,0,0),230,40)
def wmat(name,tint,fr=1.7,bump=0):   # see-through water: tint + reflections, no noise
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(x) for x in list(nt.nodes)];N=nt.nodes.new;t=N('ShaderNodeBsdfTransparent');t.inputs[0].default_value=lin(tint);g_=N('ShaderNodeBsdfGlossy');g_.inputs['Roughness'].default_value=.03;f=N('ShaderNodeFresnel');f.inputs[0].default_value=1.33;mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=fr;mx=N('ShaderNodeMixShader');o=N('ShaderNodeOutputMaterial')
    nt.links.new(f.outputs[0],mu.inputs[0]);nt.links.new(mu.outputs[0],mx.inputs[0]);nt.links.new(t.outputs[0],mx.inputs[1]);nt.links.new(g_.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0]);return m
def alpham(name,png,rough=.8):
    m=imgmat(name,I(png),0,rough);N,L=nodes(m);L.new(next(n for n in N if n.type=='TEX_IMAGE').outputs['Alpha'],B_(m,'Alpha'));return m
# ---- many drops at once: one mesh, moved with numpy
_u=[(math.sin(pi*i/5)*math.cos(2*pi*j/8),math.sin(pi*i/5)*math.sin(2*pi*j/8),math.cos(pi*i/5)) for i in range(6) for j in range(8)];_uf=[(i*8+j,(i+1)*8+j,(i+1)*8+(j+1)%8,i*8+(j+1)%8) for i in range(5) for j in range(8)];_U=np.array(_u,'f4')
class Drops:
    def __init__(s,n,m,parent=None):
        s.n=n;s.o=mesh('drops',[p for k in range(n) for p in _u],[tuple(q+48*k for q in f) for k in range(n) for f in _uf],m,parent)
    def set(s,P):   # P = list of (x,y,z,r,stretch)
        P=P[:s.n];A=np.full((s.n,5),(0,0,-60,.0001,1),'f4')
        if len(P):A[:len(P)]=np.array(P,'f4')
        X=_U[None]*A[:,3][:,None,None];X=np.repeat(X,1,0).copy();X[:,:,2]*=A[:,4][:,None];X+=A[:,None,:3];s.o.data.vertices.foreach_set('co',X.reshape(-1));s.o.data.update();s.o.hide_render=len(P)==0
DRM=mat('drop','#d9f1ff',.05,emit=.20,coat=1);B_(DRM,'Alpha').default_value=.80
def splash(P,at,a,n=11,v=.95,r=.0055,seed=0,sp=.55):   # little crown, a = seconds since it hit
    if a<0 or a>.42:return
    R=np.random.default_rng(seed)
    for k in range(n):
        q=2*pi*k/n+R.uniform(-.25,.25);w=sp*R.uniform(.55,1.1);h=v*R.uniform(.6,1.1);z=h*a-4.9*a*a
        if z>-.03:P.append((at[0]+math.cos(q)*w*a,at[1]+math.sin(q)*w*a,at[2]+z,r*R.uniform(.6,1.1)*(1-a*1.2),1.1))
def drip(P,top,bot,t,t0,r=.012):   # grows at top, falls, hits bot at t0. returns seconds since the hit
    T=math.sqrt(2*(top[2]-bot[2])/9.8);a=t-(t0-T)
    if -.45<a<=0:k=sm((a+.45)/.45);P.append((top[0],top[1],top[2]-r*k*1.1,r*max(.05,k),1.25))
    elif 0<a<T:z=top[2]-4.9*a*a;P.append((top[0]+(bot[0]-top[0])*a/T,top[1]+(bot[1]-top[1])*a/T,z,r,1.2+.9*a/T))
    return t-t0
# ================================================================== A the living room
CA=setcol('A');A_=empty('A')
wallm=img('wallp','wall.png',.85);cream=mat('cream','#fff4e2',.45,coat=.3);carp=mat('carp','#f1d3ae',.98,sheen=.6,bump=.55,scale=160)
grid('w',lambda u,v:(-3+6*u,1.7,2.5*v),2,2,wallm,A_,lambda u,v:(6*u/.56,2.5*v/.56));box('sk',(6,.03,.16),(0,1.685,.08),cream,A_,.006);box('cv',(6,.07,.07),(0,1.665,2.465),cream,A_,.02)
quad('fl',6,8,carp,A_,True).location=(0,-1.6,0);CE=quad('ce',6,8,mat('ceil','#fff6ea',.95),A_,True);CE.location=(0,-1.6,2.50);CE.rotation_euler=(pi,0,0)
for x in(-1.5,1.5):pass
STN=quad('stn',1.15,.98,alpham('stain','stain.png'),A_,True);STN.location=(.10,-.06,2.497);STN.rotation_euler=(pi,0,0)
# armchair, seen from behind: violet velvet
CH=empty('CH',(0,0,0),A_);vel=mat('vel','#6a34a8',.85,sheen=.9,bump=.12,scale=90);wd=wood_('leg','#8a4a20',1.6,.35,.5)
cush('bk',.74,.20,.80,(0,-.24,.72),(.10,0,0),.05,vel,CH,.012);cush('st',.60,.62,.22,(0,.06,.40),(0,0,0),.05,vel,CH);cush('bs',.76,.70,.18,(0,.03,.25),(0,0,0),.05,vel,CH,.004)
for a in(-1,1):cush('ar',.16,.66,.40,(a*.36,.05,.42),(0,0,0),.05,vel,CH,.006);cush('wg',.12,.28,.42,(a*.345,-.12,.88),(.08,0,a*.12),.05,vel,CH,.006);[lathe('lg',[(0,0),(.020,0),(.030,.20),(0,.20)],wd,(a*.31,y,0),CH,16) for y in(-.24,.32)]
[ball('bt',.012,(x,-.352+.02*(z>.8),z),vel,CH,16) for x,z in((-.17,.88),(0,.88),(.17,.88),(-.085,.70),(.085,.70))]
# heads from behind
skin=mat('skin','#f2b893',.5,sss=.25);prl=mat('pearl','#fff7ea',.18,coat=1,sss=.2)
def head(parent,at,c1,c2,style,seed=1):
    p=empty('hp',at,parent);p.scale=(1.16,1.12,1.08);e=empty('hd',(0,0,0),p);ball('sc',(.074,.092,.100),(0,0,0),skin,e);ball('nk',(.044,.046,.11),(0,-.005,-.115),skin,p)
    for a in(-1,1):o=ball('er',(.013,.022,.034),(a*.089,.004,-.018),skin,e,20);o.rotation_euler=(0,0,a*.35);style=='bun' and ball('pe',.0135,(a*.094,-.006,-.058),prl,e,20)
    m=furmat('hr'+c1,c1,c2,.5);bc=np.array((0,-.045,.118) if style=='bun' else (0,-.105,.030));E=[((0,-.006,.012),(.078,.096,.102))]
    fur('hair',E,7500,.055,lambda q:(bc-q)/np.linalg.norm(bc-q),m,e,seed,.03,.0010,.35,None,.00065,.0,lambda P:(P[:,1]<.045+.6*(P[:,2]))&(P[:,2]>-.070-.25*(P[:,1]+.05)))
    if style=='bun':
        fur('bun',[(tuple(bc+np.array((0,-.004,.010))),(.043,.043,.032))],5200,.050,lambda q:(-(q-bc)[1],(q-bc)[0],.25),m,e,seed+1,.06,.0012,.35,None,.00065,.0);tube('bb',[(bc[0]+.040*math.cos(k*pi/8),bc[1]+.040*math.sin(k*pi/8),bc[2]-.016) for k in range(16)],.0055,mat('scr_','#ff4e7a',.5),e,cyc=True)
    else:fur('tail',[((0,-.128,-.035),(.030,.030,.085))],5200,.095,(0,-.10,-1),m,e,seed+2,.10,.004,.6,None,.00065,.5);tube('bb',[(.020*math.cos(k*pi/8),-.112+.018*math.sin(k*pi/8),.034) for k in range(16)],.007,mat('scb','#ffd21f',.5),e,cyc=True)
    return p,e
PRL,PRH=head(CH,(0,-.06,1.262),'#d8d6de','#ffffff','bun')
cush('sh',.42,.17,.27,(0,-.05,1.045),(0,0,0),.05,mat('card','#ff8fb8',.9,sheen=.6,bump=.5,scale=300),CH,.004)
# her right arm on the armrest, with a cup of tea
ARM=empty('ARM',(.40,.02,.66),CH);cdm=mat('card','#ff8fb8');tube('as',[(-.16,-.05,.36),(-.02,-.06,.24),(.055,-.02,.05),(.055,.03,.14),(.050,.045,.27)],.047,cdm,ARM,[1.05,1.05,1.0,.85,.72],res=10);ball('hn',(.030,.026,.040),(.050,.050,.325),skin,ARM,24)
[tube('fi',[(.050+dx,.030,.345),(.075+dx*.6,.050,.352+.010*k),(.082,.075,.350+.012*k)],.0085,skin,ARM) for k,dx in enumerate((-.004,0,.004))]
_c=mat('china','#fffaf2',.12,coat=1);lathe('ct',spl([(0,0),(.022,0),(.030,.012),(.043,.045),(.046,.068),(.043,.068),(.034,.030),(0,.012)],4),_c,(.100,.095,.325),ARM,40);tube('cth',[(.086,.070,.375),(.074,.058,.368),(.076,.062,.345),(.092,.078,.342)],.004,_c,ARM);tube('ctb',[(.100+.046*math.cos(k*pi/10),.095+.046*math.sin(k*pi/10),.375) for k in range(20)],.0032,mat('rose','#ff4e6a',.2,coat=1),ARM,cyc=True)
# me: a yellow stool next to her
ME=empty('ME',(.56,.02,0),A_);M_P,M_H=head(ME,(0,-.04,1.215),'#5a2c14','#b06a34','tail',7);cush('ms',.37,.17,.40,(0,-.03,.92),(0,0,0),.05,mat('jmp','#19a08c',.9,sheen=.5,bump=.6,scale=260),ME,.004);cush('mh',.34,.24,.26,(0,0,.62),(0,0,0),.05,mat('jean','#2d4f8e',.9,bump=.4,scale=400),ME,.004)
yl=mat('yel','#ffc400',.35,coat=.6);lathe('sto',[(0,.46),(.165,.46),(.17,.475),(.165,.495),(0,.50)],yl,(0,0,0),ME,40);[tube('sl',[(.10*math.cos(a),.10*math.sin(a),.46),(.17*math.cos(a),.17*math.sin(a),.0)],.013,yl,ME) for a in(.8,2.4,3.9,5.5)]
# telly on a little table, with her weather forecast
TV=empty('TV',(.62,1.30,.19),A_);tvb=mat('tvb','#0fa3a3',.35,coat=.6);box('tb',(.66,.36,.48),(0,.02,.90),tvb,TV,.05);box('tf',(.56,.03,.40),(-.0,-.165,.90),mat('tvf','#fff0d2',.5),TV,.03);TVS=quad('ts',.50,.345,imgmat('tvp',I('tv.png'),2.1,.2),TV);TVS.location=(0,-.183,.727);TVS.data.materials[0].cycles.emission_sampling='NONE'
box('tt',(.82,.42,.035),(0,.02,.635),wd,TV,.01);[tube('tl',[(a*.32,b*.14+.02,.62),(a*.37,b*.17+.02,-.19)],.014,wd,TV) for a in(-1,1) for b in(-1,1)];[tube('ta',[(0,.05,1.13),(a*.17,.06,1.42)],.004,chrome,TV) for a in(-1,1)];[ball('tk',.009,(a*.17,.06,1.42),chrome,TV,14) for a in(-1,1)]
# lamp
LP=empty('LP',(-.98,1.25,0),A_);lathe('lb',spl([(0,0),(.14,0),(.13,.03),(.02,.05),(.013,.4),(.013,1.35)],3),brass,(0,0,0),LP,28);LSH=lathe('ls',[(.21,1.28),(.135,1.58)],mat('lsh','#ffcf7a',.8,emit=2.0),(0,0,0),LP,40);LSH.data.materials[0].cycles.emission_sampling='NONE'
# picture on the wall: her and the sea? no: a barometer that always says FAIR
# ---- teacup, first January
CUP=empty('CUP',(.10,-.62,0),A_);chn=mat('china','#fffaf2',.12,coat=1);rose=mat('rose','#ff4e6a',.2,coat=1)
lathe('sa',spl([(0,.006),(.035,.006),(.040,.012),(.074,.020),(.078,.024),(.072,.022),(.036,.016),(0,.014)],3),chn,(0,0,0),CUP,56);lathe('cu',spl([(0,.016),(.022,.016),(.024,.024),(.040,.045),(.049,.080),(.0465,.080),(.037,.047),(.021,.028),(0,.027)],4),chn,(0,0,0),CUP,56)
tube('cr',[(.0488*math.cos(k*pi/12),.0488*math.sin(k*pi/12),.080) for k in range(24)],.0016,brass,CUP,cyc=True);tube('ch',[(.044,0,.066),(.070,0,.072),(.076,0,.050),(.060,0,.034),(.036,0,.040)],.0042,chn,CUP)
for k in range(9):a=k*2*pi/9;ball('do',(.0045,.0045,.0045),(.0445*math.cos(a),.0445*math.sin(a),.058),rose,CUP,12)
CUW=lathe('cw',[(0,0),(.044,0)],wmat('cwt','#cdefff',2.4),(0,0,.066),CUP,40)
def stand_card(name,png,w,h,parent,loc,rz=0,tilt=.16):   # a folded card that stands by itself
    e=empty(name,loc,parent);e.rotation_euler=(0,0,rz);m=img('m_'+name,png,.75)
    f=grid('cf',lambda u,v:((u-.5)*w,h*v*math.sin(tilt)+.0015*math.sin(3*u),h*v*math.cos(tilt)),8,6,m,e);b=quad('cb',w,h,mat('cardb','#f3e6cc',.8),e);b.rotation_euler=(tilt,0,0) if 0 else (-.0,0,0);b.location=(0,h*math.sin(tilt)*2+.004,0);b.rotation_euler=(tilt*1.0,0,0);return e
CJ=stand_card('cj','n_jan.png',.235,.179,A_,(0,-.60,0),.04)
# ---- umbrella, red and white, tied to the chair
UM=empty('UM',(.02,-.02,1.63),A_);UR=.66
def canopy(u,v):
    a=2*pi*u;k=abs(math.sin(4*a));r=UR*v*(1-.055*k*v);return(r*math.cos(a),r*math.sin(a),.30*(1-v**1.9)-.020*k*v*(1-.3*v)*1.4)
redm=mat('ured','#ef1f2f',.30,coat=.7);wtm=mat('uwht','#fffaf0',.35,coat=.6);CN=grid('cn',canopy,128,16,redm,UM);CN.data.materials.append(wtm);CN.data.polygons.foreach_set('material_index',[(i//16)%2 for j in range(16) for i in range(128)])
for k in range(8):a=k*pi/4;tube('ri',[(UR*v*math.cos(a),UR*v*math.sin(a),.30*(1-v**1.9)-.006) for v in(0,.25,.5,.75,1)],.0032,chrome,UM);ball('rt',.0075,(UR*math.cos(a),UR*math.sin(a),-.002),brass,UM,14);tube('rs',[(0,0,.06),(UR*.5*math.cos(a),UR*.5*math.sin(a),.21)],.002,chrome,UM)
tube('sf',[(0,0,.36),(0,0,-1.15)],.009,wd,UM);lathe('fe',[(0,.375),(.008,.36),(.011,.29),(0,.29)],brass,(0,0,0),UM,16)
TIP=[(.02+UR*math.cos(k*pi/4),-.02+UR*math.sin(k*pi/4),1.62) for k in range(8)]
# umbrella, folded away
UC=empty('UC',(.20,-.62,.02),A_);UC.rotation_euler=(-.22,-.10,.4)
grid('uc',lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.86-.70*v))(2*pi*u+.9*v,(.010+.038*v**.8-.018*max(0,v-.9)*10)*(1+.20*math.sin(8*(2*pi*u)))),96,20,redm,UC).data.materials.append(wtm);UC.children[0].data.polygons.foreach_set('material_index',[(i//12)%2 for j in range(20) for i in range(96)])
tube('us',[(0,0,.0),(0,0,.95)],.008,wd,UC);tube('uh',[(0,0,.95),(0,0,1.0),(.02,0,1.05),(.055,0,1.055),(.075,0,1.02),(.075,0,.99)],.011,wd,UC);tube('ub',[(.048*math.cos(k*pi/6),.048*math.sin(k*pi/6),.42) for k in range(12)],.005,mat('ubb','#1f3f9f',.5),UC,cyc=True)
# ---- plants
G1,G2,G3=mat('g1','#1d8a3a',.45,sss=.12,coat=.2),mat('g2','#49b23c',.45,sss=.15,coat=.2),mat('g3','#0f6e46',.35,sss=.08,coat=.4);ter=mat('terr','#d9693a',.85,bump=.2,scale=40);soil_=mat('soil_','#3a2518',1)
def pot(e,r,h,m=None):lathe('po',[(0,0),(r*.72,0),(r*.95,h*.82),(r*1.06,h*.82),(r*1.08,h),(r*.95,h),(r*.93,h*.9),(0,h*.9)],m or ter,(0,0,0),e,36);lathe('so',[(0,h*.91),(r*.94,h*.91)],soil_,(0,0,0),e,30)
def fern(x,y,s,seed,parent,n=22,m=None,p=True,z=0):
    e=empty('fern',(x,y,z),parent);R=np.random.default_rng(seed);h=.17*s if p else 0;p and pot(e,.115*s,h);v=[];f=[]
    for i in range(n):
        a=2*pi*i/n*1.0+R.uniform(-.2,.2)+(i%3)*.7;L=s*R.uniform(.38,.62);up=R.uniform(.9,1.45) if i%3 else R.uniform(1.3,1.5);K=26;c=np.array((0,0,h*.9));d=np.array((math.cos(a)*math.cos(up),math.sin(a)*math.cos(up),math.sin(up)));side=np.array((-math.sin(a),math.cos(a),0));pts=[]
        for k in range(K+1):pts.append((c.copy(),d.copy()));c=c+d*L/K*1.25;d=d+np.array((math.cos(a),math.sin(a),0))*.045+np.array((0,0,-1))*(.055+.075*k/K);d/=np.linalg.norm(d)
        for k in range(2,K+1):
            q,dd=pts[k];w=.105*s*math.sin(pi*min(1,(k/K)**.75*.96+.03));nrm=np.cross(dd,side)
            for sg in(-1,1):
                o_=side*sg;tip=q+o_*w+dd*w*.35-nrm*w*.0+np.array((0,0,-.25*w));mid=q+o_*w*.45+dd*.013*s;m2=q+o_*w*.45-dd*.004*s;b=len(v);v+=[tuple(q),tuple(m2),tuple(tip),tuple(mid)];f.append((b,b+1,b+2,b+3))
        b=len(v)
        for q,dd in pts:v+=[tuple(q-side*.0022*s),tuple(q+side*.0022*s)]
        f+=[(b+2*k,b+2*k+1,b+2*k+3,b+2*k+2) for k in range(K)]
    mesh('fr',v,f,m or (G1,G2,G3)[seed%3],e,False);return e
def monstera(x,y,s,seed,parent,n=8,z=0,aim=None):
    e=empty('mon',(x,y,z),parent);R=np.random.default_rng(seed);h=.20*s;pot(e,.14*s,h,mat('potb','#2f6fe0',.3,coat=.7) if seed%2 else ter);v=[];f=[]
    for i in range(n):
        a=2*pi*i/n+R.uniform(-.3,.3);H_=s*R.uniform(.45,1.05);o_=s*R.uniform(.18,.42);b0=V((math.cos(a)*o_,math.sin(a)*o_,h+H_));tube('sk',[(0,0,h*.9),(math.cos(a)*o_*.25,math.sin(a)*o_*.25,h+H_*.6),tuple(b0)],.0075*s,G2,e);S_=s*R.uniform(.17,.25);d=V((math.cos(a),math.sin(a),-.55)).normalized();side=V((-math.sin(a),math.cos(a),0));up=d.cross(side)*-1;up=up if up.z>0 else -up
        P=lambda t_,w:b0+d*S_*(t_*1.55-.35)+side*S_*w+up*S_*(-.22*w*w-.10*t_*t_)
        out=lambda t_:max(.02,.98*math.sin(pi*min(1,max(0,(t_*.86+.10))))**.62)
        for sg in(-1,1):
            for k in range(6):
                t0=k/6;t1=t0+1/6;W_=out((t0+t1)/2);b=len(v);T=6
                for j in range(T+1):
                    q=j/T;w=W_*q;sw=.20*q*q;th=(1 if q<.42 else 1-.42*sm((q-.42)/.25))*(1-.75*max(0,q-.75)/.25);c=(t0+t1)/2+sw;hw=(t1-t0)/2*th;v+=[tuple(P(c-hw,sg*w)),tuple(P(c+hw,sg*w))]
                f+=[(b+2*j,b+2*j+1,b+2*j+3,b+2*j+2) for j in range(T)]
    o=mesh('ml',v,f,G3 if seed%2 else G1,e,True);return e
FN=[fern(-.60,-.42,.95,1,A_),fern(.66,-.30,.80,2,A_),fern(-.74,.55,1.15,3,A_),fern(.30,-1.02,.62,4,A_)]
JG=empty('JG',(0,0,0),A_)
for q in((-.98,.10,1.35,5),(1.02,.55,1.25,6),(-.52,1.28,1.45,7)):monstera(*q,JG)
for q in((.96,-.10,1.0,8),(-1.05,-.55,1.05,10),(.98,1.15,1.3,12)):fern(*q,JG)
for x,y,L,sd in((-.70,.75,1.0,1),(.80,.85,.85,2),(-.30,1.45,.65,3)):   # hanging pots
    lathe('hp',spl([(0,0),(.07,.005),(.11,.07),(.115,.13),(.10,.13),(0,.12)],3),mat('hpt','#fff0d8',.4,coat=.5),(x,y,2.02),JG,30);[tube('hr',[(x+.105*math.cos(a),y+.105*math.sin(a),2.14),(x,y,2.5)],.003,wtm,JG) for a in(.5,2.6,4.7)]
    leaves('hl%d'%sd,[((x+.10*math.cos(a),y+.10*math.sin(a),2.12-L*k/9*(.6+.4*math.sin(a*3))),(.05,.05,.07)) for a in(0,1.05,2.1,3.1,4.2,5.2) for k in range(9)],1500,.036,['#2f9a3c','#59c046','#1a7a3a'],JG,sd,.1)
# ---- paddling pool
PO=empty('PO',(.0,-.02,0),A_);PR=.98;WZ=.165
def ring(z,r,m):
    v=[];f=[];N=192;M=16
    for i in range(N):
        a=2*pi*i/N;rr=r*(1-.05*abs(math.sin(a*14))**8);v+=[((PR+rr*math.cos(2*pi*j/M))*math.cos(a),(PR+rr*math.cos(2*pi*j/M))*math.sin(a),z+rr*math.sin(2*pi*j/M)) for j in range(M)]
    f=[(i*M+j,((i+1)%N)*M+j,((i+1)%N)*M+(j+1)%M,i*M+(j+1)%M) for i in range(N) for j in range(M)];return mesh('rg',v,f,m,PO)
ring(.062,.066,mat('pb','#1f7cf0',.18,coat=1,sss=.05));ring(.168,.060,mat('pw','#fff4d8',.18,coat=1));lathe('pf',[(0,.012),(1.0,.012)],mat('pfl','#35b4f4',.5,bump=.25,scale=30),(0,0,0),PO,96)
_RN,_RA=44,120;_wr=np.linspace(0,PR-.02,_RN+1);_wa=np.arange(_RA)*2*pi/_RA;_WX=(_wr[:,None]*np.cos(_wa)).reshape(-1);_WY=(_wr[:,None]*np.sin(_wa)).reshape(-1)
WAT=mesh('wat',[(x,y,WZ) for x,y in zip(_WX,_WY)],[(i*_RA+j,(i+1)*_RA+j,(i+1)*_RA+(j+1)%_RA,i*_RA+(j+1)%_RA) for i in range(_RN) for j in range(_RA)],wmat('wtp','#9fe6ff',1.9),PO)
def water(t,src,k=1.0):   # src = [(x,y,time of the hit)]: rings that run outwards
    z=np.zeros(len(_WX))
    for x,y,t0 in src:
        a=t-t0
        if 0<a<2.2:d=np.hypot(_WX-x,_WY-y);z+=.0065*np.exp(-a*1.5)*np.sin(52*(d-.52*a))*np.exp(-((d-.52*a)/.10)**2)
    z+=.0011*np.sin(9*_WX+2.1*t)*np.cos(11*_WY-1.7*t);WAT.data.vertices.foreach_set('co',np.stack([_WX,_WY,WZ+k*z],1).astype('f4').reshape(-1));WAT.data.update()
def lily(x,y,r,rz,parent,flower=None):
    e=empty('pad',(x,y,WZ+.004),parent);e.rotation_euler=(0,0,rz);N=48;v=[(0,0,0)]+[(r*q*math.cos(a),r*q*math.sin(a),.010*q**6+.002*math.sin(a*9)*q) for q in(.35,.7,.92,1.0) for a in np.linspace(.16,2*pi-.16,N)];f=[(0,1+j,2+j) for j in range(N-1)]+[(1+i*N+j,1+(i+1)*N+j,1+(i+1)*N+j+1,1+i*N+j+1) for i in range(3) for j in range(N-1)];mesh('pd',v,f,mat('pad','#3fae3a',.35,coat=.5,bump=.15,scale=60,c2='#2c8f3a'),e)
    if flower:
        for l_,(n,el,L) in enumerate(((10,.35,.075),(9,.75,.068),(7,1.15,.055))):
            for k in range(n):
                a=2*pi*k/n+l_*.3;o=grid('pt',lambda u,v:((u-.5)*.034*math.sin(pi*min(1,v*.93+.05))**.8,L*v,.010*(2*u-1)**2+.020*v*v),6,8,mat('pt'+flower,flower,.4,sss=.25),e);o.location=(r*.25,.0,.012);o.rotation_euler=Euler((el,0,a))
        ball('ce',(.012,.012,.012),(r*.25,0,.030),mat('cen','#ffd21f',.6),e,16)
    return e
PD=[lily(-.42,-.72,.150,.6,PO),lily(.46,-.76,.115,2.2,PO,'#ff8fc0'),lily(.08,-.86,.085,4.0,PO),lily(-.76,-.28,.12,1.0,PO,'#fff1f6'),lily(.72,.25,.13,3,PO),lily(-.24,.62,.13,5,PO,'#ff8fc0'),lily(.30,.70,.10,2,PO)]
# yellow wellies with legs in them, side by side in the water, toes to +y
LEG=empty('LEG',(0,0,0),A_)
def legs_(x,y,c,cl,parent,rz=pi):
    for a in(-1,1):w_=welly(parent,c,1.06);w_.location=(x+a*.095,y,.0);w_.rotation_euler=(0,0,rz+a*.10);tube('lg',[(0,.150,.26),(0,.150,.38),(0,.165,.47),(0,.30,.52),(0,.50,.53)],.049,cl,w_)
legs_(0,.62,'#ffc400',mat('trs','#ff8fb8',.95,sheen=.5,bump=.5,scale=300),LEG)
# ================================================================== the frog
FGM=bpy.data.materials.new('frog');FGM.use_nodes=True;_n=FGM.node_tree;_b=next(q for q in _n.nodes if q.type=='BSDF_PRINCIPLED');_at=_n.nodes.new('ShaderNodeVertexColor');_at.layer_name='C';_n.links.new(_at.outputs[0],_b.inputs['Base Color']);_b.inputs['Roughness'].default_value=.28;_b.inputs['Coat Weight'].default_value=.7;_b.inputs['Subsurface Weight'].default_value=.12;_b.inputs['Subsurface Radius'].default_value=(.01,.02,.005);_b.inputs['Subsurface Scale'].default_value=.3
class Frog:   # sits on z=0, looks to -y; k = size (1 = 13 cm)
    def __init__(s,parent,name,c=('#3fbf2e','#1f8a2a','#f4f3c4')):
        s.e=empty('fg',(0,0,0),parent);s.c=[np.array(lin(q)[:3]) for q in c];s.o=mesh('fgm',[(0,0,0),(.01,0,0),(0,.01,0)],[(0,1,2)],FGM,s.e);s.name=name;s.hd=empty('fh',(0,.030,.030),s.e);gold=mat('fgold','#ffb400',.15,metal=.3,coat=1);bk=mat('fblk','#050505',.05,coat=1);s.E=[]
        for a in(-1,1):
            q=empty('fe',(a*.0300,-.056,.0555),s.hd);ball('ey',.0150,(0,0,0),gold,q,32);ball('pu',(.0092,.0040,.0052),(a*.0040,-.0128,.0008),bk,q,24);ball('gl',.0021,(a*.0020,-.0166,.0048),mat('fgl','#ffffff',.2,emit=3),q,10);L=ball('ld',.0162,(0,0,0),FGL,q,32);s.E.append((q,L))
        s.mo=tube('mo',[(x,0,0) for x in np.linspace(-.034,.034,15)],.0012,mat('fmo','#0f3f17',.6),s.e);s.no=[ball('no',.0015,(0,0,0),bk,s.e,8) for a in(-1,1)]
    def pose(s,at,rz=0,k=1.0,pitch=0,throat=0,blink=0,yaw=0,sq=1.0):
        s.e.location=at;s.e.rotation_euler=(0,0,rz);s.e.scale=(k,k,k*sq);Rm=Euler((-pitch,0,yaw)).to_matrix();s.hd.rotation_euler=(-pitch,0,yaw);h0=V((0,.030,.030));mb=bpy.data.metaballs.new('mb');mb.resolution=mb.render_resolution=.0042;mb.threshold=.35;ob=bpy.data.objects.new('mb_'+s.name,mb);S.collection.objects.link(ob)
        def add(p,r,sc=None,turn=True):
            q=mb.elements.new(type='ELLIPSOID' if sc else 'BALL');p=V(p);p=h0+Rm@(p-h0) if turn else p;q.co=p;q.radius=r*1.55
            if sc:q.size_x,q.size_y,q.size_z=sc;q.rotation=Rm.to_quaternion() if turn else Quaternion()
        add((0,.022,.034),.034);add((0,-.004,.050),.033);add((0,-.024,.061),.029);add((0,-.046,.0600),.0305,(1.30,1.12,.74));add((0,-.062,.0585),.020,(1.25,1.0,.62))
        add((0,-.040,.044-.002*throat),.020+.0065*throat)
        for a in(-1,1):
            add((a*.0275,-.020,.0800),.0130);add((a*.036,.020,.024),.022,None,False);add((a*.045,.002,.020),.018,None,False);add((a*.047,-.014,.015),.0135,None,False);add((a*.046,.014,.008),.010,None,False)
            for f_ in range(4):add((a*(.046+.004*f_),-.012-.006*f_,.0055),.0068,None,False)
            sh=h0+Rm@(V((a*.026,-.030,.044))-h0);el=V((a*.042,-.036,.028));ha=V((a*.034,-.056,.005))
            for q in range(5):add(sh.lerp(el,q/4),.0098,None,False);add(el.lerp(ha,q/4),.0078,None,False)
            for w in(-.8,-.1,.6):
                for q in(1,2,3):add(ha+V((a*math.sin(w)*.0062*q,-math.cos(w)*.0062*q,-.001)),.0044+.0012*(q==3),None,False)
        dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(ob.evaluated_get(dg));bpy.data.objects.remove(ob);bpy.data.metaballs.remove(mb)
        n=len(me.vertices);X=np.zeros(n*3,'f4');N=np.zeros(n*3,'f4');me.vertices.foreach_get('co',X);me.vertices.foreach_get('normal',N);X=X.reshape(-1,3);N=N.reshape(-1,3);Q=(X-np.array(h0))@np.array(Rm)+np.array(h0)
        w=1/(1+np.exp(-((Q[:,2]-.031-.10*np.clip(Q[:,1]+.02,-.1,.1))/.0045+N[:,2]*1.6+.4)));sp=np.zeros(n)
        for x,y,z,r in((.012,.004,.075,.0070),(-.016,.012,.068,.0082),(.022,.030,.050,.0075),(-.006,.032,.060,.0060),(-.028,-.004,.066,.0052),(.040,.010,.040,.0070),(-.042,.012,.040,.0065),(.002,-.030,.088,.0045)):sp=np.maximum(sp,1/(1+np.exp((np.linalg.norm(Q-np.array((x,y,z)),axis=1)-r)/.0009)))
        C=s.c[2]*(1-w)[:,None]+s.c[0]*w[:,None];C=C*(1-.75*(sp*w)[:,None])+s.c[1]*(.75*(sp*w))[:,None];ca=me.color_attributes.new('C','FLOAT_COLOR','POINT');ca.data.foreach_set('color',np.concatenate([C,np.ones((n,1))],1).astype('f4').reshape(-1));me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(FGM);old=s.o.data;s.o.data=me;bpy.data.meshes.remove(old)
        from mathutils.bvhtree import BVHTree
        me.calc_loop_triangles();bv=BVHTree.FromPolygons([v.co.copy() for v in me.vertices],[tuple(q.vertices) for q in me.polygons]);W_=lambda p:h0+Rm@(V(p)-h0);c0=(0,-.036,.054)
        def hit(th,dz):o=W_((math.sin(th)*.2,-.036-math.cos(th)*.2,.054+dz));dd=(W_((0,-.036,.054+dz))-o).normalized();h_=bv.ray_cast(o,dd);return h_[0]-dd*.0002 if h_[0] else W_(c0)
        setpts(s.mo,[hit(th,-.0015+.0075*(th/1.25)**2-.0022*math.cos(th*2.4)) for th in np.linspace(-1.35,1.35,15)])
        for o_,th in zip(s.no,(-.16,.16)):o_.location=hit(th,.0125)
        for a,(q,L) in zip((-1,1),s.E):q.rotation_euler=(.06,0,a*.55);L.location=(0,.0062*(1-blink)-.0040*blink,.0008)
FGL=mat('flid','#3fbf2e',.28,coat=.7)
F_1=Frog(A_,'f1');F_2=Frog(A_,'f2',('#ff9a2e','#d9561a','#fff1c4'));FGL2=mat('flid2','#ff9a2e',.28,coat=.7)
for q,L in F_2.E:L.data.materials[0]=FGL2
def clipcard(name,png,w=.30,h=.228,loc=(0,-.46,.36),rz=0):   # a card on a bamboo stick in the water, like the name of a plant
    e=empty(name,loc,A_);e.rotation_euler=(-.06,0,rz);m=img('m_'+name,png,.75);grid('cf',lambda u,v:((u-.5)*w,.005*math.sin(4*u+2*v),h*v),10,8,m,e);grid('cb',lambda u,v:((.5-u)*w,.003+.005*math.sin(4*(1-u)+2*v),h*v),10,8,mat('cardb','#f3e6cc',.8),e)
    tube('bs',[(0,.012,-.36),(0,.012,h*.97)],.005,mat('bamb','#d8b46a',.5,coat=.3),e);[box('pg',(.013,.007,.060),(0,yy,h*.98),mat('peg','#e7b877',.6),e,.002) for yy in(-.006,.018)];tube('ps',[(-.009,-.008,h*.97),(.009,-.008,h*.97)],.0035,chrome,e);return e
CO=clipcard('co','n_oct.png');CD_=clipcard('cd','n_dec.png');CY=clipcard('cy','n_ny.png')
BWL=grid('bwl',lambda u,v:(3-6*u,-2.6,2.5*v),2,2,wallm,A_,lambda u,v:(6*u/.56,2.5*v/.56))
# ---- watering can on a rope, tips by itself
CAN=empty('CAN',(.03,-.02,2.24),A_);CB_=empty('cb',(0,0,0),CAN);cy=mat('cany','#ffc400',.25,coat=.8,metal=0)
lathe('cbd',spl([(0,-.13),(.098,-.13),(.102,-.12),(.102,.04),(.096,.06),(.060,.075),(.056,.072),(.09,.05),(.094,.03),(.094,-.11),(0,-.115)],3),cy,(0,0,0),CB_,48);tube('ch1',[(.09,0,.05),(.12,0,.12),(.05,0,.20),(-.05,0,.19),(-.085,0,.06)],.010,cy,CB_);tube('ch2',[(.10,0,.03),(.17,0,.05),(.185,0,-.04),(.10,0,-.09)],.010,cy,CB_)
tube('csp',[(-.09,0,-.09),(-.16,0,-.05),(-.24,0,.045),(-.30,0,.115)],.016,cy,CB_,[1.35,1.1,.9,.8]);RS=empty('rs',(-.30,0,.115),CB_);RS.rotation_euler=(0,-.95,0);lathe('ro',[(.012,0),(.052,.050),(.054,.058),(0,.066)],cy,(0,0,0),RS,36);[ball('rh',.0028,(r*math.cos(k*2*pi/n),r*math.sin(k*2*pi/n),.0635+.002*(r<.03)),blk,RS,8) for r,n in((.012,5),(.026,10),(.040,15)) for k in range(n)]
ROPE=tube('rp',[(0,0,.19),(0,0,2.0)],.0055,mat('rope','#e9c48a',.9,bump=.6,scale=200),CAN)
def rose_pos():   # where the holes are in the world right now
    bpy.context.view_layer.update();M=RS.matrix_world;return[tuple(M@V((r*math.cos(k*2*pi/n),r*math.sin(k*2*pi/n),.066))) for r,n in((.012,5),(.026,10),(.040,15)) for k in range(n)],(M.to_3x3()@V((0,0,1)))
DA=Drops(900,DRM,A_)
# ================================================================== B under my bath (x=20): copper pipe, notes to myself, a duck
CB=setcol('B');B0=empty('B',(20,0,0))
hexm=img('hexm','hex.png',.18);_h=.62;grid('bf',lambda u,v:(-2+4*u,-2.2+3.2*v,0),2,2,hexm,B0,lambda u,v:((-2+4*u)/_h,(-2.2+3.2*v)/(_h*.80)))
grid('bw',lambda u,v:(-2+4*u,.95,2*v),2,2,img('metm','metro.png',.14),B0,lambda u,v:(4*u/.62,2*v/.62));box('bs',(4,.03,.10),(0,.935,.05),cream,B0,.01)
navy=mat('navy','#1c3fd0',.42,coat=.25);enm=mat('enm','#fffdf8',.12,coat=1);pt_=lambda a,A,B:(A*math.copysign(abs(math.cos(a))**.72,math.cos(a)),B*math.copysign(abs(math.sin(a))**.72,math.sin(a)))
def shell_(rows,m,N=96):v=[(*pt_(2*pi*j/N,a,b),z) for a,b,z in rows for j in range(N)];mesh('sh',v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(rows)-1) for j in range(N)]+[tuple(range(N))[::-1]],m,B0)
shell_([(.42,.16,.20),(.55,.235,.212),(.66,.285,.25),(.73,.32,.33),(.77,.34,.45),(.80,.352,.62)],navy)
for x in(-.27,.33):
    for y in(-.20,.20):
        s_=1 if x>0 else -1;q=1 if y>0 else -1;tube('ft',[(x,y,.25),(x+s_*.045,y+q*.03,.17),(x+s_*.02,y+q*.015,.08),(x+s_*.03,y+q*.035,.03)],.026,brass,B0,[1.3,1.2,.8,1.0]);[ball('cl',(.013,.022,.013),(x+s_*.03+dx,y+q*.05,.013),brass,B0,14) for dx in(-.022,0,.022)]
tube('rimb',[(*pt_(2*pi*j/72,.80,.352),.63) for j in range(72)],.024,enm,B0,cyc=True)
_rf=random.Random(5);FOA=empty('FOA',(0,0,0),B0);_fm=mat('foam','#ffffff',.35,sss=.4,coat=.3)
for k in range(150):_x=_rf.uniform(-.55,.55);_h=.10*math.exp(-((_x+.05)/.26)**2);ball('fo',_rf.uniform(.018,.046),(_x,-.335+_rf.uniform(-.03,.10),.645+_rf.uniform(-.06*math.exp(-((_x-.02)/.12)**2),_h)),_fm,FOA,14)
cop=mat('copp','#d9743a',.20,metal=1,bump=.02,scale=60);JX,JZ=-.02,.150
tube('cp1',[(JX,-.02,.24),(JX,-.02,.165)],.021,cop,B0);tube('cp2',[(JX,-.02,.165),(JX,-.02,.105),(JX+.05,-.02,.088),(JX+.12,-.02,.088),(JX+.5,-.02,.088),(2,-.02,.088)],.017,cop,B0,res=12)
NUT=lathe('nut',[(.024,-.018),(.030,-.014),(.030,.014),(.024,.018)],mat('nuto','#8a7a52',.55,metal=1,bump=.5,scale=90),(JX,-.02,JZ),B0,6);NEW=lathe('nun',[(.026,-.021),(.034,-.016),(.034,.016),(.026,.021)],mat('nutn','#ffcf4a',.10,metal=1),(JX,-.02,JZ),B0,6);PIPE=(JX,-.046,JZ-.018)
PUD=grid('pu',lambda u,v:(lambda a:((.17+.03*math.sin(3*a)+.018*math.sin(7*a+1))*v*math.cos(a)*1.25,(.17+.03*math.sin(3*a)+.018*math.sin(7*a+1))*v*math.sin(a)*.8,.0045*(1-v**8)))(2*pi*u),90,8,wmat('pudm','#d3f0f7',3.0),B0);PUD.location=(JX,-.12,.001)
DK=empty('DK',(.155,-.30,0),B0);DK.rotation_euler=(0,0,.7);dy=mat('duck','#ffd21f',.25,coat=.8,sss=.1);ball('db',(.052,.068,.044),(0,0,.042),dy,DK);ball('dh',.034,(0,-.034,.103),dy,DK);ball('dt',(.018,.030,.018),(0,.062,.064),dy,DK).rotation_euler=(.6,0,0);ball('dk',(.017,.018,.007),(0,-.069,.098),mat('beak','#ff7a1f',.3,coat=.6),DK,20);[ball('de',.0052,(a*.0155,-.0615,.113),blk,DK,12) for a in(-1,1)]
def note_(name,png,x,z,rz,curl=.5,s=.108):
    e=empty(name,(x,-.0,z),B0);y=-.352 if z>.45 else -.335;e.location=(x,y,z);e.rotation_euler=(-.10,0,0);g_=empty('ng',(0,0,0),e);g_.rotation_euler=(0,rz,0)
    grid('nf',lambda u,v:((u-.5)*s,-.004-.030*curl*(1-v)**2.2,(v-1)*s*(1-.10*curl)),8,10,img('m_'+name,png,.8),g_);return e
N1=note_('n1','s1.png',-.145,.50,.10,.5);N2=note_('n2','s2.png',.00,.515,-.07,.7);N3=note_('n3','s3.png',.135,.49,.13,.4)
TAG=empty('TAG',(JX+.02,-.062,JZ-.012),B0);q_=quad('tg',.105,.105,img('m_fix','fixed.png',.7),TAG);q_.location=(.045,-.006,-.118);tube('tgs',[(0,.02,.012),(.02,-.004,-.004),(.045,-.006,-.016)],.0015,rose,TAG)
DB=Drops(60,DRM,B0)
# ================================================================== P the phone, on a striped towel with the duck
CP=setcol('P');P_=empty('P',(60,0,0))
grid('tw',lambda u,v:(lambda x,y:(x,y,.004*nn(x,y,9)+.0025*nn(x,y,40)-.004))(-.35+.7*u,-.45+.9*v),120,150,img('towm','towel.png',.95,sheen=.6),P_,lambda u,v:(u*2.2,v*2.2))
HXP=quad('hxp',.9,.72,None,P_,True);HXP.data.materials.append(hexm);HXP.location=(0,0,.006);[setattr(HXP.data.uv_layers[0].data[i],'uv',(a*.95,b*.95)) for i,(a,b) in enumerate(((0,0),(1,0),(1,1),(0,1)))]
PPU=grid('ppu',lambda u,v:(lambda a:((.030+.006*math.sin(3*a)+.003*math.sin(7*a))*v*math.cos(a),(.030+.006*math.sin(3*a)+.003*math.sin(7*a))*v*math.sin(a),.0035*(1-v**8)))(2*pi*u),60,6,wmat('ppm','#d3f0f7',3.0),P_);PPU.location=(-.052,.070,.0065);DPH=Drops(40,DRM,P_)
PH,SC=phone(['c0','c1','c2','l0','l1','w1','w2','w0'],P_)
