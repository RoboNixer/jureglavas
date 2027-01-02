exec(open("keys.py").read())
# ================================================================== WE ONLY TALK THROUGH THE WI-FI (metres). A kitchen table (top z=0) | B stairs (x=20) | K drum kit + Sam (x=60) in R his room or G the town hall
#HELP
#FUR
#KNIT
#LIGHT
#SDF
#MITT
#PARCELH
def ehead(par,at):   # me: brown hair in a bun with a yellow scrunchie
    p=empty('hp',at,par);e=empty('hd',(0,0,0),p);ball('sc',(.078,.096,.108),(0,0,0),skin,e);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.046,skin,p)
    for a in(-1,1):o=ball('er',(.012,.022,.032),(a*.084,.006,-.018),skin,e,20);o.rotation_euler=(0,0,a*.35)
    bc=np.array((0,-.050,.122));fur('hair',[((0,-.006,.012),(.083,.102,.108))],8500,.055,lambda q:(bc-q)/np.linalg.norm(bc-q),BHR,e,1,.03,.0010,.35,None,.00065,.0,lambda P:(P[:,1]<.045+.6*(P[:,2]))&(P[:,2]>-.070-.25*(P[:,1]+.05)))
    fur('bun',[(tuple(bc+np.array((0,-.004,.012))),(.047,.047,.036))],5600,.050,lambda q:(-(q-bc)[1],(q-bc)[0],.25),BHR,e,2,.06,.0012,.35,None,.00065,.0);tube('bb',[(.048*math.cos(k*pi/8),bc[1]+.048*math.sin(k*pi/8),bc[2]-.012) for k in range(16)],.011,mat('scr_','#ffd21f',.5),e,cyc=True);return p
def nosh(o):o.visible_shadow=False;return o
STEEL=mat('steel','#d8dce4',.16,metal=1);DK=mat('dkp','#17171c',.5);YEL=knitm('yel',c='#ffc21a');SKY=knitm('sky',c='#5aa9ff')
# ------------------------------------------------------------------ A kitchen
CA=setcol('A')
TBL=wood_('tblw','#b5662c',1.3,.50,.12,0,.55);box('tb',(1.9,1.05,.045),(0,.12,-.0225),TBL,None,.012)
TIL=boxm('tiles','tiles.png','tiles_h.png',.80,.80,.14,.9,.006);B_(TIL,'Coat Weight').default_value=.5;box('wall',(4,.05,2.6),(0,1.20,.5),TIL,None,0)
box('kfl',(6,6,.04),(0,-1.5,-.76),wood_('kflw','#6a3418',1.0,.5,.1),None,0)
# window with an evening street
box('wf',(.66,.06,.80),(-.34,1.165,.56),mat('wfr','#f4ecd8',.4,coat=.4),None,.008);STR_=quad('wv',.56,.70,screenm('street.png',.9),None);STR_.rotation_euler=(0,0,0);STR_.location=(-.34,1.130,.21)
for s_,l_ in(((.022,.02,.70),(-.34,1.125,.56)),((.56,.02,.022),(-.34,1.125,.60))):box('wb',s_,l_,mat('wfr','#f4ecd8'),None,.004)
# shelf with the router, jars, a plant
box('sh',(.78,.20,.030),(.52,1.07,.360),wood_('shw','#8a4a20',1.6,.4,.3),None,.006)
RT=empty('router',(.36,1.03,.378));rbox('rb',.26,.15,0,.045,.018,mat('rtr','#f6f6f8',.3,coat=.6),RT)
for x in(-.10,.10):tube('ra',[(x,.05,.04),(x*1.08,.055,.14),(x*1.18,.055,.27)],.0085,mat('rta','#24262e',.5),RT)
LED=[ball('ld',.0055,(-.07+.028*k,-.077,.024),emi('led%d'%k,'#39ff7a',6 if k else 9),RT,12) for k in range(5)]
for x,c_,h in((.60,'#e0402a',.15),(.70,'#f2b632',.12),(.81,'#e8e0c8',.17)):
    lathe('jr',[(0,0),(.040,0),(.044,.006),(.044,h-.02),(.036,h),(0,h)],mat('jc'+c_,c_,.25,coat=.8),(x,1.04,.376),None,32);lathe('jl',[(0,0),(.038,0),(.038,.022),(0,.024)],brass,(x,1.04,.376+h),None,32)
