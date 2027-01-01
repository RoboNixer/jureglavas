# ================================================================== F: the sink at night (x=80). Camera looks down into it
CF=setcol('F');F_=empty('F_',(80,0,0));CER=mat('cer','#fbf7ee',.12,coat=.9)
def basin(u,v):   # a deep white belfast sink
    a=2*pi*u;n=.30;c,s=math.cos(a),math.sin(a);cx=math.copysign(abs(c)**n,c);sy_=math.copysign(abs(s)**n,s)
    T=[(.40,.30,.02),(.345,.245,.02),(.335,.235,.010),(.325,.225,-.10),(.30,.20,-.18),(0,0,-.185)];i=min(4,int(v*5));f=v*5-i;f=f;A_,B_2=T[i],T[i+1];w=A_[0]*(1-f)+B_2[0]*f;d=A_[1]*(1-f)+B_2[1]*f;z=A_[2]*(1-f)+B_2[2]*f;return(cx*w,sy_*d,z)
grid('bs',basin,120,60,CER,F_);TILG=mat('tilg','#0e6a72',.15,coat=.9);TILH=mat('tilh','#0c5a66',.15,coat=.9);rt=random.Random(3)
for i in range(-7,8):
    for j in range(0,7):o=box('tl',(.098,.012,.098),(i*.102,.36,.08+j*.102),TILG if rt.random()<.6 else TILH,F_,.003);o.rotation_euler=(rt.uniform(-.02,.02),0,rt.uniform(-.02,.02))
box('wt',(2.2,.9,.03),(0,0,-.03),wood_('wtop','#b9783f',1.4,.45,.3),F_,.003).location=(0,.0,-.20)
for a,b in(((-.75,0),(.7,.9)),((.75,0),(.7,.9)),((0,.46),(1.5,.2)),((0,-.52),(1.5,.40))):box('wtt',(b[0],b[1],.03),(a[0],a[1],.0),wood_('wtop','#b9783f',1.4,.45,.3),F_,.003)
tube('tap',[(0,.30,.0),(0,.30,.20),(0,.27,.27),(0,.18,.29),(0,.10,.26),(0,.095,.21)],.014,brass,F_);lathe('tb',spl([(0,.04),(.028,.03),(.032,0)]),brass,(0,.30,.015),F_,40)
# foam: soft heap + bubbles
FOM=mat('foam','#ffffff',.6,bump=.35,scale=260);BUBM=glassm('bubm','#ffffff',1.6,.01)
grid('fo',lambda u,v:((u-.5)*.66,(v-.5)*.46,-.085+.030*nz.noise(V((u*7,v*6,1)))+.012*nz.noise(V((u*19,v*17,4)))),140,110,FOM,F_)
rb=random.Random(5)
for i in range(110):
    x,y=rb.uniform(-.31,.31),rb.uniform(-.21,.21);r=rb.choice((.004,.006,.009,.013));z=-.085+.030*nz.noise(V(((x/.66+.5)*7,(y/.46+.5)*6,1)))+.012*nz.noise(V(((x/.66+.5)*19,(y/.46+.5)*17,4)));ball('bu',r,(x,y,z+r*.55),BUBM,F_,16)
CUF=empty('cuf',(0,-.02,.10),F_);MUF=Cup('mug',CUF,(0,0,0),.10)   # washed mug, its mouth towards us
GLO=mat('glove','#ff5f9a',.34,coat=.25,bump=.05,scale=200);LG=empty('lg',(0,0,0),CUF)
fng=[]
R_g=.0465+.0095
for i,z in enumerate((.082,.061,.040,.020)):
    a0,a1=math.radians(205),math.radians(75+[6,0,4,16][i]);P_=[(R_g*math.cos(a0+(a1-a0)*u),R_g*math.sin(a0+(a1-a0)*u),z+.004*math.sin(u*3)) for u in(0,.25,.5,.75,1)]
    fng+=[(P_[j],P_[j+1],.0110-.0006*j,.0104-.0006*j) for j in range(4)];fng.append(((-.088,-.018+.0,.050+(z-.05)*.75),P_[0],.016,.0118))
P_=[(-.085,-.035,.040),(-.060,-.046,.058),(-.030,-.0565,.070),(-.004,-.0575,.076)];fng+=[(P_[j],P_[j+1],.0150-.0015*j,.0138-.0015*j) for j in range(3)]
fng+=[((-.082,-.012,.066),(-.088,-.022,.034),.021,.022),((-.090,-.022,.05),(-.125,-.065,.030),.026,.027)]
sdfmesh('lgl',fng,.0028,GLO,LG)
def cuff_(p,a,b,r0,r1,m):   # a rubber glove's long cuff with a rolled rim, then a shirt sleeve
    a,b=V(a),V(b);d=(b-a);q=d.to_track_quat('Z','Y');e=empty('cu',a,p);e.rotation_euler=q.to_euler();L_=d.length;grid('c',lambda u,v:((r0+(r1-r0)*v)*(1+.02*math.sin(u*44)*v)*math.cos(2*pi*u),(r0+(r1-r0)*v)*(1+.02*math.sin(u*44)*v)*math.sin(2*pi*u),L_*v),60,16,m,e);tube('cr',[(r1*1.01*math.cos(x),r1*1.01*math.sin(x),L_) for x in np.linspace(0,2*pi,25)[:-1]],.0035,m,e,cyc=True);grid('sl',lambda u,v:((r1*.90+.006*math.sin(v*9))*math.cos(2*pi*u),(r1*.90+.006*math.sin(v*9))*math.sin(2*pi*u),L_*.9+.30*v),40,20,mat('shirt','#2f6fe0',.9,sheen=.4,bump=.3,scale=220),e);return e
