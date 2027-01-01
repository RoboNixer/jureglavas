#LIGHT
def I(p):return os.path.abspath(p)
#WOOD
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
pi=math.pi
# ================================================================== TREVOR: a scarlet macaw. Origin = where he stands on the perch, he looks to -y, z up. Metres.
FM=bpy.data.materials.new('feather');FM.use_nodes=True;_N,_L=nodes(FM);_b=next(n for n in _N if n.type=='BSDF_PRINCIPLED')
_t=_N.new('ShaderNodeTexImage');_t.image=bpy.data.images.load(os.path.abspath('barb.png'));_t.image.colorspace_settings.name='Non-Color';_a=_N.new('ShaderNodeAttribute');_a.attribute_name='fc';_m=_N.new('ShaderNodeMix');_m.data_type='RGBA';_m.blend_type='MULTIPLY';_m.inputs[0].default_value=1
_L.new(_a.outputs['Color'],_m.inputs[6]);_L.new(_t.outputs['Color'],_m.inputs[7]);_L.new(_m.outputs[2],_b.inputs['Base Color']);_b.inputs['Roughness'].default_value=.52;_b.inputs['Sheen Weight'].default_value=.25;_b.inputs['Specular IOR Level'].default_value=.35
_bp=_N.new('ShaderNodeBump');_bp.inputs['Strength'].default_value=.35;_bp.inputs['Distance'].default_value=.0006;_L.new(_t.outputs['Color'],_bp.inputs['Height']);_L.new(_bp.outputs['Normal'],_b.inputs['Normal'])
SHP=np.array([.30,.72,.97,1.0,.86,.50,.0]);SV=np.array([0,.16,.36,.58,.78,.93,1.0])
def feathers(n,P,D,NR,L,Wd,C,parent,curl=.18,lift=.10,shp=SHP):   # one mesh of real single feathers: root, direction, normal, length, width, colour
    P,D,NR,C=[np.asarray(q,'f8') for q in(P,D,NR,C)];m=len(P);L=np.broadcast_to(np.asarray(L,'f8'),(m,));Wd=np.broadcast_to(np.asarray(Wd,'f8'),(m,))
    NR=NR/np.linalg.norm(NR,axis=1,keepdims=True);D=D-(D*NR).sum(1,keepdims=True)*NR;D=D/np.linalg.norm(D,axis=1,keepdims=True);B=np.cross(D,NR);K=len(SV);X=np.zeros((m,K,3,3));UV=np.zeros((m,K,3,2))
    for k in range(K):
        u=SV[k];c=P+D*(L*u)[:,None]+NR*(L*(lift*u-curl*u*u)+.0006)[:,None]
        for j,s in enumerate((-1,0,1)):X[:,k,j]=c+B*(Wd*.5*shp[k]*s)[:,None]-NR*(Wd*.16*abs(s)*shp[k])[:,None];UV[:,k,j]=(.5+.5*s*max(.05,shp[k]),u)
    v=X.reshape(-1,3);f=np.array([(k*3+j,k*3+j+1,(k+1)*3+j+1,(k+1)*3+j) for k in range(K-1) for j in range(2)]);F_=(f[None]+(np.arange(m)*K*3)[:,None,None]).reshape(-1,4)
    me=bpy.data.meshes.new(n);me.from_pydata(v.tolist(),[],F_.tolist());me.polygons.foreach_set('use_smooth',[True]*len(F_));uv=me.uv_layers.new();idx=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',idx);uv.data.foreach_set('uv',UV.reshape(-1,2)[idx].astype('f4').reshape(-1))
    ca=me.color_attributes.new('fc','FLOAT_COLOR','POINT');cc=np.repeat(np.concatenate([C,np.ones((m,1))],1),K*3,0);ca.data.foreach_set('color',cc.astype('f4').reshape(-1));me.update();return link(bpy.data.objects.new(n,me),parent,FM)
RG=np.random.default_rng(11);LC_=lambda h:np.array(lin(h)[:3])
def vary(c,m,a=.16):return np.clip(np.asarray(c)*(1+RG.uniform(-a,a,(m,1)))+RG.uniform(-.01,.01,(m,3)),0,1)
RED,RED2,YEL,BLU,GRN,LBL='#e0141c','#b80f1c','#ffc010','#0f4fc4','#1d8a4a','#2f9be0'
def cover(ells,n,skip=None,seed=1,front=None):   # points spread evenly over a group of ellipsoids
    r=np.random.default_rng(seed);P=[];Nn=[]
    A_=[a*b+b*c+a*c for _,(a,b,c) in ells]
    for (c0,rr),ar in zip(ells,A_):
        m=int(n*ar/sum(A_));k=np.arange(m)+.5;ph=np.arccos(1-2*k/m);th=pi*(1+5**.5)*k;d=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)+r.normal(0,.35/m**.5,(m,3));d/=np.linalg.norm(d,axis=1,keepdims=True);p=np.array(c0)+d*np.array(rr);nn=d/np.array(rr);nn/=np.linalg.norm(nn,axis=1,keepdims=True);ok=np.ones(m,bool)
        for (c1,r1) in ells:
            if c1 is c0:continue
            ok&=(((p-np.array(c1))/np.array(r1))**2).sum(1)>.94
        P.append(p[ok]);Nn.append(nn[ok])
    P=np.concatenate(P);Nn=np.concatenate(Nn)
    if skip is not None:k=~skip(P);P,Nn=P[k],Nn[k]
    o=np.argsort(P[:,2]);return P[o],Nn[o]