# lamp
LP=empty('lamp',(.17,.30,1.30));tube('co',[(0,0,0),(0,0,-.3),(0,0,-.72)],.004,DK,LP);ORG=mat('org','#ff6a1a',.22,coat=.9)
lathe('ls',spl([(.020,.14),(.034,.12),(.060,.10),(.115,.055),(.150,.0)],6)+[(.146,.0)]+spl([(.146,.0),(.110,.052),(.055,.094),(.0,.11)],6),ORG,(0,0,-.86),LP,56);ball('lb',.036,(0,0,-.825),emi('blb','#ffe0a8',9),LP,24)
pl=bpy.data.lights.new('pl','POINT');pl.energy=9;pl.color=lin('#ffd29a')[:3];pl.shadow_soft_size=.05;PLO=bpy.data.objects.new('pl',pl);link(PLO,LP);PLO.location=(0,0,-.90)
# plates of spaghetti
PAS=mat('pas','#ffc638',.35,coat=.35);SAU=mat('sau','#c01c0e',.18,coat=.9,bump=.5,scale=70);BAS=mat('bas','#2f8a2a',.45,coat=.2);CHS=mat('chs','#fff2c8',.6);BALLM=mat('mbl','#8a4522',.55,bump=1.0,scale=90,coat=.3)
def dome(r):return .050*max(0,1-(r/.098)**2)**.8+.012
def spagm(par,seed=1,nn=170):
    R=np.random.default_rng(seed);L=[]
    for k in range(nn):
        a=R.uniform(0,6.28);r=.092*math.sqrt(R.uniform(.02,1));da=R.uniform(1.6,4.2)*R.choice((-1,1));lay=R.uniform(.45,1.0);p=[];ph=R.uniform(0,6)
        for u in np.linspace(0,1,13):rr_=min(.100,max(.006,r*(1+.28*math.sin(ph+u*5))));aa=a+da*u;p.append((rr_*math.cos(aa),rr_*math.sin(aa),dome(rr_)*lay+.0035*math.sin(ph*3+u*9)+.004))
        L.append(p)
    o=strands('spg',L,.00195,PAS,par)
    for s in o.data.splines:
        for q in s.points:q.radius=1
    return o
def plate(loc,rz=0,seed=1,k=1.0,balls=True):
    e=empty('pl',loc);e.rotation_euler=(0,0,rz);e.scale=(k,k,k);c_=mat('plc','#fbf6ea',.14,coat=.9);bl=mat('plb','#2a4fd0',.14,coat=.9)
    lathe('p0',spl([(0,.004),(.070,.004),(.092,.010),(.118,.020),(.138,.026)],6)+[(.139,.023),(.110,.012),(.075,.0),(0,.0)],c_,(0,0,0),e,72);lathe('p1',[(.1235,.0228),(.1385,.0272),(.1405,.0240)],bl,(0,0,.0006),e,72)
    spagm(e,seed);R=np.random.default_rng(seed+5)
    def sf(u,v):a=2*pi*u;r=.056*v*(1+.14*math.sin(3*a+seed)+.09*math.sin(5*a));return(r*math.cos(a),r*math.sin(a),dome(r)+.011*(1-v**3)+.004*math.sin(a*4+v*8)-.006*(v>.97))
    grid('sau',sf,64,14,SAU,e)
    if balls:
        for a,r in((.4,.030),(2.6,.034),(4.6,.026)):ball('mb',.0140,(r*math.cos(a),r*math.sin(a),dome(r)+.019),BALLM,e,28)
    for a in(0.9,1.9):
        def lf(u,v,a=a):x=(u-.5)*.040;y=(v-.5)*.022*math.sin(pi*min(1,max(0,u*.96+.02)));return(x*math.cos(a)-y*math.sin(a)+.004,x*math.sin(a)+y*math.cos(a)+.006,.078+.006*math.sin(u*3)-abs(y)*.5+.002*a)
        grid('bsl',lf,14,8,BAS,e)
    shr=[]
    for _ in range(70):a=R.uniform(0,6.28);r=.060*math.sqrt(R.random());z=dome(r)+.0165;q=R.uniform(0,6.28);l=R.uniform(.004,.008);shr.append([(r*math.cos(a)-l*math.cos(q),r*math.sin(a)-l*math.sin(q),z),(r*math.cos(a),r*math.sin(a),z+.002),(r*math.cos(a)+l*math.cos(q),r*math.sin(a)+l*math.sin(q),z)])
    strands('chz',shr,.0008,CHS,e);return e
PLA=plate((0,-.150,0),0,1);PLB=plate((.0,.34,0),1,4,.94)
def fork(par,loc,rz):
    e=empty('fk',loc,par);e.rotation_euler=(0,0,rz);tube('fh',[(0,-.10,.004),(0,-.04,.006),(0,.02,.003),(0,.045,.004)],.0032,STEEL,e)
    for x in(-.0085,-.0028,.0028,.0085):tube('ft',[(x*.6,.044,.004),(x,.060,.005),(x,.088,.008)],.0015,STEEL,e)
    grid('fp',lambda u,v:((u-.5)*.021,.040+.022*v,.0035+.003*(2*u-1)**2),8,4,STEEL,e);return e
