exec(open("keys.py").read())
PINKC='#ff5c9a';PNK=knitm('pnk',c=PINKC);GRC='#4fae3c';GRNK=knitm('grnk',c=GRC);WHH=furmat('whh','#c9c4d6','#ffffff',.5);HATM=mat('hatm','#ff2f7e',.9,sheen=.6,bump=.25,scale=300)
def wbrim(par,z=0):   # mum's pink felt hat
    e=empty('mh',(0,0,z),par);lathe('mh',spl([(.215,.028),(.217,.034),(.16,.040),(.108,.050),(.104,.090),(.092,.132),(.05,.150),(0,.146)],6),HATM,(0,0,0),e,72).scale=(1,1.08,1);lathe('mr',[(.1085,.054),(.1045,.084)],mat('mrib','#fff0d8',.6),(0,0,0),e,72).scale=(1,1.08,1);return e
def mumhead(par,at):
    p=empty('hp',at,par);ball('sc',(.080,.097,.112),(0,0,0),skin,p);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.050,skin,p)
    for a in(-1,1):o=ball('er',(.012,.022,.034),(a*.083,.008,-.012),skin,p,20);o.rotation_euler=(0,0,a*.35);ball('ear',(.008,.008,.008),(a*.096,.004,-.052),mat('pearl','#fff7ea',.18,coat=1),p,16)
    ball('nose',(.014,.022,.020),(0,.100,-.016),skin,p,20)
    fur('mc',[((0,-.012,.006),(.096,.104,.108))],9000,.070,lambda q:(q-np.array((0,-.01,.02)))/np.linalg.norm(q-np.array((0,-.01,.02)))+np.array((.3*math.sin(q[2]*60),.3*math.cos(q[0]*60),-.6)),WHH,p,5,.55,.022,.85,420,.0008,.45,lambda P:(P[:,1]<.055+.5*P[:,2])&(P[:,2]>-.092));p['hat']=1;h=wbrim(p,.028);h.rotation_euler=(-.10,.05,0);return p
CREAM=dict(P=mat('icP','#ff6fa0',.5,bump=.5,scale=70,coat=.15),Y=mat('icY','#ffd84a',.5,bump=.5,scale=70,coat=.15),G=mat('icG','#6fcf52',.45,bump=.45,scale=70,coat=.25))
WAF=img('wafm','waffle.png',.8);PINE=wood_('pine','#e8b878',3,.5,.25)
def scoop(par,k,bite=None,melt=0):
    m=CREAM[k];n=ord(k)
    def f(d):
        q=V(d);r=1+.07*nz.noise(q*3.1+V((n,0,0)))+.035*nz.noise(q*9+V((0,n,0)));x,y,z=d[0]*.034*r,d[1]*.034*r,d[2]*.033*r
        if d[2]<-.35:x*=1.12+.08*math.sin(9*math.atan2(d[1],d[0])+n);y*=1.12+.08*math.sin(9*math.atan2(d[1],d[0])+n);z*=.75
        if bite:
            b=V(bite);p=V((x,y,z));w=(p-b).length
            if w<.026:p=b+(p-b).normalized()*.026 if w>1e-5 else p;x,y,z=p
        if melt:z*=1-.30*melt;x*=1+.10*melt;y*=1+.10*melt
        return(x,y,z)
    return ball('sc'+k,1,(0,0,-.009),m,par,96,f)
