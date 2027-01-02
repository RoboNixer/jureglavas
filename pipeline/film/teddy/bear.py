# ================================================================== GERALD: an old mohair teddy, 40 cm sitting, faces -y, sits on z=0
CK=setcol('K');GK=empty('gerald',(0,0,0));FR1=furmat('moh1','#b87424','#ffd276',.6);FR2=furmat('moh2','#cf9a4c','#ffe3a6',.6);ROOT=mat('root','#9a6222',.95);ROT2=mat('root2','#c8954a',.95);FELT=mat('felt','#e7b887',.95,sheen=.5,bump=.3,scale=200);NOS=mat('nos','#3a1d14',.7,bump=.8,scale=160)
def under(par,ell,m=ROOT,k=.975):
    for c_,q in ell:ball('ub',tuple(x*k for x in q),c_,m,par,28)
GB_=empty('gbody',(0,0,0),GK);_b=[((0,0,.105),(.092,.078,.105)),((0,.004,.165),(.074,.064,.062))]
under(GB_,_b);fur('bf',_b,15000,.019,(0,0,-1),FR1,GB_,1,.50,.0045,.72,620,.00050,.15)
GH_=empty('ghead',(0,-.004,.205),GK);GH_.rotation_mode='ZXY';_h=[((0,-.002,.082),(.092,.080,.080)),((0,-.030,.070),(.072,.066,.062))]
under(GH_,_h)
_mz=np.array((0,-.095,.062));_ey=[np.array((-.036,-.080,.098)),np.array((.036,-.080,.098))]
fur('hf',_h,14000,.018,lambda q:(q-_mz)/np.linalg.norm(q-_mz)+np.array((0,.3,.1)),FR1,GH_,2,.45,.0042,.72,640,.00050,.12,lambda P:(np.linalg.norm((P-_mz)/np.array((.040,.05,.032)),axis=1)>1)&(np.linalg.norm(P-_ey[0],axis=1)>.013)&(np.linalg.norm(P-_ey[1],axis=1)>.019))
_m=[((0,-.088,.060),(.042,.036,.031))];under(GH_,_m,ROT2);fur('mfu',_m,4200,.0075,lambda q:(q-np.array((0,-.13,.072)))/.05,FR2,GH_,3,.35,.0015,.5,None,.00045,.1,lambda P:P[:,1]<-.066)
for s in(-1,1):
    e_=[((s*.074,.002,.150),(.034,.017,.034))];under(GH_,e_);fur('ef',e_,3000,.012,lambda q,s=s:(q-np.array((s*.06,0,.13))),FR1,GH_,5+s,.45,.003,.7,160,.0005,.05,lambda P,s=s:~((P[:,1]<-.006)&(np.hypot(P[:,0]-s*.074,P[:,2]-.150)<.021)));o=ball('ei',(.022,.006,.022),(s*.074,-.013,.150),FELT,GH_,24)
ball('gn',(.0175,.0095,.0125),(0,-.1235,.0735),NOS,GH_,28,lambda d:(d[0]*.0175*(1+.35*d[2]),d[1]*.0095,d[2]*.0125))
tube('gm',[(0,-.1265,.062),(0,-.1275,.054),(0,-.1262,.047)],.0019,NOS,GH_);[tube('gm2',[(0,-.1262,.047),(s*.010,-.1245,.0415),(s*.021,-.1165,.0435)],.0019,NOS,GH_) for s in(-1,1)]
ball('eL',(.0115,.0085,.0115),(-.036,-.0835,.099),mat('bead','#0b0706',.06,coat=1),GH_,28)
RB=mat('rbut','#e0202c',.25,coat=.8);BT=empty('btn',(.037,-.0865,.099),GH_);BT.rotation_euler=(pi/2+.12,0,.38);lathe('bd',spl([(0,.0025),(.0115,.0025),(.0140,.0052),(.0168,.0045),(.0172,.001),(0,-.001)],3),RB,(0,0,0),BT,40);[ball('bh',(.0021,.0021,.0010),(a*.0042,b*.0042,.0030),mat('hole','#3a0508',.9),BT,12) for a in(-1,1) for b in(-1,1)];[tube('bt',[(-.0042*q,-.0042,.0032),(0,0,.0052),(.0042*q,.0042,.0032)],.0011,mat('thr','#fff0d0',.8),BT) for q in(-1,1)]
# the patch somebody sewed on, with big stitches
PT_=grid('pat',lambda u,v:(lambda x,z:(x,-.0785*math.sqrt(max(.01,1-((x)/.092)**2-((z-.105)/.105)**2))-.0195,z))(-.052+.052*u,.060+.052*v),14,14,img('gingm','ging.png',.95),GB_)
for i in range(16):
    u=i/4;k=int(u);f=u-k+.125;a,b={0:(f,0),1:(1,f),2:(1-f,1),3:(0,1-f)}[k];dx,dz={0:(0,.006),1:(-.006,0),2:(0,-.006),3:(.006,0)}[k];P=lambda a,b,o=0:(-.052+.052*a,-.0785*math.sqrt(1-((-.052+.052*a)/.092)**2-((.060+.052*b-.105)/.105)**2)-.0215,.060+.052*b);p=P(a,b);tube('st',[(p[0]-dx*.6,p[1]+.001,p[2]-dz*.6),(p[0],p[1]-.0015,p[2]),(p[0]+dx,p[1],p[2]+dz)],.0011,mat('thr2','#2b6fd0',.8),GB_)
