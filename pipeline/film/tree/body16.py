# ================================================================== LAST YEAR'S CHRISTMAS TREE (metres; floor z=0, wall y=0, tree at (0,-.62), camera looks to +y)
from scipy.interpolate import CubicSpline
import random
from PIL import Image as PI,ImageDraw as PD,ImageFilter as PF_
SC=420
def I(p):return os.path.abspath(p)
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
def emi(n,c,k):m=mat(n,c,.6,emit=k);m.cycles.emission_sampling='NONE';return m
#WOOD
#STRANDS
#FURMAT
LC=bpy.data.collections.new('light');S.collection.children.link(LC);col=LC
SUN=bpy.data.lights.new('sun','SUN');SUN.angle=.02;SO=link(bpy.data.objects.new('sun',SUN))
FL=area('fill',(0,0,1),(0,0,0),1,1.5,'#ffffff');F2=area('fill2',(0,0,1),(0,0,0),1,.5,'#ffffff');F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff')
def fill(L,loc=(0,0,1),tgt=(0,0,0),e=0,size=1,c='#ffffff'):L.data.energy=e;L.data.size=size;L.data.color=lin(c)[:3];L.location=loc;L.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();L.hide_render=bool(e<=0)
def pt(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
P1,P2=pt('p1'),pt('p2',.05)
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
CA=setcol('A');A=empty('A',(0,0,0))
# ---- an invisible window in front of the sun: bars and a few leaves, seen by shadow rays only
GB=empty('gb',(0,0,0));_g=[];gm=mat('gobo','#000000',1)
def ghost(o):
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    return o
for x in(-1.9,-.0,1.9):_g.append(ghost(box('gx',(.07 if x==0 else 2.7,.02,4.0),(x,0,0),gm,GB,0)))
for z in(-1.75,.15,1.95):_g.append(ghost(box('gz',(4.2,.02,.055 if z==.15 else 1.4),(0,0,z),gm,GB,0)))
def sun_(e,c='#ffffff',az=230,el=40,at=(0,0,1),k=1.0,win=True,soft=.012):
    d=V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))));SUN.energy=e;SUN.angle=soft;SUN.color=lin(c)[:3];SO.rotation_euler=d.to_track_quat('Z','Y').to_euler();SO.hide_render=e<=0
    GB.location=V(at)+d*2.6;GB.rotation_euler=d.to_track_quat('Y','Z').to_euler();GB.scale=(k,1,k)
    for o in _g:o.hide_render=not(win and e>0)
    return d
# ---- room
def tilem(name,png,h,rough,coat,bump=.4):
    m=imgmat(name,I(png),0,rough);N,L=nodes(m);B_(m,'Coat Weight').default_value=coat
    if h:t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(I(h));t.image.colorspace_settings.name='Non-Color';b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.003;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'))
    return m
def uvs(o,su,sv):l=o.data.uv_layers[0];[setattr(q,'uv',(q.uv[0]*su,q.uv[1]*sv)) for q in l.data];return o
flm=tilem('flm','floor.png','floor_h.png',.42,.25);FLR=uvs(quad('floor',7.2,4.8,flm,A,True),3.6,2.4);FLR.location=(0,-2.4,0)
wpm=tilem('wpm','wallp.png',None,.85,0)
WX0,WX1,WZ0,WZ1=-1.52,-.62,.86,2.36   # window hole
for x0,x1,z0,z1 in((-3.6,WX0,0,3.0),(WX1,3.6,0,3.0),(WX0,WX1,0,WZ0),(WX0,WX1,WZ1,3.0)):
    o=quad('wall',x1-x0,z1-z0,wpm,A);o.location=((x0+x1)/2,0,z0);l=o.data.uv_layers[0]
    for q,(u,v) in zip(l.data,((x0,z0),(x1,z0),(x1,z1),(x0,z1))):q.uv=(u/1.0,v/1.0)
wht=mat('wht','#fbf8f0',.40,coat=.25);box('sk',(7.2,.022,.15),(0,-.011,.075),wht,A,.006);box('sk2',(7.2,.030,.03),(0,-.015,.155),wht,A,.008)
WIN=empty('win',(0,0,0),A)
for x in(WX0,WX1):box('wj',(.05,.16,WZ1-WZ0),(x,.05,(WZ0+WZ1)/2),wht,WIN,.006)
for z in(WZ1,):box('wj',(WX1-WX0+.05,.16,.05),((WX0+WX1)/2,.05,z),wht,WIN,.006)
box('wsl',(WX1-WX0+.20,.26,.045),((WX0+WX1)/2,-.02,WZ0-.02),wht,WIN,.012)
box('wm',(.035,.04,WZ1-WZ0),((WX0+WX1)/2,.07,(WZ0+WZ1)/2),wht,WIN,.006);box('wm2',(WX1-WX0,.04,.035),((WX0+WX1)/2,.07,WZ0+.95),wht,WIN,.006)
for sx,x in((-1,WX0),(1,WX1)):box('arch',(.085,.03,WZ1-WZ0+.17),(x+sx*.04,-.012,(WZ0+WZ1)/2),wht,WIN,.008)
box('arch',(WX1-WX0+.25,.03,.09),((WX0+WX1)/2,-.012,WZ1+.045),wht,WIN,.008)
OUT={}
for k in('jan','feb','apr','jul','oct','dec0','dec1','dec2','dec3','dec4'):
    m=imgmat('o_'+k,I(f'w_{k}.png'),1.0,1);m.cycles.emission_sampling='NONE';q=quad('out',2.4,3.2,m,WIN);q.location=((WX0+WX1)/2,.80,.10);q.visible_shadow=False;q.visible_diffuse=False;OUT[k]=q
