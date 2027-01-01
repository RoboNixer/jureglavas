#LIGHT
def I(p):return os.path.abspath(p)
from scipy.interpolate import CubicSpline
#WOOD
#KNIT
#SLEEVE
#KUV
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
pi=math.pi
CA=setcol('A');A=empty('A')
# ================================================================== A: the bedroom (metres; wall y=0, floor z=0, we look to +y)
wp=img('wpm','wallp.png',.9);crm=mat('crm','#fff4df',.45,coat=.25);oak=wood_('oak','#b9733a',1.1,.42,.25,0,.6);brs=mat('brs2','#d9a441',.22,metal=1)
WX,WZ0,WZ1,WW=.46,.78,2.04,.66   # window: centre, bottom, top, half width
for x0,x1,z0,z1 in((-3.2,WX-WW,.0,3.9),(WX+WW,3.2,0,3.9),(WX-WW,WX+WW,0,WZ0),(WX-WW,WX+WW,WZ1,3.9)):grid('wl',lambda u,v:(x0+(x1-x0)*u,0,z0+(z1-z0)*v),1,1,wp,A,lambda u,v:((x0+(x1-x0)*u)/.52,(z0+(z1-z0)*v)/.52),False)
box('sk',(6.4,.03,.14),(0,-.012,.07),crm,A,.006)
for s_,l_ in(((WW*2+.20,.05,.09),(WX,-.01,WZ1+.045)),((.09,.05,WZ1-WZ0),(WX-WW-.045,-.01,(WZ0+WZ1)/2)),((.09,.05,WZ1-WZ0),(WX+WW+.045,-.01,(WZ0+WZ1)/2)),((WW*2+.28,.17,.045),(WX,-.06,WZ0-.02)),((.035,.05,WZ1-WZ0),(WX,.03,(WZ0+WZ1)/2)),((WW*2,.05,.035),(WX,.03,WZ0+.80))):box('wf',s_,l_,crm,A,.006)
WIN={}
for k in('night','jan','mar','jun','oct','c0','c1','c2','c3','dawn','sun'):
    WIN[k]=grid('wv',lambda u,v:(WX-.78+1.56*u,.10,WZ0-.12+1.50*v),1,1,screenm('w_%s.png'%k,1.0),A,None,False)
def window(k,g=1.0):
    for q,o in WIN.items():o.hide_render=q!=k
    B_(WIN[k].data.materials[0],'Emission Strength').default_value=g
box('wj',(.06,.062,.06),(WX,.029,WZ0+.80),crm,A,.006)
# curtains: coral, they can billow
cum=mat('cum','#f0674a',.85,sheen=.4,bump=.12,scale=160);CUR_=[]
def curf(s,sway):
    x0=WX+s*(WW+.10)
    def f(u,v):
        w=(u-.5)*(.40+.05*v);z=.10+2.14*(1-v);return(x0+w+s*.02-s*sway*.16*v**1.6*(1-.3*u),-.085-.030*math.sin(u*2*pi*5.5+v*1.2)-.010*math.sin(u*31+v*5)-abs(sway)*.22*math.sin(pi*min(1,v*1.0))**1.5,z)
    return f
for s in(-1,1):CUR_.append((s,grid('cu',curf(s,0),96,24,cum,A)))
def curtains(sway=0):
    for s,o in CUR_:f=curf(s,sway if s<0 else -sway*.0+abs(sway)*.5);o.data.vertices.foreach_set('co',np.array([f(i/96,j/24) for j in range(25) for i in range(97)],'f4').reshape(-1));o.data.update()
