# KEVIN THE CRICKET (metres). A pink hallway wall y=0 (camera looks +y): smoke alarm "Kevin" z=1.95, cardboard cricket house on the floor | B red shopping basket | C bedside table at 3 am | D floor close-up with the phone
exec(open('pup.py').read().split('class Pup')[0])
import os,sys,json
from mathutils import noise as nz
pi=math.pi
def I(p):return os.path.abspath(p)
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
def setcol(n):
    global col;c=bpy.data.collections.new(n);S.collection.children.link(c);col=c;return c
def lathe(n,prof,m,loc=(0,0,0),parent=None,N=48,sx=1):
    v=[(r*math.cos(2*pi*j/N)*sx,r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def grid(n,fn,nu,nv,m,parent=None,uv=False):
    v=[fn(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];o=mesh(n,v,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],m,parent)
    if uv:
        u=o.data.uv_layers.new()
        for l in o.data.loops:k=l.vertex_index;u.data[l.index].uv=((k%(nu+1))/nu,(k//(nu+1))/nv)
    return o
def quad(n,w,h,m,parent=None,flat=False):   # standing: lower edge at z=0; flat: centred
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,-h/2 if flat else 0,0),(w/2,-h/2 if flat else 0,0),(w/2,h/2 if flat else 0,0 if flat else h),(-w/2,h/2 if flat else 0,0 if flat else h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    return link(bpy.data.objects.new(n,me),parent,m)
def tree(e,v):
    for o in [e]+list(e.children_recursive):
        if o.type!='EMPTY':o.hide_render=not v
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def point(n,loc,e,c,r=.02,parent=None):
    l=bpy.data.lights.new(n,'POINT');l.energy=e;l.shadow_soft_size=r;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.parent=parent;o.visible_camera=False;return o
def alpha(n,png,rough=.8,trans=0):
    m=imgmat(n,I(png),0,rough);nt=m.node_tree;ti=next(q for q in nt.nodes if q.type=='TEX_IMAGE');nt.links.new(ti.outputs['Alpha'],B_(m,'Alpha'));B_(m,'Specular IOR Level').default_value=.25
    if trans:B_(m,'Transmission Weight').default_value=trans
    return m
def poly(n,P,th,m,parent=None,y=0):   # flat plate in the x-z plane, thickness th towards -y
    k=len(P);v=[(x,y,z) for x,z in P]+[(x,y-th,z) for x,z in P];return mesh(n,v,[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)],m,parent,False)
def rstick(n,L,w,t,m,parent,loc,rot=(0,0,0)):   # lolly stick with round ends, along x
    P=[(L/2-w/2+w/2*math.cos(a),w/2*math.sin(a)) for a in np.linspace(-pi/2,pi/2,8)]+[(-L/2+w/2+w/2*math.cos(a),w/2*math.sin(a)) for a in np.linspace(pi/2,3*pi/2,8)];o=poly(n,P,t,m,parent,t/2);o.location=loc;o.rotation_euler=rot;return o
wd=mat('lolly','#e6c491',.7,bump=.10,scale=300,c2='#d9b27c');chrome=mat('chrome','#dcdcdc',.14,metal=1);white=mat('white','#f6f5f1',.35,coat=.25);blk=mat('blk','#111113',.30,coat=.6)
# ==================================================================== A hallway
CA=setcol('A');Z0=1.95
pink=mat('pinkw','#ee5f8d',.9,bump=.22,scale=70);crm=mat('crm','#fbf6ec',.42,coat=.12)
box('wl',(3,.10,2.5),(0,.05,1.25),pink,None,0);box('sk',(3,.020,.12),(0,-.010,.060),crm,None,.004);box('sk2',(3,.012,.018),(0,-.008,.128),crm,None,.004);box('ce',(3,3,.06),(0,-1.4,2.43),crm,None,0);box('cor',(3,.05,.06),(0,-.02,2.38),crm,None,.015)
for o in col.objects:
    if o.name.startswith(('ce','cor')):o.visible_shadow=False
oak=[mat('oak%d'%i,c,.36,bump=.08,scale=9,kind='wood',c2=d,coat=.18) for i,(c,d) in enumerate((('#dcb887','#d2ab78'),('#e3c293','#d8b482'),('#d6b07c','#caa26d')))]
random.seed(5)
for i in range(-9,10):
    y0=-3.0+random.random()
    for k in range(5):box('fl',(.128,1.18,.02),(i*.13,y0+k*1.2-1,-.010),oak[(i*7+k*3)%3],None,.0015)
q=quad('dr',.22,.28,imgmat('drawing',I('drawing.png'),0,.8),None);q.location=(.40,-.004,1.02);q.rotation_euler=(0,.05,0)
tp=mat('tape','#bfe0f2',.4)
for x,z,r in((.31,1.29,.7),(.49,1.28,-.6),(.31,1.03,-.6),(.50,1.02,.8)):box('t',(.05,.001,.016),(x,-.006,z),tp,None,0,(0,r,0))
# ---- Kevin
KV=empty('kv',(0,0,Z0));KB=empty('kb',(0,0,0),KV);KB.rotation_euler=(pi/2,0,0)
lathe('b',[(0,0),(.068,0),(.069,.003),(.069,.009),(.066,.011)],white,(0,0,0),KB,72);lathe('sl',[(.060,.010),(.060,.020)],blk,(0,0,0),KB,72)
lathe('b2',[(.0655,.019),(.0660,.021),(.0650,.030),(.0605,.038),(.052,.0425),(.040,.0440),(.0255,.0440),(.0245,.0425),(.0245,.040)],white,(0,0,0),KB,72)
for i in range(40):a=2*pi*i/40;box('fin',(.007,.0022,.0105),(.0625*math.cos(a),.0625*math.sin(a),.015),white,KB,0,(0,0,a))
BT=empty('bt',(0,0,0),KB);lathe('bt',[(.0232,.038),(.0232,.0448),(.0215,.0462),(0,.0468)],mat('btn','#e9e8e3',.35,coat=.3),(0,0,0),BT,48)
o=quad('btx',.0400,.0400,alpha('btnt','btn.png',.4),BT,True);o.location=(0,0,.0471)
LEDm=mat('ledm','#ff2a1c',.3,emit=1);LEDg=mat('ledg','#2cff62',.3,emit=1)
for m in(LEDm,LEDg):m.cycles.emission_sampling='NONE'
lathe('lc',[(.0062,.0425),(.0062,.0445),(.0048,.0448)],blk,(.0,-.0350,0),KB,24);LD=ball('led',.0046,(0,-.0350,.0440),LEDm,KB,16);LD2=ball('led2',.0046,(0,-.0350,.0440),LEDg,KB,16);FLASH=point('flash',(0,-.16,Z0-.04),0,'#ff1a10',.03)
EY=[]
for s in(-1,1):
    e=empty('eye',(s*.0285,.0400,.0405),KB);lathe('ew',[(0,.006),(.012,.0056),(.0185,.0035),(.0200,0)],mat('eyew','#ffffff',.18,coat=1),(0,0,0),e,40);p=empty('pu',(0,0,0),e);lathe('ep',[(0,.0082),(.008,.0080),(.0104,.0058),(.0104,.003)],blk,(0,0,0),p,32);ball('hl',.0022,(-.004,.004,.0083),mat('hl','#ffffff',.2,emit=1.5),p,10);EY.append(p)
def eyes(dx=0,dy=0):
    for i,p in enumerate(EY):p.location=(dx*.0085,dy*.0085,0)
gp=mat('gpap','#3aa63f',.85,bump=.15,scale=500);gp2=mat('gpap2','#2b8c39',.85,bump=.15,scale=500)
def strip(P,w0,w1,m,parent,y0=.003,lift=.010):   # strip of paper along a polyline, w0 -> w1 wide, it lifts off the wall a little
    v=[];n=len(P)
    for i,(x,z) in enumerate(P):
        a=P[max(0,i-1)];b=P[min(n-1,i+1)];dx,dz=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dz);w=(w0+(w1-w0)*i/(n-1))/2;y=-y0-lift*abs(math.sin(i*2.1));v+=[(x-dz/l*w,y,z+dx/l*w),(x+dz/l*w,y,z-dx/l*w)]
    return mesh('strip',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m,parent,False)
LG=empty('lg',(0,0,0),KV);AN=[]
def seg(P,k=5):
    o=[]
    for a,b in zip(P,P[1:]):o+=[(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k) for i in range(k)]
    return o+[P[-1]]
for s in(-1,1):
    strip(seg([(s*.055,.020),(s*.105,.052),(s*.128,.018)]),.013,.010,gp,LG);strip(seg([(s*.060,-.008),(s*.118,.000),(s*.140,-.045)]),.013,.010,gp2,LG)
    strip(seg([(s*.050,-.030),(s*.112,-.030)]),.026,.017,gp,LG);strip(seg([(s*.107,-.022),(s*.122,-.098),(s*.150,-.104)]),.013,.010,gp2,LG)
    a=empty('ant',(s*.022,0,.060),LG);strip([(s*(.0+.085*u**1.4),.000+.125*u-.050*u**3) for u in np.linspace(0,1,14)],.009,.005,gp,a);ball('at',(.0085,.002,.0085),(s*.085,-.008,.075),gp2,a,20);AN.append((a,s))
tube('smile',[(.0175*math.cos(a)*1.75,.0175*math.sin(a)-.0165-.018,.0443) for a in np.linspace(-pi+.5,-.5,9)],.0013,blk,KB) if 0 else None
STm=mat('gold','#ffb000',.30,metal=.15,coat=.7);STR=[]
for i in range(12):
    a=pi/2-2*pi*i/12;e=empty('st',(.180*math.cos(a),-.0015,.180*math.sin(a)+.004),KV);P=[((.024 if k%2==0 else .0108)*math.cos(pi/2+k*pi/5),(.024 if k%2==0 else .0108)*math.sin(pi/2+k*pi/5)) for k in range(10)]
    v=[(0,-.0045,0)]+[(x,0,z) for x,z in P];mesh('s',v,[(0,1+k,1+(k+1)%10) for k in range(10)],STm,e,False);e.rotation_euler=(0,.35*math.sin(i*2.3),0);STR.append(e)
def stars(n,pop=1):
    for i,e in enumerate(STR):tree(e,i<n);s=1 if i<n-1 else max(.05,pop);e.scale=(s,s,s)
def kevin(t=0,red=0,green=0,chirp=0,press=0):   # chirp 0..1 shakes him
    B_(LEDm,'Emission Strength').default_value=.25+34*red;B_(LEDg,'Emission Strength').default_value=26*green;LD.hide_render=green>.01;LD2.hide_render=green<=.01
    FLASH.data.energy=.9*red+.45*green;FLASH.data.color=lin('#ff1a10' if red>=green else '#2cff62')[:3];BT.location.z=-.0035*press
    KB.rotation_euler=(pi/2,.05*chirp*math.sin(t*75),0);eyes(.55*math.sin(t*2.1)*(1-chirp)+chirp*math.sin(t*60),-.55+.25*math.sin(t*1.3)+chirp*.8*math.cos(t*52))
    for a,s in AN:a.rotation_euler=(0,s*(.05*math.sin(t*3+s)+.16*chirp*math.sin(t*46)),0)
# ---- the cardboard house
HS=empty('hs',(0,-.055,0));DEP=.26;cb=imgmat('cardm',I('card.png'),0,.85);cbp=mat('cbp','#b98a55',.88,bump=.15,scale=120)
fr=alpha('front','front.png',.85);frb=alpha('frontb','frontb.png',.9)
for k in range(5):o=quad('f',.40,.42,frb if k else fr,HS);o.location=(0,-DEP+k*.0009,0)
WINs=mat('inn','#ffdf9a',.9)
box('bk',(.40,.003,.27),(0,0,.135),cbp,HS,0)
for s in(-1,1):box('sd',(.003,DEP-.006,.275),(s*.198,-DEP/2,.1375),cbp,HS,0)
box('fl',(.39,DEP-.01,.003),(0,-DEP/2,.0025),mat('felt','#7ac04a',.95,sheen=.4),HS,0);box('iw',(.385,.002,.25),(0,-.006,.13),WINs,HS,0)
rf=imgmat('roofm',I('roof.png'),0,.8)
for s in(-1,1):
    L=math.hypot(.2,.145);a=math.atan2(.145,.2);cx,cz=s*(.1+.012),.42-.0725-.005
    def rq(u,v,s=s,L=L,a=a):x=(u-.5)*(L+.05);return(x,(v-.5)*(DEP+.07),.0035*math.sin(u*9+v*3)*0+.002)
    o=grid('ro',lambda u,v:rq(u,v),2,2,cbp,HS,True);o.location=(cx,-DEP/2-.012,cz);o.rotation_euler=(0,s*a,0);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.005
    # tiles: texture runs down the slope
    n_=8
    me=bpy.data.meshes.new('rt');W2,D2=(L+.05)/2,(DEP+.07)/2;P=[(-W2,-D2,.0028),(W2,-D2,.0028),(W2,D2,.0028),(-W2,D2,.0028)];me.from_pydata(P,[],[(0,1,2,3)]);uv=me.uv_layers.new();U=[(0,1),(0,0),(1,0),(1,1)] if s>0 else [(0,0),(0,1),(1,1),(1,0)]
    for i,c_ in enumerate(U):uv.data[i].uv=c_
    r=link(bpy.data.objects.new('rt',me),HS,rf);r.location=(cx,-DEP/2-.012,cz);r.rotation_euler=(0,s*a,0)
GL=point('glow',(0,-.13,.20),0,'#ffb347',.03,HS)
SG=quad('sg',.185,.064,imgmat('sgn',I('sign.png'),0,.8),HS);SG.location=(0,-DEP-.007,.196);SG.rotation_euler=(.0,-.045,0);sgb=box('sgb',(.187,.003,.066),(0,-DEP-.0045,.229),cbp,HS,0);sgb.rotation_euler=(0,-.045,0);HSx=[]
# chimney = toilet roll, letterbox = matchbox
lathe('ch',[(.018,0),(.018,.075),(.0165,.075),(.0165,0)],cbp,(.115,-.10,.350),HS,32);MB=empty('mb',(.172,-DEP-.018,.0),HS);tube('mp',[(0,0,0),(0,0,.075)],.0025,wd,MB);box('mb',(.030,.045,.022),(0,-.004,.086),mat('mbred','#e8352c',.5,coat=.3),MB,.002);box('ms',(.018,.001,.0025),(0,-.0268,.090),blk,MB,0);MB.location=(.232,-DEP-.03,0)
# ladder of lolly sticks up the wall, from the ridge to Kevin
LAD=[];pal=['#ff6f61','#ffd24a','#5ec8e5','#7ed07a','#c493e8'];cm=[mat('lc%d'%i,c,.6) for i,c in enumerate(pal)];LA=empty('la',(0,-.012,0));RUN0=.385;RUNN=26;DZ=.0545
for i in range(RUNN):
    e=empty('r',(0,0,RUN0+i*DZ),LA);rstick('ru',.108,.0095,.0020,cm[i%5],e,(0,-.0035,0),(0,.03*math.sin(i*2.7),0))
    if i%2==0:
        for s in(-1,1):rstick('ra',.116,.0095,.0020,wd,e,(s*.043,0,.050),(0,pi/2+.02*math.sin(i+s),0))
    LAD.append(e)
def ladder(k):
    for i,e in enumerate(LAD):tree(e,i<k*RUNN-1e-6)
# saucer and lettuce
SA=empty('sa',(-.118,-.462,0));chn=mat('china','#ffffff',.16,coat=.8);blu=mat('rimb','#2467c9',.2,coat=.8);lathe('sa',[(0,.004),(.040,.004),(.062,.011),(.0745,.0165),(.0755,.0155),(.064,.009),(.042,.0),(0,.0)],chn,(0,0,0),SA,64);lathe('sb',[(.0700,.0146),(.0745,.01665),(.0755,.0162)],blu,(0,0,0),SA,64)
LM=alpha('leafm','leaf.png',.42,.0);LMb=alpha('leafmb','leafb.png',.42)
for m in(LM,LMb):B_(m,'Subsurface Weight').default_value=.0;B_(m,'Coat Weight').default_value=.12
def leaf(n,L,m,parent,seed=0,curl=.25,flat=1):
    def f(u,v):
        x=(u-.5)*.82*L;y=(v-.5)*L;k=abs(u-.5)*2;h=curl*L*.55*k**2+curl*L*.35*(2*(v-.5))**2+.050*L*k**2.2*math.sin(v*23+seed+(u>.5)*1.7)+.022*L*nz.noise(V((u*7,v*8,seed)));h-=.018*L*math.exp(-((u-.5)/.05)**2);return(x,y,h*flat)
    return grid(n,f,44,54,m,parent,True)
LF=empty('lf',(0,0,.010),SA);LF.rotation_euler=(0,0,.5);lf1=leaf('l1',.150,LM,LF,1);lf2=leaf('l2',.150,LMb,LF,1);lf3=leaf('l3',.110,LM,LF,4,.35);lf3.location=(.006,.02,.008);lf3.rotation_euler=(.25,0,1.4)
# swimming pool = sardine tin, cocktail umbrella, lolly-stick diving board
PO=empty('po',(.150,-.455,0));PO.rotation_euler=(0,0,-.10);tin=mat('tin','#cfd3d8',.24,metal=1);tinb=mat('tinb','#1f6fd0',.28,coat=.6)
def oval(rz,m,n,k=1.0):
    N=64;v=[]
    for a_,b_,z in rz:
        for j in range(N):
            t=2*pi*j/N;c,s=math.cos(t),math.sin(t);v.append((a_*math.copysign(abs(c)**.62,c),b_*math.copysign(abs(s)**.62,s),z))
    return mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(rz)-1) for j in range(N)],m,PO)
