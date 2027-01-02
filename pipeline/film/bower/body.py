exec(open("keys.py").read())
# ================================================================== THE BOWERBIRD (metres, ground z=0, camera looks to +y). One garden along x: WINDOW x=-12 | LINE x=0 | TABLE x=8 | BOWER x=16 | HALLWAY x=26 | phone x=100
#HELP
#FUR
#KNIT
#LIGHT
#MITT
F3=area('fill3',(0,0,1),(0,0,0),1,1.5,'#ffffff')
#SDF
skin=mat('skin','#c98a5e',.5)
#ARM
BHR=furmat('bhr','#4a2410','#a8662e',.5);DHR=furmat('dhr','#1c120c','#5a3a20',.5)
#HEADS
def cuffs(g,ax,zz,sl,cu,tilt=0):   # a bare arm in summer, with a string of yellow beads
    grid('sv',lambda u,v:(ax+.50*v,(.0215+.016*v)*math.cos(2*pi*u),zz+(.0205+.018*v)*math.sin(2*pi*u)),40,24,skin,g);bd=mat('bead','#ffc21a',.25,coat=.7)
    for k in range(15):a=2*pi*k/15;ball('bd',.0052,(ax+.030,.0245*math.cos(a),zz+.0240*math.sin(a)),bd,g,14)