def limb(ell,n,L,flow,seed):
    e=empty('limb',(0,0,0),GK);e.rotation_mode='XYZ';under(e,ell);fur('lf',ell,n,L,flow,FR1,e,seed,.45,.004,.72,n//24,.0005,.10);return e
GA=[]
for s in(-1,1):
    e=limb([((0,0,-.030),(.029,.029,.040)),((0,-.002,-.072),(.028,.028,.036)),((0,-.005,-.110),(.031,.030,.034))],5200,.016,(0,0,-1),10+s);e.location=(s*.080,-.006,.178);ball('pp',(.018,.006,.021),(0,-.046,-.114),FELT,e,24);GA.append(e)
GL=[]
for s in(-1,1):
    e=limb([((0,-.030,0),(.036,.042,.036)),((0,-.080,0),(.034,.042,.034)),((0,-.120,.014),(.038,.026,.050))],6200,.016,(0,-1,-.2),20+s);e.location=(s*.056,-.045,.042);ball('fp',(.027,.006,.037),(0,-.153,.016),FELT,e,28);GL.append(e)
AC={}
def acc(k,par):AC[k]=empty('ac_'+k,(0,0,0),par);return AC[k]
# winter: knitted bobble hat and scarf
TEA_=knitm('tealk',c='#12a6a0');CRK=knitm('crk',c='#fff0d8')
e=acc('hat',GH_);e.scale=(.82,.82,.92);e.location=(0,.006,.036);e.rotation_euler=(.10,0,0);hf=lambda u,v:(lambda a,r:(r*math.cos(a),r*math.sin(a)*.92,.108+.095*math.sin(v*pi/2)))(2*pi*u,.104*math.sqrt(max(0,1-(v*.985)**2.4)));kuv(grid('hf',hf,64,24,TEA_,e),9,1.9);kuv(grid('hb',lambda u,v:(lambda a,b:((.105+.012*math.cos(b))*math.cos(a),(.105+.012*math.cos(b))*math.sin(a)*.92,.116+.021*math.sin(b)))(2*pi*u,2*pi*v),80,14,CRK,e),9,1.2);fur('pom',[((0,0,.212),(.018,.018,.018))],2600,.024,(0,0,1),furmat('pomf','#ff8a5a','#ffd0a8',.6),e,31,.97,.002,.3,None,.0008,.0)
e=acc('scarf',GB_);kuv(grid('sc',lambda u,v:(lambda a,b:((.076+.020*math.cos(b))*math.cos(a),(.070+.022*math.cos(b))*math.sin(a)-.006,.203+.020*math.sin(b)+.006*math.sin(a*3)))(2*pi*u,2*pi*v),80,16,TEA_,e),9,1.6);o=cush('sce',.048,.016,.125,(.040,-.099,.135),(.10,.10,0),m=TEA_,p=e,puff=.004);kuv(o,2,2.2);o=cush('sce2',.048,.018,.022,(.033,-.1055,.078),(.10,.10,0),m=CRK,p=e,puff=.002);kuv(o,2,.5)
# beach: sunglasses and a dab of sun cream
e=acc('sun',GH_);WRM=mat('wrm','#ff4f6a',.2,coat=.8);LNS_=mat('lns','#14101c',.05,coat=1)
for s in(-1,1):tube('sg',[(s*.037+.031*math.cos(a),-.1005+.10*abs(s*.037+.031*math.cos(a))**1.35,.101+.027*math.sin(a)) for a in np.linspace(0,2*pi,21)[:-1]],.0052,WRM,e,cyc=True);o=ball('sl',(.030,.004,.026),(s*.037,-.0985+.0012,.101),LNS_,e,32);o.rotation_euler=(0,0,s*.20);tube('sa',[(s*.066,-.094,.108),(s*.096,-.05,.112),(s*.098,.0,.108)],.0042,WRM,e)
tube('sb',[(-.008,-.102,.106),(0,-.104,.110),(.008,-.102,.106)],.0048,WRM,e)
CRMW=mat('cream','#ffffff',.35,coat=.4);e=acc('cream',GH_);ball('cr',1,(0,-.131,.080),CRMW,e,32,lambda d:(d[0]*.019*(1+.2*math.sin(d[0]*9)),d[1]*.008,d[2]*.015*(1+.25*math.sin(d[0]*7+1))))
# pyramids: a straw hat
e=acc('straw',GH_);e.location=(0,.004,0);e.rotation_euler=(-.14,0,.0);stw=mat('straw','#f7d98c',.8,bump=.6,scale=120,c2='#e2b45c');lathe('hb',spl([(.165,.128),(.166,.132),(.12,.143),(.094,.146),(.090,.180),(.078,.206),(.04,.216),(0,.217)],5),stw,(0,0,0),e,64);lathe('hr',[(.0950,.149),(.0925,.172)],mat('hrib','#e0202c',.6),(0,0,0),e,64)
for i in range(7):r_=.100+.0105*i;tube('hw',[(r_*math.cos(a),r_*math.sin(a),.1475-.0022*i-.0035*max(0,i-3)) for a in np.linspace(0,2*pi,41)[:-1]],.0032,stw,e,cyc=True,res=3)
# plane: a sleeping mask with sewn lashes
e=acc('mask',GH_);mm=img('maskm','mask.png',.55,sheen=.4)
def mk(u,v):x=(u-.5)*.176;z=(v-.5)*.062*(1-.28*math.exp(-(x/.016)**2)*(1 if v<.5 else 0));yb=-.082*math.sqrt(max(0,1-(x/.108)**2));return(x,yb-.030-.004*math.cos((v-.5)*pi)+.012*abs(v-.5),.104+z)
grid('mk',mk,40,14,mm,e);tube('ms',[(.086,-.046,.104),(.100,.0,.108),(.07,.075,.110),(0,.092,.110),(-.07,.075,.110),(-.100,.0,.108),(-.086,-.046,.104)],.0055,mat('mstr','#5a34b0',.7),e);tube('mr',[(-.088,-.046,.075),(-.05,-.100,.068),(0,-.114,.084),(.05,-.100,.068),(.088,-.046,.075)],.0032,mat('mstr','#5a34b0',.7),e)
# pistachio all over his nose
GRN=mat('pist','#7fce5a',.35,coat=.5,bump=.25,scale=90);e=acc('green',GH_);sdfmesh('gs',[((-.020,-.118,.064),(.018,-.122,.068),.012,.011),((.0,-.128,.078),(.010,-.130,.074),.011,.012),((.022,-.112,.052),(.030,-.104,.046),.008,.007),((-.026,-.110,.050),(-.018,-.118,.046),.008,.008),((.002,-.126,.052),(.001,-.121,.030),.008,.005)],.006,GRN,e,.0018);ball('gd',(.006,.006,.008),(.012,-.090,-.004),GRN,e,16);ball('gd2',(.010,.005,.008),(-.030,-.098,.084),GRN,e,16)
POSE0=dict(aL=(-.55,0,-.35),aR=(-.55,0,.35),lL=(0,0,-.22),lR=(0,0,.22))
def gerald(loc,rz=0,on=True,ac=(),head=(0,0,0),k=1.0,lean=0,roll=0,**p):   # aL is the arm on the left of the picture
    tree(GK,on)
    if not on:return
    for q,e in AC.items():tree(e,q in ac)
    GK.location=loc;GK.rotation_mode='ZXY';GK.rotation_euler=(lean,roll,rz);GK.scale=(k,)*3;GH_.rotation_euler=head;P=dict(POSE0,**p)
    GA[0].rotation_euler=P['aL'];GA[1].rotation_euler=P['aR'];GL[0].rotation_euler=P['lL'];GL[1].rotation_euler=P['lR']
