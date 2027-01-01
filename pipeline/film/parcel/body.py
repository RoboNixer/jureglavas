exec(open("keys.py").read())
# ================================================================== THE PARCEL IN THE JUMPER (metres, floor z=0, cameras look to +y)
#HELP
#FUR
#KNIT
#LIGHT
#SDF
#MITT
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
skin=mat('skin','#e0a582',.5);CRM=mat('crm','#fbf3e0',.45,coat=.2);BRS=mat('brs','#d9a441',.22,metal=1)
MUSTC='#e0a01c';MUST=knitm('must',c=MUSTC);PNK=knitm('pnk',c='#ff6f9c');WALL=boxm('wallm','wall.png',None,.36,.36,.9);PLK=boxm('plk','planks.png',None,1.2,1.2,.5);VEL=mat('vel','#d4202c',.85,sheen=.7,bump=.12,scale=90);WD=wood_('leg','#8a4a20',1.6,.35,.5);OAK=wood_('oakd','#a5642e',1.4,.35,.45)
STR=knitm('strj','st_j.png');RIB=knitm('ribj',c='#1f4fd0')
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
def whead(par,at):   # Walter: bald on top, a white fringe, big ears
    p=empty('hp',at,par);ball('sc',(.080,.097,.112),(0,0,0),skin,p);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.054,skin,p)
    for a in(-1,1):o=ball('er',(.012,.024,.037),(a*.085,.006,-.012),skin,p,20);o.rotation_euler=(0,0,a*.35)
    ball('nose',(.015,.024,.021),(0,.100,-.016),skin,p,20)
    fur('fringe',[((0,-.004,-.006),(.084,.100,.104))],6200,.042,(0,-.15,-1),WHR,p,3,.10,.002,.4,None,.0007,.2,lambda P:(P[:,1]<.045)&(P[:,2]<.058+.01*np.sin(P[:,0]*70))&(P[:,2]>-.080))
    lm=mat('lens','#a8c8e8',.04,coat=1,emit=.25);rm=mat('rimg','#2a2018',.3,coat=.6)   # round glasses, white eyebrows
    for q in(-1,1):
        tube('gr',[(q*.040+.030*math.cos(a),.110,.014+.027*math.sin(a)) for a in np.linspace(0,2*pi,20)[:-1]],.0046,rm,p,cyc=True);ball('gl',(.028,.004,.025),(q*.040,.107,.014),lm,p,24);tube('gt',[(q*.070,.108,.016),(q*.092,.06,.014),(q*.090,.0,.006)],.0038,rm,p)
        fur('brow',[((q*.040,.090,.050),(.028,.013,.010))],800,.032,(q*.8,.35,.15),WHR,p,11+q,.45,.002,.5,None,.0009,.3)
    tube('gb',[(-.012,.112,.018),(0,.115,.023),(.012,.112,.018)],.0042,rm,p);return p
def ehead(par,at):   # me: brown hair in a bun with a yellow scrunchie
    p=empty('hp',at,par);e=empty('hd',(0,0,0),p);ball('sc',(.078,.096,.108),(0,0,0),skin,e);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.046,skin,p)
    for a in(-1,1):o=ball('er',(.012,.022,.032),(a*.084,.006,-.018),skin,e,20);o.rotation_euler=(0,0,a*.35)
    bc=np.array((0,-.050,.122));fur('hair',[((0,-.006,.012),(.083,.102,.108))],8500,.055,lambda q:(bc-q)/np.linalg.norm(bc-q),BHR,e,1,.03,.0010,.35,None,.00065,.0,lambda P:(P[:,1]<.045+.6*(P[:,2]))&(P[:,2]>-.070-.25*(P[:,1]+.05)))
    fur('bun',[(tuple(bc+np.array((0,-.004,.012))),(.047,.047,.036))],5600,.050,lambda q:(-(q-bc)[1],(q-bc)[0],.25),BHR,e,2,.06,.0012,.35,None,.00065,.0);tube('bb',[(.048*math.cos(k*pi/8),bc[1]+.048*math.sin(k*pi/8),bc[2]-.012) for k in range(16)],.011,mat('scr_','#ffd21f',.5),e,cyc=True);return p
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
# ------------------------------------------------------------------ THE PARCEL
BW,BD_,BH=.34,.26,.46;CARD=boxm('cardm','card.png',None,.34,.34,.92);CIN=mat('cin','#a8743e',.95);TAP=mat('tape','#e9d5a4',.18,coat=.6);FRN=img('frn','front.png',.88)
SCO=.256   # where the jumper ends and the 'face' begins
def rrp(u,pu,r=.022):   # a point on a rounded rectangle, even steps all the way round
    w,d=BW/2+pu,BD_/2+pu;r=r+pu*.6;a,c=2*(w-r),2*(d-r);q=pi*r/2;L=2*a+2*c+4*q;s=(u%1.0)*L
    for k,(l,f) in enumerate(((a,lambda s:(-w+r+s,-d)),(q,lambda s:(w-r+r*math.sin(s/r),-d+r-r*math.cos(s/r))),(c,lambda s:(w,-d+r+s)),(q,lambda s:(w-r+r*math.cos(s/r),d-r+r*math.sin(s/r))),(a,lambda s:(w-r-s,d)),(q,lambda s:(-w+r-r*math.sin(s/r),d-r+r*math.cos(s/r))),(c,lambda s:(-w,d-r-s)),(q,lambda s:(-w+r-r*math.cos(s/r),-d+r-r*math.sin(s/r))))):
        if s<=l+1e-9:return f(s)
        s-=l
    return(-w+r,-d)
