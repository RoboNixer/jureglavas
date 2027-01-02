F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
skin=mat('skin','#e0a582',.5);CRM=mat('crm','#fbf3e0',.45,coat=.2);BRS=mat('brs','#d9a441',.22,metal=1)
MUSTC='#e0a01c';MUST=knitm('must',c=MUSTC);PNK=knitm('pnk',c='#ff6f9c');VEL=mat('vel','#d4202c',.85,sheen=.7,bump=.12,scale=90);WD=wood_('leg','#8a4a20',1.6,.35,.5);OAK=wood_('oakd','#a5642e',1.4,.35,.45)
RIB=knitm('ribj',c='#1f4fd0')
def stripe(o,n,v0=0):   # second uv: stripes along v, n repeats of the picture
    me=o.data;l=me.uv_layers[0];a=np.zeros(len(l.data)*2,'f4');l.data.foreach_get('uv',a);q=me.uv_layers.new(name='stripe');a=a.copy();a[0::2]=.5;a[1::2]=a[1::2]*n+v0+.001;q.data.foreach_set('uv',a);return o
def mitt(par,m,cm,knit=False):
    e=empty('mitt',(0,0,0),par);a=grid('mf',mf,48,32,m,e);b=grid('tf',tf,24,18,m,e);c_=grid('cf',cf,64,12,cm,e);kuv(c_,6,1);return e
class Arm:
    def __init__(s,par,m,r,hand):s.o=tube('arm',[(0,0,0),(0,0,-.1),(0,0,-.2),(0,0,-.3),(0,0,-.4)],r,m,par,rad=[1.12,1.10,1.0,.86,.78],res=10);s.h=hand
    def set(s,S_,E_,H_,up=None,roll=0):
        S_,E_,H_=V(S_),V(E_),V(H_);d=(H_-E_).normalized();w=H_-d*.095;setpts(s.o,[S_,S_.lerp(E_,.55),E_,E_.lerp(w,.5),w]);s.h.location=H_;q=d.to_track_quat('Z','Y' if up is None else up);s.h.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
def loftb(n,T_,m,par,sq=.85,fold=0):
    T=smoothT(T_,6);K=len(T)-1
    def f(u,v):
        z,rx,ry,cy=T[min(K,int(round(v*K)))];a=2*pi*u;c,s_=math.cos(a),math.sin(a);k=1+fold*(1-v)**2*(.6*math.sin(7*a+1)+.4*math.sin(11*a+2));return(rx*k*math.copysign(abs(c)**sq,c),cy+ry*k*s_,z)
    return grid(n,f,84,K,m,par)
WHR=furmat('whr','#cfccd4','#ffffff',.5);BHR=furmat('bhr','#4a2412','#a05a2c',.5)
def torso(par,km):
    o=loftb('tr',[(-.06,.150,.120,0),(.04,.190,.145,0),(.20,.205,.150,-.01),(.36,.212,.135,0),(.45,.182,.110,.01),(.51,.104,.080,.01),(.54,.066,.064,.01)],km,par,.84,.03);kuv(o,15,9);o=grid('ro',lambda u,v:((.074+.012*math.sin(pi*v))*math.cos(2*pi*u),.01+(.074+.012*math.sin(pi*v))*math.sin(2*pi*u),.515+.075*v),56,10,km,par);kuv(o,8,1.3)
class Man:   # sits or stands, turned away from us when rz=0
    def __init__(s,par,km,hd,r=.056,sk=None):
        P=s.P=empty('gd',(0,0,0),par);s.T=empty('gt',(0,0,.9),P);torso(s.T,km);s.H=hd(P,(0,.01,1.62));s.A=[Arm(P,km,r,mitt(P,skin,km)) for _ in(0,1)];s.B=[ball('sh',r*1.13,(0,0,0),km,P,28) for _ in(0,1)]
    def at(s,x,y,z,rz=0,nod=0,yaw=0,roll=0,lean=0):   # z = hip height
        s.P.location=(x,y,z);s.P.rotation_euler=(0,0,rz);s.T.location=(0,0,0);s.T.rotation_euler=(-lean,0,0);h=.715;s.H.location=(0,.02+h*math.sin(lean),h*math.cos(lean));s.H.rotation_euler=(nod,roll,yaw)
    def arms(s,L,R,sh=.43):
        for a,q,(e,h) in zip(s.A,(-1,1),(L,R)):a.set((q*.190,.0,sh),e,h);s.B[q>0].location=(q*.190,.0,sh)