def outside(k,g=1.0):
    for q,o in OUT.items():o.hide_render=q!=k
    B_(OUT[k].data.materials[0],'Emission Strength').default_value=g
# mustard curtains, on a brass pole
cum=mat('curt','#ffc21f',.9,sheen=.5,bump=.25,scale=400)
def curtain(x0,x1,sd):
    return grid('cur',lambda u,v:(x0+(x1-x0)*u+.012*math.sin(v*5+u*20),-.075+.030*math.sin(u*2*pi*5.5+sd)+.012*math.sin(u*2*pi*11+v*3),2.50-2.42*v),150,24,cum,WIN)
curtain(-1.86,-1.46,0);curtain(-.68,-.44,1.3);tube('pole',[(-1.95,-.075,2.52),(-.36,-.075,2.52)],.013,brass,WIN)
for x in(-1.96,-.35):ball('fin',.028,(x,-.075,2.52),brass,WIN,24)
# white cast-iron radiator
RAD=empty('rad',(.98,-.10,0),A);rdm=mat('rdm','#f6f3ea',.30,coat=.5)
for i in range(9):
    x=(i-4)*.082
    for y in(-.035,.035):tube('rc',[(x,y,.13),(x,y,.18),(x,y,.62),(x,y,.67)],.021,rdm,RAD)
    for z in(.13,.665):ball('rb',(.036,.072,.050),(x,0,z),rdm,RAD,24)
for z in(.13,.665):tube('rp',[(-.36,0,z),(.36,0,z)],.020,rdm,RAD)
tube('vp',[(-.36,0,.13),(-.43,0,.13),(-.46,0,.11),(-.46,0,.0)],.013,mat('cop','#d8d2c4',.3,metal=.8),RAD);lathe('valve',[(0,0),(.022,0),(.026,.01),(.026,.055),(.018,.065),(0,.066)],wht,(-.46,0,.13),RAD,24)
# ---- THE TREE ------------------------------------------------------------
TX=empty('TX',(0,-.62,0),A);TR=empty('TR',(0,0,0),TX);R0=np.random.default_rng(12)
bark=mat('bark','#7a5638',.92,bump=.9,scale=70,c2='#54392a');red=mat('potr','#d9141f',.22,coat=.9)
POT=empty('pot',(0,0,0),TX);lathe('pt',spl([(.0,.004),(.105,.004),(.112,.012),(.150,.27),(.158,.285),(.160,.297),(.150,.300),(.144,.285),(.136,.24)],6),red,(0,0,0),POT,64);lathe('so',[(0,.262),(.08,.262),(.142,.250)],mat('soil','#3a271a',1,bump=1,scale=60),(0,0,0),POT,40)
for a in(0,pi):tube('hd',[(.150*math.cos(a),.150*math.sin(a),.25),(.19*math.cos(a),0,.265),(.195*math.cos(a),0,.21),(.146*math.cos(a),0,.20)],.007,brass,POT)
HT_=1.62;TRK=tube('trunk',[(0,0,.22),(.006,.0,.60),(-.006,.004,1.1),(.0,0,HT_)],.021,bark,TR,rad=[1.15,1.0,.62,.22])
WD_,ND=[],[]   # wood strands (3 points), needle seats
def seg(p,q,sag=0):m=(p+q)/2;m=m+np.array([0,0,-sag]);return [p,m,q]
twig=[];lev=np.linspace(.50,1.50,11);TIPS=[]
for i,z in enumerate(lev):
    L=.50*(1-(z-.50)/1.10)**.82+.05;n=9 if i<4 else 8 if i<8 else 6;up=.10+.35*(i/10)
    for j in range(n):
        a=2*pi*(j+.5*(i%2)+R0.uniform(-.18,.18))/n;l=L*R0.uniform(.86,1.08);d=np.array([math.cos(a),math.sin(a),0]);p0=np.array([0,0,z])+d*.01;tip=p0+d*l+np.array([0,0,up*l]);mid=p0+d*l*.55+np.array([0,0,up*l*.25-.012]);TIPS.append((tip,i,a))
        main=[p0,mid,tip];WD_.append((main,1.0));B=lambda s:(1-s)**2*p0+2*s*(1-s)*(2*mid-.5*(p0+tip))+s*s*tip
        P=[(B(s),B(min(1,s+.03))-B(s-.03)) for s in np.linspace(.16,1,int(l/.012))];ND+=P
        k=max(2,int(l/.062))
        for q in range(k):
            s=.26+.66*(q+.5)/k;b=B(s);side=np.cross(d,[0,0,1]);lt=l*.42*(1-s*.62)*R0.uniform(.8,1.15)
            for sg_ in(-1,1):
                dd=d*.72+side*sg_*.70+np.array([0,0,.10+R0.uniform(-.12,.12)]);dd/=np.linalg.norm(dd);e=b+dd*lt;WD_.append(([b,(b+e)/2+np.array([0,0,-.004]),e],.55));ND+=[(b+dd*lt*v,dd) for v in np.linspace(.12,1,max(3,int(lt/.011)))]