FK=fork(None,(-.190,-.17,0),.10);FK.scale=(1.25,)*3
# pepper mill, glass of water
MIL=empty('mill',(.012,.170,0));lathe('ml',spl([(.034,0),(.036,.02),(.024,.06),(.030,.10),(.022,.135),(.031,.155),(.033,.175),(.018,.197),(.010,.20),(.014,.212),(0,.224)],5),wood_('mlw','#5a2410',2.2,.22,.8),(0,0,0),MIL,40)
GL=empty('glass',(-.150,.075,0));GLM=glassm('glassw','#f4fbff',.30);lathe('gl',[(0,.004),(.030,.004),(.036,.012),(.040,.10),(.0415,.118),(.0400,.118),(.0380,.10),(.034,.016),(0,.012)],GLM,(0,0,0),GL,48)
WMT=glassm('watw','#d4ecf8',.55,.02);nr_,na_=22,48;_wr=np.linspace(0,.0372,nr_+1);_wp=[(0,0,0)]+[(r*math.cos(2*pi*a/na_),r*math.sin(2*pi*a/na_),0) for r in _wr[1:] for a in range(na_)];_wf=[(0,1+a,1+(a+1)%na_) for a in range(na_)]+[(1+(k-1)*na_+a,1+k*na_+a,1+k*na_+(a+1)%na_,1+(k-1)*na_+(a+1)%na_) for k in range(1,nr_) for a in range(na_)]
WA_=mesh('wat',_wp,_wf,WMT,GL);WA_.location=(0,0,.088);_wr2=np.array([math.hypot(p[0],p[1]) for p in _wp]);_wc=np.array(_wp,'f4')
def ripple(t,hits,g=1.0):
    z=np.zeros(len(_wr2))
    for h,a in hits:
        d=t-h
        if 0<=d<1.1:z+=a*g*.0026*np.sin(_wr2*520-d*46)*np.exp(-d*4.2)*(1-np.exp(-d*30))
    c=_wc.copy();c[:,2]=z;WA_.data.vertices.foreach_set('co',c.reshape(-1));WA_.data.update()
# the phone
PS=1.45;PHE=empty('ph',(0,.062,0));PHE.scale=(PS,)*3;PHI,SCR=phone(KEYS,PHE);PHI.location=(0,.080,0)   # bottom edge at the origin
def lean(x=0,y=.062,z=0,a=72,rz=0):PHE.location=(x,y,z);PHE.rotation_euler=(math.radians(a),0,rz)
# November things, sauce pan, oven glove, flowers
NOV=empty('nov');
for x,y,c_ in((.150,.05,'#ff8a1a'),(.185,.13,'#ff7a10')):lathe('md',spl([(0,.0),(.020,.002),(.034,.018),(.032,.038),(.014,.050),(0,.048)],6),mat('mnd',c_,.35,coat=.4,bump=.25,scale=300),(x,y,0),NOV,36)
def maple(par,loc,rz,c_,k=.05):
    P=[]
    for i in range(20):a=i/20*2*pi;r=k*((1.0,.45,.8,.40)[i%4] if not 13<=i<=17 else .35);P.append((r*math.sin(a),r*math.cos(a),.004+.004*math.sin(i*1.9)))
    o=mesh('mpl',[(0,0,.008)]+P,[(0,1+i,1+(i+1)%20) for i in range(20)],mat('lf'+c_,c_,.6),par,False);o.location=loc;o.rotation_euler=(0,0,rz);return o
maple(NOV,(-.10,.01,0),.5,'#d8401a',.055);maple(NOV,(.095,-.02,0),2.2,'#e89a1a',.045);maple(NOV,(-.165,-.06,0),4,'#b8281a',.05)
PAN=empty('pan',(-.165,.17,0));RED=mat('rede','#e01f2a',.14,coat=1);CRMe=mat('creme','#fff6e4',.2,coat=.8)
lathe('pn',[(0,0),(.090,0),(.098,.008),(.100,.110),(.104,.114),(.101,.117),(.095,.112),(.092,.012),(0,.010)],RED,(0,0,0),PAN,64);lathe('pni',[(.0945,.111),(.0915,.014),(0,.012)],CRMe,(0,0,0),PAN,64)
grid('pns',lambda u,v:(.0925*v*math.cos(2*pi*u),.0925*v*math.sin(2*pi*u),.086+.004*math.sin(u*25+v*9)*(1-v)+.003*math.sin(v*14)),60,12,SAU,PAN);tube('phd',[(.10,0,.085),(.14,.0,.088),(.14,.0,.088)],.010,RED,PAN)
tube('spn',[(-.03,.02,.07),(-.05,.01,.16),(-.085,-.02,.26)],.0065,wood_('spw','#c98a4a',2,.5),PAN)
CHK=img('chk','check.png',.95,sheen=.4,sx=1.6,sy=1.2);REDc=mat('redc','#d8222e',.9,sheen=.4)
def og(par,k=1.55):
    e=empty('og',(0,0,0),par);i=empty('ogi',(0,0,0),e);i.scale=(k,)*3;grid('mf',mf,56,36,CHK,i);grid('tf',tf,28,20,CHK,i);grid('cf',cf,64,12,REDc,i);return e