def sl_tube(par,pts,r,m,n=14):   # a knitted sleeve along a curve
    cs=CubicSpline(np.linspace(0,1,len(pts)),np.array(pts,'f8'));d1=cs.derivative()
    def f(u,v):
        p=cs(v);t=d1(v);t/=np.linalg.norm(t);a=np.cross(t,(0,1,0));a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a);q=2*pi*u;k=r*(1-.12*v);return tuple(p+a*k*math.cos(q)+b*k*math.sin(q))
    L=float(np.sum(np.linalg.norm(np.diff(cs(np.linspace(0,1,30)),axis=0),axis=1)));o=grid('slv',f,40,36,STR,par);stripe(o,L/.16,.25);kuv(o,7,L/.055)
    p=cs(1.0);t=d1(1.0);t/=np.linalg.norm(t);a=np.cross(t,(0,1,0));a/=np.linalg.norm(a);b=np.cross(t,a)
    def c(u,v):q=2*pi*u;k=r*(.90+.16*math.sin(pi*v)+.02*math.cos(q*22));return tuple(p+t*(.040*v-.006)+a*k*math.cos(q)+b*k*math.sin(q))
    kuv(grid('scf',c,132,10,RIB,par),7,.8);o=ball('hol',(r*.84,)*2+(.004,),tuple(p+t*.026),mat('holed','#0c1b40',.95),par,24);o.rotation_euler=V(t).to_track_quat('Z','Y').to_euler();return o
class Parcel:
    def __init__(s,par,jump=True,pose='sit'):
        s.P=empty('par',(0,0,0),par);P=s.B=empty('pb',(0,0,0),s.P);t=.006
        for x in(-1,1):box('bs',(t,BD_,BH),(x*(BW/2-t/2),0,BH/2),CARD,P,.0015)
        box('bb',(BW,t,BH),(0,BD_/2-t/2,BH/2),CARD,P,.0015);box('bf',(BW,t,BH),(0,-BD_/2+t/2,BH/2),CARD,P,.0015);box('bo',(BW,BD_,t),(0,0,t/2),CARD,P,0);q=quad('fr',BW-.003,BH-.003,FRN,P);q.location=(0,-BD_/2-.0006,.0015)
        s.dark=box('bi',(BW-2*t,BD_-2*t,.004),(0,0,BH-.05),mat('bid','#3a2412',1),P,0)
        s.F=[]
        for sy in(-1,1):
            e=empty('fl',(0,sy*BD_/2,BH),P);box('f',(BW-.002,BD_/2-.001,.005),(0,-sy*BD_/4,.0),CARD,e,.0012);s.F.append((e,sy,0))
        for sx in(-1,1):
            e=empty('fl',(sx*BW/2,0,BH-.006),P);box('f',(BW/2-.03,BD_-.004,.005),(-sx*(BW/4-.015),0,0),CARD,e,.0012);s.F.append((e,sx,1))
        s.tape=box('tp',(.050,BD_+.002,.0012),(0,0,BH+.0034),TAP,P,0)
        s.J=empty('jmp',(0,0,0),P)
        if jump:
            n=.22
            def body(u,v):z=.018+(SCO-.045)*v;pu=.012+.016*math.sin(pi*min(1,v*1.25))**.7+.004*math.sin(u*31+v*3);return(*rrp(u,pu),z)
            o=grid('jb',body,160,26,STR,s.J);stripe(o,(SCO-.045)/.16);kuv(o,26,(SCO-.045)/.055)
            def rib(z0,h,b):
                def f(u,v):return(*rrp(u,.010+b*math.sin(pi*v)+.0022*math.cos(u*2*pi*58)),z0+h*v)
                kuv(grid('jr',f,464,8,RIB,s.J),26,.8)
            rib(-.002,.036,.012);rib(SCO-.042,.044,.014)
            for x in(-1,1):
                pts=[(x*.165,0,.205),(x*.215,-.01,.190),(x*.262,-.04,.120),(x*.275,-.085,.062)] if pose=='hang' else [(x*.165,0,.215),(x*.225,-.01,.222),(x*.275,-.05,.190),(x*.290,-.135,.160)]
                sl_tube(s.J,pts,.046,STR)
        # seaside things
        s.S=empty('sea',(0,0,0),P);sg=mat('sgl','#101014',.06,coat=1);sr=mat('srim','#ffc61f',.25,coat=.8)
        for x in(-1,1):
            o=ball('gl',1,(x*.070,-BD_/2-.018,BH-.072),sg,s.S,40,lambda d:(d[0]*.050,d[1]*.008,d[2]*.040+.006*d[0]**2));tube('gr',[(x*.070+.052*math.cos(a),-BD_/2-.018,BH-.072+.042*math.sin(a)) for a in np.linspace(0,2*pi,25)[:-1]],.0075,sr,s.S,cyc=True);tube('ga',[(x*.120,-BD_/2-.016,BH-.062),(x*(BW/2+.006),-BD_/2-.006,BH-.058),(x*(BW/2+.006),-.02,BH-.058)],.005,sr,s.S)
        tube('gb',[(-.022,-BD_/2-.018,BH-.064),(0,-BD_/2-.022,BH-.056),(.022,-BD_/2-.018,BH-.064)],.006,sr,s.S)
        H=s.hat=empty('hat',(0,0,BH+.004),s.S);H.rotation_euler=(-.10,.07,0);stw=mat('straw','#f2cf7a',.8,bump=.6,scale=90,c2='#dfae52');lathe('hb',spl([(.265,-.014),(.262,-.008),(.19,.004),(.142,.010),(.136,.060),(.120,.096),(.07,.112),(0,.114)],5),stw,(0,0,0),H,72).scale=(1,.86,1)
        for i in range(8):r=.15+.0155*i;tube('hr',[(r*math.cos(a),r*.86*math.sin(a),.0085-.0026*i-.012*(max(0,i-5)/3)**2) for a in np.linspace(0,2*pi,49)[:-1]],.0042,stw,H,cyc=True,res=3)
        lathe('hr2',[(.1425,.014),(.1395,.040)],mat('hrib','#e8402f',.6),(0,0,0),H,64).scale=(1,.86,1)
        # paper crown for the end
        C=s.crown=empty('crn',(0,0,BH+.002),P);C.rotation_euler=(0,.08,0);cm=mat('crnm','#ffc61f',.7,sheen=.3);grid('cr',lambda u,v:(.100*math.cos(2*pi*u),.085*math.sin(2*pi*u),(.050+.055*abs(((u*9)%1)*2-1))*v),162,3,cm,C)
        # gift tag on the front, under the label
        G=s.tag=empty('tag',(0,-BD_/2-.040,.150),P);box('tg',(.215,.004,.134),(0,.003,0),mat('tgb','#fff3d6',.9),G,.002);q=quad('tq',.212,.132,img('tagm','tag.png',.85) if 'tagm' not in bpy.data.materials else bpy.data.materials['tagm'],G);q.location=(0,0,-.066)
        s.state()
    def state(s,open_=0,jump=True,sea=False,crown=False,tag=False,tape=None,jz=0):
        for e,q,k in s.F:
            a=open_*(2.25 if k==0 else 2.0);e.rotation_euler=(q*a,0,0) if k==0 else (0,-q*a,0)
            if k==0:e.rotation_euler=(-q*a,0,0)
            else:e.rotation_euler=(0,q*a,0)
        tree(s.J,jump);tree(s.S,sea);tree(s.crown,crown);tree(s.tag,tag);s.tape.hide_render=open_>.02 if tape is None else not tape;s.J.location=(0,0,jz)
