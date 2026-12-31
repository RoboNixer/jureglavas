from scipy.interpolate import CubicSpline
#LIGHT
#WOOD
#STRANDS
#FURMAT
#FUR
#KNIT
class Path:pass
#SLEEVE
#KUV
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
import view as VV
def lathe2(n,p,m,loc,par,N=64):return lathe(n,p,m,loc,par,N)
R0=np.random.default_rng(5)
KRED=knitm('kred',c='#e23b3b');KTEAL=knitm('kteal',c='#128a98');KYEL=knitm('kyel',c='#ffc21f');KORA=knitm('kora',c='#ff7a2f');KCRM=knitm('kcrm',c='#fff2dc');KPNK=knitm('kpnk',c='#ff6fae');KPUR=knitm('kpur',c='#8b45d6')
def pom(par,loc,r,c,c2,seed):return fur('pom',[(loc,(r,r,r))],1900,r*.75,(0,0,1),furmat('pm'+c,c,c2,.8),par,seed,.95,.004,.2,None,.0013,.05)
def hat(par,kn,kb,pc,pc2,seed,s=1.0,ears=False):
    H=empty('hat',(0,0,0),par);H.scale=(s,)*3
    hf=lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a),.150*v))(2*pi*u,.106*(1-max(0,v-.12)**2.4)**.5*(1+.012*math.sin(2*pi*u*14)*(v>.1)) if v<.999 else 0)
    kuv(grid('hf',hf,72,30,kn,H),7,2.4);br=lambda u,v:(lambda a,b:((.107+.013*math.cos(b))*math.cos(a)*(1+.012*math.sin(a*28)),(.107+.013*math.cos(b))*math.sin(a)*(1+.012*math.sin(a*28)),.012+.028*math.sin(b)))(2*pi*u,2*pi*v)
    kuv(grid('hb',br,112,16,kb,H),8,1);H['b']=1;pom(H,(0,0,.172),.036,pc,pc2,seed);return H
# ================================================================== A  THE HILL (metres; the bench stands at y=0 and looks to +y, we stand behind it)
CA=setcol('A');A=empty('A')
def gz(x,y):
    b=.035*np.sin(x*1.9+1)*np.cos(y*1.3)+.02*np.sin(x*4.1+y*3.3);return b*np.clip((abs(x)+abs(y))*.5,0,1)-.10*np.maximum(0,y-1.1)**2-.012*np.maximum(0,abs(x)-1.6)**2
gm=mat('gm','#4f7a3c',.95,bump=.6,scale=22,c2='#8fae78');_u,_v=np.meshgrid(np.linspace(-7,7,120),np.linspace(-6,9,130))
mesh('gr',[(a,b,float(gz(a,b))) for a,b in zip(_u.ravel(),_v.ravel())],[(j*120+i,j*120+i+1,(j+1)*120+i+1,(j+1)*120+i) for j in range(129) for i in range(119)],gm,A)
def grass(n,m,h0,h1,seed,wd):
    r=np.random.default_rng(seed);y=-4.3+8.2*r.beta(1.0,1.35,n);x=r.uniform(-1,1,n)*(1.05+.34*(y+4.3)+.5);cx=r.uniform(-3,3,(260,2))*[1,1.4];d=np.min(np.hypot(x[:,None]-cx[None,:,0],y[:,None]-cx[None,:,1]),1);h=r.uniform(h0,h1,n)*(1+1.2*np.exp(-(d/.10)**2));z=gz(x,y);a=r.uniform(0,6.28,n);b=h*r.uniform(.2,.85,n);X=np.zeros((n,4,3))
    for k in range(4):u=k/3;X[:,k]=np.stack([x+np.cos(a)*b*u*u,y+np.sin(a)*b*u*u,z+h*u*(1-.25*u*b/h)],1)
    return strandsob(X,wd*np.array([1,.95,.7,.15]),m,A)
GF=furmat('gfr','#33602a','#f2f7ff',.75);GF2=furmat('gf2','#4d7a33','#d7e6b8',.8)
grass(70000,GF,.045,.10,1,.0024);grass(26000,GF2,.06,.13,2,.0022)
# --- bench
wd=wood_('bw','#a8703f',1.5,.7,0,0,.55);irn=mat('irn','#20242c',.45,metal=.7);frost=mat('frost','#f6fbff',.75,bump=.9,scale=160,sheen=.6)
BN=empty('bench',(0,0,0),A)
for k in range(4):box('ss',(1.90,.088,.032),(0,-.155+k*.105,.440),wd,BN,.008)
for k,z in enumerate((.575,.700,.825)):box('sb',(1.90,.026,.092),(0,-.235-.016*k,z),wd,BN,.008)
box('st',(1.96,.085,.026),(0,-.275,.892),wd,BN,.008);cush('fr',1.94,.075,.016,(0,-.277,.909),(0,0,0),m=frost,p=BN,puff=.002)
for sx in(-1,1):
    x=sx*.90;tube('l1',[(x,-.22,0),(x,-.215,.42),(x,-.262,.90)],.017,irn,BN);tube('l2',[(x,.20,0),(x,.19,.43),(x,.21,.62),(x,.10,.655),(x,-.245,.665)],.017,irn,BN);tube('l3',[(x,-.22,.40),(x,.19,.40)],.015,irn,BN)
