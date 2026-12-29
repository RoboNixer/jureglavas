# A SNOWMAN IN THE FREEZER (metres). A: fridge-freezer, freezer shelf z=0 at x=0, butter-yellow doors, drawing on the fridge | C (x=40): back garden, ground z=0, thaw / snow morning / snow dusk | D (x=60): kitchen worktop, top z=0
# Reusable: snowman(R...) any size, packs(), costumes, kid signs, icicles + frost, fridge with a door that opens, letter magnets, child's wellies, mittens, carrot, snowy garden with a lit house, shadow people on snow
exec(open('pup.py').read().split('class Pup')[0])
import os,sys,json
from mathutils import noise as nz
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def nn(x,y,s,z=3.1):return nz.noise(V((x*s,y*s,z)))
def setcol(n):
    global col;c=bpy.data.collections.new(n);S.collection.children.link(c);col=c;return c
def lathe(n,prof,m,loc=(0,0,0),parent=None,N=48):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def spl(p,k=5):
    out=[];n=len(p)
    for i in range(n-1):
        a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in(0,1)))
    out.append(p[-1]);return [(max(0,r),z) for r,z in out]
def quad(n,w,h,m,parent=None,flat=False):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2 if flat else 0,0),(w/2,-h/2 if flat else 0,0),(w/2,h/2 if flat else 0,0 if flat else h),(-w/2,h/2 if flat else 0,0 if flat else h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
def grid(n,fn,nu,nv,m,parent=None,uv=False):
    v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];o=mesh(n,v,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],m,parent)
    if uv:
        u=o.data.uv_layers.new()
        for l in o.data.loops:k=l.vertex_index;u.data[l.index].uv=((k%(nu+1))/nu,(k//(nu+1))/nv)
    return o
def I(p):return os.path.abspath(p)
chrome=mat('chrome','#dcdcdc',.12,metal=1);white=mat('white','#f3f5f7',.35,coat=.3);blk=mat('blk','#141416',.35,coat=.4)
def snowmat(n,sc,c='#f1f6ff',sss=.0,dist=.02):
    m=mat(n,c,.75,bump=.55,scale=sc);nt=m.node_tree;b=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');next(q for q in nt.nodes if q.type=='BUMP').inputs['Distance'].default_value=dist;next(q for q in nt.nodes if q.type=='TEX_NOISE').inputs['Detail'].default_value=8
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.5,.75,1);b.inputs['Subsurface Scale'].default_value=.006
    return m
s1m=snowmat('snows',700,dist=.0060);s2m=snowmat('snowb',34);s3m=snowmat('snowg',22,'#edf3ff');frm_=snowmat('frost',260,'#e4f1ff',dist=.004)
knit=mat('knr','#c81a28',.95,sheen=.6,bump=1,scale=1);knw=mat('knw','#f6efe2',.95,sheen=.6,bump=1,scale=1)
def knits(sc):return mat('knr%g'%sc,'#c4000e',.9,bump=1,scale=sc,kind='knit'),mat('knw%g'%sc,'#fff4e0',.9,bump=1,scale=sc,kind='knit')
carm=mat('carrot','#ee7212',.45,bump=.5,scale=260,c2='#e0600a',coat=.25);coal=mat('coal','#121214',.35,bump=.8,scale=300,coat=.4);bark=mat('bark','#4e3a2b',.9,bump=.8,scale=300);peam=mat('peam','#6cb332',.3,coat=.5,bump=.1,scale=300)
def carrot(L,R,parent,loc,rot,green=False,m=None):
    e=empty('car',loc,parent);e.rotation_euler=rot;P=[(0,-.02*L)]+[(R*(1-u)**.75*(1+.05*math.sin(u*46)+.03*math.sin(u*91)),u*L) for u in np.linspace(0,1,26)];o=lathe('ca',P,m or carm,(0,0,0),e,24)
    if green:[tube('cg',[(0,0,0),(.2*R*math.cos(a),.2*R*math.sin(a),-.12*L),(R*1.4*math.cos(a),R*1.4*math.sin(a),-.30*L*(1+.3*math.sin(a*3)))],R*.10,mat('cgr','#4f8f2c',.6),e) for a in np.linspace(0,6.28,9)[:-1]]
    return e
class Snowman:   # R = list of (radius, centre z); unit-free: works at 12 cm and at 1.6 m
    def __init__(s,R,parent,loc,snow,seed=0,amp=.05,ksc=300,eyes=.13,nose=(1.15,.17),buttons=None,smile=1,arms=1,scarf=1):
        s.e=empty('sman',loc,parent);s.R=R;s.parts=dict(body=[],eyes=[],nose=[],scarf=[],arms=[],btn=[]);rr=random.Random(seed)
        for i,(r,z) in enumerate(R):
            def fn(d,r=r,i=i):
                k=1+amp*nz.noise(V(d)*1.6+V((seed+i*7,2,1)))+amp*.55*nz.noise(V(d)*4.2+V((i*3,seed,5)))+amp*.22*nz.noise(V(d)*11+V((1,i*5,seed)));zz=d[2]*r*k*.97
                if i==0:zz=max(zz,-r*.86)
                return(d[0]*r*k,d[1]*r*k,zz)
            s.parts['body'].append(ball('sb',1,(rr.uniform(-.03,.03)*r,rr.uniform(-.03,.03)*r,z),snow,s.e,72,fn))
        r,z=R[-1];s.head=empty('hd',(0,0,z),s.e)
        def onhead(x,h,off=0):return(x*r,-math.sqrt(max(0,1-x*x-h*h))*r*(1+off),h*r)
        for q in(-1,1):s.parts['eyes'].append(ball('ey',(eyes*r,eyes*r*.7,eyes*r*1.1),onhead(q*.34,.24),coal,s.head,16))
        if smile:
            for k in range(5):a=(k-2)*.36;s.parts['eyes'].append(ball('mo',(.065*r,.05*r,.065*r),onhead(.46*math.sin(a),-.16-.24*math.cos(a)),coal,s.head,12))
        c=carrot(nose[0]*r,nose[1]*r,s.head,(0,-.93*r,.03*r),(pi/2+.06,0,.50));s.parts['nose']=list(c.children_recursive)
        rb,zb=R[-2]
        for k in range(3):h=.42-.40*k;s.parts['btn'].append(ball('bt',(buttons or .105)*rb,(0,-math.sqrt(1-h*h)*rb*1.005,zb+h*rb),peam if buttons is None else coal,s.e,16))
        if scarf:
            kr,kw=knits(ksc);nz_=(z-r+zb+rb)/2+.10*r;nr=r*.80;th=r*.20;seg=14
            for k in range(seg):   # striped roll around the neck
                a0,a1=2*pi*k/seg,2*pi*(k+1)/seg+.04;s.parts['scarf'].append(tube('sc',[(nr*math.cos(a),nr*math.sin(a),nz_+.04*r*math.sin(2*a)) for a in np.linspace(a0,a1,5)],th,kw if k%4==1 else kr,s.e,res=5))
            for x0,L,tw in((.42,1.30,.10),(.62,1.0,-.12)):
                zt=nz_-.02*r;P=[];n=12
                for k in range(n+1):
                    zz=zt-L*rb*k/n;xx=(x0+tw*k/n)*rb*.9;dz=(zz-zb)/rb;y=-math.sqrt(max(.02,1.0-min(.97,dz*dz+(xx/rb)**2)))*rb-.03*rb;P.append((xx,min(y,-.45*rb),zz))
                w=.17*rb;t=.045*rb
                for k in range(n):
                    a,b=V(P[k]),V(P[k+1]);d=(b-a).normalized();sx=V((1,.35,0)).normalized();nn_=d.cross(sx).normalized();vs=[]
                    for p in(a,b+d*.004*rb):vs+=[p-sx*w-nn_*t,p+sx*w-nn_*t,p+sx*w+nn_*t,p-sx*w+nn_*t]
                    s.parts['scarf'].append(mesh('st',[tuple(q) for q in vs],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(0,3,2,1),(4,5,6,7)],kw if k in(8,10) else kr,s.e,True,0,t*.6))
                e_=V(P[-1])
                for k in range(6):q=e_+V((-w+2*w*(k+.5)/6,0,0));s.parts['scarf'].append(tube('fr',[tuple(q),(q.x+.01*rb*rr.uniform(-1,1),q.y-.01*rb,q.z-.16*rb)],.030*rb,kr,s.e))
        if arms:
            for q in(-1,1):
                a=V((q*.90*rb,-.05*rb,zb+.28*rb));b=a+V((q*1.05*rb,-.25*rb,.62*rb));m_=a.lerp(b,.55)+V((0,0,.10*rb));t=.055*rb;s.parts['arms']+=[tube('ar',[tuple(a),tuple(m_),tuple(b)],t,bark,s.e,rad=[1.2,1,.6]),tube('a2',[tuple(m_),tuple(m_+V((q*.30*rb,-.05*rb,-.10*rb))),tuple(m_+V((q*.50*rb,-.1*rb,.04*rb)))],t*.7,bark,s.e,rad=[1,.8,.5]),tube('a3',[tuple(a.lerp(b,.82)),tuple(b+V((-q*.12*rb,0,.30*rb)))],t*.6,bark,s.e,rad=[1,.5])]
    def show(s,body=1,eyes=1,nose=1,scarf=1,arms=1,btn=1):
        for k,v in dict(body=body,eyes=eyes,nose=nose,scarf=scarf,arms=arms,btn=btn).items():
            for o in s.parts[k]:o.hide_render=not v