def chair(par,x,y,rz):   # red velvet wing chair, faces +y when rz=0
    C=empty('CH',(x,y,0),par);C.rotation_euler=(0,0,rz)
    cush('bk',.70,.20,.72,(0,-.24,.68),(.10,0,0),.05,VEL,C,.012);cush('st',.58,.62,.22,(0,.06,.40),(0,0,0),.05,VEL,C);cush('bs',.76,.70,.18,(0,.03,.25),(0,0,0),.05,VEL,C,.004)
    for a in(-1,1):
        cush('ar',.17,.66,.42,(a*.375,.05,.43),(0,0,0),.05,VEL,C,.006);cush('wg',.12,.28,.38,(a*.345,-.12,.82),(.08,0,a*.12),.05,VEL,C,.006)
        for yy in(-.24,.32):lathe('lg',[(0,0),(.020,0),(.030,.20),(0,.20)],WD,(a*.31,yy,0),C,16)
    [ball('bt',.012,(qx,-.352+.02*(z>.8),z),VEL,C,16) for qx,z in((-.17,.84),(0,.84),(.17,.84),(-.085,.66),(.085,.66))]
    for a in(-1,1):tube('pp',[(a*.30,-.34,.36),(a*.325,-.345,.70),(a*.29,-.30,.99),(0,-.285,1.035)],.006,mat('pip','#ffd9a0',.7),C)
    return C
def cup(par,loc,c='#fffaf0',r2='#e8402f',tea=True,k=1):
    e=empty('cup',loc,par);e.scale=(k,)*3;m=mat('cp'+c,c,.12,coat=1);lathe('sa',spl([(0,.004),(.040,.004),(.068,.012),(.070,.010),(.040,0),(0,0)],3),m,(0,0,0),e,48);lathe('ct',spl([(0,.006),(.022,.006),(.030,.018),(.043,.050),(.046,.072),(.043,.072),(.034,.034),(0,.018)],4),m,(0,0,0),e,48);tube('ch',[(.040,0,.062),(.064,0,.064),(.064,0,.036),(.036,0,.030)],.0048,m,e);tube('cb',[(.0455*math.cos(a),.0455*math.sin(a),.0722) for a in np.linspace(0,2*pi,21)[:-1]],.0028,mat('cr'+r2,r2,.2,coat=1),e,cyc=True)
    if tea:lathe('te',[(0,.060),(.0425,.060)],mat('teac','#b5601c',.06,coat=1),(0,0,0),e,40)
    return e
DOT=None
def teapot(par,loc):
    e=empty('tpt',loc,par);m=mat('tpr','#e8281f',.12,coat=1);lathe('b',spl([(0,0),(.050,0),(.056,.006),(.086,.040),(.096,.075),(.084,.112),(.052,.134),(.046,.136)],5),m,(0,0,0),e,72);L=s_lid=empty('lid',(0,0,.134),e);lathe('l',spl([(.052,0),(.048,.008),(.030,.020),(.010,.024),(0,.024)],4),m,(0,0,0),L,48);ball('k',(.013,.013,.015),(0,0,.036),mat('tpk','#ffc61f',.15,coat=1),L,24)
    tube('sp',[(.080,0,.055),(.118,0,.066),(.132,0,.100),(.156,0,.128)],.017,m,e,rad=[1.35,1.05,.75,.62],res=10);tube('hd',[(-.078,0,.110),(-.130,0,.118),(-.142,0,.070),(-.090,0,.036)],.0105,m,e,res=10)
    w=mat('tpw','#fffaf0',.12,coat=1);pr=lambda z:float(np.interp(z,[0,.006,.040,.075,.112,.134],[.050,.056,.086,.096,.084,.052]))
    for j,(z,n,o) in enumerate(((.030,9,0),(.060,10,.5),(.090,10,0),(.117,8,.5))):
        for i in range(n):
            a=(i+o)*2*pi/n
            if abs(math.sin(a/1.0))<.22 and .04<z<.12:continue
            r=pr(z);sl=(pr(z+.004)-pr(z-.004))/.008;q=ball('d',(.0115,.0115,.0016),(r*math.cos(a),r*math.sin(a),z),w,e,20);q.rotation_euler=V((math.cos(a),math.sin(a),-sl)).to_track_quat('Z','Y').to_euler()
    e['lid']=1;return e,L
