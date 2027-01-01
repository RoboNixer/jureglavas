exec(open("keys.py").read())
# ================================================================== GRANDAD'S ROOF (metres, ground z=0, house front looks to -y, ridge at y=0 z=4.35, deck z=4.47) | my garden next door at x<-2.75 | P phones (x=60)
#HELP
#FUR
#KNIT
#LIGHT
#MITT
#LEAVESB
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
skin=mat('skin','#dda07c',.5,sss=.15);CRM=mat('crm','#fbf3e0',.45,coat=.2);prl=mat('pearl','#fff7ea',.18,coat=1)
#ARM
#HEAD
import view as VV
VV.K.update(win=('#1579d6','#74c8f2','#e6f6ff','#d6eaf8','#6f97b6','#c0dbee','#ffffff',1.1,0),apr=('#2489e8','#8ccdfb','#eaf6ff','#d8ecf0','#5aa04a','#a8d0c0','#ffffff',1.2,0),jul=('#3f78d8','#ffb89a','#ffdf9a','#ffd0a0','#4f8a4a','#c8a890','#ffb48a',1.0,0),oct=('#3552b4','#c98ab4','#ffb98a','#eab0a0','#5a4030','#c8886a','#ff9a5a',1.0,0))
CA=setcol('A');A=empty('A')
PI_=pi;TH=math.atan2(1.80,1.95);ct,st_=math.cos(TH),math.sin(TH);RZ=4.35
def roofz(y):return RZ-abs(y)*1.80/1.95
# --- house
PLAS=boxm('plas','plas.png',None,1.5,1.5,.95);N,L=nodes(PLAS)
box('hs',(4.2,3.4,2.72),(0,0,1.36),PLAS,A,0)
mesh('gab',[(s*2.1,y,z) for s in(-1,1) for y,z in((-1.7,2.7),(1.7,2.7),(0,4.27))],[(0,1,2),(3,5,4)],PLAS,A,False)
TEAL=mat('teal','#0a8f92',.25,coat=.7);WH=mat('wh','#fff8ea',.4,coat=.3);BRS=mat('brs','#d9a441',.22,metal=1);IRN=mat('iron','#1b1d22',.4,coat=.4)
box('dr',(.86,.07,1.98),(1.0,-1.71,.99),TEAL,A,.01);box('drf',(1.02,.05,2.08),(1.0,-1.705,1.03),WH,A,.006);[box('dp',(.28,.03,.62),(1.0+s*.19,-1.745,z),mat('teal2','#0b7f88',.25,coat=.7),A,.01) for s in(-1,1) for z in(.5,1.35)];ball('kn',.03,(.68,-1.77,1.0),BRS,A,20)
WGL=mat('wgl','#20344e',.08,coat=1);WGW=mat('wgw','#ffc56a',.3,emit=2.2);WIN=[]
for x in(-1.15,):
    box('wf',(1.0,.06,1.06),(x,-1.705,1.45),WH,A,.006)
    for dx in(-.24,.24):
        for dz in(-.25,.25):o=box('wg',(.42,.03,.44),(x+dx,-1.732,1.45+dz),WGL,A,0);WIN.append(o)
    box('wb',(1.05,.20,.16),(x,-1.82,.86),mat('fbx','#fff8ea',.5),A,.01);leaves('wbl',[((x+dx,-1.82,1.0),(.16,.09,.09)) for dx in(-.35,0,.35)],700,.030,('#3f9148','#5fae4a'),A,5);FLB=leaves('wbf',[((x+dx,-1.84,1.05),(.16,.09,.08)) for dx in(-.35,0,.35)],240,.030,('#ff3f74','#ffd23a'),A,6)
# --- pantiles: one mesh, four clays
def tiles():
    R=np.random.default_rng(3);V_=[];F_=[];M=[];nx,nd=7,3;cw,rl=.150,.178
    for s in(-1,1):
        for r in range(15):
            for c in range(29):
                x0=-2.18+c*cw+(0);d0=r*rl;j=R.normal(size=3)*.004;o=len(V_)
                for q in range(nd):
                    for k in range(nx):
                        u=k/(nx-1);d=d0+(rl+.045)*q/(nd-1);h=.012+.030*math.sin(pi*u)**1.0*(1 if u<1 else 1)+.030*q/(nd-1)+j[0]-.010*(u<.01)
                        V_.append((x0+(cw+.012)*u+j[1],s*(d*ct+h*st_),RZ-d*st_+h*ct))
                for k in range(nx):u=k/(nx-1);d=d0+rl+.045;V_.append((V_[o+(nd-1)*nx+k][0],s*(d*ct+.004*st_),RZ-d*st_+.004*ct))
                for q in range(nd):
                    for k in range(nx-1):F_.append((o+q*nx+k,o+q*nx+k+1,o+(q+1)*nx+k+1,o+(q+1)*nx+k));M.append(int(R.integers(0,5)) if k==0 and q==0 else M[-1])
    o=mesh('tiles',V_,F_,None,A)
    for i,c_ in enumerate(('#d9562a','#e2683a','#c84a24','#ea7a48','#d0542e')):o.data.materials.append(mat('clay%d'%i,c_,.75,bump=.35,scale=45,coat=.05))
    o.data.polygons.foreach_set('material_index',M);return o
tiles();[box('rs',(4.36,.04,2.66),(0,s*.95,RZ-.90),mat('felt','#4a2a1c',.95),A,0,(s*-TH+pi/2*0+ (pi/2 if s>0 else -pi/2)*1,0,0)) for s in(-1,1)] if 0 else None
mesh('rfb',[(x,y,z) for x in(-2.16,2.16) for y,z in((-1.99,2.50),(0,4.33),(1.99,2.50))],[(0,3,4,1),(1,4,5,2)],mat('felt','#4a2a1c',.95),A,False)
for i in range(13):o=grid('rt',lambda u,v:(-.18+.37*v,.105*math.cos(pi*u)*(1+.06*v),.085*math.sin(pi*u)*(1+.08*v)),12,3,mat('clay%d'%(i%5),'#d9562a'),A);o.location=(-2.0+i*.335,0,RZ+.005)
for s in(-1,1):box('bb',(.05,2.72,.16),(s*2.17,0,0),WH,A,.006) if 0 else None
for s in(-1,1):
    for q in(-1,1):box('brg',(.045,2.72,.17),(s*2.19,q*.985,RZ-.93),WH,A,.005,(-q*TH,0,0))