cuff_(LG,(-.120,-.058,.032),(-.205,-.170,.010),.030,.047,GLO)
# the other hand with the sponge, origin = the sponge
SPO=empty('spo',(0,0,0),F_);SPG=mat('spg','#ffe030',.95,bump=.5,scale=420,sss=.25);SPR=empty('spr',(0,0,0),SPO);box('sp',(.112,.078,.024),(-.016,0,.012),SPG,SPR,.006);box('sp2',(.112,.078,.007),(-.016,0,-.002),mat('scour','#2f9a4a',1,bump=1.2,scale=300),SPR,.002)
RGN=[]
for i,y in enumerate((-.024,-.008,.008,.023)):P_=[(.070,y*1.05,.040),(.046,y,.041),(.022,y,.037),(.002-.004*(i in(1,2)),y*.95,.029)];RGN+=[(P_[j],P_[j+1],.0115-.0006*j,.0110-.0006*j) for j in range(3)]
RGN+=[((.072,-.020,.034),(.076,.020,.034),.018,.017),((.076,0,.030),(.118,-.008,.032),.023,.024)];P_=[(.080,-.026,.026),(.056,-.046,.014),(.032,-.046,.008)];RGN+=[(P_[j],P_[j+1],.0135-.001*j,.0125-.001*j) for j in range(2)]
sdfmesh('rgl',RGN,.0028,GLO,SPR);cuff_(SPR,(.112,-.008,.032),(.235,-.050,.050),.030,.047,GLO)
# soap on the bottom of the mug, it slides off
SOA=[]
for i in range(70):a,r=rb.uniform(0,6.28),.034*math.sqrt(rb.random());q=rb.uniform(.003,.0085);SOA.append((ball('so',q,(0,0,0),FOM if i%3 else BUBM,CUF,14),r*math.cos(a),r*math.sin(a),q))
def soap(k):   # 1 = covered in foam, 0 = clean
    for i,(o,x,y,q) in enumerate(SOA):
        w=min(1,max(0,(k*1.35-.35*(i/70))));o.hide_render=w<.02;d=(1-w);o.location=(x+.010*d*math.sin(i),y-.055*d**1.5,.008+q*.35+.05*d**2*(y<0));o.scale=(w**.5+.01,)*3
# ================================================================== E: the cloth from straight above (x=120)
CE=setcol('E');E=empty('E_',(120,0,0));clothtop(E,-1.2,1.2,-1.6,1.6)
MUE=Cup('mug',E,(0,0,0),.35,tag=True);BLE=Cup('mug',E,(0,0,0),2.8,out=BLU,word='w_yes.png',drink='cof')
ROW=[];y=.0
for k,dy in(('mug',0),('tea',.137),('esp',.127),('egg',.088),('thm',.056)):
    y-=dy;c_=Cup(k,E,(.35,y,0),.0 if k!='egg' else 0);c_.sau=saucer(E,(.35,y,0),{'tea':.066,'esp':.050}[k]) if k in('tea','esp') else None;ROW.append((c_,y))
    if c_.sau:c_.e.location.z=.007
SPN=empty('spn',(-.105,.0,0),E);SIL=mat('silv','#e8e8ec',.12,metal=1);ball('sb',1,(0,-.055,.006),SIL,SPN,32,lambda d:(d[0]*.014,d[1]*.021,d[2]*.004 if d[2]<0 else d[2]*.0008));tube('sh',[(0,-.036,.006),(0,.0,.009),(0,.075,.005)],.0024,SIL,SPN,rad=[1,.8,1.5])
TPT=empty('tpt',(0,0,0),E);tube('spout',[(.0,.0,.0),(.0,.018,-.006),(.0,.042,-.032),(0,.08,-.044)],.0088,mat('tpm','#fff6e2',.15,coat=.9),TPT,rad=[.9,1.0,1.5,2.1]);ball('tpb',(.088,.088,.066),(0,.142,-.03),mat('tpm','#fff6e2',.15,coat=.9),TPT,48);lathe('tpl',spl([(0,.012),(.030,.010),(.045,0)]),mat('tpm','#fff6e2',.15,coat=.9),(0,.142,.032),TPT,40);ball('tpk',.012,(0,.142,.050),RED,TPT,24)
STRm=wmat_('strm','#d98a3a');STR_=tube('str',[(0,0,0),(0,0,-.05),(0,0,-.1)],.0042,STRm,E,rad=[1.1,.9,.8])
# ================================================================== P: the phone on the cloth (x=100), next to a thimble
CP=setcol('P');Pp=empty('P_',(100,0,0));clothtop(Pp,-.6,.6,-.6,.6);PH,SCR=phone(KEYS,Pp);THP=Cup('thm',Pp,(-.052,.0,0),0);THP.mktag(-2.2,.0125,.020)
