# ================================================================== THE WEATHER STATION (metres). A desk top z=0, tank in the middle, wall y=.34, floor z=-.78 | C chart on the wall (x=20) | D desert (x=60) | P phone on the desk (x=40)
#HELP
#WOOD
#FURMAT
#FUR
#LIGHT
#RAINH
#SDF
DRYV=[]
def dual(name,wet,dry,rough=.55,sss=0,bump=0,scale=60,coat=0,hair=False):   # one material, two colours: green after rain, straw when dry
    m=mat(name,wet,rough,sss=sss,coat=coat);N,L=nodes(m);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=lin(wet);x.inputs[7].default_value=lin(dry);DRYV.append(x.inputs[0]);out=x.outputs[2]
    if hair:
        h=N.new('ShaderNodeHairInfo');hs=N.new('ShaderNodeHueSaturation');mr=N.new('ShaderNodeMapRange');mr.inputs[3].default_value=.45;mr.inputs[4].default_value=1.45;L.new(h.outputs['Random'],mr.inputs[0]);mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';m2=N.new('ShaderNodeMapRange');m2.inputs[3].default_value=.35;m2.inputs[4].default_value=1.25;L.new(h.outputs['Intercept'],m2.inputs[0]);L.new(mr.outputs[0],mu.inputs[0]);L.new(m2.outputs[0],mu.inputs[1]);L.new(mu.outputs[0],hs.inputs['Value']);L.new(out,hs.inputs['Color']);out=hs.outputs[0]
    L.new(out,B_(m,'Base Color'))
    if bump:
        tc=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=5;L.new(tc.outputs['Object'],t.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.004;L.new(t.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],B_(m,'Normal'))
    return m
def dry(k):
    for s in DRYV:s.default_value=k
def fine(m,k=.5,sc=900,d=.0004):   # fine bump for small things
    N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],t.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=k;b.inputs['Distance'].default_value=d;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