def biscuit(par,loc,rot=(0,0,0),k=1):
    e=empty('bis',loc,par);e.rotation_euler=rot;e.scale=(k,)*3;m=mat('bisc','#d99a4a',.8,bump=.5,scale=160,c2='#b8742c');lathe('b',spl([(0,-.005),(.030,-.005),(.034,0),(.030,.005),(0,.005)],4),m,(0,0,0),e,40)
    for i in range(7):a=i*2.4;r=.0095*math.sqrt(i);ball('c',(.0045,.0042,.0025),(r*math.cos(a),r*math.sin(a),.0052),mat('choc','#3a1c0e',.4),e,10)
    return e
def frame_(par,png,w,h,loc,c='#b8862e',t=.03):
    e=empty('frm',loc,par);m=mat('fm'+c,c,.3,metal=.0,coat=.5)
    for s in(-1,1):box('f',(t,.03,h+2*t),(s*(w/2+t/2),0,0),m,e,.006);box('f',(w+2*t,.03,t),(0,0,s*(h/2+t/2)),m,e,.006)
    q=quad('p',w,h,img('fp'+png,png+'.png',.5),e);q.location=(0,.0,-h/2);return e
# ================================================================== A: by the fire, seen from behind
def room(par,wy,x0=-3,x1=3,wains=.86):
    grid('w',lambda u,v:(x0+(x1-x0)*u,wy,2.7*v),2,2,img('wallg','wall.png',.9) if 'wallg' not in bpy.data.materials else bpy.data.materials['wallg'],par,lambda u,v:((x1-x0)*u/.36,2.7*v/.36))
    box('wn',(x1-x0,.03,wains),((x0+x1)/2,wy-.012,wains/2),CRM,par,.004);box('wr',(x1-x0,.05,.04),((x0+x1)/2,wy-.022,wains),CRM,par,.008);n=int((x1-x0)/.52)
    for i in range(n):box('wp',(.40,.012,wains-.30),(x0+.26+i*.52,wy-.030,.47),CRM,par,.006)
    box('sk',(x1-x0,.045,.14),((x0+x1)/2,wy-.022,.07),CRM,par,.008);quad('fl',x1-x0,8,PLK,par,True).location=((x0+x1)/2,wy-4,0)
CA=setcol('A');A=empty('A_');WY=1.75;room(A,WY)
RG=quad('rug',2.5,1.75,img('rugm','rug.png',.98,sheen=.3),A,True);RG.location=(0,.35,.006);box('rgb',(2.5,1.75,.005),(0,.35,.0025),mat('rgbm','#1f4a8a',.95),A,0)
CL=chair(A,-.56,0,-.10);CR=chair(A,.56,0,.10)
# fireplace
FP=empty('fp',(0,WY-.03,0),A);sm_=mat('soot','#1a1210',.95)
for s in(-1,1):box('fj',(.20,.22,1.06),(s*.48,-.10,.53),CRM,FP,.01);box('fj2',(.12,.03,.80),(s*.48,-.215,.50),CRM,FP,.01)
box('fl',(1.16,.22,.24),(0,-.10,.98),CRM,FP,.01);box('fs',(1.34,.32,.055),(0,-.13,1.125),CRM,FP,.012);box('fh',(1.5,.62,.05),(0,-.28,.025),mat('hearth','#7a4a3a',.6,coat=.2,bump=.3,scale=30),FP,.008)
box('fb',(.78,.02,.90),(0,-.012,.45),sm_,FP,0)
for i in range(6):
    for j in range(4):box('br',(.118,.02,.085),(-.33+.13*i+(.03 if j%2 else -.03),-.028,.10+.10*j),mat('brk%d'%((i+j)%3),('#6a3022','#7a3a2a','#5a2a20')[(i+j)%3],.9,bump=.5,scale=60),FP,.005)
for x,y,r in((-.16,-.13,.35),(.10,-.15,-.25),(-.02,-.10,.05)):o=lathe('lo',spl([(0,-.22),(.045,-.215),(.048,0),(.045,.215),(0,.22)],3),mat('log','#4a2a18',.9,bump=.9,scale=40),(x*.6,y,.10+.05*(r<.1)),FP,20);o.rotation_euler=(0,pi/2+r*.3,r)
FLA=[]
for k in range(13):
    R=random.Random(k);x=R.uniform(-.21,.21);h=R.uniform(.20,.34)*(1-abs(x)*1.9);c=('#ff4a08','#ff7a14','#ffb52e')[k%3];o=ball('fm',1,(x,-.15+.02*(k%3)*-1,.14),emi('fl%d'%(k%3),c,(1.9,2.6,3.6)[k%3]),FP,18,lambda d,h=h:(d[0]*.050*(1-max(0,d[2])*.72),d[1]*.022,(d[2]+1)*h*.5));FLA.append((o,R.uniform(0,6),h))
FIR=area('fire',(0,WY-.45,.42),(0,-.4,.6),30,.55,'#ff8a3a')
def fire(t,k=1):
    for o,p,h in FLA:o.scale=(1+.14*math.sin(t*9+p),1,1+.24*math.sin(t*11+p*2)+.10*math.sin(t*23+p));o.rotation_euler=(0,.14*math.sin(t*7+p),0)
    FIR.data.energy=k*(1+.10*math.sin(t*13)+.06*math.sin(t*29+1))