# gutter along the front
GUT=mat('gut','#fffaf0',.3,coat=.6);grid('gt',lambda u,v:(-2.2+4.4*v,-2.06-.075*math.cos(pi*u),2.545-.075*math.sin(pi*u)),12,2,GUT,A,None,False);[tube('ge',[(-2.2,-2.06+s*.075,2.547),(0,-2.06+s*.075,2.547),(2.2,-2.06+s*.075,2.547)],.009,GUT,A) for s in(-1,1)];tube('dpn',[(2.05,-2.06,2.48),(2.05,-1.9,2.35),(2.05,-1.78,2.2),(2.05,-1.76,0)],.035,GUT,A);SOI=mat('soil','#3a2416',.98,bump=1,scale=60)
GSO=grid('gs',lambda u,v:(-2.15+4.3*v,-2.06-.062*(2*u-1),2.535+.014*nz.noise(V((v*40,u*3,1)))),6,120,SOI,A,None,False)
# chimney + aerial
CHX=1.62;BRK=mat('brk_','#b5482f',.9,bump=.4,scale=30,c2='#9a3a26');MOR=mat('mor','#d9c8b4',.95)
box('chc',(.56,.46,1.66),(CHX,0,4.42),MOR,A,0);_r=random.Random(2)
for k in range(18):
    z=3.68+k*.085
    for f,(n_,w_,ax) in enumerate(((3,.187,'x'),(3,.153,'y'))):
        for i in range(-1,n_+1):
            a0=(i-(n_-1)/2+(.5 if k%2 else 0))*w_;lim=(n_*w_)/2;a_,b_=max(-lim,a0-w_/2+.006),min(lim,a0+w_/2-.006)
            if b_-a_<.02:continue
            for s in(-1,1):box('b',(b_-a_,.02,.072) if ax=='x' else (.02,b_-a_,.072),((CHX+(a_+b_)/2,s*.232,z) if ax=='x' else (CHX+s*.282,(a_+b_)/2,z)),mat('bk%d'%_r.randrange(4),('#b5482f','#a63f2a','#c45a3a','#99392a')[_r.randrange(4)],.9,bump=.4,scale=50),A,.004)
box('chs',(.72,.62,.09),(CHX,0,5.27),mat('slab','#cfc2b2',.9,bump=.3),A,.012);[lathe('pot',spl([(.085,0),(.095,.02),(.080,.06),(.072,.24),(.088,.27),(.088,.31),(.070,.31),(.066,.05)],3),mat('clay1','#e2683a'),(CHX+dx,0,5.31),A,32) for dx in(-.15,.15)]
AE=empty('ae',(1.27,-.10,0),A);tube('am',[(0,0,4.5),(0,0,5.4),(0,0,6.55)],.017,chrome,AE);tube('ab',[(-.10,0,6.42),(.4,0,6.42),(.98,0,6.42)],.011,chrome,AE);[tube('ar',[(-.05+.125*i,0,6.42-(.20-.012*i)),(-.05+.125*i,0,6.42),(-.05+.125*i,0,6.42+(.20-.012*i))],.0065,chrome,AE) for i in range(9)];[box('ac',(.10,.05,.03),(.02,0,z),chrome,AE,.004) for z in(4.75,5.15)]
# --- the deck
DKW=[wood_('dk%d'%i,c,1.3,.6,0,.1*i) for i,c in enumerate(('#c98a4a','#b97a3c','#d69a5a'))];DK=empty('deck',(0,0,0),A);DZ=4.47
for i in range(10):box('pl',(2.34+(.05 if i%3==0 else -.03 if i%3==1 else .01),.142,.035),(-.05+(.02 if i%2 else -.02),-.90+i*.155,DZ-.0175),DKW[i%3],DK,.005)
for x in(-1.05,.0,.95):box('jo',(.06,1.5,.09),(x,-.20,DZ-.08),DKW[1],DK,.004)
for x in(-1.05,.95):box('po',(.07,.07,DZ-.08-roofz(-.86)+.10),(x,-.86,(DZ-.08+roofz(-.86)+.0)/2),DKW[1],DK,.005)
# --- washing line: a broomstick at the other end, long johns and socks
WL=empty('wl',(0,0,0),A);tube('br',[(-1.16,-.10,4.3),(-1.16,-.10,5.3),(-1.16,-.10,6.30)],.016,wood_('brm','#d8a860',2,.5),WL);LX0,LX1,LZ=-1.16,1.27,6.24
def ly(x):u=(x-LX0)/(LX1-LX0);return LZ-.10*4*u*(1-u)
tube('ln',[(x,-.10,ly(x)) for x in np.linspace(LX0,LX1,9)],.0035,CRM,WL)
def cloth(P,c,x,s=1.0):
    e=empty('cl',(x,-.10,ly(x)),WL);m=mat('clt'+c,c,.95,sheen=.5,bump=.25,scale=260);N_=len(P);P=[(a*s,b*s) for a,b in P];a_=sum(P[i][0]*P[(i+1)%N_][1]-P[(i+1)%N_][0]*P[i][1] for i in range(N_));P=P if a_<0 else P[::-1];o=mesh('c',[(a,y,b) for y in(-.008,.008) for a,b in P],[tuple(range(N_)),tuple(range(N_,2*N_))[::-1]]+[(i,i+N_,(i+1)%N_+N_,(i+1)%N_) for i in range(N_)],m,e,False);return e
