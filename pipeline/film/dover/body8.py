def uvtile(m,sx,sy):   # tile an image material
    N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE');u=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(u.outputs[0],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);return m
def img(name,png,rough=.8,h=None,hb=.35,sx=1,sy=1,sheen=0):   # picture + optional height map as bump
    m=imgmat(name,os.path.abspath(png),0,rough);N,L=nodes(m);b=next(n for n in N if n.type=='BSDF_PRINCIPLED');b.inputs['Specular IOR Level'].default_value=.25;b.inputs['Sheen Weight'].default_value=sheen
    if h:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath(h));t.image.colorspace_settings.name='Non-Color';bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=hb;bp.inputs['Distance'].default_value=.004;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if sx!=1 or sy!=1:uvtile(m,sx,sy)
    return m
def wood_(name,c,sc=1.0,rough=.55,coat=.1,rot=0,lo=.45):   # real grain, box-projected
    m=mat(name,c,rough,coat=coat);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);mp.inputs['Rotation'].default_value=(0,0,rot);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('grain.png'),check_existing=True);t.projection='BOX';t.projection_blend=.1;L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);r=N.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.45;r.color_ramp.elements[0].color=tuple(q*lo for q in k[:3])+(1,);r.color_ramp.elements[1].color=k;L.new(t.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
rub=mat('rub','#17181b',.55,bump=.1,scale=200);wd=wood_('beech','#dba765',2.2,.5,.15,0,.6);dark=mat('drk','#2a2b30',.4)
def V2(p):return V((p[0],p[1],p[2]))
def bike(name,c,parent,loc=(0,0,0),rz=0,km=0,dad=False):   # retro exercise bike, 1 m long, looks along +x
    e=empty(name,loc,parent);e.rotation_euler=(0,0,rz);p=mat('bk'+c,c,.25,coat=.8);P=[]
    for x in(-.44,.46):
        tube('ft',[(x,-.23,.035),(x,.23,.035)],.022,p,e);[tube('cap',[(x,s*.20,.035),(x,s*.255,.035)],.027,rub,e) for s in(-1,1)]
    tube('b1',[(-.44,0,.045),(-.30,0,.12),(-.05,0,.30)],.021,p,e);tube('b2',[(.46,0,.045),(.40,0,.12),(.33,0,.34)],.020,p,e)
    tube('b3',[(-.05,0,.30),(.12,0,.36),(.33,0,.62)],.021,p,e);tube('st',[(-.03,0,.30),(-.17,0,.74)],.022,p,e);tube('sp',[(-.165,0,.72),(-.205,0,.86)],.013,chrome,e)
    tube('hd',[(.33,0,.34),(.335,0,.80)],.021,p,e);tube('hs',[(.335,0,.78),(.335,0,1.03)],.013,chrome,e)
    W=empty('wh',(.33,0,.33),e)   # flywheel
    tr=[]
    lathe('rim',spl([(.222,-.020),(.244,-.018),(.250,0),(.244,.018),(.222,.020),(.218,0),(.222,-.020)]),chrome,(0,0,0),W,64).rotation_euler=(pi/2,0,0)
    lathe('dsc',spl([(0,-.012),(.05,-.012),(.21,-.006),(.222,0),(.21,.006),(.05,.012),(0,.012)]),mat('dsc','#e9e2d2',.35,coat=.5),(0,0,0),W,64).rotation_euler=(pi/2,0,0)
    for k in range(6):a=k*pi/3;ball('ho',(.030,.0145,.030),(.135*math.cos(a),0,.135*math.sin(a)),dark,W,20)
    # chain guard
    n=24;ax,bx=(-.05,.33);ra,rb=.085,.055;o=[(ax+ra*math.cos(pi/2+pi*i/n),.30+ra*math.sin(pi/2+pi*i/n)) for i in range(n+1)]+[(bx+rb*math.cos(-pi/2+pi*i/n),.33+rb*math.sin(-pi/2+pi*i/n)) for i in range(n+1)];m_=len(o)
    g_=mesh('cg',[(x,y,z) for y in(-.050,-.026) for x,z in o],[tuple(range(m_))[::-1],tuple(range(m_,2*m_))]+[(i,(i+1)%m_,m_+(i+1)%m_,m_+i) for i in range(m_)],mat('cg'+c,c,.3,coat=.6),e,False,0,.005)
    CR=empty('cr',(-.05,0,.30),e);PD=[]
    for s in(-1,1):
        y=s*.075;tube('ca',[(0,y,0),(s*.165,y,0)],.011,chrome,CR);tube('ax',[(0,-.075,0),(0,.075,0)],.013,chrome,CR)
        q=empty('pd',(s*.165,y+s*.055,0),CR);box('pe',(.095,.085,.022),(0,0,0),rub,q,.006);PD.append(q)
    sd=lambda d:(d[0]*(.135 if d[0]<0 else .15),d[1]*(.105*(1-.42*sm(d[0]*1.1+.15)) if d[0]>-.2 else .105),(d[2]*.045 if d[2]<0 else d[2]*.035)+.012*d[0]**2)
    ball('sdl',1,(-.21,0,.885),mat('sdl','#1b1c20',.5,coat=.2),e,36,sd)
    H=[(.10,-.255,1.075),(.22,-.265,1.10),(.33,-.20,1.085),(.345,-.06,1.03),(.345,.06,1.03),(.33,.20,1.085),(.22,.265,1.10),(.10,.255,1.075)];tube('hb',H,.0125,chrome,e)
    for s in(-1,1):tube('gr',[(.08,s*.254,1.071),(.21,s*.263,1.098)],.019,rub,e)
    D=empty('dsp',(.345,0,1.115),e);D.rotation_euler=(0,-.55,0);box('db',(.045,.15,.10),(0,0,0),mat('dspb','#ece6d8',.4,coat=.3),D,.012);R={}
    for k in range(3):
        q=quad('ds',.112,.064,img(f'{name}km{k}',f'km{k}.png',.3),D);q.rotation_euler=(0,0,-pi/2);q.location=(-.0235,0,-.032);q.hide_render=k!=km;R[k]=q
    if dad:lathe('bell',spl([(0,.030),(.014,.028),(.024,.016),(.027,.0),(.022,-.002)]),brass,(.335,-.13,1.075),e,32);ball('bt',.005,(.335,-.13,1.108),brass,e,12)
    def crank(a):
        CR.rotation_euler=(0,a,0);[setattr(q,'rotation_euler',(0,-a,0)) for q in PD];W.rotation_euler=(0,a*3.2,0)
    crank(.6);e['n']=name;return e,crank,R,PD
# ==== A Dad's garage (sheet at y=0, camera towards -y, floor z=0)
CA=setcol('A');A=empty('A')
def bricks(name,c1,c2,mo,w=.215,h=.072):
    m=mat(name,c1,.9);N,L=nodes(m);tc=N.new('ShaderNodeUVMap');b=N.new('ShaderNodeTexBrick');b.inputs['Color1'].default_value=lin(c1);b.inputs['Color2'].default_value=lin(c2);b.inputs['Mortar'].default_value=lin(mo);b.inputs['Scale'].default_value=1;b.inputs['Mortar Size'].default_value=.0055;b.inputs['Mortar Smooth'].default_value=.4;b.inputs['Brick Width'].default_value=w;b.inputs['Row Height'].default_value=h;L.new(tc.outputs[0],b.inputs['Vector']);L.new(b.outputs['Color'],B_(m,'Base Color'))
    bp=N.new('ShaderNodeBump');bp.invert=True;bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=.008;L.new(b.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],B_(m,'Normal'));return m