# over the fire: certificate, clock, his postman's cap on a hook
CER=frame_(A,'cert',.56,.42,(0,WY-.03,1.62))
CK=empty('ck',(-.44,WY-.16,1.153),A);box('cb',(.15,.08,.03),(0,0,.015),OAK,CK,.008);lathe('cc',spl([(0,-.03),(.062,-.03),(.070,-.02),(.070,.02),(0,.02)],3),BRS,(0,0,.095),CK,48).rotation_euler=(pi/2,0,0);o=ball('cf',(.058,.004,.058),(0,-.032,.095),CRM,CK,40);tube('h1',[(0,-.038,.095),(.022,-.038,.115)],.003,blk,CK);tube('h2',[(0,-.038,.095),(-.004,-.038,.138)],.0024,blk,CK)
pl=empty('pl',(.44,WY-.16,1.153),A);lathe('po',spl([(0,0),(.045,0),(.062,.09),(.066,.095),(.058,.095),(0,.085)],4),mat('potm','#ffc63a',.15,coat=1),(0,0,0),pl,40);leaves('fern',[((0,0,.17),(.10,.08,.09))],420,.030,('#2f8a4a','#4aa85a','#1f6a3a'),pl,4)
def pcap(par,loc):   # postman's cap: navy, red band, brass badge, black peak
    e=empty('pcap',loc,par);nv=mat('navyc','#1c2c6a',.9,sheen=.4,bump=.3,scale=260);lathe('c',spl([(.102,0),(.104,.050),(.128,.078),(.136,.092),(.120,.104),(.05,.110),(0,.110)],5),nv,(0,0,0),e,64).scale=(1,1.12,1);lathe('cb',[(.1055,.006),(.1060,.044)],mat('cred','#d4202c',.7,sheen=.3),(0,0,0),e,64).scale=(1,1.12,1)
    grid('pk',lambda u,v:((.103+.006*v)*math.sin((u-.5)*2.5),-(.110+.070*v*math.cos((u-.5)*2.5)**.6)*1.0*(math.cos((u-.5)*2.5)**.35),.006-.034*v-.016*abs(u-.5)),36,10,mat('patent','#0c0c12',.32,coat=.25),e)
    o=ball('bd',(.026,.007,.026),(0,-.123,.034),BRS,e,32);ball('bd2',(.016,.008,.016),(0,-.127,.034),mat('cred','#d4202c'),e,24);tube('st',[(-.10,-.060,.012),(0,-.126,.006),(.10,-.060,.012)],.005,BRS,e);return e
CAPA=pcap(A,(.80,WY-.175,1.552));CAPA.rotation_euler=(-.02,0,.0);box('csh',(.46,.245,.030),(.80,WY-.125,1.535),OAK,A,.008);[box('csb',(.025,.16,.10),(.80+q*.15,WY-.10,1.47),OAK,A,.008) for q in(-1,1)]
# small table between the chairs
TB=empty('tb',(0,.12,0),A);lathe('tt',spl([(0,.545),(.185,.545),(.190,.555),(.180,.565),(0,.565)],3),OAK,(0,0,0),TB,64);tube('tl',[(0,0,0),(0,0,.55)],.022,OAK,TB);lathe('tf',spl([(0,.03),(.10,.02),(.13,0),(0,0)],3),OAK,(0,0,0),TB,40)
TC=[cup(TB,(-.095,.02,.566)),cup(TB,(.095,.02,.566))];TC3=cup(TB,(.0,-.115,.566));TPA,TPL=teapot(TB,(0,.09,.566));TPA.scale=(.82,)*3
WA=Man(A,MUST,whead);EA=Man(A,PNK,ehead);SKT=mat('skt','#2f4fa8',.9,sheen=.3,bump=.3,scale=300);SK=empty('sk',(0,0,0),A);o=ball('skb',1,(0,.10,.27),SKT,SK,48,lambda d:(d[0]*.215,d[1]*.25,d[2]*.10))
ST=empty('stool',(0,0,0),A);cush('stc',.36,.30,.11,(0,0,.185),(0,0,0),.04,mat('stv','#ffc63a',.85,sheen=.6),ST);[tube('sl',[(a*.11,b*.09,.14),(a*.14,b*.12,0)],.017,WD,ST) for a in(-1,1) for b in(-1,1)]
PA=Parcel(A);PA.P.rotation_euler=(0,0,pi+.10)
CU1=cush('cu1',.44,.42,.13,(.56,.06,.575),(0,0,.12),.05,mat('cu1m','#ffc63a',.9,sheen=.5),A,.01);CU2=cush('cu2',.42,.40,.12,(.56,.06,.685),(0,0,-.06),.05,mat('cu2m','#2fa89a',.9,sheen=.5),A,.01);CU3=cush('cu3',.40,.38,.10,(.56,.06,.785),(0,0,.10),.04,mat('cu3m','#ff8a5a',.9,sheen=.5),A,.01)
# ================================================================== B: the parcel's chair, from the front (x=20)
CB=setcol('B');B=empty('B_',(20,0,0));room(B,1.02,-2.4,2.4);CHB=chair(B,0,0,pi);RG=quad('rug',2.5,1.75,bpy.data.materials['rugm'],B,True);RG.location=(0,-.25,.006)
PB=Parcel(B);PB.P.location=(0,-.04,.505)
TB2=empty('tb2',(.62,-.10,0),B);lathe('tt',spl([(0,.545),(.205,.545),(.210,.555),(.200,.565),(0,.565)],3),OAK,(0,0,0),TB2,64);tube('tl',[(0,0,0),(0,0,.55)],.022,OAK,TB2)
CPB=cup(TB2,(-.06,-.06,.566));PLB=lathe('pl',spl([(0,.004),(.050,.004),(.078,.014),(.080,.012),(.050,0),(0,0)],3),mat('cp#fffaf0','#fffaf0'),(.085,.03,.566),TB2,48);BS1=biscuit(TB2,(.080,.03,.580),(.1,0,0));BS2=biscuit(TB2,(.098,.025,.590),(.25,.2,1))
LMP=empty('lmp',(-.78,.55,0),B);tube('lp',[(0,0,.02),(0,0,1.50)],.012,BRS,LMP);lathe('lb',spl([(0,0),(.14,0),(.14,.02),(.02,.035)]),BRS,(0,0,0),LMP);lathe('ls',[(.11,1.72),(.20,1.42)],mat('lsm','#ffe2a8',.8,emit=.7),(0,0,0),LMP,64)
frame_(B,'sea',.30,.38,(.60,.985,1.36),'#e8402f',.026);PHO=frame_(B,'cert',.34,.255,(-.40,.985,1.39),'#b8862e',.022)
HB=hand(B,'pinch',MUSTC,'#b87a10',1);BSH=biscuit(HB,(-.022,0,.002),(pi/2,0,0),1.15)
HE_=hand(B,'pinch','#ff6f9c','#ff6f9c',1);BSE=biscuit(HE_,(-.022,0,.002),(pi/2,0,0),1.15)
HJ1=hand(B,'pinch',MUSTC,'#b87a10',1);HJ2=hand(B,'pinch',MUSTC,'#b87a10',-1)
# leaves outside are shadows; October leaves on the sill are not needed
# ================================================================== C: our landing, doors 3 and 4 (x=40)
CC=setcol('C');C=empty('C_',(40,0,0));DW,DH=.86,2.04;LWL=mat('landw','#f6c65a',.9,bump=.10,scale=60);DXS=(-.66,.66)
for x0,x1 in((-3,DXS[0]-DW/2-.06),(DXS[0]+DW/2+.06,DXS[1]-DW/2-.06),(DXS[1]+DW/2+.06,3)):box('w',(x1-x0,.12,2.9),((x0+x1)/2,.06,1.45),LWL,C,0)
box('wt',(6,.12,1.0),(0,.06,DH+.06+.5),LWL,C,0);quad('fl',6,6,mat('tilef','#c8b8a0',.5,coat=.2),C,True).location=(0,-3+.1,0)
def door(par,x,c,c2,num):
    D=empty('D',(x-DW/2+.004,.05,0),par);m,m2=mat('dr'+c,c,.25,coat=.7),mat('dr'+c2,c2,.25,coat=.7);box('dp',(DW-.008,.045,DH-.01),((DW-.008)/2,0,DH/2),m,D,.004)
    for z0,z1 in((.16,.82),(1.02,1.90)):
        for xa,xb in((.10,.39),(.47,.76)):box('pn',(xb-xa,.008,z1-z0),((xa+xb)/2,-.0235,(z0+z1)/2),m2,D,.014)
    o=lathe('kn',spl([(0,.060),(.022,.055),(.029,.040),(.020,.022),(.010,.016),(.010,.0),(.026,-.002),(.026,-.006)]),BRS,(DW-.075,-.028,.96),D,32);o.rotation_euler=(pi/2,0,0)
    box('lb',(.24,.010,.062),(DW/2,-.030,.92),BRS,D,.008);box('lf',(.19,.006,.032),(DW/2,-.036,.92),mat('brd','#a8782a',.3,metal=1),D,.004)
    for s in(-1,1):box('ar',(.07,.16,DH),(x+s*(DW/2+.028),.03,DH/2),CRM,par,.006)
    box('ar',(DW+.20,.18,.085),(x,.03,DH+.0435),CRM,par,.006);return D