def Parrot(parent):
    R=empty('trevor',(0,0,0),parent);BD=empty('bd',(0,0,0),R);skinm=mat('uskin','#c9141c',.8,bump=.6,scale=260)
    BT=smoothT([(-.004,.010,.012,.034),(.016,.034,.034,.024),(.055,.056,.055,.011),(.105,.068,.064,.000),(.155,.0695,.066,-.006),(.200,.061,.058,-.011),(.240,.0495,.049,-.0155),(.280,.0400,.0400,-.0175),(.300,.0300,.0310,-.0180),(.312,.0200,.0210,-.0180),(.3180,.0004,.0004,-.0180)],8)
    def bs(u,v,k=1.0):
        q=min(len(BT)-1.001,max(0,v*(len(BT)-1)));i=int(q);f=q-i;z,rx,ry,cy=(BT[i][w]*(1-f)+BT[i+1][w]*f for w in range(4));a=2*pi*u;return np.array([rx*k*math.cos(a),cy+ry*k*math.sin(a),z])
    grid('bb',lambda u,v:tuple(bs(u,v,.955)),48,60,skinm,BD);ball('bbb',(.030,.030,.016),(0,.026,.008),skinm,BD,24)
    P,Nn=[],[];r_=np.random.default_rng(3);nr=62
    for i in range(nr):
        v=(i+.5)/nr;rad=np.linalg.norm(bs(0,v)[:2]-bs(.5,v)[:2])/2;m=max(6,int(rad*2*pi/.0098))
        for j in range(m):
            u=(j+.5*(i%2)+r_.uniform(-.22,.22))/m;vv=min(.999,max(0,v+r_.uniform(-.35,.35)/nr));p=bs(u,vv);t1=bs(u+.002,vv)-p;t2=bs(u,min(1,vv+.004))-bs(u,max(0,vv-.004));n_=np.cross(t1,t2);P.append(p);Nn.append(n_/np.linalg.norm(n_))
    P=np.array(P);Nn=np.array(Nn);k_=~((P[:,2]>.283)&(P[:,1]<-.004)|(P[:,2]>.300));P,Nn=P[k_],Nn[k_];D=np.tile([0,.10,-1.0],(len(P),1));zz=P[:,2];L=.031-.013*np.clip((zz-.15)/.12,0,1);C=vary(LC_(RED),len(P));low=(P[:,1]>.03)&(zz<.10);C[low]=vary(LC_(LBL),low.sum())
    feathers('body',P,D,Nn,L,L*.62,C,BD)
    # wings: a curved shell each side, rows from shoulder to tip
    WG=[]
    for sx in(-1,1):
        W=empty('wing',(sx*.050,-.010,.215),BD);Pw=[];Dw=[];Nw=[];Lw=[];Ww=[];Cw=[]
        def shell(a,b):   # a 0 shoulder .. 1 tip, b 0 front edge .. 1 back edge; hugs the body
            y=-.046+b*(.104-.030*a)+a*.072;z=.012-.215*a-.008*b;xw=(.052+.0245*math.sin(pi*min(1,max(0,.16+a*.84)))**.8)*max(.10,1-((y+.004)/.092)**2)**.5*(1-.30*max(0,a))+.004
            if a<0:xw-=.16*a*a*6+.03*(-a);z+=.0
            return np.array([sx*(xw-.050),y+.010,z])
        for row,(a0,ln,wd,c_,nb) in enumerate(((.86,.175,.026,BLU,7),(.74,.150,.025,BLU,8),(.62,.112,.024,'#1262cf',8),(.52,.082,.024,LBL,8),(.42,.062,.023,GRN,9),(.33,.052,.022,YEL,9),(.25,.050,.021,YEL,9),(.17,.048,.021,YEL,9),(.105,.046,.021,RED,9),(.045,.044,.021,RED,9),(-.010,.040,.021,RED,9),(-.060,.038,.020,RED,9),(-.105,.036,.019,RED,9))):
            for j in range(nb):
                b=(j+.5*(row%2)+.25)/nb;a=a0*(.90+.10*b) if row<3 else a0;p=shell(a,b);e=1e-3;t1=shell(a+e,b)-p;t2=shell(a,min(1,b)+e)-p;n_=np.cross(t1,t2)*sx;n_=n_/np.linalg.norm(n_);n_=n_ if n_[0]*sx>0 else -n_
                Pw.append(p+n_*(.0012*(12-row)*.0+.0008*row));Dw.append(t1/np.linalg.norm(t1)+np.array([0,.12*b,0]));Nw.append(n_);Lw.append(ln*(1.0-.22*(1-b)*(row<4))*RG.uniform(.95,1.05));Ww.append(wd);cc=LC_(c_)
                if c_==YEL and RG.random()<.16:cc=LC_(GRN)
                Cw.append(np.clip(cc*RG.uniform(.85,1.15),0,1))
        feathers('wf',Pw,Dw,Nw,Lw,Ww,Cw,W,.05,.05)
        W['sx']=sx;WG.append(W)
    TL=empty('tail',(0,.040,.060),BD)   # tail
    Pt,Dt,Nt,Lt,Wt,Ct=[],[],[],[],[],[]
    for k in range(13):
        s=(k-6)/6;Pt.append((s*.020,.004*abs(s)-.003*(6-abs(k-6)),.0));Dt.append((s*.085,.20,-1));Nt.append((s*.5,1,.2));Lt.append(.44-.20*abs(s)**1.1);Wt.append(.027);Ct.append(LC_(RED if abs(k-6)<4 else BLU)*RG.uniform(.9,1.1))
    for k in range(16):s=(k%8-3.5)/3.5;Pt.append((s*.026,.008+.004*(k//8),.012+.012*(k//8)));Dt.append((s*.12,.22,-1));Nt.append((s*.6,1,.2));Lt.append(.11-.03*(k//8));Wt.append(.026);Ct.append(LC_(LBL)*RG.uniform(.85,1.1))
    feathers('tf',Pt,Dt,Nt,Lt,Wt,Ct,TL,.03,.02);Nt=[(a,-abs(b),c) for a,b,c in Nt[:13]];feathers('tf2',np.array(Pt[:13])-[0,.003,0],Dt[:13],Nt,np.array(Lt[:13])*.97,Wt[:13],np.array(Ct[:13])*.75,TL,.03,.02)
    # legs
    ftm=mat('foot','#4a4648',.65,bump=.7,scale=900);clm=mat('claw','#17151a',.3,coat=.4)
    for sx in(-1,1):
        P,Nn=cover([((sx*.030,-.004,.045),(.024,.026,.036))],150,seed=5);feathers('thigh',P,np.tile([0,0,-1.],(len(P),1)),Nn,.026,.016,vary(LC_(RED),len(P)),BD)
        for tx,ty in((-.010,-1),(.010,-1),(-.008,1),(.010,1)):
            x=sx*.030+tx;tube('toe',[(sx*.030,.0,.022),(x,ty*.010,.010),(x+tx*.35,ty*.0195,-.002),(x+tx*.4,ty*.019,-.014)],.0052,ftm,R,rad=[1.1,1.0,.95,.75]);tube('cl',[(x+tx*.4,ty*.019,-.013),(x+tx*.4,ty*.018,-.021),(x+tx*.4,ty*.011,-.026)],.0030,clm,R,rad=[1,.7,.15])
    # head
    HD=empty('head',(0,-.022,.292),BD);HD.rotation_mode='ZXY'
    HE=[((0,.0,.016),(.0400,.0480,.0410)),((0,.018,-.004),(.036,.036,.036))]
    for c_,r_ in HE:ball('hb',tuple(q*.965 for q in r_),c_,mat('hskin','#d8141c',.75,bump=.5,scale=500),HD,40)
    chk=lambda p:(np.abs(p[:,0])>.014)&(p[:,1]<-.004-.0*p[:,2])&(p[:,2]<.037)&(p[:,2]>-.028)|((p[:,1]<-.036)&(p[:,2]<.040))
    P,Nn=cover(HE,1500,skip=chk,seed=7);D=np.tile([0,.9,-.55],(len(P),1));D[P[:,1]>.02]=[0,.35,-1];feathers('hf',P,D,Nn,.0155,.0098,vary(LC_(RED),len(P),.12),HD,.15,.10)
    wsk=mat('wskin','#f3ece4',.75,sss=.2,bump=.35,scale=420)
    for sx in(-1,1):
        c_=ball('ck',(.0412,.0488,.0372),(0,-.0012,.0095),wsk,HD,48);break
    # little red feather lines on the white skin
    for sx in(-1,1):
        for k in range(5):
            pts=[]
            for j in range(7):
                a=-1.33+j*.155+.02*k;z=-.004-.0056*k+.0035*math.sin(j*.5);q=max(0,1-((z-.0095)/.0365)**2)**.5;pts.append((sx*.0417*q*math.cos(a),-.0012+.0493*q*math.sin(a),z))
            tube('fl',pts[1+k//3:],.00062,mat('rl','#b3121c',.7),HD)
    # beak
    ivo=mat('ivory','#f6ead2',.22,coat=.6,bump=.05,scale=90);blkb=mat('bkb','#17141a',.20,coat=.7)
    def beak(n,S_,m,par,sq=.86):
        T=smoothT(S_,6);K=len(T)-1
        def f(u,v):
            i=min(K,int(round(v*K)));y,z,w,h=T[i];j0,j1=max(0,i-1),min(K,i+1);dy,dz=T[j1][0]-T[j0][0],T[j1][1]-T[j0][1];l=math.hypot(dy,dz) or 1;ny,nz=dz/l,-dy/l;a=2*pi*u;c,s=math.cos(a),math.sin(a);g=math.copysign(abs(c)**sq,c);return(max(0,w)*g*(1-.16*max(0,s)),y+ny*h*s,z+nz*h*s)
        return grid(n,f,40,K,m,par)
    beak('ub',[(-.028,.011,.0205,.0255),(-.044,.0155,.0195,.0235),(-.060,.0105,.0168,.0190),(-.0715,-.0020,.0126,.0140),(-.0762,-.0175,.0082,.0092),(-.0735,-.0320,.0042,.0048),(-.0675,-.0415,.0014,.0016),(-.0665,-.0425,.0002,.0002)],ivo,HD)
    for sx in(-1,1):   # black edge at the root of the upper bill, nostrils
        grid('be',lambda u,v,sx=sx:(sx*(.0214-.0010*v+.0007),-.034-.026*v*(1-.3*u),-.013+.014*u*(1-v)**1.4-.002*v),10,14,blkb,HD)
    JW=empty('jaw',(0,-.026,-.016),HD);beak('lb',[(-.004,-.004,.0170,.0120),(-.018,-.0095,.0165,.0125),(-.032,-.0100,.0135,.0105),(-.0430,-.0050,.0090,.0065),(-.0480,.0010,.0045,.0030),(-.0490,.0025,.0004,.0004)],blkb,JW,.8)
    TNG=ball('tng',(.0075,.0170,.0062),(0,-.026,.0035),mat('tng','#3b3038',.4,coat=.5),JW,24);MI=ball('mi',(.0140,.026,.0100),(0,-.046,-.008),mat('mth','#12080a',.9),HD,24)
    EY=[]
    for sx in(-1,1):
        e=empty('eye',(sx*.0345,-.0235,.0205),HD);e.rotation_euler=(0,0,sx*.98);ball('er',(.0112,.0030,.0112),(0,-.0012,0),mat('ering','#d9cfc4',.7,bump=.6,scale=800),e,28);ball('ew',(.0086,.0070,.0086),(0,-.0004,0),mat('iri','#ffe98a',.12,coat=1,emit=.12),e,28);pu=ball('pu',(.0044,.0020,.0044),(0,-.0064,0),mat('pup','#040304',.06,coat=1),e,20);g_=ball('gl',(.0012,.0006,.0012),(.0022,-.0083,.0024),mat('glint','#ffffff',.2,emit=4),e,10)
        up=empty('ul',(0,-.0004,0),e);grid('lid',lambda u,v:(lambda a,b:(.0096*math.cos(a),-.0084*math.sin(a)*math.cos(b),.0096*math.sin(a)*math.sin(b)))(pi*u,v*pi*.62),20,12,mat('lidm','#cfc3b8',.7,bump=.3,scale=700),up);EY.append((up,pu,g_))
    # party hat
    HT=empty('ht',(0,.006,.050),HD);HT.rotation_euler=(-.10,.10,0);hm=img('hatm','hat.png',.45);grid('hc',lambda u,v:((.0300*(1-v)+.0004)*math.cos(2*pi*u),(.0300*(1-v)+.0004)*math.sin(2*pi*u),.085*v),40,8,hm,HT);R_=np.random.default_rng(2)
    for k in range(60):d=R_.normal(size=3);d/=np.linalg.norm(d);tube('pf',[(0,0,.086),tuple(np.array([0,0,.086])+d*.015)],.0011,mat('pfm','#ff4f9a',.7),HT)
    return dict(R=R,B=BD,H=HD,J=JW,W=WG,T=TL,E=EY,HT=HT,MI=MI)
def trevor(P,x=0,y=0,yaw=0,lean=0,roll=0,hy=0,hp=0,hr=0,hup=0,beak=0,lid=.0,flap=0,wob=0,tail=0,puff=0,hat=False,on=True,pup=1.0,bowl=False):
    # yaw: + = his body turns to picture right; hy head yaw, hp pitch (+ = looks down), hr tilt
    tree(P['R'],on)
    if not on:return
    P['R'].location=(x,y,0);P['R'].rotation_euler=(0,roll,yaw);P['B'].rotation_euler=(lean,0,0);P['B'].scale=(1+.06*puff,1+.06*puff,1+.012*puff);P['H'].location=(0,-.022,.292+hup);P['H'].rotation_euler=(hp,hr,hy);P['J'].rotation_euler=(beak*.62,0,0)
    for W in P['W']:s=W['sx'];W.rotation_euler=(0,-s*(1.15*flap),s*-.25*flap)
    P['T'].rotation_euler=(.0+wob,tail,0)
    for u,p,g in P['E']:u.rotation_euler=(-(1-lid)*1.75+.10,0,0);p.scale=(pup,1,pup);p.hide_render=g.hide_render=lid>.92
    tree(P['HT'],hat);tree(BH,bowl)
CA=setcol('A');A=empty('A')
TV=Parrot(A)

# ================================================================== A: Mrs Bell's room (x > -.34) | party wall | my bedroom (x < -.46). Perch top z=0.
palm=img('palmm','palm.png',.92);moon=img('moonm','moon.png',.92);pnk=mat('pnk','#f0968c',.55,coat=.15);crm=mat('crm','#fff4df',.5,coat=.2)
def wall(n,x0,x1,z0,z1,m,sx,y=.55):return grid(n,lambda u,v:(x0+(x1-x0)*u,y,z0+(z1-z0)*v),1,1,m,A,lambda u,v:((x0+(x1-x0)*u)*sx,(z0+(z1-z0)*v)*sx),False)
wall('wa',-.36,2.2,-.42,1.6,palm,1.05);box('dd',(2.6,.03,.80),(.93,.548,-.82),pnk,A,.0);box('dr',(2.6,.05,.045),(.93,.535,-.42),crm,A,.008)
for k in range(6):box('dp',(.30,.012,.56),(-.14+k*.40,.530,-.80),mat('pnk2','#f7aaa0',.5,coat=.2),A,.01)
grid('ws',lambda u,v:(-.3595,.55-.70*u,-.42+2.0*v),1,1,palm,A,lambda u,v:(u*.735,(-.42+2.0*v)*1.05),False);box('ds',(.02,.70,.80),(-.352,.20,-.82),pnk,A,0)
mesh('fla',[(-.4,-3,-1.15),(3,-3,-1.15),(3,.6,-1.15),(-.4,.6,-1.15)],[(0,1,2,3)],wood_('fl_','#a8683a',1.1,.5,.1,0,.6),A,False)
brk=img('brkm','brick.png',.95,sheen=.0);BRK=empty('brk',(0,0,0),A);grid('bk',lambda u,v:(-.44+.08*u,-.152,-1.3+3.0*v),1,1,brk,BRK,lambda u,v:(u,v*3.0/.46),False)
wall('wb',-2.6,-.44,-1.2,1.6,moon,2.4);grid('wbs',lambda u,v:(-.4405,-.15+.70*u,-1.2+2.8*v),1,1,moon,A,lambda u,v:(u*1.68,v*6.7),False)
# --- the perch
brs=mat('brs2','#d9a441',.22,metal=1);pw=wood_('pwd','#b9803f',2.2,.7,0,0,.55);PER=empty('per',(0,0,0),A);tube('pb',[(-.255,0,-.0135),(-.1,0,-.0135),(.1,0,-.0135),(.285,0,-.0135)],.0130,pw,PER)
for x in(-.258,.288):ball('pe',(.013,.017,.017),(x,0,-.0135),brs,PER,20)
tube('ps',[(.105,.012,-.02),(.105,.030,-.06),(.105,.030,-.4),(.105,.030,-1.15)],.0085,brs,PER);lathe('pf',spl([(0,-1.15),(.16,-1.15),(.16,-1.135),(.05,-1.11),(.012,-1.09)]),brs,(.105,.030,0),PER,48)
tube('rg',[(.212+.060*math.cos(a),-.062+.060*math.sin(a),-.006) for a in np.linspace(0,2*pi,20)[:-1]],.0034,brs,PER,cyc=True)
# --- bowl (origin = middle of the base), turns, hangs, falls
bwm=img('bwm','bowl.png',.18);B_(bwm,'Coat Weight').default_value=.7;bwi=mat('bwi','#fff3c9',.15,coat=.8)
def Bowl(par):
    e=empty('bowl',(0,0,0),par);grid('bo',lambda u,v:((.044+.012*v+.002*math.sin(v*pi))*math.cos(2*pi*(u+.5)),(.044+.012*v+.002*math.sin(v*pi))*math.sin(2*pi*(u+.5)),.003+.047*v),72,10,bwm,e);lathe('bi',spl([(.056,.050),(.0545,.0525),(.0520,.050),(.044,.014),(.030,.007),(0,.006)]),bwi,(0,0,0),e,64);lathe('bb',[(0,.0),(.043,.0),(.044,.003)],bwi,(0,0,0),e,48);return e
BWL=Bowl(A);BH=Bowl(TV['H'])   # on the perch | hanging from his beak
R1=np.random.default_rng(9);SD=[];sdm=[mat('sd%d'%k,c,.55,coat=.2,bump=.3,scale=300) for k,c in enumerate(('#2c2622','#e9dcc0','#c98b3a','#f0c24a'))]
def fruit(k,par):
    if k=='grape':o=ball('grp',(.0125,.0115,.0145),(0,0,0),mat('grp','#86c93a',.12,coat=.8,sss=.4),par,28)
    elif k=='straw':
        o=empty('strw',(0,0,0),par);lathe('st',spl([(0,-.018),(.008,-.012),(.0145,.002),(.0125,.011),(0,.013)]),mat('strw','#e81f34',.22,coat=.7,bump=.6,scale=700),(0,0,0),o,32)
        for j in range(6):a=j*pi/3;q=ball('sl',(.008,.0028,.0010),(.0065*math.cos(a),.0065*math.sin(a),.0135),mat('stl','#3f9a3a',.6),o,10);q.rotation_euler=(0,.25,a)
    else:o=lathe('ban',spl([(0,-.004),(.012,-.004),(.0135,0),(.012,.004),(0,.004)]),mat('ban','#fbe9a0',.5,sss=.3),(0,0,0),par,28)
    return o
for k in range(150):
    a=R1.uniform(0,2*pi);r_=.043*R1.random()**.5;z=.012+.030*R1.random()*(1-(r_/.050)**2)+.020*(k/150);o=ball('sd',(.0068,.0034,.0024),(0,0,0),sdm[(0,0,1,2,3,0)[k%6]],BWL,10);o.rotation_euler=tuple(R1.uniform(-.9,.9,2))+(R1.uniform(0,6),);SD.append((o,V((r_*math.cos(a),r_*math.sin(a),z)),k/150*.62+R1.uniform(0,.06)))
for j,(k,x,y,z,rz) in enumerate((('grape',-.022,-.014,.052,.4),('straw',.016,-.020,.054,1.0),('ban',.004,.016,.054,.3),('grape',.028,.010,.050,2.0),('grape',-.006,-.034,.050,1.2),('ban',-.028,.020,.050,1.9))):
    o=fruit(k,BWL);o.rotation_euler=(.5*(-1)**j,.4,rz);SD.append((o,V((x,y,z)),.62+.10*j))
def seeds(q):   # q None = empty, else seconds since the pour began; 9 = full and still
    for o,p,t0 in SD:
        on=q is not None and q>=t0-.18
        for w in [o]+list(o.children_recursive):
            if w.type!='EMPTY':w.hide_render=not on
        if on:a=min(1,(q-t0+.18)/.18);o.location=p+V((0,0,.20*(1-a*a)+(.006*abs(math.sin((q-t0)*22))*math.exp(-(q-t0)*9) if q>t0 else 0)))
SPN=[]
def spoon(m,mw,L=.30):   # origin = the hollow, the handle runs to +x
    e=empty('spn',(0,0,0),A);grid('sp',lambda u,v:(lambda r,a:(r*.026*math.cos(a),r*.018*math.sin(a),-.0085*(1-r*r)))(v,2*pi*u),36,8,m,e);tube('se',[(.026*math.cos(a),.018*math.sin(a),0) for a in np.linspace(0,2*pi,18)[:-1]],mw*.35,m,e,cyc=True);tube('sh',[(.025,0,0),(.05,0,.006),(.10,0,.020),(L,0,.055)],mw,m,e,rad=[.8,.7,.8,1.2]);g_=fruit('grape',e);g_.location=(0,0,.003);g_.rotation_euler=(1.3,.2,0);return e,g_
SP1,SG1=spoon(mat('silv','#e9e9ee',.10,metal=1),.0032);SP2,SG2=spoon(pw,.0050)
# --- pictures, lamp, plant, party
def frame_(png,x,z,w,h,m,wd=.022,y=.545):
    e=empty('fr',(x,y,z),A);q=quad('fq',w,h,img('fi'+png,png,.4),e);q.location=(0,-.012,-h/2)
    for s,l_ in(((w+2*wd,.028,wd),(0,-.012,h/2+wd/2)),((w+2*wd,.028,wd),(0,-.012,-h/2-wd/2)),((wd,.028,h),(-w/2-wd/2,-.012,0)),((wd,.028,h),(w/2+wd/2,-.012,0))):box('fb',s,l_,m,e,.004)
    return e
frame_('print.png',.36,.46,.24,.33,brs)
LMP=empty('lmp',(.47,.22,0),A);tube('lp',[(0,0,-1.15),(0,0,.10)],.009,brs,LMP);shm=mat('shade','#ff7f66',.8,sss=.4,emit=.0);SHD=grid('sh',lambda u,v:((.135-.055*v)*(1+.012*math.cos(u*2*pi*16))*math.cos(2*pi*u),(.135-.055*v)*(1+.012*math.cos(u*2*pi*16))*math.sin(2*pi*u),.10+.15*v),128,8,shm,LMP)
for k in range(64):a=k*2*pi/64;tube('fg',[(.136*math.cos(a),.136*math.sin(a),.102),(.138*math.cos(a),.138*math.sin(a),.060)],.0022,mat('frng','#ffd27a',.7),LMP)
PLT=empty('plt',(-.20,.36,-.62),A);lathe('ptt',spl([(0,0),(.12,0),(.125,-.02),(.11,-.03),(.02,-.05),(.018,-.45),(.10,-.52),(0,-.53)]),pw,(0,0,0),PLT,40);lathe('pt',spl([(0,0),(.075,0),(.10,.10),(.095,.17),(.085,.165),(0,.15)]),mat('potm','#2f6fd0',.25,coat=.8),(0,0,0),PLT,48);lfm=mat('lfm','#1f7a40',.38,coat=.3,c2='#3aa257',scale=30)
for k in range(9):
    a=k*2.4;h_=.34+.05*(k%3);x1,y1=.16*math.cos(a),.09*math.sin(a);tube('ls',[(0,0,.15),(x1*.3,y1*.3,h_*.6),(x1,y1,h_)],.0035,mat('stmm','#3a7d3a',.6),PLT);l=grid('lf',lambda u,v:(lambda w:((u-.5)*w,.17*v,.020*math.sin(v*3)-.10*v*v+.25*abs(u-.5)*w))(.13*math.sin(pi*min(1,.10+.90*v))**.7),10,14,lfm,PLT);l.location=(x1,y1,h_);l.rotation_euler=(.5,0,a-pi/2)
NYD=empty('nyd',(0,0,0),A)
def streamer(c,pts,par,r=.0035):
    tube('stm',pts,r,mat('sm'+c,c,.45,coat=.3),par)
for c,x,y,L,s in(('#ffd23a',.165,-.006,.20,1),('#ff4f9a',-.205,-.006,.26,2),('#3fc4f0',.262,-.004,.17,3)):streamer(c,[(x+.014*math.cos(k*.95+s),y+.014*math.sin(k*.95+s),-.004-L*k/22) for k in range(23)],NYD,.0028)
for i,(xa,xb,z0,sg) in enumerate(((-.33,.95,.86,.12),(-1.9,-.47,.93,.13))):
    n_=11 if i==0 else 12
    pts=[(xa+(xb-xa)*k/20,.535,z0-sg*4*(k/20)*(1-k/20)) for k in range(21)];tube('gl',pts,.0018,crm,NYD)
    for k in range(n_):
        u=(k+.5)/n_;x=xa+(xb-xa)*u;z=z0-sg*4*u*(1-u);c=('#ffd23a','#ff4f9a','#ffffff','#3fc4f0','#ff7a2f')[k%5];w=.040;mesh('fl',[(x-w,.530,z),(x+w,.530,z),(x,.527,z-.095)],[(0,1,2)],mat('bt'+c,c,.8),NYD,False)
CF=[]
for k in range(26):x,z=R1.uniform(-.28,.7),0;b_=quad('cf',.012,.012,mat('cf%d'%(k%4),('#ffd23a','#ff4f9a','#3fc4f0','#ffffff')[k%4],.5),NYD,True);CF.append((b_,R1.uniform(-.26,.30),R1.uniform(-.25,.35),R1.uniform(0,1),R1.uniform(.16,.30),R1.uniform(0,6)))
# --- my bedroom: nightstand, lamp, bed, me under the duvet
tl=mat('ntm','#187f86',.45,coat=.3);box('n1',(.32,.36,.03),(-.625,.20,-.135),tl,A,.008);box('n2',(.30,.32,.85),(-.625,.21,-.58),tl,A,.006);box('n3',(.26,.02,.17),(-.625,.045,-.27),mat('ntd','#229aa2',.45,coat=.3),A,.008);ball('n4',.013,(-.625,.028,-.27),brs,A,18)
BL=empty('bl',(-.710,.30,-.12),A);lathe('b1',spl([(0,0),(.045,0),(.045,.012),(.014,.03),(.022,.07),(.012,.11),(0,.115)]),mat('blb','#ffd23a',.2,coat=.8),(0,0,0),BL,40);BSH=lathe('b2',[(.085,.115),(.052,.215)],mat('blsh','#fff0cf',.8,emit=.0),(0,0,0),BL,48)
NHT=empty('nht',(-.710,.30,.095),A);grid('nh',lambda u,v:((.040*(1-v)+.0004)*math.cos(2*pi*u),(.040*(1-v)+.0004)*math.sin(2*pi*u),.105*v),40,8,img('hatm2','hat.png',.45),NHT);NHT.rotation_euler=(-.10,-.28,0)
PHS=empty('phs',(-.565,.115,-.1185),A);box('ps1',(.07,.075,.010),(0,.012,.005),mat('stnd','#f4f4f4',.3,coat=.5),PHS,.004);box('ps2',(.055,.008,.10),(0,.040,.052),mat('stnd','#f4f4f4',.3),PHS,.003,(-.30,0,0))
MP,MPR=phone(['rg','rgp','off','ny','a0','a1'],PHS);[B_(MPR[q].data.materials[0],'Emission Strength').__setattr__('default_value',1.75) for q in('a0','a1','ny')];MP.location=(0,.016,.092);MP.rotation_euler=(pi/2-.24,0,0)
hdw=wood_('hdw','#8a5428',1.3,.45,.2,0,.55);box('hb',(1.2,.05,.95),(-1.48,.50,-.25),hdw,A,.02);wht=mat('pil','#fffdf8',.9,sheen=.3,bump=.15,scale=30);cush('pi',.62,.42,.17,(-1.22,.25,-.30),(.25,0,0),m=wht,p=A)
DVM=img('dvm','duvet.png',.92,sheen=.3)
def duvf(br):
    def f(u,v):
        x=-1.95+1.10*u;y=-1.6+1.86*v;h=.0;h+=(.21+.02*br)*math.exp(-((x+1.26)/.21)**2)*(.55+.45*sm((y+1.2)/.9));e=max(0,x+.98);return(x-.02*e,y,-.44+h+.008*math.sin(x*23+y*7)+.007*math.sin(y*19-x*8)-14*e*e+.030*math.exp(-((y-.22)/.035)**2))
    return f
DO=grid('dv',duvf(0),80,80,DVM,A,lambda u,v:(u*4.2,v*6.4))
def duv(br):f=duvf(br);DO.data.vertices.foreach_set('co',np.array([f(i/80,j/80) for j in range(81) for i in range(81)],'f4').reshape(-1));DO.data.update()
R3=np.random.default_rng(4);
for k in range(70):   # my hair on the pillow
    a=R3.uniform(-1.3,1.3);x=-1.26+.10*math.sin(a);y=.17+.04*R3.random();z=-.225+.05*math.cos(a);tube('hr',[(x,y,z),(x+.05*math.sin(a),y+.09,z+.025+.02*R3.random()),(x+.13*math.sin(a),y+.17,z+.005),(x+.19*math.sin(a),y+.20+.05*R3.random(),z-.035)],.0042,mat('hr%d'%(k%3),('#6b3a1c','#7d4824','#5a2f16')[k%3],.5),A,rad=[1,1,.8,.3])
ball('hdm',(.095,.085,.095),(-1.26,.16,-.265),mat('hr0','#6b3a1c',.5),A,28)
# ================================================================== C: the table with Mrs Bell's note (x=40), seen from above
CC=setcol('C');C=empty('C',(40,0,0));clo=img('clom','cloth.png',.9,sheen=.2);grid('cl',lambda u,v:(-.6+1.2*u,-.8+1.6*v,.002*math.sin(u*30)*math.sin(v*37)-.002),40,50,clo,C,lambda u,v:(u*5.2,v*6.9))
NOT=empty('not',(0,0,0),C);grid('nq',lambda u,v:(-.080+.160*u,-.098+.196*v,.002+.016*max(0,u+v-1.55)**1.5*2+.004*math.sin(u*3)),16,16,img('ntq','note.png',.85),NOT)
KY=empty('ky',(0,0,0),C);tube('kr',[(.016*math.cos(a),.016*math.sin(a),.004) for a in np.linspace(0,2*pi,18)[:-1]],.0014,chrome,KY,cyc=True)
for rz,m_ in((-.5,brs),(-1.05,chrome)):
    k_=empty('k',(0,0,.004),KY);k_.rotation_euler=(0,0,rz);tube('kb',[(.026+.012*math.cos(a),.012*math.sin(a),0) for a in np.linspace(0,2*pi,14)[:-1]],.0032,m_,k_,cyc=True);box('ks',(.044,.006,.003),(.058,0,0),m_,k_,.001)
    for j in range(3):box('kt',(.005,.007+.002*(j%2),.0028),(.060+.008*j,-.006,0),m_,k_,.0005)
feathers('kf',[(-.010,.012,.006)],[(-.5,.9,.05)],[(0,0,1)],[.115],[.026],[LC_(RED)],KY,.05,.02);feathers('kf',[(-.014,.004,.005)],[(-.9,.5,.05)],[(0,0,1)],[.090],[.022],[LC_(BLU)],KY,.05,.02)
TIN=empty('tin',(0,0,0),C);tnm=img('tinm','tin.png',.28);B_(tnm,'Coat Weight').default_value=.5;grid('ti',lambda u,v:(.050*math.cos(2*pi*(u+.5)),.050*math.sin(2*pi*(u+.5)),.004+.108*v),64,2,tnm,TIN);lathe('tl',spl([(0,.118),(.046,.118),(.0515,.115),(.0515,.104)]),mat('tld','#fff1cf',.3,coat=.6),(0,0,0),TIN,56);ball('tk',(.010,.010,.008),(0,0,.124),mat('tld2','#e9432f',.3,coat=.6),TIN,20)
CBW=Bowl(C);CSD=[]
for k in range(16):o=ball('cs',(.0068,.0034,.0024),(R1.uniform(-.13,.13),R1.uniform(-.17,.17),.003),sdm[(0,0,1,2,3,0)[k%6]],C,10);o.rotation_euler=(0,0,R1.uniform(0,6));CSD.append(o)
# ================================================================== P: the phone from above (x=60) on my duvet | on my desk at work | on Mrs Bell's cloth
CP=setcol('P');P=empty('P',(60,0,0));BS={k:empty('bs'+k,(0,0,0),P) for k in('bed','desk','cloth')}
grid('p1',lambda u,v:(-.5+1.0*u,-.6+1.2*v,.010*math.sin(u*13+v*5)*math.sin(v*11)-.012),50,50,DVM,BS['bed'],lambda u,v:(u*3.4,v*4.1));mesh('p2',[(-.6,-.7,-.001),(.6,-.7,-.001),(.6,.7,-.001),(-.6,.7,-.001)],[(0,1,2,3)],mat('dsk','#ffc93a',.55,coat=.2),BS['desk'],False);grid('p3',lambda u,v:(-.6+1.2*u,-.8+1.6*v,-.002),2,2,clo,BS['cloth'],lambda u,v:(u*5.2+.35,v*6.9+.1))
for r_ in range(3):
    for k in range(12):box('ky',(.0165,.0165,.007),(-.115+k*.0195+.005*r_,.158-r_*.0195,.004),mat('keyc','#f6f6f8',.4,coat=.2),BS['desk'],.002)
CUP=lathe('cu',spl([(0,.004),(.034,.004),(.040,.03),(.042,.075),(.0395,.076),(.037,.062),(0,.062)]),mat('cupm','#e9432f',.2,coat=.8),(.098,-.03,0),BS['desk'],48);lathe('cf',[(0,.064),(.0375,.064)],mat('coff','#5a3018',.08,coat=1),(.098,-.03,0),BS['desk'],40);tube('pn',[(-.092,.05,.004),(-.086,-.07,.004)],.0038,mat('pnc','#1f6fd0',.3,coat=.5),BS['desk'])
for k in range(14):o=ball('cs',(.0068,.0034,.0024),(R1.choice((-1,1))*R1.uniform(.052,.11),R1.uniform(-.13,.13),.002),sdm[(0,0,1,2,3,0)[k%6]],BS['cloth'],10);o.rotation_euler=(0,0,R1.uniform(0,6))
feathers('kf',[(.052,-.085,.004)],[(.35,.9,.0)],[(0,0,1)],[.13],[.028],[LC_(RED)],BS['cloth'],.05,.03)
WHL=['w%d'%k for k in range(6)];LST=['n%d'%k for k in range(1,11)];MSG=['m%d'%k for k in range(0,6)];TXN=[0,5,9,13,17,20,25,29,34,38,43,47,51];CHT=['k%d'%k for k in TXN]+['c1','c2']
PH,SCR=phone(WHL+LST+MSG+CHT,P)
def base(k):
    for q,e in BS.items():tree(e,q==k)
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1=bpy.data.lights.new('p1','POINT');P1o=link(bpy.data.objects.new('p1',P1));P2=bpy.data.lights.new('p2','POINT');P2o=link(bpy.data.objects.new('p2',P2))
def point(o,loc=None,e=0,c='#ffffff',s=.06):
    o.hide_render=loc is None or e<=0
    if loc is not None:o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.data.shadow_soft_size=s
for l_ in(FL,F2,F3,P1o,P2o,SO):
    for c_ in list(l_.users_collection):c_.objects.unlink(l_)
    LC.objects.link(l_)