SGN=empty('sgn',(0,-.310,.70),BN);box('sg',(.80,.018,.307),(0,.004,0),mat('sgb','#d8c4a0',.7),SGN,.006);q_=quad('sq',.80,.307,img('sim','sign.png',.6),SGN);q_.location=(0,-.0065,-.1535)
for sx in(-1,1):tube('sr',[(sx*.30,-.006,.14),(sx*.30,.010,.19),(sx*.30,.03,.215)],.004,mat('rope','#e9d3a4',.9),SGN)
# --- BRENDA
BR=empty('brenda',(0,0,0),A);WB=empty('wb',(0,0,.46),BR)
wool=furmat('wool','#cdbb9a','#fffdf6',.85);wm=mat('wm','#d9caa8',.95,bump=.9,scale=46,sheen=.4)
ELB=[((0,-.02,.235),(.275,.215,.245)),((0,.05,.40),(.205,.175,.185)),((0,.07,.52),(.135,.125,.13))]
for c_,r_ in ELB:ball('bw',tuple(q*.985 for q in r_),c_,wm,WB,40)
WOO=fur('wool',ELB,52000,.052,(0,0,-1),wool,WB,3,.93,.0095,.86,2300,.00125,.10)
TL=empty('tl',(0,-.205,.10),WB);ball('tb',(.036,.034,.055),(0,-.02,.0),wm,TL,24);fur('tw',[((0,-.02,0),(.040,.038,.060))],3000,.040,(0,0,-1),wool,TL,4,.9,.008,.85,150,.0012,.1)
HB=empty('hb',(0,.085,1.055),BR);HB.rotation_mode='ZXY';blkf=mat('bf','#241b1c',.70,bump=.35,scale=240,sheen=.12);blk2=mat('bf2','#120d0e',.5);pinkm=mat('pkm','#b9767a',.6)
SEC=[(-.105,.004,.004,.010),(-.095,.045,.048,.010),(-.055,.076,.082,.012),(.000,.084,.088,.006),(.055,.074,.080,-.012),(.110,.055,.062,-.034),(.160,.046,.051,-.052),(.200,.045,.046,-.062),(.228,.036,.036,-.066),(.242,.018,.018,-.067),(.245,.001,.001,-.067)]
SS=smoothT(SEC,6)
def headf(u,v):
    k=v*(len(SS)-1);i=min(len(SS)-2,int(k));f=k-i;y,rx,rz,z=(SS[i][j]*(1-f)+SS[i+1][j]*f for j in range(4));a=2*pi*u;return(max(rx,0)*math.copysign(abs(math.cos(a))**.92,math.cos(a)),y,z+max(rz,0)*math.sin(a))
grid('hd',headf,56,70,blkf,HB)
fur('top',[((0,-.030,.070),(.060,.060,.040)),((0,-.085,.030),(.062,.050,.060))],11000,.036,(0,.2,.6),wool,HB,6,.95,.0085,.86,520,.0012,.02);ball('tpb',(.058,.058,.039),(0,-.03,.069),wm,HB,24)
EARS=[]
for sx in(-1,1):
    E=empty('ear',(sx*.070,-.020,.045),HB);EARS.append(E)
    def ef(u,v,sx=sx):
        w=.034*math.sin(pi*min(1,max(0,.10+.90*v)))**.75*(1 if v<.999 else 0);a=2*pi*u;return(sx*(.135*v),-.010*math.cos(a)*(1-v)-.004+.016*(math.sin(a)**2-.5)*(1-v*.5),w*math.sin(a)-.030*v*v)
    grid('ef',ef,28,20,blkf,E);grid('ei',lambda u,v,sx=sx:(sx*(.02+.095*v),.0085*(1-v)+.004,(u-.5)*.040*math.sin(pi*(.12+.80*v))-.030*(.15+.7*v)**2),8,12,pinkm,E)
    if sx>0:
        TG=empty('tag',(sx*.098,.012,-.018),E);box('tgb',(.112,.004,.078),(0,.002,-.030),mat('tgy','#ffcf14',.35,coat=.4),TG,.006);q_=quad('tq',.110,.077,img('ti','eartag.png',.4),TG);q_.location=(0,.0045,-.0685);q_.rotation_euler=(0,0,pi)