def signp(png,w,parent,stick,sw=.006):
    e=empty('sg',(0,0,0),parent);h=w*.75;box('cb',(w,w*.028,h),(0,w*.016,h/2),mat('cardb','#a87a48',.9,bump=.2,scale=80),e,.001);q=quad('sq',w,h,imgmat('i%s%g'%(png,w),I(png),0,.9),e);q.location=(0,-.0005*w/.1,0)
    if stick:box('sk',(sw,sw*.45,stick+h*.6),(0,w*.045,(h*.6-stick)/2),mat('lolst','#e6c894',.7,bump=.2,scale=60),e,sw*.2)
    return e
# ================================================================== A the freezer
CA=setcol('A');A=empty('A');W_,H_,YF,YB=.50,.345,-.20,.20
ice=mat('icew','#dbe9f6',.28,coat=.3,bump=.02,scale=20)
box('bk',(W_+.04,.02,H_+.04),(0,YB+.01,H_/2),ice,A,0);box('fl',(W_+.04,YB-YF,.016),(0,0,-.008),mat('gshelf','#cfe3f2',.12,coat=.8),A,.002);box('ce',(W_+.04,YB-YF,.02),(0,0,H_+.01),ice,A,0)
for q in(-1,1):box('sw',(.02,YB-YF,H_+.04),(q*(W_/2+.01),0,H_/2),ice,A,0);[box('rl',(.006,YB-YF-.03,.007),(q*(W_/2-.002),0,z),ice,A,.002) for z in(.115,.23)]
for i in range(9):box('rb',(.012,.008,H_-.04),(-.2+i*.05,YB-.003,H_/2),ice,A,.003)
grid('fb',lambda u,v:((u-.5)*W_,YB-.004-.030*max(0,nn(u*4,v*3,1.6)+.18+.55*abs(v-.45)+.25*abs(u-.5))**1.3-.006*nn(u,v,26),v*H_),110,80,frm_,A)
grid('fc',lambda u,v:((u-.5)*W_,YF+.015+v*(YB-YF-.02),H_+.002-.034*max(0,nn(u*5,v*3,1.5,9)+.30*v+.12)**1.2-.005*nn(u,v,24,5)),110,60,frm_,A)
for q in(-1,1):grid('fs',lambda u,v:(q*(W_/2+.004-.026*max(0,nn(u*3,v*3,1.7,q*5)+.10+.35*u)**1.2-.004*nn(u,v,20,q)),YF+.01+u*(YB-YF),v*H_),50,60,frm_,A)
def h_floor(x,y):return .0008+.0065*max(0,nn(x*10,y*10,1.0,2)+.35)+.0015*nn(x,y,90)+.010*sm((y-.06)/.12)+.008*sm((abs(x)-.19)/.05)
FLR=grid('ff',lambda u,v:((u-.5)*W_,YF+.02+v*(YB-YF-.02),h_floor((u-.5)*W_,YF+.02+v*(YB-YF-.02))),130,100,frm_,A)
icm=mat('icicle','#e4f2ff',.06,coat=1);B_(icm,'Alpha').default_value=.55;random.seed(4)
for i in range(17):
    x=random.uniform(-.235,.235);L=random.choice((.012,.02,.03,.045))*random.uniform(.8,1.2)
    lathe('ic',[(.0001,-L),(.0012,-L*.8),(.0028,-L*.35),(.0050,0),(.007,.012)],icm,(x,random.uniform(YF+.03,YF+.16),H_-.004),A,10)
