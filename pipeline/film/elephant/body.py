exec(open("keys.py").read())
# ================================================================== HALF AN ELEPHANT (metres, pavement z=0, hedge along x at y=0, cut line x=0, camera looks to +y; his half x<0, mine x>0)
#HELP
#FUR
#KNIT
#LIGHT
#MITT
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
from skimage.measure import marching_cubes
skin=mat('skin','#e0a582',.5);YGL=knitm('ygl',c='#ffb81c');GCF=knitm('gcf',c='#1f8a4c');PGL=knitm('pgl',c='#ff6f9c')
def mitt(par,m,cm):
    e=empty('mitt',(0,0,0),par);a=grid('mf',mf,48,32,m,e);b=grid('tf',tf,24,18,m,e);c_=grid('cf',cf,64,12,cm,e);kuv(a,3,3);kuv(b,1.5,1.5);kuv(c_,6,1);return e
def setpts(o,pts):
    s=o.data.splines[0];P=s.points if s.type!='BEZIER' else s.bezier_points
    for q,p in zip(P,pts):q.co=(*p,1) if s.type!='BEZIER' else p
class Arm:
    def __init__(s,par,m,r,hand,fat=0):s.o=tube('arm',[(0,0,0),(0,0,-.1),(0,0,-.2),(0,0,-.3),(0,0,-.4)],r,m,par,rad=[1.45,1.30,1.1,.90,.80] if fat else [1.12,1.10,1.0,.86,.78],res=10);s.h=hand
    def set(s,S_,E_,H_,up=None,roll=0):
        S_,E_,H_=V(S_),V(E_),V(H_);d=(H_-E_).normalized();w=H_-d*.095;setpts(s.o,[S_,S_.lerp(E_,.55),E_,E_.lerp(w,.5),w]);s.h.location=H_;q=d.to_track_quat('Z','Y' if up is None else up);s.h.rotation_euler=(q@Quaternion((0,0,1),roll)).to_euler()
def loftb(n,T_,m,par,sq=.85,fold=0):
    T=smoothT(T_,6);K=len(T)-1
    def f(u,v):
        z,rx,ry,cy=T[min(K,int(round(v*K)))];a=2*pi*u;c,s_=math.cos(a),math.sin(a);k=1+fold*(1-v)**2*(.6*math.sin(7*a+1)+.4*math.sin(11*a+2));return(rx*k*math.copysign(abs(c)**sq,c),cy+ry*k*s_,z)
    return grid(n,f,84,K,m,par)
WHR=furmat('whr','#cfccd4','#ffffff',.5)
#HEADS
# ------------------------------------------------------------------ LEAVES: any shape from a distance field, covered in real leaves, each leaf can fly off
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def ell_(P,c,r):q=(P-np.array(c))/np.array(r);return (np.linalg.norm(q,axis=-1)-1)*min(r)
def cap_(P,a,b,ra,rb):
    a,b=np.array(a,float),np.array(b,float);d=b-a;u=np.clip(((P-a)@d)/float(d@d),0,1);return np.linalg.norm(P-a-u[...,None]*d,axis=-1)-(ra+(rb-ra)*u)
def box_(P,c,h,r):q=np.abs(P-np.array(c))-np.array(h)+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
def EL(P,part='all'):   # the elephant, looks to -x
    d=ell_(P,(-.10,0,1.72),(1.02,.60,.80));d=smin(d,ell_(P,(.52,0,1.76),(.80,.62,.92)),.12);d=smin(d,smin(ell_(P,(1.00,-.41,1.66),(.74,.47,.82)),ell_(P,(1.00,.41,1.66),(.74,.47,.82)),.03),.06)          # body, and a bum that is a bit big
    d=smin(d,ell_(P,(-.98,0,2.12),(.47,.44,.52)),.10)
    for x,y,r in((-.56,-.24,.235),(-.46,.26,.22),(.78,-.26,.27),(.88,.26,.25)):d=smin(d,cap_(P,(x,y,.30),(x,y,1.3),r,r*1.05),.07)
    T=[(-1.26,0,1.96,.205),(-1.47,0,1.68,.175),(-1.64,0,1.72,.150),(-1.70,0,2.00,.130),(-1.63,0,2.32,.115),(-1.66,0,2.58,.105),(-1.78,0,2.72,.115)]
    for a,b in zip(T,T[1:]):d=smin(d,cap_(P,a[:3],b[:3],a[3],b[3]),.05)
    return d
def EAR(P):   # local: hinge at the origin, the ear lies to +x
    x,y,z=P[...,0]-.40,P[...,1],P[...,2];r=np.sqrt((x/.47)**2+((z+.10*(x/.47))/(.62-.10*(x/.47)))**2);return np.maximum((r-1)*.42,np.abs(y+.05*np.sin(z*5+x*3))-.050)*.9
def BASE(P,x0,x1):return box_(P,((x0+x1)/2,0,.20),((x1-x0)/2,.40,.22),.05)
def LOW(P):return np.maximum(smin(EL(P),BASE(P,-1.75,1.75),.05),0*P[...,0]-9)
def GIR(P):
    d=cap_(P,(-.62,1.25,.8),(-.95,1.25,3.95),.34,.19);d=smin(d,ell_(P,(-1.08,1.25,4.12),(.30,.20,.22)),.08);d=smin(d,ell_(P,(-1.36,1.25,4.02),(.20,.145,.135)),.08)
    for y in(-.10,.10):d=smin(d,cap_(P,(-.98,1.25+y,4.25),(-.94,1.25+y*1.3,4.52),.045,.040),.03);d=np.minimum(d,ell_(P,(-.94,1.25+y*1.3,4.56),(.075,.075,.075)))
    d=smin(d,cap_(P,(-.86,1.07,4.20),(-.66,.92,4.30),.060,.035),.03);d=np.minimum(d,box_(P,(-.85,1.25,1.3),(.75,.45,1.35),.06));return d