OGT=og(None,1.15);OGT.location=(.155,.045,.034);OGT.rotation_euler=(pi/2,0,-.5)
BLOB=empty('blob')
for x,y,r in((-.075,.0,.013),(-.060,-.03,.007),(.085,-.045,.009)):o=ball('bb',(r,r*.85,.0035),(x,y,.001),SAU,BLOB,24)
# Sam's hand with a drumstick
STW=wood_('stw','#e0a860',2.5,.35,.3,0,.7)
def stick(par,a,b,r=.0072):
    a,b=V(a),V(b);d=(b-a);o=lathe('stk',[(0,0),(r*.9,.002),(r,.01),(r,.62*d.length),(r*.55,.93*d.length),(r*.5,.935*d.length)]+[(r*.95*math.sin(q),d.length*.965-r*1.5*math.cos(q)) for q in np.linspace(.5,pi,7)],STW,a,par,20);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
SH=empty('shand',(0,0,0));HN=hand(SH,'pinch','#ffc21a','#ffc21a',1,1.15);stick(SH,(.095,.012,.050),(-.150,-.010,-.088),.0066)
TW=[]
_R=np.random.default_rng(7)
for k in range(26):
    a0=_R.uniform(0,6.28);w0=_R.uniform(.10,.90);p=[]
    for u in np.linspace(0,1,16):q=V((-.150,-.010,-.088)).lerp(V((.095,.012,.050)),.02+.20*(w0*.5+u*.5*_R.uniform(.9,1.1)));rr_=.016*(1-.5*abs(w0-.5))*(1+.15*math.sin(u*9+k));p.append((q.x+rr_*.5*math.cos(a0+u*11),q.y+rr_*math.sin(a0+u*11),q.z+rr_*.85*math.cos(a0+u*11)))
    TW.append(p)
for k in range(9):   # strands that hang down
    x=-.135+.03*_R.random();y=-.02+.03*_R.random();p=[(x+.006*math.sin(k+u*6)*u,y+.005*math.cos(k*2+u*5)*u,-.085-.13*u*(.6+.06*k)) for u in np.linspace(0,1,7)];TW.append(p)
_o=strands('twr',TW,.0021,PAS,SH)
for s_ in _o.data.splines:
    for q in s_.points:q.radius=1
ESK=[stick(PLB,(.085,.010,.235),(.014,.0,.045),.0066),stick(PLB,(-.060,.030,.240),(-.010,.0,.045),.0066)]
# poster on the wall, chair behind the table, second phone of the end
def frameq(png,w,h,loc,rz=0,par=None):o=quad('pq',w,h,img('pm_'+png+str(loc[0]),png,.55),par);o.location=loc;o.rotation_euler=(0,0,rz);return o
POS=empty('pos',(.44,1.165,.60));_p=frameq('poster.png',.50,.70,(0,0,0),0,POS)
for x in(-.19,.19):box('tp',(.07,.003,.026),(x,-.003,.69),mat('tpe','#fff3b0',.4),POS,0,(0,x*.8,0))
HF=hand(None,'flat','#5aa9ff','#fff1d6',1,1.0)
def chair(par,loc,rz=0,c='#c9342c',leg=STEEL):
    e=empty('chr',loc,par);e.rotation_euler=(0,0,rz);m=mat('chs'+c,c,.3,coat=.6);o=cush('st',.42,.40,.040,(0,0,.45),(0,0,0),.05,m,e,.0);grid('bk',lambda u,v:((u-.5)*.42,-.185-.05*v-.030*(1-(2*u-1)**2),.56+.30*v+.018*math.sin(pi*u)),20,10,m,e,None).modifiers.new('s','SOLIDIFY').thickness=.018
    for x in(-.18,.18):tube('l1',[(x,-.17,.45),(x,-.20,.60),(x,-.225,.84)],.010,leg,e);tube('l2',[(x,-.16,.44),(x*1.05,-.20,0)],.010,leg,e);tube('l3',[(x,.16,.44),(x*1.05,.19,0)],.010,leg,e)
    return e