WOOD=[]
for w_ in(1.0,.55):
    for lo in(0,1):X=np.array([[*m] for m,k in WD_ if k==w_ and (m[0][2]<.70)==bool(lo)]);WOOD.append(strandsob(X,[.0066*w_,.0048*w_,.0024*w_],bark,TR))
for v in np.linspace(1.50,HT_,14):ND.append((np.array([0,0,v]),np.array([0,0,1.])))
Pn=np.array([p for p,_ in ND]);Dn=np.array([d/np.linalg.norm(d) for _,d in ND]);PER=11;M=len(Pn)*PER
idx=np.repeat(np.arange(len(Pn)),PER);r_=R0.normal(size=(M,3));dv=Dn[idx];r_-=dv*(r_*dv).sum(1)[:,None];r_/=np.linalg.norm(r_,axis=1)[:,None];nd=r_*.82+dv*.62+np.array([0,0,.14]);nd/=np.linalg.norm(nd,axis=1)[:,None];nb=Pn[idx]+dv*R0.uniform(-.006,.006,M)[:,None];nl=R0.uniform(.017,.026,M)[:,None]
_pr=R0.random(M)+10*(nb[:,2]<.70)*(R0.random(M)<1);_n=int((nb[:,2]>=.70).sum());_o=np.argsort(_pr);perm=np.concatenate([_o[:5200],R0.permutation(_o[5200:])]);nb,nd,nl=nb[perm],nd[perm],nl[perm];NX=np.stack([nb,nb+nd*nl*.5+np.array([0,0,.0006]),nb+nd*nl],1)
ndm=furmat('needle','#1f5a2a','#4f9a45',.45);_rp=next(n for n in ndm.node_tree.nodes if n.type=='VALTORGB').color_ramp
CH=[0,60,400,1200,2600,5200,9000,15000,24000,36000,52000,M];CH=[c for c in CH if c<M]+[M];NO=[strandsob(NX[a:b],[.00085,.00075,.0003],ndm,TR) for a,b in zip(CH,CH[1:])]
NCOL=((0,'#8a5a2a','#c99a4a'),(1200,'#80622c','#c2a24c'),(5200,'#5d6a2a','#a3a848'),(24000,'#35662c','#6fa048'),(60000,'#174f26','#469545'))
def needles(k,colour=None):   # k = how many are left
    for (a,b),o in zip(zip(CH,CH[1:]),NO):o.hide_render=a>=k-1e-6
    q=[c for c in NCOL];c0=c1=q[0]
    kk=k if colour is None else colour
    for i in range(len(q)-1):
        if q[i][0]<=kk<=q[i+1][0]:u=(kk-q[i][0])/(q[i+1][0]-q[i][0]);A0=lin(q[i][1]),lin(q[i+1][1]);A1=lin(q[i][2]),lin(q[i+1][2]);break
    else:u=1;A0=(lin(q[-1][1]),)*2;A1=(lin(q[-1][2]),)*2
    _rp.elements[0].color=tuple(x*(1-u)+y*u for x,y in zip(*A0));_rp.elements[1].color=tuple(x*(1-u)+y*u for x,y in zip(*A1))
# needles on the floor
lm=furmat('litter','#8a5a22','#c89a44',.6);n=5200;rr=np.abs(R0.normal(size=n))*.30+.10;an=R0.uniform(0,2*pi,n);fx_=rr*np.cos(an);fy=rr*np.sin(an)*.8;b_=R0.uniform(0,pi,n);l=R0.uniform(.008,.013,n);z=R0.uniform(.0012,.004,n)
_L=np.stack([np.stack([fx_-l*np.cos(b_),fy-l*np.sin(b_),z],1),np.stack([fx_,fy,z+.001],1),np.stack([fx_+l*np.cos(b_),fy+l*np.sin(b_),z],1)],1);LIT=[strandsob(_L[a:b],[.0011,.0010,.0006],lm,TX) for a,b in((0,900),(900,2400),(2400,5200))]
def litter(k):
    for i,o in enumerate(LIT):o.hide_render=i>=k
# falling needles: one mesh, moved with numpy
FN=700;fme=bpy.data.meshes.new('fall');fme.from_pydata([(0,0,-9)]*(FN*4),[],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(FN)]);FALL=link(bpy.data.objects.new('fall',fme),TX,mat('fneed','#e8b858',.6))
rf=np.random.default_rng(5);fi=rf.integers(0,M,FN);f0=nb[fi]+np.array([0,0,-.01]);fu=rf.random(FN);fv=rf.normal(size=(FN,2))*.10;fs_=rf.uniform(4,11,FN);fph=rf.uniform(0,6.28,(FN,2))
def fall(t,ts,num=FN,g=2.6):   # ts = start time of every needle (array) ; before = hidden, after = lies on the floor
    a=t-ts;on=(a>0)&(np.arange(FN)<num);z=f0[:,2]-.5*g*a*a;hit=z<.006;ta=np.where(hit,np.sqrt(np.maximum(0,2*(f0[:,2]-.006)/g)),a);p=np.stack([f0[:,0]+fv[:,0]*ta*1.3+.012*np.sin(ta*fs_+fph[:,0]),f0[:,1]+fv[:,1]*ta,np.maximum(z,.006)],1);th=fph[:,0]+np.where(hit,0,1)*a*fs_;ph=np.where(hit,.0,np.sin(a*fs_*.7+fph[:,1])*1.2)
    d=np.stack([np.cos(th)*np.cos(ph),np.sin(th)*np.cos(ph),np.sin(ph)],1)*.016;w=np.stack([-np.sin(th),np.cos(th),0*th],1)*.0023;q=np.stack([p-d-w,p+d-w,p+d+w,p-d+w],1);q[~on]=(0,0,-9);fme.vertices.foreach_set('co',q.reshape(-1).astype('f4'));fme.update();FALL.hide_render=not bool(on.any())