yel=mat('yell','#f2bb3a',.22,coat=.8,bump=.01,scale=8);X_=.315
for q in(-1,1):box('cs',(X_-W_/2,.42,.52),(q*(X_+W_/2)/2,0,H_/2),white if 0 else mat('jamb','#eef2f5',.3,coat=.4),A,.004)
box('ct',(W_+.001,.42,.07),(0,0,H_+.050),MC['jamb'],A,.004);box('cd',(W_+.001,.42,.05),(0,0,-.041),MC['jamb'],A,.004);box('cyt',(2*X_+.012,.44,.03),(0,.012,H_+.095),yel,A,.010)
for q in(-1,1):box('cy',(.012,.44,1.9),(q*(X_+.003),.012,-.50),yel,A,.004)
DU=empty('du',(X_,-.215,0),A)   # freezer door, hinge on the right
box('do',(2*X_,.050,.455),(-X_,-.027,.170),yel,DU,.018);box('di',(2*X_-.06,.012,.40),(-X_,.004,.170),MC['jamb'],DU,.006);box('dg',(2*X_-.02,.012,.435),(-X_,-.001,.170),mat('gask','#c9d2da',.6),DU,.004);[box('ds',(2*X_-.12,.05,.05),(-X_,.030,z),MC['jamb'],DU,.006) for z in(.02,.18)]
tube('dh',[(-2*X_+.055,-.052,.04),(-2*X_+.055,-.085,.06),(-2*X_+.055,-.085,.20),(-2*X_+.055,-.052,.22)],.008,chrome,DU)
box('fd',(2*X_,.050,1.30),(0,-.242,-.725),yel,A,.018);tube('fh',[(-X_+.055,-.267,-.42),(-X_+.055,-.30,-.40),(-X_+.055,-.30,-.14),(-X_+.055,-.267,-.12)],.008,chrome,A)
def door(a):DU.rotation_euler=(0,0,a)   # 0 shut, 1.9 wide open
wal=mat('wall','#1f5560',.7,bump=.04,scale=30);box('wl',(4,.05,4),(0,.42,.2),wal,A,0)
box('cup',(.7,.36,1.2),(-.86,.20,-.62),mat('cupb','#e9e2d2',.4),A,.006);box('cut',(.74,.40,.035),(-.86,.19,.0),mat('ctw','#8f5e34',.35,kind='wood',scale=6,c2='#6f4524',coat=.4),A,.004)
LMP=empty('lmp',(-.66,.24,.02),A);lathe('la',spl([(.05,0),(.045,.01),(.012,.02),(.010,.14)]),chrome,(0,0,0),LMP);lsh=mat('lsha','#ffbe6a',.8,emit=1.8);lathe('ls',[(.045,.26),(.085,.13),(.084,.13),(.044,.26)],lsh,(0,0,0),LMP);MC['lsha'].cycles.emission_sampling='NONE'
box('cu2',(.7,.36,2.2),(.86,.20,-.1),MC['cupb'],A,.006)
# drawing + magnets
DR=empty('dr',(-.105,-.2685,-.10),A);dq=grid('dq',lambda u,v:(u*.21,-.0012-.004*math.sin(pi*u)*(1-v)-.010*(1-v)**3*u,-(1-v)*.286),14,18,imgmat('dwg',I('drawing.png'),0,.85),DR,True);dq.location=(0,0,.008)
def magnet(x,z,c,r=.013):e=empty('mg',(x,-.2685,z),A);o=lathe('mg',spl([(0,.010),(r*.7,.0095),(r,.006),(r*1.02,0)]),mat('mg'+c,c,.2,coat=.9),(0,0,0),e,32);o.rotation_euler=(pi/2,0,0);return e
MG1=magnet(-.095,-.098,'#1f6fd0');MG2=magnet(.092,-.098,'#e0242c')
def digit(ch,at,size,m,parent,ry=0):
    cu=bpy.data.curves.new('t','FONT');cu.body=ch;cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf');cu.size=size;cu.extrude=.0035;cu.bevel_depth=.0014;cu.align_x='CENTER';o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o);me.materials.clear();d=link(bpy.data.objects.new('dg',me),parent,m);d.rotation_euler=(pi/2,ry,0);d.location=at;return d