# ================================================================== ROCKET
def shellmat():
    m=imgmat('shellm',I('shell.png'),0,.24);N,L=nodes(m);B_(m,'Coat Weight').default_value=.85;B_(m,'Subsurface Weight').default_value=.06;B_(m,'Subsurface Scale').default_value=.002
    t=next(n for n in N if n.type=='TEX_IMAGE');t.extension='REPEAT';h=N.new('ShaderNodeTexImage');h.image=bpy.data.images.load(I('shell_h.png'));h.image.colorspace_settings.name='Non-Color';b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=.0005;L.new(h.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
def skinmat():
    m=mat('snail','#c8a67c',.22,sss=.12,coat=.9);B_(m,'Subsurface Scale').default_value=.003;N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=620;v.feature='SMOOTH_F1';mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.55,1,1);L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],v.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('#c9a273');r.color_ramp.elements[0].position=.15;r.color_ramp.elements[1].color=lin('#8f6b47');r.color_ramp.elements[1].position=.72;L.new(v.outputs['Distance'],r.inputs[0])
    at=N.new('ShaderNodeVertexColor');at.layer_name='C';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(r.outputs[0],mx.inputs[6]);L.new(at.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],B_(m,'Base Color'))
    b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.75;b.inputs['Distance'].default_value=.0006;b.invert=True;L.new(v.outputs['Distance'],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
SHM,SKM=shellmat(),skinmat();SKP=mat('snail2','#c8a67c',.25,sss=.15,coat=.8);B_(SKP,'Subsurface Scale').default_value=.002;LIP=mat('lip','#fff3da',.25,coat=.8);EYE=mat('sneye','#0a0806',.05,coat=1);SPK=mat('sspk','#ffffff',.2,emit=2.5);SPK.cycles.emission_sampling='NONE'
SLM=imgmat('sealm',I('seal.png'),0,.5);B_(SLM,'Coat Weight').default_value=.35;B_(SLM,'Subsurface Weight').default_value=.15;B_(SLM,'Subsurface Scale').default_value=.002;_N,_L=nodes(SLM);_h=_N.new('ShaderNodeTexImage');_h.image=bpy.data.images.load(I('seal_h.png'));_h.image.colorspace_settings.name='Non-Color';_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.45;_b.inputs['Distance'].default_value=.0005;_L.new(_h.outputs[0],_b.inputs['Height']);_L.new(_b.outputs[0],B_(SLM,'Normal'))
SU,SD,SA,ST,SK=.0100,1.0,1.02,1.42,math.log(2.02)/(2*pi)
def spt(th,ph,k=1.0):   # dextral spiral: th <= 0, 0 = mouth
    r=math.exp(SK*th);R=SD*r+SA*r*math.cos(ph)*k;return(R*math.cos(th)*SU,-R*math.sin(th)*SU,(-ST*r+SA*r*1.0*math.sin(ph)*k)*SU)
MO_C=V((SD*SU,0,-ST*SU));MO_N=V((0,-1,0))
class Shell:
    def __init__(s,parent):
        s.e=empty('she',(0,0,0),parent);s.o=grid('shl',lambda u,v:spt(-(1-u)*2*pi*4.6,2*pi*v),620,44,SHM,s.e,lambda u,v:(math.exp(SK*-(1-u)*2*pi*4.6)**.5,v))
        tube('lp',[spt(0,2*pi*k/28,1.0) for k in range(28)],.00085,LIP,s.e,cyc=True);grid('inn',lambda u,v:spt(-.9*u,2*pi*v,.97),14,40,mat('shin','#5a3a22',.5),s.e)
        s.d=empty('dr',MO_C,s.e);v=[];f=[];s.nr,s.na=18,56;s.S=mesh('seal',[(0,0,0)]*((s.nr+1)*s.na),[(i*s.na+j,(i+1)*s.na+j,(i+1)*s.na+(j+1)%s.na,i*s.na+(j+1)%s.na) for i in range(s.nr) for j in range(s.na)],SLM,s.d);uv=s.S.data.uv_layers.new()
        for q in s.S.data.loops:i,j=divmod(q.vertex_index,s.na);r=1-i/s.nr;a=2*pi*j/s.na;uv.data[q.index].uv=(.5+.48*r*math.cos(a),.5+.48*r*math.sin(a))
        s.seal(0)
    def seal(s,k,bul=0,t=0):   # 0 open .. 1 shut: it grows from the rim inwards
        s.S.hide_render=k<=.001;R=SA*SU*.960;i=np.arange(s.nr+1)[:,None]/s.nr;a=np.arange(s.na)[None]*2*pi/s.na;rag=1+.10*np.sin(a*3+1)+.07*np.sin(a*7+2)+.05*np.sin(a*13);hole=np.clip((1-k)*rag,0,1) if k<.999 else 0*a;r=R*(1-i*(1-hole));z=.0030+.0012*(1-(r/R)**2)*(-1)+bul*.0022*(1-(r/R)**2);s.S.data.vertices.foreach_set('co',np.stack([r*np.cos(a),0*r+z,r*np.sin(a)],-1).reshape(-1).astype('f4'));s.S.data.update()
    def place(s,p,N,A,k=1.0):   # p = where the middle of the mouth is, N = where the mouth looks, A = where the tip points
        y=-V(N).normalized();z=V(A);z=(z-y*z.dot(y)).normalized();x=y.cross(z);M=Matrix((x,y,z)).transposed();s.e.rotation_euler=M.to_euler();s.e.scale=(k,)*3;s.e.location=V(p)-M@(MO_C*k)
class Worm:   # soft body: any centre line with any cross sections, rebuilt on every frame
    def __init__(s,parent,ns=70,nu=40):
        s.ns,s.nu=ns,nu;s.o=mesh('worm',[(0,0,0)]*(ns*nu),[(i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j) for i in range(ns-1) for j in range(nu)],SKM,parent);a=s.o.data.color_attributes.new('C','FLOAT_COLOR','POINT');u=np.arange(ns)/(ns-1);an=np.arange(nu)*2*pi/nu;top=np.sin(an)[None]*np.ones((ns,1));st=1-.38*np.exp(-((np.abs(np.cos(an))-.45)/.16)**2)[None]*(top>0);g=np.where(top>0,.92,1.12)*st;c=np.stack([g*1.0,g*.99,g*.97,g*0+1],-1);a.data.foreach_set('color',c.reshape(-1).astype('f4'))
    def set(s,P,w,ht,hb,up=(0,0,1)):   # P (ns,3) centre line, w half width, ht height above, hb below it
        T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;U=np.tile(np.array(up,'f8'),(s.ns,1)) if np.ndim(up)==1 else up;Sd=np.cross(T,U);Sd/=np.linalg.norm(Sd,axis=1)[:,None]+1e-9;Nn=np.cross(Sd,T);a=np.arange(s.nu)*2*pi/s.nu;ca,sa=np.cos(a),np.sin(a);x=np.sign(ca)*np.abs(ca)**.85;z=np.where(sa>0,sa,-np.abs(sa)**.45)
        Q=P[:,None]+Sd[:,None]*(x[None]*w[:,None])[...,None]+Nn[:,None]*(np.where(z>0,z[None]*ht[:,None],z[None]*hb[:,None]))[...,None];s.o.data.vertices.foreach_set('co',Q.reshape(-1).astype('f4'));s.o.data.update();return Sd,Nn,T
def rot2(v,a):c,s_=math.cos(a),math.sin(a);return np.array((v[0]*c-v[1]*s_,v[0]*s_+v[1]*c,v[2]))
class Snail:
    def __init__(s,parent,name):
        s.e=empty(name,(0,0,0),parent);s.sh=Shell(s.e);s.w=Worm(s.e);s.T=[tube('tn',[(0,0,0),(0,0,.005),(0,0,.01),(0,0,.015)],.00115,SKP,s.e,[1.25,.9,.72,.72]) for _ in range(4)];s.B=[(ball('tb',.00195,(0,0,0),SKP,s.e,20),ball('te',.00150,(0,0,0),EYE,s.e,18),ball('tg',.00038,(0,0,0),SPK,s.e,8)) for _ in range(2)]
    def horns(s,base,side,fwd,up,ext,look,lo=1,view=(0,-1,0)):   # ext=(left,right) 0..1, look = unit vector the eyes lean to
        vw=np.array(view,'f8')
        for i,a in enumerate((-1,1)):
            e_=ext[i];b=base+side*a*.0030;L=.0155*max(.02,e_);d=up*.95+fwd*.40+side*a*.42+np.array(look)*.55;d/=np.linalg.norm(d);d2=d+np.array(look)*.30+up*.15;d2/=np.linalg.norm(d2);p=[b-d*.001,b+d*L*.35,b+d*L*.55+d2*L*.18,b+d*L*.55+d2*L*.50];setpts(s.T[i],[tuple(q) for q in p]);tp=p[-1]+d2*.0006
            B,E,G_=s.B[i];k=min(1,.35+e_*.8) if e_>.03 else .01;f=vw*.75+np.array(look)*.5+up*.25;f/=np.linalg.norm(f)
            for o,q in((B,tp),(E,tp+f*.00075*k),(G_,tp+f*.00195*k+up*.0006-side*.0004)):o.location=tuple(q);o.scale=(k,)*3
            l=base+fwd*.0022-up*.0042+side*a*.0022;dl=fwd*.8+side*a*.5-up*.25;dl/=np.linalg.norm(dl);setpts(s.T[2+i],[tuple(l+dl*.0050*lo*q) for q in(0,.35,.7,1.0)])
    def crawl(s,loc,rz=0,t=0,ext=(1,1),yaw=0,lift=.3,look=(0,0,0),seal=0,view=(0,-1,0),k=1.0,ret=0):   # faces +x, stands on z=0. ret 0 = out, 1 = pulled in
        s.e.location=loc;s.e.rotation_euler=(0,0,rz);s.e.scale=(k,)*3;s.w.o.hide_render=False;u=np.linspace(0,1,s.w.ns);pu=.0012*math.sin(t*2.2);X0=-.034+.5*pu;X1=.036+pu;x=X0+(X1-X0)*u
        g_=np.clip((x-.012)/.024,0,1);zl=(g_**1.7)*.013*lift*2;hw=np.interp(u,[0,.03,.12,.35,.6,.74,.84,.93,.975,1],[0,.0016,.0046,.0078,.0074,.0060,.0052,.0054,.0042,0]);ht=np.interp(u,[0,.03,.12,.35,.6,.74,.84,.93,.975,1],[0,.0010,.0030,.0072,.0092,.0082,.0068,.0062,.0046,0]);hb=np.interp(u,[0,.1,.6,.8,.93,.975,1],[0,.0010,.0010,.0022,.0040,.0030,0])
        zc=.0011+np.maximum(0,zl)+np.interp(u,[0,.7,.93,1],[0,0,.0032,.0034]);hw=hw*(1+.035*np.sin(u*34-t*7)*(u<.8));y=0*x;q=np.clip((x-.006)/.030,0,1);an=yaw*q;P=np.stack([x,y,zc],1);piv=.006;dx=np.maximum(0,x-piv);ang=yaw*q*.9;P[:,0]=np.minimum(x,piv)+np.cumsum(np.gradient(dx)*np.cos(ang))-0;P[:,1]=np.cumsum(np.gradient(dx)*np.sin(ang))
        Sd,Nn,T=s.w.set(P,hw,ht,hb);i=int(.925*(s.w.ns-1));f=T[i]*1.0;f[2]*=.4;f/=np.linalg.norm(f);up=np.array((0,0,1.));side=np.cross(f,up);side/=np.linalg.norm(side);s.horns(P[i]+Nn[i]*ht[i]*.80,side,f,up,ext,rot2(np.array(look,'f8'),-rz),1,rot2(np.array(view,'f8'),-rz))
        s.sh.place((.0035,-.0005,.0118),(-.18,.10,-.97),(-.34,-.90,.34));s.sh.seal(0)
    def peek(s,loc,out=0,ext=(0,0),seal=1,bul=0,N=(.12,-.90,.34),A=(-.52,.10,.80),look=(0,0,0),k=1.0,t=0):   # sits with the mouth towards the camera
        s.e.location=loc;s.e.rotation_euler=(0,0,0);s.e.scale=(k,)*3;p=V((.006,-.010,.0125));s.sh.place(p,N,A);s.sh.seal(seal,bul,t);o=max(.001,out);n_=np.array(V(N).normalized());u=np.linspace(0,1,s.w.ns);hd=out>.01;s.w.o.hide_render=not hd
        for q in s.T+[x for b in s.B for x in b]:q.hide_render=not hd
        if hd:
            c=np.array(p);up=np.array((0,0,1.));L=.0155*o;a=u*1.0;P=c+n_*(-.006+(.006+L)*np.sin(a*1.35)/math.sin(1.35))[:,None]+up*(.0100*o*a**2.2)[:,None]+up*(-.0015);w=np.interp(u,[0,.35,.7,.88,.96,1],[.0076,.0078,.0066,.0056,.0038,0]);h=w*.92;Sd,Nn,T=s.w.set(P,w,h,h*.9,up=(0,0,1));i=int(.90*(s.w.ns-1));f=n_*1.0;f[2]=0;f/=np.linalg.norm(f);side=np.cross(f,up);s.horns(P[i]+up*h[i]*.75+f*.0005,side,f,up,ext,np.array(look,'f8'),min(1,o*1.2))
# ================================================================== A the desk
CA=setcol('A');A_=empty('A');F4=area('fill4',(0,0,1),(0,0,0),1,.5,'#ffffff')
wallm=img('wallp','wall.png',.9);grid('w',lambda u,v:(-1.4+2.8*u,.34,-.80+2.6*v),2,2,wallm,A_,lambda u,v:((2.8*u+.09)/.62,(2.6*v+.20)/.62));DSK=fine(mat('dsk','#ef3f2a',.34,coat=.5),.10,26,.004);OAK=wood_('oak','#d9a763',3.2,.45,.25)
box('top',(1.25,.56,.036),(0,.06,-.018),DSK,A_,.008)
for x in(-.31,.31):
    for z in(-.145,-.345,-.545):box('dr',(.58,.03,.180),(x,-.195,z),DSK,A_,.008);ball('kn',.016,(x,-.222,z),brass,A_,20)
box('bdy',(1.22,.48,.70),(0,.085,-.39),mat('dskd','#b82a1a',.5),A_,.004)
grid('fl',lambda u,v:(-1.6+3.2*u,-2.4+2.8*v,-.78),2,2,wood_('flr','#c48a4e',.9,.45,.2,pi/2),A_);RUG=lathe('rug',[(0,.006),(.52,.006),(.535,.002)],fine(mat('rug','#35c9b0',.98,sheen=.6),1.0,240,.003),(0,-.52,-.78),A_,90)
# ---- tank
TK=empty('TK',(0,0,0),A_);TW,TD,TH=.43,.25,.245;gls=glassm('gls','#f3fffb',.75,.03);FGL=box('gf',(TW,.0035,TH),(0,-TD/2,.022+TH/2),gls,TK,0)
for s_,p_ in(((TW,.0035,TH),(0,TD/2,.022+TH/2)),((.0035,TD,TH),(-TW/2,0,.022+TH/2)),((.0035,TD,TH),(TW/2,0,.022+TH/2))):box('gl',s_,p_,gls,TK,0)
box('bs',(TW+.022,TD+.022,.022),(0,0,.011),OAK,TK,.004);EDG=[box('ed',(.007,.007,TH),(a*TW/2,b*TD/2,.022+TH/2),brass,TK,.0015) for a in(-1,1) for b in(-1,1)]
TOPE=[box('et',(TW+.008,.007,.007),(0,b*TD/2,.022+TH),brass,TK,.0015) for b in(-1,1)]+[box('et',(.007,TD,.007),(a*TW/2,0,.022+TH),brass,TK,.0015) for a in(-1,1)]
def hg(x,y):   # the ground in the tank
    return .066+.040*math.exp(-((x+.13)/.075)**2-((y-.05)/.07)**2)+.052*math.exp(-((x-.145)/.07)**2-((y-.065)/.055)**2)+.022*math.exp(-((x-.01)/.07)**2-((y-.085)/.05)**2)+.0035*nn(x,y,28)+.0025*nn(x,y,70)
RY,RZ=-.062,.0725   # the ruler: y, top
SOI=dual('soil','#4a2e1b','#b08e62',.95,bump=1.0,scale=90)
grid('so',lambda u,v:(lambda x,y:(x,y,min(hg(x,y),RZ-.006) if abs(y-RY)<.019 else hg(x,y)))((u-.5)*(TW-.006),(v-.5)*(TD-.006)),150,90,SOI,TK)
grid('sf',lambda u,v:((u-.5)*(TW-.006),-TD/2+.004,.022+v*(hg((u-.5)*(TW-.006),-TD/2+.003)-.022)),90,10,SOI,TK)
_R=np.random.default_rng(5);n_=46000;_x=_R.uniform(-.209,.209,n_*2);_y=_R.uniform(-.120,.120,n_*2);_p=np.array([nn(a,b,17,8.)+.9*(hg(a,b)-.072)/.03 for a,b in zip(_x,_y)]);_k=(_p>-.16)&(np.abs(_y-RY)>.0195)&((((_x+.066)/.022)**2+((_y+.040)/.014)**2)>1);_x,_y=_x[_k][:n_],_y[_k][:n_];n_=len(_x);_z=np.array([hg(a,b) for a,b in zip(_x,_y)]);_d=np.stack([_R.normal(0,.45,n_),_R.normal(0,.45,n_),np.ones(n_)],1);_d/=np.linalg.norm(_d,axis=1)[:,None];_L=_R.uniform(.004,.0105,n_)*(1+.5*np.array([nn(a,b,30,2.) for a,b in zip(_x,_y)]));_c=_R.normal(0,.35,(n_,3));_X=np.stack([np.stack([_x,_y,_z-.001],1)+_d*(_L*q)[:,None]+_c*(_L*q*q*.6)[:,None] for q in(0,.33,.66,1)],1)
MOS=dual('moss','#4fb21e','#b59a52',.7,hair=True);strandsob(_X,[.00046,.00046,.00034,.00012],MOS,TK)
G1,G2,G3=dual('g1','#1f9a3a','#a8823c',.45,sss=.1),dual('g2','#54c13c','#c9a552',.45,sss=.1),dual('g3','#0f7e46','#8f6c34',.4,sss=.08);ter=mat('terr','#d9693a',.85)
#FERN
FE=[fern(x,y,s_,sd,TK,16,None,False,hg(x,y)-.17*0*s_) for x,y,s_,sd in((-.165,.06,.24,1),(.175,.07,.27,2),(-.06,.092,.19,3),(.085,.098,.20,4),(-.195,-.03,.13,5))]
_r=random.Random(4);PEB=[ball('pb',(_r.uniform(.006,.013),_r.uniform(.005,.011),_r.uniform(.004,.008)),(x,y,hg(x,y)+.001),mat('pbl%d'%(i%3),('#e8e0d2','#9aa6b4','#c9b08e')[i%3],.5,coat=.3),TK,24) for i,(x,y) in enumerate(((-.10,-.10),(-.08,-.105),(.03,-.108),(.12,-.100),(.145,-.106),(.19,-.09),(-.17,-.10),(.06,-.015),(-.02,.0),(.045,-.02)))]
def shroom(x,y,s_,lean=0):
    e=empty('mu',(x,y,hg(x,y)-.002),TK);e.scale=(s_,)*3;e.rotation_euler=(.1,lean,0);lathe('ms',spl([(.0042,0),(.0030,.008),(.0028,.018),(0,.019)],4),mat('mst','#fff6e6',.5,sss=.2),(0,0,0),e,20);lathe('mc',spl([(.0032,.0165),(.0112,.0150),(.0120,.0168),(.0098,.0235),(.0050,.0272),(0,.0282)],5),mat('mcp','#e3172a',.18,coat=.9),(0,0,0),e,32)
    for k in range(11):a=k*2.4;q=.0022+.0075*math.sqrt(k/11);z=.0282-.0100*(q/.0118)**2.3;ball('md',(.0011,.0011,.0005),(q*math.cos(a),q*math.sin(a),z),white,e,10)
for q in((-.112,.022,1.25,.10),(-.020,.030,.95,-.15),(.130,.012,1.05,-.1)):shroom(*q)
# ---- ruler = the race track, finish banner, name sign
def rulerpng():
    W,H=3000,330;im=Image_.new('RGB',(W,H),'#f5c64a');d=ImageDraw_.Draw(im);f=ImageFont_.truetype('permanent-marker.ttf',88)
    for k in range(0,301):
        x=50+k*(W-100)/300;L=105 if k%10==0 else 78 if k%5==0 else 48;d.line((x,0,x,L),fill='#2a1a10',width=6 if k%10==0 else 4)
        if k%10==0 and k%300!=0:d.text((x,165),str(k//10),font=f,fill='#2a1a10',anchor='mm')
    im.save('ruler.png')
from PIL import Image as Image_,ImageDraw as ImageDraw_,ImageFont as ImageFont_
rulerpng();RL=.30;box('rlb',(RL,.032,.0038),(0,RY,RZ-.0021),mat('rulb','#dba63a',.5,coat=.4),TK,.0008);_q=quad('rl',RL,.032,img('rulm','ruler.png',.35),TK,True);_q.location=(0,RY,RZ);B_(_q.data.materials[0],'Coat Weight').default_value=.5
def sign(name,png,w,h,loc,parent,rz=0,stick=.05,c='#d8b46a'):
    e=empty(name,loc,parent);e.rotation_euler=(-.08,0,rz);q=grid('sg',lambda u,v:((u-.5)*w,.0012*math.sin(5*u+v)-.0012,h*v),10,4,img('m_'+name,png,.8),e);grid('sgb',lambda u,v:((.5-u)*w,.0012*math.sin(5*(1-u)+v)-.0004,h*v),10,4,mat('cardb','#f3e6cc',.85),e);tube('sk',[(0,.0016,-stick),(0,.0016,h*.9)],.0016,mat('stk',c,.6),e);return e
SG_R=sign('rocket_','rocket.png',.062,.029,(-.146,-.030,.100),TK,.10);SG_S=sign('shut_','shut.png',.040,.0187,(-.036,-.036,.094),TK,-.12)
FIN=empty('FIN',(.118,RY,RZ),TK);FINB=[];
for a in(-1,1):tube('fp',[(0,a*.022,-.01),(0,a*.022,.064)],.0017,mat('fpl','#d8152c',.4,coat=.5),FIN);ball('fb',.0032,(0,a*.022,.066),brass,FIN,14)
_b=grid('fbn',lambda u,v:(-.0012-.002*math.sin(pi*u),(.5-u)*.044,.0475+.0115*v-.0015*math.sin(pi*u)),16,3,img('finm','finish.png',.7),FIN);_b=grid('fbk',lambda u,v:(.0012-.002*math.sin(pi*u),(u-.5)*.044,.0475+.0115*v-.0015*math.sin(pi*u)),16,3,img('finm2','finish.png',.7),FIN)
RIB=[tube('rb',[(0,-.022,.012),(0,-.010,.011),(0,0,.0115),(0,.010,.011),(0,.022,.012)],.0007,mat('ribb','#ffffff',.5,emit=.3),FIN),tube('rb2',[(0,-.022,.012),(0,-.010,.011),(0,0,.0115)],.0007,mat('ribb','#ffffff'),FIN),tube('rb3',[(0,.022,.012),(0,.010,.011),(0,0,.0115)],.0007,mat('ribb','#ffffff'),FIN)]
ROC=Snail(TK,'rocket')
# ---- the weather: rack, cloud, sun
RK=empty('RK',(0,0,0),A_);BZ=.655
for a in(-1,1):tube('po',[(a*.268,.03,0),(a*.268,.03,BZ+.02)],.0085,OAK,RK);lathe('pf',[(0,0),(.034,0),(.034,.012),(0,.014)],OAK,(a*.268,.03,0),RK,30);ball('pb',.014,(a*.268,.03,BZ+.028),brass,RK,20)
tube('cb',[(-.295,.03,BZ),(.295,.03,BZ)],.0075,OAK,RK)
CL=empty('CL',(-.095,.0,.455),RK);_E=[((-.070,0,-.010),(.046,.046,.040)),((-.028,0,.020),(.054,.052,.052)),((.030,0,.012),(.056,.050,.050)),((.072,0,-.012),(.042,.042,.036)),((0,-.01,-.018),(.080,.050,.034))]
cot=mat('cot','#ffffff',.95,sss=.35);B_(cot,'Subsurface Scale').default_value=.03
for c_,r_ in _E:ball('cl',tuple(.96*q for q in r_),c_,cot,CL,40)
CFM=furmat('cloudf','#dfe6f4','#ffffff',.95);fur('clf',_E,15000,.020,lambda p:(math.sin(p[0]*130+p[2]*90),math.sin(p[1]*120+1),math.cos(p[0]*110+p[2]*140)),CFM,CL,3,.50,.0045,.35,900,.00030,.10)
THR=mat('thr','#e8e2d4',.8);[tube('ct',[(x,0,.03),(x*.9,.03,BZ-.455)],.0010,THR,CL) for x in(-.045,.045)]
def tagob(name,png,parent,loc,w=.098):
    e=empty(name,loc,parent);h=w*.467;g_=empty('tg',(0,0,-.030),e);q=quad('tq',w,h,alpham('m_'+name,png),g_);q.location=(w*.45,-.001,-h*.55);tube('ts',[(0,0,0),(0,0,-.030)],.0009,THR,e);ball('te',.0035,(.0,-.002,-.030),brass,e,12);return e,g_
TGM,TGMg=tagob('tagm','tag_m.png',CL,(-.062,-.056,-.030),.150);TGD_=empty('SUN',(.125,.0,.475),RK)
def suncard():
    v=[];f=[];n=14
    for k in range(n):
        a=2*pi*k/n;b=pi/n*.72;v+=[(.050*math.cos(a-b),0,.050*math.sin(a-b)),(.050*math.cos(a+b),0,.050*math.sin(a+b)),(.094*math.cos(a),0,.094*math.sin(a))];f.append((3*k,3*k+1,3*k+2))
    return v,f
_v,_f=suncard();SRY=fine(mat('ray','#ff8c00',.6,emit=.10),.5,300,.001);o_=mesh('ray',_v,_f,SRY,TGD_,False);o_.modifiers.new('s','SOLIDIFY').thickness=.0025;grid('rr',lambda u,v:((.040+.014*v)*math.cos(2*pi*u),.0012,(.040+.014*v)*math.sin(2*pi*u)),60,1,SRY,TGD_)
SBM=mat('sunb','#ffbe28',.25,emit=1,coat=.3);SBM.cycles.emission_sampling='NONE';ball('sb',.041,(0,-.004,0),SBM,TGD_,48);tube('sc',[(0,0,.09),(0,.03,BZ-.475)],.0025,mat('wire','#d8152c',.5),TGD_);lathe('sk',[(.013,0),(.015,.02),(.008,.03),(0,.03)],brass,(0,0,.040),TGD_,24)
TGD,TGDg=tagob('tagd','tag_d.png',TGD_,(-.066,-.034,-.055),.140);PSUN=ptl('psun',.045)
def sun(k):next(n for n in SBM.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=.10+2.2*k;point(PSUN,(.115,-.16,.36),3.2*k,'#ffd071')
# ---- raincoats: sitting, from behind (look to +y)
def coat(name,x,y,zs,k,c,ears=False,hood_=True):   # zs = seat height; hands in the lap, so only the sleeves show
    e=empty(name,(x,y,zs),A_);e.scale=(k,)*3;m=mat('pvc'+c,c,.34,coat=.55,emit=.035);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=9;t.inputs['Detail'].default_value=1.5;t.inputs['Distortion'].default_value=.6;L.new(tc.outputs['Object'],t.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.25;b.inputs['Distance'].default_value=.018;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));dk=mat('seam'+c,'#e39a00',.45,coat=.4)
    Z=smoothT([(-.085,.200),(-.04,.192),(.05,.172),(.14,.152),(.22,.142),(.275,.132),(.310,.105),(.335,.070),(.355,.055)],5)
    def body(u,v):
        q=v*(len(Z)-1);i_=min(len(Z)-2,int(q));w=q-i_;z,r=[Z[i_][n]*(1-w)+Z[i_+1][n]*w for n in(0,1)];a=2*pi*u;f=(1-v)**1.6;r*=1+f*(.050*math.cos(a*8+.6)+.030*math.cos(a*5+2));sx=abs(math.cos(a))**.9*math.copysign(1,math.cos(a));return(r*sx,r*.80*math.sin(a),z+.010*f*math.cos(a*8+.6))
    grid('cb',body,110,50,m,e);tube('hem',[body(u/40,0) for u in range(40)],.0042,dk,e,cyc=True);tube('yk',[tuple(1.012*q if n<2 else q for n,q in enumerate(body(.52+.46*u/20,.60-.05*math.sin(pi*u/20)))) for u in range(21)],.0030,dk,e)
    for a in(-1,1):tube('sl',[(a*.088,.0,.292),(a*.150,.0,.262),(a*.186,.02,.170),(a*.192,.065,.085),(a*.150,.165,.060),(a*.07,.22,.060)],.050,m,e,[.95,1.05,1.0,.95,.92,.9],10)
    if not hood_:
        for a in range(3):grid('hb%d'%a,lambda u,v,a=a:((.098-.012*a+.016*math.sin(pi*v))*math.cos(pi*(1+u)),(.080-.008*a+.030*math.sin(pi*v)*(1-.3*a))*math.sin(pi*(1+u))-.012,.300+.020*a-.052*v+.060*v*(1-abs(2*u-1))*0),30,12,m,e)
        h_,hh=head(e,(0,.012,.475),'#4a2410','#a8602c','bun',5);h_.scale=(1.22,1.18,1.14);return e,hh,m
    hd=empty('hd',(0,.0,.345),e)
    def hood(d):
        x_,y_,z_=d;bk=max(0,-y_);return(x_*.110*(1-.10*max(0,-z_)),y_*.112+.012,.095+z_*.112+.010*bk*max(0,z_)-.0)
    ball('hdm',1,(0,0,0),m,hd,64,hood);lathe('nk',spl([(.068,-.018),(.084,-.006),(.092,.016),(.088,.034)],4),m,(0,.008,0),hd,48)
    tube('hs',[(0,hood((0,-math.cos(q),math.sin(q)))[1]-.0012*math.cos(q),hood((0,-math.cos(q),math.sin(q)))[2]+.0012*math.sin(q)) for q in np.linspace(-.75,2.2,26)],.0028,dk,hd);tube('hl',[(-.012,-.088,.005),(-.010,-.100,-.018),(.010,-.100,-.018),(.012,-.088,.005)],.0032,dk,hd)
    if ears:
        pm=furmat('pig','#6a3a16','#d08a44',.5)
        pgm=mat('pgm','#8a4f22',.7)
        for a in(-1,1):
            X0,Y0=a*.118,-.072
            tube('pgs',[(a*.070,-.052,.030),(a*.098,-.070,.020),(X0,Y0,.004)],.015,pgm,hd,[1,.9,.75]);fur('pgt',[((a*.094,-.066,.020),(.028,.018,.018))],900,.030,(a*1.0,-.1,-.55),pm,hd,40+a,.06,.001,.5,None,.0008,.2)
            ball('pgr',(.0185,.0185,.0115),(X0,Y0,-.002),mat('bob','#e0182d',.35,coat=.6),hd,24)
            ball('pgb',(.021,.021,.050),(X0+a*.006,Y0-.004,-.060),pgm,hd,20);fur('pig',[((X0+a*.006,Y0-.004,-.055),(.024,.024,.050))],4200,.060,(a*.12,-.05,-1),pm,hd,20+a,.07,.0025,.65,None,.0009,.35)
    if 0:
        for a in(-1,1):o=ball('ea',(.034,.014,.034),(a*.072,.006,.196),m,hd,32);o.rotation_euler=(0,a*.45,0);tube('er',[(a*.072+.034*math.sin(q+a*.45),-.003,.196+.034*math.cos(q+a*.45)) for q in np.linspace(-1.9,1.9,16)],.0026,dk,hd)
    return e,hd,m
skin=mat('skin','#f2b893',.5,sss=.25);prl=mat('pearl','#fff7ea',.18,coat=1,sss=.2)
def head(parent,at,c1,c2,style,seed=1):
    p=empty('hp',at,parent);p.scale=(1.16,1.12,1.08);e=empty('hd',(0,0,0),p);ball('sc',(.074,.092,.100),(0,0,0),skin,e);ball('nk',(.044,.046,.11),(0,-.005,-.115),skin,p)
    for a in(-1,1):o=ball('er',(.013,.022,.034),(a*.089,.004,-.018),skin,e,20);o.rotation_euler=(0,0,a*.35);style=='bun' and ball('pe',.0135,(a*.094,-.006,-.058),prl,e,20)
    m=furmat('hr'+c1,c1,c2,.5);bc=np.array((0,-.045,.118) if style=='bun' else (0,-.105,.030));E=[((0,-.006,.012),(.078,.096,.102))]
    fur('hair',E,7500,.055,lambda q:(bc-q)/np.linalg.norm(bc-q),m,e,seed,.03,.0010,.35,None,.00065,.0,lambda P:(P[:,1]<.045+.6*(P[:,2]))&(P[:,2]>-.070-.25*(P[:,1]+.05)))
    if style=='bun':
        fur('bun',[(tuple(bc+np.array((0,-.004,.010))),(.043,.043,.032))],5200,.050,lambda q:(-(q-bc)[1],(q-bc)[0],.25),m,e,seed+1,.06,.0012,.35,None,.00065,.0);tube('bb',[(bc[0]+.040*math.cos(k*pi/8),bc[1]+.040*math.sin(k*pi/8),bc[2]-.016) for k in range(16)],.0055,mat('scr_','#ff4e7a',.5),e,cyc=True)
    else:fur('tail',[((0,-.128,-.035),(.030,.030,.085))],5200,.095,(0,-.10,-1),m,e,seed+2,.10,.004,.6,None,.00065,.5);tube('bb',[(.020*math.cos(k*pi/8),-.112+.018*math.sin(k*pi/8),.034) for k in range(16)],.007,mat('scb','#ffd21f',.5),e,cyc=True)
    return p,e

def stool(x,y,k,zf=-.78,zs=-.46):
    e=empty('sto',(x,y,zs),A_);lathe('ss',spl([(0,-.03),(.15,-.03),(.165,-.018),(.165,-.006),(.15,.0),(0,.0)],3),OAK,(0,0,0),e,44).scale=(k,k,1);[tube('sl',[(.10*k*math.cos(a),.10*k*math.sin(a),-.02),(.17*k*math.cos(a),.17*k*math.sin(a),zf-zs)],.012,OAK,e) for a in(.8,2.35,3.93,5.5)];tube('sr',[(.145*k*math.cos(q*pi/10),.145*k*math.sin(q*pi/10),(zf-zs)*.62) for q in range(20)],.007,OAK,e,cyc=True);return e
def boots(x,y,z,c,k,parent=None):
    e=empty('bt',(x,y,z),parent or A_);out=[]
    for a in(-1,1):w_=welly(e,c,k);w_.location=(a*.060,.10,0);w_.rotation_euler=(.0,0,pi+a*.14);tube('sh',[(0,.15,.26*1),(0,.15,.42)],.040,mat('tig','#3a57c8',.95,sheen=.4),w_);out.append(w_)
    return e,out
YEL='#ffcf00'
KID,KHD,KM=coat('KID',0,-.455,-.345,.86,YEL,True);KST=stool(0,-.455,.72,-.78,-.345);KB,KBs=boots(0,-.42,-.66,'#e0182d',.62)
MUM,MHD,MMa=coat('MUM',.27,-.50,-.385,1.16,YEL,False,False);MST=stool(.27,-.50,.92,-.78,-.385);MB,MBs=boots(.27,-.44,-.775,'#1c62d8',.95)
# paper snow on threads
SNW=[];_r=random.Random(8);fl_m=alpham('flk','s_flake.png',.8)
for k in range(16):
    e=empty('fk',(0,0,0),A_);s_=_r.uniform(.030,.062);q=quad('fq',s_,s_,fl_m,e);q.location=(0,0,-s_);tube('ft',[(0,0,0),(0,0,.9)],.00032,THR,e);SNW.append((e,_r.uniform(-.27,.27),_r.uniform(-.34,.02),_r.uniform(0,1),_r.uniform(0,6)))
def snow(t,t0,on=True):   # comes down from above on its threads and stays hanging
    for i,(e,x,y,d,p) in enumerate(SNW):
        tree(e,on)
        if not on:continue
        a=max(0,t-t0-d*.5);z=.95-(.95-(.18+.42*((i*.37)%1)))*(1-math.exp(-a*2.6));e.location=(x,y,z);e.rotation_euler=(.06*math.sin(t*1.3+p),.08*math.sin(t*1.1+p*2),p+.9*math.sin(t*.8+p))
DA=Drops(620,DRM,A_);DA.set([])
def rain(t,P,t0,t1,n=170,floor=None,zt=.405,sz=1.0):   # fine rain out of the cloud, only t0..t1
    R=np.random.default_rng(7);X=R.uniform(-1,1,(n,2));ph=R.uniform(0,1,n);T_=.265
    for i in range(n):
        x,y=CL.location.x+.078*X[i,0],.040*X[i,1]*math.sqrt(max(0,1-X[i,0]**2));c_=math.floor((t-t0)/T_-ph[i]);a=(t-t0)-(c_+ph[i])*T_
        if c_<0 or t-a>t1:continue
        x+=.010*math.sin(i*7.1+c_*3.3);y+=.008*math.sin(i*3.7+c_*5.1);zf=floor(x,y) if floor else hg(x,y)+.004;z=zt-4.9*a*a-.35*a
        if z>zf:P.append((x,y,z,.0012*sz,(5+14*a)))
        elif (i+c_)%3==0:splash(P,(x,y,zf),a-((-.35+math.sqrt(.1225+19.6*(zt-zf)))/9.8),5,.34,.0009*(.5+.5*sz),(i*31+c_)%997,.16)
# ================================================================== C the chart on the wall (x=20)
CC=setcol('C');C_=empty('C',(20,0,0));grid('cw',lambda u,v:(-.6+1.2*u,0,-.5+1.2*v),2,2,wallm,C_,lambda u,v:((1.2*u+.1)/.62,(1.2*v+.43)/.62))
def pinned(name,png,w,h,x,z,rz,parent):
    e=empty(name,(x,-.004,z),parent);e.rotation_euler=(0,rz,0);grid('pp',lambda u,v:((u-.5)*w,-.010*(1-v)**3-.003*math.sin(6*u)*(1-v),(v-1)*h),20,20,img('m_'+name,png,.85),e)
    for a in(-1,1):q=box('tp',(.055,.0006,.022),(a*w*.44,-.0022,-.004),mat('tape','#ffe9a8',.5,coat=.3),e,0,(0,a*-.6,0))
    return e
CHT=pinned('chart','chart.png',.42,.45,0,.21,.02,C_);FRI=pinned('friday','friday.png',.24,.24,.0,.12,-.05,C_);BX=json.load(open('chart.json'));STK=[]
for k,(u,v) in enumerate(BX):
    e=empty('st',((u-.5)*.42,-.0045-.010*(1-v)**3,(v-1)*.45),CHT);a=quad('sq',.047,.047,alpham('sdrop' ,'s_drop.png',.25) if k==0 else STK[0][1].data.materials[0],e);b=quad('sw',.052,.052,alpham('sqm','s_q.png',.6) if k==0 else STK[0][2].data.materials[0],e);a.location=(0,-.001,-.0235);b.location=(0,-.001,-.026);a.rotation_euler=b.rotation_euler=(0,_r.uniform(-.25,.25),0);STK.append((e,a,b))
# ================================================================== D the desert (x=60), for years
CD=setcol('D');D_=empty('D',(60,0,0));def_sand=mat('sand','#eda964',.95);_N,_L=nodes(def_sand);_t=_N.new('ShaderNodeTexImage');_t.image=bpy.data.images.load(I('sand_h.png'));_t.image.colorspace_settings.name='Non-Color';_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.55;_b.inputs['Distance'].default_value=.004;_L.new(_t.outputs[0],_b.inputs['Height']);_L.new(_b.outputs[0],B_(def_sand,'Normal'))
hd_=lambda x,y:.010*nn(x,y,6)+.05*nn(x,y,1.4)*min(1,max(0,(y-.10)/.5))+.10*max(0,min(1,(y-.5)/1.5))*(1+nn(x,y,1.0))
grid('sa',lambda u,v:(lambda x,y:(x,y,hd_(x,y)))(-1.6+3.2*u,-.40+3.4*v*v+.0*v),140,150,def_sand,D_,lambda u,v:((-1.6+3.2*u)/.30,(-.4+3.4*v*v)/.30))
RCK=ball('rk',1,(.050,.045,.012),fine(mat('rock','#b8683c',.9),1.0,60,.006),D_,80,lambda d:tuple(q*(.085,.058,.062)[i]*(1+.30*nz.noise(V(d)*1.7)+.12*nz.noise(V(d)*4.5)) for i,q in enumerate(d)))
def cactus(x,y,s_):
    e=empty('cac',(x,y,hd_(x,y)-.01),D_);e.scale=(s_,)*3;g_=mat('cac','#3f8f4e',.6)
    def arm(P,r):
        W_=Worm.__new__(Worm);q=Path_(P);grid('ca',lambda u,v:q(u*2*pi,v,r),40,30,g_,e)
    def Path_(P):
        P=[V(p) for p in P];n=len(P)-1
        def f(a,v,r):
            i=min(n-1,int(v*n));w=v*n-i;c=P[i].lerp(P[i+1],w);d=(P[i+1]-P[i]).normalized();s1=d.cross(V((0,1,0))).normalized();s2=s1.cross(d);rr=r*(1+.13*math.cos(a*9))*min(1,math.sqrt(max(0,1-max(0,(v-.86)/.14)**2))+.001);return tuple(c+s1*rr*math.cos(a)+s2*rr*math.sin(a))
        return f
    arm([(0,0,0),(0,0,.25),(0,0,.5)],.055);arm([(.03,0,.17),(.13,0,.18),(.145,0,.24),(.145,0,.36)],.034);arm([(-.03,0,.24),(-.11,0,.25),(-.125,0,.30),(-.125,0,.40)],.030)
cactus(-.52,1.35,1.0);cactus(.62,1.9,1.15);cactus(-.05,2.5,.8)
SKYM=bpy.data.materials.new('sky');SKYM.use_nodes=True;_n=SKYM.node_tree;[_n.nodes.remove(x) for x in list(_n.nodes)];_tc=_n.nodes.new('ShaderNodeTexCoord');_sp=_n.nodes.new('ShaderNodeSeparateXYZ');SKR=_n.nodes.new('ShaderNodeValToRGB');_em=_n.nodes.new('ShaderNodeEmission');_ou=_n.nodes.new('ShaderNodeOutputMaterial');_n.links.new(_tc.outputs['UV'],_sp.inputs[0]);_n.links.new(_sp.outputs[1],SKR.inputs[0]);_n.links.new(SKR.outputs[0],_em.inputs[0]);_n.links.new(_em.outputs[0],_ou.inputs[0]);SKYM.cycles.emission_sampling='NONE'
_q=quad('sky',8,5,SKYM,D_);_q.location=(0,3.1,-.6);SBL=ball('sun',.16,(0,3.0,1),emi('sunD','#fff2b0',5),D_,30);_r2=random.Random(2);STA=empty('STA',(0,3.05,0),D_);[ball('s',_r2.uniform(.006,.014),(_r2.uniform(-2,2),0,_r2.uniform(.35,3)),emi('starD','#ffffff',6),STA,6) for _ in range(150)]
DSH=Shell(D_);DSH.place((-.030,-.060,.0085),(.30,-.90,.20),(-.45,.12,.85),1.25);DSH.seal(1)
def sky(u):   # u 0..1 = one day
    n=max(0,min(1,(-math.cos(2*pi*u)+.15)/.45));lo=[a+(b-a)*n for a,b in zip(lin('#2a1f66'),lin('#ffc98a'))];hi=[a+(b-a)*n for a,b in zip(lin('#05061f'),lin('#2f8fe6'))];SKR.color_ramp.elements[0].position=.14;SKR.color_ramp.elements[1].position=.62;SKR.color_ramp.elements[0].color=lo;SKR.color_ramp.elements[1].color=hi
    a=(u-.25)*2*pi;SBL.location=(-1.35*math.cos(a),3.0,-.15+1.75*math.sin(a));tree(STA,n<.55);return n,a
# ================================================================== P the phone on the red desk (x=40)
CP=setcol('P');P_=empty('P',(40,0,0));box('pt',(1.2,1.2,.04),(0,0,-.02),DSK,P_,0);KEYS=['st']+['k%d'%k for k in KN]+['c1','c2','l0','l1']
DEC=[];PH,SC=phone(KEYS,P_);PH.location=(0,0,.001)
for x,y,a in((-.066,.060,.3),(.070,-.045,-.4),(-.072,-.055,-.2),(.066,.088,.5)):q=quad('ds',.040,.040,bpy.data.materials['sdrop'],P_,True);q.location=(x,y,.0012);q.rotation_euler=(0,0,a);DEC.append(q)
def crayon_(x,y,a,c):e=empty('cr',(x,y,.0052),P_);e.rotation_euler=(0,pi/2,a);m=mat('cry'+c,c,.45,coat=.3);lathe('cb',[(0,-.035),(.005,-.035),(.005,.028),(.0035,.030),(.0012,.040),(0,.040)],m,(0,0,0),e,20);lathe('cw',[(.0052,-.026),(.0052,.020)],mat('cryw'+c,c,.9),(0,0,0),e,20)