bw=bricks('bw','#d8cfbd','#c9bfa9','#a99f8b')
grid('bwl',lambda u,v:(-3+6*u,.42,3*v),1,1,bw,A,lambda u,v:(6*u,3*v))
for s in(-1,1):grid('swl',lambda u,v:(s*2.05,.42-7*u,3*v),1,1,bw,A,lambda u,v:(7*u,3*v))
conc=mat('conc','#8d8a84',.75,bump=.10,scale=9,c2='#77746f');quad('fl',5,9,conc,A,True).location=(0,-3.5,0)
jo=wood_('joist','#b5854f',1.2,.7,0);quad('ce',5,9,wood_('ceb','#8a6844',.8,.8,0),A,True).location=(0,-3.5,2.78)
for i in range(9):box('jo',(5,.055,.15),(0,.25-i*.52,2.70),jo,A,.004)
def bulbs(pts,parent,r,m):return [ball('fb',r,p,m,parent,10) for p in pts]
LT=mat('tube','#fff6e2',.4,emit=5);LT.cycles.emission_sampling='NONE';TL=empty('tl',(0,0,0),A);box('tlb',(1.25,.09,.05),(-.1,-2.0,2.585),mat('tlb','#efece4',.4),TL,.01);tube('tlt',[(-.70,-2.0,2.545),(.50,-2.0,2.545)],.018,LT,TL)
# rope, pegs, sheets
SW_,SH_,ZT=2.30,2.20,2.33;NP=7
def sheet(png,hpng,nm):
    m=img(nm,png,.85,hpng,.5)
    def f(u,v):
        k=(u*(NP-1))%1;sag=.045*math.sin(pi*k)*v**3;fo=(.028*math.sin(u*pi*2*(NP-1)*.5+.6)+.018*math.sin(u*31+v*2.2)+.012*math.sin(u*63-v*5))*(1-.55*v);lo=max(0,.10-v)/.10;return((u-.5)*SW_*(1-.012*(1-v)),fo-.05*lo**2,ZT-SH_*(1-v)-sag)
    return grid(nm,f,240,60,m,A)
SHT={'dover':sheet('dover_t.jpg','dover_h.png','sd'),'paris':sheet('paris_t.jpg','paris_h.png','sp'),'rome':sheet('romef_t.jpg','romef_h.png','sr')}
tube('rope',[(-2.05,.05,ZT+.10),(-1.15,.0,ZT+.015),(-.5,.0,ZT+.002),(.5,0,ZT+.002),(1.15,0,ZT+.015),(2.05,.05,ZT+.10)],.006,mat('rope','#e8dcc0',.8,bump=.4,scale=300),A)
for i in range(NP):
    x=(i/(NP-1)-.5)*(SW_-.03);pe=empty('pg',(x,-.004,ZT-.012),A);pe.rotation_euler=(0,random.Random(i).uniform(-.1,.1),0);[box('pq',(.012,.010,.080),(0,s*.008,.0),wd,pe,.002) for s in(-1,1)];tube('ps',[(-.008,-.014,.012),(.008,-.014,.012)],.003,chrome,pe)
def onsheet(px,py,off=.02):   # picture pixels -> a point just in front of the sheet
    u,v=px/2070,1-py/1980;k=(u*(NP-1))%1;fo=(.028*math.sin(u*pi*2*(NP-1)*.5+.6)+.018*math.sin(u*31+v*2.2)+.012*math.sin(u*63-v*5))*(1-.55*v);return((u-.5)*SW_*(1-.012*(1-v)),fo-off,ZT-SH_*(1-v)-.045*math.sin(pi*k)*v**3)