for ch,x,z,c,r in(('L',-.075,-.465,'#1f9a48',.10),('E',-.005,-.458,'#ff8a1a',-.08),('O',.075,-.466,'#8a3ac0',.12)):digit(ch,(x,-.2715,z),.082,mat('let'+ch,c,.25,coat=.8),A,r)
# packs
def pack(w,h,t,png,parent=None,lumps=.0012,seed=1):   # a filled plastic bag
    e=empty('pk',(0,0,0),parent or A);m=imgmat('p'+png,I(png),0,.26);B_(m,'Coat Weight').default_value=.7
    def f(sg):
        def g(u,v):
            a=max(0,1-abs(2*u-1)**3.2)**.55*max(0,1-abs(2*v-1)**4.5)**.6;x=(u-.5)*w*(1-.03*math.sin(v*pi));wr=.0035*nn(u*3,v*7,1.6,seed)*(1-a*.6)
            return(x+.002*nn(u,v,9,seed+2),-sg*(a*t*(1.15-.35*v)+wr*.6+(lumps*nn(u*34,v*44,1,seed) if a>.2 else 0)),v*h)
        return g
    grid('pf',f(1),70,90,m,e,True);bm=mat('pkb'+png,'#1d6a38' if 'pea' in png else '#5a1a78',.3,coat=.6);grid('pb',f(-1),24,30,bm,e);return e
def carton(w,h,t,png,side,lie=False):
    e=empty('ct',(0,0,0),A);box('cb',(w,t,h),(0,0,h/2),mat('ca'+side,side,.45,coat=.2),e,.0015);m=imgmat('c'+png,I(png),0,.4);q=quad('cq',w-.001,h-.001,m,e);q.location=(0,-t/2-.0004,.0005);return e