KCH=chair(None,(.05,.88,-.74),pi,'#f2b632')
APR=mat('apr','#fff4e0',.9,sheen=.3)
def mum(par):   # me from behind: blue cardigan, apron strings with a bow, brown bun
    m=Man(par,SKY,ehead,.054)
    for s in(-1,1):tube('as',[(s*.185,-.085,.22),(s*.10,-.158,.30),(s*.075,-.142,.40),(s*.085,-.06,.475)],.011,REDc,m.T)
    tube('ab',[(-.19,-.06,.09),(-.10,-.155,.09),(0,-.168,.09),(.10,-.155,.09),(.19,-.06,.09)],.016,REDc,m.T)
    for s in(-1,1):tube('bw',[(0,-.178,.09),(s*.045,-.20,.135),(s*.095,-.195,.125),(s*.085,-.195,.085),(0,-.178,.088)],.010,REDc,m.T);tube('bt',[(0,-.178,.09),(s*.03,-.19,.02),(s*.045,-.185,-.07)],.010,REDc,m.T)
    sk=loftb('skt',[(-.86+.20,.255,.215,.0),(-.45,.225,.19,0),(-.20,.19,.155,0),(-.05,.160,.130,0),(.02,.15,.12,0)],mat('skt','#b3264a',.9,sheen=.4,bump=.3,scale=200),m.P,.86,.05);m.S=sk
    m.L=[]
    for s in(-1,1):m.L+=[tube('lg',[(s*.085,0,-.60),(s*.085,.0,-.84)],.045,mat('tgt','#2a2f4a',.8),m.P),ball('sl',(.052,.115,.045),(s*.085,.045,-.855),mat('slp','#ffd21f',.95,sheen=.5,bump=.7,scale=200),m.P,24)]
    return m
MA=mum(None)
MG=[og(None,1.15) for _ in(0,1)]
# ------------------------------------------------------------------ B the stairs, where things are left behind
CB=setcol('B');B0=empty('b0',(20,0,0));STP=mat('stp','#fbf4e4',.45,coat=.3);RUN=img('run','runner.png',.95,sheen=.4);ST=[]
for k in range(9):
    box('sb',(1.10,.26,.20),(0,k*.24,k*.185-.10),STP,B0,.012);o=quad('rt',.62,.232,RUN,B0,True);o.location=(0,k*.24-.006,k*.185+.0035);o=quad('rr',.62,.178,RUN,B0);o.location=(0,k*.24-.1325,k*.185-.184)
for s in(-1,1):
    w_=boxm('wls','stripes.png',None,.5,.5,.9);box('ws',(.06,4,4),(s*.60,1,.9),w_,B0,0);mesh('skb',[(s*.565,-.3,-.2),(s*.565,2.2,1.72),(s*.565,2.2,1.98),(s*.565,-.3,.06)],[(0,1,2,3)],STP,B0,False)
box('wb',(1.3,.06,4),(0,2.3,2.0),boxm('wls2','stripes.png',None,.5,.5,.9),B0,0)
def on(k,x):return empty('on',(x,k*.24-.02,k*.185+.004),B0)
e=on(0,-.20);lathe('mg',[(0,0),(.040,0),(.045,.006),(.045,.095),(.042,.095),(.040,.010),(0,.008)],mat('mg1','#1f5fe0',.16,coat=.9),(0,0,0),e,40);tube('mh',[(.043,0,.078),(.078,0,.072),(.078,0,.028),(.043,0,.020)],.007,mat('mg1','#1f5fe0'),e)
e=on(1,.17)
for z in(0,.098):o=lathe('lr',[(.020,0),(.055,0),(.056,.004),(.056,.092),(.055,.096),(.020,.096),(.020,0)],mat('lr','#fdfbf6',.9,bump=.2,scale=200),(0.004*(z>0),0,z),e,40)
e=on(2,-.10);e.scale=(1.1,)*3;rbox('tb',.27,.15,.012,.165,.03,mat('tst','#20c0b0',.16,coat=.9),e)
for x in(0,):
    for y in(-.028,.028):cush('br',.135,.024,.115,(x,y,.185),(0,0,0),.02,mat('brd','#c98a3e',.8,bump=.6,scale=70),e,.0)