A_,Bq=.075,.050
oval([(A_-.004,Bq-.004,0),(A_,Bq,.003),(A_,Bq,.022)],tinb,'t1');oval([(A_,Bq,.022),(A_+.0025,Bq+.0025,.0235),(A_+.0025,Bq+.0025,.0255),(A_-.001,Bq-.001,.0262),(A_-.0015,Bq-.0015,.002),(0,0,.0015)],tin,'t2')
wat=mat('wat','#27b4e6',.03,coat=1);WA=grid('wa',lambda u,v:((u-.5)*2*(A_-.002),(v-.5)*2*(Bq-.002),.0195),40,28,wat,PO)
WX=[(p.co.x,p.co.y) for p in WA.data.vertices]
for i,p in enumerate(WA.data.vertices):
    x,y=p.co.x/(A_-.002),p.co.y/(Bq-.002);r=max(abs(x),abs(y));q=(abs(x)**3.2+abs(y)**3.2)**(1/3.2);s=r/q if q>0 else 1;p.co.x*=s;p.co.y*=s
WX=[(p.co.x,p.co.y) for p in WA.data.vertices]
def water(t):
    for p,(x,y) in zip(WA.data.vertices,WX):p.co.z=.0195+.0009*math.sin(x*120+t*3.1)+.0007*math.sin(y*150-t*2.3+x*60)
    WA.data.update()