FALL.hide_render=True
# ---- the star (always on)
gold=mat('goldp','#ffcf3a',.32,metal=.55,bump=.5,scale=90);STAR=empty('star',(0,0,HT_+.075),TR)
def starm(r,d,p,m):
    v=[(0,-d,0),(0,d,0)]+[((r if i%2==0 else r*.45)*math.sin(i*pi/5),0,(r if i%2==0 else r*.45)*math.cos(i*pi/5)) for i in range(10)];return mesh('st',v,[(0,2+(i+1)%10,2+i) for i in range(10)]+[(1,2+i,2+(i+1)%10) for i in range(10)],m,p,False)
starm(.115,.028,STAR,gold);tube('sts',[(0,0,-.09),(0,0,0)],.006,gold,STAR)
def seatpts(n,zmin,zmax,front=True,seed=1,minz=.10):   # hanging places at the tips of the branches
    r=random.Random(seed);C=[(t,i,a) for t,i,a in TIPS if zmin<=t[2]<=zmax and (not front or math.sin(a)<.25)];r.shuffle(C);out=[]
    for t,i,a in C:
        if all(np.linalg.norm(t-q)>minz for q in out):out.append(t)
        if len(out)>=n:break
    return out
DR={k:empty('dr_'+k,(0,0,0),TR) for k in('xmas','feb','apr','jul','oct','new')}
wire=mat('wire','#d9c48a',.4,metal=.8)
def hang(p,t,d):tube('hw',[tuple(t+np.array([0,0,.004])),tuple(t+np.array([0,-.004,-d*.5])),tuple(t+np.array([0,0,-d]))],.0011,wire,p)
# Christmas: baubles and lights
for i,t in enumerate(seatpts(24,.5,1.55,True,3,.13)):
    c=('#e0142c','#ffb800','#1b6fe0','#e0142c','#ff5fa8')[i%5];hang(DR['xmas'],t,.03);ball('bb',.037,tuple(t+np.array([0,0,-.066])),mat('bb'+c,c,.12,metal=.55,coat=1),DR['xmas'],28);lathe('bc',[(0,.0),(.010,0),(.010,.012),(0,.012)],brass,tuple(t+np.array([0,0,-.031])),DR['xmas'],14)
def lights(parent,turns,cols,g,n=80,seed=2):
    P=[]
    for i in range(n*4+1):u=i/(n*4);z=.52+1.02*u;r=(.50*(1-(z-.50)/1.10)**.82+.05)*.97;a=2*pi*turns*u-pi/2;P.append((r*math.cos(a),r*math.sin(a),z+.02+.012*math.sin(i*1.7)))
    tube('lw',P,.0016,mat('lwire','#1f4a2a',.6),parent)
    for i in range(n):x,y,z=P[i*4];ball('lb',(.0085,.0085,.013),(x,y,z-.010),emi('lb'+cols[i%len(cols)],cols[i%len(cols)],g),parent,10)
lights(DR['xmas'],6,['#ffc46a'],9)
# Valentine's: paper hearts
def heart(p,loc,s,m,ry=0,rz=0):
    n=40;P=[(16*math.sin(t)**3/17,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in [i*2*pi/n for i in range(n)]];v=[(x*s,-.004,z*s) for x,z in P]+[(x*s,.004,z*s) for x,z in P];o=mesh('ht',v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],m,p,False);o.location=loc;o.rotation_euler=(0,ry,rz);return o
hr_=random.Random(5)
for i,t in enumerate(seatpts(26,.5,1.5,True,7,.125)):s=hr_.uniform(.050,.075);hang(DR['feb'],t,.03);heart(DR['feb'],tuple(t+np.array([0,-.01,-.03-s*.55])),s,(mat('h1','#ff1f3d',.7,sheen=.3),mat('h2','#ff5c98',.7,sheen=.3),mat('h3','#ff9ec0',.7,sheen=.3))[i%3],hr_.uniform(-.3,.3),hr_.uniform(-.5,.5))
# Easter: eggs, bunny ears, a chick
eg=[img('egg%d'%i,f'egg{i}.png',.35) for i in range(4)]
for i,t in enumerate(seatpts(24,.5,1.5,True,9,.13)):
    hang(DR['apr'],t,.025);e_=grid('eg',lambda u,v:(.034*math.sin(pi*v)*math.cos(2*pi*u),.034*math.sin(pi*v)*math.sin(2*pi*u),.047*math.cos(pi*v)*(1.12 if v<.5 else .92)),32,20,eg[i%4],DR['apr']);e_.location=tuple(t+np.array([0,0,-.078]));e_.rotation_euler=(0,hr_.uniform(-.2,.2),i*1.1)