# Rome is being painted while we watch: painted picture over bare cotton with pencil lines, the edge runs along a stroke map
_m=SHT['rome'].data.materials[0];N,L=nodes(_m);_b=next(n for n in N if n.type=='BSDF_PRINCIPLED');_t=[n for n in N if n.type=='TEX_IMAGE'];_a=N.new('ShaderNodeTexImage');_a.image=bpy.data.images.load(os.path.abspath('romep_t.jpg'));_e=N.new('ShaderNodeTexImage');_e.image=bpy.data.images.load(os.path.abspath('rome_edge.png'));_e.image.colorspace_settings.name='Non-Color'
FRO=N.new('ShaderNodeMapRange');FRO.interpolation_type='SMOOTHSTEP';FRO.inputs[3].default_value=1;FRO.inputs[4].default_value=0;L.new(_e.outputs[0],FRO.inputs[0]);_x=N.new('ShaderNodeMix');_x.data_type='RGBA';L.new(FRO.outputs[0],_x.inputs[0]);L.new(_a.outputs[0],_x.inputs[6]);L.new(next(n for n in _t if 'romef_t' in n.image.name).outputs[0],_x.inputs[7]);L.new(_x.outputs[2],_b.inputs['Base Color'])
def front(v):FRO.inputs[1].default_value=v-.006;FRO.inputs[2].default_value=v+.006
# --- Dover: sand, deckchairs, sign, bucket, cassette player
DV=empty('dv',(0,0,0),A);sand=mat('sand','#efcb8c',.95,bump=.45,scale=260,c2='#dfb673')
def sandz(x,y):
    e_=max(abs(x+.02)/1.16,max(0,-y-.33)/.60);k=sm((1-e_)/.35);return .07*k*(1+.5*nz.noise(V((x*4,y*4,1))))+.018*k*nz.noise(V((x*13,y*13,3)))-.004
grid('snd',lambda u,v:(lambda x,y:(x,y,sandz(x,y)))((u-.5)*2.5,-.98+1.38*v),200,110,sand,DV)
for _r in [random.Random(5)]:
    for _ in range(160):x,y=_r.uniform(-1.2,1.2),_r.uniform(-1.25,-.85);ball('gr',_r.uniform(.003,.007),(x,y,.002),sand,DV,6)
def deck(loc,rz,png,nm):   # deckchair seen from behind: it looks at the sea (+y)
    e=empty(nm,loc,DV);e.rotation_euler=(0,0,rz);w_=.27
    for s in(-1,1):
        tube('l1',[(s*w_,.36,.02),(s*w_,-.36,.93)],.016,wd,e,res=2);tube('l2',[(s*(w_-.036),-.36,.02),(s*(w_-.036),.40,.44)],.016,wd,e,res=2);tube('l3',[(s*(w_+.03),-.20,.72),(s*(w_+.03),-.40,.30),(s*(w_+.03),-.33,.03)],.011,wd,e,res=2)
    for y,z in((-.36,.93),(.36,.05)):tube('c',[(-w_-.02,y,z),(w_+.02,y,z)],.016,wd,e)
    for y,z in((.40,.44),(-.36,.05)):tube('c',[(-w_,y,z),(w_,y,z)],.015,wd,e)
    c=[(-.375,.945),(-.355,.90),(-.27,.70),(-.17,.48),(-.05,.33),(.10,.275),(.25,.33),(.38,.42),(.42,.445)]
    def f(u,v):
        t=v*(len(c)-1);i=min(len(c)-2,int(t));q=t-i;P=lambda k:c[max(0,min(len(c)-1,k))];a,b,d_,g_=P(i-1),P(i),P(i+1),P(i+2);cr=lambda w:.5*((2*b[w])+(d_[w]-a[w])*q+(2*a[w]-5*b[w]+4*d_[w]-g_[w])*q*q+(3*b[w]-a[w]-3*d_[w]+g_[w])*q**3);sg=.012*(1-(2*u-1)**2);return((u-.5)*.445,cr(0)-sg*.6,cr(1)-sg)
    grid('cv',f,24,60,img('cv'+nm,png,.85,None),e,lambda u,v:(v*2,u*1.0)).modifiers.new('s','SOLIDIFY').thickness=.003;return e
D1=deck((-.26,-.50,.045),.04,'g_deck.png','d1');D2=deck((.50,-.52,.045),-.10,'g_deck2.png','d2')
def straw(parent,loc,rot):   # Dad's straw hat
    e=empty('hat',loc,parent);e.rotation_euler=rot;st=mat('straw','#e6c070',.7,bump=.9,scale=160,kind='wood',c2='#cf9f4c');lathe('h',spl([(0,.105),(.045,.107),(.075,.095),(.086,.05),(.090,.006),(.13,.0),(.180,-.006),(.183,-.010),(.13,-.005),(.088,.0)]),st,(0,0,0),e,64);lathe('hb',spl([(.0895,.010),(.0905,.030),(.088,.040)]),mat('hband','#1f3f73',.7),(0,0,0),e,48);return e
HT=straw(D1,(.13,-.43,.93),(1.15,.0,.25))
RS=empty('rs',(0,-.415,.66),D2);RS.rotation_euler=(-.42,.03,0);box('rb',(.30,.004,.207),(0,.003,0),mat('cardw','#f6f0de',.8),RS,.001);q=quad('rq',.296,.204,img('rsv','reserved.png',.8),RS);q.location=(0,-.0005,-.102);[tube('rs',[(s*.13,0,.10),(s*.10,.05,.24),(s*.10,.04,.31)],.0022,mat('string','#e8dcc0',.8),RS) for s in(-1,1)]
def signpost(png,loc,parent,rz=0,h=1.0):
    e=empty('sg',loc,parent);e.rotation_euler=(0,0,rz);box('po',(.045,.03,h+.12),(0,.02,h/2),wd,e,.004);b=empty('sb',(0,0,h-.02),e);b.rotation_euler=(0,.05,0);box('bb',(.50,.02,.165),(0,-.004,0),wd,b,.004);q=quad('sq',.492,.158,img('sg'+png,png,.6),b);q.location=(0,-.0150,-.079);[ball('nl',.005,(x,-.017,0),chrome,b,10) for x in(-.225,.225)];return e
