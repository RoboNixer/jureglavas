# ================================================================== A: the yellow car on a country road, seen from behind, drives to +y
CA=setcol('A');A=empty('A_',(0,0,0));YEL=mat('yel','#ffc414',.14,coat=1);CAR=empty('car',(0,0,0),A);gls_=mat('wing','#10181c',.05,coat=1);rubr=mat('rubr','#141416',.8)
se=lambda a,n:math.copysign(abs(a)**n,a)
def sell(c,h,n1,n2,tp=0):
    def f(u,v,off=0):
        a=2*pi*u;b=pi*(v-.5);x=se(math.cos(b),n1)*se(math.cos(a),n2);y=se(math.cos(b),n1)*se(math.sin(a),n2);z=se(math.sin(b),n1);k=1-tp*max(0,z);p=V((c[0]+x*(h[0]+off)*k,c[1]+y*(h[1]+off)*k,c[2]+z*(h[2]+off)));return tuple(p)
    return f
bodyf=sell((0,0,.50),(.66,1.45,.27),.50,.42);cabf=sell((0,-.20,.80),(.545,.88,.44),.52,.52,.13)
def roofz(x,y):   # height of the roof at (x,y)
    b_,t_=.0,.44
    for _ in range(40):
        z=(b_+t_)/2;k=1-.13*z/.44;q=((abs(x/(.545*k))**(2/.52)+abs((y+.20)/(.88*k))**(2/.52))**(.52/.52)+(z/.44)**(2/.52));b_,t_=(z,t_) if q<1 else (b_,z)
    return .80+z
grid('bd',bodyf,120,60,YEL,CAR);grid('cb',cabf,120,80,YEL,CAR)
def patch(n,u0,u1,v0,v1,off,m,r=.16):   # rounded window on the cabin
    def g_(a,b):
        x,y=2*a-1,2*b-1;k=(abs(x)**7+abs(y)**7)**(1/7)/max(abs(x),abs(y),1e-6);k=max(k,1);x,y=x/k,y/k;return cabf(u0+(u1-u0)*(x*.5+.5),v0+(v1-v0)*(y*.5+.5),off)
    grid(n,g_,40,30,m,CAR);return [g_(*q) for q in [(i/16,0) for i in range(16)]+[(1,i/12) for i in range(12)]+[(1-i/16,1) for i in range(16)]+[(0,1-i/12) for i in range(12)]]
e_=patch('rw',.75-.118,.75+.118,.560,.765,.006,gls_);tube('rt',e_,.009,chrome,CAR,cyc=True)
for s in(0,1):
    e_=patch('sw',(.0-.10 if s==0 else .5-.10),(.10 if s==0 else .60),.56,.75,.006,gls_);tube('rt',e_,.008,chrome,CAR,cyc=True)
for s in(-1,1):
    ball('tl',(.060,.05,.085),(s*.500,-1.385,.56),mat('tlr','#e0101c',.1,coat=1,emit=.35),CAR,32);ball('tl2',(.036,.045,.036),(s*.500,-1.405,.44),mat('tlo','#ff9a1a',.1,coat=1),CAR,24);tube('tr',[(s*.500+.068*math.cos(a),-1.40+.0,.56+.095*math.sin(a)) for a in np.linspace(0,2*pi,25)[:-1]],.008,chrome,CAR,cyc=True)
    w_=lathe('wh',spl([(0,.0),(.10,.02),(.20,.03),(.235,.02),(.25,-.04),(.25,-.10),(.22,-.14)]),rubr,(s*.56,-.92,.25),CAR,48);w_.rotation_euler=(0,s*pi/2,0)