def surf(F,lo,hi,res=.045):
    ax=[np.arange(l,h,res) for l,h in zip(lo,hi)];X=np.stack(np.meshgrid(*ax,indexing='ij'),-1);v,f,_,_=marching_cubes(F(X).astype('f4'),0);return v*res+np.array(lo),f
def sample(v,f,n,seed,F=None,back=.45):
    R=np.random.default_rng(seed);a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];N=np.cross(b-a,c-a);A=np.linalg.norm(N,axis=1)+1e-12;N/=A[:,None];m=(a+b+c)/3
    if F is not None and np.mean(F(m+N*.02)-F(m-N*.02))<0:N=-N
    w=A*(N[:,1]<back);k=R.choice(len(f),n,p=w/w.sum());r1,r2=np.sqrt(R.random(n)),R.random(n);P=a[k]*(1-r1)[:,None]+b[k]*(r1*(1-r2))[:,None]+c[k]*(r1*r2)[:,None];return P,N[k]
LM=mat('leafm','#ffffff',.42,coat=.15);_N,_L=nodes(LM);_a=_N.new('ShaderNodeAttribute');_a.attribute_name='lc';_L.new(_a.outputs['Color'],B_(LM,'Base Color'));_L.new(_a.outputs['Color'],B_(LM,'Emission Color'));B_(LM,'Emission Strength').default_value=.05
CORE=mat('core','#12300f',.95)
def pal(cs):return np.array([lin(c)[:3] for c in cs])
GR1=pal(['#3f9a2c','#56b336','#2f8a2a','#79c840','#48a52f']);GR2=pal(['#2c6a1e','#4b8420','#3a7a1e','#7a8f22','#8a7a2a','#2a5c20','#5f9a2a']);SPOT=pal(['#f2d21e','#ffe23a','#e6c41c'])
class Fol:
    def __init__(s,name,P,N,size,cols,par,seed=1,loose=.35,out=.03,keepnorm=False):
        R=np.random.default_rng(seed);n=s.n=len(P);s.P=P+N*R.uniform(-.6,1.0,n)[:,None]*out;s.N=N;t=N*.55+R.normal(size=(n,3))*loose+np.array((0,0,.25));u=R.normal(size=(n,3));u-=N*(u*N).sum(1)[:,None]*.75;u/=np.linalg.norm(u,axis=1)[:,None];t=u+t*.55;t/=np.linalg.norm(t,axis=1)[:,None]
        w=np.cross(N+R.normal(size=(n,3))*loose,t);w/=np.linalg.norm(w,axis=1)[:,None]+1e-9;k=np.cross(t,w);sz=size*R.uniform(.65,1.3,n)[:,None]
        s.Q=np.stack([-t*sz,w*sz*.55+k*sz*.22-t*sz*.1,t*sz,-w*sz*.55+k*sz*.22-t*sz*.1],1).astype('f4')
        me=bpy.data.meshes.new(name);I_=np.arange(n)*4;F=np.stack([np.stack([I_,I_+1,I_+2],1),np.stack([I_,I_+2,I_+3],1)],1).reshape(-1);me.vertices.add(4*n);me.loops.add(len(F));me.polygons.add(2*n);me.loops.foreach_set('vertex_index',F);me.polygons.foreach_set('loop_start',np.arange(2*n)*3);s.me=me
        s.col=cols[R.integers(0,len(cols),n)]*R.uniform(.72,1.18,n)[:,None];s.r=R.random(n);s.o=link(bpy.data.objects.new(name,me),par,LM);s.at=me.attributes.new('lc','FLOAT_COLOR','POINT');s.R=R;s.key=None;s.set();s.paint(0);me.update(calc_edges=True)
    def set(s,P=None,vis=None,Q=None):
        P=s.P if P is None else P;v=P[:,None]+(s.Q if Q is None else Q)
        if vis is not None:v=np.where(vis[:,None,None],v,np.array((0,3.0,-5.)))
        s.me.vertices.foreach_set('co',v.astype('f4').reshape(-1));s.me.update()
    def paint(s,snow=0,warm=0,col=None):
        if s.key==(snow,warm):return
        s.key=(snow,warm);c=(s.col if col is None else col).copy()
        if warm:c=c*(1-warm)+warm*pal(['#c8a020'])[0]*(.6+.8*s.r)[:,None]
        if snow:m=(s.N[:,2]+.35*(s.r-.5)>1.02-.62*snow);c=np.where(m[:,None],np.array((.86,.91,1.0))*(.85+.2*s.r)[:,None],c)
        s.at.data.foreach_set('color',np.concatenate([np.repeat(c,4,0),np.ones((4*s.n,1))],1).astype('f4').reshape(-1))
def fly(F,P0,tr,t,vis_after=.16,g=3.2):   # leaf i is cut at tr[i]: most disappear, some whirl down and stay on the ground
    a=t-tr;c=a>0;k=F.r<vis_after;v=F.vel;q=np.maximum(a,0)[:,None];P=P0+v*q*np.exp(-q*.8)-np.array((0,0,g))*.5*q*q;P[:,2]=np.maximum(P[:,2],.015+.02*F.r);F.set(P,~c|k)