# ------------------------------------------------------------------ hands for close-ups: origin = between the finger tips, arm goes away to +x (side=1)
def cuffs(g,ax,zz,sl,cu,tilt=0):
    m,mb=knitm('ks'+sl,c=sl) if 'ks'+sl not in bpy.data.materials else bpy.data.materials['ks'+sl],knitm('kc'+cu,c=cu) if 'kc'+cu not in bpy.data.materials else bpy.data.materials['kc'+cu]
    kuv(grid('sv',lambda u,v:(ax+.012+.55*v,(.028+.024*v)*math.cos(2*pi*u),zz-tilt*.55*v+(.030+.024*v)*math.sin(2*pi*u)),40,24,m,g),4,9);kuv(grid('cu',lambda u,v:(ax+.002+.028*v,(.0300+.004*math.sin(pi*v))*math.cos(2*pi*u),zz+(.0315+.004*math.sin(pi*v))*math.sin(2*pi*u)),40,8,mb,g),4,.5)
def hand(parent,kind,sl,cu,side=1,k=1.0):
    e=empty('hand',(0,0,0),parent);g=empty('hg',(0,0,0),e);g.scale=(side*k,k,k)
    if kind=='pinch':   # thumb and fingers hold something at the origin
        C=[((.0,.004,.006),(.030,.016,.016),.0070,.0084),((.030,.016,.016),(.066,.010,.010),.0084,.0100),((.0,-.006,.004),(.028,-.018,.014),.0070,.0084),((.028,-.018,.014),(.070,-.008,.006),.0084,.0105),((.006,-.012,-.010),(.034,-.022,-.004),.0070,.0084),((.034,-.022,-.004),(.074,-.008,-.008),.0084,.0105),((.018,-.014,-.024),(.042,-.020,-.020),.0068,.0080),((.042,-.020,-.020),(.078,-.004,-.018),.0080,.0100),((.070,.004,.004),(.108,.0,-.004),.0155,.0205),((.074,-.004,-.014),(.110,-.002,-.010),.0150,.0200),((.108,0,-.006),(.155,0,-.006),.0200,.0200)];ax,zz=.140,-.006
    elif kind=='flat':   # palm on a surface: the surface is the plane y=0, we look at the back of the hand (towards -y)
        C=[]
        for i,(z,l) in enumerate(((.027,.066),(.009,.076),(-.009,.072),(-.027,.056))):C+=[((.070-l-.006,-.008,z*1.25),(.070-l*.45,-.013,z*1.08),.0074,.0086),((.070-l*.45,-.013,z*1.08),(.078,-.011,z*.9),.0086,.0098)]
        C+=[((.076,-.012,.016),(.112,-.014,.006),.0125,.0185),((.076,-.012,-.018),(.112,-.014,-.006),.0125,.0180),((.108,-.014,.022),(.070,-.012,.052),.0110,.0088),((.070,-.012,.052),(.050,-.010,.060),.0088,.0074),((.108,-.014,0),(.160,-.016,0),.0200,.0200)];ax,zz=.145,0
    else:   # fist, seen from the back
        C=[((.0,0,.024),(.0,.0,-.026),.020,.019)]+[((-.012,-.006,z),(-.016,.012,z),.0100,.0090) for z in(.024,.008,-.008,-.024)]+[((.030,0,.012),(.062,0,.004),.022,.0205),((.030,0,-.014),(.062,0,-.004),.021,.0205),((.012,.016,.022),(-.006,.020,.006),.0100,.0090),((.060,0,0),(.110,0,0),.0205,.0200)];ax,zz=.095,0
    o=sdfmesh('hn',C,.0034 if kind!='flat' else .0030,skin,g,.0023)
    cuffs(g,ax,zz,sl,cu,0)
    if kind=='flat':
        for q in g.children:
            if q.name.startswith(('sv','cu')):q.location.y=-.016
    return e
