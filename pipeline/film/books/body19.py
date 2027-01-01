# ================================================================== THE BOOK CLUB (metres, floor z=0, wall y=0, camera looks to +y)
#LIGHT
#FUR
#CAT
#WOOD
FLR='#'
TEAL='#0d6a74'
def pagem():   # the edge of 300 sheets
    m=mat('pgs','#f6ead0',.85);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(3,3,1500);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.30;r.color_ramp.elements[0].color=lin('#cdb98f');r.color_ramp.elements[1].position=.62;r.color_ramp.elements[1].color=lin('#fbf1da')
    L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);L.new(t.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
PG=pagem();BCOL=dict(jan='#e5402f',feb='#27358f',mar='#ffc21f',apr='#c9281c',may='#9fd8ef',jun='#ff8fb8',jul='#0f86c9',aug='#ff7a2e',sep='#ffb52e',oct='#8a2f5a',nov='#1f2a6a',dec='#1f7a4f')
W_B,H_B=.155,.235
def uq(n,P,UV,m,parent):
    me=bpy.data.meshes.new(n);me.from_pydata(P,[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(UV):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
def face(n,png,z,m,parent,y0=-W_B/2,w=W_B,h=H_B):return uq(n,[(-h/2,y0,z),(h/2,y0,z),(h/2,y0+w,z),(-h/2,y0+w,z)],[(0,1),(0,0),(1,0),(1,1)],m,parent)
class Bk:   # lies flat, spine to the camera, origin = middle of the base; hg = the front cover, opens with .open(angle)
    def __init__(s,k,T,parent,opening=False):
        s.k=k;s.T=T;e=s.e=empty('bk_'+k,(0,0,0),parent);c=mat('bc'+k,BCOL[k],.45,coat=.25);cv=img_('cv'+k,f'cv_{k}.png');sp=img_('sp'+k,f'sp_{k}.png')
        box('pb',(H_B-.010,W_B-.008,T-.006),(0,.000,T/2),PG,e,0);box('bt',(H_B,W_B,.0028),(0,0,.0014),c,e,.0006)
        s.hg=empty('hg',(0,-W_B/2,T-.0014),e);box('tp',(H_B,W_B,.0028),(0,W_B/2,0),c,s.hg,.0006);face('cv','',.00150,cv,s.hg,0);o=face('in','',-.00150,mat('endp','#fff3dc',.9),s.hg,0)
        grid('sp',lambda u,v:((u-.5)*H_B,-W_B/2-.0045*math.sin(pi*v)**.6 if 0<v<1 else -W_B/2,T*v),2,14,sp,e)
        if opening:face('ti','',T-.0026,img_('title','title.png',.9),e,-W_B/2+.004,W_B-.008,H_B-.010)
    def at(s,x,y,z=0,rz=0,ry=0,rx=0):s.e.location=(x,y,z);s.e.rotation_euler=(rx,ry,rz)
    def open(s,a):s.hg.rotation_euler=(a,0,0)
def img_(n,p,rough=.42):
    m=imgmat(n,I(p),0,rough);B_(m,'Specular IOR Level').default_value=.3;return m
CA=setcol('A');A=empty('A')
wl=mat('teal',TEAL,.9,bump=.10,scale=60);wh=mat('sash','#f7f2ea',.4,coat=.2);co_=mat('coral','#ff6a4d',.35,coat=.4);brs=mat('brass2','#d9a441',.25,metal=1)
fm=imgmat('flo',I('floor.png'),0,.42);_N,_L=nodes(fm);_t=_N.new('ShaderNodeTexImage');_t.image=bpy.data.images.load(I('floor_h.png'));_t.image.colorspace_settings.name='Non-Color';_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.4;_b.inputs['Distance'].default_value=.002;_L.new(_t.outputs[0],_b.inputs['Height']);_L.new(_b.outputs[0],B_(fm,'Normal'))
fl=uq('floor',[(-4,-5,0),(8,-5,0),(8,2,0),(-4,2,0)],[(0,0),(5,0),(5,7/2.4),(0,7/2.4)],fm,A)
XD=-2.10;DW,DH=.84,2.04
box('w',(4,.10,3),(XD-2-.04,.05,1.5),wl,A,0);box('w',(10,.10,3),(XD+DW+.04+5,.05,1.5),wl,A,0);box('w',(DW+.08,.10,1),(XD+DW/2,.05,DH+.04+.5),wl,A,0)
for x_ in(XD-.045,XD+DW+.045):box('ar',(.09,.14,DH+.08),(x_,.03,(DH+.08)/2),wh,A,.006)
box('ar',(DW+.18,.14,.09),(XD+DW/2,.03,DH+.045),wh,A,.006)
box('sk',(9.9,.02,.14),(XD+DW+.09+4.95,-.010,.07),wh,A,.005);box('sk',(3.8,.02,.14),(XD-.09-1.9,-.010,.07),wh,A,.005)
DR=empty('door',(XD+.01,-.01,0),A);box('dp',(DW-.02,.040,DH-.01),((DW-.02)/2,0,DH/2),co_,DR,.004)
for z0,z1 in((.16,.86),(1.0,1.88)):
    for s_ in(-1,1):
        for xa,xb in((.10,.37),(.45,.72)):box('pn',(xb-xa,.006,z1-z0),((xa+xb)/2,s_*.0215,(z0+z1)/2),mat('coral2','#f0553a',.35,coat=.4),DR,.012)
for s_ in(-1,1):o=lathe('kn',spl([(0,.060),(.022,.055),(.029,.040),(.020,.022),(.010,.016),(.010,.0),(.026,-.002),(.026,-.006)]),brs,(DW-.085,s_*.026,.96),DR,32);o.rotation_euler=(pi/2*s_,0,0)
# the hall behind it
hw=mat('hall','#ffcf73',.9);box('hw',(3.2,.06,3),(XD+.4,1.45,1.5),hw,A,0);box('hs',(3.2,.03,.14),(XD+.4,1.40,.07),wh,A,.004)
HW=empty('hwel',(XD+.50,1.18,0),A);[setattr(welly(HW,'#1f8fa0',1.0),'location',(x,0,0)) for x in(-.08,.10)]
um=empty('umb',(XD+.72,1.34,0),A);tube('us',[(0,0,.02),(0,-.01,.45),(0,.0,.92)],.008,mat('uw','#7a4a22',.4),um);lathe('uc',[(.004,.06),(.045,.25),(.052,.55),(.018,.72)],mat('ucl','#e5402f',.6,sheen=.3),(0,-.004,0),um,18)
JAN=Bk('jan',.050,A,True)
# ---- the tower that is a table
TW=empty('TW',(0,-.42,0),A);ORD=[('dec',.050),('nov',.040),('oct',.050),('sep',.036),('aug',.044),('jul',.034),('may',.040),('apr',.052),('feb',.036)];TB_=[];z_=0;_q=random.Random(4)
for k,T in ORD:
    b=Bk(k,T,TW);b.z=z_;b.r=_q.uniform(-.16,.16);b.dx=_q.uniform(-.014,.014);b.dy=_q.uniform(-.008,.008);TB_.append(b);z_+=T+.0004
ZT=z_;TOP=empty('top',(0,0,ZT),TW)
LMP=empty('lmp',(-.055,.022,0),TOP);lathe('lb',spl([(0,.0),(.050,.0),(.052,.008),(.020,.016),(.008,.030),(.007,.17),(.007,.205)]),brs,(0,0,0),LMP,40)
shm=mat('shade','#ffdfae',.6,emit=1.0);lathe('ls',spl([(.082,.135),(.079,.165),(.064,.200),(.036,.222),(0,.228)]),shm,(0,0,0),LMP,48)
def mugtex():
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1600,420),(255,246,228));d=ImageDraw.Draw(im);f=ImageFont.truetype('fredoka.ttf',190)
    for x in(400,1200):d.text((x,130),'I LOVE',font=f,fill=(229,64,47),anchor='mm');d.text((x,300),'BOOKS',font=f,fill=(13,106,116),anchor='mm')
    im.save('mug.png')
mugtex()
def mug(parent,loc):
    e=empty('mug',loc,parent);m=img_('mugm','mug.png',.2) if 'mugm' not in bpy.data.materials else bpy.data.materials['mugm'];B_(m,'Coat Weight').default_value=.7;cr=mat('cream','#fff6e4',.2,coat=.7)
    grid('mb',lambda u,v:(.039*math.cos(2*pi*u),.039*math.sin(2*pi*u),.006+.084*v),64,2,m,e);lathe('mi',[(0,.0),(.036,.0),(.039,.006)],cr,(0,0,0),e,48);lathe('mr',[(.039,.090),(.0375,.0925),(.0355,.090),(.0355,.02),(0,.02)],cr,(0,0,0),e,48);lathe('mt',[(0,.078),(.0354,.078)],mat('tea','#a8541c',.06,coat=1),(0,0,0),e,40);tube('mh',[(.036,0,.075),(.062,0,.078),(.070,0,.050),(.058,0,.022),(.036,0,.022)],.0055,cr,e);return e
MG=mug(TOP,(.062,-.018,0));MG.rotation_euler=(0,0,-.05)
def tower(t,k=0):   # k = how much it wobbles
    for b in TB_:
        h=(b.z/ZT)**1.5;b.at(b.dx+k*.020*h*math.sin(t*5.2),b.dy,b.z,b.r+k*.05*h*math.sin(t*4.1+1),k*.030*h*math.cos(t*5.2))
    TOP.location=(.0+k*.022*math.sin(t*5.2),0,ZT);TOP.rotation_euler=(0,k*.045*math.cos(t*5.2),0)
# ---- armchair, mustard velvet
CH=empty('CH',(.72,-.36,0),A);CH.rotation_euler=(0,0,-.28);mv=mat('must','#f2a51e',.85,sheen=.8,bump=.12,scale=160);lg=wood_('leg','#8a5228',3,.4,.2)
cush('st',.62,.60,.19,(0,0,.385),(0,0,0),.05,mv,CH,.030);cush('bs',.66,.64,.17,(0,.02,.235),(0,0,0),.04,mv,CH,.004);o=cush('bk',.66,.19,.64,(0,.31,.66),(-.16,0,0),.06,mv,CH,.02)
for s_ in(-1,1):cush('am',.15,.66,.36,(s_*.385,-.0,.40),(0,0,0),.05,mv,CH,.02);[lathe('lg',[(0,0),(.012,0),(.020,.15),(0,.15)],lg,(s_*.33,y_,0),CH,16) for y_ in(-.24,.28)]
plm=imgmat('plaid',I('plaid.png'),0,.95);B_(plm,'Sheen Weight').default_value=.4
cush('pl',.34,.13,.34,(.06,.14,.64),(-.26,.14,0),.05,mat('pink','#ff8fb0',.9,sheen=.7,bump=.4,scale=300),CH,.03)
PO=quad('po',.48,.64,img_('poster','poster.png',.8),A);PO.location=(.10,-.006,1.02)
for a_,b_,w,h in((.10,1.02-.012,.53,.024),(.10,1.02+.652,.53,.024)):box('fr',(w,.022,h),(a_,-.010,b_),mat('frw','#fff3dc',.4),A,.003)
for x_ in(.10-.252,.10+.252):box('fr',(.024,.022,.68),(x_,-.010,1.34),mat('frw','#fff3dc',.4),A,.003)
G1=mat('g1','#2f8f4a',.45,sss=.1);G2=mat('g2','#4a7a3a',.5);G3=mat('g3','#1f7a4a',.4,sss=.1);ter=mat('ter','#d9704a',.8)
def pot(e,r,h,m=None):lathe('pt',spl([(0,0),(r*.72,0),(r*.95,h*.8),(r*1.05,h*.82),(r*1.05,h),(r*.92,h),(r*.90,h*.85),(0,h*.85)]),m or ter,(0,0,0),e,40)
#MON
monstera(-.72,-.22,.80,5,A);monstera(1.55,-.30,.95,6,A);monstera(3.42,-.18,.8,8,A);monstera(5.15,-.25,1.0,7,A)
# ---- the three-legged table with MARCH under one leg
TBL=empty('TBL',(2.62,-.62,0),A);TBL.rotation_mode='QUATERNION';wn=wood_('waln','#a8683a',2.2,.35,.3);LR=.20
lathe('tt',spl([(0,.470),(.27,.470),(.285,.478),(.285,.488),(.275,.496),(0,.496)],4),wn,(0,0,0),TBL,72)
FT=[(LR*math.cos(a),LR*math.sin(a)) for a in(math.radians(228),math.radians(-20),math.radians(104))]
for x_,y_ in FT:tube('tl',[(x_*1.0,y_*1.0,.002),(x_*.95,y_*.95,.16),(x_*.80,y_*.80,.475)],.014,wn,TBL,rad=[.7,.9,1.15])
MAR=Bk('mar',.046,A);MAR.at(2.62+FT[0][0]+.005,-.62+FT[0][1]-.005,0,-.06)
_p,_r=V((*FT[1],0)),V((*FT[2],0));_ax=(_r-_p).normalized();_d=(V((*FT[0],0))-_p);_d=(_d-_ax*_d.dot(_ax)).length
def tilt(h):   # leg 0 stands h above the floor
    q=Quaternion(_ax,math.asin(h/_d));z=(q@(V((*FT[0],0))-_p)+_p).z
    if z<0:q=q.inverted()
    TBL.rotation_quaternion=q;TBL.location=V((2.62,-.62,0))+_p-q@_p
tilt(.046)
SC=empty('sau',(.06,.10,.497),TBL);lathe('sc',spl([(0,.004),(.030,.004),(.062,.014),(.063,.016),(.030,.008),(0,.007)]),mat('cream'),(0,0,0),SC,48);lathe('cu',spl([(0,.009),(.020,.009),(.034,.03),(.041,.060),(.039,.060),(.032,.030),(0,.016)]),mat('ccu','#ff8fb0',.2,coat=.8),(0,0,0),SC,48);lathe('ct',[(0,.050),(.036,.050)],mat('tea'),(0,0,0),SC,40);tube('ch',[(.036,0,.052),(.058,0,.050),(.055,0,.028),(.030,0,.024)],.004,mat('ccu'),SC)
lem=mat('lem','#ffd21f',.35,coat=.3,bump=.25,scale=90);LEM=ball('lemon',1,(0,0,0),lem,A,40,lambda d:(d[0]*.029,d[1]*.029*1.0,d[2]*.029+math.copysign(max(0,abs(d[2])-.86)*.09,d[2])));LEM.rotation_mode='QUATERNION'
# ---- the rug, JUNE and the cat
RG=empty('RG',(4.28,-.56,0),A);lathe('rg',[(0,.010),(.50,.010),(.515,.004),(.515,0)],mat('rug','#fff0d4',.98,sheen=.6,bump=1.0,scale=140),(0,0,0),RG,72)
for r_,c_ in((.44,'#ff6a4d'),(.30,'#f2a51e')):lathe('rr',[(r_-.030,.0112),(r_+.030,.0112)],mat('rug'+c_,c_,.98,sheen=.6,bump=1.0,scale=140),(0,0,0),RG,72)
JUN=Bk('jun',.052,A);JUN.at(4.28,-.66,.011,.03)
CAT=Cat(A,(4.28,-.585,.063))
def catat(x,y,z):
    CAT.root.location=(x,y,z);CAT.o=(x,y,z)
catat(4.28,-.585,.063)
def tailw(*p):CAT.tail(*[tuple(a+b for a,b in zip(q,CAT.o)) for q in p])
# ---- the new parcel
PAR=empty('PAR',(4.28,-.66,.011),A);kr=img_('kraft','kraft.png',.85);grid('pk',lambda u,v:(-.15+.30*u,-.11,.082*v),2,2,kr,PAR);box('pkb',(.2995,.2195,.0815),(0,0,.0411),mat('krf','#c98f55',.85,bump=.2,scale=60),PAR,.006)
tw_=mat('twine','#d1263a',.9,bump=.8,scale=900)
tube('s1',[(-.085,-.113,.0),(-.085,-.113,.083),(-.085,.11,.084)],.0022,tw_,PAR);tube('s2',[(-.15,-.113,.044),(.0,-.1135,.044),(.15,-.113,.044)],.0022,tw_,PAR)
TAG=quad('tag',.246,.1695,img_('tagm','tag.png',.85),PAR);TAG.location=(.0,-.128,.0);TAG.rotation_euler=(-.05,.03,0)
# ---- a phone on the tower
MP,MPR=phone(['p0','p1','p2'],TOP);MP.rotation_euler=(1.36,0,-.04);MP.location=(.040,-.060,.079)
# ================================================================== P phone and things from above (x=60)
CP=setcol('P');P=empty('P',(60,0,0))
BPL=grid('plb',lambda u,v:(-.5+1.0*u,-.6+1.2*v,.007*math.sin(u*13+v*5)*math.sin(v*11)-.010),60,60,plm,P,lambda u,v:(u*2.6,v*3.1))
CHT=['g2','g3','g5','g6','g8','g9','g11','g12'];KS=[0,5,9,14,16,21,26,29,34,39,41];MEM=['k%d'%k for k in KS]+['c1','c2','s0','s1','s2'];EE=['e0','e1','e2','e3']
PH,SCR=phone(CHT+MEM+EE,P)
APR=Bk('apr',.052,P);APR.at(0,0,0,-pi/2)
SOUP=empty('soup',(0,0,0),P)
def tomato(x,y,r):
    e=empty('tom',(x,y,r*.85),SOUP);ball('t',1,(0,0,0),mat('tomr','#e02a16',.15,coat=.9),e,40,lambda d:(d[0]*r*(1+.04*math.cos(5*math.atan2(d[1],d[0]))),d[1]*r*(1+.04*math.cos(5*math.atan2(d[1],d[0]))),d[2]*r*.84-r*.16*math.exp(-(d[0]**2+d[1]**2)*9)*(d[2]>0)))
    for k in range(5):a=k*2*pi/5+.3;tube('c',[(0,0,r*.70),(r*.35*math.cos(a),r*.35*math.sin(a),r*.84),(r*.72*math.cos(a),r*.72*math.sin(a),r*.66)],r*.07,mat('tomg','#3f8a2f',.5),e,rad=[1.1,1,.2])
tomato(.108,-.075,.032);tomato(.118,.0,.029);tomato(-.112,.100,.031)
LK=empty('leek',(-.108,-.06,.016),SOUP);LK.rotation_euler=(0,0,.10)
for i in range(7):q=i/6;tube('lk',[(0,-.115,0),(0,-.02,0),((q-.5)*.030,.05,.004+.006*math.sin(q*pi)),((q-.5)*.085,.125+.02*math.sin(q*pi),.006+.012*math.sin(q*pi*2))],.0125-.0022*abs(i-3),mat('lk%d'%(i%2),('#7fb85a','#3f8a3a')[i%2],.5),LK,rad=[.9,.85,.75,.35])
tube('lw',[(0,-.118,.0),(0,-.06,.0),(0,.0,.0)],.0155,mat('lkw','#f3f2dc',.4,coat=.3),LK,rad=[1.1,1,.9])
# ================================================================== D the open book (x=80): gutter along y
CD=setcol('D');D=empty('D',(80,0,0));grid('pld',lambda u,v:(-.6+1.2*u,-.7+1.4*v,.006*math.sin(u*13+v*5)*math.sin(v*11)-.024),60,60,plm,D,lambda u,v:(u*3.1,v*3.6))
PW,PHH=.150,.230
for s_ in(-1,1):box('bd',(PW+.008,PHH+.010,.003),(s_*(PW/2+.006),0,-.0165),mat('bcjan'),D,.0008)
box('bs',(.03,PHH+.010,.003),(0,0,-.0165),mat('bcjan'),D,.0008)
NS=28
def prof(th):   # height of a stack of thickness th as it runs away from the gutter
    return lambda s:-.014+th*(1-math.exp(-s*PW/.011))+.0055*math.sin(pi*min(1,s*1.25))*(th/.014)
PT={k:img_(k,k+'.png',.9) for k in('pr0','pr1','pr2','pr3','pr4','p112','p113')}
def mkpage(name):return grid(name,lambda u,v:(u*PW,(v-.5)*PHH,0),NS,6,PT['pr0'],D)
def setpage(o,pts,flip):   # pts = NS+1 (x,z) from the gutter outwards; flip: left page, mirrored picture
    co=np.zeros(((NS+1)*7,3),'f4')
    for j in range(7):co[j*(NS+1):(j+1)*(NS+1)]=np.c_[[p[0] for p in pts],np.full(NS+1,(j/6-.5)*PHH),[p[1] for p in pts]]
    o.data.vertices.foreach_set('co',co.ravel());o.data.update()
def uvside(o,left):
    l=o.data.uv_layers[0].data
    for q in o.data.loops:i=q.vertex_index;u=(i%(NS+1))/NS;l[q.index].uv=((1-u) if left else u,(i//(NS+1))/6)
LP=mkpage('LP');RP=mkpage('RP');uvside(LP,True);FLP=[(mkpage('fa'),mkpage('fb')) for _ in range(3)]
for a_,b_ in FLP:uvside(b_,True)
EDG=[mesh('eg',[(0,0,0)]*(2*(NS+1)),[(i,i+1,NS+2+i,NS+1+i) for i in range(NS)],PG,D) for _ in(0,1)];SDE=[mesh('es',[(0,0,0)]*4,[(0,1,2,3)],PG,D,False) for _ in(0,1)]
def setimg(o,k):
    if o.data.materials[0]!=PT[k]:o.data.materials[0]=PT[k]
def openbook(f,left,right,turn=()):   # f = part already read (0..1); turn = [(angle 0..pi, front picture, back picture)]
    for q,(o,s_,th) in enumerate(((LP,-1,.004+.016*f),(RP,1,.004+.016*(1-f)))):
        h=prof(th);pts=[(s_*i/NS*PW,h(i/NS)) for i in range(NS+1)];setpage(o,pts,q==0);v=[(x,-PHH/2+.0002,z-.0002) for x,z in pts]+[(x,-PHH/2+.0002,-.0150) for x,z in pts];EDG[q].data.vertices.foreach_set('co',np.array(v,'f4').ravel());EDG[q].data.update();x,z=pts[-1];SDE[q].data.vertices.foreach_set('co',np.array([(x,-PHH/2,-.015),(x,PHH/2,-.015),(x,PHH/2,z),(x,-PHH/2,z)],'f4').ravel());SDE[q].data.update()
    setimg(LP,left);setimg(RP,right)
    for i,(a_,b_) in enumerate(FLP):
        on=i<len(turn);a_.hide_render=b_.hide_render=not on
        if not on:continue
        an,fr,bk_=turn[i];x=0;z=.003+.0015*i;pts=[];lag=.95*math.sin(an)
        for j in range(NS+1):
            pts.append((x,z));u=j/NS;ph=an-lag*(u-.25)*1.1 if True else an;x+=math.cos(ph)*PW/NS;z+=math.sin(ph)*PW/NS
        pts=[(x,max(z,.0046+.0005*i)) for x,z in pts];nx=.0003*math.sin(an);nz_=.0003*math.cos(an);setpage(a_,[(x-nx,z+nz_) for x,z in pts],False);setpage(b_,[(x+nx,z-nz_) for x,z in pts],True);setimg(a_,fr);setimg(b_,bk_)
INKQ=mkpage('ink');uvside(INKQ,True);INKQ.data.materials[0]=imgmat('inkm',I('ruthink.png'),0,.9);_N,_L=nodes(bpy.data.materials['inkm']);_ti=next(q for q in _N if q.type=='TEX_IMAGE');_L.new(_ti.outputs['Alpha'],B_(bpy.data.materials['inkm'],'Alpha'))
BMK=quad('bm',.020,.05,mat('bmk','#ff6a4d',.8),D,True);BMK.location=(0,.1,.02)
# ---- lights shared by all sets
col=LC;F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff');P1=bpy.data.lights.new('p1','POINT');P1o=link(bpy.data.objects.new('p1',P1));P2=bpy.data.lights.new('p2','POINT');P2o=link(bpy.data.objects.new('p2',P2))
def point(o,loc=None,e=0,c='#ffffff',s=.06):
    o.hide_render=loc is None or e<=0
    if loc is not None:o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.data.shadow_soft_size=s
for l_ in(FL,F2,F3,P1o,P2o,SO):
    for c_ in list(l_.users_collection):c_.objects.unlink(l_)
    LC.objects.link(l_)