EYE=[]
for sx in(-1,1):
    e=empty('eye',(sx*.0560,.060,.034),HB);e.scale=(1.22,)*3;e.rotation_mode='ZXY';e.rotation_euler=(.22,sx*.30,-sx*.52);pe=empty('pe',(0,0,0),e);pe.rotation_euler=(-.05,0,sx*.34);ball('eb',(.0195,.0170,.0195),(0,0,0),mat('amb','#f0a818',.08,coat=1,emit=.35),e,28);p_=box('pu',(.0200,.004,.0092),(0,.0155,0),mat('pup','#050304',.1,coat=1),pe,.0035);g_=ball('gl',(.0032,.0016,.0032),(.005,.0178,.0065),mat('glint','#ffffff',.2,emit=2.5),pe,12)
    up=empty('lu',(0,0,0),e);lo=empty('lo',(0,0,0),e)
    def lid(u,v,s_=1):a=pi*u;b=v*pi*.5;return(.0222*math.cos(a),.0215*math.sin(a)*math.cos(b),s_*.0222*math.sin(a)*math.sin(b))
    grid('l1',lambda u,v:lid(u,v,1),24,12,blkf,up);grid('l2',lambda u,v:lid(u,v,-1),24,12,blkf,lo);ls=tube('las',[(.0232*math.cos(a),.0232*math.sin(a),-.0065*math.sin(a)**2) for a in [.62+k*.38 for k in range(6)]],.0010,mat('lsh','#d8c6b0',.7),e);EYE.append((e,up,lo,p_,g_,ls))
for sx in(-1,1):tube("no",[(sx*.012,.2465,-.052),(sx*.021,.2400,-.050),(sx*.027,.2310,-.056)],.0040,mat('nos','#0a0607',.35,coat=.6),HB)
ball('nsp',(.030,.012,.020),(0,.2330,-.055),mat('nsm','#5d4142',.45,bump=.3,scale=300,coat=.3),HB,28)
MO=tube('mo',[(-.036,.190,-.086),(-.022,.222,-.083),(0,.2405,-.078),(.022,.222,-.083),(.036,.190,-.086)],.0026,mat('mom','#7a5552',.5),HB);JW=ball('jw',(.034,.050,.018),(0,.182,-.094),blkf,HB,28)
GRS=empty('grs',(.034,.216,-.084),HB);_sg=mat('sg_','#6da43a',.7)
for k in range(5):a_=-.5+k*.28;tube('gs',[(0,0,0),(.03*math.cos(a_),.012,.02*math.sin(a_)),(.062*math.cos(a_),.018,.062*math.sin(a_)-.012)],.0026,_sg,GRS,rad=[1,.8,.2])
BSC=scarf(HB,.095,-.085,KPUR,0,.040,.020,.20,-pi/2+.5,1.0,1);BHT=hat(HB,KPUR,KYEL,'#ffc21f','#ffc21f',9,.80);BHT.location=(0,-.035,.098);BHT.rotation_euler=(.18,0,0)
def brenda(x=0,y=0,yaw=0,pitch=0,roll=0,lid=.35,chew=0,ear=(0,0),br=0,hz=0,hy=0,z=0,lean=0,scf=False,ht=False,gs=False,tail=0,on=True):
    tree(BR,on)
    if not on:return
    BR.location=(x,y+.06,z);BR.rotation_euler=(0,lean,0);WB.scale=(1+.012*br,1+.018*br,1+.010*br);HB.location=(0,.085+hy-.035*(hy<-.05),1.055+hz+.006*br);HB.rotation_euler=(pitch,roll,yaw);TL.rotation_euler=(0,0,tail)
    for (e,u,l,p,g,ls),ec in zip(EYE,EARS):
        u.rotation_euler=((1-lid)*1.25,0,0);l.rotation_euler=(-(1-lid)*.95,0,0);p.hide_render=g.hide_render=bool(lid>.93);ls.hide_render=not lid>.93
    for E,a,sx in zip(EARS,ear,(-1,1)):E.rotation_euler=(0,sx*(.12+a),sx*.10)
    JW.location=(.011*math.sin(chew),.182,-.094-.007*abs(math.cos(chew*.5)));MO.location=(.007*math.sin(chew),0,-.002*abs(math.cos(chew*.5)));GRS.rotation_euler=(.25*math.sin(chew),0,.35*math.sin(chew+1));tree(GRS,gs);tree(BSC,scf);tree(BHT,ht)