felt=mat('felt','#ffffff',.95,sheen=.8,bump=.4,scale=300);feltp=mat('feltp','#ff8fb8',.95,sheen=.8,bump=.4,scale=300)
EARS=[]
for sx in(-1,1):
    e=empty('ear',(sx*.055,-.012,HT_-.115),DR['apr']);EARS.append(e);w=lambda v:.052*math.sin(pi*min(1,.12+.88*v))**.7
    grid('er',lambda u,v:(w(v)*math.cos(2*pi*u),.016*math.sin(2*pi*u)*math.sin(pi*(.1+.9*v)),.36*v),28,20,felt,e);o=grid('er2',lambda u,v:(w(v)*.62*math.cos(2*pi*u),.010*math.sin(2*pi*u)-.0135*math.sin(pi*v),.03+.29*v),28,20,feltp,e)
def pompom(p,loc,r,c1,c2,n=2600):
    q=np.random.default_rng(3);d=q.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o=strandsob(np.stack([d*r*.45,d*r*.8,d*r*q.uniform(.92,1.06,n)[:,None]],1),[.0011,.0010,.0005],furmat('pm'+c1,c1,c2),p);o.location=loc;ball('pmi',r*.72,loc,mat('pmi'+c1,c1,1),p,20);return o
tube('band',[(.078*math.cos(a),.060*math.sin(a),HT_-.105) for a in [k*2*pi/20 for k in range(20)]],.012,feltp,DR['apr'],cyc=True);CHK=empty('chk',(-.17,-.40,.80),DR['apr']);pompom(CHK,(0,0,0),.062,'#ffb800','#ffe25a');pompom(CHK,(0,-.018,.072),.044,'#ffb800','#ffe25a',1800)
for sx in(-1,1):ball('ey',.0065,(sx*.017,-.058,.082),blk,CHK,14)
mesh('bk',[(-.010,-.058,.072),(.010,-.058,.072),(0,-.058,.062),(0,-.082,.068)],[(0,1,3),(1,2,3),(2,0,3)],mat('beak','#ff7a1a',.5),CHK,False)
# July: sunglasses, flamingo rubber ring, ice lolly
J=DR['jul'];yel=mat('yelf','#ffd400',.18,coat=1);SG=empty('sg',(0,-.30,1.16),J);lens=mat('lens','#141c3c',.04,coat=1)
for sx in(-1,1):
    tube('gf',[(sx*.105+.088*math.cos(a),0,.080*math.sin(a)) for a in [k*2*pi/24 for k in range(24)]],.0125,yel,SG,cyc=True);mesh('gl',[(sx*.105,-.010,0)]+[(sx*.105+.082*math.cos(a),0,.074*math.sin(a)) for a in [k*2*pi/40 for k in range(40)]],[(0,1+k,1+(k+1)%40) for k in range(40)],lens,SG)
    tube('ga',[(sx*.190,0,.025),(sx*.200,.10,.03),(sx*.19,.26,.02)],.008,yel,SG)
tube('gb',[(-.022,0,.022),(0,-.004,.034),(.022,0,.022)],.0105,yel,SG)
pk=mat('flam','#ff5f9e',.16,coat=1,sss=.1);FLG=empty('flg',(0,0,.44),J)
grid('ring',lambda u,v:((.30+.092*math.cos(2*pi*v))*math.cos(2*pi*u),(.30+.092*math.cos(2*pi*v))*math.sin(2*pi*u),.082*math.sin(2*pi*v)*(1+.012*math.sin(40*pi*u))),96,28,pk,FLG)
NK=smoothT([(-.22,-.24,.03,.062),(-.30,-.32,.13,.060),(-.33,-.36,.25,.050),(-.29,-.37,.35,.047),(-.22,-.38,.37,.052),(-.165,-.39,.345,.050),(-.14,-.395,.315,.020)],6)
def nkf(u,v):
    i=min(len(NK)-1,int(round(v*(len(NK)-1))));p=V(NK[i][:3]);q=(V(NK[min(len(NK)-1,i+1)][:3])-V(NK[max(0,i-1)][:3])).normalized();s=q.cross(V((0,1,0))).normalized();w=q.cross(s);r=NK[i][3];return tuple(p+s*r*math.cos(2*pi*u)+w*r*math.sin(2*pi*u))
grid('nk',nkf,28,len(NK)-1,pk,FLG);BKT=smoothT([(-.150,-.392,.322,.030),(-.118,-.40,.300,.026),(-.098,-.405,.262,.018),(-.105,-.405,.232,.004)],5);_n=NK;NK=BKT;grid('bkf',nkf,20,len(BKT)-1,blk,FLG);NK=_n
for sy in(-1,1):ball('fe',.0095,(-.222,-.38+sy*.052,.388),blk,FLG,14)
# Hallowe'en: a sheet with two holes
G=DR['oct'];shm=mat('sheet','#fbfaf6',.9,sheen=.3,bump=.15,scale=500)
def ghostf(u,v):
    a=2*pi*u;z=1.60-1.24*v;r=.035+.10*min(1,v/.06)**.5+.40*v**.80;f=v**1.4;r*=1+f*(.10*math.sin(9*a+.5)+.05*math.sin(5*a+2)+.03*math.sin(17*a));z+=-.02*f*math.sin(9*a+.5)-.03*f*math.sin(4*a+1);return(r*math.cos(a),r*math.sin(a),z)