def core(name,F,lo,hi,par,res=.06):v,f=surf(F,lo,hi,res);return mesh(name,v.tolist(),[tuple(int(j) for j in q) for q in f],CORE,par)
# ================================================================== A the front gardens
CA=setcol('A');A=empty('A')
LO,HI=(-2.0,-1.0,-.1),(2.05,1.0,3.2)
hisF=lambda P:np.maximum(LOW(P),P[...,0]+.012);myF=lambda P:np.maximum(LOW(P),.012-P[...,0])
bxL=lambda P:np.maximum(box_(P,(-.9,0,1.42),(.90,.64,1.52),.05),P[...,0]+.012);bxR=lambda P:np.maximum(box_(P,(.9,0,1.42),(.90,.64,1.52),.05),.012-P[...,0])
def mk(name,F,n,size,cols,seed,bk=.45,**k):v,f=surf(F,LO,HI,.045);P,N=sample(v,f,n,seed,F,bk);return Fol(name,P,N,size,cols,A,seed,**k)
HIS=mk('his',hisF,64000,.021,GR1,1,loose=.28,out=.022);MYE=mk('mye',myF,92000,.021,GR1,2,2,loose=.28,out=.022);_q=(np.exp(-(MYE.P[:,1]/.085)**2)*(MYE.P[:,0]>.9)*(MYE.P[:,2]>.85))[:,None];MYE.col=MYE.col*(1-.72*_q);MYE.key=None;MYE.paint(0);BXL=mk('bxl',bxL,60000,.022,GR1,3);BXR=mk('bxr',bxR,60000,.022,GR1,4)
off_=lambda F,d:(lambda P:F(P)+d)
pl=lambda F,d,q:(lambda P:np.maximum(F(P)+d,q*P[...,0]+.001))
bx0=lambda P:np.minimum(box_(P,(-.9,0,1.42),(.90,.64,1.52),.05),box_(P,(.9,0,1.42),(.90,.64,1.52),.05))
cHIS=core('chis',pl(LOW,.035,1),LO,HI,A);cMYE=core('cmye',pl(LOW,.035,-1),LO,HI,A);cBL=core('cbl',pl(lambda P:box_(P,(0,0,1.42),(1.80,.64,1.52),.05),.05,1),LO,HI,A);cBR=core('cbr',pl(lambda P:box_(P,(0,0,1.42),(1.80,.64,1.52),.05),.05,-1),LO,HI,A)
EARE=empty('eare',(-.93,-.47,2.10),A);_v,_f=surf(EAR,(-.25,-.25,-.85),(1.0,.25,.80),.03);_P,_N_=sample(_v,_f,40000,41,EAR,back=2);EARF=Fol('ear',_P,_N_,.021,pal(['#8fd02a','#a4dc34','#7fc228','#b8e244']),EARE,41,loose=.26,out=.018);cEAR=core('cear',lambda P:EAR(P)+.022,(-.25,-.25,-.85),(1.0,.25,.80),EARE,.03)
def ear(a):EARE.rotation_euler=(0,0,-.42+a)
# my jungle: the same box, swollen, with long shoots
def lumps(P):return np.array([.5+.5*nz.noise(V((p[0]*1.7,p[1]*1.7+4,p[2]*1.7)))+.35*nz.noise(V((p[0]*4.3,p[1]*4,p[2]*4.3))) for p in P])
v_,f_=surf(bxR,LO,HI,.045);Pj,Nj=sample(v_,f_,56000,7,bxR);lj=lumps(Pj);edge=np.clip(Pj[:,0]/.25,0,1);Dj=Nj*(lj*.62*edge+.03)[:,None];Dj[:,0]=np.maximum(Dj[:,0],-Pj[:,0]+.02)
R_=np.random.default_rng(9);ns=230;ix=R_.choice(len(Pj),ns,p=(edge+.02)/(edge+.02).sum());sp,sn,sl_=[],[],[]
for i in ix:
    p=Pj[i]+Dj[i];d=Nj[i]*.8+R_.normal(size=3)*.35+np.array((0,0,.55));d[0]=abs(d[0])*.7 if Pj[i][0]<.3 else d[0];d/=np.linalg.norm(d);L_s=R_.uniform(.22,.80);bend=R_.normal(size=3)*.35+np.array((0,0,-.55));m=int(95*L_s)+20;u=np.sort(R_.random(m));q=p+np.outer(u*L_s,d)+np.outer(u**2*L_s*.5,bend);q+=R_.normal(size=(m,3))*.028;q[:,0]=np.maximum(q[:,0],.03);sp.append(q);sn.append(np.tile(d,(m,1))+R_.normal(size=(m,3))*.6);sl_.append(u)
Ps=np.concatenate(sp);Ns=np.concatenate(sn);Ns/=np.linalg.norm(Ns,axis=1)[:,None];sl_=np.concatenate(sl_)
JP=np.concatenate([Pj+Dj,Ps]);JN=np.concatenate([Nj,Ns]);J0=np.concatenate([Pj,Ps*.0+np.repeat(Pj[ix]-Nj[ix]*.1,[len(q) for q in sp],0)])
JUN=Fol('jun',JP,JN,.027,GR2,A,11,loose=.75,out=.05);cJ=core('cjun',lambda P:np.maximum(box_(P,(.92,0,1.40),(.90,.62,1.48),.10),.02-P[...,0]),LO,HI,A)
def jungle(g=1.0,t=0):   # g 0 = the box of September .. 1 = today; the shoots sway
    s_=.012*np.sin(t*1.9+JUN.P[:,2]*2+JUN.P[:,0]*3)*np.clip(JUN.P[:,2]/3,0,1);P=J0*(1-g)+JUN.P*g;P=P.copy();P[:,0]+=np.abs(s_);P[:,1]+=s_;JUN.set(P)
for F_,x_ in((JUN,1),(BXL,-1)):
    n=F_.n;F_.vel=np.stack([F_.R.normal(size=n)*.7+.3*x_,F_.R.uniform(-2.0,-.3,n),F_.R.uniform(.2,2.4,n)],1)