lathe('roll',[(0,-.045),(.007,-.045),(.007,.045),(0,.045)],tin,(-A_-.004,0,.029),PO,24).rotation_euler=(pi/2,0,0)
UM=empty('um',(.040,.050,0),PO);UM.rotation_euler=(-.10,.20,0);tube('us',[(0,0,0),(0,0,.120)],.0012,wd,UM);u1=mat('u1','#ff8a1c',.7);u2=mat('u2','#ff4f8f',.7)
for k in range(12):
    a,b=2*pi*k/12,2*pi*(k+1)/12;R=.052;mesh('uf',[(0,0,.112),(R*math.cos(a),R*math.sin(a),.086+.002*(k%2)),(R*math.cos(b),R*math.sin(b),.086+.002*((k+1)%2))],[(0,1,2)],u1 if k%2 else u2,UM,False).modifiers.new('s','SOLIDIFY').thickness=.0006
rstick('db',.060,.0095,.002,wd,PO,(-.052,-.030,.031),(pi/2,0,.35))
# friday sign on two sticks
FS=empty('fs',(.112,-.375,0));quad('fq',.150,.108,imgmat('fri',I('friday.png'),0,.8),FS).location=(0,-.0035,.075);box('fb',(.151,.003,.109),(0,-.001,.1295),cbp,FS,0)
for x in(-.05,.05):rstick('fs',.14,.0095,.002,wd,FS,(x,.003,.070),(0,pi/2,0))
FS.rotation_euler=(0,.03,-.12)
def stage(saucer=1,house=1,pool=1,lad=1,fri=0,bitten=0,lettuce=1,sign=1):
    tree(SA,saucer);tree(HS,house);GL.hide_render=not house;tree(PO,pool);ladder(lad);tree(FS,fri)
    if saucer:lf1.hide_render=bool(bitten) or not lettuce;lf2.hide_render=not bitten or not lettuce;lf3.hide_render=bool(bitten) or not lettuce
    SG.hide_render=sgb.hide_render=not(house and sign)