grid('gh',ghostf,260,70,shm,G)
for ax,z,w,h in((-.30,1.21,.036,.056),(.30,1.21,.036,.056),(0,1.05,.030,.040)):
    a0=-pi/2+ax;v0=(1.60-z)/1.24;c=V(ghostf(a0/(2*pi)%1,v0));r=math.hypot(c.x,c.y);vs=[tuple(V((r*1.03*math.cos(a0),r*1.03*math.sin(a0),z)))]
    for k in range(36):
        t=k*2*pi/36;aa=a0+w*math.cos(t)/r;zz=z+h*math.sin(t);q=V(ghostf(aa/(2*pi)%1,(1.60-zz)/1.24));vs.append(tuple(q+V((math.cos(aa),math.sin(aa),.3))*.006))
    mesh('eye',vs,[(0,1+k,1+(k+1)%36) for k in range(36)],mat('hole','#0a0a10',1),G)
PMK=empty('pmk',(-.37,-.34,0),G);orm=mat('pko','#ff7a12',.45,coat=.4)
grid('pk',lambda u,v:(lambda r,c:(r*math.cos(2*pi*u),r*math.sin(2*pi*u),.092-.092*c))(.125*math.sin(pi*v)**.8*(1-.10*(1-abs(math.sin(8*pi*u))**.5)),math.cos(pi*v)),96,30,orm,PMK);tube('pks',[(0,0,.17),(.01,0,.20),(.03,0,.225)],.012,mat('pst','#5d7a2c',.8),PMK)
glo=emi('pglo','#ffd35a',7)
for sx in(-1,1):mesh('pe',[(sx*.045-.022,-.118,.098),(sx*.045+.022,-.118,.098),(sx*.045,-.110,.135)],[(0,1,2)],glo,PMK,False)
mesh('pm',[(-.065,-.112,.078),(-.03,-.126,.058),(0,-.128,.054),(.03,-.126,.058),(.065,-.112,.078),(.03,-.127,.074),(0,-.129,.072),(-.03,-.127,.074)],[tuple(range(8))],glo,PMK,False)
# after the summer: new fairy lights on a bald tree
lights(DR['new'],6,['#ffa62a','#ff2a55','#2aa8ff','#ffc040'],2.1)
def dress(k):
    for i,o in enumerate(WOOD):o.hide_render=k=='oct' or (k=='jul' and i%2==1)
    for q,e in DR.items():tree(e,q==k)
# four last needles on one twig, seen very close
MAC=empty('mac',(0,0,0),A);MO=V((.30,-1.02,1.24));_t=[tuple(MO+V(p)) for p in((-.12,.0,-.020),(-.05,.0,-.004),(.02,-.002,.004),(.075,-.002,.022))];tube('mt',_t,.0042,bark,MAC,rad=[1.25,1.05,.85,.5]);tube('mt',[_t[1],tuple(MO+V((-.02,-.01,.030))),tuple(MO+V((.018,-.014,.066)))],.0027,bark,MAC,rad=[1,.8,.5]);tube('mt',[_t[2],tuple(MO+V((.045,.004,-.020))),tuple(MO+V((.066,.004,-.050)))],.0025,bark,MAC,rad=[1,.8,.5])
nm_=mat('lastn','#7fd04a',.4,coat=.3);LN=[]
for x,z,a in((.018,.066,.5),(.070,.022,1.05),(.066,-.050,2.3),(-.048,-.004,-.35)):
    e=empty('ln',tuple(MO+V((x,-.006,z))),MAC);e.rotation_euler=(0,a,0);tube('l',[(0,0,0),(.0006,0,.014),(0,0,.032)],.00125,nm_,e,rad=[1,1.1,.45]);LN.append(e)
# ---- box from the attic, signs
crd=img('crd','cardb.png',.9);XB=empty('xb',(1.2,-.66,0),A);XF=img('xmasl','xmas.png',.9)
for s_,l_ in(((.50,.008,.32),(0,-.18,.16)),((.50,.008,.32),(0,.18,.16)),((.008,.36,.32),(-.246,0,.16)),((.008,.36,.32),(.246,0,.16)),((.50,.36,.008),(0,0,.004))):box('xs',s_,l_,crd,XB,0)
q=quad('xl',.46,.27,XF,XB);q.location=(0,-.1855,.03)
for s_,l_,r_ in(((.49,.17,.006),(0,-.235,.365),(.95,0,0)),((.49,.17,.006),(0,.235,.365),(-.95,0,0)),((.13,.35,.006),(-.29,0,.36),(0,.9,0)),((.13,.35,.006),(.29,0,.36),(0,-.9,0))):box('xf',s_,l_,crd,XB,0,r_)
for i,(x,y,c) in enumerate(((-.14,-.05,'#e0142c'),(.0,.03,'#ffb800'),(.13,-.06,'#1b6fe0'),(.08,.10,'#ff5fa8'),(-.08,.11,'#ffb800'))):ball('xbb',.062,(x,y,.31),mat('bb'+c,c,.12,metal=.55,coat=1),XB,28)
stick=wood_('stk','#e2b272',3,.6,0,0,.7)
def sign(n,png,w,h,p,l):
    e=empty(n,(0,0,0),p);m=img(n+'m',png,.9);b=box(n+'b',(w,.006,h),(0,.004,0),crd,e,0);q=quad(n+'q',w-.002,h-.002,m,e);q.location=(0,-.0005,-h/2)
    if l:box(n+'s',(.028,.008,l),(0,.012,-l/2+h*.25),stick,e,.002)
    return e