PEA=pack(.155,.205,.030,'peas.png');FSH=carton(.122,.176,.042,'fish.png','#e06a08');LOL=carton(.150,.0875,.075,'lolly.png','#e8467a');BRY=pack(.13,.17,.026,'berry.png',None,.0012,7)
TUB=empty('tub',(0,0,0),A);tm=imgmat('tubm',I('tub.png'),0,.4);N=48;P=[(.052,.004),(.060,.080)];v=[(r*math.sin(2*pi*j/N),-r*math.cos(2*pi*j/N),z) for r,z in P for j in range(N+1)];o=mesh('tb',v,[(j,j+1,N+1+j+1,N+1+j) for j in range(N)],tm,TUB);uv=o.data.uv_layers.new()
for l in o.data.loops:k=l.vertex_index;uv.data[l.index].uv=((k%(N+1))/N*1.0+.25,k//(N+1))
lathe('tl',spl([(0,.092),(.058,.092),(.0635,.089),(.0635,.078),(.060,.078)],3),mat('tlid','#d8202c',.3,coat=.5),(0,0,0),TUB)
TRY=empty('try',(0,0,0),A);tr=mat('tray','#28b4c8',.35,coat=.4,sss=.1);box('t0',(.20,.085,.012),(0,0,.020),tr,TRY,.004);[box('t1',(.030,.034,.030),(-.080+i*.032,q*.019,.015),tr,TRY,.006) for i in range(6) for q in(-1,1)];[box('t2',(.025,.028,.006),(-.080+i*.032,q*.019,.0265),mat('icube','#dff1ff',.08,coat=1),TRY,.004) for i in range(6) for q in(-1,1)]
# HIM
SA=empty('sauc',(0,0,0),A);sau=mat('sauc','#f7f4ec',.2,coat=.8);lathe('sc',spl([(0,.004),(.030,.004),(.046,.009),(.055,.0125),(.056,.0135),(.054,.0140),(.044,.0112),(.030,.0068),(0,.0066)],4),sau,(0,0,0),SA,64);tube('sr',[(.0525*math.cos(a),.0525*math.sin(a),.0136) for a in np.linspace(0,6.283,33)[:-1]],.0011,mat('sblu','#2458b8',.3,coat=.6),SA,cyc=True)
HIM=Snowman([(.0425,.0385),(.0285,.0925)],SA,(0,0,.006),s1m,3,.055,1300)
HB=ball('snb',1,(0,0,.040),s1m,SA,64,lambda d:tuple(q*.036*(1+.07*nz.noise(V(d)*1.8+V((4,1,2)))+.03*nz.noise(V(d)*6)) for q in d))   # next year's snowball
hd=HIM.head
COS={k:empty(k,(0,0,0),hd) for k in('easter','july','witch')};PRP={k:empty('p'+k,(0,0,0),A) for k in COS}
pap=mat('pap','#fbf7f0',.8);pnk=mat('pnk','#ff9ab4',.8)
for q in(-1,1):   # paper bunny ears
    def ear(s_,y0):
        n=14;v=[(0,y0,0)]+[(q*(.0025+.0078*s_*math.sin(pi*t)**.8),y0-.002*math.sin(pi*t),.046*t*(.5+.5*s_)+.004*(1-s_)) for t in np.linspace(.04,1,n)]+[(-q*(.0078*s_*math.sin(pi*t)**.8-.0025),y0-.002*math.sin(pi*t),.046*t*(.5+.5*s_)+.004*(1-s_)) for t in np.linspace(1,.04,n)];return v,[tuple(range(len(v)))]
    for s_,y0,m in((1,0,pap),(.55,-.0012,pnk)):v,f=ear(s_,y0);o=mesh('er',v,f,m,COS['easter'],False);o.modifiers.new('s','SOLIDIFY').thickness=.0007;o.location=(q*.0125,-.004,.0245);o.rotation_euler=(-.08,q*.22,q*.1)
tube('hb',[(.0292*math.cos(a),-.004,.0292*math.sin(a)) for a in np.linspace(.35,pi-.35,14)],.0016,pnk,COS['easter'])
egg=mat('egg','#8a35c8',.18,metal=.55,bump=.5,scale=120);eg=ball('eg',1,(.080,-.045,.036),egg,PRP['easter'],40,lambda d:(d[0]*.0235*(1-.10*d[2]),d[1]*.0235*(1-.10*d[2]),d[2]*.032));gol=mat('goldr','#ffcf3a',.25,metal=.3,coat=.6)
tube('rb',[(.080+.0245*math.cos(a),-.045+.0245*math.sin(a),.036) for a in np.linspace(0,6.283,25)[:-1]],.0024,gol,PRP['easter'],cyc=True);[tube('bw',[(.080,-.0705,.037),(.080+q*.012,-.075,.047),(.080+q*.019,-.073,.037),(.080+q*.011,-.075,.030),(.080,-.0705,.037)],.0020,gol,PRP['easter']) for q in(-1,1)]
sgm=mat('sgf','#ffd21f',.25,coat=.8);lens=mat('lens','#0c0f1c',.04,coat=1)
for q in(-1,1):o=lathe('le',[(0,.0010),(.0088,.0008),(.0090,-.0008),(0,-.0010)],lens,(q*.0104,-.0285,.0068),COS['july'],28);o.rotation_euler=(pi/2,0,q*.16);tube('fr',[(q*.0104+.0094*math.cos(a),-.0292+abs(math.cos(a))*.0006,.0068+.0090*math.sin(a)) for a in np.linspace(0,6.283,21)[:-1]],.0014,sgm,COS['july'],cyc=True);tube('te',[(q*.0198,-.0285,.008),(q*.0275,-.012,.008),(q*.0278,.006,.006)],.0012,sgm,COS['july'])
tube('br',[(-.002,-.0300,.0085),(0,-.0306,.0095),(.002,-.0300,.0085)],.0013,sgm,COS['july'])
UMB=empty('umb',(-.052,-.012,.075),PRP['july']);UMB.rotation_euler=(.18,-.30,0);tube('us',[(0,0,-.055),(0,0,.050)],.0011,mat('ustk','#d8b070',.6),UMB)
for k in range(12):
    a0,a1=k*pi/6,(k+1)*pi/6;R=.034;am=(a0+a1)/2;mesh('uc',[(0,0,.050),(R*math.cos(a0),R*math.sin(a0),.032),(R*.985*math.cos(am),R*.985*math.sin(am),.0300),(R*math.cos(a1),R*math.sin(a1),.032)],[(0,1,2),(0,2,3)],mat('uc%d'%(k%3),('#ff3d6e','#ffd23c','#1fb6c8')[k%3],.7),UMB,False)
LLY=empty('lly',(.072,-.050,.058),PRP['july']);LLY.rotation_euler=(-.10,.16,0)
for z0,z1,c in((-.030,-.008,'#f2f6ff'),(-.008,.012,'#ff9a1a'),(.012,.036,'#e8202c')):box('lz',(.030,.013,z1-z0+.001),(0,0,(z0+z1)/2),mat('ly'+c,c,.18,coat=.9,sss=.1),LLY,.0045 if z1>.03 else .001)
box('ls',(.009,.003,.040),(0,0,-.045),MC.get('lolst') or mat('lolst','#e6c894',.7,bump=.2,scale=60),LLY,.0012)
hat=mat('hatm','#17131f',.8,bump=.15,scale=500);HTW=empty('ht',(0,.002,.0190),COS['witch']);HTW.rotation_euler=(-.10,.12,0);lathe('hb',spl([(.046,.0005),(.044,.0025),(.028,.0035),(.0235,.006),(.0190,.020),(.011,.040),(.0035,.058),(.0006,.064)]),hat,(0,0,0),HTW);lathe('hbd',[(.0242,.0055),(.0228,.0125)],mat('hbd','#7a2ad0',.5),(0,0,0),HTW);box('hbk',(.010,.002,.008),(0,-.0242,.009),gol,HTW,.0012)
PMK=empty('pmk',(.082,-.048,.004),PRP['witch']);pm=mat('pump','#ff7a12',.35,coat=.5,bump=.08,scale=200);ball('pm',1,(0,0,.026),pm,PMK,72,lambda d:(d[0]*.034*(1-.07*abs(math.cos(math.atan2(d[1],d[0])*4.5))**6),d[1]*.034*(1-.07*abs(math.cos(math.atan2(d[1],d[0])*4.5))**6),d[2]*.027*(1-.18*max(0,1-math.hypot(d[0],d[1])*3))));tube('ps',[(0,0,.048),(.002,0,.058),(.007,0,.063)],.0034,mat('pst','#5c7a2c',.7),PMK)
glo=mat('pglo','#ffcf3a',.5,emit=3.2);MC['pglo'].cycles.emission_sampling='NONE'
def onp(x,z):return(x*.034,-.0352*math.sqrt(max(0,1-x*x-z*z*.9)),.026+z*.027)
for P in([(-.52,.10),(-.20,.10),(-.34,.46)],[(.52,.10),(.20,.10),(.34,.46)],[(-.6,-.16),(-.34,-.24),(-.24,-.12),(-.08,-.28),(.08,-.28),(.24,-.12),(.34,-.24),(.6,-.16),(.34,-.52),(0,-.62),(-.34,-.52)]):
    c_=(sum(p[0] for p in P)/len(P),sum(p[1] for p in P)/len(P));mesh('pf',[onp(*c_)]+[onp(*p) for p in P],[(0,1+i,1+(i+1)%len(P)) for i in range(len(P))],glo,PMK,False)
SG1=signp('sign1.png',.118,A,.03);SG3=signp('sign3.png',.150,A,.03)
MND=[ball('md',1,(0,0,0),frm_,A,30,lambda d,s=s:(d[0]*.034*(1+.2*nz.noise(V(d)*2+V((s,0,0)))),d[1]*.022,max(-.002,d[2]*.018*(1+.25*nz.noise(V(d)*3))))) for s in(1,5)]
def costume(k):
    for q in COS:tree(COS[q],q==k);tree(PRP[q],q==k)
LEDm=mat('led','#dff0ff',.5,emit=7);MC['led'].cycles.emission_sampling='NONE';box('led',(.30,.012,.006),(0,YF+.115,H_-.012),LEDm,A,.002)
def area(n,loc,tgt,e,size,c,sy=None):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3]
    if sy:l.shape='RECTANGLE';l.size_y=sy
    o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
