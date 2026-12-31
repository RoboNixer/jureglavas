#HELP
#LIGHT
#FURMAT
#FUR
#KNIT
#SLEEVE
#KUV
def recalc(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def ext(n,P,y0,y1,m,parent,bev=0):   # flat shape in xz, from y0 (front) to y1
    k=len(P);v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];return recalc(mesh(n,v,[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],m,parent,False,0,bev))
def merged(n,parts,m,parent,smooth=False):   # [(verts Nx3, faces)] in one mesh
    vs=[];fs=[];b=0
    for v,f in parts:vs.append(np.asarray(v,'f8'));fs+=[tuple(i+b for i in q) for q in f];b+=len(v)
    return mesh(n,np.concatenate(vs).tolist(),fs,m,parent,smooth)
CUBE=(np.array([(a,b,c) for a in(-.5,.5) for b in(-.5,.5) for c in(-.5,.5)]),[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
def decal(png,w,h,parent,loc,rot=(0,0,0),rough=.6,emit=0):
    m=img('dc_'+png,png,rough,True);o=quad('dc',w,h,m,parent);o.location=loc;o.rotation_euler=rot;return o
# ================================================================== A: Gran's wall (metres; sideboard top z=0, wall y=0, viewer towards -y)
CA=setcol('A');A=empty('A')
WAL=img('wall','wall.png',.9,sx=1,sy=1);w_=quad('wl',3.0,3.0,WAL,A);w_.location=(0,0,-1.0)
for l,k in zip(w_.data.uv_layers[0].data,((-.09,0),(9.91,0),(9.91,10),(-.09,10))):l.uv=k
WN=wood_('walnut','#a5622e',5.0,.42,.35);WD=wood_('walnutd','#6b3517',6.0,.45,.3);WL=wood_('limew','#d99a50',9.0,.42,.35);PINE=wood_('pine','#e6ab5c',2.0,.40,.3)
RED=mat('redp','#e2382c',.34,coat=.6,bump=.05,scale=300);CRE=mat('crep','#fff0d2',.42,coat=.4);INN=mat('inn','#1c0d06',.9)
CL=empty('clock',(0,0,0),A)
box('bd',(.190,.108,.160),(0,-.056,.520),WN,CL,.004)
def gz(z):return .128*(.735-z)/.145
DH=.023;D0,D1=.606,.664
ext('g1',[(-.128,.590),(.128,.590),(gz(D0),D0),(-gz(D0),D0)],-.112,-.100,WN,CL);ext('g2',[(-gz(D0),D0),(-DH,D0),(-DH,D1),(-gz(D1),D1)],-.112,-.100,WN,CL);ext('g3',[(DH,D0),(gz(D0),D0),(gz(D1),D1),(DH,D1)],-.112,-.100,WN,CL);ext('g4',[(-gz(D1),D1),(gz(D1),D1),(0,.735)],-.112,-.100,WN,CL)
box('ib',(.12,.004,.09),(0,-.020,.640),INN,CL,0);box('ifl',(.05,.09,.003),(0,-.055,.6045),INN,CL,0)
for a in(-1,1):box('is',(.003,.09,.06),(a*.0245,-.055,.635),INN,CL,0)
for a in(-1,1):box('df',(.0045,.010,.066),(a*.0255,-.116,.634),CRE,CL,.0012)
box('dt',(.0555,.010,.0045),(0,-.116,.6665),CRE,CL,.0012);box('db',(.062,.018,.005),(0,-.119,.6035),CRE,CL,.0012)
# roof
AP,EV=(0,.756),(.162,.574);sl_=math.hypot(EV[0],EV[1]-AP[1]);an_=math.atan2(AP[1]-EV[1],EV[0])
for s in(-1,1):
    c=((AP[0]+s*EV[0])/2,(AP[1]+EV[1])/2);o=box('rf',(sl_,.156,.008),(c[0],-.078,c[1]),WD,CL,.001);o.rotation_euler=(0,s*an_,0)
    R=random.Random(5+s);P=[]
    for r in range(9):
        for k in range(8):
            u=(r+.55)/9;yy=-.152+.0095+.0192*k+(.0096 if r%2 else 0)
            if yy>-.004:continue
            q=CUBE[0]*np.array([sl_/9*1.35,.0180,.0040]);t=.10+R.uniform(-.02,.02);q=np.stack([q[:,0]*math.cos(t)+q[:,2]*math.sin(t),q[:,1],-q[:,0]*math.sin(t)+q[:,2]*math.cos(t)],1);q[:,0]=q[:,0]*1+(u-.5)*sl_;q[:,2]+=.0075+R.uniform(0,.0008)
            a=an_;x=q[:,0]*math.cos(a)+q[:,2]*math.sin(a);z=-q[:,0]*math.sin(a)+q[:,2]*math.cos(a);P.append((np.stack([s*(x+EV[0]/2),q[:,1]+yy,z+c[1]],1),CUBE[1]))
    recalc(merged('sh',P,WD,CL))
    # barge board with scallops
    dx,dz=s*EV[0]/sl_,(EV[1]-AP[1])/sl_;nx,nz=(-dz*s*-1,0) if 0 else (dz*s,-dx*s)
    if nz>0:nx,nz=-nx,-nz
    ed=[];n=8
    for k in range(n*10+1):
        d_=k/(n*10)*sl_;h=.013+.0085*abs(math.sin(pi*k/10))**.7;ed.append((AP[0]+dx*d_+nx*h,AP[1]+dz*d_+nz*h))
    ext('bb',[(AP[0],AP[1]+.004),(s*EV[0],EV[1]+.004)]+ed[::-1],-.160,-.153,CRE,CL)
    for k in range(n):d_=(k+.5)/n*sl_;b_=ball('bbd',.0026,(AP[0]+dx*d_+nx*.012,-.1605,AP[1]+dz*d_+nz*.012),RED,CL,16)
box('rg',(.012,.158,.012),(0,-.079,.760),WD,CL,.003,(0,pi/4,0))
# carved vine leaves
def cleaf(s,loc,rz,m=WL,tx=.0,cup=.24):   # tip points along +z, turned by rz in the picture plane
    LB=[(0,1.0,.40),(1.08,.90,.40),(-1.08,.90,.40),(2.12,.66,.42),(-2.12,.66,.42)];nu,nv=110,22
    def R_(a):return .44+max(l*math.exp(-(abs((a-b+pi)%(2*pi)-pi)/(w_*.95))**1.35) for b,l,w_ in LB)*.60+.020*abs(math.sin(a*11))-.30*math.exp(-((abs(a)-pi)/.16)**2)
    def f(u,v):
        a=2*pi*u-pi;r=v*R_(a);x,z=r*math.sin(a),r*math.cos(a);g=0
        for b,l,w_ in LB:
            px,pz=x*math.cos(b)-z*math.sin(b),x*math.sin(b)+z*math.cos(b)
            if pz>0:g+=math.exp(-(px/.030)**2)*min(1,pz*6)*max(0,1-pz/(l*1.05))+.45*math.exp(-(((pz*7+abs(px)*7)%1-.5)/.16)**2)*math.exp(-(px/.22)**2)*.55
        h=cup*(1-(r/1.05)**2)+.045*math.cos(a*5)*r-.075*min(1.2,g);return(x*s,-h*s,z*s)
    e=empty('lfe',loc,CL);e.rotation_euler=(tx,rz,0);o=grid('leaf',f,nu,nv,m,e);return e
for s in(-1,1):
    cleaf(.050,(s*.112,-.112,.500),s*1.15);cleaf(.044,(s*.104,-.114,.452),s*2.25);cleaf(.036,(s*.074,-.122,.436),s*2.75,WL,0);cleaf(.040,(s*.096,-.120,.556),s*.55)
cleaf(.052,(0,-.122,.438),pi);cleaf(.050,(0,-.166,.776),0);cleaf(.040,(-.036,-.164,.748),-1.0);cleaf(.040,(.036,-.164,.748),1.0)
for k in range(3):ball('bry',.0062,((-.010,.010,0)[k],-.176,(.742,.742,.731)[k]),RED,CL,24)
fk_=decal('folk.png',.186,.150,CL,(0,-.1108,.4445),rough=.45);fk2=decal('folk2.png',.20,.075,CL,(0,-.1128,.597),rough=.45)
# dial and hands
DI=empty('dial',(0,-.112,.516),CL);DI.rotation_euler=(pi/2,0,0);lathe('d1',spl([(0,.010),(.044,.010),(.047,.012),(.051,.013),(.055,.009),(.056,0)],4),WD,(0,0,0),DI,72);lathe('d2',[(0,.0112),(.0445,.0112)],mat('dface','#3a1a0b',.5,coat=.3),(0,0,0),DI,64)
nm=decal('dial.png',.094,.094,CL,(0,-.1238,.516-.047),rough=.5)
def hand(L,w,parent,y):
    e=empty('hd',(0,y,.516),parent);P=[(-w*.35,-L*.16),(-w*.35,L*.30),(-w,L*.42),(-w*1.15,L*.55),(-w*.35,L*.68),(-w*.55,L*.78),(0,L),(w*.55,L*.78),(w*.35,L*.68),(w*1.15,L*.55),(w,L*.42),(w*.35,L*.30),(w*.35,-L*.16)];ext('h',P,-.0012,.0008,CRE,e);return e
HH=hand(.027,.0036,CL,-.1262);HM=hand(.040,.0028,CL,-.1285);o=ball('hc',(.0042,.003,.0042),(0,-.1295,.516),brass,CL,20)
def hands(h):HH.rotation_euler=(0,h/12*2*pi,0);HM.rotation_euler=(0,(h%1)*2*pi,0)
# door
DR=empty('door',(-DH,-.114,0),CL);box('dr',(.044,.0045,.055),(.0225,-.001,.635),RED,DR,.0012);ext('drh',[(.0225+.0085*(16*math.sin(a)**3)/16,.637+.0085*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16) for a in np.linspace(0,2*pi,40)[:-1]],-.0042,-.003,CRE,DR);ball('drk',.0022,(.040,-.0055,.633),brass,DR,16)
def door(a):DR.rotation_euler=(0,0,-a)   # 0 shut, 2 rad wide open
# pendulum, chains, cones
PE=empty('pend',(0,-.030,.500),CL);tube('pr',[(0,0,0),(0,0,-.19)],.0014,WD,PE);pl=cleaf(.034,(0,-.002,-.200),pi,WL);pl.parent=PE;ball('pb',(.010,.004,.010),(0,-.008,-.196),brass,PE,24)
_ln=[];_nl=0
def _link():
    P=[];F=[];U,W_=14,6
    for i in range(U):
        a=2*pi*i/U;cx,cz=.0021*math.cos(a),.0043*math.sin(a);tx,tz=math.cos(a),math.sin(a)
        for j in range(W_):b=2*pi*j/W_;P.append((cx+.00068*math.cos(b)*tx,.00068*math.sin(b),cz+.00068*math.cos(b)*tz));F.append((i*W_+j,((i+1)%U)*W_+j,((i+1)%U)*W_+(j+1)%W_,i*W_+(j+1)%W_))
    return np.array(P),F
LKv,LKf=_link();CHB=mat('chain','#c9a25a',.28,metal=1)
class Chain:
    def __init__(s,x,y,N=86):s.N=N;s.x,s.y=x,y;s.o=merged('chn',[(LKv,LKf)]*N,CHB,CL,True)
    def set(s,z0,z1=.442,sway=0):   # hangs from z1 down to z0
        k=np.arange(s.N);z=z0+.0036+k*.0066;ok=z<z1;c=(k%2)[:,None];P=LKv[None];X=np.where(c,P[...,1],P[...,0]);Y=np.where(c,P[...,0],P[...,1]);Q=np.stack([np.broadcast_to(X,(s.N,len(LKv))),np.broadcast_to(Y,(s.N,len(LKv))),np.broadcast_to(P[...,2],(s.N,len(LKv)))],2)*ok[:,None,None]
        Q=Q+np.stack([s.x+sway*(z1-z),0*z+s.y,np.minimum(z,z1+.005)],1)[:,None];s.o.data.vertices.foreach_set('co',Q.reshape(-1).astype('f4'));s.o.data.update()
CONE=mat('cone','#5a3320',.42,metal=.35,coat=.4,bump=.2,scale=220)
def cone(x,y):
    e=empty('cone',(x,y,0),CL);ball('cb',(.0135,.0135,.038),(0,0,.040),CONE,e,24);P=[]
    for k in range(96):
        u=(k+.5)/96;z=.004+.076*u;r=.0195*math.sin(pi*min(1,.10+.88*u))**.62*(1.0-.12*u);a=k*2.39996;sz=.0098*(1-.35*u);v=[];f=[]
        for i in range(5):
            for j in range(5):
                p,q=(j-2)/2,i/4;w=math.sqrt(max(0,1-(q*2-.9)**2*.62))*(1-.55*max(0,q-.45)**1.2);lx=p*w*sz*.78;ly=.0034*math.sin(pi*q*.8)*(1-p*p*.6)+.0052*q;lz=-q*sz*1.25+sz*.45;v.append(((r-.004+ly)*math.cos(a)-lx*math.sin(a),(r-.004+ly)*math.sin(a)+lx*math.cos(a),z+lz))
        f=[(i*5+j,i*5+j+1,i*5+j+6,i*5+j+5) for i in range(4) for j in range(4)];P.append((v,f))
    merged('cs',P,CONE,e,True);tube('cr',[(0,0,.076),(0,0,.092)],.0015,CHB,e);return e
CY=-.066;C1,C2=cone(-.046,CY),cone(.046,CY);K1,K2,K3,K4=Chain(-.046,CY),Chain(.046,CY),Chain(-.022,CY),Chain(.022,CY)
RG=[]
for x in(-.022,.022):t_=tube('ring',[(x+.0085*math.cos(a),CY,-.0085+.0085*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]],.0011,CHB,CL,cyc=True);RG.append(t_)
def weights(k,sway=0):   # k 0 = down on the sideboard, 1 = wound right up
    z=.004+.245*k;r=.300-.235*k
    for c,x in((C1,-.046),(C2,.046)):c.location=(x+sway*(.44-z),CY,z)
    K1.set(z+.090,sway=sway);K2.set(z+.090,sway=sway);K3.set(r);K4.set(r)
    for t_ in RG:t_.location=(0,0,r)
# ---------------------------------------------------------------- the cuckoo: carved, painted, on a spring
BIR=empty('bird',(0,-.17,.634),CL);BT=empty('bt',(0,0,0),BIR);BT.scale=(1.18,)*3
bY=mat('byel','#ffc21a',.42,coat=.5,bump=.18,scale=420);bR=mat('bred','#f0452a',.40,coat=.5,bump=.18,scale=420);bT=mat('btea','#0a7f8c',.40,coat=.5,bump=.18,scale=420);bO=mat('bora','#ff9d12',.35,coat=.6);bK=mat('beye','#0b0a0a',.06,coat=1);bW=mat('bwh','#fff6e4',.4,coat=.4)
ball('bb',1,(0,0,0),bR,BT,48,lambda d:(d[0]*.0150*(1-.25*max(0,d[1])),d[1]*(.021 if d[1]<0 else .027),d[2]*.0155*(1-.35*max(0,d[1]))+.004*max(0,d[1])))
ball('bl',(.0128,.0175,.0128),(0,-.0055,-.0030),bY,BT,40)
BH=empty('bh',(0,-.012,.013),BT);ball('hd',(.0122,.0125,.0118),(0,-.004,.0045),bR,BH,40);ball('ck',(.0098,.0090,.0070),(0,-.0082,.0005),bY,BH,32)
for s in(-1,1):ball('ew',(.0037,.0026,.0037),(s*.0068,-.0128,.0072),bW,BH,24);ball('ee',(.0025,.0020,.0025),(s*.0071,-.0146,.0072),bK,BH,24);ball('eg',.0006,(s*.0071+.0009,-.0164,.0083),mat('glint','#ffffff',.3,emit=2.5),BH,10)
for k,(x,a) in enumerate(((-.003,-.35),(0,0),(.003,.35))):o=ball('tf',(.0016,.0030,.0066),(x,-.001,.0185),bT,BH,16);o.rotation_euler=(.35,a,0)
def bk(n,s):e=empty(n,(0,-.0150,.0030),BH);ball('b',1,(0,0,0),bO,e,28,lambda d:(d[0]*.0040*(1-.86*max(0,-d[1]))**1.0,d[1]*(.0150 if d[1]<0 else .003),max(0,d[2]*s)*s*.0036*(1-.80*max(0,-d[1])) if d[2]*s>0 else 0));return e
BU,BLo=bk('bu',1),bk('bl',-1);ball('bm',(.0030,.0030,.0022),(0,-.0148,.0030),mat('mouth','#7a1020',.5),BH,20)
WG=[]
for s in(-1,1):
    e=empty('wg',(s*.0135,-.006,.005),BT);ball('w',1,(0,0,0),bT,e,40,lambda d,s=s:(d[0]*.0028+s*.0012,.011+d[1]*.0165*(1-.10*d[2]),-.003+d[2]*.0088*(1-.45*max(0,d[1]))))
    for k in range(3):tube('wf',[(s*.0042,.006+.006*k,.0005-.0012*k),(s*.0040,.013+.006*k,-.0035-.001*k),(s*.0034,.019+.0045*k,-.0052)],.00055,bY,e,res=4)
    WG.append((e,s))
for k in(-1,0,1):o=ball('tl',(.0044,.0150,.0016),(k*.0040,.034,.0045),bT,BT,24);o.rotation_euler=(.22,0,-k*.22)
SPR=tube('spr',[(0,0,0)]*61,.0009,chrome,CL,res=3)
def bird(out,yaw=0,roll=0,pitch=0,beak=0,flap=0,dz=0,nod=0,hyaw=0,dx=0):
    y=-.062-.122*out;BIR.location=(dx,y,.632+dz);BT.rotation_euler=(pitch,roll,yaw);BH.rotation_euler=(nod,0,hyaw);BU.rotation_euler=(-.55*beak,0,0);BLo.rotation_euler=(.50*beak,0,0)
    for e,s in WG:e.rotation_euler=(0,-s*1.15*flap,s*.85*flap)
    a=V((0,-.040,.622));b=V((dx,y+.010,.632+dz-.012));n=61;P=[]
    for i in range(n):
        u=i/(n-1);p=a.lerp(b,u)+V((0,0,-.006*math.sin(pi*u)*out));t=u*2*pi*9;r=.0046*min(1,u*8,(1-u)*8);P.append((p.x+r*math.cos(t),p.y,p.z+r*math.sin(t)))
    setpts(SPR,P)
# what Gran made for him
KM=knitm('km','st_scarf.png');KH=knitm('kh',c='#ff8f1f');KH2=knitm('kh2',c='#fff0d2')
SCF=empty('scfe',(0,-.0085,.0040),BT);SCF.scale=(.150,)*3;SCF.rotation_euler=(.42,0,0);sc_=scarf(SCF,.078,0,KM,0,.036,.020,.17,-pi/2+.35,.95,1)
HT=empty('hat',(0,-.0035,.0105),BH);HT.scale=(.150,)*3;HT.rotation_euler=(-.16,.10,0)
def hatf(u,v):a=2*pi*u;r=.088*(1-max(0,v-.12)**2.2)**.5*(1+.012*math.sin(a*14)*(v>.1)) if v<.999 else 0;return(r*math.cos(a),r*math.sin(a),.115*v)
kuv(grid('hf',hatf,72,30,KH,HT),7,2.2)
def brim(u,v):a=2*pi*u;b=2*pi*v;return((.088+.013*math.cos(b))*math.cos(a),(.088+.013*math.cos(b))*math.sin(a),.010+.022*math.sin(b))
kuv(grid('hb',brim,72,16,KH2,HT),8,1);BOB=fur('bob',[((0,0,.128),(.030,.030,.030))],2600,.024,(0,0,1),furmat('bobm','#e8dcc4','#ffffff',.8),HT,3,.95,.004,.2,None,.0011,.05)
# the little stocking on a nail under the roof
STK=empty('stk',(.118,-.166,.566),CL);b_=empty('b',(0,0,0),STK);KS=knitm('ks',c='#e0182c');KSW=knitm('ksw',c='#fff4e0');b_.scale=(.24,.24,.24)
sp1=Path([(0,0,0),(0,0,-.10),(0,0,-.20),(.02,0,-.275),(.09,0,-.315),(.16,0,-.315)],400);S1=Sleeve(b_,sp1,sp1.L,KS,.062,.036,48,.010,0,False,2);S1.set(sp1.L,.3,up=(0,-1,.0001));ball('toe',(.052,.036,.056),(.165,0,-.313),mat('toe','#fff4e0',.95,sheen=.4,bump=.5,scale=60),b_,28);ball('heel',(.040,.036,.048),(-.010,0,-.270),mat('toe','#fff4e0'),b_,28)
sp2=Path([(0,0,.012),(0,0,-.03),(0,0,-.062)],100);S2=Sleeve(b_,sp2,sp2.L,KSW,.074,.046,48,.008,0,False,2);S2.set(sp2.L,.2,up=(0,-1,.0001));tube('lp',[(0,0,.005),(-.012,0,.05),(0,0,.075),(.012,0,.05),(0,0,.005)],.004,mat('toe','#fff4e0'),b_);decal('st_name.png',.105,.0438,b_,(0,-.0405,-.150),rough=.9);tube('nail',[(.118,-.150,.584),(.118,-.170,.585)],.0012,brass,CL)
# fairy lights along the roof edge
FAI=empty('fai',(0,0,0),CL);FLB=[]
for s in(-1,1):
    P=[]
    for k in range(9):u=(k+.5)/9;x=s*EV[0]*u;z=AP[1]+(EV[1]-AP[1])*u-.026-.006*(k%2);P.append((x,-.166,z+.006));o=ball('fb',(.0032,.0032,.0048),(x,-.167,z),emi('fl%d'%(k%4),('#ffd23c','#ff5a48','#54d6ff','#ffd23c')[k%4],6),FAI,14);FLB.append(o)
    tube('fw',P,.0006,mat('fwire','#17452a',.6),FAI)
# cobweb from his beak to the roof, and a spider
WEB=empty('web',(0,0,0),CL);wm=mat('webm','#ffffff',.4,emit=.25)
SPI=empty('spi',(0,0,0),CL);ball('sa',(.0026,.0026,.0032),(0,0,0),mat('spid','#22130e',.35,coat=.6),SPI,20);ball('sb',.0017,(0,0,-.0040),mat('spid','#22130e'),SPI,16)
for s in(-1,1):
    for k in range(4):tube('sl',[(0,0,-.003),(s*.0040,-.0006,-.003+.0030*(1.5-k)*.6),(s*.0070,0,-.003+.0052*(1.5-k)*1.0)],.00030,mat('spid','#22130e'),SPI,res=4)
SPT=tube('spt',[(0,0,0),(0,0,.01)],.00016,wm,CL,res=2)
def web(on,P0=None):
    for o in list(WEB.children):bpy.data.objects.remove(o,do_unlink=True)
    if not on:return
    global col
    c_=col;col=CA;p=V(P0);Q=[V((.040,-.157,.706)),V((.070,-.157,.672)),V((.098,-.157,.640)),V((.030,-.114,.660)),V((.030,-.114,.612))]
    for q in Q:tube('w',[p,p.lerp(q,.5)+V((0,0,-.0015)),q],.00009,wm,WEB,res=4)
    for r in(.22,.36,.50,.64,.78):tube('w',[p.lerp(Q[0],r),(p.lerp(Q[0],r)+p.lerp(Q[1],r))/2+V((-.002,0,-.004))*r,p.lerp(Q[1],r),(p.lerp(Q[1],r)+p.lerp(Q[2],r))/2+V((-.003,0,-.003))*r,p.lerp(Q[2],r)],.00007,wm,WEB,res=3)
    col=c_
def spider(on,x=.045,z=.62,top=.700,y=-.157):
    tree(SPI,on);SPT.hide_render=not on
    if on:SPI.location=(x,y,z);setpts(SPT,[(x,y,z+.003),(x,y,top)])
# ---------------------------------------------------------------- sideboard: runner, cake under glass, two cups
SB=empty('sb',(0,0,0),A);box('st',(2.4,.44,.034),(0,-.22,-.017),PINE,SB,.006);box('sf',(2.36,.40,.9),(0,-.21,-.484),PINE,SB,.004)
for x in(-.56,.0,.56):box('dw',(.53,.02,.17),(x,-.418,-.135),PINE,SB,.006);[ball('kn',.014,(x+q*.14,-.440,-.135),brass,SB,24) for q in(-1,1)]
def run_(u,v):
    d=v*.56;x=-.33+.66*u;w=.0016*math.sin(u*31)*v
    if d<.415:return(x,-.030-d,.0016)
    a=d-.415;th=min(pi/2,a/.010);return(x,-.445-.010*math.sin(th)-w-.0010,-.0084+.010*math.cos(th)-max(0,a-.0157))
RN=grid('run',run_,60,90,img('runm','runner.png',.95,sheen=.3),SB,lambda u,v:(u*.8,1-v))
por=mat('por','#fffaf0',.18,coat=.8);N=60;CK=empty('cake',(.185,-.165,0),SB);CK.scale=(.86,)*3;lathe('st',[(0,.055),(.125,.055),(.128,.052),(.02,.045),(.016,.02),(.06,.004),(.06,0)],por,(0,0,0),CK)
#CAKE
SUG=ball('sug',(.093,.093,.0022),(0,0,.1140),mat('sugar','#fffdf6',.98,sheen=.6,bump=.6,scale=300),CK,40);SUG.parent=empty('sge',(0,0,0),CK)
glz=glassm('dome','#f4fbff',.9);DOM=empty('dom',(0,0,0),CK);lathe('dm',spl([(.116,.056),(.116,.110),(.108,.150),(.075,.180),(.0,.190)],5),glz,(0,0,0),DOM,64);ball('dk',.011,(0,0,.200),mat('dkn','#eaf7ff',.05,coat=1),DOM,24)
def cup(x,y,rz,c='#e2382c'):
    e=empty('cup',(x,y,0),SB);e.rotation_euler=(0,0,rz);m=mat('cu'+c,c,.2,coat=.8);lathe('sc',spl([(0,.004),(.030,.004),(.055,.010),(.060,.013),(.058,.010),(.030,.001),(0,.001)],3),por,(0,0,0),e,48);lathe('cp',spl([(.0,.008),(.020,.008),(.031,.022),(.037,.048),(.039,.060),(.037,.060),(.034,.046),(.028,.022),(0,.014)],4),m,(0,0,0),e,48);tube('h',[(.034,0,.050),(.056,0,.052),(.056,0,.026),(.030,0,.022)],.0038,m,e);T_=lathe('tea',[(0,.050),(.0345,.050)],mat('tea','#a4551c',.08,coat=1),(0,0,0),e,40);return e,T_
def slice_(x,y,rz):
    e=empty('sl',(x,y,0),SB);e.rotation_euler=(0,0,rz);lathe('pl',spl([(0,.004),(.045,.004),(.070,.011),(.074,.013),(.070,.009),(.045,.0005),(0,.0005)],3),por,(0,0,0),e,56);s=empty('s',(-.034,0,.005),e)
    def w(z0,z1,m,r=.078):
        n=10;v=[(0,0,z0),(0,0,z1)];f=[]
        for j in range(n+1):a=-.30+.60*j/n;v+=[(r*math.cos(a),r*math.sin(a),z0),(r*math.cos(a),r*math.sin(a),z1)]
        for j in range(n):b=2+2*j;f+=[(b,b+2,b+3,b+1),(0,b+2,b),(1,b+1,b+3)]
        f+=[(0,2,3,1),(0,1,3+2*n,2+2*n)];recalc(mesh('w',v,f,m,s,False))
    w(0,.020,sp_);w(.020,.025,jam,.079);w(.025,.031,crm,.080);w(.031,.051,sp_);w(.051,.0525,mat('sugar','#fffdf6',.98),.078);fk=empty('fk',(.020,-.052,.013),e);fk.rotation_euler=(0,0,.25);box('f1',(.090,.0050,.0018),(.018,0,0),chrome,fk,.0008);[box('f2',(.026,.0014,.0016),(-.038,(q-1.5)*.0040,0),chrome,fk,.0004) for q in range(4)];box('f3',(.010,.014,.0018),(-.024,0,0),chrome,fk,.0008);return e,s
CUPS=[cup(-.215,-.200,2.6),cup(-.135,-.235,-.6,'#1f4fc0')];SLI=[slice_(-.125,-.365,-.5),slice_(.090,-.375,.35)]
# ---------------------------------------------------------------- shadows on the wall: cards only the sun sees
SMX=mat('silm','#000000',1);SHW=[]
exec(open('/home/claude/jureglavas/pipeline/film/bins/sil.py').read().split('def walter')[0].replace('SC','SCV').replace('SCV=220','SCV=700'))
def me_(hx,hz,k=0):   # me, facing left, pony tail; the hand is exactly at (hx, hz)
    c=Cv(2.4,1.7);c.el(.335,.575,.082,.100);c.el(.300,.545,.055,.070);c.limb([(.262,.585),(.244,.560),(.262,.545)],[.012,.013,.012]);c.limb([(.262,.525),(.254,.517)],[.013,.011]);c.limb([(.285,.485),(.262,.482)],[.026,.018])
    c.el(.365,.60,.085,.095);c.limb([(.42,.63),(.50,.60+.01*k),(.515,.48),(.49,.36+.01*k)],[.030,.040,.034,.012]);c.limb([(.345,.50),(.365,.38)],[.044,.052]);c.limb([(.36,.38),(.45,.30),(.50,.05),(.50,-.10)],[.06,.12,.15,.17])
    e=((.40+hx)/2+.02,min(.10,(.30+hz)/2-.06));c.limb([(.40,.28),(e[0],e[1]),(hx+.045,hz-.008)],[.060,.045,.026]);c.el(hx+.012,hz,.026,.024);c.limb([(hx+.03,hz+.012),(hx-.004,hz+.020)],[.012,.010]);return c.out(.003)
def gran_(bob=0,arm=0):   # Gran, facing right: bun, glasses, round shoulders
    c=Cv(2.4,1.7);z=bob;c.el(-.325,.405+z,.076,.090);c.el(-.294,.380+z,.052,.064);c.limb([(-.258,.415+z),(-.240,.392+z),(-.258,.380+z)],[.012,.013,.012]);c.limb([(-.272,.335+z),(-.262,.332+z)],[.022,.015]);c.el(-.350,.425+z,.080,.082);c.el(-.415,.500+z,.042,.040)
    c.limb([(-.29,.428+z),(-.243,.424+z)],[.006,.006]);c.limb([(-.335,.33+z),(-.355,.24+z)],[.042,.055]);c.limb([(-.36,.24+z),(-.42,.13+z),(-.44,-.10)],[.07,.14,.17])
    if arm:c.limb([(-.38,.16+z),(-.27,.05+z),(-.185,.05+z+.17*arm)],[.052,.040,.022]);c.el(-.180,.06+z+.19*arm,.022,.030)
    return c.out(.003)
def shadows(L,d,c=.33):
    global col
    for o in SHW:bpy.data.objects.remove(o,do_unlink=True)
    SHW.clear();c_=col;col=CA;t=c/max(.05,-d.y);of=d*t
    for P in L:
        vs,fs=[],[]
        for q in [P]:b=len(vs);vs+=[(a,0,z) for a,z in q];fs.append(tuple(range(b,len(vs))))
        m_=bpy.data.meshes.new('ws');m_.from_pydata(vs,[],fs);o=link(bpy.data.objects.new('ws',m_),A,SMX);o.location=of
        for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
        SHW.append(o)
    col=c_
# ================================================================== B: my desk (x=20, desk top z=0)
CB=setcol('B');Bo=empty('B',(20,0,0));OB=V((20,0,0));DSK=mat('desk','#ff7d62',.55,coat=.15,bump=.06,scale=60);box('dk',(3,1.6,.04),(0,0,-.02),DSK,Bo,.004);bw=quad('bw',5,3,mat('bwall','#ffd873',.9),Bo);bw.location=(0,.8,0)
CAL=empty('cal',(0,.10,0),Bo);box('cb',(.150,.060,.018),(0,.010,.009),WD,CAL,.004);box('cs',(.132,.020,.120),(0,.012,.078),mat('pap','#fff8ea',.9),CAL,.001)
pm=img('calm','cal_mon.png',.85);ps=img('cals','cal_sun.png',.85);q=quad('mo',.132,.120,pm,CAL);q.location=(0,.0010,.018)
N_,L_n=nodes(ps);ge=N_.new('ShaderNodeNewGeometry');mx_=N_.new('ShaderNodeMix');mx_.data_type='RGBA';ti=next(n for n in N_ if n.type=='TEX_IMAGE');L_n.new(ge.outputs['Backfacing'],mx_.inputs[0]);L_n.new(ti.outputs[0],mx_.inputs[6]);mx_.inputs[7].default_value=lin('#fff8ea');L_n.new(mx_.outputs[2],B_(ps,'Base Color'))
SUNP=empty('sunp',(0,-.0005,.138),CAL)
SG=grid('sg',lambda u,v:((u-.5)*.132,0,-.120*(1-v)),4,16,ps,SUNP)
def flip(k):   # the Sunday sheet goes over the top, k 0..1
    me=SG.data;C=[]
    for j in range(17):
        s_=.120*(1-j/16);a=k*5.75;curl=1.4*math.sin(pi*min(1,k))*(s_/.120)
        th=a-curl*.6;C+=[((i/4-.5)*.132,-s_*math.sin(th),-s_*math.cos(th)) for i in range(5)]
    me.vertices.foreach_set('co',np.array(C,'f4').reshape(-1));me.update()
for x in(-.0324,.0324):t_=tube('rg',[(x,.012+.013*math.cos(a),.138+.012*math.sin(a)) for a in np.linspace(0,2*pi,13)[:-1]],.0014,chrome,CAL,cyc=True)
COB=mat('cobm','#1d49c4',.2,coat=.8)
def mug(p,x,y,rz,m,coffee):
    e=empty('mug',(x,y,0),p);e.rotation_euler=(0,0,rz);lathe('mu',spl([(0,.0),(.036,.0),(.040,.006),(.041,.05),(.041,.090),(.0385,.091),(.0375,.05),(.036,.010),(0,.008)],4),m,(0,0,0),e,48);tube('mh',[(.039,0,.074),(.066,0,.074),(.068,0,.026),(.039,0,.022)],.0058,m,e);lathe('mc',[(0,.078),(.038,.078)],mat(coffee,coffee,.08,coat=1),(0,0,0),e,40);return e
MU=mug(Bo,.118,.060,.5,COB,'#4a2410');MU2=mug(Bo,-.074,.070,2.4,mat('tealm','#0a8a93',.2,coat=.8),'#4a2410')
GLA=empty('gls',(.060,-.105,.0),Bo);GLA.rotation_euler=(0,0,.5);gm=mat('glf','#c4182b',.25,coat=.7)
for s in(-1,1):tube('gl',[(s*.029+.024*math.cos(a),.020*math.sin(a),.012) for a in np.linspace(0,2*pi,17)[:-1]],.0020,gm,GLA,cyc=True);tube('ga',[(s*.053,.002,.013),(s*.056,.05,.010),(s*.048,.110,.003)],.0018,gm,GLA)
tube('gb',[(-.006,.004,.013),(0,.009,.013),(.006,.004,.013)],.0018,gm,GLA)
BIS=[lathe('bis',spl([(0,.010),(.026,.010),(.030,.007),(.030,.002),(.027,0),(0,0)],3),mat('bisc','#c98a42',.9,bump=.5,scale=90),(x,y,z),Bo,40) for x,y,z in((-.066,-.070,0),(-.052,-.082,.009))]
PH,SC=phone(['g0','g1','g2','c0','c1','c2','l0','r0','r1'],Bo)
# the end of the scarf that got caught in the door
col=CA;SCT=empty('sct',(.012,-.121,.608),CL);SCT.scale=(.150,)*3;sp3=Path([(0,.05,.030),(0,-.03,.012),(0,-.075,-.015),(.004,-.078,-.12),(.016,-.074,-.27)],200);S3=Sleeve(SCT,sp3,sp3.L,KM,.040,.016,40,.010,.2,False,7);S3.set(sp3.L,.4,up=(0,-1,.0001))
for k in range(9):u=(k-4)/4.4*.036;tube('fr',[(.016+u,-.074,-.26),(.016+u*1.08,-.076,-.295),(.016+u*1.1,-.072,-.322)],.0035,mat('frg','#fff3dc',.9),SCT,res=3)

# my red mitten: it holds both rings. Origin = the grip, arm goes down to the right, towards the viewer
MTN=empty('mtn',(0,-.075,.3),CL);MA=empty('ma',(0,0,0),MTN);MA.rotation_euler=(-.62,-.62,0)
MR=knitm('mr',c='#d8152c');MW=knitm('mw',c='#fff4e0')
def mf(u,v):
    a=2*pi*u;q=max(0,(v-.45)/.55);k=math.sqrt(max(0,1-q**2.3));w=(.036+.010*math.sin(pi*min(1,v*1.1)))*k;h=(.023+.009*math.sin(pi*min(1,v*1.2)))*k;z=-.085+.120*v;y=-.030*max(0,v-.55)**1.3*1.6
    return(w*math.cos(a),y+h*math.sin(a),z)
kuv(grid('mf',mf,72,48,MR,MA),4,2.2)
def tf(u,v):
    a=2*pi*u;k=math.sqrt(max(0,1-max(0,(v-.5)/.5)**2.4));c=V((-.030,-.012,-.045)).lerp(V((-.012,-.046,.012)),v)+V((-.016,-.010,0))*math.sin(pi*v);return tuple(c+V((.0150*k*math.cos(a),.0110*k*math.sin(a),.004*k*math.sin(a))))
kuv(grid('tf',tf,40,28,MR,MA),2,1.2)
def cf(u,v):a=2*pi*u;b=2*pi*v;return((.040+.0085*math.cos(b))*math.cos(a)*(1+.02*math.sin(a*16)),(.027+.0085*math.cos(b))*math.sin(a)*(1+.02*math.sin(a*16)),-.098+.020*math.sin(b))
kuv(grid('cf',cf,96,18,MW,MA),6,1)
slm=mat('coat','#1b4fd0',.92,sheen=.6,bump=.55,scale=420);grid('sl',lambda u,v:((.050+.010*v)*math.cos(2*pi*u)*(1+.03*math.sin(v*17+u*6)),(.038+.012*v)*math.sin(2*pi*u)*(1+.03*math.sin(v*17+u*6)),-.108-.46*v),48,40,slm,MA)
lathe('slc',[(.046,.004),(.053,.002),(.054,-.004),(.050,-.006)],slm,(0,0,-.108),MA,40).scale=(1,.76,1)