SG=signpost('dover_sign.png',(-.53,-.17,0),DV,.05,1.05)
BK=empty('bk',(-.03,-.86,sandz(-.03,-.86)+.004),DV);rd_=mat('bkt','#e0342c',.3,coat=.6);lathe('b',spl([(0,.0),(.052,.0),(.056,.004),(.074,.135),(.080,.138),(.078,.146),(.070,.138),(.052,.010),(0,.010)]),rd_,(0,0,0),BK,40);lathe('bs',spl([(.068,.10),(.066,.118),(.03,.128),(0,.132)]),sand,(0,0,0),BK,40);tube('bh',[(-.078,0,.14),(-.07,-.03,.20),(0,-.05,.23),(.07,-.03,.20),(.078,0,.14)],.004,mat('yel','#ffc928',.3,coat=.6),BK)
sp=empty('spd',(.115,-.83,.05),DV);sp.rotation_euler=(.12,.32,.3);y_=mat('yel','#ffc928',.3,coat=.6);tube('sh',[(0,0,.08),(0,0,.27)],.0085,y_,sp);tube('sg',[(-.035,0,.275),(.035,0,.275)],.0085,y_,sp);box('sb',(.075,.012,.10),(0,0,.045),y_,sp,.006)
# sandcastle with a paper flag
SC_=empty('cas',(-.72,-.78,sandz(-.72,-.78)),DV);lathe('c',spl([(.085,-.01),(.070,.09),(.066,.105),(.0,.108)],3),sand,(0,0,0),SC_,32);[ball('m',.017,(.058*math.cos(a),.058*math.sin(a),.112),sand,SC_,10) for a in [k*pi/3 for k in range(6)]];tube('fp',[(0,0,.1),(0,0,.24)],.0025,wd,SC_);mesh('fl',[(0,0,.24),(0,0,.195),(.075,.01,.218)],[(0,1,2)],rd_,SC_,False)
# crate + cassette player "THE SEA"
CR_=empty('crt',(-.90,-1.58,0),A);CR_.rotation_euler=(0,0,.22)
for z in(.03,.13,.23,.33):[box('sl',(.50,.014,.075),(0,y,z+.02),wd,CR_,.003) for y in(-.16,.16)];[box('sl2',(.014,.32,.075),(x,0,z+.02),wd,CR_,.003) for x in(-.245,.245)]
box('top',(.52,.35,.016),(0,0,.40),wd,CR_,.003)
RD=empty('rd',(0,-.02,.408),CR_);sil=mat('silv','#b9bcc2',.32,metal=.7);blkp=mat('rblk','#1c1d21',.45);box('rb',(.44,.13,.25),(0,0,.125),blkp,RD,.014);box('rf',(.42,.006,.235),(0,-.065,.125),sil,RD,.004)
for s in(-1,1):
    lathe('spk',spl([(0,.004),(.070,.004),(.078,.0),(.080,-.004)]),mat('grille','#26272c',.6,bump=1.0,scale=900),(s*.135,-.070,.115),RD,40).rotation_euler=(pi/2,0,0);lathe('rg',spl([(.078,-.002),(.082,.006),(.088,.0)]),chrome,(s*.135,-.069,.115),RD,40).rotation_euler=(pi/2,0,0)
q=quad('tp',.105,.065,img('tape','tape.png',.4),RD);q.location=(0,-.0695,.078);tube('hn',[(-.19,0,.245),(-.19,0,.31),(0,0,.325),(.19,0,.31),(.19,0,.245)],.009,chrome,RD);KY=[box('ky',(.021,.016,.012),(-.055+i*.0275,-.060,.252),chrome if i else rd_,RD,.002) for i in range(5)];tube('an',[(-.17,.03,.25),(-.36,.05,.50)],.0025,chrome,RD)
# --- Paris: cafe table, two cups, croissants, beret, lights in the tower
PR=empty('pr',(0,0,0),A);fm=mat('fbulb','#ffc46a',.4,emit=11);fm.cycles.emission_sampling='NONE';fo_=mat('fbulbo','#8a7a5a',.4)
import json
from paint import tower
_T=tower(1035);TB=[]
for p in _T['edge']:TB.append(ball('tb',.0105,onsheet(*p),fm,PR,10))
for y,w_,h_ in _T['decks'][:2]:
    n_=9 if w_>150 else 6
    for i in range(1,n_):TB.append(ball('tb',.0095,onsheet(1035-w_+2*w_*i/n_,y),fm,PR,10))
TB.sort(key=lambda o:o.location.z)
CT=empty('ct',(.03,-1.18,0),PR);lathe('t',spl([(0,.70),(.25,.70),(.262,.708),(.262,.716),(.25,.722),(0,.722)],2),mat('marb','#f3efe8',.25,coat=.5,bump=.02,scale=4),(0,0,0),CT,56);lathe('l',spl([(.19,0),(.17,.015),(.02,.05),(.015,.3),(.02,.69)]),blk,(0,0,0),CT,32)
cup=mat('cup','#ffffff',.2,coat=.8);cof=mat('cof','#3a1c0c',.2,coat=.5);cro=mat('cro','#c77a2c',.45,bump=.25,scale=60,c2='#a85c1c',coat=.25)
for x,y in((-.13,-.03),(.13,.02)):
    c_=empty('cp',(x,y,.722),CT);lathe('sc',spl([(0,.004),(.045,.006),(.075,.016),(.073,.011),(.04,.0)]),cup,(0,0,0),c_,40);lathe('cu',spl([(0,.012),(.025,.012),(.038,.035),(.043,.070),(.040,.070),(.035,.040),(0,.03)]),cup,(0,0,0),c_,40);lathe('co',[(0,.060),(.039,.060)],cof,(0,0,0),c_,32);tube('ha',[(.040,0,.058),(.064,0,.055),(.062,0,.030),(.036,0,.028)],.005,cup,c_)
pl=empty('pl',(.0,-.14,.722),CT);lathe('p',spl([(0,.004),(.07,.005),(.11,.018),(.108,.012),(.06,.0)]),cup,(0,0,0),pl,48)
for i,(x,y,a) in enumerate(((-.035,0,.4),(.045,.02,-.6))):
    k=empty('cr',(x,y,.028),pl);k.rotation_euler=(0,0,a);tube('c',[(-.06*math.cos(b),.055*math.sin(b)-.03,.0) for b in [pi*j/8 for j in range(9)]],.019,cro,k,rad=[.35,.6,.85,1.05,1.12,1.05,.85,.6,.35])
    for b in(.28,.40,.5,.60,.72):tube('r',[(-.06*math.cos(pi*b)*g_,.055*math.sin(pi*b)*g_-.03,z) for g_,z in((.72,.0),(.80,.017),(1,.024),(1.2,.017),(1.28,0))],.0045,cro,k)