class Cones:   # a little wooden stand with three ice creams: hers, his and mine
    def __init__(s,par,loc,k=1.0,rz=0):
        s.P=empty('cones',loc,par);s.P.scale=(k,)*3;s.P.rotation_euler=(0,0,rz);box('ct',(.300,.085,.014),(0,0,.092),PINE,s.P,.005);[box('cl',(.014,.080,.092),(q*.138,0,.046),PINE,s.P,.004) for q in(-1,1)];box('cb',(.300,.085,.010),(0,0,.005),PINE,s.P,.004)
        s.I={};s.F=[]
        for i,(c,x) in enumerate(zip('PYG',(-.092,0,.092))):
            e=empty('co',(x,0,0),s.P);lathe('cn',[(.0015,.022),(.0285,.152),(.0265,.152),(.0,.10)],WAF,(0,0,0),e,40);g=quad('dummy',.001,.001,WAF,e);s.I[c]=e
            me=[o for o in e.children if o.name.startswith('cn')][0].data;uv=me.uv_layers.new();[setattr(uv.data[l.index],'uv',(math.atan2(me.vertices[l.vertex_index].co.y,me.vertices[l.vertex_index].co.x)/pi*1.5,me.vertices[l.vertex_index].co.z*14)) for l in me.loops]
            f=empty('fl',(0,0,.190),e);tube('fs',[(0,0,-.02),(0,0,.02),(0,0,.072)],.0016,mat('stk','#e8c890',.7),f);q=grid('fp',lambda u,v:(.002+.070*u,.004*math.sin(u*5),.040+.030*v),10,3,img('flag%d'%i,'f%d.png'%i,.9) if 'flag%d'%i not in bpy.data.materials else bpy.data.materials['flag%d'%i],f);s.F.append(f)
        s.v={}
        for c,bt in(('P',(-.020,-.020,.024)),('Y',(.016,-.022,.026)),('G',None)):
            a=empty('full',(0,0,.176),s.I[c]);scoop(a,c);b=empty('bit',(0,0,.176),s.I[c]);scoop(b,c,bt,0);s.v[c]=(a,b)
        b=s.v['G'][1];tree(b,True);[bpy.data.objects.remove(o) for o in list(b.children)];scoop(b,'G',None,1).location=(0,0,-.004)
        W=[((.000,-.036,-.012),(.0,-.027,-.072),.0085,.0060),((-.022,-.029,-.010),(-.019,-.022,-.050),.0075,.0055),((.024,-.027,-.010),(.019,-.021,-.062),.0078,.0052),((-.033,-.004,-.012),(-.026,-.004,-.046),.0075,.006),((.034,-.002,-.012),(.027,-.003,-.040),.0078,.006)];sdfmesh('dr',W,.004,CREAM['G'],b,.0018)
        ball('pu',1,(0,-.004,-.0755),CREAM['G'],b,40,lambda d:(d[0]*.044*(1+.16*math.sin(3*math.atan2(d[1],d[0])+1)),d[1]*.034,d[2]*.0045));s.drip=ball('dp',(.0055,.0055,.0085),(.0,-.030,-.07),CREAM['G'],b,18)
        s.smear=ball('sm',1,(0,0,.151),CREAM['G'],s.I['G'],32,lambda d:(d[0]*.0255,d[1]*.0255,d[2]*.004+.0025*math.sin(d[0]*7)));s.set()
    def set(s,P=1,Y=1,G=1,flags=True,drip=None):   # 0 full, 1 eaten / melted, 2 gone
        for c,q in zip('PYG',(P,Y,G)):tree(s.v[c][0],q==0);tree(s.v[c][1],q==1)
        s.smear.hide_render=G!=2;[tree(f,flags) for f in s.F];s.drip.hide_render=drip is None
        if drip is not None:s.drip.location=(0,-.031,-.066-drip)
def sky(par,png,w,h,loc,e=1.0,rz=0):
    q=quad('sky',w,h,screenm(png,e),par);q.location=loc;q.rotation_euler=(0,0,rz);[setattr(q,a_,False) for a_ in('visible_diffuse','visible_glossy','visible_shadow')];return q
def blades(par,n,x0,x1,y0,y1,z,h0,h1,m,seed,wd):
    r=np.random.default_rng(seed);x=r.uniform(x0,x1,n);y=r.uniform(y0,y1,n);h=r.uniform(h0,h1,n);a=r.uniform(0,6.28,n);b=h*r.uniform(.2,.85,n);X=np.zeros((n,4,3))
    for k in range(4):u=k/3;X[:,k]=np.stack([x+np.cos(a)*b*u*u,y+np.sin(a)*b*u*u,z+h*u*(1-.25*u*b/h)],1)
    return strandsob(X,wd*np.array([1,.95,.7,.15]),m,par)