# --- US, from behind, on the bench
def person(name,coat,kh,kb,pc,ks,hairc,s,seed):
    P=empty(name,(0,0,0),A);P.scale=(s,)*3;cm=mat('co'+coat,coat,.85,sheen=.6,bump=.25,scale=420)
    TOR=[(-.02,.215,.150),(.10,.226,.155),(.26,.246,.155),(.37,.256,.142),(.440,.228,.122),(.488,.150,.096),(.520,.078,.078)]
    def tf(u,v):
        k=v*(len(TOR)-1);i=min(len(TOR)-2,int(k));f=k-i;z,rx,ry=(TOR[i][j]*(1-f)+TOR[i+1][j]*f for j in range(3));a=2*pi*u;w=.0045*math.sin(z*34+2*math.sin(a*2));return(rx*math.copysign(abs(math.cos(a))**.82,math.cos(a))*(1+w),ry*math.sin(a)*(1+w),z)
    T=empty('t',(0,.02,.46),P);grid('to',tf,72,60,cm,T);tube('sm',[(0,-.1565,.02),(0,-.158,.26),(0,-.142,.40),(0,-.10,.49)],.0030,mat('sea'+coat,coat,1),T)
    AR=[]
    for sx in(-1,1):
        a=empty('arm',(sx*.232,0,.405),T);tube('a1',[(0,0,0),(sx*.050,-.03,-.10),(sx*.060,.02,-.26),(sx*.030,.14,-.30)],.060,cm,a,rad=[1.05,1.05,.95,.85]);AR.append(a)
    HD=empty('hd',(0,.0,.640),T);ball('fa',(.088,.098,.105),(0,.012,-.025),mat('skn','#dda37e',.55,sss=.15),HD,32)
    r=np.random.default_rng(seed);n=5200;th=r.uniform(pi*1.0,2*pi,n);X=np.zeros((n,6,3));ln=r.uniform(.6,1,n)*(.150 if name=='me' else .062)
    for k in range(6):u=k/5;rr=.094+.006*r.random(n)+.016*math.sin(u*2.6)*(1 if name=='me' else .1);X[:,k]=np.stack([np.cos(th)*rr,.010+np.sin(th)*rr,.030-ln*u],1)
    strandsob(X,.0011*np.array([1,1,1,.9,.7,.4]),furmat('hr'+name,hairc[0],hairc[1],.45),HD);H=hat(HD,kh,kb,pc,'#ffffff' if pc=='#ffffff' else pc,seed,.98);H.location=(0,.004,.018);H.rotation_euler=(.10,0,0)
    sc=scarf(T,.080,.540,ks,0,.046,.022,.30,-pi/2+(.45 if name=='me' else -.45),1.0,1 if name=='me' else -1)
    return dict(P=P,T=T,H=HD,A=AR)
ME=person('me','#e6483d',KYEL,KCRM,'#ffffff',KCRM,('#5a2f18','#a4602f'),1.0,21);TOM=person('tom','#155f78',KTEAL,KORA,'#ff7a2f',KORA,('#2c2420','#6a5648'),1.07,22)
def us(on,xm=.52,xt=-.52,lean=0,nod=(0,0),yaw=(0,0),dz=(0,0),br=0,tilt=(0,0)):
    for p,x,s,i in((ME,xm,-1,0),(TOM,xt,1,1)):
        tree(p['P'],on)
        if on:p['P'].location=(x,.02,dz[i]);p['T'].rotation_euler=(0,s*lean,0);p['T'].scale=(1,1+.012*br,1+.004*br);p['H'].rotation_euler=(-nod[i],s*lean*.8+tilt[i],yaw[i])
# --- FLASK, MUGS (origin = middle of the base)
def mk_flask(par):
    F=empty('fl',(0,0,0),par);m=img('tart'+par.name,'tartan.png',.35);grid('fb',lambda u,v:(.046*math.cos(2*pi*u),.046*math.sin(2*pi*u),.012+.200*v),64,4,m,F,lambda u,v:(u*2,v*1.4));lathe('f0',spl([(0,0),(.046,.0),(.048,.006),(.0475,.014)]),chrome,(0,0,0),F,48);lathe('f1',spl([(.0475,.210),(.048,.216),(.044,.226),(.036,.236),(.033,.244)]),chrome,(0,0,0),F,48)
    C=empty('cup',(0,0,.240),F);rm=mat('fred','#d3202f',.25,coat=.8);lathe('fc',spl([(.0365,.0),(.0375,.004),(.0365,.050),(.032,.058),(0,.060)]),rm,(0,0,0),C,48);tube('fh',[(.046,0,.17),(.080,0,.165),(.084,0,.12),(.080,0,.07),(.046,0,.065)],.0075,mat('fhd','#1b1d22',.4,coat=.5),F);return F,C
def mk_mug(par,png,rim,tea=True):
    M=empty('mug',(0,0,0),par);em=mat('enam','#fffdf6',.18,coat=.8);rm=mat('rim'+rim,rim,.2,coat=.8);lathe('mu',spl([(0,.002),(.036,.002),(.041,.007),(.042,.02),(.042,.078),(.0425,.084)],3)+[(.0395,.084),(.0385,.012),(0,.010)],em,(0,0,0),M,56);tube('mr',[(.0412*math.cos(a),.0412*math.sin(a),.085) for a in np.linspace(0,2*pi,24)[:-1]],.0022,rm,M,cyc=True);HNe=empty('mhe',(0,0,0),M);HNe.rotation_euler=(0,0,.75);tube('mh',[(.041,0,.070),(.066,0,.071),(.071,0,.045),(.060,0,.022),(.041,0,.020)],.0050,rm,HNe)
    grid('lb',lambda u,v:(.0426*math.sin((u-.5)*1.55),-.0426*math.cos((u-.5)*1.55),.029+.030*v),24,2,img('m_'+png+par.name,png+'.png',.6),M,None,False)
    TE=lathe('te',[(0,0),(.0388,0)],mat('teac','#a8541c',.06,coat=1),(0,0,.070),M,40);TE.hide_render=not tea;M['x']=1;return M,TE