PS=signpost('paris_sign.png',(-.83,-.55,0),PR,.10,.80)
BKD=bike('bkd','#1c62c4',A,(.72,-1.75,0),pi/2+.62,2,True);BKM=bike('bkm','#d7263d',A,(-.45,-1.85,0),pi/2-.35,2)
def beret(parent,loc,rot,c='#1f2a5a'):
    e=empty('ber',loc,parent);e.rotation_euler=rot;lathe('b',spl([(0,.052),(.06,.050),(.115,.030),(.122,.012),(.095,.0),(.078,-.004),(.076,-.012),(.070,-.008)]),mat('beret'+c,c,.95,sheen=.8,bump=.3,scale=300),(0,0,0),e,56);tube('s',[(0,0,.050),(.004,0,.072)],.003,mat('beret'+c,c),e);return e
BE=beret(BKD[0],(-.20,0,.935),(.10,.12,0));tow=mat('towel','#fff3d8',.95,sheen=.5,bump=.5,scale=240)
def drape(e,c,w_=.13):   # a small towel over the handlebar
    grid('tw',lambda u,v:(.10+.10*u,(-.262)+.02*math.sin(6*(v-.5))*0+(.030 if v<.5 else -.030)*min(1,abs(v-.5)*9)+.004*math.sin(u*20),1.108-.30*abs(v-.5)*(1.25 if v<.5 else 1)),12,30,c,e)
drape(BKD[0],tow)
# --- Rome: ladder with tins, wet brush
RM=empty('rm',(0,0,0),A);SL=empty('sl',(.36,-.62,0),RM);al=mat('alu','#c9ccd1',.35,metal=.8)
for s in(-1,1):tube('lg',[(s*.21,-.18,0),(s*.17,-.02,.92)],.014,al,SL);tube('lg2',[(s*.21,.24,0),(s*.17,.05,.92)],.012,al,SL)
for k in range(3):box('st',(.40-.02*k,.10,.022),(0,-.14+.045*k,.24+.24*k),al,SL,.003)
box('tp',(.42,.27,.022),(0,.01,.93),al,SL,.004)
def tin(parent,loc,c,r=.052,h=.105,open_=True,drip=1):
    e=empty('tin',loc,parent);lathe('t',spl([(0,0),(r,0),(r*1.02,.004),(r,.008),(r,h-.006),(r*1.04,h),(r*.93,h+.001),(r*.93,h-.02),(0,h-.022)],3),al,(0,0,0),e,40);m=mat('pnt'+c,c,.18,coat=.8);lathe('p',[(0,h-.016),(r*.93,h-.016)],m,(0,0,0),e,32);lathe('lb',[(r*1.005,.018),(r*1.005,h-.022)],mat('lbl','#f3efe4',.6),(0,0,0),e,40);lathe('lb2',[(r*1.010,.030),(r*1.010,.055)],m,(0,0,0),e,40)
    for k in range(drip*3):a=-pi/2+(k-1)*.55;L_=.03+.02*((k*7)%3);tube('d',[(r*1.0*math.cos(a),r*1.0*math.sin(a),h+.001),(r*1.06*math.cos(a),r*1.06*math.sin(a),h-.01),(r*1.045*math.cos(a),r*1.045*math.sin(a),h-L_)],.0055,m,e)
    return e
def brush(parent,loc,rot,c):
    e=empty('br',loc,parent);e.rotation_euler=rot;tube('h',[(0,0,.0),(0,0,.05),(0,0,.12),(0,0,.17)],.010,mat('brh','#d8402f',.3,coat=.6),e,rad=[1.0,1.25,.75,.9]);box('f',(.045,.016,.035),(0,0,-.018),chrome,e,.003);box('b',(.043,.012,.055),(0,0,-.060),mat('bri','#d9b98a',.9,bump=.6,scale=300),e,.004);box('bp',(.045,.0145,.030),(0,0,-.076),mat('pnt'+c,c,.18,coat=.8),e,.005);return e
tin(SL,(-.12,-.01,.941),'#e3a94f');tin(SL,(.02,.03,.941),'#3f9fe0');tin(SL,(.135,-.03,.941),'#8a4a30');brush(SL,(-.02,-.075,.955),(1.45,.0,1.15),'#e3a94f')
for i,(x,y,c_) in enumerate(((-.62,-.55,'#8fb45a'),(-.50,-.70,'#d5342b'),(-.74,-.76,'#4fc3bf'))):tin(RM,(x,y,.0),c_,.075,.15)
PCE=empty('pce',(.0,0,0),RM);q=quad('pq',.44,.309,img('pcend','pc_end.png',.7),PCE);x_,y_,z_=onsheet(1225,640,.085);PCE.location=(x_,y_,z_);PCE.rotation_euler=(-.05,.05,0);pg=empty('pg',(0,-.008,.311),PCE);[box('pq',(.016,.010,.085),(0,s*.007,.0),wd,pg,.002) for s in(-1,1)]
# Dad's painting corner on the garage floor
FLR=empty('flr',(0,0,0),A);_r=random.Random(21)
for i,(x,y,c_) in enumerate(((-.36,-1.86,'#4fc3bf'),(-.22,-2.06,'#5b9c3a'),(-.44,-2.12,'#ecc985'))):tin(FLR,(x,y,0),c_,.07,.14)
brush(FLR,(-.10,-2.25,.012),(pi/2,0,.9),'#1d7fa8');brush(FLR,(-.235,-2.05,.20),(-.35,.35,0),'#5b9c3a')
for c_ in('#4fc3bf','#1d7fa8','#ffffff','#ecc985','#5b9c3a','#d5342b'):
    for _ in range(16):
        x,y=_r.uniform(-1.1,1.1),_r.uniform(-3.3,-1.0);n_=14;R_=_r.uniform(.006,.030);mesh('sp',[(x+R_*(1+.35*_r.random())*math.cos(2*pi*i/n_),y+R_*(1+.35*_r.random())*math.sin(2*pi*i/n_),.0015) for i in range(n_)],[tuple(range(n_))],mat('pnt'+c_,c_,.18,coat=.8),FLR,False)