tube('rod',[(WX-1.05,-.085,2.26),(WX+1.05,-.085,2.26)],.014,brs,A)
for x in(-1.07,1.07):ball('rk',(.03,.03,.03),(WX+x,-.085,2.26),brs,A,20)
flm=wood_('flm','#a8622e',1.0,.35,.35,0,.62);mesh('flo',[(-3.2,-5,0),(3.2,-5,0),(3.2,0,0),(-3.2,0,0)],[(0,1,2,3)],flm,A,False)
for k in range(28):box('gap',(.004,5,.0012),(-3.1+k*.23,-2.5,.0004),mat('gpm','#3a1c0c',.9),A,0)
RUG=quad('rug',2.1,2.1,img('rugm','rug.png',.95,sheen=.5),A,True);RUG.location=(-.10,-1.15,.004)
RUG.data.materials[0].blend_method='HASHED' if hasattr(RUG.data.materials[0],'blend_method') else None
mesh_r=[(1.02*math.cos(a),1.02*math.sin(a),0) for a in np.linspace(0,2*pi,73)[:-1]];bpy.data.objects.remove(RUG)
RUG=mesh('rugd',mesh_r+[(0,0,0)],[(i,(i+1)%72,72) for i in range(72)],img('rugm2','rug.png',.95,sheen=.5),A,False);_u=RUG.data.uv_layers.new()
for q in RUG.data.loops:v_=RUG.data.vertices[q.vertex_index].co;_u.data[q.index].uv=(.5+v_.x/2.1,.5+v_.y/2.1)
RUG.location=(-.08,-1.10,.005)
# picture
PIC=empty('pic',(-.80,-.01,1.62),A);q=quad('pq',.36,.48,img('pqm','print.png',.5),PIC);q.location=(0,-.012,-.24)
for s_,l_ in(((.42,.03,.03),(0,-.012,.255)),((.42,.03,.03),(0,-.012,-.255)),((.03,.03,.48),(-.195,-.012,0)),((.03,.03,.48),(.195,-.012,0))):box('pb',s_,l_,oak,PIC,.004)
# bedside table, lamp, phone on a stand
NT=empty('nt',(1.52,-.36,0),A);tl=mat('ntm','#2f9c8c',.45,coat=.35);box('n1',(.46,.40,.03),(0,0,.60),tl,NT,.008);box('n2',(.42,.36,.50),(0,0,.33),tl,NT,.006);box('n3',(.36,.02,.17),(0,-.185,.46),mat('ntd','#45b3a2',.45,coat=.3),NT,.008);ball('n4',.016,(0,-.205,.46),brs,NT,18)
for x in(-.17,.17):box('n5',(.03,.03,.10),(x,-.14,.05),oak,NT,.004)
LP=empty('lp',(.08,.05,.615),NT);lathe('l1',spl([(0,0),(.07,0),(.07,.015),(.02,.04),(.05,.11),(.045,.16),(.015,.20),(0,.21)]),mat('lbm','#e8452f',.2,coat=.8),(0,0,0),LP,44);SHM=mat('shm','#fff0cf',.8,sss=.2,emit=.0);lathe('l2',[(.15,.20),(.095,.40)],SHM,(0,0,0),LP,52)
PSN=empty('psn',(-.115,-.07,.615),NT);box('p1',(.075,.08,.010),(0,.012,.005),mat('stnd','#f4f4f4',.3,coat=.5),PSN,.004)
MP,MPR=phone(['a0','a1'],PSN);MP.location=(0,.010,.092);MP.rotation_euler=(pi/2-.24,0,0)
for q in('a0','a1'):B_(MPR[q].data.materials[0],'Emission Strength').default_value=1.5
# the far wall (only when we look back into the room): door with light under it
FAR=empty('far',(0,-4.3,0),A);grid('fw',lambda u,v:(3.2-6.4*u,0,3*v),1,1,wp,FAR,lambda u,v:(u*12.3,v*5.77),False);box('dr',(.86,.05,2.02),(-.25,.02,1.01),mat('drm','#2f9c8c',.5,coat=.2),FAR,.01);[box('dp',(.30,.02,.70),(-.25+x,.05,z),mat('drm2','#45b3a2',.5,coat=.2),FAR,.02) for x in(-.19,.19) for z in(.55,1.45)];ball('dk',.03,(.10,.08,1.0),brs,FAR,20)
DVM=img('dvm','duvet.png',.92,sheen=.3);BED=empty('bed',(0,0,0),A)
def bedf(br):
    def f(u,v):
        x=-1.15+2.3*u;y=-3.75+1.55*v;h=0
        for cx,cy,a,w in((-.52,-2.52,.250,.075),(-.33,-2.50,.235,.075),(.34,-2.56,.215,.070),(.52,-2.54,.225,.070)):h=max(h,a*(1+.03*br)*math.exp(-(abs(x-cx)/w)**3*.5)*(1/(1+math.exp(-(cy+.17-y)/.022)))*(.45+.55*math.exp(-max(0,cy-y)/.30)))
        e=max(0,y+2.34);return(x,y-.03*e,.50+h+.007*math.sin(x*21+y*7)+.006*math.sin(y*19-x*9)-9*e*e)
    return f
BDO=grid('bd',bedf(0),150,90,DVM,BED,lambda u,v:(u*3.2,v*2.1))
# ================================================================== THE BIKE. Local: front to -y (towards us), rider side +y, floor z=0
red=mat('red','#e0202a',.22,coat=.9);redd=mat('redd','#b31420',.3,coat=.6);gry=mat('gry','#2a2d33',.45,coat=.2);chr2=mat('chr2','#d8dade',.18,metal=1);whi=mat('whi','#f8f4ea',.35,coat=.4)
BK=empty('bk',(-.08,-1.10,0),A);BF=empty('bf',(0,0,0),BK)   # BF = the machine
for y,w in((-.50,.27),(.48,.24)):
    tube('st',[(-w,y,.045),(w,y,.045)],.032,gry,BF)
    for s in(-1,1):ball('se',(.036,.040,.040),(s*w,y,.045),red,BF,20)