FA,FCA=mk_flask(A);M1,TE1=mk_mug(A,'mug_me','#ffb400');M2,TE2=mk_mug(A,'mug_tom','#0d7f92');STRM=tube('strm',[(0,0,0),(0,0,-.03),(0,0,-.07),(0,0,-.12)],.0048,mat('teas','#c4702a',.05,coat=1,emit=.15),A,rad=[1,.85,.75,.7])
MTT=empty('mtt',(0,0,0),A);MA=empty('mta',(0,0,0),MTT);MR=KTEAL;MW=KORA
#MITT
kuv(grid('sl',lambda u,v:((.052+.016*v)*math.cos(2*pi*u),(.042+.016*v)*math.sin(2*pi*u),-.108-.60*v),40,30,mat('co#155f78','#155f78',.85),MA),3,3)
BAG=empty('bag',(0,0,0),A);grid('bg',lambda u,v:(lambda r:(r*math.cos(2*pi*u),r*math.sin(2*pi*u),.40*v))(.034*math.sin(pi*min(1,.12+.88*v if v<.9 else 1-(v-.9)*6))**.5+.001),28,40,mat('bagu','#d98f3a',.7,bump=.8,scale=40,c2='#f0bd6a'),BAG)
BIRD=[]
for k in range(5):b_=empty('bird',(0,0,0),A);bl=[mesh('w',[(0,0,0),(s_*.20,.06,.05),(s_*.42,-.02,.0),(s_*.20,-.05,.03)],[(0,1,2,3)],mat('birdm','#3a2b3a',1),b_,False) for s_ in(-1,1)];BIRD.append((b_,bl))
def birds(t,on=True):
    for k,(b,w) in enumerate(BIRD):
        tree(b,on);b.location=(-5.5+t*1.05+k*.75+(k%2)*.3,15,5.0+.35*math.sin(k*2.1)+.25*t+(k%3)*.4);f=.55*math.sin(t*13+k*1.7);w[0].rotation_euler=(0,f,0);w[1].rotation_euler=(0,-f,0)
# --- the painted world behind
BD_M=mat('bdm','#000000',1);N_,L__=nodes(BD_M);BT_=N_.new('ShaderNodeTexImage');BT_.extension='EXTEND';EM_=N_.new('ShaderNodeEmission');L__.new(BT_.outputs[0],EM_.inputs[0]);L__.new(EM_.outputs[0],next(q for q in N_ if q.type=='OUTPUT_MATERIAL').inputs[0]);BDQ=quad('bdq',34,34*VV.VH/VV.VW,BD_M,A);BDQ.location=(0,46,1.35-(1-VV.HZ/VV.VH)*34*VV.VH/VV.VW)
for a_ in('visible_diffuse','visible_glossy','visible_shadow'):setattr(BDQ,a_,False)
_k=0;_im=None;_last=None
def world_view(node,key=None,**kw):
    global _k,_im,_last
    kk=(id(node),key)
    if key is not None and kk==_last:return
    p=VV.view(**kw);l_=p.mean(2,keepdims=True);nt_=kw.get('a')=='night';p=np.clip(l_+(p-l_)*(1.25 if nt_ else 1.7),0,None)*(1.0 if nt_ else 1.02);o=node.image;_k+=1;im=bpy.data.images.new('v%d'%_k,VV.VW,VV.VH,float_buffer=True);im.pixels.foreach_set(np.concatenate([p[::-1],np.ones((VV.VH,VV.VW,1),'f4')],2).astype('f4').reshape(-1));im.update();node.image=im;_last=kk
    if o:bpy.data.images.remove(o)