# junk along the walls
SF=empty('sf',(-1.52,-.45,0),A)
for z in(.45,.95,1.45,1.95):box('s',(.42,.95,.025),(0,0,z),jo,SF,.003)
for y in(-.46,.46):[box('p',(.03,.03,2.2),(x,y,1.1),al,SF,.002) for x in(-.20,.20)]
_r=random.Random(11)
for z in(.463,.963,1.463,1.963):
    y=-.38
    while y<.38:
        c_=_r.choice(('#d5342b','#1f77c8','#f2b632','#2f8a5a','#efe7d6','#8a4a30'));r=_r.uniform(.045,.075);tin(SF,(.08,y,z),c_,r,r*_r.uniform(1.6,2.4),drip=_r.randint(0,1));y+=r*2+.02
LD=empty('ld',(1.38,.10,0),A);LD.rotation_euler=(-.13,0,0);[box('r',(.035,.07,2.5),(x,0,1.25),jo,LD,.004) for x in(-.17,.17)];[box('g',(.33,.03,.045),(0,0,.25+.29*k),jo,LD,.004) for k in range(8)]
# ==== B my bedroom (x=20)
CB=setcol('B');Bo=empty('B',(20,0,0));mus=mat('mus','#e7a92e',.92,bump=.03,scale=160);quad('w',5,3,mus,Bo).location=(0,.55,0);box('sk',(5,.02,.13),(0,.535,.065),mat('skb','#fbf6ea',.45,coat=.2),Bo,.004)
fw_=wood_('flw','#a8743e',1.6,.4,.25,0)
for i in range(16):q=box('pl',(5,.148,.02),(0,.47-i*.15,-.01),fw_,Bo,.002)
grid('rug',lambda u,v:((u-.5)*1.75,-.28+(v-.5)*1.15,.010+.003*nz.noise(V((u*9,v*9,0)))),60,40,img('rug','g_stripe.png',.95,None,sx=1,sy=2.2,sheen=.4),Bo)
RB=bike('rb','#d7263d',Bo,(0,0,.012),0,0)
MP=empty('mp',(.06,.538,1.80),Bo);MWm,MHm=.80,.986;q=quad('mq',MWm,MHm,img('map','map_t.jpg',.75),MP);q.location=(0,0,-MHm/2);[ball('mt',(.011,.006,.011),(s*.385,-.004,t_*.478),mat('tack','#f7f2e4',.3,coat=.6),MP,14) for s in(-1,1) for t_ in(-1,1)]
RTp=[(x*MWm,y*MHm) for x,y in json.load(open('route.json'))];_L=[0]
for a,b in zip(RTp,RTp[1:]):_L.append(_L[-1]+math.dist(a,b))
SDOV,SCAL=_L[5]/_L[-1],_L[7]/_L[-1]
def rp(s):
    s=min(1,max(0,s))*_L[-1]
    for i in range(len(RTp)-1):
        if s<=_L[i+1]+1e-9:u=(s-_L[i])/(_L[i+1]-_L[i]);return(RTp[i][0]+(RTp[i+1][0]-RTp[i][0])*u,RTp[i][1]+(RTp[i+1][1]-RTp[i][1])*u)
    return RTp[-1]
def pin(c,png,w_,side):
    e=empty('pin',(0,0,0),MP);tube('n',[(0,0,0),(0,-.018,.0)],.0012,chrome,e);ball('b',.0088,(0,-.022,.0),mat('pin'+c,c,.2,coat=.9),e,24);tube('st',[(0,-.022,.0),(0,-.024,.088)],.0016,chrome,e);f=quad('fl',w_,.050,img('fl'+png,png,.6),e);f.location=(side*w_/2,-.024,.040);return e
PD_=pin('#1c62c4','flag_dad.png',.098,1);PM=pin('#d7263d','flag_me.png',.076,-1);TD=tube('td',[(0,0,0)]*40,.0030,mat('pin#1c62c4','#1c62c4'),MP);TM=tube('tm',[(0,0,0)]*60,.0030,mat('pin#d7263d','#d7263d'),MP)
def progress(dad,me,j=0):
    for e,s,o_ in((PD_,dad,0),(PM,me,0)):x,y=rp(s);e.location=(x,0,y);e.rotation_euler=(0,j*(1 if e is PM else 0),0)
    setpts(TD,[(p[0]+.0035,-.004,p[1]+.0035) for p in [rp(dad*i/39) for i in range(40)]]);setpts(TM,[(p[0]-.0035,-.006,p[1]-.0035) for p in [rp(max(.004,me)*i/59) for i in range(60)]])