# ================================================================== A: PISA
CA=setcol('A');A=empty('A_');SKD=sky(A,'sky_day.png',90,90,(0,55,-4),1.0);SKS=sky(A,'sky_sun.png',90,60,(0,54.9,-3),1.05)
MAR=mat('marb','#f4ead6',.6,bump=.5,scale=7,c2='#dccdb0');MAS=mat('marbs','#a58f74',.9)
TW=empty('tower',(0,0,0),A);TLEAN=math.radians(6.5)
def tower():   # eight storeys of real arches and columns
    v=[];f=[];sv=[];sf=[]
    def ring(prof,n=96,V_=v,F_=f):
        o=len(V_);[V_.append((r*math.cos(2*pi*j/n),r*math.sin(2*pi*j/n),z)) for r,z in prof for j in range(n)];[F_.append((o+i*n+j,o+i*n+(j+1)%n,o+(i+1)*n+(j+1)%n,o+(i+1)*n+j)) for i in range(len(prof)-1) for j in range(n)]
    def arcade(R,z0,h,n,cr):
        w=pi*R/n*.80;hc=h*.60;zt=z0+h;K=10
        for i in range(n):
            a0=2*pi*i/n;P=lambda x,z,r=R,a0=a0:(r*math.cos(a0+x/R),r*math.sin(a0+x/R),z)
            for r_ in(R,):   # wall over the arch
                o=len(v);bw=pi*R/n
                xs=[-bw]+[-w*math.cos(pi*k/K) for k in range(K+1)]+[bw];zs=[z0+hc]+[z0+hc+w*math.sin(pi*k/K) for k in range(K+1)]+[z0+hc]
                for x,z in zip(xs,zs):v.append(P(x,z));v.append(P(x,zt));v.append(P(x,z,R-.10))
                for k in range(len(xs)-1):f.append((o+3*k,o+3*k+3,o+3*k+4,o+3*k+1));f.append((o+3*k+2,o+3*k+5,o+3*k+3,o+3*k))
            a=a0+pi/n;c=((R-.03)*math.cos(a),(R-.03)*math.sin(a))
            for (r1,r2,zA,zB) in((cr,cr*.88,z0+.03,z0+hc-.05),(cr*.95,cr*1.7,z0+hc-.05,z0+hc),(cr*1.6,cr*1.2,z0,z0+.03)):
                o=len(v);N=10;[v.append((c[0]+r*math.cos(2*pi*j/N),c[1]+r*math.sin(2*pi*j/N),z)) for r,z in((r1,zA),(r2,zB)) for j in range(N)];f.extend([(o+j,o+(j+1)%N,o+N+(j+1)%N,o+N+j) for j in range(N)])
    def cornice(R,z):ring([(R-.25,z-.02),(R+.02,z-.02),(R+.06,z+.02),(R+.06,z+.055),(R-.25,z+.06)])
    ring([(1.02,0),(1.02,1.28)]);arcade(1.05,.0,1.30,16,.045);cornice(1.05,1.32);z=1.38
    for k in range(6):ring([(.80,z),(.80,z+.84)],V_=sv,F_=sf);arcade(1.0,z,.80,30,.026);cornice(1.0,z+.82);z+=.88
    ring([(.74,z),(.74,z+.95)],V_=sv,F_=sf);arcade(.80,z,.95,8,.05);cornice(.80,z+.97)
    mesh('tw',v,f,MAR,TW,False);mesh('tws',sv,sf,mat('marc','#cbb696',.9),TW)
    for z_ in np.arange(1.55,6.6,.88):
        for a in(-1.9,-1.2,-.5):o=box('dr',(.16,.04,.44),(.80*math.cos(a),.80*math.sin(a),z_+.24),MAS,TW,0);o.rotation_euler=(0,0,a+pi/2)
tower()
def puttower(x,y,k=1.0):TW.location=(x,y,0);TW.scale=(k,)*3;TW.rotation_euler=(0,-TLEAN,0)
LAWN=quad('lawn',120,70,mat('lawnm','#57a62e',.95,bump=.6,scale=3,c2='#74c03c'),A,True);LAWN.location=(0,35,0);blades(A,60000,-5,5,.3,9,0,.06,.13,furmat('bl1','#2f7a1e','#a4dc50',.7),1,.005)
box('path',(120,1.6,.01),(0,20,.006),mat('path','#e8d8b0',.9),A,0)
# the cathedral, far away, and umbrella pines
CT=empty('cath',(-7.5,26,0),A);box('c1',(9,4,3.4),(0,0,1.7),MAR,CT,0);box('c2',(9,2.2,1.6),(0,0,4.1),MAR,CT,0);mesh('c3',[(-4.5,-1.2,4.9),(4.5,-1.2,4.9),(-4.5,1.2,4.9),(4.5,1.2,4.9),(-4.5,0,5.6),(4.5,0,5.6)],[(0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5)],mat('leadr','#8a90a8',.7),CT,False);[box('cs',(9.02,.02,.10),(0,-2.01,z),mat('cst','#8a8fa0',.8),CT,0) for z in(.8,1.6,2.4,3.1)]
for i in range(11):
    for z,w in((.4,.34),):o=box('ca',(.42,.04,1.5),(-4.0+.8*i,-2.02,.95),MAS,CT,0)
GCP=('#1f6a2c','#2f8a3a','#174f22','#4aa048')
def pine(x,y,s):
    tube('pt',[(x,y,0),(x+.10*s,y,1.3*s),(x-.05*s,y,2.6*s)],.10*s,mat('bark','#7a4a2c',.9),A,rad=[1.3,1,.8]);ball('pc',(1.5*s,1.3*s,.50*s),(x,y,2.95*s),mat('pin','#1a5526',1),A,24);leaves('pl',[((x,y,2.95*s),(1.6*s,1.4*s,.56*s))],9000,.10*s,GCP,A,int(x*7+99))