ord_=lambda F,x0:(F.P[:,0]-x0)   # cut order along x
# giraffe: dark leaves with golden patches
v_,f_=surf(GIR,(-1.8,.6,-.1),(.1,1.9,4.8),.045);P_,N_=sample(v_,f_,52000,21,GIR);GF=Fol('gir',P_,N_,.021,GR1,A,21,loose=.28,out=.02);vc=np.random.default_rng(5).uniform((-1.7,.7,2.5),(0,1.9,4.7),(150,3));dd=np.sort(np.linalg.norm(P_[:,None]-vc[None],axis=2),1)[:,:2];sm_=(P_[:,2]>2.72)&(dd[:,1]-dd[:,0]>.050);GF.col=np.where(sm_[:,None],SPOT[GF.R.integers(0,3,GF.n)]*(.8+.35*GF.r)[:,None],GF.col);GF.key=None;GF.paint(0)
cG=core('cg',off_(GIR,.035),(-1.8,.6,-.1),(.1,1.9,4.8),A)
blkb=mat('bead','#08080c',.05,coat=1)
EYE=empty('eye',(-1.12,-.425,2.24),A);ball('ey',.066,(0,0,0),blkb,EYE,40);ball('eh',.014,(-.022,-.058,.026),mat('eh','#ffffff',.2,emit=2.5),EYE,16)
GEY=empty('gey',(-1.16,1.055,4.16),A);ball('ey',.050,(0,0,0),blkb,GEY,32);ball('eh',.011,(-.016,-.044,.020),mat('eh','#ffffff',.2,emit=2.5),GEY,16)
TAIL=empty('tail',(1.55,-.0,2.20),A);rp=mat('rope','#d9b26a',.9,bump=.8,scale=60,c2='#a87a3a');TLo=tube('tl',[(0,0,0),(.10,-.02,-.10),(.13,-.03,-.32),(.10,-.03,-.52)],.022,rp,TAIL);TUF=empty('tuf',(.10,-.03,-.52),TAIL);fur('tuft',[((0,0,-.02),(.035,.035,.05))],900,.13,(0,0,-1),furmat('tufm','#8a5a22','#e0b060'),TUF,4,.25,.01,.5,None,.0016,.2)
# ---- the post with two arms, so nobody has to ask whose half it is
white=mat('wpaint','#f6f1ea',.45,coat=.2);POST=empty('post',(0,-.78,0),A);box('po',(.07,.07,1.02),(0,0,.51),white,POST,.008);ball('pk',.055,(0,0,1.05),mat('redk','#e0243a',.3,coat=.7),POST,24)
def board(png,x,z,rx,flip):
    e=empty('bd',(0,-.045,z),POST);e.rotation_euler=(0,rx,0);w,h=.60,.20;c=mat('bk'+png,'#ffd23a' if 'his' in png else '#ffffff',.6);pts=[(0,h/2),(w*.86,h/2),(w,0),(w*.86,-h/2),(0,-h/2)];pts=[(flip*a,b) for a,b in pts];n=5;mesh('bm',[(a,y,b) for y in(-.012,.012) for a,b in pts],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],c,e,False);q=quad('bq',w*.84,h*.90,img('bi'+png,png,.6),e);q.location=(flip*w*.43,-.0135,-h*.45);return e
B1=board('b_his.png',0,.88,.03,-1);B2=board('b_my.png',0,.66,-.02,1)
# ---- ground
SLB=boxm('slab','slab.png',None,1.8,1.8,.85);GRD=box('gr',(40,9,.2),(0,-2.55,-.10),SLB,A,0);soil=mat('soil','#4a3322',.95,bump=.8,scale=30);box('so',(14,1.2,.2),(0,0,-.085),soil,A,0);GRS=box('gs',(14,3.6,.2),(0,2.4,-.09),mat('lawn','#4f9a34',.95,bump=.8,scale=40),A,0)
SNG=grid('sng',lambda u,v:(-16+23*u,-9.5+13.5*v,.055+.030*nz.noise(V((u*24,v*24,2)))+.022*nz.noise(V((u*80,v*80,5)))),330,210,mat('snow','#f2f5ff',.75,bump=.3,scale=25),A)
FPR=empty('fpr',(0,0,0),A);fpm=mat('fpm','#b4c2e4',.95)
for (x0,y0,x1,y1,sz,st) in((-1.5,-8.6,-.58,-3.45,1.0,.42),(-.9,-8.6,.04,-3.30,.66,.27),(1.9,-8.2,1.05,-1.9,.9,.40)):
    L_p=math.hypot(x1-x0,y1-y0);dx,dy=(x1-x0)/L_p,(y1-y0)/L_p
    for i in range(int(L_p/st)):
        q_=1 if i%2 else -1;x_,y_=x0+dx*i*st-dy*q_*.09*sz,y0+dy*i*st+dx*q_*.09*sz
        for a_,b_,c_ in((.0,.050,.075),(-.105,.040,.048)):o=ball('fp',(b_*sz,c_*sz,.012),(x_+dx*a_*sz,y_+dy*a_*sz,.072),fpm,FPR,16)