# laundry (simulated by laundry.py)
GAR=[]
GMAT=dict(jeans=mat('jeans','#2f4f80',.9,bump=.5,scale=500,c2='#3e6296'),stripe=img('gst','g_stripe.png',.95,None,sx=4,sy=4,sheen=.3),check=img('gch','g_check.png',.95,None,sx=3.4,sy=3.4,sheen=.3),towel=mat('gtw','#2aa79b',.95,sheen=.5,bump=.6,scale=260),tee=mat('gte','#f6f1e4',.95,bump=.2,scale=300),flower=img('gfl','g_flower.png',.9,None,sx=4,sy=4),hood=mat('ghd','#8c8f98',.95,sheen=.4,bump=.3,scale=380),pink=mat('gpk','#ea5c7f',.95,sheen=.4,bump=.3,scale=300),green=mat('ggr','#2f7a55',.95,sheen=.4,bump=.3,scale=300))
if os.path.exists('laundry.npz'):
    _z=np.load('laundry.npz',allow_pickle=True)
    for k in range(int(_z['n'])):
        me=bpy.data.meshes.new('g');me.from_pydata(_z[f'v{k}'].tolist(),[],_z[f'f{k}'].tolist());uv=me.uv_layers.new();U=_z[f'u{k}']
        for l in me.loops:uv.data[l.index].uv=U[l.vertex_index]
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=link(bpy.data.objects.new('g%d'%k,me),Bo,GMAT[str(_z[f'm{k}'])]);m_=o.modifiers.new('s','SOLIDIFY');m_.thickness=.005;m_.offset=0;m_=o.modifiers.new('u','SUBSURF');m_.render_levels=1;GAR.append(o)
# bedside: duvet, table, clock
BED=empty('bed',(0,0,0),Bo);duv=mat('duv','#6f86c9',.95,sheen=.4,bump=.15,scale=220)
grid('dv',lambda u,v:(lambda x,y:(x,y,.50+.05*nz.noise(V((x*4,y*4,2)))+.030*nz.noise(V((x*11,y*9,5)))-.32*max(0,(y+1.42)/.12)**2*(y>-1.42)))(-1.2+2.4*u,-2.4+1.12*v),130,80,duv,BED)
NS=empty('ns',(.30,-1.16,0),BED);box('n',(.44,.36,.55),(0,0,.275),mat('nsw','#f4ecda',.45,coat=.3),NS,.008);CK=empty('ck',(-.02,-.03,.55),NS);CK.rotation_euler=(0,0,-.10);box('c',(.21,.08,.105),(0,0,.0525),blkp,CK,.016);q=quad('cq',.182,.078,imgmat('clk',os.path.abspath('clock.png'),6,.3),CK);q.location=(0,-.0406,.013)
# a leg on the pedal
def shoe(kind,L,c,c2,loc,rz):
    e=empty('shoe',loc);e.rotation_euler=(0,0,rz);m=mat('sh'+c,c,.45 if kind=='sn' else .22,coat=.1 if kind=='sn' else .6,bump=.05 if kind=='sn' else 0,scale=200);so=mat('so'+c2,c2,.6)
    def out(u):return L*(.150+.055*math.sin(pi*min(1,(1-u)*1.25))+.02*math.sin(pi*u*2))*(max(0,1-abs(2*u-1)**6))**.42
    N,M=18,14
    def loft(hf,wf,z0,mm):
        v=[];f=[]
        for i in range(N+1):
            u=i/N;x=L*(u-.72);w=out(min(.996,max(.004,u)))*wf;h=hf(u)
            for j in range(M):
                a=2*pi*j/M;y=w*math.copysign(abs(math.cos(a))**.7,math.cos(a));z=z0+h*(.5+.5*math.copysign(abs(math.sin(a))**.75,math.sin(a)));v.append((x,y,z))
        for i in range(N):
            for j in range(M):f.append((i*M+j,i*M+(j+1)%M,(i+1)*M+(j+1)%M,(i+1)*M+j))
        f+= [tuple(range(M)),tuple(N*M+j for j in range(M))];return mesh('lo',v,f,mm,e)
    s0=L*.085
    loft(lambda u:s0*(1+.25*max(0,u-.6)),1.08,0,so)
    if kind=='sn':
        loft(lambda u:L*(.17+.24*sm((u-.28)/.45)),1.0,s0*.7,m)
        for k in range(4):u=.40+.075*k;z=s0*.7+L*(.17+.24*sm((u-.28)/.45));box('la',(L*.022,L*.17,L*.018),(L*(u-.72),0,z+L*.002),so,e,.001,(0,-.7,.25*(-1)**k))
        ball('op',(L*.15,L*.085,L*.02),(L*.08,0,s0*.7+L*.405),mat('dkin','#3a2f35',.9),e,16)
    else:
        loft(lambda u:L*(.20+.13*sm((u-.25)/.4)),1.0,s0*.7,m);lathe('sh',[(L*.165,L*.15),(L*.168,L*.45),(L*.185,L*.80),(L*.190,L*.80),(L*.190,L*.845),(L*.175,L*.845),(L*.170,L*.5)],m,(L*.075,0,0),e,28);lathe('shb',[(L*.192,L*.795),(L*.196,L*.80),(L*.196,L*.845),(L*.190,L*.85)],so,(L*.075,0,0),e,28)
    return e
LEG=empty('leg',(0,0,.012),Bo);jog=mat('jog','#17706c',.95,sheen=.4,bump=.35,scale=420);LGS=[]
for s in(-1,1):
    q=shoe('sn',.25,'#fbf8f2','#ff8a2a',(0,0,0),pi);q.parent=LEG;LGS.append((s,q,tube('lg',[(0,0,0)]*7,.062,jog,LEG,rad=[.72,.80,.92,1.02,1.10,1.22,1.35]),tube('sk',[(0,0,0)]*3,.036,mat('sock','#ffffff',.95,bump=.4,scale=300),LEG),tube('sp',[(0,0,0)]*7,.008,mat('strp','#fff3d8',.9),LEG)))
def ride(a):
    RB[1](a)
    for s,q,lg,sk_,st in LGS:
        px,pz=-.05+math.cos(a)*s*.165,.30-math.sin(a)*s*.165;y=s*.130;tl=.16*math.cos(a+(0 if s>0 else pi))+.10;o_=V((px-.115,y,pz+.010));q.location=o_;q.rotation_euler=(0,tl*.6,pi);an=o_+V((-.015,0,.105));hp=V((-.17,s*.085,.96));d=hp-an;D=min(.85,d.length);k=.44;h=math.sqrt(max(0,k*k-(D/2)**2));n=V((d.z,0,-d.x)).normalized();kn=an+d*.5+n*h
        P=[an+(kn-an)*.02,an+(kn-an)*.30,an+(kn-an)*.65,an+(kn-an)*.92,kn+(hp-kn)*.10,kn+(hp-kn)*.5,hp];setpts(lg,P);setpts(sk_,[an-V((0,0,.05)),an,an+(kn-an)*.12]);w=.062*s
        setpts(st,[p+V((0,-w*1.0*r_ if s<0 else 0,0)) for p,r_ in zip(P,(.72,.80,.92,1.02,1.10,1.22,1.35))]) if s<0 else None