# ---- cardboard hand on a broomstick
HD=empty('hd');CR=[(-.022,-.075),(.020,-.075),(.034,-.045),(.036,-.012),(.030,.008),(.024,.012),(.018,.006),(.010,.016),(.004,.014),(.0,.012)]
P=[(-.024,-.080),(.022,-.080),(.026,-.052),(.040,-.040),(.047,-.018),(.040,.004),(.029,.008),(.022,.000),(.016,.012),(.006,.012),(.002,.004),(.000,.055),(-.006,.066),(-.015,.066),(-.021,.055),(-.022,.004),(-.034,.010),(-.044,.004),(-.040,-.012),(-.030,-.030),(-.026,-.052)]
hc=mat('handc','#ffcf3a',.8,bump=.1,scale=200);o=poly('hand',P,.005,hc,HD,.0);tube('ln',[(.002,-.0062,.002),(.003,-.0062,-.020)],.0011,blk,HD);tube('ln',[(.022,-.0062,.0),(.021,-.0062,-.018)],.0011,blk,HD);tube('nl',[(-.0145,-.0062,.050),(-.0145,-.0062,.060),(-.0065,-.0062,.060),(-.0065,-.0062,.050)],.0009,blk,HD)
box('tp',(.054,.008,.012),(-.001,-.004,-.066),mat('tapeb','#4a9bd8',.4),HD,.001);tube('bs',[(-.001,.006,-.030),(-.001,.006,-1.4)],.0085,wd,HD)
def hand(p):   # 0 away below, 1 finger on the button
    tree(HD,p>-.5);HD.location=(.0095+.02*(1-p),-.054-.030*(1-min(1,p)),Z0-.060-.075*(1-p));HD.rotation_euler=(0,.05*(1-p),0)