A1=area('a1',(0,YF+.10,H_-.02),(0,.0,0),1.5,.34,'#b9deff',.10);A2=area('a2',(-.16,YB-.05,.29),(0,-.02,.06),1.3,.10,'#4aa6ff');A3=area('a3',(-.5,-1.1,.45),(0,0,.05),5,.6,'#ffd9ae');A4=area('a4',(-1.5,-1.7,1.2),(0,-.25,-.25),40,.9,'#fff0d8')
def freezer(k=1,room=.0,day=0):   # k = the light inside, room = warm lamp in the dark kitchen, day = daylight on the doors
    A1.data.energy=1.05*k;A2.data.energy=2.0*k;A3.data.energy=5*room;A4.data.energy=40*day;B_(LEDm,'Emission Strength').default_value=7*k;B_(lsh,'Emission Strength').default_value=1.8
# ================================================================== C the garden
CC=setcol('C');C_=empty('C',(40,0,0));TH=empty('thaw',(0,0,0),C_);SW=empty('snow',(0,0,0),C_)
gr=mat('lawn','#4a6a2c',.95,bump=.8,scale=30,c2='#3a5424');box('gd',(40,30,.1),(0,12,-.055),gr,TH,0);random.seed(5)
def blades(n,N,fn,size,m,parent):
    vs=[];fs=[]
    for _ in range(N):
        x,y=fn();a=random.uniform(0,6.28);k=size*random.uniform(.6,1.35);lx,ly=random.gauss(0,.35)*k,random.gauss(0,.35)*k;w=(.055*k*math.cos(a),.055*k*math.sin(a));i=len(vs);vs+=[(x-w[0],y-w[1],0),(x+w[0],y+w[1],0),(x+lx*.4+w[0]*.7,y+ly*.4+w[1]*.7,k*.6),(x+lx*.4-w[0]*.7,y+ly*.4-w[1]*.7,k*.6),(x+lx,y+ly,k)];fs+=[(i,i+1,i+2,i+3),(i+3,i+2,i+4)]
    return mesh(n,vs,fs,m,parent)
for i,c in enumerate(('#6f8a3c','#8a9a4a','#567038')):blades('bl',9000,lambda:(random.uniform(-.8,.8),-1.1+2.3*random.random()),.036,mat('gb%d'%i,c,.5,coat=.3),TH);blades('bf',3000,lambda:(random.uniform(-1.6,1.6),1+3.5*random.random()),.08,MC['gb%d'%i],TH)
LMPp=ball('lump',1,(0,0,.0),s2m,TH,90,lambda d:tuple(q*r*(1+.16*nz.noise(V(d)*1.7+V((2,2,7)))+.09*nz.noise(V(d)*4.5)+.03*nz.noise(V(d)*13)) for q,r in zip(d,(.175,.14,.125))));[ball('l2',(r,r*.8,r*.45),(x,y,.004),s2m,TH,24) for x,y,r in((.20,-.07,.030),(-.19,.05,.040),(.10,-.16,.022),(-.12,-.13,.018))]
CRT=carrot(.17,.019,TH,(-.125,-.30,.036),(pi/2,0,-.95),True)
mr=mat('mitr','#d8242e',.95,sheen=.6,bump=1,scale=130,kind='knit');mw=mat('mitw','#f6efe2',.95,sheen=.6,bump=1,scale=130,kind='knit')
def mitten(parent,loc,rz,s=1,flip=1,m=mr):
    e=empty('mt',loc,parent);e.rotation_euler=(0,0,rz);e.scale=(s*flip,s,s);ball('mb',1,(0,.055,.018),m,e,40,lambda d:(d[0]*.040*(1+.05*d[1]),d[1]*.062,d[2]*.018*(1+.1*nz.noise(V(d)*2))));t=ball('mt',1,(.040,.035,.016),m,e,28,lambda d:(d[0]*.016,d[1]*.034,d[2]*.014));t.rotation_euler=(0,0,-.75);ball('cu',1,(0,-.020,.018),mw,e,32,lambda d:(d[0]*.036,max(-.022,min(.022,d[1]*.03)),d[2]*.019));return e