def cypress(x,y,s,par=None):ball('cy',(.30*s,.30*s,1.7*s),(x,y,1.7*s),mat('pin','#1a5526',1),par or A,20);leaves('cl',[((x,y,1.7*s),(.33*s,.33*s,1.75*s))],5000,.08*s,GCP,par or A,int(x*5+60))
pine(-4.6,17,1.0);pine(-9.5,30,1.5);pine(8.5,24,1.4);[cypress(x,y,s) for x,y,s in((-2.9,22,1.0),(-1.9,23,1.15),(6.6,19,1.1),(11,28,1.4))]
box('pav',(30,4.2,.02),(0,-2.25,-.005),mat('pavm','#e2cfae',.8,bump=.3,scale=9,c2='#d2bb95'),A,0);STO=boxm('stom','stone.png',None,1.2,1.2,.9);WL=box('wall',(9,.46,.72),(0,.10,.36),STO,A,.02);box('wtop',(9,.56,.08),(0,.10,.76),mat('wtm','#e6dac2',.8,bump=.5,scale=14,c2='#cfc0a2'),A,.015)
CNA=Cones(A,(-.02,-.06,.80),1.0)
MUM=Man(A,PNK,mumhead);SKM=mat('skm','#3a4fb8',.9,sheen=.3,bump=.25,scale=300);MSK=loftb('msk',[(-.62,.30,.25,0),(-.40,.27,.22,0),(-.15,.225,.18,0),(.0,.19,.155,0)],SKM,MUM.P,.86,.07);[tube('ml',[(q*.085,0,-.55),(q*.085,0,-.75),(q*.085,0,-.90)],.04,mat('tights','#5a2a6a',.8),MUM.P) for q in(-1,1)];MHP=ball('mhp',(.205,.16,.10),(0,.0,.02),SKM,MUM.P,36)
ME=Man(A,GRNK,ehead);JEA=mat('jean','#3b62b0',.9,sheen=.3,bump=.3,scale=400);ball('ehp',(.20,.16,.10),(0,.0,.02),JEA,ME.P,36)
PHA,SCA=phone(['cam'],A)
HME=hand(A,'flat',GRC,'#3a8a2c',1,1.25);HGR=hand(A,'pinch',GRC,'#3a8a2c',1,1.25);HMU=hand(A,'pinch',PINKC,'#e0407e',-1,1.25)
# ================================================================== B: THE PLANE (x=30), our row: seat centres at x = -.52, 0, .52, window on the right; cabin looks towards +y
CB=setcol('B');B=empty('B_',(30,0,0));SEA=boxm('seam_','seat.png',None,.34,.34,.9);PAN=mat('pan','#f3efe6',.5,coat=.2);ORH=mat('orh','#ff9a2e',.85,sheen=.3,bump=.2,scale=300);GRYP=mat('gryp','#3a4450',.5,coat=.2)
def seat(x,y):
    e=empty('seat',(x,y,0),B);cush('bk',.47,.13,.66,(0,-.02,.74),(-.10,0,0),.05,SEA,e,.008);cush('hr',.40,.15,.20,(0,-.05,1.05),(-.10,0,0),.04,SEA,e,.006);grid('hc',lambda u,v:(-.17+.34*u,(lambda a:-.055+.088*math.cos(a))(pi*v),1.045+.0+(.105*abs(math.sin(pi*v))**.5)),12,20,ORH,e).rotation_euler=(-.0,0,0);cush('ss',.47,.46,.14,(0,.24,.43),(.04,0,0),.05,SEA,e,.01);box('ar',(.05,.38,.035),(.26,.17,.62),GRYP,e,.012);box('ar',(.05,.38,.035),(-.26,.17,.62),GRYP,e,.012);box('lg',(.44,.30,.06),(0,.12,.30),GRYP,e,.01);return e
SEATS=[seat(x,y) for y in(0,.84,1.68,2.52) for x in(-.52,0,.52)]+[seat(x,y) for y in(0,.84,1.68,2.52) for x in(-1.55,-2.07)]
SKA=sky(B,'sky_air.png',9,9,(4.2,1.4,-3.3),1.25,-pi/2);SKA2=sky(B,'sky_air.png',9,9,(4.2,10.4,-3.3),1.25,-pi/2)
# side wall with oval windows
def wallwin():
    ys=[.34+.52*k for k in range(-4,8)];z0,z1=.86,1.24;v=[];f=[];N=40
    def X(z):return .86-.16*max(0,(z-1.0))**2-.05*max(0,.7-z)
    for y in ys:
        P=[]
        for k in range(N):a=2*pi*k/N;c,s=math.cos(a),math.sin(a);P.append((y+.125*math.copysign(abs(c)**.72,c),(z0+z1)/2+.19*math.copysign(abs(s)**.72,s)))
        Q=[]
        for k in range(N):a=2*pi*k/N;c,s=math.cos(a),math.sin(a);m=max(abs(c),abs(s));Q.append((y+.26*c/m,(z0+z1)/2+.32*s/m))
        o=len(v);v+=[(X(z),yy,z) for yy,z in P]+[(X(z),yy,z) for yy,z in Q]+[(X(z)+.07,yy*.92+y*.08,z) for yy,z in P];f+=[(o+k,o+(k+1)%N,o+N+(k+1)%N,o+N+k) for k in range(N)]+[(o+2*N+k,o+2*N+(k+1)%N,o+(k+1)%N,o+k) for k in range(N)]
    mesh('ww',v,f,PAN,B);ya,yb=ys[0]-.26,ys[-1]+.26;grid('w1',lambda u,w:(X(0+.73*w),ya+(yb-ya)*u,.73*w),2,8,PAN,B);grid('w2',lambda u,w:(X(1.37+.75*w),ya+(yb-ya)*u,1.37+.75*w),2,8,PAN,B)
    for y in ys:tube('wr',[(X((z0+z1)/2+.20*math.sin(a))-.004,y+.135*math.copysign(abs(math.cos(a))**.72,math.cos(a)),(z0+z1)/2+.20*math.copysign(abs(math.sin(a))**.72,math.sin(a))) for a in np.linspace(0,2*pi,41)[:-1]],.008,mat('wrm_','#d8d2c4',.4,coat=.3),B,cyc=True)