# ================================================================== B  THE BEDROOM (x=20): bed along y, window on the left wall
CB=setcol('B');B=empty('B',(20,0,0));wp=img('wpm','wallp.png',.9)
grid('wb',lambda u,v:(-3+6*u,1.0,-.2+3*v),1,1,wp,B,lambda u,v:(u*14,v*7),False)
WLN=[];wl_=empty('wl',(0,0,0),B)
for (y0,y1,z0,z1) in((-2.6,.02,-.2,3),(.84,1.0,-.2,3),(.02,.84,-.2,.62),(.02,.84,1.62,3)):grid('wl',lambda u,v:(-2.05,y0+(y1-y0)*u,z0+(z1-z0)*v),1,1,wp,wl_,lambda u,v:((y0+(y1-y0)*u)*2.33,(z0+(z1-z0)*v)*2.33),False)
wf=mat('wfr','#fff8ea',.4,coat=.3)
for s_,l_ in(((.05,.04,1.04),(-2.03,.02,1.12)),((.05,.04,1.04),(-2.03,.84,1.12)),((.05,.03,1.0),(-2.04,.43,1.12)),((.05,.86,.04),(-2.03,.43,1.63)),((.05,.86,.03),(-2.04,.43,1.17)),((.12,.92,.035),(-2.0,.43,.61))):box('wf',s_,l_,wf,B,.006)
WM=mat('winm','#000000',1);N_,L__=nodes(WM);WT=N_.new('ShaderNodeTexImage');EM2=N_.new('ShaderNodeEmission');L__.new(WT.outputs[0],EM2.inputs[0]);L__.new(EM2.outputs[0],next(q for q in N_ if q.type=='OUTPUT_MATERIAL').inputs[0]);WQ=grid('wq',lambda u,v:(-2.3,-.25+1.4*u,.35+1.6*v),1,1,WM,B,lambda u,v:(.92-.55*u,.36+.42*v),False)
mesh('fl',[(-3,-4,0),(3,-4,0),(3,1,0),(-3,1,0)],[(0,1,2,3)],wood_('fl_','#c98e4e',1.1,.5,.1,0,.7),B,False)
hb_=wood_('hbw','#8a5428',1.3,.45,.2,0,.55);box('hb',(1.36,.05,1.02),(0,.93,.52),hb_,B,.02);box('mt',(1.22,1.95,.30),(0,-.05,.36),mat('shm','#fffaf0',.9),B,.05);wht=mat('pil','#fffdf8',.9,sheen=.3,bump=.15,scale=30)
PIL=[cush('pi',.56,.40,.17,(sx*.30,.62,.585),(.16,0,0),m=wht,p=B,puff=.02) for sx in(-1,1)]
DV=img('dvm','duvet.png',.92,sheen=.3)
def duvf(br=0,a=1.0,up=(0,0)):
    def f(u,v):
        x=-.78+1.56*u;y=-1.02+1.50*v;h=.0
        for sx,k in((-1,0),(1,1)):h+=(.185+.02*br)*math.exp(-((x-sx*.30)/.175)**2)*(.35+.65*sm((y+1.0)/.7))*(1+.06*math.sin(y*9+k*2))*(1+.35*up[k]*math.exp(-((y-.35)/.2)**2))
        e=max(0,abs(x)-.60);z=.545+h*a+.008*math.sin(x*23+y*7)+.007*math.sin(y*19-x*8)-2.1*e*e*4-.0*y;ed=max(0,-(y+.92));return(x*(1-.05*e),y,z-ed*2.2+.022*math.exp(-((y-.46)/.03)**2))
    return f
DO=grid('dv',duvf(),90,90,DV,B,lambda u,v:(u*3.1,v*3.0))
def duv(br,up=(0,0)):f=duvf(br,1,up);DO.data.vertices.foreach_set('co',np.array([f(i/90,j/90) for j in range(91) for i in range(91)],'f4').reshape(-1));DO.data.update()
BH=[];BJ=[]
def scarf_(e,sx):return tube('cl',[(.062*math.cos(a),.055*math.sin(a),-.135) for a in np.linspace(0,2*pi,14)[:-1]],.013,mat('clr%d'%sx,'#fff6e4',.9),e,cyc=True)
for sx,kh,kb,pc,sd,hr in((1,KYEL,KCRM,'#ffffff',31,('#5a2f18','#a4602f')),(-1,KTEAL,KORA,'#ff7a2f',32,('#2c2420','#6a5648'))):
    e=empty('bh',(sx*.30,.60,.735),B);e.rotation_mode='XYZ';H=hat(e,kh,kb,pc,pc,sd,.98);H.rotation_euler=(0,0,0);ball('fh',(.092,.092,.095),(0,0,-.005),mat('hr_%d'%sx,hr[0],.7,sheen=.3),e,28);BH.append(e)
    pj=mat('pj%d'%sx,('#ffe08a' if sx>0 else '#7fd0d6'),.9,sheen=.4,bump=.2,scale=300);BJ.append([ball('pj',(.205,.125,.235),(0,.01,-.355),pj,e,48),tube('nk',[(0,0,-.16),(0,0,-.05)],.045,mat('skn2','#dda37e',.6),e),scarf_(e,sx)])
NT=[];ntm=mat('ntm','#2b9c94',.45,coat=.3)
for sx in(-1,1):
    e=empty('nt',(sx*.84,.66,0),B);NT.append(e);box('n1',(.36,.36,.05),(0,0,.555),ntm,e,.012);box('n2',(.32,.32,.40),(0,0,.33),ntm,e,.01);box('n3',(.27,.02,.14),(0,-.165,.44),mat('ntd','#37b3aa',.45,coat=.3),e,.008);ball('n4',.014,(0,-.185,.44),brass,e,20)