mitten(TH,(.15,-.30,.030),.6,.95)
def boot(x,y,rz,m,parent,h=.19,fall=0):
    e=empty('bt',(x,y,0),parent);e.rotation_euler=(0,0,rz);e.scale=(.80,)*3;lathe('l',spl([(.046,.06),(.048,.11),(.054,.18),(.062,h+.05),(.066,h+.055),(.058,h+.054),(.046,.14),(0,.13)]),m,(0,.05,0),e,28);ball('f',1,(0,-.030,.042),m,e,28,lambda d:(d[0]*.050,d[1]*.112,d[2]*.044));box('s',(.095,.24,.020),(0,-.025,.010),mat('sole','#23211c',.7),e,.01);tube('b',[(.066*math.cos(a/16*2*pi),.05+.066*math.sin(a/16*2*pi),h+.025) for a in range(16)],.004,mat('strap','#fff0c0',.5),e,cyc=True)
wl=mat('welly','#ffc21a',.16,coat=.9);boot(.17,.26,.30,wl,TH);boot(.29,.22,-.10,wl,TH)
fen=mat('fence','#a07a5c',.85,bump=.35,scale=12);FNC=empty('fnc',(0,0,0),C_);random.seed(2)
for i in range(60):box('fp',(.145,.022,1.55+random.uniform(-.02,.02)),(-4.6+i*.155,5.6,.775),fen,FNC,.004)
box('fbk',(9.4,.01,1.5),(0,5.615,.75),mat('fbk','#5a4032',.9),FNC,0);box('fr',(9.4,.05,.09),(0,5.57,1.25),fen,FNC,.004)
HOU=empty('hou',(0,0,0),C_);brk=mat('brick','#a0563c',.9,bump=.5,scale=30,c2='#8a4630');box('hw',(3.4,2.4,4.2),(2.75,7.4,2.1),brk,HOU,0);wfm=mat('wfr','#f4f0e6',.4);hwl=mat('hwl','#ffb347',.5,emit=2);MC['hwl'].cycles.emission_sampling='NONE'
for x,z,w_,h_ in((1.75,2.35,.9,.95),(1.75,.75,.0,.0),(2.2,3.9,.8,.8)):
    if w_:box('wf',(w_+.14,.06,h_+.14),(x,6.18,z),wfm,HOU,.005);box('wg',(w_,.06,h_),(x,6.16,z),hwl,HOU,0);box('wb',(.05,.08,h_),(x,6.14,z),wfm,HOU,0);box('wh',(w_,.08,.05),(x,6.14,z+.1),wfm,HOU,0)
tubs=box('wsn',(1.15,.20,.07),(1.75,6.10,1.84),s2m,SW,.03)
mesh('rf',[(.9,6.0,4.15),(4.6,6.0,4.15),(4.6,7.4,5.7),(.9,7.4,5.7)],[(0,1,2,3)],s2m,HOU,False)
firm=mat('fir','#2c4a34',.9,bump=.6,scale=8);FIR=empty('fir',(0,0,0),C_);FSN=empty('fsn',(0,0,0),SW);random.seed(9)
def fir(x,y,H):
    for k in range(8):
        z=.35+H*k/8.6;r=(1-k/8.6)*H*.27;N=22;ang=[2*pi*j/N for j in range(N)];rad=[r*(1+(.16 if j%2 else -.12)+random.uniform(-.06,.06)) for j in range(N)];top=z+H*.20;vs=[(x,y,top)]+[(x+q*math.cos(a),y+q*math.sin(a),z-.10*q) for a,q in zip(ang,rad)];fs=[(0,1+j,1+(j+1)%N) for j in range(N)];mesh('fi',vs,fs,firm,FIR,False)
        vs=[(x,y,top+.02)]+[(x+q*.86*math.cos(a),y+q*.86*math.sin(a),z+.035+(top-z)*.14-.05*q) for a,q in zip(ang,rad)];mesh('fs',vs,fs,s2m,FSN,False)
for x,y,H in((-1.75,7.7,4.8),(-3.2,8.8,5.8),(-.45,9.2,5.2),(-4.6,8.0,4.6)):fir(x,y,H)
box('fcap',(9.4,.07,.07),(0,5.59,1.58),s2m,SW,.03)
FT=[(-.55-.10*(i%2)+.10*math.sin(i*.7),-2.7+i*.23) for i in range(11)]+[(.75+.13*(i%2)-.05*i*.3,-2.6+i*.25) for i in range(8)]+[(.28+.5*math.sin(i*1.9),-.75+.22*math.cos(i*2.3)) for i in range(9)]
def h_snow(x,y):
    h=.030*nn(x,y,.9)+.014*nn(x,y,3.2)+.005*nn(x,y,11);d=math.hypot(x,y);h+=.10*math.exp(-((d-.40)/.13)**2)*(1+.4*nn(x,y,5))
    for fx,fy in FT:
        q=((x-fx)/.060)**2+((y-fy)/.13)**2
        if q<6:h+=-.055*math.exp(-q**2*.6)+.014*math.exp(-(math.sqrt(q)-1.45)**2*5)
    return h