D3=door(C,DXS[0],'#6a3fb0','#5a33a0','3');D4=door(C,DXS[1],'#d8222c','#bf1a24','4')
NUMS=[]
for D_,k in((D3,'3'),(D4,'4')):q=quad('nu',.20,.166,img('num'+k,f'num{k}.png',.3,True),D_);q.location=(DW/2,-.0300,1.67 if k=='3' else 1.60);NUMS.append(q)
for x,c_ in((DXS[0],'#2f9a8a'),(DXS[1],'#2f62c8')):box('mt',(.66,.40,.018),(x,-.30,.009),mat('mat'+c_,c_,.98,bump=.8,scale=120),C,.004)
NT=[];NP=[(-.045,1.425,.06,.92),(.125,1.255,-.10,.76),(-.130,1.225,.09,.74),(.120,1.100,.07,.74),(-.045,1.050,-.05,.90)]
for i,(x,z,r,k) in enumerate(NP):
    e=empty('nt%d'%i,(DXS[0]+x,-.012-.013*i,z),C);w,h=.34*k,.257*k
    def nf(u,v,w=w,h=h):return((u-.5)*w,-.002-.022*max(0,.5-v)**1.6*2,(v-.5)*h)
    grid('n',nf,12,16,img('nm%d'%i,'n%d.png'%(i+1),.95),e);tp_=box('tp',(.070,.002,.024),(0,-.004,h/2-.004),mat('tape2','#f4e6b8',.3,coat=.4),e,0,(0,.08,0));e.rotation_euler=(0,r,0);NT.append(e)