PEG=mat('peg','#e8b45a',.6)
def peg(e,x):box('pg',(.014,.03,.055),(x,0,.0),PEG,e,.003)
LJ=cloth([(-.17,0),(.17,0),(.185,-.22),(.19,-.60),(.10,-.60),(.035,-.25),(0,-.23),(-.035,-.25),(-.10,-.60),(-.19,-.60),(-.185,-.22)],'#e8342a',-.50,.86);peg(LJ,-.11);peg(LJ,.11);box('bf',(.10,.022,.13),(0,0,-.10),mat('ljb','#fff3da',.95),LJ,.006)
SK=[]
for x,c in((.10,'#ffd21f'),(.30,'#ffd21f'),(.60,'#1467c8'),(.80,'#1467c8')):e=cloth([(-.045,0),(.045,0),(.048,-.17),(.055,-.205),(.13,-.235),(.14,-.275),(.10,-.295),(.01,-.290),(-.045,-.25),(-.050,-.17)],c,x);peg(e,0);SK.append(e)
# --- deckchair (faces -y)
WDC=wood_('wdc','#e0b070',2.2,.45,.4)
SL=CubicSpline([0,.25,.5,.78,1],[(.60,1.02),(.34,.56),(.10,.305),(-.20,.295),(-.42,.42)])
def deckchair(par,png,loc,rz=0):
    e=empty('dc',loc,par);e.rotation_euler=(0,0,rz);m=img('cm_'+png,png+'.png',.92,sheen=.3)
    grid('sl',lambda u,v:((u-.5)*.52*(1-.02*math.sin(pi*v)),SL(v)[0]+.012*math.cos(2*pi*u)*math.sin(pi*v),SL(v)[1]-.018*math.cos((u-.5)*pi)*math.sin(pi*v)),16,60,m,e,lambda u,v:(u,v),False)
    for s in(-1,1):
        x=s*.285;tube('r1',[(x,.62,1.05),(x,.10,.52),(x,-.44,.0)],.017,WDC,e);tube('r2',[(x*.93,-.43,.44),(x*.93,.05,.22),(x*.93,.52,.0)],.017,WDC,e)
    for y,z in((.61,1.035),(-.43,.43),(-.40,.03),(.50,.02)):tube('rb',[(-.285,y,z),(0,y,z),(.285,y,z)],.016,WDC,e)
    return e
HX,MX=.44,-.52;CHH=deckchair(A,'canv_b',(HX,-.05,DZ),0);CHM=deckchair(A,'canv_r',(MX,-.05,DZ),0)
TAG=empty('tag',(0,-.155,.56),CHM);TAG.rotation_euler=(-.55,.05,0);box('tb',(.262,.006,.178),(0,.004,0),mat('tgb','#fff3d6',.9),TAG,.003);q=quad('tq',.256,.174,img('mtag','tag.png',.85),TAG);q.location=(0,-.0005,-.087);ball('tp',(.010,.008,.010),(0,-.005,.075),mat('pin','#1467c8',.2,coat=.8),TAG,16)
# --- GRANDAD
NAVY=knitm('navy',c='#1f3f9a');YELK=knitm('yelk',c='#ffbf12');TROU=mat('trou','#6a5a4a',.92,sheen=.3,bump=.3,scale=300)
def jumper(par,km):   # torso from the hip (z=0) to the neck, leans with its empty
    o=loftb('tr',[(-.06,.150,.120,0),(.04,.185,.145,0),(.20,.200,.150,-.01),(.36,.205,.135,0),(.45,.175,.110,.01),(.51,.100,.080,.01),(.54,.066,.064,.01)],km,par,.84,.03);kuv(o,15,9);o=lathe('ro',spl([(.072,-.02),(.082,.02),(.080,.06),(.064,.075)]),km,(0,.01,.53),par,40);o.data.uv_layers.new() if not o.data.uv_layers else 0;return o
def beanie(par,km):
    H=empty('bn',(0,-.004,.030),par);H.rotation_euler=(.16,0,0);hf=lambda u,v:(lambda a,r:(r*math.cos(a)*.92,r*math.sin(a)*1.06,.118*v))(2*pi*u,.101*(1-max(0,v-.05)**2.2)**.5 if v<.999 else 0);kuv(grid('hf',hf,72,30,km,H),8,2);br=lambda u,v:(lambda a,b:((.101+.013*math.cos(b))*math.cos(a)*.92,(.101+.013*math.cos(b))*math.sin(a)*1.06,.012+.032*math.sin(b)))(2*pi*u,2*pi*v);kuv(grid('hb',br,112,16,km,H),9,1);return H
def specs(hp):   # round glasses and bushy eyebrows: all we ever see of him over the paper
    lm=mat('lens','#a8c8e8',.04,coat=1,emit=.25);rm=mat('rimg','#2a2018',.3,coat=.6)
    for q in(-1,1):
        tube('gr',[(q*.040+.030*math.cos(a),.108,.016+.027*math.sin(a)) for a in np.linspace(0,2*pi,20)[:-1]],.0042,rm,hp,cyc=True);o=ball('gl',(.028,.004,.025),(q*.040,.105,.016),lm,hp,24);tube('gt',[(q*.070,.106,.018),(q*.090,.06,.016),(q*.088,.0,.008)],.0035,rm,hp)
        fur('brow',[((q*.040,.092,.052),(.026,.012,.009))],700,.030,(q*.8,.25,.15),furmat('brw','#e8e6ee','#ffffff'),hp,11+q,.45,.002,.5,None,.0009,.3)
    tube('gb',[(-.012,.110,.020),(0,.113,.025),(.012,.110,.020)],.004,rm,hp)