# ---- shadow boy
SILM=mat('silm','#000000',1);SI={};SJ=json.load(open('sil.json'));YS=-.9
for k,R_ in SJ.items():
    e=empty('S'+k)
    for q in R_:
        me=bpy.data.meshes.new('sl');me.from_pydata([(x,0,z) for x,z in q],[],[tuple(range(len(q)))]);me.update();o=link(bpy.data.objects.new('sl',me),e,SILM)
        for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
        o.hide_render=True
    SI[k]=e
def person(k,x,flip=1,dz=0):   # x = where the back of the head falls on the wall
    for q,e in SI.items():tree(e,q==k)
    if k:d=SUd;s=-YS/d.y;SI[k].location=(x-d.x*s,YS,dz-d.z*s);SI[k].scale=(flip,1,1)
# ---- light
su=bpy.data.lights.new('sun','SUN');su.angle=.02;SU=bpy.data.objects.new('sun',su);col.objects.link(SU);SUd=V((.42,1,-.46))
GOB=empty('gob');gm=mat('gob','#000000',1);YG=-2.2
def gb(x0,x1,z0,z1):
    o=box('gb',(x1-x0,.01,z1-z0),((x0+x1)/2,0,(z0+z1)/2),gm,GOB,0)
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
gb(-3,-.60,-2,4);gb(.66,3,-2,4);gb(-1,1,2.28,4);gb(-.02,.028,-2,3);gb(-1,1,1.46,1.50);gb(-1,1,.62,.66)      # where it lands on the wall
LV=[];random.seed(11)
for i in range(46):
    x=.66-abs(random.gauss(0,.20));z=2.25-abs(random.gauss(0,.45));L=random.uniform(.05,.09);r=random.uniform(0,6.28);n=10;P=[(L*(t-.5)*1.8,L*.42*math.sin(pi*t)) for t in np.linspace(0,1,n)]+[(L*(t-.5)*1.8,-L*.42*math.sin(pi*t)) for t in np.linspace(1,0,n)[1:-1]]
    me=bpy.data.meshes.new('lv');me.from_pydata([(p*math.cos(r)-q*math.sin(r),0,p*math.sin(r)+q*math.cos(r)) for p,q in P],[],[tuple(range(len(P)))]);o=link(bpy.data.objects.new('lv',me),GOB,gm)
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    o.location=(x,.3,z);LV.append((o,x,z,random.uniform(0,6.28)))
FA=area('fa',(-.9,-1.9,1.9),(0,0,.8),16,1.4,'#fff2ea');FB=area('fb',(1.2,-1.5,.8),(0,0,.6),7,1.0,'#ffe6ee')
def hall(mode='day',t=0,az=0,el=0,c=None,k=1):
    global SUd
    SUd=V((.42+az,1,-.46+el));SU.rotation_euler=SUd.to_track_quat('-Z','Y').to_euler();GOB.location=((.42+az)*YG,YG,(-.46+el)*YG);n=mode=='night'
    su.energy=(1.9 if n else 3.1*k);su.color=lin(c or('#6f8cff' if n else '#ffe8c4'))[:3];FA.data.energy=2.6 if n else 13;FA.data.color=lin('#5a78ff' if n else '#fff2ea')[:3];FB.data.energy=.9 if n else 5.5;FB.data.color=lin('#7a6cff' if n else '#ffe6ee')[:3]
    GL.data.energy=3.2 if n else .35;world('#2a3a8c' if n else '#ffeef2',.12 if n else .34)
    for o,x,z,p in LV:o.location=(x+.012*math.sin(t*1.1+p),.3,z+.010*math.sin(t*1.5+p*2))