_r=np.random.default_rng(3);def_=3000;LP=np.stack([_r.uniform(-2.6,2.6,def_),_r.uniform(-2.4,-.45,def_),_r.uniform(.006,.02,def_)],1);LIT=Fol('lit',LP,np.tile((0,0,1.),(def_,1)),.034,pal(['#e88a1e','#d8601a','#f2b62a','#b8451a']),A,31,loose=.25,out=.004)
# ---- two houses under one roof
LAV=mat('lavw','#a98cf0',.9,bump=.10,scale=70);COR=mat('corw','#ff8260',.9,bump=.10,scale=70);RF=boxm('rf','roof.png',None,1.6,1.6,.7)
H_=empty('hou',(0,3.3,0),A);WN=[]
for s_,m_,w_,wn_,dc in((-1,LAV,'w_l.png','w_ln.png','#ffc81e'),(1,COR,'w_r.png','w_rn.png','#0f8a7a')):
    box('hw',(3.6,.3,5.1),(s_*1.8,.15,2.55),m_,H_,0)
    for x,z,w,h in((s_*.95,3.10,1.0,1.28),(s_*2.55,3.10,.95,1.28),(s_*.95,.85,1.15,1.35)):
        e=empty('wi',(x,-.02,z),H_)
        for a in(-1,1):box('wf',(.08,.12,h+.16),(a*(w/2+.04),0,h/2),white,e,.008);box('wf',(w,.12,.08),(0,0,h/2+a*(h/2+.04)),white,e,.008)
        box('wm',(.04,.08,h),(0,-.01,h/2),white,e,.004);box('wm',(w,.08,.04),(0,-.01,h*.6),white,e,.004);box('ws',(w+.3,.22,.07),(0,-.05,-.10),white,e,.01);q=quad('wd',w,h,img('wd%s'%w_,w_,.15) if 'wd'+w_ not in bpy.data.materials else bpy.data.materials['wd'+w_],e)
        if 'wn'+wn_ not in bpy.data.materials:mn=imgmat('wn'+wn_,I(wn_),1.6 if s_<0 else .25,.3);mn.cycles.emission_sampling='NONE'
        q2=quad('wn',w,h,bpy.data.materials['wn'+wn_],e);WN.append((q,q2))
    d_=empty('dr',(s_*2.55,-.02,0),H_);dm=mat('door'+dc,dc,.28,coat=.8);box('do',(.92,.06,2.05),(0,0,1.02),dm,d_,.01);[box('dj',(.1,.14,2.2),(a*.51,0,1.1),white,d_,.01) for a in(-1,1)];box('dt',(1.12,.14,.1),(0,0,2.13),white,d_,.01)
    n_=quad('nu',.34,.34,img('nu%d'%s_,'n7.png' if s_<0 else 'n9.png',.4),H_);n_.location=(s_*1.72,-.02,2.35)
for c_,m_,wk in((-5.4,mat('mnt','#7fd9c0',.9,bump=.1,scale=70),'w_r.png'),(-9.0,mat('yew','#ffc24a',.9,bump=.1,scale=70),'w_l.png'),(-12.6,mat('rsw','#ff9fb8',.9,bump=.1,scale=70),'w_r.png'),(-16.2,LAV,'w_l.png')):
    box('hw',(3.6,.3,5.1),(c_,.15,2.55),m_,H_,0)
    for x,z in((c_-.9,3.1),(c_+.9,3.1),(c_-.9,.85)):box('wf',(1.16,.10,1.44),(x,-.02,z+.64),white,H_,.01);q=quad('wd',1.0,1.28,bpy.data.materials['wd'+wk],H_);q.location=(x,-.075,z);[box('wm',d_,(x,-.08,z+.64),white,H_,.003) for d_ in((.04,.04,1.28),(1.0,.04,.04))]
    box('do',(.92,.1,2.05),(c_+.9,-.02,1.02),mat('dx','#1f4fb8',.3,coat=.7),H_,.01);box('pip',(.09,.10,5.1),(c_+1.8,-.05,2.55),white,H_,.02)
box('ev',(14.6,.5,.16),(-10.8,-.12,5.15),white,H_,.02)
box('pip',(.09,.10,5.1),(0,-.05,2.55),white,H_,.02);box('ev',(7.4,.5,.16),(0,-.12,5.15),white,H_,.02);mesh('ro',[(-3.7,-.30,5.2),(3.7,-.30,5.2),(3.7,2.2,7.3),(-3.7,2.2,7.3)],[(0,1,2,3)],RF,H_,False);RSN=mesh('rsn',[(-3.7,-.46,5.20),(3.7,-.46,5.20),(3.7,2.2,7.36),(-3.7,2.2,7.36)],[(0,1,2,3)],mat('snow','#f2f5ff',.75),H_,False)
_m=imgmat('wme',I('w_me.png'),1.9,.3);_m.cycles.emission_sampling='NONE';WME=quad('wme',1.0,1.28,_m,H_);WME.location=(.95,-.035,3.10)
SKY={}
for k_ in('sep','oct','win','jan','ngt'):
    m_=imgmat('sk'+k_,I(f'sk_{k_}.png'),1.0 if k_!='ngt' else .9,1);m_.cycles.emission_sampling='NONE';q=quad('sk',22,34,m_,A);q.location=(0,14,-8);SKY[k_]=q
# ---- what my half has eaten
def fence(par,x0,x1,m=white):
    for z in(.30,.78):box('ra',(x1-x0,.025,.07),((x0+x1)/2,.02,z),m,par,.006)
    n=int(round((x1-x0)/.13))
    for i in range(n):
        x=x0+(i+.5)*(x1-x0)/n;box('pk',(.075,.022,.92),(x,0,.50),m,par,.006);o=box('pt',(.053,.022,.053),(x,0,.955),m,par,.003);o.rotation_euler=(0,pi/4,0)
GAT=empty('gate',(1.62,-.55,0),A);GAH=empty('gah',(0,0,0),GAT);fence(GAH,.0,.86);box('gp',(.13,.13,1.25),(-.07,0,.62),white,GAT,.012);ball('gk',.085,(-.07,0,1.30),white,GAT,24);_n=quad('gn',.30,.30,img('gn9','n9.png',.4),GAH);_n.location=(.43,-.022,.42)
GA2=empty('ga2',(-1.62,-.55,0),A);_h=empty('g2h',(0,0,0),GA2);fence(_h,-.86,0);box('gp',(.13,.13,1.25),(.07,0,.62),white,GA2,.012);ball('gk',.085,(.07,0,1.30),white,GA2,24);_n=quad('gn',.30,.30,img('gn7','n7.png',.4),_h);_n.location=(-.43,-.022,.42)
BIK=empty('bik',(.62,-.74,0),A);rub=mat('rub','#15151a',.7);tq=mat('tq','#14b8c4',.25,coat=.9);RW=.31
def wheel(par,x):
    e=empty('wh',(x,0,RW),par);tube('ty',[(RW*math.cos(a),0,RW*math.sin(a)) for a in np.linspace(0,2*pi,37)[:-1]],.021,rub,e,cyc=True);tube('ri',[((RW-.03)*math.cos(a),0,(RW-.03)*math.sin(a)) for a in np.linspace(0,2*pi,37)[:-1]],.010,chrome,e,cyc=True);[tube('sp',[(.02*math.cos(a+.3),0,.02*math.sin(a+.3)),((RW-.03)*math.cos(a),0,(RW-.03)*math.sin(a))],.0022,chrome,e) for a in np.linspace(0,2*pi,19)[:-1]];ball('hu',.026,(0,0,0),chrome,e,16);return e