class Man:
    def __init__(s):
        P=s.P=empty('gd',(HX,-.05,DZ),A);T=s.T=empty('gt',(0,.10,.38),P);jumper(T,NAVY);s.H=head_(P,(0,0,0),('#d6d3da','#ffffff'),'dad');s.H.rotation_mode='ZXY';beanie(s.H,YELK);specs(s.H)
        s.A=[Arm(P,NAVY,.058,mitt(P,skin,NAVY)) for _ in(0,1)];s.L=[tube('lg',[(0,0,0)]*5,.078,TROU,P,rad=[1.05,1.05,1.0,.88,.80],res=10) for _ in(0,1)];s.S=[slip2(P,q) for q in(-1,1)]
        for o in s.S:o.scale=(1.12,)*3
    def sit(s,t=0,nod=0,yaw=0,wig=1,br=0,roll=0,dz=0):
        s.P.location=(HX,-.05,DZ);s.P.rotation_euler=(0,0,0);s.T.location=(0,.045,.41);s.T.rotation_euler=(-.50,0,0);s.T.scale=(1,.86,1);b=.004*math.sin(t*2.2);hd=V((0,.375+b,1.062));s.H.location=hd;s.H.rotation_euler=(-.10+nod,roll,pi+yaw)
        for q,a in zip((-1,1),s.A):a.set((q*.195,.260,.800),(q*.315,.05,.655),(q*.315,-.185,.84+b+dz))
        for i,(q,l) in enumerate(zip((-1,1),s.L)):
            k=V((q*.115,-.40,.575));an=V((q*.105,-.62,.125));w=(.35*max(0,math.sin(t*3.4)) if i else .0)*wig
            setpts(l,[(q*.085,.10,.40),(q*.10,-.17,.50),k,k.lerp(an,.55),an]);s.S[i].location=(q*.105,-.70,.012);s.S[i].rotation_euler=(-.25*w,0,q*.16)
    def stand(s,x,y,z,t=0,turn=0,H_=((-.22,.20,1.1),(.22,.2,1.1)),nod=0):   # turned away from us when turn=0
        s.P.location=(x,y,z);s.P.rotation_euler=(0,0,turn);s.T.location=(0,0,.90);s.T.scale=(1,1,1);s.T.rotation_euler=(0,0,0);s.H.location=(0,.01,1.62);s.H.rotation_euler=(nod,0,0)
        for q,a,h in zip((-1,1),s.A,H_):S0=V((q*.195,.0,1.34));h=V(h);e=S0.lerp(h,.5)+V((q*.10,-.06,-.10));a.set(S0,e,h)
        for i,(q,l) in enumerate(zip((-1,1),s.L)):setpts(l,[(q*.09,0,.92),(q*.095,0,.7),(q*.10,-.01,.48),(q*.10,0,.28),(q*.10,0,.10)]);s.S[i].location=(q*.10,.0,.0);s.S[i].rotation_euler=(0,0,pi)
GD=Man()
SPN=empty('spn',(0,0,0),GD.P);tube('sp',[(0,0,-.10),(0,0,.14)],.011,chrome,SPN);[tube('sj',[(0,0,.13),(q*.030,0,.155),(q*.026,0,.205)],.010,chrome,SPN) for q in(-1,1)]
# newspaper: a slightly bent V, the front page on our right
NP=empty('np',(0,-.215,.865),GD.P);PG=[]
def pagem(s,k,inner):
    png=('news_back' if s<0 else k) if not inner else ('news_back');m=img('pg_%s%d%d'%(k,s,inner),png+'.png',.9)
    def f(u,v):x=u*.335;return(s*x,.055*math.sin(u*pi*.5)**2+.014*math.sin(u*pi)+(.0016 if inner else 0),-.215+.435*v)
    o=grid('pg',f,16,4,m,NP,(lambda u,v:((u if s>0 else 1-u),v)) if not inner else (lambda u,v:((1-u if s>0 else u),v)),False);return o
for k in('news_win','news_apr'):PG.append((k,[pagem(s,k,i) for s in(-1,1) for i in(0,1)]))
def paper_(k,on=True):
    for q,os_ in PG:[setattr(o,'hide_render',not(on and q==k)) for o in os_]
# blanket over his knees, mug, lights: he is fine up there
TART=img('tartb','tartan.png',.95,sx=2.2,sy=2.2,sheen=.5)
BLK=grid('blk',lambda u,v:(lambda x,y,top:(x*1.02,y,top-.30*max(0,abs(x)-.19)**1.0*2.2+.010*math.sin(x*26+y*9)))((u-.5)*.62,.06-.60*v,float(np.interp(.06-.60*v,[-.56,-.50,-.40,-.17,.10],[.36,.55,.665,.60,.50]))-.0),40,30,TART,GD.P)
def mugm(par,loc,c,word=None):
    e=empty('mg',loc,par);m=mat('mg'+c,c,.15,coat=.9);lathe('m',spl([(0,0),(.038,0),(.042,.01),(.042,.092),(.0385,.094),(.0375,.02),(0,.015)],3),m,(0,0,0),e,40);lathe('t',[(0,.078),(.038,.078)],mat('teac','#a8541c',.06,coat=1),(0,0,0),e,32);tube('h',[(.040,0,.078),(.068,0,.078),(.072,0,.045),(.060,0,.02),(.040,0,.022)],.006,m,e);return e