wallwin();box('ceil',(4,7,.05),(-1,1.5,2.16),PAN,B,0);cush('bin',.62,6.6,.34,(.42,1.5,1.90),(0,0,0),.05,mat('binm','#fffaf0',.35,coat=.4),B,.004);cush('bin2',.62,6.6,.34,(-2.0,1.5,1.90),(0,0,0),.05,mat('binm','#fffaf0'),B,.004);quad('flb',5,8,mat('carp','#2a3a6a',.95),B,True).location=(-1,1.5,0);box('wl2',(.05,7,2.2),(-2.42,1.5,1.1),PAN,B,0);box('bulk',(4,.05,2.2),(-.8,3.6,1.1),PAN,B,0);box('lts',(.10,6.4,.02),(.06,1.5,2.05),emi('ltsm','#ffe9c4',5),B,0)
MUB=Man(B,PNK,mumhead);MEB=Man(B,GRNK,ehead)
PILB=[cush('pl',.40,.34,.12,(.52,.22,.56+.095*i),(0,.02*(-1)**i,.10*(-1)**i),.04,mat('pil%d'%i,('#fff4e2','#8ad4d8','#ffd27a')[i],.9,sheen=.5),B,.02) for i in range(3)]
BELT=empty('belt',(.52,.22,.80),B);_bl=mat('bltm','#ff9a2e',.6,bump=.4,scale=300);HB1=hand(B,'pinch',PINKC,'#e0407e',1,1.15);HB2=hand(B,'pinch',PINKC,'#e0407e',-1,1.15)
def strap(s):return grid('strp',lambda u,v:(s*(.018+.20*u),.142*math.cos(min(1,u*1.05)*pi/2)**.55+.004,.070+.036*(v-.5)-.10*max(0,u-.45)),20,3,_bl,BELT)
ST1,ST2=strap(-1),strap(1);BUK=box('buk',(.062,.012,.048),(0,.150,.070),chrome,BELT,.004);box('bu2',(.026,.006,.022),(0,.158,.070),mat('bu2','#d8203a',.3,coat=.4),BELT,.003)
# ================================================================== C: THE BEACH (x=60), beach huts behind, the sea is behind the camera
CC=setcol('C');C=empty('C_',(60,0,0));sky(C,'sky_be.png',60,60,(0,38,-4),1.05);SND=mat('sand','#f7dca4',.95,bump=.5,scale=160,c2='#eac07e');grid('snd',lambda u,v:(-14+28*u,-3+24*v,.05*nz.noise(V((u*26,v*22,2)))+.012*nz.noise(V((u*120,v*100,5)))-.02),220,180,SND,C)
HUT=(('#ff5a5a','#fff6e4'),('#ffc02e','#fff6e4'),('#22b8b0','#fff6e4'),('#ff8ab8','#fff6e4'),('#4a7ae8','#fff6e4'),('#8ac63a','#fff6e4'),('#ff8a2e','#fff6e4'))
for i,(a_,b_) in enumerate(HUT):
    x=-5.55+1.85*i;h=empty('hut',(x,6.6,0),C);v1,v2=mat('hu'+a_,a_,.6,coat=.2),mat('hu'+b_,b_,.6,coat=.2)
    for j in range(10):xx=-.675+.15*j;zz=2.0+(.75-abs(xx))*.75;box('hp',(.148,.05,zz),(xx,0,zz/2),(v1,v2)[j%2],h,.004)
    box('hb',(1.5,1.6,2.0),(0,.83,1.0),v1,h,0);[box('hr',(1.16,1.9,.07),(s*.46,.80,2.33),mat('hro','#fffaf0',.5),h,.01,(0,s*.64,0)) for s in(-1,1)];box('hd',(.62,.05,1.45),(0,-.035,.74),v2,h,.008);box('hd2',(.50,.05,1.30),(0,-.05,.72),v1,h,.008);ball('hk',.03,(.18,-.09,.75),brass,h,14);box('hs',(1.7,.8,.10),(0,-.3,.05),PINE,h,.01)