NOs=sign('nos','no.png',.54,.42,A,1.3);STY=sign('sty','stay.png',.50,.383,TX,0)
tube('sts1',[(-.20,0,.18),(0,.01,.34),(.20,0,.18)],.0022,mat('twine','#d8b27a',.9),STY)
# ---- the chair for Auntie May
def chair(x,y,rz,c):
    e=empty('chr',(x,y,0),A);m=mat('ch'+c,c,.35,coat=.5)
    for sx in(-1,1):
        for sy in(-1,1):tube('cl',[(sx*.125,sy*.115,0),(sx*.110,sy*.10,.28)],.013,m,e)
        tube('cb',[(sx*.115,.115,.28),(sx*.125,.150,.58)],.013,m,e)
    box('cs',(.30,.28,.022),(0,0,.285),m,e,.010)
    for z in(.42,.55):box('cr',(.27,.014,.060),(0,.125+(z-.28)*.115,z),m,e,.008,(-.10,0,0))
    e.rotation_euler=(0,0,rz);return e
CHM=chair(.0,0,0,'#ff5d4f');CHP=chair(0,0,0,'#ffc21f')
MAYC=sign('mayc','may.png',.25,.175,CHM,0);MAYC.location=(0,-.02,.392);MAYC.rotation_euler=(-.16,0,0)
# party hat on the empty seat, then what is there when she has come
def cone(p,loc,r,h,c,c2):
    e=empty('cn',loc,p);grid('cg',lambda u,v:(r*(1-v)*math.cos(2*pi*u),r*(1-v)*math.sin(2*pi*u),h*v),40,8,mat('cn'+c,c,.6),e);[ball('cd',.011,(r*(1-v)*1.0*math.cos(a),r*(1-v)*math.sin(a),h*v),mat('cn2'+c2,c2,.7),e,12) for v,a in((.2,-1.2),(.2,-2.2),(.45,-1.6),(.2,-.2),(.45,-.4),(.68,-1.2),(.45,-2.8))];pompom(e,(0,0,h),.022,c2,c2,700);return e
HAT=cone(CHM,(.118,.150,.570),.062,.17,'#7a3ce0','#ffe25a')
TED=None
def mug(p,loc,c,cc='#6b3a1e',s=1.0):
    e=empty('mug',loc,p);e.scale=(s,)*3;lathe('mg',[(0,0),(.036,0),(.040,.006),(.041,.088),(.038,.092),(.036,.088),(.035,.012),(0,.012)],mat('mg'+c,c,.2,coat=.8),(0,0,0),e,40);lathe('mc',[(0,.078),(.036,.078)],mat('mcc'+cc,cc,.3,coat=.6),(0,0,0),e,30);tube('mh',[(.038,0,.072),(.068,0,.070),(.070,0,.030),(.038,0,.022)],.006,mat('mg'+c,c),e)
    for i,(x,y) in enumerate(((-.012,-.008),(.010,.004),(-.002,.016))):box('mm',(.016,.016,.012),(x,y,.083),white,e,.004,(.2,.1,i))
    return e
STOOL=empty('stool',(0,0,0),A);lathe('stt',spl([(0,.20),(.15,.20),(.158,.21),(.150,.225),(0,.226)],4),wood_('stw','#e2b272',2,.5,.2,0,.7),(0,0,0),STOOL,48)
for k in range(3):a=k*2*pi/3+.5;tube('stl',[(.10*math.cos(a),.10*math.sin(a),.20),(.14*math.cos(a),.14*math.sin(a),0)],.012,MC['stw'],STOOL)
MG1=mug(STOOL,(-.055,-.02,.226),'#ff5d4f');MG2=mug(STOOL,(.065,.01,.226),'#ffc21f',s=.8)
# May's things: red suitcase, boots
CASE=empty('case',(0,0,0),A);cr_=mat('case','#e5243b',.32,coat=.6)
rbox('cs1',.36,.20,.05,.56,.05,cr_,CASE)
for i in range(6):box('crb',(.012,.206,.44),(-.13+i*.052,0,.305),cr_,CASE,.004)
box('czip',(.366,.012,.50),(0,0,.305),blk,CASE,.004)
for sx in(-1,1):
    tube('chd',[(sx*.085,.06,.54),(sx*.085,.06,.86)],.007,chrome,CASE)
    for sy in(-1,1):o=lathe('cw',[(0,-.010),(.022,-.010),(.024,0),(.022,.010),(0,.010)],blk,(sx*.13,sy*.07,.026),CASE,20);o.rotation_euler=(pi/2,0,0)