MUG1=mugm(A,(HX+.42,-.55,DZ),'#1467c8');MUG2=mugm(A,(MX-.40,-.50,DZ),'#e5322c')
FOLD=empty('fold',(0,-.02,.335),CHM);FOLD.rotation_euler=(.06,0,.04)
for k in range(3):cush('fb',.40,.30,.038,(0,0,.02+.036*k),(0,0,0),.02,TART,FOLD,.006)
BULB=[];_c=('#ffd23a','#ff4f6a','#3ad0ff','#7ae05a','#ff9a2a');LTS=empty('lts',(0,0,0),A)
def string(p0,p1,sag,n):
    P=[V(p0).lerp(V(p1),i/(n*2))-V((0,0,sag*4*(i/(n*2))*(1-i/(n*2)))) for i in range(n*2+1)];tube('sw',[tuple(p) for p in P],.004,mat('swr','#1c4a2a',.8),LTS)
    for i in range(1,2*n,2):m=mat('blb%d'%(i//2%5),_c[i//2%5],.2,emit=5,coat=.5);m.cycles.emission_sampling='NONE';ball('bl',(.020,.020,.028),tuple(P[i]-V((0,0,.028))),m,LTS,14)
string((-1.22,-.985,DZ-.02),(-.06,-.985,DZ-.02),.12,7);string((-.06,-.985,DZ-.02),(1.12,-.985,DZ-.02),.12,7)
# --- ME, from behind, in the red chair: coral coat
CORA=mat('coral','#dc1c3a',.9,sheen=.6,bump=.25,scale=380);ME=empty('me',(MX,-.05,DZ),A);MT=empty('mt',(0,.050,.41),ME);MT.rotation_euler=(-.50,0,0);MT.scale=(1,.86,1)
loftb('mtr',[(-.06,.150,.120,0),(.04,.175,.135,0),(.20,.185,.14,-.01),(.34,.190,.125,0),(.43,.160,.105,.01),(.49,.095,.080,.01),(.52,.064,.062,.01)],CORA,MT,.84,.03);KCR=knitm('kcr',c='#fff3da');o=grid('sf',lambda u,v:((.074+.030*math.cos(2*pi*v))*math.cos(2*pi*u),(.074+.030*math.cos(2*pi*v))*math.sin(2*pi*u)+.01,.545+.036*math.sin(2*pi*v)),64,20,KCR,MT);kuv(o,10,3)
MH,_mh=head(ME,(0,.445,1.055),'#5a2a14','#b06a34','bun',7);MH.rotation_mode='ZXY';MAR=[Arm(ME,CORA,.052,mitt(ME,KCR,KCR,True)) for _ in(0,1)];MLG=[tube('mlg',[(q*.08,.10,.40),(q*.10,-.17,.50),(q*.11,-.40,.56),(q*.11,-.52,.33),(q*.10,-.60,.125)],.068,mat('jean','#3b62b0',.9,sheen=.3,bump=.3,scale=400),ME,rad=[1.05,1.05,1,.88,.8],res=10) for q in(-1,1)]
def mesit(t=0,yaw=0,nod=0,roll=0):
    MH.location=(0,.365+.003*math.sin(t*2.4),1.045);MH.rotation_euler=(-.06+nod,roll,pi+yaw)
    for q,a in zip((-1,1),MAR):a.set((q*.175,.255,.785),(q*.255,.05,.62),(q*.075,-.16,.74))
# ME in the garden from above
MG=empty('mg_',(-1.72,-2.95,0),A);loftb('mgt',[(.50,.24,.19,0),(.80,.20,.15,0),(1.05,.20,.145,0),(1.25,.205,.135,0),(1.36,.165,.105,0),(1.42,.09,.08,0)],CORA,MG,.84,.04);[tube('mgl',[(q*.09,0,.60),(q*.095,-.01,.35),(q*.10,0,.05)],.075,mat('jean','#3b62b0',.9,sheen=.3,bump=.3,scale=400),MG,rad=[1.1,.95,.9]) for q in(-1,1)];GH,_gh=head(MG,(0,0,1.60),'#5a2a14','#b06a34','bun',7);GH.rotation_mode='ZXY';GAR=[Arm(MG,CORA,.055,mitt(MG,skin,CORA)) for _ in(0,1)]
# --- bucket on a rope, on an arm that sticks out over the gutter
BX,BY=-1.08,-2.42;ARMB=empty('armb',(0,0,0),A);box('bm',(.07,1.75,.07),(BX,-1.60,DZ+.30),DKW[0],ARMB,.006);box('bm2',(.07,.07,.5),(BX,-.80,DZ+.15),DKW[1],ARMB,.006);tube('bs',[(BX,-.85,DZ),(BX,-1.2,DZ+.15),(BX,-1.5,DZ+.28)],.022,DKW[1],ARMB);PUL=lathe('pu',spl([(.055,-.016),(.040,0),(.055,.016)],4)+[(.0,.016)],IRN,(BX,BY,DZ+.235),ARMB,32);PUL.rotation_euler=(0,pi/2,0)
GAL=mat('galv','#aab4bc',.32,metal=.85,bump=.15,scale=30);BU=empty('bu',(BX,BY,3),A);lathe('bk',spl([(0,0),(.105,0),(.108,.01),(.150,.255),(.156,.262),(.156,.272),(.147,.268),(.104,.012),(0,.010)],3),GAL,(0,0,0),BU,56);tube('bh',[(-.152,0,.255),(-.150,0,.40),(0,0,.56),(.150,0,.40),(.152,0,.255)],.0065,IRN,BU);ROP=tube('rope',[(0,0,0),(0,0,1),(0,0,2)],.0085,mat('rop','#e8cf9a',.95,bump=.6,scale=200),A);ROP2=tube('rope2',[(0,0,0),(0,0,1),(0,0,2)],.0085,mat('rop','#e8cf9a'),A)
#FOOD
DIN={}
for k in('spring','summer','autumn','xmas'):p,f=plate(BU,0,0,k,4,1.16);p.location=(0,0,.262);DIN[k]=p
NAP=quad('nap',.20,.12,boxm('ging','tartan.png',None,.10,.10,.95),BU,True)
NAP.hide_render=True
def bucket(z,sw=0,kind=None):
    BU.location=(BX+.10*math.sin(sw),BY,z);BU.rotation_euler=(0,-sw*.6,sw*1.2);top=V((BX,BY,DZ+.20));h=V(BU.location)+V((0,0,.56));setpts(ROP,[h,h.lerp(top,.5),top]);setpts(ROP2,[(BX,BY+.055,DZ+.25),(BX+.10,-1.5,DZ+.34),(BX+.30,-.55,DZ+.40)])
    for k,p in DIN.items():tree(p,k==kind)
# --- the ladder: yellow, his
LYEL=mat('lyel','#ffc60a',.35,coat=.5,bump=.10,scale=30);LD=empty('ld',(0,0,0),A);LL=5.5;LW=.44
for s in(-1,1):box('lr',(.045,.075,LL),(s*LW/2,0,LL/2),LYEL,LD,.008)
RUN=[.30+.305*i for i in range(17)]
for z in RUN:tube('ru',[(-LW/2,0,z),(0,0,z),(LW/2,0,z)],.0175,LYEL,LD)
box('lbb',(.66,.014,.160),(0,-.050,2.285),WH,LD,.004);q=quad('lbq',.640,.1351,img('mlab','lab.png',.8),LD);q.location=(0,-.0582,2.285-.0676)
LANG_=math.atan2(2.18,5.05);HLX,GLX=-.04,-3.80
LSN=empty('lsn',(0,0,0),LD);[cush('ls',.38,.050,.030,(0,-.0,z+.028),(0,0,0),m=mat('snow','#f6faff',.8,sss=.2,bump=.3,scale=30),p=LSN,puff=.004) for z in RUN]
def ladder(x,y=-3.18,z=0,lean=LANG_,roll=0,rz=0):LD.location=(x,y,z);LD.rotation_euler=(-lean,roll,rz)
# --- roses up the ladder
def rosemesh(c):
    m=mat('ros'+c,c,.5,sss=.15,sheen=.3);vs=[];fs=[]
    for ly,(n,R_,h,op) in enumerate(((3,.10,1.0,.15),(4,.22,.98,.30),(5,.40,.86,.55),(5,.60,.66,.9),(6,.80,.42,1.25))):
        for k in range(n):
            a=2*pi*k/n+ly*.7;o=len(vs);nu,nv=6,5
            for j in range(nv+1):
                for i in range(nu+1):
                    u=i/nu-.5;v=j/nv;w=(1.5*2*pi/n/2)*(.45+.55*math.sin(pi*min(1,.25+.6*v)));b=a+u*2*w*.9;r=R_*(.25+.75*v**.7)+.16*op*max(0,v-.7)*2;z=h*v**.8*.9-.25*op*max(0,v-.75)**1.5*4-.10*abs(u)*v;vs.append((r*math.cos(b),r*math.sin(b),z-.2))
            fs+=[(o+j*(nu+1)+i,o+j*(nu+1)+i+1,o+(j+1)*(nu+1)+i+1,o+(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]
    me=bpy.data.meshes.new('ro');me.from_pydata(vs,[],fs);me.polygons.foreach_set('use_smooth',[True]*len(fs));me.materials.append(m);return me
RM=[rosemesh(c) for c in('#f0184e','#ff4f86','#e01040')];RS=empty('rs',(0,0,0),LD);RST=empty('rst',(0,0,0),LD);ROS=[];_r=random.Random(5);_P=[]
for s in(-1,1):
    for w in(0,1):
        P=[(s*(LW/2)+.075*math.cos(z*2.6+w*2.4+s),-.02-.065*math.sin(z*2.6+w*2.4+s),z) for z in np.linspace(.0,3.9-.5*w,22)];tube('rst',P,.0095,mat('rstm','#5a6a2a',.8),RST,rad=list(np.linspace(1.3,.5,22)))
        for z in np.linspace(.2,3.8-.5*w,34):_P.append((s*(LW/2)+.075*math.cos(z*2.6+w*2.4+s)+_r.gauss(0,.07),-.07-.065*math.sin(z*2.6+w*2.4+s)+_r.gauss(0,.05),z))
_P=[p for p in _P if not(2.08<p[2]<2.50)]
for i in range(96):
    x,y,z=_P[_r.randrange(len(_P))];o=bpy.data.objects.new('ro',RM[i%3]);link(o,RS);k=.050*_r.uniform(.75,1.25);o.scale=(k,)*3;o.location=(x+_r.gauss(0,.05),y-.035+_r.gauss(0,.03),z+_r.gauss(0,.05));o.rotation_euler=(1.1+_r.gauss(0,.4),_r.gauss(0,.5),_r.uniform(0,6));ROS.append((o,k,z))
RLF=leaves('rlf',[((x,y,z),(.075,.050,.085)) for x,y,z in _P],3600,.030,('#3f8f3a','#2f7a34','#5aa84a'),RS,7)
# --- hedges, my shed, garden
HGC=('#3f9a3c','#2f8234','#57b04a','#276e2c')
def hedge(x0,x1,y0,y1,h,n,seed):box('hi',(x1-x0-.10,y1-y0-.10,h-.06),((x0+x1)/2,(y0+y1)/2,h/2-.03),mat('hgi','#2a7a2c',1),A,.05);R=np.random.default_rng(seed);E=[((R.uniform(x0+.08,x1-.08),R.uniform(y0+.08,y1-.08),h-.10-(R.uniform(0,h-.25) if k_%2 else 0)),(.22,.22,.15)) for k_ in range(1000)];leaves('hedge',E,n,.036,HGC,A,seed)
hedge(-2.98,-2.58,-4.3,2.2,1.30,26000,2);hedge(-7.0,3.2,-4.95,-4.55,1.25,90000,3)
SHD=wood_('shd','#1f6a5a',1.1,.6,.1,pi/2,.7);[box('sb',(.19,.05,2.75),(-5.45+.2*i,-2.02+.008*(i%2),1.375),SHD,A,.006) for i in range(13)];box('sb2',(2.5,2.2,2.7),(-4.25,-.90,1.35),mat('shd2','#17544a',.8),A,0);SRF=box('srf',(3.0,2.9,.07),(-4.25,-.95,2.86),mat('srfm','#4a3a44',.9,bump=.4,scale=30),A,.01,(.10,0,0));box('sw',(.62,.04,.62),(-4.95,-2.06,1.65),WH,A,.006);box('swg',(.52,.03,.52),(-4.95,-2.075,1.65),WGL,A,0);[box('swb',s_,(-4.95,-2.095,1.65),WH,A,0) for s_ in((.03,.02,.54),(.54,.02,.03))]
GRM=mat('grm','#5f9a3c',.95,bump=.6,scale=1.6,c2='#7cb44a');GRD=quad('grd',90,90,GRM,A,True);GRD.location=(0,0,-.002)
def gblades(n,x0,x1,y0,y1,h0,h1,m,seed,wd):
    r=np.random.default_rng(seed);x=r.uniform(x0,x1,n);y=r.uniform(y0,y1,n);h=r.uniform(h0,h1,n);a=r.uniform(0,6.28,n);b=h*r.uniform(.2,.85,n);X=np.zeros((n,4,3))
    for k in range(4):u=k/3;X[:,k]=np.stack([x+np.cos(a)*b*u*u,y+np.sin(a)*b*u*u,h*u*(1-.25*u*b/h)],1)
    return strandsob(X,wd*np.array([1,.95,.7,.15]),m,A)
GRS=[gblades(60000,-7,3.2,-4.5,-1.7,.05,.11,furmat('gb1','#2f6a22','#8fca4a',.75),1,.0036),gblades(30000,-7,7,-16,-5,.06,.14,furmat('gb2','#3a7428','#9ad054',.75),2,.006)]
for i in range(9):o=ball('stp',(.20,.15,.03),(-3.45-.40*i+.05*math.sin(i*3),-3.35-.12*math.sin(i*1.3),.005),mat('stp','#c9bfae',.9,bump=.3),A,24)
BSH=leaves('bsh',[((x,y,.35*s),(.5*s,.45*s,.42*s)) for x,y,s in((-6.6,-3.9,.8),(2.9,-3.5,.9),(-7.2,-7.5,1.3),(1.0,-8,1.6),(-2,-10,2.0),(4.5,-9,2),(-8,-6,1.8))],9000,.06,HGC,A,9)
# garden bench with the ringing phone
BNC=empty('bnc',(-3.35,-3.55,0),A);[box('bp',(.9,.10,.03),(0,-.12+.12*i,.45),DKW[2],BNC,.006) for i in range(3)];[box('bl',(.06,.30,.44),(s*.38,0,.22),DKW[1],BNC,.006) for s in(-1,1)]
PH2,SCR2=phone(['r0'],BNC);PH2.location=(.06,-.02,.466);PH2.rotation_euler=(0,0,.25);[setattr(o.data.materials[0],'name','r0b') for o in []]
# --- SNOW
SNO=mat('snow','#f6faff',.8,sss=.2,bump=.3,scale=30);SNW=empty('snw',(0,0,0),A)
def snowslope(s):
    def f(u,v):
        x=-2.24+4.48*u;d=.0+2.78*v;h=.075+.030*nz.noise(V((x*1.7,d*1.9,s*3)))+.012*nz.noise(V((x*7,d*7,s)))
        e_=(.60+.10*nz.noise(V((x*1.3,s*2,5)))+.05*nz.noise(V((x*4.5,s,7)))) if s<0 else .97
        d=2.75*v*e_;q=max(0,(v-.90)/.10);h=h*max(0,1-q*q)**.5+.032-.035*q
        if u<.01 or u>.99:h=.0
        return(x,s*(d*ct+h*st_),RZ-d*st_+h*ct+.02)
    return grid('sr',f,150,70,SNO,SNW,None,False)
snowslope(-1);snowslope(1);cush('sc',.74,.64,.085,(CHX,0,5.345),m=SNO,p=SNW,puff=.02);GSN=quad('gsn',90,90,SNO,SNW,True);GSN.location=(0,0,.012)
grid('gsb',lambda u,v:(-7.2+10.6*u,-4.5+2.8*v,.03+.05*(1+nz.noise(V((u*16,v*5,2))))),160,50,SNO,SNW,None,False)
cush('h1',.46,6.6,.16,(-2.78,-1.05,1.33),m=SNO,p=SNW,puff=.03);cush('h2',10.3,.46,.16,(-1.9,-4.75,1.28),m=SNO,p=SNW,puff=.03);o=cush('h3',3.02,2.9,.14,(-4.25,-.95,2.95),(.10,0,0),m=SNO,p=SNW,puff=.02)
cush('h4',1.06,.20,.10,(-1.15,-1.82,1.02),m=SNO,p=SNW,puff=.02);CSN=cush('ct',.56,.045,.040,(MX,.565,DZ+1.075),m=SNO,p=SNW,puff=.008)
for k in range(2):cush('dks',(1.0,.5)[k],.22,.05,((-.2,.9)[k],.48,DZ+.01),m=SNO,p=SNW,puff=.02)
[cush('bns',2.4,.05,.035,(-.05,-.965,DZ+.012),m=SNO,p=SNW,puff=.008)]
ICI=mat('ici','#dff2ff',.08,coat=1,emit=.15);_r=random.Random(8)
for i in range(30):x=-2.15+i*.147;h=_r.uniform(.04,.16);lathe('ic',[(0,-h),(.006,-h*.5),(.013,0)],ICI,(x,-2.15,2.50),SNW,10)
# --- tomatoes in the gutter
TMS=[];TMV=mat('tmv','#5a9a3a',.7);TMR=mat('tmr','#ee2a18',.12,coat=.9);_r=random.Random(3)
for i in range(6):
    x=-.98+.42*i;e=empty('tm',(x,-2.06,2.535),A);h=_r.uniform(.52,.66);tube('cn',[(.01,.01,0),(.012,.01,h+.05)],.006,PEG,e);tube('st',[(0,0,0),(.02,0,h*.5),(0,0,h)],.009,TMV,e);leaves('tl%d'%i,[((.06*math.cos(k*2.2),.06*math.sin(k*2.2)-.02,h*(.25+.14*k)),(.085,.075,.060)) for k in range(6)],420,.034,('#4f9a3a','#3c8430','#6cb44a'),e,i+20);B_s=[]
    for k in range(7):a=k*2.4+i;z=h*(.22+.095*k);p=(.085*math.cos(a),-.060-.035*abs(math.sin(a)),z);o=ball('tb',(.033,.033,.030),p,TMR,e,24);B_s.append((o,1+_r.uniform(-.2,.2)));tube('tc',[p,(p[0]*.5,p[1]*.5,z+.05),(0,0,z+.06)],.003,TMV,e)
    TMS.append((e,B_s))
STK=empty('stk',(.10,-2.13,2.53),A);box('sk',(.02,.008,.30),(0,.006,.10),PEG,STK,.002);q=quad('sq',.24,.1286,img('mstk','stake.png',.8),STK);q.location=(0,-.006,.13);box('sqb',(.24,.006,.1286),(0,0,.1943),WH,STK,0)
def toms(k,on=True):
    for i,(e,b) in enumerate(TMS):
        g=min(1,max(.001,k*1.5-.09*i));g=1-(1-g)**3;tree(e,on);e.scale=(.35+.65*g,.35+.65*g,max(.02,g))
        for j,(o,s) in enumerate(b):u=sm((k-.52-.030*j-.02*i)/.16);o.scale=(max(.01,s*u*(1+.25*math.sin(u*pi))),)*3
    tree(STK,on)
# --- the telly on a crate at the front edge, screen towards him
TV=empty('tv',(-.085,-.66,DZ),A);TV.scale=(1.32,)*3;[box('cr',(.50,.34,.06),(0,0,.04+.085*i),DKW[i%3],TV,.006) for i in range(3)];TVO=mat('tvo','#ff6a1f',.25,coat=.8);box('tb',(.52,.34,.42),(0,0,.49),TVO,TV,.05);box('ts',(.37,.02,.31),(.045,.166,.50),IRN,TV,.03);TVS=quad('tq',.335,.2513,img('mtv','tv.png',.2),TV);TVS.location=(.045,.1785,.375);TVS.rotation_euler=(0,0,pi);_m=screenm('tv.png',2.2);TVS.data.materials[0]=_m;[lathe('kn',spl([(0,.02),(.020,.018),(.024,0)]),chrome,(-.195,.170,z),TV,20).__setattr__('rotation_euler',(-pi/2,0,0)) for z in(.58,.50)]
tube('cb',[(0,-.17,.45),(.1,-.24,.3),(.5,-.20,.02),(1.0,.2,.02),(1.32,.60,.10),(1.31,.64,.9),(1.31,.64,1.9)],.008,IRN,TV)
TVL=area('tvl',(0,-.45,DZ+.55),(.3,.5,DZ+.9),1,.4,'#8ec8ff')
# --- painted world, in front and behind
BD_M=mat('bdm','#000000',1);N_,L__=nodes(BD_M);BT_=N_.new('ShaderNodeTexImage');BT_.extension='EXTEND';EM_=N_.new('ShaderNodeEmission');L__.new(BT_.outputs[0],EM_.inputs[0]);L__.new(EM_.outputs[0],next(q for q in N_ if q.type=='OUTPUT_MATERIAL').inputs[0]);BDS=[];BW=46;BH=BW*VV.VH/VV.VW
for s in(-1,1):q=quad('bdq',BW,BH,BD_M,A);q.location=(0,s*44,3.2-(1-VV.HZ/VV.VH)*BH);q.rotation_euler=(0,0,0 if s>0 else pi);BDS.append(q);[setattr(q,a_,False) for a_ in('visible_diffuse','visible_glossy','visible_shadow')]
_k=0;_last=None
def world_view(key,**kw):
    global _k,_last
    if key==_last:return
    p=VV.view(**kw);l_=p.mean(2,keepdims=True);p=np.clip(l_+(p-l_)*(1.25 if key=='oct' else 1.55),0,None)*1.02;node=BT_;o=node.image;_k+=1;im=bpy.data.images.new('v%d'%_k,VV.VW,VV.VH,float_buffer=True);im.pixels.foreach_set(np.concatenate([p[::-1],np.ones((VV.VH,VV.VW,1),'f4')],2).astype('f4').reshape(-1));im.update();node.image=im;_last=key
    if o:bpy.data.images.remove(o)
# --- my mittens on the rungs
CLM=[mitt(A,KCR,CORA,True) for _ in(0,1)];[kuv(o,1,1) for o in []]
MSL=[tube('msl',[(0,0,0),(0,0,-.1),(0,0,-.2),(0,0,-.4)],.050,CORA,A,rad=[.9,1,1.1,1.2]) for _ in(0,1)]
# ================================================================== P phones
CP=setcol('P');PP=empty('P_',(60,0,0));KBL=knitm('kbl',c='#7ad0c0')
o=grid('pbl',lambda u,v:(-1+2*u,-1+2*v,-.012+.010*nz.noise(V((u*7,v*7,1)))),60,60,KBL,PP,None,False);kuv(o,34,34)
PH,SCR=phone(KEYS+['r0','l0','l1'],PP);PH.location=(0,0,.004)
MUGP=mugm(PP,(.115,.115,.0),'#ffc60a');RSP=empty('rsp',(0,0,0),PP)
for x,y,k in((-.090,-.060,.030),(-.105,.0,.024)):o=bpy.data.objects.new('ro',RM[0]);link(o,RSP);o.scale=(k,)*3;o.location=(x,y,.018);o.rotation_euler=(.3,.2,k*60)
leaves('rpl',[((-.10,-.03,.012),(.045,.07,.008))],26,.022,('#3f8f3a','#2f7a34'),RSP,3)
col=CA