tube('tl',[(.135,0,.11),(.165,0,.11)],.010,DK,e)
e=on(3,.14)
for k_,c_ in enumerate(('#ff7ab0','#fff1d6','#5aa9ff','#ffc21a')):cush('tw',.30,.19,.048,(0,.0,.026+.046*k_),(0,0,.04*(k_-1.5)),.02,mat('tw'+c_,c_,.95,sheen=.6,bump=.8,scale=260),e,.006)
e=on(4,-.16);e.scale=(1.3,)*3;YD=mat('yd','#ffd21f',.25,coat=.8);ball('d1',(.052,.065,.042),(0,0,.040),YD,e);ball('d2',.034,(0,-.030,.098),YD,e);ball('d3',(.016,.020,.008),(0,-.066,.094),mat('bk','#ff6a1a',.3,coat=.6),e,20);[ball('d4',.0055,(s*.018,-.056,.108),DK,e,12) for s in(-1,1)]
e=on(5,.14);lathe('fp',spl([(0,.004),(.085,.004),(.105,.014),(.120,.040)],6)+[(.117,.041),(.100,.018),(.083,.009),(0,.009)],DK,(0,0,0),e,48);tube('fh',[(.10,-.02,.030),(.18,-.05,.050),(.30,-.10,.060)],.012,DK,e)
e=on(6,-.12);lathe('pt',[(0,0),(.060,0),(.080,.13),(.085,.13),(.085,.15),(.070,.15),(.065,.13),(0,.12)],mat('ptt','#d8683a',.7),(0,0,0),e,40)
_R=np.random.default_rng(3)
for k in range(26):a=_R.uniform(0,6.28);h=_R.uniform(.16,.30);r=_R.uniform(.05,.16);tube('bl',[(0.02*math.cos(a),.02*math.sin(a),.12),(r*.4*math.cos(a),r*.4*math.sin(a),.12+h*.7),(r*math.cos(a),r*math.sin(a),.12+h)],.009,mat('pg%d'%(k%2),('#2f9a4a','#58b848')[k%2],.5),e,rad=[1,.9,.12])
MB=mum(B0)
# ------------------------------------------------------------------ K the drum kit and Sam (x=60), he faces us (-y)
CK=setcol('K');K0=empty('k0',(60,0,0));SHE=mat('shell','#16c2c8',.14,coat=1);SKN=mat('skn','#f6f1e6',.5);CYM=mat('cym','#e0b040',.20,metal=1);B_(CYM,'Roughness').default_value=.24
def drum(loc,r,h,rot=(0,0,0),front=None):
    e=empty('dr',loc,K0);e.rotation_euler=rot;lathe('ds',[(r,0),(r,h)],SHE,(0,0,0),e,56)
    for z in(0,h):tube('hp',[((r+.006)*math.cos(a),(r+.006)*math.sin(a),z) for a in np.linspace(0,2*pi,33)[:-1]],.010,STEEL,e,cyc=True)
    lathe('dh',[(0,h-.004),(r,h-.004)],SKN,(0,0,0),e,56);lathe('dh2',[(0,.004),(r,.004)],SKN,(0,0,0),e,56)
    for k in range(6):a=k*pi/3+.3;box('lg',(.018,.018,h*.55),((r+.010)*math.cos(a),(r+.010)*math.sin(a),h/2),STEEL,e,.004)
    return e
BD=drum((0,1.22,.33),.30,.38,(pi/2,0,0));_q=mesh('skf',[(.285*math.cos(2*pi*k/48),.285*math.sin(2*pi*k/48),0) for k in range(48)],[tuple(range(48))],img('skinm','skin.png',.5),BD,False);_uv=_q.data.uv_layers.new()
for i in range(48):_uv.data[i].uv=(.5+.5*math.cos(2*pi*i/48),.5+.5*math.sin(2*pi*i/48))
_q.location=(0,0,.386)
drum((-.17,1.06,.70),.14,.15,(.30,0,0));drum((.17,1.06,.70),.155,.17,(.30,0,0));SNR=drum((.20,1.40,.52),.17,.12,(.06,0,0));FT=drum((-.46,1.40,.28),.20,.32)
for x in(-.55,-.37):tube('fl',[(x,1.25,0),(x,1.27,.45)],.008,STEEL,K0)
tube('ss',[(.20,1.40,0),(.20,1.40,.52)],.012,STEEL,K0)
def cymb(loc,r,rot):
    tube('cs',[(loc[0],loc[1],0),(loc[0],loc[1],loc[2])],.010,STEEL,K0);p=empty('cy',loc,K0);p.rotation_euler=rot;e=empty('ci',(0,0,0),p);lathe('cm',spl([(0,.022),(.02,.021),(.036,.010),(.05,.006),(r*.6,.0),(r,-.012)],5)+[(r,-.013),(.05,.004),(0,.019)],CYM,(0,0,0),e,64);return e
CY1=cymb((-.50,1.02,1.16),.235,(.22,.12,0));CY2=cymb((.50,.98,1.20),.215,(.24,-.14,0));HH=cymb((.50,1.34,.86),.17,(0,0,0));lathe('hh2',[(0,-.004),(.168,-.010)],CYM,(.50,1.34,.84),K0,56)
lathe('thr',spl([(0,.50),(.15,.50),(.17,.47),(.16,.43),(0,.43)],5),DK,(0,1.80,0),K0,40);tube('thl',[(0,1.80,0),(0,1.80,.45)],.02,STEEL,K0)
HAR=furmat('har','#2a1208','#8a4a20',.45)
def sam_head(par,at):
    p=empty('hp',at,par);ball('sc',(.080,.096,.110),(0,0,0),skin,p);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.048,skin,p);ball('mop',(.092,.108,.096),(0,.004,.026),mat('mopb','#2a1208',1),p,32)
    fur('mop',[((0,.004,.030),(.094,.110,.096))],11000,.085,lambda q:(q[0]*.7,q[1]*.7,-.8),HAR,p,1,.55,.020,.85,420,.0011,.35,lambda P:(P[:,2]>-.045)&~((P[:,1]>.030)&(P[:,2]<.056)&(abs(P[:,0])<.070)))
    ball('nose',(.014,.022,.019),(0,.100,-.020),skin,p,20);gm=mat('sung','#0b0b12',.06,coat=1);fm=mat('sunf','#ff2f7e',.25,coat=.8)
    for q in(-1,1):
        ball('sg',(.033,.006,.030),(q*.037,.104,.010),gm,p,28);tube('sf',[(q*.037+.034*math.cos(a),.106,.010+.031*math.sin(a)) for a in np.linspace(0,2*pi,20)[:-1]],.0045,fm,p,cyc=True);tube('sa',[(q*.071,.100,.014),(q*.090,.05,.014),(q*.088,.0,.006)],.0038,fm,p)
    tube('sb',[(-.008,.110,.016),(0,.113,.019),(.008,.110,.016)],.0042,fm,p);return p