WH1=wheel(BIK,0);WH2=wheel(BIK,1.0)
for a,b,r in(((0,0,RW),(.17,0,.86),.017),((.14,0,.78),(.62,0,.74),.020),((.14,0,.70),(.50,0,.30),.022),((.62,0,.74),(.50,0,.30),.019),((.50,0,.30),(1.0,0,RW),.014),((.62,0,.72),(1.0,0,RW),.012),((.62,0,.74),(.65,0,.90),.013),((.17,0,.86),(.19,0,1.02),.014)):tube('fr',[a,b],r,tq if r>.0135 else chrome,BIK)
tube('hb',[(.10,-.28,1.06),(.18,-.20,1.05),(.19,0,1.02),(.18,.20,1.05),(.10,.28,1.06)],.013,chrome,BIK);[tube('gp',[(.10,q*.28,1.06),(.04,q*.33,1.065)],.020,mat('grip','#ff5f8f',.6),BIK) for q in(-1,1)];cush('sad',.26,.16,.08,(.66,0,.93),(0,0,0),.05,mat('sadm','#7a3a1a',.5,coat=.3),BIK)
BEL=empty('bel',(.165,-.17,1.085),BIK);ball('be',(.042,.042,.032),(0,0,.01),mat('belm','#ffcf3a',.15,metal=1),BEL,28)
bsk=mat('bsk','#c98a48',.85,bump=.9,scale=50);BK_=empty('bk',(-.10,0,.80),BIK);grid('bb',lambda u,v:((.13+.03*v)*math.copysign(abs(math.cos(2*pi*u))**.5,math.cos(2*pi*u)),(.17+.03*v)*math.copysign(abs(math.sin(2*pi*u))**.5,math.sin(2*pi*u)),.22*v+.004*math.cos(u*2*pi*24)),96,12,bsk,BK_);tube('bt',[(.16*math.copysign(abs(math.cos(a))**.5,math.cos(a)),.20*math.copysign(abs(math.sin(a))**.5,math.sin(a)),.22) for a in np.linspace(0,2*pi,41)[:-1]],.012,bsk,BK_,cyc=True)
# the postman: two legs, a cap, letters
PSM=empty('psm',(.95,-.62,1.52),A);navy=mat('navy','#1c2f6e',.85,bump=.2,scale=90);refl=mat('refl','#e8ecf2',.3,emit=.12);shoe=mat('shoe','#141214',.22,coat=.9);sol=mat('sol','#5a4030',.8)
class Leg:
    def __init__(s,x):
        s.e=empty('lg',(x,0,0),PSM);s.k=empty('kn',(0,-.30,-.04),s.e);tube('th',[(0,.35,.02),(0,0,.01),(0,-.30,-.04)],.088,navy,s.e,res=10);ball('kb',.086,(0,-.30,-.04),navy,s.e,28);tube('sh',[(0,0,0),(0,-.05,-.20),(0,-.06,-.36)],.076,navy,s.k,rad=[1.1,1.0,1.02],res=10);tube('rf',[(0,-.055,-.23),(0,-.058,-.28)],.0785,refl,s.k,res=10);tube('so',[(0,-.06,-.34),(0,-.06,-.43)],.046,mat('sock','#e0243a',.9),s.k,res=8)
        f=s.f=empty('ft',(0,-.06,-.43),s.k);ball('s1',(.050,.125,.046),(0,-.065,-.020),shoe,f,32);ball('s2',(.046,.060,.060),(0,.015,.0),shoe,f,24);box('s3',(.084,.215,.018),(0,-.055,-.058),sol,f,.008)
LG=[Leg(-.14),Leg(.14)]
def legs(t,k=1):
    for i,l in enumerate(LG):a=math.sin(t*9+i*2.6);l.e.rotation_euler=(-.10+.12*a*k,0,(-.10,.10)[i]);l.k.rotation_euler=(.35+.50*math.sin(t*9+i*2.6+1.1)*k,0,0);l.f.rotation_euler=(.2*math.sin(t*11+i*3)*k,0,0)