# ==================================================================== the real cricket (a great green bush-cricket), 4 cm, head towards +x
CKT=empty('ckt');cg=mat('cg','#79c22e',.42,bump=.12,scale=900,c2='#5aa524',coat=.25);cg2=mat('cg2','#9bd840',.45,coat=.2);cgw=mat('cgw','#58ab2a',.40,bump=.35,scale=420,c2='#6fbe35',coat=.2);cbr=mat('cbr','#6b4a20',.4);cey=mat('cey','#3a2413',.12,coat=1)
def el(r,loc,m,rot=(0,0,0),p=None):o=ball('c',r,loc,m,p or CKT,28);o.rotation_euler=rot;return o
el((.0165,.0043,.0046),(-.010,0,.0100),cg2,(0,.06,0));CKH=empty('ckh',(.0100,0,.0120),CKT)
for s in(-1,1):
    grid('wg',lambda u,v:(.007-.040*u,s*(.0008+.0040*math.sin(pi*min(1,v*1.05))*(1-u**3)*.95),.0165-.0105*v*math.sin(pi*(.12+.88*(1-u)**.6) )**.6-.0035*u),20,12,cgw,CKT)
el((.0062,.0047,.0056),(.0062,0,.0124),cg,(0,.15,0));el((.0040,.0040,.0056),(.0028,0,-.0002),cg2,(0,.10,0),CKH);el((.0014,.0024,.0028),(.0052,0,-.0034),cg,(0,0,0),CKH)
for s in(-1,1):el((.0011,.0011,.0015),(.0052,s*.0029,.0024),cey,(0,0,0),CKH);tube('pl',[(.0058,s*.001,-.0052),(.0076,s*.0016,-.0066),(.0074,s*.0018,-.0086)],.00032,cg2,CKH)
ANT=[tube('an',[(.0060,s*.0012,.0042)]*6,.00026,cbr,CKH,[1.5,1.2,1,.9,.7,.5]) for s in(-1,1)]
def lg(P,r,m=cg):
    for s in(-1,1):tube('l',[(x,s*y,z) for x,y,z in P],.0006,m,CKT,r)
lg([(.0085,.003,.010),(.0125,.0085,.0135),(.0165,.012,.0045),(.0180,.0135,.0004)],[1.5,1.1,.8,.6]);lg([(.0045,.003,.009),(.0055,.0100,.0145),(.0040,.0150,.0050),(.0050,.0170,.0004)],[1.5,1.1,.8,.6])
for s in(-1,1):tube('fe',[(.0005,s*.0035,.0095),(-.006,s*.0065,.0165),(-.0135,s*.0080,.0225),(-.0185,s*.0085,.0250)],.0006,cg2,CKT,[3.2,3.6,2.0,1.0]);tube('ti',[(-.0185,s*.0085,.0250),(-.0215,s*.0095,.0120),(-.0255,s*.0100,.0010),(-.0290,s*.0105,.0004)],.0006,cg,CKT,[1.1,.8,.7,.5])
def cricket(on,at=(0,0,0),rz=0,t=0,nod=0,s=1):
    tree(CKT,on);CKT.location=at;CKT.rotation_euler=(0,0,rz);CKT.scale=(s,s,s);CKH.rotation_euler=(0,.10+.22*nod,0)
    for i,o in enumerate(ANT):
        q=-1 if i==0 else 1;a=.25*math.sin(t*2.3+i*2.1)+.12*math.sin(t*5.1+i);b=.25*math.sin(t*1.7+i*1.3);setpts(o,[(.0060+.052*u*math.cos(.9*u+a*u*.6-.3),q*(.0012+.020*u+b*.012*u),.0042+.040*u*math.sin(1.25-.9*u+a*u)+.004*u) for u in np.linspace(0,1,6)])