grid('sg',lambda u,v:((u-.5)*7,-3.6+v*6.5,h_snow((u-.5)*7,-3.6+v*6.5)),280,260,s3m,SW);grid('sg2',lambda u,v:((u-.5)*40,2.88+v*28,.03*nn((u-.5)*40,v*28,.9)),60,30,s3m,SW)
BIG=Snowman([(.44,.37),(.325,.98),(.235,1.44)],SW,(0,0,0),s2m,11,.05,46,nose=(1.2,.150),buttons=.075)
LIT=Snowman([(.0425,.0385),(.0285,.0925)],SW,(0,-.01,1.655),snowmat('snowl',700,dist=.006),3,.055,1300)
SG2=signp('sign2.png',.44,SW,0);SG2.location=(-.03,-.40,.80);SG2.rotation_euler=(-.10,.045,0);[tube('sst',[(q*.18-.03,-.392,1.12),(q*.21,-.26,1.24),(q*.20,-.05,1.30)],.005,mat('strg','#c9a56a',.9),SW) for q in(-1,1)]
# shadow people: only the sun sees them
SIL=json.load(open('sil.json'));sim=mat('silm','#000000',1);PPL={}
for k in SIL:
    e=empty('S'+k,(0,0,0),C_)
    for q in SIL[k]:
        me=bpy.data.meshes.new('sl');me.from_pydata([(x,0,z) for x,z in q],[],[tuple(range(len(q)))]);me.update();o=link(bpy.data.objects.new('sl',me),e,sim)
        for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    PPL[k]=e
su=bpy.data.lights.new('sun','SUN');su.angle=.012;SU=bpy.data.objects.new('sun',su);col.objects.link(SU)
def people(ks):   # {name:(x,y,z)}
    for k,e in PPL.items():
        tree(e,k in ks)
        if k in ks:e.location=ks[k];e.scale=(-1 if k=='dad' else 1,1,1)
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],em.inputs['Color']);nt.links.new(em.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE'
box('sky',(60,.05,30),(0,26,8),sky,C_,0).visible_shadow=False;rp.color_ramp.elements[0].position=.24;rp.color_ramp.elements[1].position=.62
C1=area('c1',(38.2,-2.2,3.2),(40,0,.6),60,2.2,'#dfe8ff');C2=area('c2',(41.7,2.2,2.6),(40,0,1.0),40,1.0,'#ffb765')
def garden(m):   # 'thaw' | 'morn' | 'dusk'
    use('C');th=m=='thaw';tree(TH,th);tree(SW,not th)
    a,b,st={'thaw':('#8d99a4','#c9d0d4',.75),'morn':('#4f9ae6','#ffe2b0',1.25),'dusk':('#0f1f58','#5a5fae',.55)}[m];rp.color_ramp.elements[1].color=lin(a);rp.color_ramp.elements[0].color=lin(b);em.inputs[1].default_value=st
    su.energy={'thaw':0,'morn':5.0,'dusk':0}[m];su.color=lin('#ffd19a')[:3];C1.data.energy={'thaw':95,'morn':20,'dusk':75}[m];C1.data.color=lin({'thaw':'#e4ecf4','morn':'#a9c8ff','dusk':'#6f8cf0'}[m])[:3];C2.data.energy={'thaw':4,'morn':0,'dusk':120}[m];C2.data.color=lin('#ffa24a')[:3]
    world({'thaw':'#b9c6d2','morn':'#8fb4f5','dusk':'#3a4fa0'}[m],{'thaw':.95,'morn':.62,'dusk':.34}[m]);B_(hwl,'Emission Strength').default_value={'thaw':.25,'morn':.5,'dusk':3.4}[m]
    if m!='morn':people({})
SUD=V((.24,1,-.60));SU.rotation_euler=SUD.to_track_quat('-Z','Y').to_euler()
# ================================================================== D the worktop on Thursday and on Saturday
CD=setcol('D');D_=empty('D',(60,0,0));wt=mat('oakt','#a8703f',.38,bump=.05,scale=9,c2='#9c6638',coat=.35);box('ct',(1.6,1.0,.04),(0,0,-.02),wt,D_,.004)
def screenm(png,g=1.25):
    m=imgmat('m_'+png,I(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names,parent,c='#0c0d10'):
    e=empty('mob',(0,0,0),parent);box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk'+c,c,.15,coat=.8),e,.006);R={}
    for q in names:o=quad('ms',.071,.153,screenm(q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
P1,SC1=phone(['wx','chat1','chat2','lockm'],D_);P2,SC2=phone(['lockt'],D_,'#b8bcc4')
MUG=empty('mu',(.10,.10,0),D_);lathe('m',[(0,0),(.034,0),(.039,.006),(.041,.088),(.0395,.090),(.037,.088),(.035,.010),(0,.010)],mat('mugc','#2458b8',.22,coat=.8),(0,0,0),MUG);tube('mh',[(.039,0,.070),(.064,0,.070),(.066,0,.035),(.038,0,.022)],.0055,mat('mugc','#2458b8'),MUG);lathe('mt',[(0,.074),(.0365,.074)],mat('coffee','#4a2410',.08,coat=1),(0,0,0),MUG)
MIT=empty('mit',(0,0,0),D_);mitten(MIT,(-.125,.020,0),.45,.95);mitten(MIT,(.120,.045,0),-.5,.95,-1);carrot(.155,.0165,MIT,(-.055,.115,.0165),(pi/2,0,-1.35),True)
D1=area('d1',(59.2,.55,.75),(60,0,0),10,.45,'#eaf2ff');D2=area('d2',(60.6,-.5,.7),(60,0,0),4,.5,'#ffd9a8')
# ------------------------------------------------------------------ world, camera, render
col=S.collection
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def world(c,k):bg.inputs[0].default_value=lin(c);bg.inputs[1].default_value=k
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
SETS=dict(A=CA,C=CC,D=CD)
def use(k):
    for q,c in SETS.items():
        if c.hide_render!=(q!=k):c.hide_render=q!=k
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=8;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