PCAP=empty('pcap',(1.0,-.42,3.10),A);lathe('pc',spl([(.120,0),(.126,.02),(.145,.075),(.14,.10),(0,.115)],4),navy,(0,0,0),PCAP,40);lathe('pb',[(.1265,.002),(.1285,.032)],mat('redb','#e0243a',.6),(0,0,0),PCAP,40);grid('pv',lambda u,v:((.125+.075*v*math.sin(pi*u))*math.cos(pi*(1+u)),(.125+.085*v*math.sin(pi*u)**.7)*math.sin(pi*(1+u)),.006-.03*v*math.sin(pi*u)),30,6,shoe,PCAP);ball('pbd',(.022,.008,.022),(0,-.135,.052),brass,PCAP,16)
LET=[]
for i,(x,y,rz) in enumerate(((.55,-1.15,.5),(.88,-1.35,-.4),(1.2,-1.1,.9),(1.38,-1.42,.1),(.70,-1.62,-.9))):q=quad('le',.22,.15,img('let%d'%(i%2),('let.png','let2.png')[i%2],.7) if 'let%d'%(i%2) not in bpy.data.materials else bpy.data.materials['let%d'%(i%2)],A,True);q.location=(x,y,.030+.003*i);q.rotation_euler=(0,0,rz);LET.append(q)
# a robin for the trunk
ROB=empty('rob',(-1.80,-.02,2.845),A);ball('rb',(.052,.040,.044),(0,0,.045),mat('rbb','#8a6238',.9),ROB,32).rotation_euler=(0,-.35,0);ball('rc',(.036,.036,.038),(-.026,0,.040),mat('rbr','#ff5a1c',.9),ROB,28);RHD=empty('rhd',(-.030,0,.088),ROB);ball('rh',(.032,.030,.030),(0,0,0),mat('rbb','#8a6238',.9),RHD,28);ball('rf',(.026,.0255,.024),(-.010,0,-.006),mat('rbr','#ff5a1c',.9),RHD,24);[ball('re',.0055,(-.016,q*.024,.008),blkb,RHD,12) for q in(-1,1)];tube('rk',[(-.030,0,0),(-.048,0,-.003)],.0045,blk,RHD,rad=[1,.2]);o_=box('rt',(.075,.026,.008),(.072,0,.062),mat('rbb','#8a6238',.9),ROB,.003);o_.rotation_euler=(0,-.5,0);[tube('rl',[(0,q*.014,.012),(-.004,q*.014,-.012)],.003,blk,ROB) for q in(-1,1)]
# ------------------------------------------------------------------ shears, blades point to +z, pivot at the origin
stl=mat('steel','#cfd6de',.16,metal=1);ash=wood_('ash','#d99a52',2.0,.45,.3)
class Shears:
    def __init__(s,par,glove,cuff,sleeve,arms=True):
        s.P=empty('shr',(0,0,0),par);s.h=[];s.A=[]
        for q in(-1,1):
            e=empty('sb',(0,q*.004,0),s.P);mesh('bl',[(q*.012,-.002,-.02),(q*.042,-.002,.03),(q*.036,-.002,.20),(q*.004,-.002,.31),(-q*.010,-.002,.02),(q*.012,.002,-.02),(q*.042,.002,.03),(q*.036,.002,.20),(q*.004,.002,.31),(-q*.010,.002,.02)],[(0,1,2,3,4),(9,8,7,6,5),(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9)],stl,e,False);tube('ta',[(q*.012,0,-.01),(-q*.03,0,-.08),(-q*.045,0,-.14)],.010,stl,e);tube('hn',[(-q*.045,0,-.13),(-q*.060,0,-.22),(-q*.075,0,-.38)],.018,ash,e,rad=[.9,1.15,.95]);s.h.append((e,q))
            if arms:s.A.append(Arm(par,sleeve,.060,mitt(par,glove,cuff),1))
        ball('pv',(.017,.010,.017),(0,-.006,0),brass,s.P,20)
    def set(s,loc,rot,op,elb=((-.42,-.25,-.55),(.42,-.25,-.55)),sh=((-.55,-.9,-1.0),(.55,-.9,-1.0))):   # op = opening angle; elb/sh relative to the pivot
        s.P.location=loc;s.P.rotation_euler=rot;M=Euler(rot).to_matrix();
        for (e,q) in s.h:e.rotation_euler=(0,q*op,0)
        for i,a in enumerate(s.A):
            q=-1 if i==0 else 1;hq=-q   # blade q has its handle on the other side
            h=V(loc)+M@(Matrix.Rotation(hq*op,3,'Y')@V((q*.070,-.012,-.32)));a.set(V(loc)+V(sh[i]),V(loc)+V(elb[i]),h)
PJ=boxm('pjm','pj.png',None,.10,.10,.9);BLK=knitm('artk',c='#1f4fb8');BLW=mat('blw','#1f4fb8',.95,sheen=.5,bump=.7,scale=110)
SHA=Shears(A,YGL,GCF,BLW);SHM=Shears(A,PGL,PGL,PJ)
# ------------------------------------------------------------------ Arthur and his granddaughter, from behind
ORG=knitm('orgk',c='#ff8a1c');ORW=knitm('orw',c='#fff3dc')
def bhat(par,at,k=1.0,c=ORG,c2=ORW,pc='#fff3dc'):
    e=empty('ht',at,par);e.scale=(k,)*3;kuv(grid('hd',lambda u,v:((lambda a,r:(.098*r*math.cos(a),.112*r*math.sin(a),.02+.135*math.sin(v*pi/2)))(2*pi*u,math.cos(v*pi/2)**.55)),60,20,c,e),9,3);kuv(grid('hb',lambda u,v:((.100+.014*math.sin(pi*v))*math.cos(2*pi*u),(.114+.014*math.sin(pi*v))*math.sin(2*pi*u),-.005+.055*v),64,10,c2,e),10,1);ball('pb',.030,(0,0,.185),mat('pmb'+pc,pc,.95),e,16);fur('pf',[((0,0,.185),(.036,)*3)],1700,.030,lambda p:tuple((p-np.array((0,0,.185)))/np.linalg.norm(p-np.array((0,0,.185)))),mat('pmb'+pc,pc,.95),e,2,.95,.0008,.15,None,.0010,0);return e