# red alarm clock, faces -y in its own frame
AC=empty('ac',(0,0,0),B);acr=mat('acr','#ea2f2a',.22,coat=.9);o_=empty('acb',(0,0,.062),AC);o_.rotation_euler=(pi/2,0,0)
lathe('a1',spl([(0,-.024),(.040,-.024),(.052,-.016),(.054,.0),(.054,.020),(.050,.026),(.047,.024)]),acr,(0,0,0),o_,64);lathe('a2',[(.047,.0215),(0,.0215)],mat('w_','#ffffff',.5),(0,0,0),o_,48);q_=quad('fc',.092,.092,img('fcm','face.png',.5),AC);q_.location=(0,-.0222,.016)
HM=empty('hm',(0,-.0235,.062),AC);HH=empty('hh',(0,-.0230,.062),AC);box('m',(.0032,.001,.036),(0,0,.016),blk,HM,0);box('h',(.0044,.001,.025),(0,0,.010),blk,HH,0)
for sx in(-1,1):b_=lathe('be',spl([(0,.018),(.013,.016),(.021,.006),(.023,0)]),chrome,(sx*.030,0,.118),AC,32);b_.rotation_euler=(0,sx*.45,0);tube('le',[(sx*.030,0,.018),(sx*.044,0,0)],.0045,acr,AC)
HAM=tube('ha',[(0,0,.118),(0,0,.142)],.0022,chrome,AC);tube('hn',[(-.030,0,.140),(-.026,0,.160),(0,0,.166),(.026,0,.160),(.030,0,.140)],.0024,chrome,AC)
def clk(h):HM.rotation_euler=(0,2*pi*(h%1),0);HH.rotation_euler=(0,2*pi*(h%12)/12,0)
DG=empty('dg',(0,0,0),B);box('d1',(.215,.09,.100),(0,0,.052),mat('dgb','#f2ead8',.35,coat=.4),DG,.018);box('d2',(.185,.01,.080),(0,-.042,.052),mat('dgk','#0a080c',.1,coat=1),DG,.003);q_=quad('dq',.176,.074,screenm('digi.png',2.2),DG);q_.location=(0,-.0478,.0155)
PW=empty('slam',(0,0,0),B);pwm=img('pwm','stripe.png',.9,sheen=.3)
def pwf(sg):
    def f(u,v):
        a,b=2*u-1,2*v-1;x=.235*a*(1-.10*(1-b*b)*0+.045*(b*b-1)*1.6);y=.175*b*(1+.045*(a*a-1)*1.8);t=.082*(max(0,(1-a**4)*(1-b**4)))**.55*(1+.10*math.sin(a*5+b*3));return(x,y,sg*t)
    return f
grid('pt',pwf(1),40,40,pwm,PW);grid('pb',pwf(-1),40,40,pwm,PW);_e=[(a,-1) for a in np.linspace(-1,1,14)]+[(1,b) for b in np.linspace(-1,1,14)]+[(a,1) for a in np.linspace(1,-1,14)]+[(-1,b) for b in np.linspace(1,-1,14)];tube('pp',[tuple(pwf(1)((a+1)/2,(b+1)/2)) for a,b in _e],.0045,mat('pip','#ff6f61',.8),PW,cyc=True)
BP=[phone(['a0','a1'],B) for _ in(0,1)]
STB=[]
# ================================================================== C  THE HALL (x=40): the front door, a stool, the flask
CC=setcol('C');C=empty('C',(40,0,0));dr=mat('drm','#7fcdb0',.40,coat=.35,bump=.03,scale=30);hw=mat('hwl','#2a4f8f',.85,bump=.05,scale=200)
for (x0,x1,z0,z1) in((-3,-.52,-.6,2.4),(.52,3,-.6,2.4)):mesh('hw',[(x0,.36,z0),(x1,.36,z0),(x1,.36,z1),(x0,.36,z1)],[(0,1,2,3)],hw,C,False)
fr_=mat('frw','#fff6e6',.45,coat=.2)
for sx in(-1,1):box('df',(.09,.10,3.2),(sx*.515,.34,1.0),fr_,C,.01)
Wx,Wz0,Wz1=.27,.36,1.02
for s_,l_ in(((.94,.05,.92),(0,.36,-.10)),((.94,.05,.5),(0,.36,1.27)),((.20,.05,.70),(-.37,.36,.69)),((.20,.05,.70),(.37,.36,.69))):box('d',s_,l_,dr,C,.004)
for sx in(-1,1):box('p1',(.34,.03,.40),(sx*.21,.338,-.05),dr,C,.014)
for s_,l_ in(((.56,.05,.030),(0,.335,Wz0)),((.56,.05,.030),(0,.335,Wz1)),((.034,.056,.70),(-.27,.334,.69)),((.034,.056,.70),(.27,.334,.69)),((.018,.03,.66),(0,.345,.69)),((.54,.03,.018),(0,.345,.69))):box('wd',s_,l_,fr_,C,.005)
HWM=mat('hwm','#000000',1);N_,L__=nodes(HWM);HT_=N_.new('ShaderNodeTexImage');EM3=N_.new('ShaderNodeEmission');L__.new(HT_.outputs[0],EM3.inputs[0]);L__.new(EM3.outputs[0],next(q for q in N_ if q.type=='OUTPUT_MATERIAL').inputs[0]);grid('hq',lambda u,v:(-.7+1.4*u,1.2,-.05+2.0*v),1,1,HWM,C,lambda u,v:(.10+.80*u,.36+.60*v),False)
box('lb',(.020,.02,.10),(.40,.325,.32),brass,C,.006);tube('lh',[(.40,.32,.34),(.40,.28,.34),(.33,.275,.342)],.009,brass,C)
rl=box('rl',(.84,.024,.055),(0,.322,.262),wood_('rlw','#8a5428',1.3,.5,.1,0,.6),C,.008)
HC=[]
for sx,kh,kb,pc,sd in((1,KYEL,KCRM,'#ffffff',41),(-1,KTEAL,KORA,'#ff7a2f',42)):
    tube('hk',[(sx*.31,.31,.262),(sx*.31,.255,.262),(sx*.31,.240,.290)],.007,brass,C);e=empty('hc',(sx*.31,.235,.125),C);H=hat(e,kh,kb,pc,pc,sd,.92);HC.append(e)
