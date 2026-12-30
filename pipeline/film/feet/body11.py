def I(p):return os.path.abspath(p)
def nn(x,y,s,z=3.1):return nz.noise(V((x*s,y*s,z)))
def emi(n,c,k):m=mat(n,c,.6,emit=k);m.cycles.emission_sampling='NONE';return m
def imgb(name,png,hpng=None,rough=.9,bump=.6,dist=.002,sheen=.0,rep=None,punch=1.0):   # picture + height map through UVs
    if name in MC:return MC[name]
    m=imgmat(name,I(png),0,rough);N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED');t=next(n for n in N if n.type=='TEX_IMAGE');t.name='pic'
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.5
    if punch!=1:hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=punch;L.new(t.outputs[0],hs.inputs['Color']);L.new(hs.outputs[0],b.inputs['Base Color'])
    if hpng:
        h=N.new('ShaderNodeTexImage');h.image=bpy.data.images.load(I(hpng));h.image.colorspace_settings.name='Non-Color';bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=dist;L.new(h.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    MC[name]=m;return m
def lamp(n,loc,e,c,r=.05,kind='POINT'):
    l=bpy.data.lights.new(n,kind);l.energy=e;l.shadow_soft_size=r;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;return o
def hide(o):[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')];return o
def rnd(a,b):return random.uniform(a,b)
random.seed(5)
# ================================================================== SOCKED FEET: one knitted tube that turns the corner at the heel
SK_=[(-.62,.062,.060,.070),(-.40,.058,.056,.068),(-.22,.045,.047,.050),(-.10,.037,.040,.040),(-.035,.034,.036,.043),(.010,.0335,.034,.056),(.050,.034,.035,.050),(.095,.036,.034,.033),(.140,.041,.030,.027),(.175,.0455,.024,.027),(.205,.0465,.019,.022),(.228,.043,.0165,.018),(.245,.034,.013,.014),(.255,.019,.008,.008),(.2585,.001,.001,.001)]
def tab(T,s):
    n=len(T)
    for i in range(n-1):
        if s<=T[i+1][0] or i==n-2:
            a,b,c,d=T[max(0,i-1)],T[i],T[i+1],T[min(n-1,i+2)];f=min(1,max(0,(s-b[0])/(c[0]-b[0])));q=[]
            for w in range(1,len(b)):
                m1=(c[w]-a[w])/(c[0]-a[0]+1e-9)*(c[0]-b[0]);m2=(d[w]-b[w])/(d[0]-b[0]+1e-9)*(c[0]-b[0]);f2=f*f;f3=f2*f;q.append((2*f3-3*f2+1)*b[w]+(f3-2*f2+f)*m1+(-2*f3+3*f2)*c[w]+(f3-f2)*m2)
            return q
def path(ss,flex,curl,drop):   # centre line in the y-z plane; heel stands on z=0; the shin comes from -y
    ds=.002;s0=-.70;n=int((.262-s0)/ds)+1;P=np.zeros((n,2));A=np.zeros(n)
    for i in range(n):
        s=s0+i*ds;b=sm((s+.050)/.085);A[i]=drop*(1-b)+b*(pi/2-flex)+curl*sm((s-.130)/.10)
    d=np.stack([np.cos(A),np.sin(A)],1)*ds;P=np.cumsum(d,0);k=int((.010-s0)/ds);P-=P[k];Y=np.interp(ss,s0+np.arange(n)*ds,P[:,0]);Z=np.interp(ss,s0+np.arange(n)*ds,P[:,1]);An=np.interp(ss,s0+np.arange(n)*ds,A);return Y,Z,An
class Foot:
    NU,NV=44,100
    def __init__(s,parent,name,k=1.0,side=1,cuff='me',seam=pi*.5,s0=-.155,leg=True,legr=1.0,legl=.62):   # side: +1 = big toe on the +x side
        s.k,s.side,s.seam,s.s0=k,side,seam,s0;s.e=empty('ft',(0,0,0),parent);s.r=empty('fr',(0,0,0),s.e);s.sock=None;s.legr=legr
        s.ss=np.concatenate([np.linspace(s0,.20,s.NV-24),np.linspace(.20,.2585,26)[1:]]);s.NVV=len(s.ss)-1
        ln=.2585-s0
        s.sock=grid('sock',lambda u,v:(u,v,0),s.NU,s.NVV,sockm(name),s.r,lambda u,v:(u,0));l=s.sock.data.uv_layers[0]
        for q in s.sock.data.loops:i=q.vertex_index;l.data[q.index].uv=((i%(s.NU+1))/s.NU,(s.ss[i//(s.NU+1)]-s0)/ln)
        s.leg=None
        if leg:
            s.ls=np.linspace(-legl,-.105,40);s.leg=grid('leg',lambda u,v:(u,v,0),64,39,imgb('pj'+cuff,f'p_{cuff}.png',None,.95,sheen=.25,punch=1.1),s.r,lambda u,v:(u*.60,v*.72));s.nsd=rnd(0,99)
        s.pose()
    def wear(s,name):s.sock.data.materials[0]=sockm(name)
    def pose(s,flex=.12,roll=0,curl=0,drop=.06,yaw=0):
        k=s.k
        def surf(ss,n,fn,extra=0):
            Y,Z,A=path(ss,flex,curl,drop);th=s.seam+2*pi*np.arange(n+1)/n;C,S_=np.cos(th),np.sin(th);R=np.array([tab(SK_,q) for q in ss]);w,a,b=R[:,0:1],R[:,1:2],R[:,2:3];bulge=1.0
            X=s.side*.0085*np.clip((ss-.08)/.12,0,1)[:,None]+w*np.sign(C)*np.abs(C)**.92;N=np.where(S_>0,b,a)*np.sign(S_)*np.abs(S_)**.95
            if extra:
                f=fn(ss[:,None],th[None]);X=X*f;N=N*f
            else:   # little toes are shorter than the big one
                sh=np.clip((ss-.17)/.08,0,1)[:,None]*np.clip(-(X*s.side)/.045,0,1)*.020;Y=Y[:,None]-sh*np.cos(A)[:,None];Z=Z[:,None]-sh*np.sin(A)[:,None];return np.stack([X,Y+N*np.sin(A)[:,None],Z-N*np.cos(A)[:,None]],2)
            return np.stack([X,Y[:,None]+N*np.sin(A)[:,None],Z[:,None]-N*np.cos(A)[:,None]],2)
        P=surf(s.ss,s.NU,None);s.sock.data.vertices.foreach_set('co',(P*k).reshape(-1));s.sock.data.update()
        if s.leg:
            sd=s.nsd
            def f(q,t):u=np.clip((q+.105)/-.5,0,1);return s.legr*(1.42+.30*u+.055*np.sin(q*58+2*np.sin(t+sd)+sd)*(1-.4*u)+.035*np.sin(3*t+q*17+sd)-.10*np.exp(-((q+.112)/.010)**2))
            P=surf(s.ls,64,f,1);P[...,2]=np.maximum(P[...,2],-.052);s.leg.data.vertices.foreach_set('co',(P*k).reshape(-1));s.leg.data.update()
        s.r.location=(0,0,.0545*k);s.r.rotation_euler=(0,roll,yaw)
    def at(s,x,y,z):s.e.location=(x,y,z)
def sockm(n):return imgb('sk'+n,f's_{n}.png','s_h.png',.92,.9,.0030,.25,punch=1.18)
# ================================================================== A the red living room
CA=setcol('A');A_=empty('A');WY=2.9
red=mat('wall','#c22a1c',.80,bump=.10,scale=130);skm=mat('skirt','#f3e6cd',.45,coat=.3);wal=mat('walnut','#6d3d1f',.32,bump=.05,scale=5,kind='wood',c2='#4d2a14',coat=.5)
WX0,WX1,WZ0,WZ1=-1.02,-.30,.98,2.10
def wallq(n,x0,x1,z0,z1,m):o=quad(n,x1-x0,z1-z0,m,A_);o.location=((x0+x1)/2,WY,z0);return o
wallq('w',WX1,2.6,0,3.2,red);wallq('w',-2.6,WX0,0,3.2,red);wallq('w',WX0,WX1,0,WZ0,red);wallq('w',WX0,WX1,WZ1,3.2,red);box('sk',(5.2,.03,.14),(0,WY-.015,.07),skm,A_,.006);box('rail',(5.2,.03,.05),(0,WY-.015,2.62),skm,A_,.008)
flo=quad('fl',5.2,4.4,mat('floor','#8a5a34',.35,bump=.08,scale=4,kind='wood',c2='#74451f',coat=.3),A_,True);flo.location=(0,.9,0)
# window: cream frame, a picture of the night behind the glass, redrawn for each frame
wf=mat('wfr','#fbf1dc',.4,coat=.4)
for x,z,w_,h_ in(((WX0+WX1)/2,WZ1+.03,.86,.07),((WX0+WX1)/2,WZ0-.03,.90,.06),(WX0-.03,(WZ0+WZ1)/2,.07,WZ1-WZ0+.12),(WX1+.03,(WZ0+WZ1)/2,.07,WZ1-WZ0+.12),((WX0+WX1)/2,(WZ0+WZ1)/2,.035,1.12),((WX0+WX1)/2,1.60,.72,.035)):box('wf',(w_,.06,h_),(x,WY-.005,z),wf,A_,.008)
box('sill',(.98,.17,.035),((WX0+WX1)/2,WY-.07,WZ0-.045),wf,A_,.008)
WM=bpy.data.materials.new('nightm');WM.use_nodes=True;_nt=WM.node_tree;[_nt.nodes.remove(x) for x in list(_nt.nodes)];_ti=_nt.nodes.new('ShaderNodeTexImage');_em=_nt.nodes.new('ShaderNodeEmission');_ou=_nt.nodes.new('ShaderNodeOutputMaterial');_nt.links.new(_ti.outputs[0],_em.inputs[0]);_nt.links.new(_em.outputs[0],_ou.inputs[0]);WM.cycles.emission_sampling='NONE'
nq=quad('night',1.0,1.4,WM,A_);nq.location=((WX0+WX1)/2,WY+.10,.86);hide(nq);nq.visible_camera=True;nq.visible_glossy=True
gl=quad('glass',.74,1.14,glassm('gls',refl=.7),A_);gl.location=((WX0+WX1)/2,WY+.02,WZ0-.01)
WLg=area('wl',((WX0+WX1)/2,WY-.12,1.55),(0,1.0,.5),0,.8,'#ffffff')
NW,NH=300,420;_wk=0;WI=None
def _sky():
    a=np.zeros((NH,NW,3),'f4');y=np.arange(NH)[:,None,None]/NH;a[:]=np.array(lin('#0a1446')[:3])*(1-y)+np.array(lin('#33408c')[:3])*y;r=np.random.default_rng(8)
    for _ in range(46):cv2.circle(a,(int(r.integers(0,NW)),int(r.integers(0,int(NH*.6)))),1,(float(r.uniform(.3,1)),)*3,-1,cv2.LINE_AA)
    sn=tuple(float(q) for q in lin('#aebfe8')[:3]);dk=tuple(float(q) for q in lin('#241f3c')[:3]);lw=tuple(float(q)*2.2 for q in lin('#ffb347')[:3])
    for x,w_,h_ in((-20,120,120),(90,95,165),(175,150,135)):
        t=NH-h_;cv2.rectangle(a,(x,t),(x+w_,NH),dk,-1);cv2.fillPoly(a,[np.array([(x-8,t),(x+w_+8,t),(x+w_-14,t-34),(x+14,t-34)])],sn,cv2.LINE_AA);cv2.rectangle(a,(x+w_-36,t-52),(x+w_-22,t-24),dk,-1)
        for i in range(2):
            for j in range(3):
                if (i*2+j+x)%3:cv2.rectangle(a,(x+18+i*42,t+16+j*42),(x+38+i*42,t+42+j*42),lw,-1)
    return a
SKY=_sky()
def night(bursts=(),k=1.0,spill=1.0):   # bursts: (u,v,colour,age,size), u from the left, v from the top
    global WI,_wk
    a=SKY.copy()*k;tot=np.zeros(3);L_=np.zeros_like(a)
    for u,v,c,age,sz in bursts:
        if not 0<=age<1.7:continue
        cc=np.array(lin(c)[:3],'f4');rn=np.random.default_rng(int(u*991+v*77));R_=sz*150*(1-math.exp(-age*3.6));fd=max(0,1-age/1.7)**1.1;cx,cy=u*NW,v*NH;q=np.zeros((NH,NW),'f4')
        for ring,num in((1,30),(.66,22),(.34,13)):
            o=rn.random()*6.28
            for i in range(num):
                an=o+6.283*i/num+rn.normal()*.05;rr=R_*ring*(1+rn.normal()*.06);g_=age*age*16;p=(cx+rr*math.cos(an),cy+rr*math.sin(an)+g_);p0=(cx+rr*.55*math.cos(an),cy+rr*.55*math.sin(an)+g_*.5);cv2.line(q,(int(p0[0]*8),int(p0[1]*8)),(int(p[0]*8),int(p[1]*8)),.55*(.7+.5*rn.random()),1,cv2.LINE_AA,3);cv2.circle(q,(int(p[0]*8),int(p[1]*8)),int(8*1.6),1.5,-1,cv2.LINE_AA,3)
        L_+=(q+1.6*cv2.GaussianBlur(q,(0,0),5))[...,None]*cc*fd*3.0+.20*np.exp(-(np.hypot(np.arange(NW)[None]-cx,np.arange(NH)[:,None]-cy)/(R_+20))**2)[...,None]*cc*fd;tot+=cc*fd*sz
    m=np.ones((NH,NW,1),'f4');a=a+L_*np.clip((NH-150-np.arange(NH))/24+1,0.12,1)[:,None,None].astype('f4');old=WI;_wk+=1;WI=bpy.data.images.new('nw%d'%_wk,NW,NH,float_buffer=True);WI.pixels.foreach_set(np.concatenate([a[::-1],m],2).astype('f4').reshape(-1));WI.update();_ti.image=WI
    if old:bpy.data.images.remove(old)
    mx=max(tot.max(),1e-6);WLg.data.energy=(2.2*k+150*min(1.3,mx))*spill;c=tot+np.array(lin('#4a5fc0')[:3])*.10*k;WLg.data.color=tuple(c/c.max())
# curtains
cum=mat('curt','#e9a21f',.95,sheen=.5,bump=.25,scale=170)
for k,x0 in((-1,WX0-.02),(1,WX1+.02)):grid('cu',lambda u,v,x0=x0,k=k:(x0+k*(-.06+.21*u),WY-.13+.028*math.sin(u*26+k)*(1-.2*v)+.012*math.sin(u*11+2),.62+1.62*v),70,6,cum,A_)
tube('rod',[(WX0-.30,WY-.13,2.26),(WX1+.24,WY-.13,2.26)],.013,brass,A_)
# THE CLOCK
CX,CZ,CR=.24,1.62,.335;CK=empty('ck',(CX,WY,CZ),A_);cg=empty('cg',(0,0,0),CK);cg.rotation_euler=(pi/2,0,0);mint=mat('mint','#2fb79c',.25,coat=.8)
lathe('crim',spl([(CR-.02,0),(CR+.030,0),(CR+.040,.030),(CR+.026,.066),(CR-.004,.074),(CR-.014,.060),(CR-.016,.030)]),mint,(0,0,0),cg,96);dq=grid('dial',lambda u,v:((u-.5)*2*CR*.985,(v-.5)*2*CR*.985,.024),1,1,imgmat('dial',I('dial.png'),0,.5),cg)
dq.data.clear_geometry();_n=72;_v=[(0,0,.024)]+[(CR*.985*math.cos(i*2*pi/_n),CR*.985*math.sin(i*2*pi/_n),.024) for i in range(_n)];dq.data.from_pydata(_v,[],[(0,i+1,(i+1)%_n+1) for i in range(_n)]);_uv=dq.data.uv_layers.new()
for q in dq.data.loops:p=_v[q.vertex_index];_uv.data[q.index].uv=(.5+p[0]/(2*CR*.985),.5+p[1]/(2*CR*.985))
HH_=empty('hh',(0,0,.034),cg);HM_=empty('hm',(0,0,.040),cg);HS_=empty('hs',(0,0,.046),cg);navy=mat('navy','#10181e',.75);B_(navy,'Specular IOR Level').default_value=.1
def hand(p,L,w,m,t=.35):o=mesh('hd',[(-w*.6,-L*.16,0),(w*.6,-L*.16,0),(w,L*.62,0),(0,L,0),(-w,L*.62,0)]+[(-w*.6,-L*.16,.004),(w*.6,-L*.16,.004),(w,L*.62,.004),(0,L,.004),(-w,L*.62,.004)],[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)],m,p,False);return o
hand(HH_,CR*.56,.017,navy);hand(HM_,CR*.84,.011,navy);must=mat('must','#f0a81c',.3,coat=.5);box('sec',(.005,CR*1.05,.003),(0,CR*.32,0),must,HS_,0);lathe('hub',[(0,.0),(.020,0),(.017,.012),(0,.014)],must,(0,0,.048),cg,32)
cgl=lathe('cglass',[(CR-.004,.056),(CR*.7,.064),(CR*.3,.069),(0,.070)],glassm('cgl',refl=.55,rough=.02),(0,0,0),cg,64);cgl.visible_shadow=False
def clock(h,m,s=0):HM_.rotation_euler=(0,0,-2*pi*m/60);HH_.rotation_euler=(0,0,-2*pi*(h+m/60)/12);HS_.rotation_euler=(0,0,-2*pi*s/60)
# sideboard with a lamp, a photo, a plant
SB=empty('sb',(.62,2.62,0),A_);box('c',(1.50,.44,.46),(0,0,.40),wal,SB,.012);[box('l',(.04,.04,.18),(x,y,.09),wal,SB,.004) for x in(-.68,.68) for y in(-.16,.16)]
for x in(-.50,0,.50):box('dr',(.46,.012,.38),(x,-.224,.40),mat('drw','#7d4a28',.32,bump=.05,scale=5,kind='wood',c2='#5c3418',coat=.5),SB,.006);ball('kn',.014,(x+.16*(x<=0)-.16*(x>0),-.240,.40),brass,SB,20)
LP=empty('lp',(.36,-.02,.63),SB);lathe('b',spl([(.075,0),(.068,.02),(.022,.035),(.050,.10),(.056,.15),(.030,.20),(.012,.23)]),mint,(0,0,0),LP,48);SHD=mat('lsh','#ffd9a0',.9,emit=2.2);SHD.cycles.emission_sampling='NONE';lathe('s',[(.090,.44),(.155,.22),(.153,.22),(.088,.44)],SHD,(0,0,0),LP,48);LL=lamp('lampl',(.98,2.50,.98),14,'#ffc27a',.10)
PF=empty('pf',(-.42,.02,.63),SB);PF.rotation_euler=(-.12,0,.15);box('f',(.15,.014,.19),(0,0,.095),brass,PF,.004);quad('q',.12,.16,imgmat('pfq',I('wed.png'),0,.4),PF).location=(0,-.0085,.015)
POT=empty('pot',(-.12,.04,.63),SB);lathe('p',spl([(.045,0),(.062,.05),(.066,.10),(.060,.10)]),mat('potm','#f0a81c',.35,coat=.6),(0,0,0),POT,40);lfm=mat('leaf','#2f7a3a',.45,coat=.2,c2='#1f5f2c',scale=30)
for i in range(26):
    a=i*2.4;l=rnd(.12,.24);h=rnd(.10,.26);p0=V((0,0,.09));p2=V((math.cos(a)*l*.6,math.sin(a)*l*.6,.09+h));p3=V((math.cos(a)*l,math.sin(a)*l,.06+h*.75));grid('lf',lambda u,v,p0=p0,p2=p2,p3=p3,a=a:tuple(p0*(1-v)**2+p2*2*v*(1-v)+p3*v*v+V((-math.sin(a),math.cos(a),0))*(u-.5)*.050*math.sin(pi*min(1,v*1.02))**.7),4,10,lfm,POT)
# balloons (gold), hang in the room at the children's midnight
bgm=[mat('bal%d'%i,c,.16,coat=1.0,metal=.0) for i,c in enumerate(('#f2b11c','#fff0d2','#2fb79c','#ff7a4a'))];BAL=empty('bal',(0,0,0),A_);BL_=[]
for i,(x,y,z,r) in enumerate(((-.42,2.45,2.02,.135),(-.70,2.55,1.78,.12),(-.20,2.6,1.76,.105),(.86,2.5,2.02,.13),(1.00,2.6,1.72,.11))):
    e=empty('b',(x,y,z),BAL);ball('bo',1,(0,0,0),bgm[(i*2+i//2)%4],e,40,lambda d,r=r:(d[0]*r,d[1]*r,d[2]*r*(1.18 if d[2]<0 else 1.08)-(.02*r if d[2]<-.98 else 0)));lathe('kn',[(.004,.0),(.014,-.018),(0,-.016)],bgm[(i*2+i//2)%4],(0,0,-r*1.18),e,16);tube('st',[(0,0,-r*1.2),(.02,0,-r*1.2-.25),(-.015,0,-r*1.2-.5),(.01,0,-r*1.2-.9)],.0016,white,e);BL_.append((e,V((x,y,z))))
def balloons(t,on=True):
    tree(BAL,on)
    for i,(e,p) in enumerate(BL_):e.location=p+V((.018*math.sin(t*1.3+i*1.9),0,.028*math.sin(t*1.7+i*2.3)));e.rotation_euler=(0,.05*math.sin(t*1.1+i),0)
# bunting over the wall
BUN=empty('bun',(0,0,0),A_);bp=[(-1.5+3.0*i/24,WY-.05,2.50-.10*math.sin(pi*((i/24*2)%1))) for i in range(25)];tube('bw',bp,.003,white,BUN)
for i in range(1,24):
    if i%12:x,y,z=bp[i];o=mesh('fl',[(-.045,0,0),(.045,0,0),(0,-.006,-.11)],[(0,1,2)],bgm[i%4],BUN,False);o.location=(x,y-.004,z)
# coffee table
TB=empty('tb',(0,1.28,0),A_);TZ=.42;twd=mat('tabw','#a8693a',.45,bump=.04,scale=4,kind='wood',c2='#8d5229',coat=.18);box('t',(1.30,.62,.035),(0,0,TZ-.0175),twd,TB,.012);[tube('l',[(x*.56,y*.24,TZ-.03),(x*.60,y*.27,.0)],.020,twd,TB,rad=[1,.6]) for x in(-1,1) for y in(-1,1)]
quad('rug',2.3,1.7,mat('rug','#1d7a78',.95,sheen=.5,bump=.9,scale=120),A_,True).location=(0,1.45,.004)
# the mug with the packets, the tag
MG=empty('mg',(.0,1.42,TZ),A_);lathe('m',spl([(0,.0),(.052,0),(.056,.01),(.058,.06),(.058,.125),(.061,.128),(.054,.126),(.052,.06),(.050,.012),(0,.012)]),mat('cream2','#fff1d6',.25,coat=.9),(0,0,0),MG,48);tube('h',[(.056,0,.105),(.098,0,.100),(.100,0,.045),(.057,0,.030)],.008,mat('cream2','#fff1d6'),MG);lathe('mb',[(.0590,.075),(.0595,.075),(.0595,.095),(.0590,.095)],mat('mbr','#d5311f',.3,coat=.8),(0,0,0),MG,48)
PK=[]
def packet(i,parent):
    e=empty('pk',(0,0,0),parent);box('b',(.064,.014,.232),(0,0,.116),mat('pkb%d'%i,('#0d1c58','#561164','#084a43','#8f1712','#101337','#0a3f78','#5e0c2a')[i],.4,coat=.5),e,.0015);q=quad('q',.0635,.2315,imgmat('pki%d'%i,I(f'pk_{i}.png'),0,.38),e);q.location=(0,-.0073,0);B_(MC['pkb%d'%i],'Coat Weight').default_value=.5;return e
for i,(x,y,ry,rx,z) in enumerate(((-.006,-.006,-.06,.10,.030),(-.026,.006,-.30,.08,.026),(.028,.004,.27,.09,.026),(-.036,.022,-.56,.04,.030),(.038,.020,.54,.04,.030),(.006,.028,.07,.0,.095),(.022,-.022,.13,.16,.022))):
    e=packet(i,MG);e.location=(x,y,z);e.rotation_euler=(-rx,ry,ry*.4);PK.append((e,V((x,y,z)),V((-rx,ry,ry*.4))))
def packets(n,drop=None,t=0):
    for i,(e,p,r) in enumerate(PK):tree(e,i<n);e.location=p+(V((0,0,.16*(1-sm(drop)))) if drop is not None and i==n-1 else V((0,0,0)))
TG=empty('tg',(.0,1.352,TZ+.030),A_);tq=quad('tq',.125,.0722,imgmat('tag',I('tag.png'),0,.8),TG);tq.rotation_euler=(-.10,.05,0);tube('ts',[(-.040,.0,.070),(-.048,.03,.095),(.0,.012,.112),(.048,.03,.095),(.040,.0,.070)],.0014,mat('twine','#c89a5a',.9),TG)
# what lies on the table: something else every year
IT={k:empty('it_'+k,(0,1.28,TZ),A_) for k in('bottle','bricks','cars','duck','crayons','cards','bowl','phones')}
e=IT['bottle'];b=empty('bt',(-.40,.12,0),e);lathe('b',spl([(0,0),(.028,0),(.030,.01),(.030,.05),(.026,.065),(.030,.08),(.030,.12),(.026,.13)]),mat('milk','#fdf8ee',.2,coat=.8),(0,0,0),b,32);lathe('r',spl([(.029,.125),(.030,.127),(.030,.147),(.020,.150),(.010,.158),(.007,.175),(.0,.180)]),mat('teat','#f2b52a',.4,coat=.4),(0,0,0),b,32)
def brick(e,x,y,z,c,r=0,n=2):
    m=mat('br'+c,c,.22,coat=.6);b=empty('br',(x,y,z),e);b.rotation_euler=(0,0,r);box('b',(.032*n,.032,.024),(0,0,.012),m,b,.0015);[lathe('s',[(0,.0045),(.0098,.0045),(.0098,0)],m,(-.016*(n-1)+.032*i,sy,.024),b,16) for i in range(n) for sy in(0,)]
for a in((-.43,.10,0,'#e23a2a',.2,3),(-.44,.10,.024,'#f2c01c',.25,2),(-.36,.18,0,'#2a7bd8',-.6,2),(.41,.12,0,'#38a84a',.5,3),(.40,.13,.024,'#e23a2a',.4,2),(.43,.02,0,'#f2c01c',-.3,2),(-.45,.10,.048,'#38a84a',.1,2)):brick(IT['bricks'],*a)
def car(e,x,y,r,c):
    b=empty('car',(x,y,0),e);b.rotation_euler=(0,0,r);m=mat('car'+c,c,.15,coat=1);box('b',(.092,.044,.018),(0,0,.018),m,b,.007);box('t',(.046,.038,.018),(-.004,0,.034),m,b,.008);box('w',(.047,.0385,.010),(-.004,0,.035),mat('cwin','#1b2a38',.08,coat=1),b,.004)
    for i in(-1,1):
        for j in(-1,1):o=lathe('wh',[(0,-.005),(.0105,-.005),(.0105,.005),(0,.005)],mat('tyre','#17171a',.6),(i*.028,j*.022,.0105),b,20);o.rotation_euler=(pi/2,0,0)
car(IT['cars'],-.42,.14,.5,'#1f8f86');car(IT['cars'],.42,.10,-.7,'#f2b11c');car(IT['cars'],-.36,.24,2.4,'#e23a2a')
e=IT['duck'];d_=empty('dk',(.41,.12,0),e);d_.rotation_euler=(0,0,-.6);ym=mat('dky','#ffc81a',.25,coat=.7);ball('b',1,(0,0,.032),ym,d_,32,lambda d:(d[0]*.050+(.012*max(0,d[2]) if d[0]<-.4 else 0),d[1]*.038,max(-.03,d[2]*.036)));ball('h',.027,(.026,0,.075),ym,d_,28);ball('bk',(.014,.012,.005),(.054,0,.072),mat('dkb','#ef6a1c',.3,coat=.5),d_,16);[ball('ey',.0035,(.045,s_*.013,.084),blk,d_,10) for s_ in(-1,1)]
HATm=[mat('hatA','#f2b11c',.35,metal=.0,coat=.6),mat('hatB','#19a08e',.35,coat=.6)]
def cone(parent,h=.13,r=.052,m=None,dots=True):
    e=empty('cone',(0,0,0),parent);lathe('c',[(r,0),(.0005,h)],m or HATm[0],(0,0,0),e,40);[tube('p',[(0,0,h),(rnd(-.02,.02),rnd(-.02,.02),h+rnd(-.004,.026))],.0024,white,e,res=1) for _ in range(34)]
    if dots:[ball('d',(.0075,.0075,.0075),((r*(1-z/h))*math.cos(a),(r*(1-z/h))*math.sin(a),z),white,e,10) for z,a in [(h*(.12+.7*((i*.382)%1)),i*2.4) for i in range(18)]]
    return e
e=IT['crayons']
for i,(x,y,r,c) in enumerate(((-.42,.12,.4,'#e23a2a'),(-.38,.17,-.5,'#2a7bd8'),(-.45,.19,1.3,'#38a84a'),(.41,.14,.8,'#f2c01c'),(.38,.20,-.2,'#8f63d8'))):
    o=lathe('cr',[(0,0),(.0045,.0),(.0045,.072),(.0016,.084),(0,.085)],mat('cr'+c,c,.5,coat=.2),(x,y,.0048),e,14);o.rotation_euler=(pi/2,0,r)
box('pp',(.21,.15,.0008),(-.41,.15,.0005),mat('paper','#fff8ea',.8),e,0).rotation_euler=(0,0,.25)
c1=cone(IT['cards'],.13,.05,HATm[1]);c1.location=(-.42,.14,0);c2=cone(IT['cards']);c2.location=(.42,.12,.047);c2.rotation_euler=(1.35,0,.7)
e=IT['bowl'];bw=empty('bw',(-.43,.14,0),e);lathe('b',spl([(0,0),(.04,0),(.045,.008),(.085,.05),(.095,.075),(.090,.075),(.040,.012),(0,.010)]),mat('bowlm','#19a08e',.25,coat=.9),(0,0,0),bw,48);pcm=mat('popc','#fff0c4',.8,sss=.2,bump=.6,scale=140,c2='#ffd98a')
for i in range(70):a=rnd(0,6.28);r=.078*math.sqrt(rnd(0,1));ball('pc',rnd(.008,.012),(r*math.cos(a),r*math.sin(a),.060+.030*(1-(r/.08)**2)+rnd(-.004,.004)),pcm,bw,8,None).scale=(rnd(.8,1.2),rnd(.8,1.2),rnd(.7,1.1))
def items(*k):
    for q,e in IT.items():tree(e,q in k)
PHM=empty('phm',(-.085,1.13,TZ+.001),A_);PHP=empty('php',(.085,1.13,TZ+.001),A_);PA,RA=phone(['x_lockA'],PHM);PB,RB=phone(['x_lockB'],PHP)
# blanket over our knees (bottom of the picture)
blm=mat('blk2','#f4dfb8',.95,sheen=.5,bump=1.0,scale=150,kind='knit',c2='#e3bd84')
grid('knee',lambda u,v:((u-.5)*1.5,-.12+.60*v,.30+.17*max(math.exp(-(((u-.5)*1.5-x)/.085)**2) for x in(-.27,-.13,.13,.27))+.03*(1-v)+.012*nn((u-.5)*1.5,v,9)),110,50,blm,A_)
ME=[Foot(A_,'me',.98,1,'me'),Foot(A_,'me',.98,-1,'me')];PE=[Foot(A_,'pe',1.12,1,'pe'),Foot(A_,'pe',1.12,-1,'pe')]
for f,x in zip(ME+PE,(-.262,-.150,.150,.272)):f.at(x,1.14,TZ)
def wear(i):[f.wear('me'+i) for f in ME];[f.wear('pe'+i) for f in PE]
def feet(a,t=0,br=0):   # a = four poses (flex, roll, curl)
    for f,q in zip(ME+PE,a):f.pose(q[0]+br*.012*math.sin(t*2.1),q[1],q[2])
FLOP=((.46,-.34,.04),(.52,.30,.05),(.50,-.24,.02),(.58,.42,.05));UP=((.06,-.06,.0),(.06,.06,0),(.08,-.05,0),(.05,.07,0))
def lerpp(A,B,u):return [tuple(p+(q-p)*u for p,q in zip(a,b)) for a,b in zip(A,B)]
# shadows of the family on the red wall: cards that only the key light sees
from PIL import Image as PI,ImageDraw as PD,ImageFilter as PF_
class Cv:
    SC=420
    def __init__(s,w=1.8,h=2.3):s.im=PI.new('L',(int(w*s.SC),int(h*s.SC)),0);s.d=PD.Draw(s.im);s.w,s.h=w,h
    def p(s,x,z):return((x+s.w/2)*s.SC,(s.h-.1-z)*s.SC)
    def el(s,x,z,rx,rz):a=s.p(x-rx,z+rz);b=s.p(x+rx,z-rz);s.d.ellipse((*a,*b),fill=255)
    def poly(s,*q):s.d.polygon([s.p(*a) for a in q],fill=255)
    def limb(s,pts,rs):
        P=[(*p,r) for p,r in zip(pts,rs)];n=14
        for i in range(len(P)-1):
            p=[P[max(0,min(len(P)-1,i+j))] for j in(-1,0,1,2)]
            for k in range(n+1):
                u=k/n;q=[.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in(0,1,2)];r=max(.002,q[2]);s.el(q[0],q[1],r,r)
    def out(s,blur=.006):
        a=np.asarray(s.im.filter(PF_.GaussianBlur(blur*s.SC)));c,_=cv2.findContours((a>127).astype('u1'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);R=[]
        for q in c:
            if len(q)<30:continue
            q=cv2.approxPolyDP(q,.6,True)[:,0].astype('f4');R.append([(float(x/s.SC-s.w/2),float(s.h-.1-y/s.SC)) for x,y in q])
        return R
def kid(H,j,arm,sway,hair):   # front view, jumping: j = 0..1 height, arm 0 down..1 up
    c=Cv();hh=.205*H;z0=.14*j;kn=.10*(1-j);hz=.46*H+z0-.05*H*(1-j);sh=.74*H+z0-.05*H*(1-j);hd=sh+.10*H+hh*.42
    c.limb([(sway*.3,hz),(sway*.7,(hz+sh)/2),(sway,sh)],[.085*H,.080*H,.075*H]);c.limb([(sway,sh),(sway*1.1,hd)],[.030*H,.030*H]);c.el(sway*1.15,hd,.45*hh,.52*hh)
    if hair=='pig':
        for k in(-1,1):c.limb([(sway*1.15+k*.42*hh,hd+.15*hh),(sway*1.15+k*.78*hh,hd+(.05+.45*j)*hh),(sway*1.15+k*.88*hh,hd+(-.35+.9*j)*hh)],[.10*hh,.17*hh,.05*hh])
        c.poly((-.13*H+sway*.4,hz-.10*H),(.13*H+sway*.4,hz-.10*H),(.06*H+sway*.8,hz+.10*H),(-.06*H+sway*.8,hz+.10*H))
    for k in(-1,1):
        a=-1.0+2.15*arm;q=(sway+k*.085*H,sh-.012*H);e=(q[0]+k*.155*H*math.cos(a),q[1]+.155*H*math.sin(a));a2=a+.35;h_=(e[0]+k*.14*H*math.cos(a2),e[1]+.14*H*math.sin(a2));c.limb([q,e,h_],[.036*H,.030*H,.026*H]);c.el(*h_,.034*H,.034*H)
        c.limb([(sway*.3+k*.045*H,hz),(k*(.075+kn*.5)*H,(hz+z0)/2+.01),(k*(.065+.05*j)*H,z0+.03*H)],[.060*H,.046*H,.036*H]);c.el(k*(.085+.05*j)*H,z0+.018*H,.050*H,.022*H)
    x=sway*1.15;c.poly((x-.30*hh,hd+.40*hh),(x+.30*hh,hd+.40*hh),(x+.06*hh+sway*.3,hd+1.25*hh));c.el(x+.06*hh+sway*.3,hd+1.25*hh,.09*hh,.09*hh);return c.out()
def dad(hx_,hz_):   # profile facing left, one arm reaches for the clock: hand at (hx_,hz_) metres in his own frame
    c=Cv(2.6,2.3);H=1.80;hd=(0,1.62);r=.115
    c.el(.0,1.63,.098,.118);c.poly((-.085,1.66),(-.128,1.60),(-.090,1.585));c.poly((-.095,1.585),(-.115,1.545),(-.085,1.515),(-.02,1.52),(.02,1.60));c.el(-.055,1.545,.045,.038)   # nose, beard
    c.limb([(.035,1.58),(.055,1.47)],[.055,.060]);c.limb([(.075,1.42),(.085,1.20),(.075,.98),(.07,.80)],[.120,.135,.130,.120]);S=(.03,1.41);e=((S[0]+hx_)/2+.05,(S[1]+hz_)/2-.09);c.limb([S,e,(hx_+.02,hz_-.01)],[.058,.046,.033]);c.el(hx_+.005,hz_,.036,.032);c.limb([(hx_,hz_),(hx_-.055,hz_+.010)],[.013,.010])
    c.poly((-.075,1.715),(.085,1.735),(.030,1.965));c.el(.030,1.965,.020,.020);return c.out()
shm=mat('shcard','#000000',1);SHC=[];KEY=bpy.data.lights.new('key','SUN');KEY.angle=.018;KEY.color=lin('#ffd9a6')[:3];KEYo=bpy.data.objects.new('key',KEY);col.objects.link(KEYo);KD=V((.05,1,-.10)).normalized();KEYo.rotation_euler=KD.to_track_quat('-Z','Y').to_euler();YS=1.9
def shadows(L=()):   # L = [(outline list, x on the wall, z on the wall, flip)]
    for o in SHC:bpy.data.objects.remove(o)
    SHC.clear();s_=(WY-YS)/KD.y;sv=col
    for q,x,z,fl_ in L:
        for r in q:
            me=bpy.data.meshes.new('sl');me.from_pydata([(a*fl_,0,b) for a,b in r],[],[tuple(range(len(r)))]);me.update();o=bpy.data.objects.new('sl',me);CA.objects.link(o);o.data.materials.append(shm);o.location=(x-KD.x*s_,YS,z-KD.z*s_);hide(o);SHC.append(o)
RF=area('rf',(-.4,-.3,2.3),(0,1.4,.6),0,1.2,'#ffd2a0');RT=area('rt',(.7,.4,1.5),(0,1.2,.5),0,.5,'#ffb870');CLK=area('clk',(.3,1.7,2.35),(CX,WY,CZ),0,.3,'#fff0d8')
def room(key=0,fill=0,lamp_=0,top=0,clk=0,w=(('#3a4690',.05))):
    KEY.energy=key;RF.data.energy=fill;LL.data.energy=lamp_;B_(SHD,'Emission Strength').default_value=.03+.16*lamp_;RT.data.energy=top;CLK.data.energy=clk;world(*w)
# ================================================================== B the children's bed, seen from its foot end (x=20, mattress top z=0)
CB=setcol('B');B0=empty('B',(20,0,0));dv=imgmat('duvet',I('duvet.png'),0,1.0);B_(dv,'Specular IOR Level').default_value=.1;B_(dv,'Sheen Weight').default_value=.4
box('mt',(1.10,1.9,.20),(0,.93,-.10),mat('sheet','#fff3dc',.85,sheen=.3,bump=.15,scale=60),B0,.03);box('bf',(1.18,.05,.16),(0,-.05,-.22),mat('bedw','#f6efe0',.75),B0,.012)
KDX=((-.190,-.090),(.085,.180))
def dvz(x,y):
    b=max(math.exp(-((x-q)/(.052+.03*sm((y-.2)/.5)))**2) for k in KDX for q in k);body=max(math.exp(-((x-sum(k)/2)/.13)**2) for k in KDX);h=.030+.070*b*(1-sm((y-.25)/.5))+(.115*body)*sm((y-.2)/.5)
    return h+.012*nn(x,y,7)+.007*nn(x,y,17,9)+.018*(.35-abs(nn(x*.8,y*1.5,5,2)))
def dvf(u,v):
    x=(u-.5)*1.26;y=.105+1.5*v**1.1+.022*nn(x,1,4)+.010*math.sin(x*21);z=dvz(x,y)
    if v<.05:f=1-v/.05;z=z-.030*f*f-.004;y+=.018*f*(1-f)
    if abs(x)>.55:z-=(abs(x)-.55)*2.2
    return(x,y,z)
dvo=grid('dv',dvf,150,120,dv,B0,lambda u,v:(u*1.26/.50,v*1.6/.50));so_=dvo.modifiers.new('s','SOLIDIFY');so_.thickness=.022;so_.offset=-1
KF=[]
for i,(k,nm,sc) in enumerate(((KDX[0],'k1',.66),(KDX[1],'k2',.58))):
    for j,x in enumerate(k):f=Foot(B0,nm,sc,1 if j else -1,'k1' if i==0 else 'k2',seam=0,s0=-.155,leg=True,legl=.40);f.e.rotation_euler=(0,0,pi);f.at(x,.045,0);KF.append(f)
HAT1=cone(KF[3].r,.115,.036)
box('hb',(1.18,.05,.75),(0,1.92,.16),mat('bedw','#f6efe0'),B0,.03)
for x in(-.27,.27):ball('pl',1,(x,1.68,.10),mat('sheet','#fff3dc'),B0,32,lambda d:(d[0]*.24*(1+.1*d[1]**2),d[1]*.17,d[2]*.075*(1.2-.6*max(abs(d[0]),abs(d[1]))**4)))
bw_=quad('bwl',5,3,mat('bwall','#1d6f8f',.85,bump=.1,scale=130),B0);bw_.location=(0,1.98,-.6);fy=[emi('fy%d'%i,c,7) for i,c in enumerate(('#ffd070','#ff7a5a','#7ad0ff'))];fp=[(-1.2+2.4*i/26,1.93,.80-.10*abs(math.sin(i/26*pi*4))) for i in range(27)];tube('fw',fp,.002,white,B0)
for i,p in enumerate(fp):ball('fb',(.010,.010,.014),p,fy[i%3],B0,10)
BA=area('ba',(19.3,-.7,1.0),(20,.1,.05),6,.4,'#ffcf96');BB=area('bb',(20.9,.4,.9),(20,.3,.05),5,.5,'#7fa6ff');BC=lamp('bc',(20,1.75,.62),5,'#ffbe78',.25)
# ================================================================== C breakfast (x=40, table top z=0)
CC=setcol('C');C0=empty('C',(40,0,0))
stp=mat('cloth','#fff6e6',.85,sheen=.2,bump=.25,scale=220);N_,L_=nodes(stp);tc=N_.new('ShaderNodeTexCoord');sx=N_.new('ShaderNodeSeparateXYZ');L_.new(tc.outputs['Object'],sx.inputs[0]);a_=N_.new('ShaderNodeMath');a_.operation='MULTIPLY';a_.inputs[1].default_value=18;b_=N_.new('ShaderNodeMath');b_.operation='FRACT';g_=N_.new('ShaderNodeMath');g_.operation='GREATER_THAN';g_.inputs[1].default_value=.5;mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin('#fff6e6');mx.inputs[7].default_value=lin('#27b0a0');L_.new(sx.outputs[0],a_.inputs[0]);L_.new(a_.outputs[0],b_.inputs[0]);L_.new(b_.outputs[0],g_.inputs[0]);L_.new(g_.outputs[0],mx.inputs['Factor']);L_.new(mx.outputs[2],B_(stp,'Base Color'))
grid('cl',lambda u,v:((u-.5)*1.6,(v-.5)*1.6,-.001+.0035*nn((u-.5)*1.6,(v-.5)*1.6,5)),80,80,stp,C0)
PHC=empty('phc',(0,-.02,.004),C0);PCc,RC=phone(['x_chat1','x_chat2'],PHC)
def bowl(x,y,c,k=1):
    e=empty('bwl',(x,y,0),C0);e.scale=(k,k,k);lathe('b',spl([(0,0),(.036,0),(.040,.008),(.074,.040),(.084,.062),(.079,.062),(.036,.012),(0,.010)]),mat('bo'+c,c,.2,coat=.9),(0,0,0),e,56);lathe('mk',[(0,.048),(.0755,.048)],mat('mlk','#fffaf0',.25,coat=.5,sss=.3),(0,0,0),e,48)
    for i in range(46):
        a=rnd(0,6.28);r=.066*math.sqrt(rnd(0,1));h=empty('hp',(r*math.cos(a),r*math.sin(a),.052+rnd(0,.005)),e);h.rotation_euler=(rnd(-.5,.5),rnd(-.5,.5),0);tube('h',[(.0068*math.cos(q),.0068*math.sin(q),0) for q in np.linspace(0,2*pi,9)[:-1]],.0036,mat('hoop%d'%(i%4),('#f0862a','#e23a4a','#f6c62c','#5ab04a')[i%4],.7,bump=.5,scale=160),h,cyc=True)
    return e
bowl(-.150,.110,'#d8321f');bowl(.165,-.005,'#f2b11c',.88)
sp=empty('sp',(-.115,.130,.058),C0);sp.rotation_euler=(-.42,.0,-.9);ball('b',(.016,.023,.005),(0,0,-.004),chrome,sp,24);tube('h',[(0,.02,0),(0,.07,.012),(0,.15,.016)],.0028,chrome,sp,rad=[1,1,1.7])
def tumbler(x,y,c,h=.095):
    e=empty('tu',(x,y,0),C0);lathe('g',[(.024,0),(.031,h),(.029,h),(.0225,.006),(0,.006)],glassm('tg',refl=.9),(0,0,0),e,40);lathe('j',[(0,.007),(.0222,.007),(.0275,h*.72),(0,h*.72)],mat('ju'+c,c,.15,coat=.6,sss=.3),(0,0,0),e,40)
tumbler(.095,.165,'#ff9a1c');tumbler(-.215,-.075,'#ff9a1c',.085)
hA=cone(C0,.12,.046,HATm[1]);hA.location=(.215,.170,.043);hA.rotation_euler=(1.30,0,2.3);hB=cone(C0,.12,.046);hB.location=(-.02,.205,0)
cfm=[mat('cf%d'%i,c,.35,coat=.5) for i,c in enumerate(('#f2b11c','#e23a4a','#2a7bd8','#19a08e','#ff8ac0'))]
for i in range(80):
    x,y=rnd(-.30,.30),rnd(-.26,.26)
    if abs(x)<.052 and abs(y+.02)<.09:continue
    o=lathe('cd',[(0,.0),(.0042,.0),(.0042,.0006),(0,.0006)],cfm[i%5],(x,y,.0035+rnd(0,.001)),C0,14);o.rotation_euler=(rnd(-.15,.15),rnd(-.15,.15),0)
CAa=area('ca',(39.2,.9,1.1),(40,0,0),24,.30,'#ffe0ac');CAb=area('cb',(40.8,-.5,1.0),(40,0,0),7,.8,'#cfe2ff')
# ================================================================== D the doorstep (x=60; snow z=0, step y .0-.5, door plane y=.55)
CD=setcol('D');D0=empty('D',(60,0,0));DY=.55
SPK=[];rs=np.random.default_rng(12)   # 7 packets x 5 sparklers: x, y, height, lean
for n_,x0,x1,y0,y1,dm,sg in((12,.25,.56,-1.25,-.42,.085,-1),(12,.25,.56,-1.25,-.42,.085,1),(5,-.19,.19,-1.62,-1.15,.14,1),(6,-.50,.50,-2.05,-1.72,.14,1)):
    c_=0
    while c_<n_:
        x,y=sg*rs.uniform(x0,x1),rs.uniform(y0,y1)
        if all((x-q[0])**2+(y-q[1])**2>dm**2 for q in SPK):SPK.append((x,y,rs.uniform(.17,.27),rs.uniform(-.14,.14),rs.uniform(-.10,.10)));c_+=1
SPK.sort(key=lambda q:q[1])
def snz(x,y,k=0):
    h=.022*nn(x,y,1.3)+.010*nn(x,y,4)+.0035*nn(x,y,15)+.10*sm((abs(x)-.62)/.5);h-=.018*sm((.55-abs(x))/.2)*sm((y+1.0)/.4)
    if k:
        for q in SPK:
            d=(x-q[0])**2+(y-q[1])**2
            if d<.012:h-=.022*math.exp(-d/.0016)
    return h
snm=mat('sno','#f0f4fc',.7,sss=.15,bump=.35,scale=60)
grid('sn',lambda u,v:((u-.5)*3.4,-3.0+3.03*v,snz((u-.5)*3.4,-3.0+3.03*v,1)),210,240,snm,D0)
stn=mat('stone','#9aa0a8',.75,bump=.25,scale=22,c2='#7e858e');box('st',(1.50,.60,.12),(0,.28,.055),stn,D0,.012);grid('ssn',lambda u,v:((u-.5)*1.48,-.01+.58*v,.116+.028*sm((abs((u-.5)*1.48)-.42)/.22)+.004*nn((u-.5)*3,v,5)),60,20,snm,D0)
wlm=mat('hwall','#1f5f66',.8,bump=.0);hb_=[]
for k in(-1,1):box('hw',(1.6,.12,3.0),(k*(.50+.8),DY+.06,1.5),wlm,D0,0)
box('hw',(4.2,.12,1.0),(0,DY+.06,2.72),wlm,D0,0)
for i in range(24):   # painted weatherboards
    z=.16+i*.13
    for k in(-1,1):box('wb',(1.55,.022,.122),(k*(.57+.775),DY-.006,z),wlm,D0,.006).rotation_euler=(-.05,0,0)
for x in(-.50,.50):box('jb',(.09,.16,2.18),(x,DY+.02,1.20),wf,D0,.010)
box('jt',(1.09,.16,.09),(0,DY+.02,2.26),wf,D0,.010)
# hall behind the door
HAL=empty('hal',(0,0,0),D0);hp=imgmat('hallp',I('hallp.png'),0,.8);q=quad('hb',2.4,2.4,hp,HAL);q.location=(0,2.6,.12)
for l,u in zip(q.data.uv_layers.active.data,((0,0),(1,0),(1,1),(0,1))):l.uv=(u[0]*6,u[1]*6)
for i in range(8):
    for j in range(9):box('tl',(.24,.24,.01),(-.84+i*.24,.72+j*.24,.118),mat('tla','#fff3dc',.2,coat=.6) if (i+j)%2 else mat('tlb','#26333c',.2,coat=.6),HAL,.002)
box('hsk',(2.4,.03,.16),(0,2.58,.20),wf,HAL,.006);box('mat',(.72,.40,.018),(0,.88,.130),mat('dmat','#b0762e',.98,bump=1,scale=190,c2='#8d5a1f'),HAL,.004)
tube('peg',[(-.7,2.56,1.25),(.7,2.56,1.25)],.016,wal,HAL)
for i,(x,c,l) in enumerate(((-.44,'#e23a2a',.50),(-.18,'#f2b11c',.46),(.12,'#2a7bd8',.80),(.42,'#7b2f6e',.85))):grid('coat',lambda u,v,x=x,l=l:(x+(.045+.095*v**.6)*math.cos(2*pi*u)*(1+.10*math.sin(8*pi*u)*v),2.50+.05*math.sin(2*pi*u),1.25-l*v),40,14,mat('coat'+c,c,.8,sheen=.4),HAL)
DOOR=empty('door',(-.45,DY+.02,.12),D0);dred=mat('dred','#c4231a',.28,coat=.7);box('d',(.90,.05,2.08),(.45,.0,1.04),dred,DOOR,.006)
for z,h in((.45,.56),(1.55,.70)):
    for x in(.25,.65):box('pn',(.28,.02,h),(x,-.026,z),dred,DOOR,.012)
box('lb',(.26,.014,.065),(.45,-.032,.98),brass,DOOR,.006);ball('kn',.032,(.82,-.062,1.02),brass,DOOR,28);tube('kns',[(.82,-.02,1.02),(.82,-.06,1.02)],.012,brass,DOOR)
WR=empty('wr',(.45,-.05,1.60),DOOR);fg=[]
for i in range(700):
    a=rnd(0,2*pi);r=.150+random.gauss(0,.016);p=V((r*math.cos(a),random.gauss(0,.014)-.02,r*math.sin(a)));d=V((-math.sin(a)+random.gauss(0,.5),-.35+random.gauss(0,.4),math.cos(a)+random.gauss(0,.5))).normalized()*.055;fg.append([p,p+d*.5,p+d])
strands('wg',fg,.0020,mat('fir','#2a6a3c',.7),WR);[ball('wb',.017,(.150*math.cos(a),-.052,.150*math.sin(a)),bgm[k%4],WR,20) for k,a in enumerate(np.linspace(0,2*pi,10)[:-1])]
def welly(parent,c,k=1.0,c2='#f3e6c8'):   # toe towards -y, stands on z=0; turns round its toe
    p=empty('wp',(0,0,0),parent);p.scale=(k,k,k);e=empty('we',(0,.150,0),p);m=mat('we'+c,c,.18,coat=.8);so=mat('ws'+c2,c2,.6);T=np.array([(.0,.046,.110,-.052),(.03,.047,.112,-.052),(.065,.045,.095,-.035),(.095,.045,.066,-.008),(.13,.047,.053,.004),(.20,.052,.056,.004),(.27,.057,.060,.004),(.30,.058,.061,.004)]);TT=smoothT([tuple(q) for q in T],4)
    grid('b',lambda u,v:(lambda q:(q[1]*math.cos(2*pi*u),q[3]+q[2]*math.sin(2*pi*u)*(1 if math.sin(2*pi*u)<0 else .75),.014+q[0]))(TT[int(round(v*(len(TT)-1)))]),44,len(TT)-1,m,e)
    lathe('in',[(0,.27),(.054,.27)],mat('dk','#15100c',.9),(0,.004,.0),e,40);tube('rm',[(.058*math.cos(a),.004+(.061 if math.sin(a)<0 else .046)*math.sin(a),.314) for a in [k_*2*pi/24 for k_ in range(24)]],.0045,m,e,cyc=True)
    grid('so',lambda u,v:(.050*math.cos(2*pi*u),-.052+(.118 if math.sin(2*pi*u)<0 else .090)*math.sin(2*pi*u),.018*v),44,2,so,e);mesh('sb',[(.049*math.cos(a),-.052+(.117 if math.sin(a)<0 else .089)*math.sin(a),.018) for a in [k_*2*pi/40 for k_ in range(40)]],[tuple(range(40))],so,e,False);return p
def smoothT(T,k=6):
    out=[];n=len(T)
    for i in range(n-1):
        a,b,c,d=T[max(0,i-1)],T[i],T[i+1],T[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in range(len(b))))
    return out+[T[-1]]
# the two of us: wellies, pyjama legs, dressing gowns, cropped at the waist
def person2(x,yaw,c,cuff,robe,h=1.0):   # stands with toes towards local -y
    e=empty('pp',(x,-.34,0),D0);e.rotation_euler=(0,0,yaw);b=empty('body',(0,0,0),e);W=[];LG=[]
    for k in(-1,1):
        w=welly(e,c,1.0 if h<1 else 1.10);w.location=(k*.062,-.150,.004);w.rotation_euler=(0,0,-k*.10);W.append(w)
        LG.append(grid('lg',lambda u,v,k=k:(k*(.062+.004*v)+(.050+.024*v)*math.cos(2*pi*u)*(1+.05*math.sin(6*pi*u+v*9)),.004+(.050+.026*v)*math.sin(2*pi*u),.27+.40*v+.010*math.sin(v*30+u*6)*(1-v)),36,24,imgb('pj'+cuff,f'p_{cuff}.png',None,.95,sheen=.25,punch=1.1),b,lambda u,v:(u*.6,v*.6)))
    sd=rnd(0,9);z0=.47 if h<1 else .52;grid('robe',lambda u,v:(lambda a,z:((.170-.030*v+.016*(1-v)*math.sin(7*a+sd)+.010*(1-v)*math.sin(12*a+sd))*math.cos(a),(.150-.030*v+.016*(1-v)*math.sin(7*a+sd))*math.sin(a),z))(2*pi*u,z0+1.25*v),90,40,robe,b,lambda u,v:(u*1.3,v*1.55));return e,b,W
rbA=mat('robeA','#f7b7c4',.98,sheen=1.0,bump=1.0,scale=230);rbB=imgb('robeB','p_robe.png',None,.95,sheen=.4,punch=1.15)
HER,HERb,HERw=person2(-.205,pi/2,'#f0b400','me',rbA,.95);HIM,HIMb,HIMw=person2(.215,-pi/2,'#1e6a3a','pe',rbB,1.05)
# yaw: toes of HER point to +x, toes of HIM to -x
def kiss(k,sway=0):   # she goes up on tiptoe and leans in
    a=.38*k
    for w in HERw:w.rotation_euler=(a,0,w.rotation_euler[2]);
    HERb.location=(0,-.098*k,.046*k);HERb.rotation_euler=(.05*k+sway,0,0);HIMb.rotation_euler=(.03*k-sway*.5,0,0);HIMb.location=(0,-.012*k,0)
# the children in the doorway: socks, pyjama legs, a teddy that hangs by one arm
KID=empty('kid',(0,0,.128),D0);KG=[]
for i,(x,nm,sc,y) in enumerate(((-.085,'k1',.68,.86),(.105,'k2',.60,.82))):
    g_=empty('kg',(x,y,0),KID);KG.append(g_)
    for j,q in enumerate((-.045,.045)):
        f=Foot(g_,nm,sc,1 if j else -1,nm,seam=pi*.5,legl=.62,legr=1.05);f.pose(0,0,0,0);f.e.rotation_euler=(-pi/2,0,pi+(.12 if j else -.12));f.r.location=(0,0,0);f.at(q,.055,.036*sc/.6);f.lift=0
    H_=.36 if i==0 else .32;grid('top',lambda u,v,H_=H_:((.125-.02*v+.006*math.sin(6*pi*u)*(1-v))*math.cos(2*pi*u),(.095-.012*v+.006*math.sin(8*pi*u)*(1-v))*math.sin(2*pi*u)+.02,H_+.72*v),60,24,imgb('pj'+nm,f'p_{nm}.png',None,.95,sheen=.25,punch=1.1),g_,lambda u,v:(u*1.1,v*.7)).scale=(.95,.95,1)
    for k_ in(-1,1):
        tz=.80 if i==0 else .72;A_0,A_1,A_2=V((k_*.105,.02,tz)),V((k_*.158,.03,tz-.20)),V((k_*.165,-.02,tz-.36));tube('slv',[A_0,A_1,A_2],.040,imgb('pj'+nm,f'p_{nm}.png'),g_,rad=[1.15,1,.95]);ball('hnd',(.017,.021,.028),A_2+V((0,-.004,-.022)),mat('skin','#e8a680',.6,sss=.25),g_,20)
bear=furmat('bearf','#8a4f22','#e0a462',.7);bsk=mat('bsk','#8a4f22',.95);BEAR=empty('bear',(.235,.80,.21),KID);BB_=[((0,0,0),(.050,.042,.058)),((0,-.004,-.078),(.046,.042,.043)),((-.036,0,-.112),(.017,.012,.017)),((.036,0,-.112),(.017,.012,.017)),((-.034,-.008,.062),(.021,.024,.034)),((.034,-.008,.062),(.021,.024,.034)),((-.052,0,-.028),(.036,.018,.018)),((.030,0,.040),(.018,.018,.060))]
for c_,r_ in BB_:ball('bb',r_,c_,bsk,BEAR,20)
fur('bear',BB_,9000,.013,(0,-.2,-1),bear,BEAR,4,.62,.004,.45,r=.0005,drop=.2)
# sparklers
wire=mat('swire','#8d8f94',.35,metal=1);coat_=mat('scoat','#4b4a4e',.8,bump=.6,scale=300);ash=mat('sash','#8c8a86',.95,bump=.8,scale=300);SPG=empty('spg',(0,0,0),D0);SPM=empty('spm',(0,0,0),D0)
def tipof(q,f=1.0):x,y,h,lx,ly=q;return V((x+lx*h*f,y+ly*h*f,snz(x,y)-.004+h*f))
SPW=[]
for q in SPK:a=tipof(q,0);b=tipof(q,1);m_=a.lerp(b,.35);SPW.append((tube('w',[a-V((0,0,.03)),m_],.0009,wire,SPG),tube('c',[m_,b],.0021,coat_,SPG)))
MID=[(abs(q[0])<.22 and q[1]<-1.0) or q[1]<-1.35 for q in SPK]
def mids(v):
    for o,m in zip(SPW,MID):
        for k in o:k.hide_render=m and not v
for i,q in enumerate(SPK):   # the morning after: bent and burnt
    x,y,h,lx,ly=q;q2=(x,y,h*.92,lx*2.4,ly*2.2);a=tipof(q2,0);b=tipof(q2,1);m_=a.lerp(b,.35);c_=a.lerp(b,.7)+V((rnd(-.012,.012),rnd(-.012,.012),0));tube('w',[a-V((0,0,.03)),m_],.0009,wire,SPM);tube('c',[m_,c_,b+V((rnd(-.03,.03),0,-.012))],.0020,ash,SPM)
SL=[lamp('sl%d'%i,(60+x,y,.30),0,'#ffd08a',.05) for i,(x,y) in enumerate(((-.30,-1.85),(.30,-1.85),(0,-1.40),(-.40,-1.05),(.40,-1.05),(-.40,-.62),(.40,-.62)))]
BOOTS=empty('boots',(0,0,.113),D0)
for x,c,k,r in((-.36,'#1e6a3a',1.10,.10),(-.245,'#1e6a3a',1.10,-.06),(-.095,'#f0b400',.98,.05),(.010,'#f0b400',.98,-.08),(.125,'#d5311f',.68,.10),(.200,'#d5311f',.68,-.05),(.300,'#2a7bd8',.58,.06),(.366,'#2a7bd8',.58,-.10)):w_=welly(BOOTS,c,k);w_.location=(x,.10,0);w_.rotation_euler=(0,0,r)
DK=area('dk',(60,.75,2.05),(60,-.3,.2),0,.7,'#ffbe73');DH=lamp('dh',(60.0,1.5,1.95),0,'#ffc888',.15);DS=area('ds',(58.6,-3.2,3.6),(60,-.4,.2),0,3,'#7f9dff');DF=area('df',(61.5,-2.0,3.6),(60,-.6,0),0,1.2,'#ff6a8a')
DSN=bpy.data.lights.new('dsun','SUN');DSN.angle=.02;DSN.color=lin('#ffc98a')[:3];DSo=bpy.data.objects.new('dsun',DSN);col.objects.link(DSo);DSo.rotation_euler=V((.75,.62,-.42)).to_track_quat('-Z','Y').to_euler()
def step(mode):   # 'night' | 'morning'
    n=mode=='night';tree(HAL,n);tree(BOOTS,not n);tree(SPG,n);tree(SPM,not n);DOOR.rotation_euler=(0,0,1.75 if n else 0);[tree(o,n) for o in(HER,HIM)]
    DK.data.energy=22 if n else 0;DH.data.energy=40 if n else 0;DS.data.energy=75 if n else 60;DS.data.color=lin('#6f90ff' if n else '#cfe0ff')[:3];DSN.energy=0 if n else 5.5;world('#33448f' if n else '#a9c6f0',.10 if n else .55)

# confetti in the red room
CFT=[];_rc=np.random.default_rng(6)
col=CA
for i in range(150):
    o=quad('cft',.022,.013,cfm[i%5],A_);CFT.append((o,_rc.uniform(-1.0,1.05),_rc.uniform(1.0,2.75),_rc.uniform(0,1),_rc.uniform(.55,1.0),_rc.uniform(0,6.28,3),_rc.uniform(3,9,3)))
def confetti(a):   # a = seconds since the bang (None = away)
    for o,x,y,h,sp_,p,w_ in CFT:
        if a is None:o.hide_render=True;continue
        z=1.15+(1.9*(1-math.exp(-a*5))*(.35+.65*h))-sp_*max(0,a-.18)*.80;o.hide_render=z<.45;o.location=(x*(1-.55*math.exp(-a*4))+.05*math.sin(a*w_[0]+p[0]),y,z);o.rotation_euler=(p[0]+a*w_[0],p[1]+a*w_[1],p[2]+a*w_[2])