SAM=Man(K0,YEL,sam_head,.050);SAM.at(0,1.76,.52,pi)
HOOD=grid('hood',lambda u,v:((.100+.045*math.sin(pi*v))*math.cos(2*pi*u),-.030-.055*(1-math.sin(2*pi*u))*.5+(.085+.045*math.sin(pi*v))*math.sin(2*pi*u),.50+.055*v+.030*(1-math.sin(2*pi*u))*.5-.05*(1+math.sin(2*pi*u))*.5),48,12,YEL,SAM.T);kuv(HOOD,9,1.5)
JN=mat('jns','#2b3f8a',.9,sheen=.3,bump=.3,scale=300)
LEG=[];
for s in(-1,1):LEG+=[tube('leg',[(s*.10,1.78,.52),(s*.17,1.60,.56),(s*.22,1.42,.50),(s*.20,1.40,.22),(s*.19,1.40,.05)],.072,JN,K0,rad=[1.1,1.05,.95,.8,.7],res=10)]
STK=[stick(K0,(0,0,0),(0,0,.36),.0075) for _ in(0,1)]
SPH=empty('sph',(.20,1.385,.645),K0);SPH.scale=(1.25,)*3;_i,SCK=phone(['n5','w8','w9'],SPH);SPH.rotation_euler=(.06,0,pi)
SS1=stick(K0,(.325,1.50,.655),(.285,1.20,.655),.0075)
# ------------------------------------------------------------------ R his room
CR=setcol('R');R0=empty('r0',(60,0,0));box('rw',(6,.05,4),(0,-.75,1.3),mat('rwl','#4b2fb8',.9),R0,0);box('rf',(6,6,.05),(0,1.5,-.025),wood_('rfl','#a5642e',1.2,.5,.1),R0,0);frameq('loud.png',.62,.868,(-.42,-.715,1.02),.0,R0);frameq('skin.png',.50,.50,(.36,-.715,1.24),0,R0)
FAI=[ball('fb',.017,(x,-.70,2.16+.07*math.cos(x*5)),emi('fl%d'%(k%3),('#ffd45e','#ff6fa8','#6ff0ff')[k%3],7),R0,12) for k,x in enumerate(np.linspace(-1.3,1.3,19))];lathe('rug',[(0,.004),(1.25,.004),(1.27,0)],mat('rug','#ff5a98',.95,sheen=.4,bump=.5,scale=150),(0,1.3,0),R0,64)
for p_ in R0.children:
    if p_.name.startswith('pq'):p_.rotation_euler=(0,0,pi)
# ------------------------------------------------------------------ G the town hall: stage z=0, hall floor z=-.75
CG=setcol('G');G0=empty('g0',(60,0,0));FZ=-.75;box('stg',(9,4.4,.75),(0,2.35,-.375),wood_('stgw','#7a4018',1.0,.4,.3),G0,.01);box('hfl',(14,12,.05),(0,-5.5,FZ-.025),wood_('hfw','#8a5026',1.0,.35,.4),G0,0)
grid('cur',lambda u,v:((u-.5)*9,4.0+.10*math.sin(u*150)+.04*math.sin(u*63+1),3.8*v),420,2,mat('curt','#5a1a8a',.9,sheen=.6),G0)
BAN=grid('ban',lambda u,v:((u-.5)*1.50,3.72+.03*math.sin(u*7),2.16+.46*v-.05*math.sin(pi*u)),30,3,img('banm','ban.png',.8),G0)
LMP=[]
for k in range(8):
    x=-2.1+.6*k;e=empty('pc',(x,2.6,2.95),G0);e.rotation_euler=(.55,0,0);lathe('pcb',[(.0,.22),(.07,.20),(.085,.0),(.080,.0)],DK,(0,0,0),e,24);c_=('#ff2fa0','#28e0ff','#ffb02a')[k%3];LMP.append(lathe('pcl',[(0,.012),(.078,.012)],emi('pl%d'%k,c_,14),(0,0,0),e,24));LMP[-1].rotation_euler=(pi,0,0)