LOU=empty('lou',(0,0,0),C);TOW=img('tow','strip.png',.95,sheen=.4);WHT=mat('wht','#fffaf0',.4,coat=.3)
LPR=CubicSpline([0,.30,.50,.75,1.0],[(-.95,.34),(-.30,.33),(.02,.34),(.28,.58),(.46,.88)])
grid('ls',lambda u,v:((u-.5)*.60,LPR(v)[0],LPR(v)[1]+.012*math.cos((u-.5)*pi)),12,60,WHT,LOU);grid('lt',lambda u,v:((u-.5)*.50,LPR(v*.92+.04)[0]-.006,LPR(v*.92+.04)[1]+.030+.004*math.sin(v*40)),16,60,TOW,LOU,lambda u,v:(u,v*2));[tube('ll',[(s*.27,y,.33),(s*.27,y,.16),(s*.29,y,0)],.022,WHT,LOU) for s in(-1,1) for y in(-.88,.10)];[tube('le',[tuple(V((s*.31,*LPR(v)))) for v in np.linspace(0,1,14)],.022,WHT,LOU) for s in(-1,1)];tube('lf',[(-.31,-.95,.34),(0,-.95,.34),(.31,-.95,.34)],.022,WHT,LOU)
PAR=empty('par',(-.72,.55,0),C);tube('pp',[(0,0,0),(0,0,1.0),(0,0,2.05)],.022,WHT,PAR)
for k in range(12):
    def pf(u,v,k=k):a=2*pi*(k+u)/12;r=1.25*v;return(r*math.cos(a),r*math.sin(a),2.06-.34*v**1.8-.035*math.sin(pi*u)*v)
    grid('pg',pf,8,12,mat('pc%d'%(k%2),('#ff4f6a','#fff4e0')[k%2],.8,sheen=.3),PAR)