ART=Man(A,BLK,whead,hand=YGL,cuff=GCF);[a_.o.data.materials.__setitem__(0,BLW) for a_ in ART.A];[o_.data.materials.__setitem__(0,BLW) for o_ in ART.B];AHT=bhat(ART.H,(0,-.006,-.004),1.10);kuv(grid('sc',lambda u,v:((.083+.034*math.cos(2*pi*v))*math.cos(2*pi*u),.005+(.088+.034*math.cos(2*pi*v))*math.sin(2*pi*u),.575+.036*math.sin(2*pi*v)),64,16,ORG,ART.T),9,2)
TRS=mat('trs','#6a5138',.95,bump=.3,scale=80)
ALG=empty('alg',(0,0,0),ART.P);[tube('al',[(q*.085,0,.02),(q*.095,0,-.42),(q*.100,0,-.72)],.092,TRS,ALG,rad=[1.1,.95,.9],res=10) for q in(-1,1)]
ABT=[]
for q in(-1,1):w_=welly(ALG,'#1f8a4c',1.0);w_.location=(q*.10,.10,-.90);w_.rotation_euler=(0,0,pi+q*.12);ABT.append(w_)
#COAT
KID,KHD,KM=coat('KID',0,0,0,1.32,'#e8203a',True)
KLG=empty('klg',(0,0,0),A);[tube('kl',[(q*.075,0,.55),(q*.075,0,.24)],.050,mat('tig','#ffd23a',.95,sheen=.4),KLG,res=8) for q in(-1,1)]
for q in(-1,1):w_=welly(KLG,'#ffc81e',.82);w_.location=(q*.078,.10,0);w_.rotation_euler=(0,0,pi+q*.14)
def kid(x,y,rz=0,nod=0,yaw=0,tilt=0,dz=0):KID.location=(x,y,.56+dz);KID.rotation_euler=(0,0,rz);KHD.rotation_euler=(nod,tilt,yaw);KLG.location=(x,y,dz);KLG.rotation_euler=(0,0,rz)
LAD=empty('lad',(0,0,0),A);LADM=mat('ladm','#e0243a',.35,coat=.6)
for q in(-1,1):tube('lr',[(q*.21,0,0),(q*.21,0,4.2)],.026,LADM,LAD)
for i in range(14):tube('lg',[(-.21,0,.2+.29*i),(.21,0,.2+.29*i)],.019,LADM,LAD)
# ---- my window sill, the phone stands there and looks at the job
SIL=empty('sil',(.62,-4.6,0),A);box('sl',(2.2,.34,.05),(0,0,.975),white,SIL,.01);P2e=empty('pm',(0,0,1.0),SIL);_p,SC2=phone(['l0','l1'],P2e);_p.rotation_euler=(1.30,0,0);_p.location=(0,0,.078);box('st',(.05,.05,.06),(0,.045,.03),mat('stnd','#ffc63a',.3,coat=.6),P2e,.01)
MUG=empty('mug',(-.105,.05,1.0),SIL);lathe('mu',spl([(0,.002),(.032,.0),(.036,.006),(.037,.085),(.0345,.086),(.033,.02),(0,.018)],4),mat('mugm','#ff5f8f',.2,coat=.9),(0,0,0),MUG,44);tube('mh',[(.036,0,.070),(.062,0,.066),(.064,0,.036),(.036,0,.022)],.006,mat('mugm','#ff5f8f',.2,coat=.9),MUG);lathe('mt',[(0,.074),(.034,.074)],mat('tea','#7a3410',.1,coat=1),(0,0,0),MUG,30)
# ================================================================== B my shears on their nail (x=20)
CB=setcol('B');B0=empty('B0',(20,0,0));box('bw',(4,.1,4),(0,.05,1.2),COR,B0,0);SHB=Shears(B0,PGL,PGL,PJ,False);0
NTS=[]
for k,(x,z,r) in enumerate(((-.155,1.50,.08),(.150,1.46,-.10),(-.160,1.29,-.06),(.160,1.245,.09))):
    e=empty('nt',(x,-.006,z),B0);e.rotation_euler=(0,r,0);grid('ng',lambda u,v:(-.075+.15*u,-.004-.030*(1-v)**2.2,-.15*(1-v)),10,14,img('stm%d'%k,f'st{k}.png',.9),e);NTS.append(e)
WEB=empty('web',(.0,-.055,1.02),B0);wbm=mat('wbm','#ffffff',.4,emit=.35);_w=np.random.default_rng(2);AN=[i*2*pi/11+_w.uniform(-.1,.1) for i in range(11)];RA=[.145+_w.uniform(-.02,.03) for _ in AN]
for a,r in zip(AN,RA):tube('wr',[(0,0,0),(r*math.cos(a),.03,r*math.sin(a))],.0007,wbm,WEB)
for j in range(1,8):
    f_=j/8;P_w=[]
    for i,(a,r) in enumerate(zip(AN,RA)):b,r2=AN[(i+1)%11]+(2*pi if i==10 else 0),RA[(i+1)%11];P_w+=[(r*f_*math.cos(a),.03*f_,r*f_*math.sin(a)),((r+r2)/2*f_*.90*math.cos((a+b)/2),.03*f_,(r+r2)/2*f_*.90*math.sin((a+b)/2))]
    tube('wc',P_w,.0006,wbm,WEB,cyc=True)
SPI=empty('spi',(.03,-.008,.02),WEB);ball('s1',(.013,.010,.016),(0,0,0),blk,SPI,20);ball('s2',(.008,.007,.008),(0,-.002,-.018),blk,SPI,16);[tube('sl',[(0,0,-.012),(q*.018,-.010,-.004+.010*i),(q*.028,.002,-.018+.016*i)],.0012,blk,SPI) for q in(-1,1) for i in range(4)]
# ================================================================== P the phone at night
CP=setcol('P');P_0=empty('P_',(100,0,0));BEDM=mat('quil','#5a3aa8',.95,sheen=.5,bump=.6,scale=34);BED=grid('bd',lambda u,v:((u-.5)*2,(v-.5)*2,-.012+.010*nz.noise(V((u*7,v*6,1)))-.008),80,80,BEDM,P_0);PH_,SCR=phone(KEYS,P_0)