tube('kl',[(0,-.50,.07),(0,-.30,.16),(0,.05,.20),(0,.48,.07)],.032,red,BF)
def disc(n,r,x0,x1,m,par,y,z,N=72):   # a wheel whose axis is x
    o=lathe(n,spl([(0,x0),(r*.90,x0),(r,x0+(x1-x0)*.25),(r,x0+(x1-x0)*.75),(r*.90,x1),(0,x1)],4),m,(0,0,0),par,N);e=empty('dx',(0,y,z),par);o.parent=e;e.rotation_euler=(0,pi/2,0);return e
FW=empty('fw',(0,-.26,.36),BF);disc('fd',.235,-.030,.030,chr2,FW,0,0);
for k in range(6):
    a=k*pi/3
    for s in(-1,1):e=disc('fh',.040,-.003,.003,red,FW,.145*math.cos(a),.145*math.sin(a),28);e.location.x=s*.032
for s in(-1,1):e=disc('fc',.060,-.006,.006,redd,FW,0,0,36);e.location.x=s*.034
for s in(-1,1):tube('fk',[(s*.045,-.26,.36),(s*.050,-.16,.60),(0,-.10,.74)],.018,red,BF)
tube('ma',[(0,.02,.26),(0,-.08,.62),(0,-.19,.98),(0,-.25,1.20),(0,-.262,1.285)],.032,red,BF,rad=[1,1,1,.95,.75]);tube('sp',[(0,.05,.24),(0,.17,.52),(0,.20,.60)],.034,red,BF);tube('sp2',[(0,.19,.56),(0,.27,.86)],.022,chr2,BF);tube('bm',[(0,-.07,.60),(0,.10,.36)],.028,red,BF)
SAD=cush('sad',.21,.27,.085,(0,.285,.905),(.06,0,0),m=mat('sdm','#1c1d21',.5,coat=.3),p=BF,puff=.006)
HBZ=1.215
tube('hb',[(-.10,-.02,HBZ+.05),(-.235,-.06,HBZ+.03),(-.265,-.20,HBZ),(-.16,-.27,HBZ),(0,-.28,HBZ),(.16,-.27,HBZ),(.265,-.20,HBZ),(.235,-.06,HBZ+.03),(.10,-.02,HBZ+.05)][1:-1],.0155,gry,BF);
HG=empty('hgr',(0,0,0),BF)
for s in(-1,1):ball('hg',(.020,.050,.022),(s*.238,-.075,HBZ+.028),red,HG,20)
# display (rider sees it from +y; from the front its pale back is his face)
DSP=empty('dsp',(0,-.275,1.43),BF);DSP.rotation_euler=(.16,0,0);rb=box('db',(.255,.036,.180),(0,0,0),whi,DSP,.016);box('db2',(.235,.006,.160),(0,.019,0),mat('dbk','#0b0e13',.25,coat=.8),DSP,.010);tube('dn',[(0,.02,-.16),(0,.0,-.06)],.022,gry,DSP)
SCR={}
for k in('s_new','s_well','s_r0','s_r1','s_r2','s_r3','s_m0','s_m1','s_m2','s_m3'):o=quad(k,.215,.148,screenm(k+'.png',1.3),DSP);o.location=(0,.0235,-.074);o.rotation_euler=(0,0,pi);SCR[k]=o
def screen(k,g=1.3):
    for q,o in SCR.items():o.hide_render=q!=k
    if k:B_(SCR[k].data.materials[0],'Emission Strength').default_value=g
CKZ=.335;CR=.150;CKA=empty('ck',(0,.06,CKZ),BF);PDL=[]
disc('cg',.085,-.045,.045,redd,CKA,0,0,40)
for s in(-1,1):
    a_=empty('ca',(s*.062,0,0),CKA);a_.rotation_euler=(0 if s>0 else pi,0,0);box('cb',(.014,.024,CR+.02),(0,0,-CR/2),chr2,a_,.004);p_=empty('pd',(0,0,0),BF);box('pb',(.085,.095,.022),(0,0,0),gry,p_,.005);PDL.append((s,p_))
def crank(ph):   # ph radians; returns the pedal positions (bike space)
    CKA.rotation_euler=(-ph,0,0);FW.rotation_euler=(-ph*2.6,0,0);out=[]
    for s,p_ in PDL:a=ph+(0 if s>0 else pi);q=V((s*.112,.06-CR*math.sin(a),CKZ-CR*math.cos(a)));p_.location=q;out.append(q)
    return out