#HAND
#FEATH
#BIRD
pal=lambda cs:np.array([lin(c)[:3] for c in cs])
LM=mat('leafm','#ffffff',.55);_N,_L=nodes(LM);_a=_N.new('ShaderNodeAttribute');_a.attribute_name='lc';_L.new(_a.outputs['Color'],B_(LM,'Base Color'));_L.new(_a.outputs['Color'],B_(LM,'Emission Color'));B_(LM,'Emission Strength').default_value=.05
def cmesh(n,v,f,c,parent,m=None):   # mesh with one colour per vertex
    me=bpy.data.meshes.new(n);v=np.asarray(v,'f4');f=np.asarray(f,'i4');k=f.shape[1];me.vertices.add(len(v));me.loops.add(f.size);me.polygons.add(len(f));me.vertices.foreach_set('co',v.reshape(-1));me.loops.foreach_set('vertex_index',f.reshape(-1));me.polygons.foreach_set('loop_start',np.arange(len(f))*k);a=me.attributes.new('lc','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([c,np.ones((len(v),1))],1).astype('f4').reshape(-1));me.update(calc_edges=True);return link(bpy.data.objects.new(n,me),parent,m or LM)
def blades(cx,cy,w,d,n,h,parent,seed=1,wd=.0035,cols=('#8fae2e','#b4b83a','#6f9a2a','#d2bf52','#a2b834'),keep=None):
    R=np.random.default_rng(seed);x=cx+w*(R.random(n)-.5);y=cy+d*(R.random(n)-.5)
    if keep is not None:k=keep(x,y);x,y=x[k],y[k];n=len(x)
    H=h*R.uniform(.45,1.25,n);a=R.uniform(0,2*pi,n);l=R.uniform(.1,.75,n)*H;t=R.uniform(0,2*pi,n);s=np.stack([np.cos(t),np.sin(t),0*t],1)*(wd*R.uniform(.6,1.4,n))[:,None];o=np.stack([x,y,0*x],1);b=np.stack([np.cos(a)*l,np.sin(a)*l,0*l],1);z=np.array((0,0,1.))
    v=np.stack([o-s,o+s,o+b*.35+z*(H*.6)[:,None]+s*.7,o+b*.35+z*(H*.6)[:,None]-s*.7,o+b+z*H[:,None]],1).reshape(-1,3);i=np.arange(n)*5;f=np.concatenate([np.stack([i,i+1,i+2],1),np.stack([i,i+2,i+3],1),np.stack([i+3,i+2,i+4],1)]);c=np.repeat(pal(cols)[R.integers(0,len(cols),n)]*R.uniform(.75,1.15,n)[:,None],5,0);c[0::5]*=.55;c[1::5]*=.55;return cmesh('grs',v,f,c,parent)
CA=setcol('A');A=empty('A')
# ---- backdrops, ground
SKY={}
for k_,e_ in(('day',1.0),('dusk',.95),('ngt',.8)):
    m_=imgmat('sk'+k_,I(f'bd_{k_}.png'),e_,1);m_.cycles.emission_sampling='NONE';SKY[k_]=grid('sk',lambda u,v:(-22+64*u,12,-5.9+17*v),1,1,m_,A,lambda u,v:((-22+64*u+4)/24,v),False)
box('gr',(70,26,.2),(10,2,-.105),mat('dirt','#a89a42',.95,bump=.8,scale=14,c2='#7f9034'),A,0)
blades(0,1.2,6,7,52000,.075,A,1,.005);blades(8,1.2,6,7,52000,.075,A,2,.005);blades(26,-1.0,7,9,60000,.075,A,3,.005,keep=lambda x,y:(np.abs(x-26)>.60)|(y<-4.2)|(y>1.2))
SHEDX=16;blades(16,-.05,2.6,2.4,26000,.045,A,4,.0022,keep=lambda x,y:((x-16)/.30)**2+((y+.16)/.34)**2>1)
# ---- gum trees: pale leaning trunks, hanging leaves
GUM=mat('gum','#f2dcc0',.7,bump=.25,scale=7,c2='#c9a684')
def gum(x,y,h,seed):
    R=random.Random(seed);e=empty('gum',(x,y,0),A);l=R.uniform(-.5,.5);tube('tr',[(0,0,-.1),(l*.15,0,h*.25),(l*.5,0,h*.5),(l*.7,0,h*.72)],.11,GUM,e,rad=[1.4,1.0,.8,.55]);E_=[]
    for k in range(17):p=(l*.7+R.gauss(0,.85),R.uniform(-.6,.6),h*R.uniform(.72,1.18));tube('br',[(l*.45,0,h*.45),(l*.6+.3*(p[0]-l*.6),p[1]*.4,h*.68),p],.045,GUM,e,rad=[1.1,.8,.3]);E_.append((p,(R.uniform(.30,.52),R.uniform(.3,.5),R.uniform(.24,.46))))
    leaves('gl',E_,8000,.050,('#8fa84a','#a9bb58','#7d943a','#c4c268'),e,seed);return e
for x,y,h,s in((-2.6,7.5,4.3,1),(2.3,8.6,4.8,2),(5.6,8.2,4.4,3),(10.4,7.6,4.6,4),(23.4,6.5,4.8,5),(28.8,7.0,5.0,6),(26.3,9.0,4.4,7),(-13.4,6,4.4,8),(-10.6,7.5,4.8,9)):gum(x,y,h,s)
# ---- the house: yellow weatherboards, a coral door; the red iron shed
white=mat('wpaint','#fbf3e4',.45,coat=.2)
def boards(x0,x1,y,h,c,par):
    m=mat('wb'+c,c,.6,bump=.1,scale=30);n=int(h/.17)
    for k in range(n):o=box('wb',(x1-x0,.022,.185),((x0+x1)/2,y,.09+k*.17),m,par,0);o.rotation_euler=(.07,0,0)
HO=empty('hou',(0,0,0),A);boards(-4.0,-.62,6.0,3.2,'#ffc63a',HO);box('hp',(.12,.12,3.3),(-.62,5.97,1.65),white,HO,.01);box('wf',(.95,.06,1.25),(-1.75,5.93,1.55),white,HO,.01);box('wg',(.78,.05,1.08),(-1.75,5.905,1.55),mat('pane','#f8e2b0',.1,coat=1),HO,.004);box('ro',(3.9,1.0,.10),(-2.2,5.7,3.22),mat('iron','#d8482a',.45,metal=.2),HO,.01)
boards(4.2,7.1,6.0,3.2,'#ffc63a',HO);box('hp',(.12,.12,3.3),(7.1,5.97,1.65),white,HO,.01);box('ro',(3.4,1.0,.10),(5.7,5.7,3.22),mat('iron','#d8482a',.45,metal=.2),HO,.01);box('do',(.9,.06,2.05),(6.2,5.93,1.02),mat('door','#ff7a4a',.8),HO,.01)
SHED=grid('shed',lambda u,v:(SHEDX-2.2+4.4*u,1.05+.018*math.sin(u*4.4/.076*2*pi),-.02+2.4*v),760,1,mat('shedm','#d9472b',.45,metal=.15,bump=.1,scale=9,c2='#b83a22'),A)
# ================================================================== BLUE: nothing else in this garden is blue
BL=mat('bl','#1458e8',.28,coat=.5);BL2=mat('bl2','#2f86ff',.35,coat=.4);BLD=mat('bld','#0c34b0',.35,coat=.4);spr=mat('spr','#cfd2d8',.2,metal=1)
def peg(par,m=BL,loc=(0,0,0),rot=(0,0,0)):   # along z, jaws down; origin = the spring
    e=empty('peg',loc,par);e.rotation_euler=rot
    for q in(-1,1):o=box('ph',(.0105,.0058,.074),(0,q*.0052,.0),m,e,.0016);o.rotation_euler=(q*.055,0,0)
    tube('ps',[(-.0062+.0031*k/3,.0052*math.cos(k*pi/2)*1.5,.0052*math.sin(k*pi/2)*1.5+.006) for k in range(13)],.0011,spr,e);return e
def flip(par,m=BL,loc=(0,0,0),rot=(0,0,0)):   # toes to -y, .25 long
    e=empty('flip',loc,par);e.rotation_euler=rot;O=[];T=smoothT([(-.125,.018),(-.105,.044),(-.060,.050),(0,.040),(.050,.034),(.095,.036),(.118,.024),(.125,.004)],5);O=[(w,y) for y,w in T]+[(-w*.92,y) for y,w in T[::-1]];n=len(O)
    for z0,z1,mm,s in((0,.010,BLD,1),(.010,.018,m,1)):mesh('so',[(x*s,y,z) for z in(z0,z1) for x,y in O],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mm,e,False)
    for q in(-1,1):tube('st',[(0,-.072,.018),(q*.010,-.060,.034),(q*.032,-.015,.046),(q*.039,.025,.016)],.0048,BL2,e)
    return e
def brush(par,m,loc=(0,0,0),rot=(0,0,0)):   # along z, origin = bottom
    e=empty('brush',loc,par);e.rotation_euler=rot;tube('bh',[(0,0,0),(0,0,.05),(0,.003,.10),(0,0,.145),(0,0,.178)],.0048,m,e,rad=[1.1,1.25,1.0,.62,1.05]);box('bb',(.011,.006,.028),(0,0,.172),m,e,.002)
    for i in range(3):
        for j in range(6):tube('br',[(-.0035+.0035*i,.002,.161+.0044*j),(-.0035+.0035*i,.0135,.161+.0044*j)],.0016,mat('bris','#fffdf6' if (j%5) else '#ffd6c0',.6),e)
    return e
def envel(par,loc=(0,0,0),rot=(0,0,0)):   # .17 x .12, origin = middle of the top edge, writing to -y
    e=empty('env',loc,par);e.rotation_euler=rot;box('eb',(.17,.0026,.121),(0,0,-.0605),BL,e,.0008)
    for y,p,rz in((-.0016,'env_f.png',0),(.0016,'env_b.png',pi)):q=quad('eq',.169,.120,bpy.data.materials.get('em'+p) or img('em'+p,p,.7),e);q.location=(0,y,-.1205);q.rotation_euler=(0,0,rz)
    return e
def cap_(par,loc,m=BL2,r=.016):o=lathe('cap',[(0,.011),(r*.9,.011),(r,.009),(r,0),(r*.9,0),(r*.88,.008),(0,.008)],m,loc,par,28);return o
def spoon(par,loc,rz,m=BL2):
    e=empty('sp',loc,par);e.rotation_euler=(0,0,rz);tube('sh',[(0,.02,.006),(0,.06,.010),(0,.11,.006)],.0036,m,e);ball('sb',(.014,.021,.005),(0,0,.005),m,e,24);return e
def pen(par,loc,rz):e=empty('pen',loc,par);e.rotation_euler=(0,0,rz);tube('pn',[(0,0,.005),(0,.12,.005)],.0045,BL,e);tube('pc',[(0,.075,.005),(0,.136,.005)],.0056,BLD,e);tube('pt',[(0,-.012,.005),(0,0,.005)],.0025,spr,e,rad=[.2,1]);return e
def button(par,loc,r=.013):e=empty('bt',loc,par);lathe('b',[(0,.004),(r*.7,.004),(r*.8,.006),(r,.005),(r,.0)],BL,(0,0,0),e,28);[ball('h',(.0016,.0016,.0006),(a*.0035,b*.0035,.0042),mat('hol','#061a5a',.9),e,8) for a in(-1,1) for b in(-1,1)];return e
def shades(par,loc,rz):
    e=empty('sg',loc,par);e.rotation_euler=(0,0,rz);gl=mat('sgl','#06112e',.05,coat=1)
    for q in(-1,1):tube('r',[(q*.030+.026*math.cos(a),0,.024+.021*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]],.0042,BL,e,cyc=True);ball('g',(.025,.002,.020),(q*.030,0,.024),gl,e,20);tube('t',[(q*.056,0,.030),(q*.058,.05,.024),(q*.054,.10,.004)],.0034,BL,e)
    tube('n',[(-.006,0,.028),(0,-.002,.031),(.006,0,.028)],.004,BL,e);return e
def car(par,loc,rz):
    e=empty('car',loc,par);e.rotation_euler=(0,0,rz);box('c1',(.030,.066,.013),(0,0,.013),BL,e,.004);box('c2',(.025,.034,.012),(0,.003,.024),BL2,e,.004);[lathe('w',[(0,0),(.0075,0),(.0075,.006),(0,.006)],blk,(0,0,0),e,18).__setattr__('matrix_local',Matrix.Translation((q*.018-.003,y,.0075))@Matrix.Rotation(pi/2,4,'Y')) for q in(-1,1) for y in(-.020,.020)];return e
# ================================================================== the hallway of sticks, in any size
class Sticks:
    def __init__(s,par,loc,S_,n,r,seed=1,gap=.070,H=.34,L=.27,cols=('#8a5a30','#a8743e','#6a4424','#c08a50','#7a4e2a')):
        R=np.random.default_rng(seed);K=8;M=5;s.n=n;q=np.where(np.arange(n)%2,1,-1);y=(R.random(n)-.5)*L;x0=gap+R.uniform(0,.052,n);h=H*R.uniform(.62,1.10,n);cu=R.uniform(.02,.095,n);tw=R.normal(0,.045,n);ph=R.uniform(0,6,n);u=np.linspace(0,1,K)
        C=np.stack([q[:,None]*(x0[:,None]+.020*np.sin(pi*u)-cu[:,None]*u**2.2*1.15+.004*np.sin(u*9+ph[:,None])),y[:,None]+tw[:,None]*u+.005*np.sin(u*7+ph[:,None]),h[:,None]*u-.004],-1);rr=r*R.uniform(.6,1.35,n)[:,None]*(1-.62*u)
        a=2*pi*np.arange(M)/M;V_=C[:,:,None]+rr[:,:,None,None]*np.stack([np.cos(a),np.sin(a),0*a],-1)[None,None];s.B=C[:,:1,None]*S_;s.V=V_*S_;i=np.arange(n)[:,None,None]*K*M;k=np.arange(K-1)[None,:,None]*M;m=np.arange(M)[None,None];f=np.stack([i+k+m,i+k+(m+1)%M,i+k+M+(m+1)%M,i+k+M+m],-1).reshape(-1,4)
        c=np.repeat(pal(cols)[R.integers(0,len(cols),n)]*R.uniform(.75,1.2,n)[:,None],K*M,0);s.o=cmesh('stk',s.V.reshape(-1,3),f,c,par);s.o.location=loc;s.tr=np.clip(np.abs(y)/L*.5+R.random(n)*.75,0,1);s.C=C*S_;s.key=None
    def set(s,k):   # 0 = nothing, 1 = the whole hallway; every stick grows out of the ground at its own moment
        if k==s.key:return
        s.key=k;g=np.clip((k*1.25-s.tr)/.22,0,1);g=g*g*(3-2*g);s.o.data.vertices.foreach_set('co',(s.B+(s.V-s.B)*g[:,None,None,None]).astype('f4').reshape(-1));s.o.data.update();s.o.data.update_tag()
def straw(par,cx,cy,rx,ry,n,l,w,seed):   # the yellow mat in front of the door
    R=np.random.default_rng(seed);a=R.uniform(0,2*pi,n);q=np.sqrt(R.random(n));P=np.stack([cx+rx*q*np.cos(a),cy+ry*q*np.sin(a),R.uniform(.002,.012,n)*l/.05],1);t=R.normal(0,.9,n);d=np.stack([np.cos(t),np.sin(t),R.normal(0,.05,n)],1)*(l*R.uniform(.5,1.2,n))[:,None]/2;e=np.stack([-np.sin(t),np.cos(t),0*t],1)*w/2;z=np.array((0,0,w*.5));v=np.stack([P-d-e,P+d-e,P+d+z,P-d+z,P+d+e,P-d+e],1).reshape(-1,3);i=np.arange(n)*6;f=np.concatenate([np.stack([i,i+1,i+2,i+3],1),np.stack([i+3,i+2,i+4,i+5],1)]);c=np.repeat(pal(('#f2cf5a','#ffe28a','#d9ac3a','#e8c04a'))[R.integers(0,4,n)]*R.uniform(.8,1.1,n)[:,None],6,0);return cmesh('straw',v,f,c,par)
# ================================================================== BOWER x=16
BX=16;BW=empty('bow',(BX,0,0),A);STK=Sticks(BW,(0,.06,0),1.0,520,.0031,3);STR=straw(BW,0,-.17,.29,.27,1500,.07,.0022,5)
G1,G2,G3=[mat('fg%d'%i,c,.55) for i,c in enumerate(('#5f9a2a','#7fae34','#4a8424'))];ter=mat('ter','#d8703a',.8)
def pot(*a,**k):pass
#FERN
for x,y,s_,sd in((-.50,.34,.95,1),(.52,.38,1.0,2),(-.72,-.02,.62,3),(.74,.02,.66,4),(.10,.62,1.05,5)):fern(x,y,s_,sd,BW,p=False)
IT=[]   # his collection: (object, place, turn); each drops in at its own moment
def it(o,x,y,z=0):o.location=(x,y,z);IT.append((o,(x,y,z)))
LY=lambda par,m=BL:(lambda e:(peg(e,m,(0,0,.006),(pi/2,0,0)),e)[1])(empty('lp',(0,0,0),par))
MP=LY(BW);MP.location=(.045,-.255,.008)   # the peg he moves
for k,(x,y,r_) in enumerate(((-.150,-.13,.5),(-.095,-.215,-.7),(.165,-.17,1.2),(.02,-.13,2.0),(-.205,-.24,1.5),(.115,-.10,-.3))):
    o=LY(BW,(BL,BL2)[k%2]);o.rotation_euler=(0,0,r_);it(o,x,y,.008)
FF1=flip(BW,BL);FF1.rotation_euler=(0,0,.55);it(FF1,.215,-.02,.006)
BR1=empty('br1',(0,0,0),BW);brush(BR1,BL,(0,0,.008),(pi/2,0,0));BR1.rotation_euler=(0,0,1.1);it(BR1,-.06,-.30,.006)
for x,y,r_ in((-.11,-.07,.016),(-.18,-.05,.014),(.07,-.18,.017),(-.02,-.20,.013),(.13,-.25,.015),(-.14,-.28,.016)):it(cap_(BW,(x,y,0),(BL2,BL)[int(x*100)%2],r_),x,y,.008)
it(spoon(BW,(0,0,0),.9),-.24,-.13,.006);it(pen(BW,(0,0,0),-.9),.10,-.31,.008);it(button(BW,(0,0,0)),-.045,-.165,.010);it(button(BW,(0,0,0),.011),.205,-.235,.010);it(car(BW,(0,0,0),.5),-.235,.00,.010);SGS=shades(BW,(0,0,0),.35);it(SGS,.265,-.13,.006);it(ball('mar',.011,(0,0,0),mat('marb','#1f6fff',.04,coat=1),BW,24),.06,-.09,.016)
def blu(k,t=None,t0=0,dur=.9):   # 1 = all there; with t they drop in one after the other
    for i,(o,p) in enumerate(IT):
        a=1 if t is None else (t-t0-dur*i/len(IT))/.16;v=a>0 and k>0;tree(o,v) if o.type=='EMPTY' else setattr(o,'hide_render',not v);h=.14*max(0,1-a)**2;o.location=(p[0],p[1],p[2]+h)
EN1=envel(BW,(-.02,-.36,.055),(-pi/2+.18,0,.20))   # the card between the pegs
MA=Bird(A,'m');FE=Bird(A,'f')
def held(b,m=BL):
    o=peg(None,m);o.location=(0,0,0);o.rotation_euler=(0,pi/2,0);b.grip('peg',o)
    e=empty('p3',(0,0,0));[peg(e,(BL,BL2,BLD)[i],(0,0,0),(0,pi/2+(-.45,0,.45)[i],(-.5,0,.5)[i])) for i in range(3)];b.grip('peg3',e)
    e=envel(None);e.rotation_euler=(0,0,pi/2);b.grip('env',e)
    o=empty('br',(0,0,0));brush(o,BL,(-.09,0,0),(0,pi/2,0));b.grip('brush',o)
held(MA)
# ================================================================== LINE x=0
LN=empty('line',(0,0,0),A);WD_=wood_('postw','#b98a5a',1.4,.6);LZ=1.72
for x in(-1.9,1.9):box('pl',(.09,.09,2.0),(x,0,1.0),WD_,LN,.008);box('pa',(.5,.07,.07),(x,0,1.86),WD_,LN,.008)
CORD=tube('cord',[(-1.9,0,LZ+.03),(-.6,0,LZ),(.6,0,LZ),(1.9,0,LZ+.03)],.0042,mat('cordm','#fff6e0',.7),LN)
SHm=img('shm','bedsheet.png',.9,sheen=.2);B_(SHm,'Emission Strength').default_value=.16;_N,_L=nodes(SHm);_L.new(next(q for q in _N if q.type=='TEX_IMAGE').outputs['Color'],B_(SHm,'Emission Color'))
def simcloth(w,h,nu,nv,x0,pins,T,seed=1,ground=.02,wind=.25):   # a cloth on a line: pins = [(column, seconds when the peg is pulled)], returns the positions at 24 fps
    R=np.random.default_rng(seed);dx,dz=w/nu,h/nv;J,Ii=np.mgrid[0:nv+1,0:nu+1];X=np.stack([x0+Ii*dx,.006*np.sin(Ii*1.3)*np.minimum(1,J/3)+.03*np.sin(Ii*.55)*np.minimum(1,J/6),LZ-J*dz],-1).astype('f8');O=X.copy();P0=X[0].copy();sub=8;dt=1/24/sub;out=[]
    for fr in range(-30,int(T*24)+1):
        if fr>=0:out.append(X.copy().astype('f4'))
        for s_ in range(sub):
            t=fr/24+s_*dt;v=(X-O)*.992;O=X.copy();X=X+v+np.array((0,wind*np.sin(t*2.2)*.6,-9.8))*dt*dt+np.array((0,.9*wind,0))*dt*dt*np.sin(X[...,:1]*4+t*3)
            for _ in range(14):
                for ax,L_ in((1,dx),(0,dz)):
                    for o in(0,1):
                        a=X[:,o:-1:2] if ax==1 else X[o:-1:2];b=X[:,o+1::2] if ax==1 else X[o+1::2];n=b.shape[ax];a=a[:,:n] if ax==1 else a[:n];d=b-a;l=np.linalg.norm(d,axis=-1,keepdims=True)+1e-9;c=d*(1-L_/l)*.5;a+=c;b-=c
                for i,tr in pins:
                    if t<tr:X[0,i]=P0[i]
            X[...,2]=np.maximum(X[...,2],ground)
    return out
class Hung:
    def __init__(s,w,h,nu,nv,x0,pins,T,m,seed=1):
        s.F=simcloth(w,h,nu,nv,x0,pins,T,seed);s.o=grid('sheet',lambda u,v:(u*w,0,-v*h),nu,nv,m,LN,lambda u,v:(u*w/1.1,v*h/1.1),False);s.pg=[(peg(LN,BL,(x0+w*i/nu,-.004,LZ-.006),(0,.04*((k%3)-1),0)),tr) for k,(i,tr) in enumerate(pins)]
    def set(s,t):
        k=int(min(max(0,t)*24,len(s.F)-1));s.o.data.vertices.foreach_set('co',s.F[k].reshape(-1));s.o.data.update();s.o.data.update_tag()
        for e,tr in s.pg:tree(e,t<tr)
TP=.70   # the moment of the first theft
SHE=Hung(1.62,1.22,34,26,-1.12,[(0,99),(9,99),(17,99),(25,TP+.16),(33,TP)],2.9,SHm)
def garm(n,c):m=mat('gm'+c,c,.9,sheen=.3,bump=.2,scale=140);return m
TOW=Hung(.46,.66,14,18,-.30,[(1,99),(13,.55)],1.3,garm('tow','#ff8a5a'),3);TO2=Hung(.34,.50,12,16,-.78,[(1,99),(11,99)],1.3,garm('t2','#ffd23a'),4)
# deckchair, and me in it with my phone: from behind only a bun, an arm and a screen
WDC=wood_('wdc','#e0b070',2.2,.45,.4);SLc=CubicSpline([0,.25,.5,.78,1],[(.60,1.02),(.34,.56),(.10,.305),(-.20,.295),(-.42,.42)])
def deck(par,png,loc,rz):
    e=empty('dc',loc,par);e.rotation_euler=(0,0,rz);m=img('cm_'+png,png,.92,sheen=.3);grid('sl',lambda u,v:((u-.5)*.52,SLc(v)[0]+.012*math.cos(2*pi*u)*math.sin(pi*v),SLc(v)[1]-.018*math.cos((u-.5)*pi)*math.sin(pi*v)),16,60,m,e,lambda u,v:(u,v),False)
    for s in(-1,1):x=s*.285;tube('r1',[(x,.62,1.05),(x,.10,.52),(x,-.44,.0)],.017,WDC,e);tube('r2',[(x*.93,-.43,.44),(x*.93,.05,.22),(x*.93,.52,.0)],.017,WDC,e)
    for y,z in((.61,1.035),(-.43,.43),(-.40,.03),(.50,.02)):tube('rb',[(-.285,y,z),(0,y,z),(.285,y,z)],.016,WDC,e)
    return e
ME=empty('me',(0,0,0),A);deck(ME,'canv_o.png',(0,0,0),pi);MEH=ehead(ME,(0,-.36,1.13));MEH.rotation_euler=(-.25,0,0);CORA=mat('coral','#ff7a5a',.8,sheen=.3)
_ar=Arm(ME,skin,.040,mitt(ME,skin,skin));_ar.set((.24,-.25,.86),(.42,-.05,.80),(.30,.22,1.18));MPH=empty('mph',(.27,.20,1.24),ME);MPH.rotation_euler=(pi/2+.25,0,.12);box('pb',(.075,.155,.008),(0,0,0),blk,MPH,.006);_s=mat('mscr','#fff0d8',.3,emit=3.0);_s.cycles.emission_sampling='NONE';quad('ms',.068,.146,_s,MPH,True).location=(0,0,.0046)
# ================================================================== WINDOW x=-12: the bathroom sill, seen from inside
WX=-12;WI=empty('win',(WX,0,0),A);box('si',(1.6,.22,.05),(0,0,.975),white,WI,.008)
for x in(-.46,.46):box('wj',(.07,.10,1.5),(x,.07,1.75),white,WI,.008)
box('wt',(1.0,.10,.07),(0,.07,2.05),white,WI,.008);box('wl',(3,.06,3),(-2.0,.02,1.5),mat('tile','#ffdccb',.3,coat=.6),WI,0);box('wl',(3,.06,3),(2.0,.02,1.5),mat('tile','#ffdccb',.3,coat=.6),WI,0)
GLS=empty('gls',(.02,-.030,1.0),WI);lathe('gl',[(0,.004),(.030,.004),(.036,.098),(.0345,.098),(.0285,.008),(0,.008)],mat('tum','#ffd8c0',.15,coat=1),(0,0,0),GLS,40);brush(GLS,mat('pinkb','#ff6a8a',.35,coat=.4),(-.012,0,.008),(0,-.22,.3));BRB=brush(GLS,BL,(.010,0,.008),(0,.24,-.2));tube('tp',[(-.17,-.02,1.022),(-.10,-.03,1.022)],.017,mat('tpm','#ffffff',.3,coat=.5),WI,rad=[1.0,.95]);tube('tc',[(-.10,-.03,1.022),(-.085,-.032,1.022)],.011,mat('tcp','#ff5a2a',.4),WI)
# ================================================================== TABLE x=8 (last year's dinner) and its twin in the hallway
chw=mat('chw','#fff4e2',.35,coat=.5)
def chair(par,x,y,rz):
    e=empty('ch',(x,y,0),par);e.rotation_euler=(0,0,rz);lathe('se',[(0,.455),(.20,.455),(.205,.445),(0,.44)],chw,(0,0,0),e,36)   # backrest at -y
    for a in range(4):q=a*pi/2+pi/4;tube('lg',[(.17*math.cos(q),.17*math.sin(q),.45),(.22*math.cos(q),.22*math.sin(q),0)],.010,chw,e)
    tube('bk',[(-.17,-.13,.45),(-.19,-.20,.70),(-.14,-.235,.90),(0,-.245,.94),(.14,-.235,.90),(.19,-.20,.70),(.17,-.13,.45)],.011,chw,e);tube('b2',[(-.09,-.165,.45),(-.06,-.225,.75),(0,-.24,.84),(.06,-.225,.75),(.09,-.165,.45)],.008,chw,e);return e
def tcloth(par,R_,drop,m,rep=.5):
    def f(u,v):
        a=2*pi*u;r=R_*min(1,v/.62);w=max(0,(v-.62)/.38);k=1+w*(.10+.085*math.sin(a*11))+.0;return(r*k*math.cos(a),r*k*math.sin(a),.745-drop*w**1.1)
    return grid('tc',f,160,40,m,par,lambda u,v:(rep*2*v*math.cos(2*pi*u),rep*2*v*math.sin(2*pi*u)))
def plate(par,x,y,m,rim):e=empty('pl',(x,y,.747),par);lathe('p',[(0,.004),(.075,.004),(.088,.010),(.128,.016),(.130,.018),(.088,.013),(.074,.007),(0,.007)],m,(0,0,0),e,56);tube('pr',[(.126*math.cos(a),.126*math.sin(a),.0178) for a in np.linspace(0,2*pi,33)[:-1]],.0022,rim,e,cyc=True);return e
GLC=glassm('wgl','#fff6ec',.35,.12);GLB=glassm('wgb','#6ea6ff',.35,.12)
def wine(par,x,y,g=GLC):return lathe('wg',spl([(.036,.001),(.030,.004),(.005,.010),(.0045,.085),(.022,.105),(.036,.140),(.034,.190),(.033,.190),(.0345,.140),(.020,.108),(0,.100)],4),g,(x,y,.747),par,40)
def cutl(par,x,y):
    for dx in(-.165,.165):tube('ct',[(x+dx,y-.09,.752),(x+dx,y+.02,.752),(x+dx,y+.09,.752)],.005,spr,par,rad=[.9,.6,1.5])
FLM=emi('flm','#ffb23a',9.0);FLI=emi('fli','#fff2c0',16)
def candle(par,x,y,m,h=.16):
    e=empty('cd',(x,y,.747),par);lathe('cs',spl([(.045,0),(.044,.006),(.014,.012),(.013,.030),(.018,.036),(0,.036)],3),brass,(0,0,0),e,36);tube('cc',[(0,0,.03),(0,0,.03+h)],.0105,m,e);tube('wk',[(0,0,.03+h),(.001,0,.044+h)],.0012,blk,e);f=empty('fl',(0,0,.046+h),e);ball('f1',(.0075,.0075,.020),(0,0,.012),FLM,f,20,lambda d:(d[0]*.0078*(1-.45*max(0,d[2])),d[1]*.0078*(1-.45*max(0,d[2])),d[2]*(.021 if d[2]>0 else .010)));ball('f2',(.0035,.0035,.009),(0,0,.006),FLI,f,14);return e,f
CLW=mat('clw','#fff6e6',.9,sheen=.3,bump=.15,scale=260);CRM=mat('crmp','#fffaf0',.25,coat=.7);ORG_=mat('orim','#ff8a3a',.3,coat=.5)
TB=empty('tab',(8,0,0),A);TCW=tcloth(TB,.47,.34,CLW);tube('tg',[(0,0,.74),(0,0,0)],.03,chw,TB)
DN=empty('dn',(0,0,0),TB);plate(DN,0,-.26,CRM,ORG_);plate(DN,0,.26,CRM,ORG_);wine(DN,.20,-.12);wine(DN,-.20,.12);cutl(DN,0,-.26);cutl(DN,0,.26);CD1,FL1=candle(DN,.14,.02,mat('wax','#fff0d0',.5))
CH1=chair(TB,-.0,-.66,0);CH2=chair(TB,.0,.70,pi);ENT=envel(TB,(.17,-.10,.872),(-.20,0,.10))
CL1=bpy.data.lights.new('cl','POINT');CL1.shadow_soft_size=.03;CL1.color=lin('#ffa04a')[:3];CLO=bpy.data.objects.new('cl',CL1);LC.objects.link(CLO)
MUG=empty('mug',(.13,.03,.747),TB);lathe('mu',spl([(0,.002),(.032,.0),(.036,.006),(.037,.085),(.0345,.086),(.033,.02),(0,.018)],4),mat('mugm','#ff7a3a',.2,coat=.9),(0,0,0),MUG,44)
PHT,SCT=phone(['l0','l1'],TB);PHT.location=(0,-.02,.752);PHT.scale=(1,1,1)
# ---- people
SHT=mat('shirt','#fff8ea',.85,sheen=.3,bump=.15,scale=200);TRO=mat('trou','#b8895a',.9,sheen=.2,bump=.2,scale=240)
def dhead(par,at):
    p=empty('hp',at,par);ball('sc',(.080,.097,.112),(0,0,0),skin,p);tube('nk',[(0,.01,-.20),(0,.0,-.05)],.055,skin,p)
    for a in(-1,1):o=ball('er',(.012,.024,.036),(a*.085,.006,-.012),skin,p,20);o.rotation_euler=(0,0,a*.35)
    ball('nose',(.014,.022,.019),(0,.099,-.016),skin,p,20)
    fur('dh',[((0,-.006,.014),(.085,.102,.110))],9000,.030,(0,-.35,-1),DHR,p,3,.20,.003,.45,None,.0008,.2,lambda P:(P[:,1]<.050+.5*np.maximum(0,P[:,2]-.02))&(P[:,2]>-.062));return p
DV=Man(A,SHT,dhead,.047);MEM=Man(A,CORA,ehead,.046);MEM.P.scale=(.92,.92,.94)
LEG=empty('leg',(0,0,0),A)
for q in(-1,1):tube('lg',[(q*.085,0,.92),(q*.095,.01,.50),(q*.095,0,.07)],.082,TRO,LEG,rad=[1.15,.95,.78]);ball('sh',(.046,.125,.045),(q*.10,.05,.045),mat('shoe','#8a4a22',.4,coat=.4),LEG,28)
ball('hip',(.165,.125,.13),(0,0,.95),TRO,LEG,32)
ENV2=envel(A,(26,-2,.95))
# ================================================================== HALLWAY FOR TWO x=26: his recipe, seven times bigger
HX=26;HW=empty('hall',(HX,0,0),A);SK=7.3;BST=Sticks(HW,(0,.06*SK,0),SK,560,.0021,3,gap=.088);STB=straw(HW,0,-1.6,.95,2.1,5200,.30,.009,7)
GLB_=emi('bulb','#ffd890',7.0);R_=np.random.default_rng(8);BU=[]
for k in range(86):
    i=R_.integers(0,BST.n);j=R_.integers(2,8);p=BST.C[i,j]+np.array((0,.06*SK,0));b=ball('lb',.020,tuple(p-np.array((np.sign(p[0])*.03,.03,0))),GLB_,HW,12);BU.append((b,R_.random()))
BT=empty('btab',(0,.30,0),HW);BCm=img('bcm','bluecloth.png',.9,sheen=.3);tcloth(BT,.43,.36,BCm,2.0);tube('tg',[(0,0,.74),(0,0,0)],.03,chw,BT);BPM=mat('bplt','#1f62f0',.18,coat=.9);WHR_=mat('wrim','#ffffff',.2,coat=.6)
PL1=plate(BT,-.21,-.19,BPM,WHR_);PL2=plate(BT,.17,-.20,BPM,WHR_);WG1=wine(BT,-.03,-.06,GLB);WG2=wine(BT,.31,-.04,GLB);CD2,FL2=candle(BT,-.20,.10,BL);CD3,FL3=candle(BT,.14,.14,BL2,.11)
BC1=chair(HW,-.27,-.42,0);BC2=chair(HW,.27,-.42,0)
JAR=[];BLN=[];LAN=[];JARM=mat('jarm','#2f7dff',.15,coat=1,emit=.9);BNM=[mat('bn%d'%i,c,.18,coat=.9,emit=.16) for i,c in enumerate(('#1a5cf0','#3d8cff','#1746c8'))]
for k in range(5):
    for q in(-1,1):e=empty('jar',(q*(.62+.05*k),-.75-.62*k,.0),HW);lathe('j',spl([(0,.004),(.045,.0),(.052,.01),(.052,.10),(.042,.118),(.042,.13),(.039,.13),(.039,.115),(.048,.10),(.048,.012),(0,.010)],3),JARM,(0,0,0),e,32);ball('jf',(.011,.011,.022),(0,0,.050),GLB_,e,14);JAR.append(e)
for k,(x,y,z,r) in enumerate(((-.95,-.25,2.05,.17),(-1.12,-.05,1.72,.15),(-.80,-.35,2.38,.16),(.98,-.25,2.10,.17),(1.15,-.05,1.78,.15),(.82,-.35,2.42,.155),(-1.02,-.9,.30,.17),(-1.26,-.55,.28,.15),(1.05,-.9,.30,.17),(1.28,-.5,.28,.15),(-.92,-1.15,.17,.12),(.93,-1.2,.18,.125))):
    e=empty('bal',(x,y,z),HW);ball('ba',(r,r,r*1.2),(0,0,0),BNM[k%3],e,36);ball('bk',.018,(0,0,-r*1.2),BNM[k%3],e,10);z>1 and tube('bs',[(0,0,-r*1.2),(.03,0,-r*1.2-.3),(-np.sign(x)*.12,.1,-r*1.2-.85)],.003,mat('strg','#fff4dc',.7),e);BLN.append(e)
pap=mat('papl','#2a74ff',.8,emit=.9);pap.cycles.emission_sampling='NONE'
for k,(x,z,r) in enumerate(((-.34,2.04,.105),(.02,2.20,.13),(.36,2.02,.10),(-.14,1.80,.075),(.20,1.78,.07))):
    e=empty('lan',(x,-.35,z),HW);grid('lb',lambda u,v:(r*math.sin(pi*(.06+.88*v))*(1+.02*math.cos(v*pi*22))*math.cos(2*pi*u),r*math.sin(pi*(.06+.88*v))*(1+.02*math.cos(v*pi*22))*math.sin(2*pi*u),-r*math.cos(pi*(.06+.88*v))),40,60,pap,e);tube('ls',[(0,0,r),(0,0,r+.5)],.002,blk,e);LAN.append(e)
HND=hand(A,'flat','x','y',1);HNP=hand(A,'pinch','x','y',1)
CRD=empty('crd',(16,-.62,.30),A);box('cb',(.150,.0016,.210),(0,.0014,0),CRM,CRD,.0008);CQ=[]
for p in('card.png','card2.png'):q=quad('cq',.149,.2086,img('c'+p,p,.85),CRD);q.location=(0,-.0002,-.1043);CQ.append(q)
# ================================================================== P the phone, lying on the picnic rug
CP=setcol('P');P_0=empty('P_',(100,0,0));RG=img('rugm','rug.png',.95,sheen=.4);grid('rg',lambda u,v:((u-.5)*2,(v-.5)*2,-.012+.010*nz.noise(V((u*7,v*6,1)))-.008),80,80,RG,P_0,lambda u,v:(u*5,v*5));PH_,SCR=phone(KEYS,P_0)