stw=wood_('stw','#e0a865',1.4,.45,.25,0,.62);lathe('stt',spl([(0,-.034),(.185,-.034),(.200,-.026),(.200,-.008),(.188,0),(0,0)],3),stw,(0,0,0),C,72)
for k in range(3):a=pi/2+k*2*pi/3+.5;tube('sl',[(.13*math.cos(a),.13*math.sin(a),-.02),(.19*math.cos(a),.19*math.sin(a),-.62)],.017,stw,C)
FC,FCC=mk_flask(C);MC1,T1_=mk_mug(C,'mug_me','#ffb400',False);MC2,T2_=mk_mug(C,'mug_tom','#0d7f92',False);MC3,T3_=mk_mug(C,'mug_br','#e23b3b',False)
_gg=np.random.default_rng(8);X=np.zeros((420,5,3));a=_gg.uniform(0,6.28,420);r=.034*np.sqrt(_gg.random(420));h=_gg.uniform(.05,.115,420);b=_gg.uniform(.0,.05,420)
for k in range(5):u=k/4;X[:,k]=np.stack([r*np.cos(a)+b*u*u*np.cos(a),r*np.sin(a)+b*u*u*np.sin(a),.05+h*u*1.05-.03*u*u*b/.05],1)
strandsob(X,.0014*np.array([1,1,.9,.7,.2]),furmat('gcup','#3f7a22','#b6e06a',.6),MC3);fl_=empty('dz',(.012,-.022,.128),MC3)
for k in range(11):a=k*2*pi/11;o=ball('pt',(.0085,.0036,.0012),(.011*math.cos(a),.011*math.sin(a),0),mat('daisy','#ffffff',.6),fl_,12);o.rotation_euler=(0,-.2,a)
ball('dc',(.0055,.0055,.0035),(0,0,.001),mat('dcy','#ffc21f',.6),fl_,14);tube('ds',[(0,0,0),(-.004,.006,-.04),(-.010,.016,-.08)],.0011,mat('dst','#5a9a2f',.7),fl_)
fl_.rotation_euler=(.75,.1,0)
NOT=empty('not',(.0,-.060,0),C);nq=grid('nq',lambda u,v:(-.064+.128*u,.010*math.sin(v*2.2)-.002+.05*v*.35,.0805*v),10,10,img('ntq','note.png',.8),NOT)
# ================================================================== P  THE PHONE, New Year's Eve (x=60)
CP=setcol('P');P=empty('P',(60,0,0));kb_=knitm('kbl',c='#5b3fc4');kuv(grid('bl',lambda u,v:(-.5+1.0*u,-.6+1.2*v,.006*math.sin(u*21+v*5)*math.sin(v*13)-.004),60,60,kb_,P),15,20)
PH,SCR=phone(['k0','k4','k8','k11','k14','k18','k21','k25','k29','k33','k37','k41','k44','c0','c1','c2'],P);r=np.random.default_rng(12)
for k in range(90):
    x,y=r.uniform(-.22,.22),r.uniform(-.28,.28)
    if abs(x)<.050 and abs(y)<.092:continue
    b_=quad('cf',.010,.010,mat('cf%d'%(k%5),('#ffc21f','#ff5a7a','#35c4d8','#ffffff','#8ee05a')[k%5],.4),P,True);b_.location=(x,y,.006);b_.rotation_euler=(r.uniform(-.3,.3),r.uniform(-.3,.3),r.uniform(0,3))
for (x,y,c_,s_) in((.105,.03,'#ff5a7a',1),(-.10,-.09,'#ffc21f',2)):tube('stm',[(x+.018*math.cos(q*.9),y+.018*math.sin(q*.9)+(q-9)*.006*s_*.5,.010+.006*math.sin(q*1.3)) for q in range(26)],.0032,mat('sm'+c_,c_,.35,coat=.4),P)
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1=bpy.data.lights.new('p1','POINT');P1o=link(bpy.data.objects.new('p1',P1));P1.shadow_soft_size=.06;P2=bpy.data.lights.new('p2','POINT');P2o=link(bpy.data.objects.new('p2',P2));P2.shadow_soft_size=.06
def point(o,loc=None,e=0,c='#ffffff',s=.06):
    o.hide_render=loc is None or e<=0
    if loc is not None:o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.data.shadow_soft_size=s
for l_ in(FL,F2,F3,P1o,P2o,SO):
    for c_ in list(l_.users_collection):c_.objects.unlink(l_)
    LC.objects.link(l_)