tube('bp',[(-.66,-1.20,.35),(-.62,-1.42,.35),(-.40,-1.535,.35),(0,-1.555,.35),(.40,-1.535,.35),(.62,-1.42,.35),(.66,-1.20,.35)],.034,chrome,CAR);q=quad('pl',.40,.095,img('plm','plate.png',.4),CAR);q.location=(0,-1.475,.455);box('hd',(.16,.02,.022),(0,-1.462,.655),chrome,CAR,.008)
tube('ex',[(.30,-1.3,.21),(.30,-1.56,.21)],.022,chrome,CAR)
# the road: one 12 m tile, copied
RD=empty('rd',(0,0,0),A);asp=boxm('asph','asph.png',None,2.2,2.2,.95);tile=[];rq=random.Random(4);wht=mat('rwh','#f4f2ea',.8)
box('road',(3.9,80,.02),(0,26,-.01),asp,A,0);GRS=mat('grs','#7fc04a',.95,bump=.9,scale=30,c2='#5ea536')
for s in(-1,1):box('vg',(30,80,.02),(s*16.95,26,-.004),GRS,A,0)
T0_=empty('t0',(0,0,0),RD)
for k in range(4):box('ds',(.12,1.5,.004),(0,k*3+.75,.003),wht,T0_,0)
for s in(-1,1):box('kl',(.09,12.02,.004),(s*1.80,6,.003),wht,T0_,0)
def hedge_(cols,seed,parent,low=False):
    ell=[]
    for s in(-1,1):
        for k in range(16):ell.append(((s*(2.75+rq.uniform(-.06,.06)),k*.75+.37,.34+rq.uniform(-.04,.05)),(.42,.52,.42)))
    return leaves('hg',ell,15000,.055,cols,parent,seed)
HGS=hedge_(('#4f9a34','#6db442','#3c8230','#8cc850'),1,T0_);HGA=hedge_(('#e0801e','#c8501c','#f0b030','#a8702a'),2,T0_)
def treeo(x,y,cols,seed,s=1,parent=None):tube('tk',[(x,y,0),(x+.05,y,1.1*s),(x,y,2.2*s)],.10*s,mat('bark','#7a5636',.9),parent);return leaves('tl',[((x+rq.uniform(-.5,.5)*s,y+rq.uniform(-.5,.5)*s,(2.5+rq.uniform(-.3,.8))*s),(.85*s,.85*s,.75*s)) for _ in range(6)],5200,.13*s,cols,parent,seed)
TRS=[treeo(x,y,('#5aa63a','#79bf48','#438c34'),3+i,s_,T0_) for i,(x,y,s_) in enumerate(((-4.6,2,1.0),(4.9,5.4,1.15),(-5.2,8.6,1.2)))];TRA=[treeo(x,y,('#f08a1e','#e0561c','#f8c030'),9+i,s_,T0_) for i,(x,y,s_) in enumerate(((-4.6,2,1.0),(4.9,5.4,1.15),(-5.2,8.6,1.2)))]
def cott(x,y,c,r_,parent):
    box('hs',(2.6,3.2,2.3),(x,y,1.15),mat('h'+c,c,.9),parent,0);mesh('rf',[(x-1.5,y-1.8,2.25),(x+1.5,y-1.8,2.25),(x+1.5,y+1.8,2.25),(x-1.5,y+1.8,2.25),(x,y-1.8,3.5),(x,y+1.8,3.5)],[(0,1,4),(2,3,5),(1,2,5,4),(3,0,4,5)],mat('r'+r_,r_,.9),parent,False);box('ch',(.3,.3,.8),(x+.5,y+.6,3.3),mat('brk','#b0553a',.9),parent,0)
    for d in(-.7,.6):box('wi',(.6,.05,.7),(x+d,y-1.62,1.35),mat('wn','#dff2ff',.2),parent,0);box('wi',(.06,.6,.7),(x-math.copysign(1.32,x),y+d,1.35),mat('wn','#dff2ff',.2),parent,0)
cott(-7.4,5.2,'#fff1dc','#d0523a',T0_);cott(7.6,10.0,'#ffb7c2','#4a6a8a',T0_)
TI=[T0_]
for k in(-1,1,2,3,4):
    n=empty('t%d'%k,(0,k*12,0),RD)
    for c_ in list(T0_.children):o=c_.copy();col.objects.link(o);o.parent=n
    TI.append(n)