# bow and tag for New Year's Day
BOW=empty('bow',(0,-.335,1.17),BF);bm=mat('bwm','#ffd23a',.25,coat=.7)
for s in(-1,1):
    grid('bl',lambda u,v:(s*(.015+.125*math.sin(pi*u)**.8*(1-.1*math.cos(v*2*pi))),-.02-.030*math.sin(2*pi*u),.0+(v-.5)*(.045+.060*math.sin(pi*u))+.03*math.sin(pi*u)),28,8,bm,BOW);grid('bt',lambda u,v:(s*(.01+.09*v)+(u-.5)*.045,-.015-.012*math.sin(v*6),-.20*v),6,16,bm,BOW)
ball('bk',(.026,.022,.028),(0,-.028,.005),bm,BOW,24)
TG=empty('tg',(.075,-.045,-.05),BOW);q=quad('tq',.155,.081,img('tgm','tag.png',.8),TG);q.location=(0,-.004,-.095);q.rotation_euler=(0,.10,0);tube('ts',[(-.06,0,.05),(-.02,-.004,.01),(0,-.004,-.016)],.0015,crm,TG)
# ================================================================== CLOTHES
def garment(par,S_,m,gap,hemgap,sleeve=None,seed=1,fold=1.0,tile=.22,kn=False,sm_=None,sr=.062,cuffm=None,armz=-.055):
    """S_ = (z, rx, ry, cy, folds) from the collar down; open at the front; two loose sleeves that swing from the shoulder"""
    e=empty('gar',(0,0,0),par);T=smoothT([tuple(q) for q in S_],6);K=len(T)-1;L_=abs(S_[0][0]-S_[-1][0]);rr=np.random.default_rng(seed);p1,p2,p3=rr.uniform(0,6,3);R_=S_[len(S_)//2][1]
    def f(u,v):
        z,rx,ry,cy,fo=T[min(K,int(round(v*K)))];g=gap+(hemgap-gap)*v;a=-pi/2+g/2+u*(2*pi-g);k=1+fold*fo*(.55*math.sin(7*a+p1+1.5*v)+.35*math.sin(12*a+p2-2*v)+.25*math.sin(19*a+p3));return(rx*k*math.cos(a),cy+ry*k*math.sin(a),z+.006*math.sin(a*5+p2)*v)
    o=grid('ga',f,130,K,m,e,lambda u,v:(u*2*pi*R_/tile,-v*L_/tile));s_=o.modifiers.new('s','SOLIDIFY');s_.thickness=.010;s_.offset=-1
    if kn:kuv(o,round(2*pi*R_/.085),L_/.06)
    SL=[]
    if sleeve:
        zs,rx,ry,cy=sleeve[:4];ln=sleeve[4]
        for s in(-1,1):
            h=empty('sl',(s*rx,cy,zs),e);r2=rr.uniform(0,6,4)
            def g(u,v):
                a=2*pi*u;w=sr*(1.18-.30*v+.05*math.sin(v*26+r2[0])*(1-.4*v)+.03*math.sin(v*47+a*2+r2[1]));x=s*(.030+.055*math.sin(v*1.5)-.012*v)+.004*math.sin(v*9);y=-.050*v*v+.012*math.sin(v*4+r2[2]);c=max(.0,1-max(0,(.06-v)/.06)**2)**.5 if v<.06 else 1
                return(x+w*c*math.cos(a)*(.96),y+w*c*.86*math.sin(a),armz*-.0+.020*(1-v)**4-ln*v)
            q=grid('sv',g,36,70,sm_ or m,h,lambda u,v:(u*2*pi*sr/tile,-v*ln/tile));kuv(q,round(2*pi*sr/.085),ln/.06) if kn else None
            lx=s*(.030+.055*math.sin(1.5)-.012)+.004*math.sin(9);ly=-.050+.012*math.sin(4+r2[2]);c_=lathe('cf',[(0,0),(sr*.80,0)],mat('dkc','#1a1216',.95),(lx,ly,-ln+.012),h,28)
            if cuffm:tube('cm',[(lx+sr*.90*math.cos(a),ly+sr*.79*math.sin(a),-ln+.006) for a in np.linspace(0,2*pi,24)[:-1]],.010,cuffm,h,cyc=True)
            SL.append(h)
    return e,SL,f
FC=-.235   # the clothes hang round this y
pk=knitm('pk',c='#f2699a');pk2=mat('pkb','#fff1dc',.35,coat=.5)
CAR,CSL,cf_=garment(BK,[(1.318,.070,.062,FC,0),(1.300,.100,.072,FC,.004),(1.272,.185,.085,FC,.008),(1.225,.243,.100,FC,.014),(1.13,.250,.118,FC,.028),(1.00,.243,.125,FC,.040),(.86,.250,.130,FC,.048),(.74,.246,.128,FC,.042),(.70,.240,.126,FC,.030)],pk,.50,.55,(1.232,.232,0,FC,.56),3,1.0,.2,True,sr=.060)
for z in(1.17,1.06,.95,.84,.74):ball('bn',(.014,.006,.014),(.072,FC-.118 if z>1.1 else FC-.130,z),pk2,CAR,18)
twd=img('twd','tweed.png',.92,sheen=.4);hn=mat('horn','#2a1712',.25,coat=.6)
COT,OSL,of_=garment(BK,[(1.335,.082,.070,FC,0),(1.312,.112,.082,FC,.003),(1.285,.195,.098,FC,.005),(1.240,.258,.114,FC,.008),(1.14,.268,.136,FC,.018),(1.00,.262,.148,FC,.030),(.82,.272,.158,FC,.045),(.62,.292,.172,FC,.060),(.46,.308,.182,FC,.066),(.40,.312,.184,FC,.066)],twd,.22,.34,(1.245,.248,0,FC,.64),8,1.0,.24,False,sr=.070)
def lapel(s):   # a flat notched collar on the front of the coat
    def f(u,v):
        z=1.325-.36*v;w=(.030+.105*math.sin(pi*min(1,.12+.88*v)**.8)**.9*(1 if v>.22 else .55+2.0*v))*max(0,1-v**6);xin=.020+.050*(1-v)**1.2;x=s*(xin+w*u);i=min(1,max(0,(1.335-z)/.36));y=FC-(.070+.082*sm(i*1.7))*max(.1,1-(x/.262)**2)**.5-.012-.010*math.sin(pi*u);return(x,y,z)
    o=grid('lp',f,14,26,twd,COT,lambda u,v:(u*.5+.3,v*1.5));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.006;return o
lapel(-1);lapel(1)
for z in(.90,.76):ball('bn',(.017,.007,.017),(.050,FC-.160-.02*(.9-z),z),hn,COT,20);ball('bn',(.017,.007,.017),(-.095,FC-.155-.02*(.9-z),z),hn,COT,20)
for s in(-1,1):o=box('pk',(.13,.012,.045),(s*.165,FC-.138,.70),twd,COT,.004,(0,s*-.12,s*.62))
dn=img('dnm','denim.png',.9,sheen=.3)
def drape(par,y0,y1,zt,zl,zr,hw,m,seed=1,tile=.15,a=.010):   # a folded thing that hangs over a bar or a saddle along y
    L1,L2=zt-zl,zt-zr;tot=L1+2*hw+L2;p=seed*1.7
    def f(u,v):
        d=u*tot;y=y0+(y1-y0)*v
        if d<L1:x,z,h=-hw,zl+d,1-d/L1
        elif d<L1+2*hw:k=(d-L1)/(2*hw);x,z,h=-hw*math.cos(pi*k),zt+hw*.55*math.sin(pi*k),0
        else:x,z,h=hw,zt-(d-L1-2*hw),(d-L1-2*hw)/L2
        o_=a*(math.sin(v*11+p+h*2)+.6*math.sin(v*23+p*2))*(.15+h);return(x+math.copysign(1,x)*(.012*h)+o_,y+.020*h*(v-.5),z)
    o=grid('drp',f,70,24,m,par,lambda u,v:(u*tot/tile,v*(y1-y0)/tile));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.022;return o
JNS=empty('jns',(0,0,0),BK);drape(JNS,.18,.39,.925,.40,.47,.118,dn,2)
TWL=empty('twl',(0,0,0),BK)
# hat
ft=mat('felt','#8a4f2a',.95,sheen=.7,bump=.25,scale=420);ftb=mat('feltb','#f0a030',.6,sheen=.3)
def hat(par):
    e=empty('hat',(0,0,0),par);def_=lambda r:r
    def f(u,v):
        a=2*pi*u;c,s=math.cos(a),math.sin(a)
        if v<.40:k=v/.40;r=.168-(.168-.094)*k;z=.020*(1-k)**2+.006*abs(c)**2*(1-k)*3;return(r*c*.93,r*s*1.10,z-.012*(1-k)*(s<0)*(-s))
        k=(v-.40)/.60
        if k<.62:q=k/.62;r=.094-.016*q;z=.118*q
        else:q=(k-.62)/.38;r=.078*(1-q**1.0)+.0005;z=.118+.016*math.sin(q*pi/2)
        pin=.020*math.exp(-((s+1)/.55)**2)*(z/.118 if k>0 else 0)*abs(c)**.5;z-=.030*math.exp(-(r*c/.022)**2)*(k>.62)*sm((k-.62)/.15)
        return((r-pin)*c*.93,r*s*1.10,z)
    o=grid('ht',f,90,60,ft,e);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.004;grid('hb',lambda u,v:((.0965-.003*v)*.93*math.cos(2*pi*u),(.0965-.003*v)*1.10*math.sin(2*pi*u),.003+.030*v),90,2,ftb,e);return e
HAT=hat(BK)
# sunglasses: round, white
def shades(par):
    e=empty('shd',(0,0,0),par);wf=mat('shf','#ffffff',.2,coat=.8);lm=mat('shl','#120d18',.05,coat=1)
    for s in(-1,1):
        tube('rim',[(s*.056+.044*math.cos(a),0,.041*math.sin(a)) for a in np.linspace(0,2*pi,30)[:-1]],.0075,wf,e,cyc=True);ball('ln',(.043,.005,.040),(s*.056,0,0),lm,e,36);tube('tm',[(s*.100,.0,.010),(s*.125,.012,.012),(s*.130,.055,.008)],.005,wf,e)
    tube('br',[(-.014,0,.010),(0,-.006,.016),(.014,0,.010)],.006,wf,e);return e
SHD=shades(BK)
ms=knitm('ms',c='#ff5a2a');SCF=scarf(BK,.118,1.300,ms,0,.052,.026,.46,-pi/2+.30,1.38,1)
# trainers (toe to -y)
def trainer(par,c='#19b0c8'):
    e=empty('tr',(0,0,0),par);m=mat('tr'+c,c,.6,sheen=.2,bump=.2,scale=500);so=mat('trs','#fbf7ec',.5,coat=.2);T=smoothT([(.0,.041,.118,-.050),(.025,.042,.120,-.050),(.045,.040,.098,-.032),(.062,.036,.068,-.004),(.080,.035,.054,.010),(.098,.036,.050,.014)],5)
    fx=lambda v,a:(lambda q:(q[1]*math.cos(a),q[3]+q[2]*math.sin(a)*(1 if math.sin(a)<0 else .80),.026+q[0]))(T[min(len(T)-1,int(round(v*(len(T)-1))))])
    grid('b',lambda u,v:fx(v,2*pi*u),44,len(T)-1,m,e);grid('so',lambda u,v:((.046+.002*math.sin(pi*v))*math.cos(2*pi*u),-.050+(.127 if math.sin(2*pi*u)<0 else .101)*math.sin(2*pi*u),.032*v),44,5,so,e);mesh('sb',[(.046*math.cos(a),-.050+(.126 if math.sin(a)<0 else .100)*math.sin(a),.032) for a in [k_*2*pi/40 for k_ in range(40)]],[tuple(range(40))],so,e,False)
    lathe('in',[(0,.117),(.032,.117)],mat('dk','#15100c',.9),(0,.014,0),e,32).scale=(1,1.3,1);tube('co',[(.036*math.cos(a),.014+.048*math.sin(a)*(1 if math.sin(a)<0 else .8),.124) for a in np.linspace(0,2*pi,26)[:-1]],.006,so,e,cyc=True)
    for k in range(4):
        y=-.040-.022*k;z=.118-.0165*k;tube('la',[(-.024,y+.006,z-.010),(0,y-.002,z+.003),(.024,y+.006,z-.010)],.0036,so,e)
    return e
FT=empty('ft',(0,0,0),BK);TR1,TR2=trainer(FT),trainer(FT);TR1.location=(-.115,-.455,.078);TR2.location=(.125,-.455,.078);TR1.rotation_euler=(.0,0,-.22);TR2.rotation_euler=(0,0,.25)
for s in(-1,1):tube('jg',[(s*.100,-.250,.62),(s*.106,-.262,.48),(s*.116,-.335,.32),(s*.119,-.420,.17)],.073,dn,FT,rad=[1.0,1.0,1.0,1.04]);tube('jc',[(s*.120+.076*math.cos(a),-.425+.074*math.sin(a),.172) for a in np.linspace(0,2*pi,24)[:-1]],.010,dn,FT,cyc=True)
sht=mat('sht','#fff6ea',.8,sheen=.3,bump=.1,scale=300);tie=mat('tie','#ff5a2a',.5,sheen=.5,bump=.15,scale=260)
def shirt(par):
    grid('sf',lambda u,v:((.100+.09*v)*(2*u-1),FC-(.066+.070*sm(v*2.2))*max(.05,1-(.8*(2*u-1))**2)**.5+.004,1.312-.62*v),16,24,sht,par);tube('kn',[(0,FC-.078,1.300),(0,FC-.092,1.285),(0,FC-.100,1.262)],.020,tie,par,rad=[.9,1.1,.7]);grid('ti',lambda u,v:((.016+.026*v-.040*max(0,v-.90)*8*.1)*(2*u-1)*(1 if v<.9 else max(0,(1-v)/.1)),FC-(.100+.062*sm(v*2.4))-.010*math.cos((2*u-1)*1.3),1.268-.42*v),8,30,tie,par)
shirt(COT)
# ================================================================== THE RIDER from the waist down (my legs)
RD=empty('rd',(0,0,0),BK);lg=mat('lgm','#5b3fc4',.75,sheen=.4,bump=.15,scale=300);lg2=mat('lgs','#ff8a5a',.7);skn=mat('skn','#c98a68',.6,sss=.15);T1,T2=.43,.42
LEG=[]
for s in(-1,1):
    th=empty('th',(0,0,0),RD);lathe('thm',spl([(.0,.0),(.080,.02),(.094,.10),(.086,.24),(.064,.38),(.058,.43),(0,.445)]),lg,(0,0,0),th,36);sh_=empty('sh',(0,0,0),RD);lathe('shm',spl([(0,-.02),(.056,0),(.064,.10),(.056,.22),(.040,.33),(.036,.36)]),lg,(0,0,0),sh_,36);lathe('skm',spl([(.033,.33),(.031,.40),(.030,.45)]),skn,(0,0,0),sh_,28);lathe('sok',spl([(.036,.385),(.036,.44)]),crm,(0,0,0),sh_,28)
    kn=ball('kn',(.060,.060,.060),(0,0,0),lg,RD,28);t_=trainer(RD,'#ff6a3a');LEG.append((s,th,sh_,kn,t_))
HIP=ball('hip',(.178,.165,.150),(0,.305,1.045),lg,RD,40);TOP=grid('top',lambda u,v:((.165+.010*math.sin(u*2*pi*6))*math.cos(2*pi*u),.27+(.140+.010*math.sin(u*2*pi*5+1))*math.sin(2*pi*u)-.10*v,1.07+.42*v),60,12,mat('tpm','#ffd23a',.8,sheen=.3,bump=.1,scale=200),RD)
def ride(ph):
    P=crank(ph)
    for (s,th,sh_,kn,t_),p in zip(sorted(LEG,key=lambda q:q[0]),sorted(P,key=lambda q:q.x)):
        a=ph+(0 if s>0 else pi);tip=.20+.22*math.sin(a+.6);h=V((s*.088,.285,.985));f=p+V((0,.055,.105));d=f-h;L=min(d.length,T1+T2-.005);c=(T1*T1+L*L-T2*T2)/(2*T1*L);ang=math.acos(max(-1,min(1,c)));dr=d.normalized();fw=V((0,-1,0));n=(fw-dr*fw.dot(dr)).normalized();k=h+dr*(T1*math.cos(ang))+n*(T1*math.sin(ang))
        th.location=h;th.rotation_euler=(k-h).to_track_quat('Z','X').to_euler();sh_.location=k;sh_.rotation_euler=(f-k).to_track_quat('Z','X').to_euler();sh_.scale=(1,1,(f-k).length/T2);kn.location=k;t_.location=p+V((0,.048,.010));t_.rotation_euler=(tip*.6,0,0)
# ================================================================== THE ARMCHAIR, and who sits in it
AC=empty('ac',(-1.62,-.78,0),A);AC.rotation_euler=(0,0,.30);vel=mat('vel','#1f7a4a',.8,sheen=.8,bump=.08,scale=60);vel2=mat('vel2','#24905a',.8,sheen=.8)
cush('a1',.62,.62,.20,(0,-.02,.36),m=vel2,p=AC,puff=.03);cush('a2',.70,.20,.74,(0,.30,.72),(-.14,0,0),m=vel,p=AC,puff=.0);box('a3',(.72,.62,.18),(0,.02,.20),vel,AC,.05)
for s in(-1,1):cush('a4',.17,.68,.44,(s*.40,-.01,.42),m=vel,p=AC,puff=.01);tube('a5',[(s*.28,-.24,.11),(s*.30,-.26,.0)],.018,oak,AC);tube('a5',[(s*.28,.28,.11),(s*.30,.30,.0)],.018,oak,AC)
SIT=empty('sit',(0,0,0),AC);JB=empty('jb',(0,.33,-.30),SIT)   # the same clothes, sitting down
C2,C2S,_=garment(JB,[(1.335,.082,.070,FC,0),(1.312,.112,.082,FC,.003),(1.285,.195,.098,FC,.005),(1.240,.258,.114,FC,.008),(1.14,.268,.136,FC,.018),(1.00,.262,.150,FC,.030),(.88,.275,.165,FC-.01,.040),(.79,.290,.185,FC-.03,.045),(.765,.292,.190,FC-.035,.045)],twd,.26,.55,(1.245,.248,0,FC,.56),8,1.0,.24,False,sr=.070)
shirt(C2)
for o in list(COT.children):
    if o.type=='MESH' and o.name.startswith('lp'):q=o.copy();col.objects.link(q);q.parent=C2
C2S[0].rotation_euler=(-.55,.32,0);C2S[1].rotation_euler=(-.55,-.32,0)
for pts,rr_ in(([(-.10,.02,.50),(-.13,-.22,.545),(-.14,-.40,.52),(-.145,-.455,.40),(-.14,-.44,.24),(-.14,-.42,.13)],[1.1,1.05,1,.95,.85,.9]),([(.10,.02,.52),(.08,-.22,.63),(.02,-.42,.68),(-.06,-.50,.65),(-.19,-.555,.555),(-.305,-.60,.465)],[1.1,1.05,1,.95,.85,.9])):tube('jl',pts,(.072),dn,SIT,rad=rr_)
t_=trainer(SIT);t_.location=(-.14,-.415,.005);t_.rotation_euler=(0,0,-.15);t2=trainer(SIT);t2.location=(-.350,-.630,.345);t2.rotation_euler=(.25,-.95,-.55);tube('ank',[(-.27,-.585,.49),(-.345,-.615,.425)],.040,crm,SIT);SFT=t2
sc2_=1
HEA=empty('hea',(0,FC,1.455),JB);rn=np.random.default_rng(7);_hp=rn.uniform(0,6,6)
def hf(u,v):a=2*pi*u;b=pi*(v-.5);k=1+.045*math.sin(3*a+_hp[0]+4*b)+.040*math.sin(6*b+2*a+_hp[1])+.025*math.sin(9*a-5*b+_hp[2]);return(.098*k*math.cos(b)*math.cos(a),.092*k*math.cos(b)*math.sin(a),.118*k*math.sin(b))
kuv(grid('hh',hf,90,50,pk,HEA),7,6);[kuv(grid('er',(lambda s:lambda u,v:(lambda r,a:(s*(.088+.030*math.sin(v*2.6)+.018*v)+r*math.cos(a),-.045-.030*v+r*.75*math.sin(a),.035-.215*v+.02*math.sin(v*3)))((.036+.004*math.sin(v*19))*(1 if v>.05 else .7),2*pi*u))(s),28,36,pk,HEA),3,4) for s in(-1,1)];[ball('hbn',(.011,.005,.011),(.030+.004*k,-.088-.004*(1-abs(k-.5)),-.045-.030*k),pk2,HEA,16) for k in range(2)]
H2=hat(HEA);H2.location=(0,.004,.060);H2.rotation_euler=(.10,-.10,.1);S2=shades(HEA);S2.location=(0,-.112,.012);S2.rotation_euler=(-.05,.05,0);sc2=scarf(JB,.112,1.318,ms,0,.050,.024,.40,-pi/2+.30,1.38,1);sc2.location=(0,FC,1.300)
MUG=empty('mug',(.40,-.16,.645),AC);lathe('mg',spl([(0,.004),(.034,.004),(.038,.02),(.038,.085),(.036,.087),(.034,.080),(.034,.070),(0,.068)]),mat('mgm','#ffd23a',.2,coat=.8),(0,0,0),MUG,44);tube('mh',[(.036,0,.070),(.062,0,.062),(.060,0,.032),(.037,0,.024)],.0055,mat('mgm','#ffd23a',.2,coat=.8),MUG)
# ================================================================== P: the phone from above (x=60) on the duvet
CP=setcol('P');P=empty('P',(60,0,0))
grid('p1',lambda u,v:(-.5+1.0*u,-.6+1.2*v,.010*math.sin(u*13+v*5)*math.sin(v*11)-.012),50,50,DVM,P,lambda u,v:(u*2.6,v*3.1))
TXN=[0,5,9,12,17,20,23,26,29,33,37,42,46,50,54,56];CHT=['k%d'%k for k in TXN]+['c1','c2'];PH,SCRP=phone(CHT,P)
F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1=bpy.data.lights.new('p1','POINT');P1o=link(bpy.data.objects.new('p1',P1));P2=bpy.data.lights.new('p2','POINT');P2o=link(bpy.data.objects.new('p2',P2))
def point(o,loc=None,e=0,c='#ffffff',s=.06):
    o.hide_render=loc is None or e<=0
    if loc is not None:o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.data.shadow_soft_size=s
for l_ in(FL,F2,F3,P1o,P2o,SO):
    for c_ in list(l_.users_collection):c_.objects.unlink(l_)
    LC.objects.link(l_)
for o in [GB,LV]+_g:
    for c_ in list(o.users_collection):c_.objects.unlink(o)
    LC.objects.link(o)