PAR.rotation_euler=(.10,.10,0)
CRT=empty('crt',(.475,-.30,0),C);[box('cr',(.44,.02,.085),(0,y,.06+.11*i),PINE,CRT,.004) for y in(-.17,.17) for i in range(3)];[box('cr2',(.02,.34,.085),(x,0,.06+.11*i),PINE,CRT,.004) for x in(-.21,.21) for i in range(3)];box('crt_',(.46,.38,.02),(0,0,.335),mat('crtt','#22b8b0',.5,coat=.3),CRT,.005)
CNC=Cones(CRT,(0,-.06,.345),1.15);BAL=empty('bal',(-.80,-.62,.15),C)
for k in range(6):grid('bl',lambda u,v,k=k:(.15*math.sin(pi*v)*math.cos(2*pi*(k+u)/6),.15*math.sin(pi*v)*math.sin(2*pi*(k+u)/6),.15*math.cos(pi*v)),8,20,mat('bb%d'%(k%3),('#ffc02e','#fffaf0','#4a7ae8')[k%3],.25,coat=.7),BAL)
HCC=hand(C,'pinch',PINKC,'#e0407e',-1,1.1);CUF=[o for o in HCC.children_recursive if o.name.startswith(('sv','cu'))];[bpy.data.objects.remove(o) for o in CUF];tube('bare',[(.14,0,-.006),(.30,.0,-.02),(.60,.02,-.06)],.030,skin,[o for o in HCC.children][0],rad=[.75,1.0,1.25])
# ================================================================== D: THE PYRAMIDS (x=90)
CD=setcol('D');D=empty('D_',(90,0,0));sky(D,'sky_eg.png',200,120,(0,120,-10),1.05);DUN=mat('dun','#f0bd6c',.95,bump=.35,scale=40,c2='#e2a552');grid('dn',lambda u,v:(-70+140*u,-3+110*v,.9*nz.noise(V((u*7,v*6,3)))*min(1,v*7)+.05*math.sin(u*260+6*math.sin(v*30))*min(1,v*9)-.15),200,200,DUN,D)
PYR=boxm('pyrm','pyr.png',None,4.4,4.4,.95)
def pyra(x,y,s,rz=.35):
    v=[];f=[];n=34
    for k in range(n):
        w=s*(1-k/n);w2=w;z0=s*.64*2*k/n*.98;z1=z0+s*.64*2/n*.98;o=len(v);[v.append((a*w,b*w,z)) for z in(z0,z1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];f+=[(o,o+1,o+5,o+4),(o+1,o+2,o+6,o+5),(o+2,o+3,o+7,o+6),(o+3,o,o+4,o+7),(o+4,o+5,o+6,o+7)]
    o=mesh('py',v,f,PYR,D,False);o.location=(x,y,-.3);o.rotation_euler=(0,0,rz)
pyra(-4.6,46,9.5,.50);pyra(-17,66,8.5,.45)
BLK=box('blk',(2.6,1.0,.56),(0,.10,.28),boxm('blkm','stone.png',None,2.4,2.4,.95),D,.03);BLK.data.materials[0]=mat('sst','#e2b878',.95,bump=.9,scale=9,c2='#c9964e');box('blk2',(1.5,.9,.5),(-1.9,1.1,.15),BLK.data.materials[0],D,.04,(0,.06,.3))
CND=Cones(D,(.30,-.22,.56),1.12)
# the camel: only the neck and the head look into the picture, chewing
CAM=empty('camel',(0,0,0),D);CFU=furmat('cfu','#a87238','#ecc488',.7);CSK=mat('csk','#b98a5a',.85,bump=.3,scale=90);CH=empty('ch',(0,0,0),CAM)   # head looks to -x
_c=[((.02,0,.0),(.135,.085,.095)),((-.13,0,-.035),(.12,.066,.070)),((-.235,0,-.055),(.075,.060,.062))];under(CH,_c,CSK,.985);fur('ch1',_c,16000,.014,(1,0,-.1),CFU,CH,41,.25,.002,.5,None,.0006,.1,lambda P:np.hypot(P[:,0]-.0,P[:,2]-.040)>.026)
JAW=empty('jaw',(.0,0,-.07),CH);_j=[((-.12,0,-.022),(.13,.046,.032)),((-.225,0,-.022),(.050,.046,.030))];under(JAW,_j,CSK,.985);fur('ch2',_j,5000,.011,(1,0,-.1),CFU,JAW,42,.25,.002,.5,None,.0006,.1)
for s in(-1,1):
    ball('ey',(.024,.014,.021),(.0,s*.074,.040),mat('ceye','#120a08',.05,coat=1),CH,24);o=ball('el',1,(.0,s*.073,.045),CSK,CH,28,lambda d:(d[0]*.032,d[1]*.018,max(.001,d[2])*.026+.004));o.rotation_euler=(s*-.15,0,0);strands('lash',[[(-.030+.0055*i,s*.086,.046-.004*abs(i-5)*.3),(-.036+.0062*i,s*.104,.045),(-.042+.0070*i,s*.118,.052)] for i in range(12)],.0016,blk,CH);o=ball('ca',(.014,.028,.050),(.085,s*.080,.090),CFU and CSK,CH,20);o.rotation_euler=(s*-.9,.3,0);fur('caf',[((.085,s*.090,.095),(.022,.030,.046))],1600,.014,(0,s*.3,1),CFU,CH,50+s,.4,.002,.5,None,.0006,.0)
    o=ball('no',(.019,.006,.007),(-.285,s*.034,-.030),mat('cno','#3a2014',.9),CH,16);o.rotation_euler=(0,.6,s*.5)
fur('tuft',[((.075,0,.085),(.055,.050,.035))],2600,.045,(.6,0,.8),CFU,CH,60,.6,.01,.7,None,.0007,.2)
NKP=[(.10,0,-.03),(.24,0,-.20),(.34,0,-.52),(.52,0,-.90)];_n=CubicSpline(np.linspace(0,1,4),np.array(NKP));_ne=[(tuple(_n(u)),(.085+.05*u,.072+.04*u,.085+.05*u)) for u in np.linspace(0,1,11)];under(CH,_ne,CSK,.97);fur('nf',_ne,22000,.026,(.3,0,-1),CFU,CH,43,.35,.004,.6,None,.0007,.25);fur('nb',[(tuple(_n(u)+np.array((-.06-.03*u,0,-.03))),(.03,.03,.06)) for u in np.linspace(.15,.8,7)],6000,.06,(-.4,0,-1),CFU,CH,44,.5,.01,.7,None,.0008,.3)
RD=mat('hred','#d8203a',.8,sheen=.4);tube('hl1',[(-.155+.072*0,.070*math.cos(a),-.040+.080*math.sin(a)) for a in np.linspace(0,2*pi,21)[:-1]],.008,RD,CH,cyc=True);[tube('hl2',[(-.155,s*.070,-.02),(-.02,s*.096,-.01),(.10,s*.090,.03)],.008,RD,CH) for s in(-1,1)]
for k in range(9):s=-1;u=k/8;p=V((-.155+.25*u,-.080-.022*math.sin(pi*u),-.030+.02*u));ball('tas',(.012,.012,.012),tuple(p),mat('ts%d'%(k%3),('#ffc02e','#22b8b0','#ff5c9a')[k%3],.6),CH,12)
# ================================================================== E: MY BED (x=120), I lie with my back to us, the photos hang on the wall behind it
CE=setcol('E');E_=empty('E_',(120,0,0));grid('ew',lambda u,v:(-2.4+4.8*u,.62,3.0*v),2,2,img('ewm','wallp.png',.9),E_,lambda u,v:(4.8*u/.62,3.0*v/.62));quad('ef',5,5,mat('rugE','#e0607a',.95),E_,True).location=(0,-1.5,0)
BEDW=wood_('bedw','#8a4a22',1.5,.4,.4);box('mt',(2.3,1.02,.24),(0,.08,.40),mat('matt','#fff4e6',.9),E_,.05);box('hb',(.06,1.10,1.02),(-1.19,.08,.51),BEDW,E_,.02);box('fb',(.06,1.10,.62),(1.19,.08,.31),BEDW,E_,.02);box('br',(2.3,.05,.20),(0,-.46,.30),BEDW,E_,.01)
PLM=mat('plm','#ffe6ef',.9,sheen=.4);PLW=cush('pw',.52,.60,.17,(-.84,.08,.585),(0,-.16,0),.05,PLM,E_,.03);PLW2=cush('pw2',.20,.66,.44,(-1.06,.10,.74),(0,-.18,0),.05,mat('plm2','#ff9a5a',.9,sheen=.4),E_,.02)
DVM=img('dvm','duv.png',.92,sheen=.35)
def duvet(u,v):   # u along the bed, v from the front edge up and over
    x=-.60+1.80*u;y=-.56+1.10*v;hump=.19*math.exp(-((y-.05)/.27)**2)*(1-.25*u);z=.56+hump+.012*nz.noise(V((x*5,y*5,1)))+.022*nz.noise(V((x*2.3,y*3,4)))-.5*max(0,-.44-y)**.8*.75
    if v<.16:z=.56-(.16-v)/.16*.34+.02*math.sin(u*30)*(.16-v)*4;y=-.515-.03*math.sin(u*21)
    return(x,y,z)
DVT=grid('dv',duvet,120,70,DVM,E_,lambda u,v:(u*2.2,v*1.7));tube('dve',[(x-.30,y,z) for x,y,z in((-.30,-.52,.38),(-.31,-.45,.57),(-.33,-.18,.72),(-.33,.06,.79),(-.32,.30,.70),(-.31,.52,.58))],.030,mat('dvw','#fff4f8',.9),E_)
MEE=Man(E_,GRNK,ehead);ball('ehp',(.20,.16,.10),(0,.0,.02),JEA,MEE.P,36)
NS=empty('ns',(1.58,.18,0),E_);box('nt',(.46,.46,.04),(0,0,.60),BEDW,NS,.008);box('nb',(.42,.42,.56),(0,0,.30),BEDW,NS,.01);LMB=empty('lmb',(.06,.08,.62),NS);ball('lb',(.085,.085,.085),(0,0,.085),mat('lbm','#22b8b0',.15,coat=.9),LMB,40);LSH=lathe('ls',[(.10,.40),(.165,.20)],mat('lsh','#ffdf9a',.8,emit=1.4),(0,0,0),LMB,56)
# clock with big digits
CLKM=[screenm('ck%d.png'%i,2.2) for i in range(3)];CLK=empty('clk',(-.62,-.72,.0),E_)
# the string and the photos
SG=lambda x:1.66-.10*(1-(x/1.15)**2);tube('sg',[(x,.60,SG(x)) for x in np.linspace(-1.15,1.15,15)],.0035,mat('sgm','#fff6e0',.8),E_);PHX=(-.86,-.43,0,.43,.86);PHO=[]
for i,x in enumerate(PHX):
    e=empty('ph',(x,.598,SG(x)),E_);e.rotation_euler=(0,(.06,-.05,.03,-.07,.05)[i],0);box('pb',(.33,.004,.40),(0,.0,-.215),mat('phw','#fffdf6',.5,coat=.2),e,0);q=quad('pq',.29,.29,img('phm%d'%i,'ph%d.png'%i,.35),e);q.location=(0,-.0032,-.345);B_(q.data.materials[0],'Coat Weight').default_value=.3;box('pg',(.022,.022,.075),(0,-.008,-.012),PINE,e,.003);PHO.append(e)
# ================================================================== P: phones (x=150): on my bed linen | on my desk at work
CP=setcol('P');PP=empty('P_',(150,0,0));PB1=quad('pbl',2,2,DVM,PP,True);PB2=quad('pb2',2,2,mat('deskw','#ffcf9a',.45,coat=.2),PP,True)
PH,SCR=phone(KEYS+['l0','l1','m1','m2','m3','w1','w2'],PP);PH.location=(0,0,.004)
OFF=empty('off',(0,0,0),PP);KBD=empty('kbd',(.0,.175,0),OFF);box('kb',(.44,.13,.012),(0,0,.006),mat('kbm','#f4f0ea',.5),KBD,.004);[box('ky',(.0265,.022,.006),(-.195+.030*i+.006*j,.042-.027*j,.014),mat('kyc','#ffffff' if (i*j)%7 else '#ff9a5a',.5,coat=.2),KBD,.002) for j in range(4) for i in range(14)];MGO=empty('mgo',(.105,-.075,0),OFF);lathe('mg',spl([(0,0),(.036,0),(.040,.006),(.040,.088),(.036,.088),(.034,.02),(0,.016)],4),mat('mgm','#22b8b0',.15,coat=.9),(0,0,0),MGO,44);lathe('mc',[(0,.074),(.035,.074)],mat('cof','#5a3016',.2,coat=.6),(0,0,0),MGO,40);tube('mh',[(.038,0,.07),(.068,0,.066),(.066,0,.03),(.038,0,.024)],.006,mat('mgm','#22b8b0'),MGO)
tube('pn',[(-.050,-.06,.006),(-.0505,0,.006),(-.051,.05,.006)],.0045,mat('pnm','#ff4f6a',.3,coat=.5),OFF);box('nb_',(.13,.18,.010),(-.15,.0,.005),mat('nbm','#ffd24a',.7),OFF,.003)
BDT=empty('bdt',(0,0,0),PP);EYM=cush('gl',.10,.07,.02,(.100,.09,.01),(0,0,.5),.02,mat('tiss','#fffaf0',.9),BDT)
col=CA