KNK=empty('knk',(DW/2,-.034,1.40),D4);ball('kb',(.030,.020,.030),(0,-.004,0),BRS,D4,32).location=(DW/2,-.036,1.40);tube('kr',[(.058*math.sin(a)*(1-.15*math.cos(a)),-.014,-.062+.062*math.cos(a)) for a in np.linspace(.35,2*pi-.35,21)],.0085,BRS,KNK,res=6);ball('kn2',(.018,.016,.016),(0,-.014,-.126),BRS,KNK,24);ball('kp',(.022,.008,.022),(DW/2,-.030,1.274),BRS,D4,24)
HK=hand(C,'pinch','#ff6f9c','#ff6f9c',1)
# ================================================================== T: his tea table (x=60): January, February, the teapot; and from straight above
CT=setcol('T');T=empty('T_',(60,0,0));TZ=.72;room(T,1.35,-2.4,2.4);CLO=boxm('clom','cloth.png',None,.42,.42,.95)
lathe('tc',spl([(0,TZ),(.56,TZ),(.585,TZ-.010),(.598,TZ-.06),(.606,TZ-.22),(.60,TZ-.24)],3),CLO,(0,0,0),T,120);tube('tl',[(0,0,0),(0,0,.7)],.05,OAK,T)
PT=Parcel(T,True,'hang')
CAKE=empty('cake',(0,0,TZ),T);lathe('cp',spl([(0,.004),(.050,.004),(.074,.012),(.076,.010),(.050,0),(0,0)],3),mat('cp#fffaf0','#fffaf0'),(0,0,0),CAKE,48);lathe('cw',[(.026,.006),(.036,.046)],mat('cwr','#2f62c8',.7),(0,0,0),CAKE,40);o=grid('ic',lambda u,v:((.040*(1-v)**.8+.003*math.sin(u*2*pi*3+v*14))*math.cos(2*pi*u+v*5),(.040*(1-v)**.8+.003*math.sin(u*2*pi*3+v*14))*math.sin(2*pi*u+v*5),.044+.034*v),48,16,mat('icg','#fff0e6',.5,sss=.1),CAKE)
CND=empty('cnd',(0,0,.066),CAKE);lathe('ca',[(0,0),(.0045,0),(.0045,.062),(0,.062)],mat('cwx','#ff5a4a',.5),(0,0,0),CND,16);tube('wk',[(0,0,.060),(.001,0,.070)],.0009,blk,CND);FLM=ball('fm',1,(0,0,.083),emi('flame','#ffb040',16),CND,20,lambda d:(d[0]*.0062,d[1]*.0062,d[2]*.0155+.004*max(0,d[2])));CLG=bpy.data.lights.new('cl','POINT');CLG.energy=0;CLG.color=lin('#ffb060')[:3];CLG.shadow_soft_size=.012;CLo=bpy.data.objects.new('cl',CLG);CT.objects.link(CLo);CLo.parent=CND;CLo.location=(0,-.02,.105)
SCS=empty('scs',(0,0,TZ+.005),T);_sm=mat('sst','#dfe4ea',.16,metal=1);_sr=mat('ssr','#2fa89a',.25,coat=.7)
for s in(-1,1):
    e=empty('sb',(0,0,.002*s),SCS);e.rotation_euler=(0,0,s*.22);mesh('bl',[(-.008,0,0),(.009,0,0),(.003,.120,0),(-.001,.120,0),(-.008,0,.003),(.009,0,.003),(.003,.120,.003),(-.001,.120,.003)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],_sm,e,False);tube('hd',[(0,0,.002),(s*-.012,-.030,.003)],.006,_sr,e);tube('hr',[(s*-.022+.021*math.cos(a),-.058+.030*math.sin(a),.004) for a in np.linspace(0,2*pi,17)[:-1]],.0056,_sr,e,cyc=True)
ball('sc',(.006,.006,.004),(0,0,.005),BRS,SCS,16)
HS=hand(T,'flat',MUSTC,'#b87a10',1)
TPT,TLD=teapot(T,(0,0,TZ));CT2=[cup(T,(-.17,-.14,TZ),'#fffaf0','#e8402f',False),cup(T,(.19,-.14,TZ),'#fffaf0','#e8402f',False)]
TIS=[]   # tissue paper that flies out
for i in range(16):
    R=random.Random(i);o=grid('ts',lambda u,v,i=i:((u-.5)*.07+.008*math.sin(v*9+i),(v-.5)*.06,.012*math.sin(u*7+i)*math.cos(v*6)),8,8,mat('tis%d'%(i%3),('#fffaf0','#ffd0d8','#ffe49a')[i%3],.8,sheen=.3),T);TIS.append((o,R.uniform(-1,1),R.uniform(-.8,.5),R.uniform(1.2,2.1),R.uniform(0,6)))
WT=Man(T,MUST,whead);ET=Man(T,PNK,ehead)
HG=[hand(T,'flat',MUSTC,'#b87a10',s,1.15) for s in(1,-1)]
CARDI=empty('cardi',(0,0,0),T);torso(CARDI,MUST)
# ================================================================== D: the seaside (x=80)
CD=setcol('D');D=empty('D_',(80,0,0));q=quad('sea',9,9.56,img('seam','sea.png',.9),D);q.location=(0,6.5,-3.02);sm2=screenm('sea.png',1.5);q.data.materials[0]=sm2
SAND=mat('sand','#f3cf92',.95,bump=.45,scale=200,c2='#e6bb74');grid('snd',lambda u,v:(-4+8*u,-3+6.3*v,.030*nz.noise(V((u*16,v*14,2)))+.010*nz.noise(V((u*60,v*50,5)))-.05*sm((v-.86)/.14)),160,140,SAND,D)
foam=mat('foam','#ffffff',.6,emit=.3);FO=grid('fo',lambda u,v:(-4+8*u,3.05+.10*math.sin(u*40)+.16*v,.012+.02*math.sin(pi*v)),160,6,foam,D)
WDC=wood_('wdc','#e0b070',2.2,.45,.4);SL=CubicSpline([0,.25,.5,.78,1],[(.60,1.02),(.34,.56),(.10,.305),(-.20,.295),(-.42,.42)])
def deckchair(par,png,loc,rz=0):
    e=empty('dc',loc,par);e.rotation_euler=(0,0,rz);m=img('cm_'+png,png+'.png',.92,sheen=.3) if 'cm_'+png not in bpy.data.materials else bpy.data.materials['cm_'+png]
    grid('sl',lambda u,v:((u-.5)*.52,SL(v)[0]+.012*math.cos(2*pi*u)*math.sin(pi*v),SL(v)[1]-.018*math.cos((u-.5)*pi)*math.sin(pi*v)),16,60,m,e,lambda u,v:(u,v),False)
    for s in(-1,1):x=s*.285;tube('r1',[(x,.62,1.05),(x,.10,.52),(x,-.44,.0)],.017,WDC,e);tube('r2',[(x*.93,-.43,.44),(x*.93,.05,.22),(x*.93,.52,.0)],.017,WDC,e)
    for y,z in((.61,1.035),(-.43,.43),(-.40,.03),(.50,.02)):tube('rb',[(-.285,y,z),(0,y,z),(.285,y,z)],.016,WDC,e)
    return e