# ==== C close-ups (x=40 blanket + my phone | x=42 Dad's bench | x=44 postcards)
CC=setcol('C');Co=empty('C',(40,0,0))
def rum(x,y,s,a=1):return a*(.012*nz.noise(V((x*9+s,y*7,s)))+.006*nz.noise(V((x*21,y*24+s,s+2))))
grid('bl',lambda u,v:(lambda x,y:(x,y,-.004-abs(rum(x,y,1))*(1 if max(abs(x)/.05,abs(y)/.09)>1.3 else .3)))((u-.5)*.9,(v-.5)*.9),150,150,mat('blk_m','#c9820f',.95,sheen=.25,bump=.7,scale=420,c2='#b06c08'),Co)
PC,SCR=phone(['chat1','chat2','lockme'],Co)
JM=empty('jm',(1,0,0),Co);grid('j',lambda u,v:(lambda x,y:(x,y,-.005-abs(rum(x,y,4,1.5))*(1 if max(abs(x)/.05,abs(y)/.09)>1.25 else .2)))((u-.5)*.9,(v-.5)*.9),150,150,img('jms','g_stripe.png',.95,None,sx=4.5,sy=4.5,sheen=.4),JM);PC1,SCR1=phone(['lockme'],JM);show(SCR1,'lockme')
BN=empty('bn',(2,0,0),Co);benw=wood_('bench','#b07a44',2.6,.6,0,.1);quad('b',1.2,1.2,benw,BN,True);PC2,SCR2=phone(['lockdad'],BN);show(SCR2,'lockdad')
_r=random.Random(3)
for c_ in('#4fc3bf','#1d7fa8','#ffffff','#ecc985','#5b9c3a','#d5342b'):
    for _ in range(7):
        x,y=_r.uniform(-.22,.22),_r.uniform(-.24,.26)
        if abs(x)<.05 and abs(y)<.09:continue
        n_=14;R_=_r.uniform(.003,.014);mesh('sp',[(x+R_*(1+.35*_r.random())*math.cos(2*pi*i/n_),y+R_*(1+.35*_r.random())*math.sin(2*pi*i/n_),.0008) for i in range(n_)],[tuple(range(n_))],mat('pnt'+c_,c_,.18,coat=.8),BN,False)
tin(BN,(-.105,.085,0),'#4fc3bf',.045,.09);tin(BN,(.112,.110,0),'#d5342b',.040,.08);tin(BN,(.118,-.085,0),'#ecc985',.038,.075);brush(BN,(-.095,-.055,.012),(pi/2,0,.25),'#1d7fa8')
PK=empty('pk',(4,0,0),Co)
for i in range(9):box('pl',(1.4,.148,.02),(0,.6-i*.15,-.0105),mat('flw','#b98a55'),PK,.002)
CARDS=[]
for i,(png,x,y,a) in enumerate((('pc_front.png',-.004,.105,.05),('pc_june.png',.006,.0,-.045),('pc_sept.png',-.004,-.106,.03))):
    e=empty('cd',(x,y,.0012*i+.001),PK);e.rotation_euler=(0,0,a);box('b',(.1485,.1045,.0006),(0,0,-.0005),mat('cardw','#f6f0de',.8),e,0);quad('q',.148,.104,img('pcm%d'%i,png,.5),e,True);CARDS.append((e,V(e.location),a))
sk=empty('sock',(.098,.20,.0),PK)
# lights
col=CA
AK=area('ak',(-1.6,-3.4,2.3),(0,0,1.1),60,1.0,'#fff1dc');AF=area('af',(1.4,-5.6,1.7),(0,-.4,1.0),70,2.2,'#dfeaff');AT=area('at',(0,-2.0,2.50),(0,-.9,0),40,.9,'#fff3dd');AP=area('ap',(0,-.55,1.5),(0,-3,1.0),0,1.2,'#ffb45e');AR=area('ar',(1.6,-.9,1.6),(.6,-1.8,.8),0,.5,'#ff9a5a')
col=CB
sl=bpy.data.lights.new('sun','SUN');sl.energy=0;sl.angle=.015;SUN=bpy.data.objects.new('sun',sl);col.objects.link(SUN);SUN.rotation_euler=V((.62,.62,-.48)).to_track_quat('-Z','Y').to_euler()
BA=area('ba',(18.6,-1.9,1.9),(20,.3,.8),22,1.4,'#fff0d6');BB=area('bb',(21.8,-1.9,1.5),(20,.3,.8),8,1.4,'#e4ecff');BC=area('bc',(20.32,-1.40,.66),(20.32,-1.0,.60),0,.12,'#ff4a3a')
GB=[]
for x in(-1.5,-.62,.26,1.14):o=box('gb',(.10,.02,3.4),(x-1.5,-1.95,2.0),blk,Bo,0);GB.append(o)
for z in(.55,1.45,2.35,3.2):o=box('gb',(6,.02,.10),(-1.5,-1.95,z),blk,Bo,0);GB.append(o)
for o in(box('gw',(6,.02,3),(-1.5,-1.95,4.2),blk,Bo,0),box('gw',(3,.02,5),(-4.6,-1.95,2),blk,Bo,0),box('gw',(3,.02,5),(1.6,-1.95,2),blk,Bo,0)):GB.append(o)
for o in GB:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
col=CC
CK_=area('c1',(39.7,.35,.55),(40,0,0),4,.30,'#fff0d8');CF_=area('c2',(40.45,-.35,.5),(40,0,0),2,.4,'#dfe8ff')