SK=quad('sky',42.6,72,img('skym','sky.png',1),A);SK.location=(0,70,-33.5);m_=bpy.data.materials['skym'];N,L=nodes(m_);ti=next(n for n in N if n.type=='TEX_IMAGE');L.new(ti.outputs[0],B_(m_,'Emission Color'));B_(m_,'Base Color').default_value=(0,0,0,1);[L.remove(l) for l in list(L) if l.to_socket==B_(m_,'Base Color')];B_(m_,'Emission Strength').default_value=1.0;m_.cycles.emission_sampling='NONE'
def road(t,kind='sum',v=7.0):
    RD.location.y=-((t*v)%12);au=kind=='aut'
    for o in A.children_recursive:
        if o.name.startswith('hg') or o.name.startswith('tl'):pass
    for n in TI:
        for c_ in n.children:
            d=c_.data
            if d==HGS.data or d in [q.data for q in TRS]:c_.hide_render=au
            if d==HGA.data or d in [q.data for q in TRA]:c_.hide_render=not au
MUA=Cup('mug',CAR,(0,0,0),.5,tag=True,k=2.0);EGA=Cup('egg',CAR,(0,0,0),0,k=1.75,tag=True);BLA=Cup('mug',CAR,(0,0,0),2.6,out=BLU,word='w_yes.png',k=2.0)
# the sign and the cups on strings, like the tins behind a wedding car
SGN=empty('sgn',(0,-1.50,.80),CAR);q=quad('sg',.62,.35,img('sgm','sign.png',.9),SGN);q.location=(0,-.012,-.175);box('sgb',(.626,.006,.356),(0,-.006,0),mat('crd','#c89a62',.95),SGN,0)
TIN=[]
for i,(k_,x) in enumerate((('tea',-.34),('esp',-.12),('egg',.10),('thm',.34))):
    c_=Cup(k_,A,(x,-2.1,.05),0,k=(1.9,2.3,2.2,4.0)[i]);TIN.append((c_,x,tube('str',[(x*.8,-1.50,.33),(x,-1.75,.18),(x,-2.0,.1),(x,-2.1,.1)],.005,mat('thr','#ffffff',.9),A)))
def tins(t,on=True):
    for i,(c_,x,s_) in enumerate(TIN):
        s_.hide_render=not on
        if not on:c_.show(False);continue
        h=abs(math.sin(t*(9+i*1.3)+i*2))*.07*(1 if i<3 else 1.4);y=-2.02-.16*i%.3;xx=x+.05*math.sin(t*5+i);c_.show(True);c_.at((xx,y,.06+h),(1.35+.5*math.sin(t*11+i),.3*math.sin(t*8+i*2),.3*math.sin(t*6+i)));setpts(s_,[(x*.8,-1.50,.33),(x*.9,-1.68,.15+h*.3),(xx,y+.15,.07+h*.8),(xx,y+.03,.08+h)])
LFF=[];fl=[mat('fl%d'%i,c,.7,sss=.2) for i,c in enumerate(('#f08a1e','#e0481c','#f8c030','#b86a24'))]
for i in range(46):
    R=rq.uniform(.035,.07);p=[(R*q*math.cos(a),R*q*math.sin(a),.01*math.cos(a*2)) for a,q in((j*2*pi/10,1 if j%2==0 else .5) for j in range(10))];LFF.append((mesh('fl',p,[tuple(range(10))],fl[i%4],A,False),rq.uniform(-1.3,1.3),rq.uniform(0,7),rq.uniform(.9,2.4),rq.uniform(0,6)))
def fly_(t,on,v=7.0,conf=False):
    for o,x,y,z,s_ in LFF:
        o.hide_render=not on
        if on:yy=4.5-((y+t*v*.62)%7);o.location=(x+.15*math.sin(t*3+s_),yy,z+.12*math.sin(t*4+s_*2));o.rotation_euler=(t*7+s_,t*5,s_+t*3)