DC1=deckchair(D,'canv_r',(0,0,.02));PD=Parcel(D,False);PD.P.location=(0,.10,.345);PD.P.rotation_euler=(-.42,0,0)
BKT=empty('bkt',(-.55,-.42,.0),D);rd=mat('bktm','#2f62c8',.3,coat=.6);lathe('b',spl([(0,.0),(.075,.0),(.100,.19),(.108,.195),(.096,.19),(.07,.02),(0,.02)],4),rd,(0,0,0),BKT,48);tube('bh',[(-.104,0,.19),(-.09,-.06,.09),(0,-.115,.05),(.09,-.06,.09),(.104,0,.19)],.006,CRM,BKT);lathe('sc',spl([(.115,0),(.092,.15),(.088,.165),(0,.168)],3),SAND,(-.33,.12,0),BKT,40);tube('fs',[(-.33,.12,.16),(-.33,.12,.36)],.004,WDC,BKT);mesh('fg',[(-.33,.12,.36),(-.33,.12,.27),(-.21,.12,.315)],[(0,1,2)],mat('flg','#e8402f',.8),BKT,False)
HD_=hand(D,'pinch',MUSTC,'#b87a10',1);ICE=empty('ice',(-.012,-.0,0),HD_);lathe('co',spl([(0,-.085),(.006,-.084),(.024,.02),(.029,.03),(.029,.045),(0,.045)],3),mat('wafer','#e0a04a',.8,bump=.9,scale=150),(0,0,0),ICE,32);ic=mat('icem','#fff6e0',.35,coat=.3)
tube('sw',[((.024*(1-k/40)+.002)*math.cos(k*.62),(.024*(1-k/40)+.002)*math.sin(k*.62),.050+.0016*k) for k in range(40)],.014,ic,ICE,rad=[1.1-.6*k/40 for k in range(40)],res=4);o=box('flk',(.012,.012,.075),(.014,0,.098),mat('choc','#3a1c0e'),ICE,.003,(0,.5,.3))
# ================================================================== P: my phone in bed (x=100), on the shelf (x=104)
CP=setcol('P');P_0=empty('P_',(100,0,0));BEDM=mat('quil','#2b4a9a',.95,sheen=.5,bump=.6,scale=34);BED=grid('bd',lambda u,v:((u-.5)*2,(v-.5)*2,-.012+.010*nz.noise(V((u*7,v*6,1)))-.008),80,80,BEDM,P_0);PH_,SCR=phone(KEYS,P_0)
P2o=empty('P2',(104,0,0));box('sf',(2,1.2,.04),(0,.1,-.02),wood_('shf','#d79a5a',1.2,.4,.3),P2o,.004);grid('bw',lambda u,v:(-2+4*u,.55,-.02+2*v),2,2,mat('mywall','#ff9a7a',.9,bump=.1,scale=60),P2o);P2e=empty('pm',(0,0,0),P2o);_p,SC2=phone(['l0','l1'],P2e);_p.rotation_euler=(1.30,0,0);_p.location=(0,0,.078);box('st',(.05,.05,.06),(0,.045,.03),mat('stnd','#ffc63a',.3,coat=.6),P2e,.01)
MGP=cup(P2o,(.105,-.01,0),'#2fa89a','#fffaf0',True,1.0);tul=empty('tu',(-.115,.02,0),P2o);lathe('va',spl([(0,0),(.030,0),(.038,.05),(.022,.10),(.026,.12),(.020,.12),(0,.09)],4),mat('vas','#fffaf0',.15,coat=1),(0,0,0),tul,40);[setattr(q,'hide_render',True) for q in tul.children]
# ---- the tartan blanket over the parcel's knees (set B), k = how far it has been pulled off
TARM=img('tarm','tartan.png',.95,sx=1.3,sy=1.3,sheen=.5)
def blanket_geo(k,NU=60,NV=44):
    ys=np.array([0,.10,.24,.38,.56,.78,1.0]);Y_=[-.235,-.268,-.300,-.40,-.475,-.490,-.500];Z_=[.775,.735,.660,.585,.505,.34,.17];v=np.linspace(0,1,NV+1);u=np.linspace(-.5,.5,NU+1);U,V_=np.meshgrid(u,v)
    y=np.interp(V_,ys,Y_);z=np.interp(V_,ys,Z_);x=U*(.50+.22*np.clip(V_*2.2,0,1));s=np.clip((abs(x)-.18)/.17,0,1);y=y+.13*s**1.6*(1-.75*np.clip(V_*2.5,0,1));z=z-.030*s*(V_<.5)+.010*np.sin(U*31+V_*5)*(.3+V_);y=y+.014*np.sin(U*24+1)*(.25+V_)
    k2=k*k;z=np.maximum(.03+.02*np.sin(U*20+V_*9),z-k2*(1.05-.35*V_));y=y-k*(.28+.10*np.sin(U*6));return np.stack([x+.25*k2,y,z],-1).reshape(-1,3).astype('f4')
col=CB;_b0=blanket_geo(0);BKO=grid('blk',lambda u,v:tuple(float(q) for q in _b0[int(round(v*44))*61+int(round(u*60))]),60,44,TARM,B,None,False)
def blanket(k):BKO.hide_render=k>=.999;BKO.data.vertices.foreach_set('co',blanket_geo(min(1,k)).reshape(-1));BKO.data.update()