cricket(False)
# ==================================================================== B shopping basket (x = 20), camera from above
CB=setcol('B');OB=V((20,0,0));rdp=mat('bask','#e0242c',.36,coat=.35);BK=empty('bk',OB);bw,bd=.31,.44
box('sf',(3,3,.02),OB+V((0,0,-.05)),mat('shopf','#dfe3e8',.25,coat=.5),None,0)
for i in range(-5,6):box('sfl',(3,.004,.001),OB+V((0,i*.3,-.0395)),mat('grout','#b9bec6',.8),None,0);box('sfl',(.004,3,.001),OB+V((i*.3,0,-.0395)),MC['grout'],None,0)
for i in range(-7,8):box('g',(.007,bd,.007),(i*bw/15,0,0),rdp,BK,.0015)
for i in range(-10,11):box('g',(bw,.007,.007),(0,i*bd/21,0),rdp,BK,.0015)
for j in range(6):
    z=.012+j*.028;k=1+z*.35;hh=.009 if j<5 else .020
    for s in(-1,1):box('w',(bw*k+.01,.006,hh),(0,s*bd*k/2,z),rdp,BK,.002);box('w',(.006,bd*k+.01,hh),(s*bw*k/2,0,z),rdp,BK,.002)
for i in range(-7,8):
    for s in(-1,1):x=i*bw/15;tube('v',[(x,s*bd/2,0),(x*1.055,s*bd*1.055/2,.155)],.0034,rdp,BK)
for i in range(-10,11):
    for s in(-1,1):y=i*bd/21;tube('v',[(s*bw/2,y,0),(s*bw*1.055/2,y*1.055,.155)],.0034,rdp,BK)
# shopping: lettuce, bananas, milk, tomatoes
LT=empty('lt',(-.080,.140,.055),BK);R_=np.random.default_rng(2)
for i in range(15):
    a=i*2.4;q=.25+.75*i/15;o=leaf('lh',.150*(.65+.35*q),LM,LT,i,.55);o.location=(.040*q*math.cos(a),.040*q*math.sin(a),.030*(1-q)+.012);o.rotation_euler=(1.15-.75*q,0,a+pi/2);o.rotation_mode='XYZ'
yl=mat('ban','#ffd21f',.45,coat=.2,bump=.05,scale=40,c2='#f7c313');bt=mat('bant','#5a4420',.7)
for i in range(4):
    e=empty('bn',(.070+.014*i,.122+.010*i,.030+.012*i),BK);e.rotation_euler=(.1*i,.25,1.35-.13*i);tube('bn',[(-.085,.030,0),(-.050,.002,0),(0,-.010,0),(.050,.002,0),(.080,.026,0),(.092,.042,0)],.0165,yl,e,[.45,.95,1.0,.95,.55,.22]);ball('bt',.006,(-.088,.033,0),bt,e,12);ball('bt',.0045,(.093,.044,0),bt,e,12)
tm=mat('tom','#e3301c',.16,coat=.9);tg=mat('tomg','#3c8a2c',.7)
for x,y in((-.108,-.165),(-.050,-.172),(-.112,-.102)):
    ball('t',.030,(x,y,.034),tm,BK,30,lambda d:(d[0]*.031,d[1]*.031,d[2]*.026-.006*math.exp(-(d[0]**2+d[1]**2)*14)*(d[2]>0)));[tube('ts',[(x,y,.055),(x+.010*math.cos(a),y+.010*math.sin(a),.059),(x+.019*math.cos(a),y+.019*math.sin(a),.056)],.0016,tg,BK,[1.2,1,.3]) for a in np.linspace(0,6.28,6)[:-1]]
def pack(parent,loc,rz,s=1):
    e=empty('pk',loc,parent);e.rotation_euler=(0,0,rz);e.scale=(s,s,s);quad('pq',.080,.115,imgmat('packm',I('pack.png'),0,.35),e,True).location=(0,0,.0012);box('pb',(.080,.115,.001),(0,0,.0005),white,e,0)
    b=empty('ba',(0,-.016,.002),e);box('bb',(.0265,.0450,.0165),(0,0,.0085),mat('btb','#17181c',.35,coat=.4),b,.0015);quad('bq',.0262,.0446,imgmat('battm',I('batt.png'),0,.3),b,True).location=(0,0,.0171);lathe('s1',[(.0042,0),(.0042,.0032),(.0030,.0034),(.0030,.001)],chrome,(-.0065,.0228,.0085),b,20).rotation_euler=(-pi/2,0,0);lathe('s2',[(.0030,0),(.0030,.0032),(0,.0034)],chrome,(.0065,.0228,.0085),b,20).rotation_euler=(-pi/2,0,0)
    return e