tube('chg',[(-.090,.06,.865),(.090,.06,.865)],.013,blk,CASE);tube('chh',[(-.07,0,.555),(-.05,0,.595),(.05,0,.595),(.07,0,.555)],.009,blk,CASE)
TAG=quad('ctag',.09,.13,mat('ctg','#fff3c8',.8),CASE);TAG.location=(-.10,-.104,.34);TAG.rotation_euler=(0,.18,0)
#PLAIDSTICK
W1=welly(A,'#ff4fa0',.62);W2=welly(A,'#ff4fa0',.62);W3=welly(A,'#1f58c8',1.0);W4=welly(A,'#1f58c8',1.0)
BOOTS=[W1,W2,W3,W4]
# ---- THE BIKE LOCK: links appear one after the other along a path round the trunk
lkm=mat('lkm','#ff2f92',.22,coat=.9);PTH=[(.345,-.62,.365),(.44,-.42,.36),(.55,-.23,.385),(.605,-.10,.40),(.64,-.035,.405),(.70,-.045,.405),(.705,-.13,.40),(.64,-.205,.405),(.50,-.34,.43),(.30,-.52,.455),(.10,-.665,.450),(-.02,-.690,.455),(-.055,-.62,.465),(0,-.565,.465),(.06,-.60,.450),(.03,-.675,.430),(-.045,-.665,.415),(-.05,-.585,.410),(.02,-.560,.415),(.075,-.61,.415),(.16,-.70,.400),(.26,-.72,.375),(.325,-.66,.365)]
PT=[V(p) for p in smoothT(PTH,24)];_d=np.cumsum([0]+[(PT[i+1]-PT[i]).length for i in range(len(PT)-1)])
def along(s):i=min(len(_d)-2,int(np.searchsorted(_d,s)-1) if s>0 else 0);u=(s-_d[i])/max(1e-6,_d[i+1]-_d[i]);return PT[i].lerp(PT[i+1],u),(PT[i+1]-PT[i]).normalized()
LK=[];_me=None;stp=.0315
for i in range(int(_d[-1]/stp)):
    p,d=along(i*stp+.01)
    if _me is None:
        o=grid('lk',lambda u,v:(lambda a,b:((.0125+.0052*math.cos(b))*math.cos(a),(.0215+.0052*math.cos(b))*math.sin(a)*1.0,.0052*math.sin(b)))(2*pi*u,2*pi*v),24,10,lkm,A);_me=o.data
    else:o=link(bpy.data.objects.new('lk',_me),A)
    o.location=p;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Y','Z')@Euler((0,(i%2)*pi/2,0)).to_quaternion();LK.append(o)
PADP=V((.335,-.655,.285));PAD=empty('pad',tuple(PADP),A);pyl=mat('pady','#ffd21f',.25,coat=.8);PADL=empty('padl',(0,0,0),PAD)
rbox('pb',.115,.042,-.055,.035,.018,pyl,PAD);SHK=tube('psh',[(-.036,0,.02),(-.036,0,.070),(-.020,0,.098),(.020,0,.098),(.036,0,.070),(.036,0,.02)],.0088,chrome,PADL)
heart(PAD,(0,-.0225,-.010),.030,mat('padh','#e0142c',.4,coat=.5));lathe('pk',[(0,0),(.007,0),(.007,.004),(0,.004)],blk,(0,-.030,-.012),PAD,16).rotation_euler=(pi/2,0,0)
def lock(k,click=0):   # k 0..1 = how far round, click = shackle down
    n=int(round(k*len(LK)))
    for i,o in enumerate(LK):o.hide_render=i>=n
    tree(PAD,k>=1);PADL.location.z=.022*(1-click);PAD.location=PADP
# ---- shadow people on the wall (cards that only the sun sees)
#CV
#HEAD
#KIDF
#STAND
def bye():   # May, bending a little, waving, with a bobble hat
    c=Cv(2.4,2.2);H=1.66;L=stand_(c,H,.150,'bob',2);return c.out()
SHW=[];SMX=mat('shcard','#000000',1)
def shadows(L,d,c=.34,x0=0):   # L = [(outline, x on the wall, flip, dz)]
    for o in SHW:bpy.data.objects.remove(o,do_unlink=True)
    SHW.clear();t=c/max(.05,-d.y);of=d*t
    for P,x,fl_,dz in L:
        for q in P:
            m_=bpy.data.meshes.new('ws');m_.from_pydata([(a*fl_+x,0,z+dz) for a,z in q],[],[tuple(range(len(q)))]);o=bpy.data.objects.new('ws',m_);CA.objects.link(o);m_.materials.append(SMX);o.location=of;ghost(o);SHW.append(o)
# ================================================================== P: phones on the floor boards, among the needles (x=20)
CP=setcol('P');Po=empty('Po',(20,0,0));q=uvs(quad('pf',2.4,2.4,flm,Po,True),2.6,2.6);q.rotation_euler=(0,0,.45)
n=900;R1=np.random.default_rng(8);x=R1.uniform(-.24,.24,n);y=R1.uniform(-.40,.40,n);b_=R1.uniform(0,pi,n);l=R1.uniform(.006,.011,n);strandsob(np.stack([np.stack([x-l*np.cos(b_),y-l*np.sin(b_),0*x+.001],1),np.stack([x,y,0*x+.0022],1),np.stack([x+l*np.cos(b_),y+l*np.sin(b_),0*x+.001],1)],1),[.0010,.0009,.0005],lm,Po)
ball('pbb',.034,(.072,.118,.034),mat('bb#e0142c','#e0142c'),Po,40);lathe('pbc',[(0,0),(.010,0),(.010,.012),(0,.012)],brass,(.072,.118,.066),Po,16);ball('pbb',.028,(-.080,-.135,.028),mat('bb#ffb800','#ffb800'),Po,36)
PH,SC_=phone(['c0','c1','c2','a0','a1'],Po);PH2,SC2=phone(['m0','m1'],Po)