box('hwb',(12,.1,5),(0,-9.5,1.6),mat('hwb','#4a1f6a',.9),G0,0)
for x in(-.55,.55):box('hdr',(.95,.06,2.3),(x,-9.43,FZ+1.15),mat('hdr','#7a3a1a',.6),G0,.02);box('hdw',(.34,.03,.5),(x,-9.39,FZ+1.55),emi('hdwe','#ffcf7a',2.2),G0,0)
box('ext',(.62,.05,.20),(0,-9.38,FZ+2.62),emi('exte','#3aff8a',3),G0,0)
for j,(y,zz) in enumerate(((-4.6,2.15),(-7.0,2.3))):
    for k in range(21):x=-3+.3*k;ball('sb',.032,(x,y,zz-.30*math.sin(pi*((x+3)%1.5)/1.5)),emi('sbe%d'%(k%3),('#ffd070','#ff9ad0','#9ae8ff')[k%3],8),G0,12)
FR2=[chair(G0,(x,-2.72,FZ),0,c) for x,c in((-.95,'#2f6fd8'),(-.32,'#2f6fd8'),(.32,'#2f6fd8'),(.95,'#2f6fd8'))]
ROW=[];FRC=[chair(G0,(x,-1.75,FZ),0) for x in(-1.24,-.62,0,.62,1.24)]
MUMP=quad('mump',.345,.250,img('mumm','mum.png',.8),FRC[2]);MUMP.location=(0,-.176,.602);MUMP.rotation_euler=(.14,0,pi)
bt=ball
def guest(x,y,c,hc,hair,k=1.0,arm=0,face=1):   # somebody in the dark; arm = holds a phone up
    e=empty('gs',(x,y,FZ+.47),G0);e.scale=(k,)*3;cm=mat('gc'+c,c,.9,sheen=.3);hm=mat('gh'+hc,hc,.9,bump=.8,scale=60);sk=mat('gsk','#8a5a44',.7)
    loftb('gt',[(-.05,.17,.13,0),(.10,.19,.135,0),(.34,.21,.125,0),(.44,.17,.10,0),(.51,.08,.07,0),(.54,.05,.05,0)],cm,e,.84);ball('gh',(.078,.092,.108),(0,0,.66),sk,e,28)
    if hair=='bun':ball('g1',(.088,.100,.104),(0,-.014,.680),hm,e,28);ball('g2',.042,(0,-.06,.80),hm,e,20)
    elif hair=='long':ball('g1',(.096,.100,.112),(0,-.016,.672),hm,e,28);ball('g2',(.098,.060,.17),(0,-.045,.56),hm,e,24)
    elif hair=='hat':ball('g1',(.092,.106,.090),(0,0,.700),hm,e,28);ball('g2',.032,(0,0,.800),hm,e,18)
    elif hair=='curl':
        for q in range(26):a=q*2.4;z=q/25;ball('g3',.032,(.088*math.cos(a)*math.sqrt(1-(z*.95)**2),-.01+.095*math.sin(a)*math.sqrt(1-(z*.95)**2)-.01,.675+.105*z),hm,e,12)
    else:ball('g1',(.084,.097,.104),(0,-.010,.676),hm,e,28)
    a=None
    if arm:
        a=empty('ga',(arm*.10,.17,1.0),e);tube('gar',[(arm*.19,0,.40),(arm*.24,.10,.46),(arm*.17,.15,.64),(arm*.10,.17,.86)],.040,cm,e,rad=[1.1,1,.8,.6],res=8);ball('ghd',(.026,.020,.030),(0,.014,-.085),sk,a,16);a.scale=(1.6,)*3;box('gpb',(.088,.008,.178),(0,0,0),DK,a,.003);q=quad('gps',.081,.170,screenm('n5.png',1.5),a);q.location=(0,-.0046,-.085);a.rotation_euler=(-.10,0,-arm*.10)
    return e,a
GS=[guest(-1.24,-1.72,'#2a6a5a','#3a1c10','long'),guest(-.62,-1.72,'#a8324a','#d8b070','bun'),guest(.62,-1.72,'#3a4a9a','#1a1210','short',1.04),guest(1.24,-1.72,'#c88a2a','#7a2a10','curl')]
BK_=[guest(-.50,-2.75,'#3a4a9a','#c89a50','long',1,1),guest(.02,-2.70,'#c8382a','#20120c','curl',1,-1),guest(.54,-2.75,'#2a7a6a','#ff8a3a','hat',1,1),guest(1.12,-2.70,'#8a3a9a','#5a2a14','bun',1,-1),guest(-.27,-3.50,'#d8a02a','#1a1210','short',1.03,1),guest(.27,-3.55,'#4a2f9a','#e0c080','bun',.98,1),guest(-1.05,-2.70,'#1f5a8a','#8a3a14','long',1,-1)]
# my oven gloves, first row
GV=empty('gv',(60,0,0));OG1,OG2=og(GV,1.25),og(GV,1.25);AR=[Arm(GV,SKY,.050,h) for h in(OG1,OG2)]
MPH=empty('mph',(60,-1.2,.3));MPH.scale=(1.35,)*3;_i,SCM=phone([q for q in KEYS if q[0]=='n'],MPH);_i.location=(0,0,0)