PK=pack(BK,(.018,-.098,.0625),-.20,.86)
def screenm(png,g=1.25):
    m=imgmat('m_'+png,I(png),emit=g,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
def phone(names,parent,loc,c='#0c0d10'):
    e=empty('mob',loc,parent);box('mbb',(.078,.160,.008),(0,0,.004),mat('mbk'+c,c,.15,coat=.8),e,.006);R={}
    for q in names:o=quad('ms',.071,.153,screenm(q+'.png'),e,True);o.location=(0,0,.0086);R[q]=o
    return e,R
def show(R,k):
    for q,o in R.items():o.hide_render=q!=k
PB,RB=phone(['lockA'],BK,(.020,-.030,.030))
B1=area('b1',OB+V((-.7,.6,1.3)),OB,34,.7,'#fff8ee');B2=area('b2',OB+V((.8,-.7,1.1)),OB,16,.9,'#e8f0ff')
def basket(full):   # full: battery + phone
    tree(PK,full);tree(PB,full);world('#eef3fa',.35)
# ==================================================================== C bedside table, 3 am (x = 40)
CC=setcol('C');OC=V((40,0,0));tt=mat('nstb','#2f7f86',.38,bump=.06,scale=8,kind='wood',c2='#2a747b',coat=.3);box('tt',(.56,.42,.03),OC+V((0,0,-.015)),tt,None,.006);box('wb',(4,.05,3),OC+V((0,.60,.5)),mat('bwall','#5668b8',.9,bump=.2,scale=60),None,0)
CK=empty('ck',OC+V((.0,.095,0)));CK.rotation_euler=(0,0,-.10);box('c',(.21,.08,.100),(0,0,.050),blk,CK,.014);q=quad('cq',.184,.077,imgmat('clk',I('clock.png'),2.0,.3),CK);q.location=(0,-.0406,.0115);point('ckl',(0,-.12,.05),.22,'#ff2a18',.05,CK)
ST=[]
for i,(x,y,r,z) in enumerate(((-.070,-.030,.16,.001),(-.030,-.105,-.12,.0016),(.030,-.026,-.10,.0012),(.066,-.098,.14,.0014),(-.160,.030,.55,.0011))):
    m=imgmat(f'stk{i}',I(f'st{i}.png'),0,.85);o=grid('sn',lambda u,v:((u-.5)*.075,(v-.5)*.075,.012*max(0,.45-v)**1.6*2.2+.0004),6,16,m,None,True);o.location=OC+V((x,y,z));o.rotation_euler=(0,0,r);ST.append(o)
GLS=empty('gls',OC+V((.190,.060,0)));gl=mat('glassw','#dff2ff',.02);B_(gl,'Transmission Weight').default_value=1;lathe('g',[(0,.004),(.028,.004),(.032,.10),(.0305,.10),(.027,.007),(0,.007)],gl,(0,0,0),GLS,40)
ep=mat('plug','#ff9d3c',.95,bump=.3,scale=600)
for x,y,r in((.165,-.045,.4),(.190,-.025,1.6)):lathe('pl',[(0,0),(.0055,0),(.0058,.012),(.0050,.020),(.0030,.023),(0,.0235)],ep,OC+V((x,y,.0058)),None,24).rotation_euler=(pi/2,0,r)
PC,RC=phone(['chat1','chat2'],None,OC+V((0,-.055,.0)))
C1=area('c1',OC+V((-.7,-.3,.9)),OC,7.5,.4,'#a8b8ff');C2=area('c2',OC+V((.7,-.5,.6)),OC,3.0,.5,'#7f8cf0')
def bedside(ph):tree(PC,ph);world('#24327a',.16);[setattr(o,'hide_render',ph and i in(1,2)) for i,o in enumerate(ST)];ST[0].location.x=OC.x-(.098 if ph else .070);ST[3].location.x=OC.x+(.092 if ph else .066)
# ==================================================================== D pale oak close-up (x = 60): the phone, gold stars, lettuce
CD=setcol('D');OD=V((60,0,0))
for i in range(-4,5):box('bd',(.126,1.4,.03),OD+V((i*.128,.1,-.0155)),oak[i%3],None,.002)
PD,RD=phone(['lockB'],None,OD+V((0,0,0)))
for x,y,r,s in((-.062,.062,.3,1.3),(-.066,.010,.9,1.0),(-.060,-.045,.1,1.2),(.062,-.060,.6,1.2),(.066,-.005,.2,1.0),(.060,.050,.8,.9)):
    P=[((.0175 if k%2==0 else .0078)*math.cos(pi/2+k*pi/5+r)*s,(.0175 if k%2==0 else .0078)*math.sin(pi/2+k*pi/5+r)*s) for k in range(10)];mesh('s',[(0,0,.0045)]+[(a,b,.0004) for a,b in P],[(0,1+k,1+(k+1)%10) for k in range(10)],STm,None,False).location=OD+V((x,y,0))
o=leaf('l',.15,LM,None,1);o.location=OD+V((.120,.135,.003));o.rotation_euler=(0,0,-.6)
D1=area('d1',OD+V((-.55,.55,.75)),OD,9,.35,'#fff0d8');D2=area('d2',OD+V((.6,-.5,.7)),OD,4,.6,'#ffe0ea')
# ------------------------------------------------------------------ world, camera, render
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND')
def world(c,k):bg.inputs[0].default_value=lin(c);bg.inputs[1].default_value=k
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);S.collection.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
SETS=dict(A=CA,B=CB,C=CC,D=CD)
def use(k):
    for q,c in SETS.items():
        if c.hide_render!=(q!=k):c.hide_render=q!=k
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=12;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.45;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=720,h=1280,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
