# ================================================================== GRANDAD'S PUMPKIN (metres; pumpkin at the origin, camera looks towards +y)
#HELP
#FURMAT
#KNIT
#KUV
# ---------------------------------------------------------------- light: one sun + three soft lamps, for all sets
LC=bpy.data.collections.new('light');S.collection.children.link(LC);col=LC
SUN=bpy.data.lights.new('sun','SUN');SUN.angle=.02;SO=link(bpy.data.objects.new('sun',SUN))
def sun_(e,c='#ffffff',az=230,el=40,soft=.02):
    d=V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))));SUN.energy=e;SUN.angle=soft;SUN.color=lin(c)[:3];SO.rotation_euler=d.to_track_quat('Z','Y').to_euler();SO.hide_render=e<=0
FL=area('fill',(0,0,1),(0,0,0),1,1.5,'#ffffff');F2=area('fill2',(0,0,1),(0,0,0),1,.5,'#ffffff');F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff')
def fill(L,loc=(0,0,1),tgt=(0,0,0),e=0,size=1,c='#ffffff'):L.data.energy=e;L.data.size=size;L.data.color=lin(c)[:3];L.location=loc;L.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();L.hide_render=e<=0
def pt(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
P1,P2,P3=pt('p1'),pt('p2'),pt('p3',.05)
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
# ---------------------------------------------------------------- the pumpkin
def skinm(n,png,h,rough=.36,coat=.35,bump=.35,emit=0):
    m=imgmat(n,I(png),0,rough);N,L=nodes(m);B_(m,'Coat Weight').default_value=coat;B_(m,'Coat Roughness').default_value=.25;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(I(h),check_existing=True);t.image.colorspace_settings.name='Non-Color';b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.03;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'))
    if emit:
        q=next(x for x in N if x.type=='TEX_IMAGE' and x.image.name.startswith(png[:4]));L.new(q.outputs[0],B_(m,'Emission Color'));B_(m,'Emission Strength').default_value=emit
    return m
SK=skinm('skin','skin.png','skin_h.png');STEM=mat('stem','#7d8a3c',.75,bump=.9,scale=26,c2='#4d6128')
RW,RH=1.30,2.22
def groove(u):return abs(math.sin(pi*(18*u+.32*math.sin(2*pi*3*u+1)+.22*math.sin(2*pi*5*u+2))))**.55
def pumf(u,v,w=RW,h=RH,ins=0):
    a=2*pi*u;b=pi*v;s=math.sin(b);c=math.cos(b);k=(1-ins*.0)-.115*(1-groove(u))*s**.6;lump=1+.035*math.sin(3*a+.6)+.025*math.sin(5*a+2)
    r=w*k*lump*max(0,s)**.74;z=math.copysign(abs(c)**.92,c)*h/2
    if v<.5:z-=.20*h*math.exp(-(s/.34)**2)*(1+.35*(groove(u)-.5))
    else:z=max(z,-h*.475)+.03*h*(1-s)*0
    return(r*math.cos(a),r*math.sin(a),z+h*.475)
def stem(p,h,k=1.0):
    def f(u,v):
        a=2*pi*u;q=v;r=(.155-.075*q**.6+.045*(q>.93)+.10*max(0,.16-q)/.16)*(1+.17*math.cos(6*a+q*2.2));return((r*math.cos(a)+.10*q*q),(r*math.sin(a)-.04*q),.52*q)
    o=grid('stem',f,60,18,STEM,p);o.location=(0,0,h);o.scale=(k,k,k);mesh('sc',[(.10+.115*math.cos(j*2*pi/24)*(1+.17*math.cos(6*j*2*pi/24+2.2)),-.04+.115*math.sin(j*2*pi/24)*(1+.17*math.cos(6*j*2*pi/24+2.2)),.515) for j in range(24)],[tuple(range(24))],mat('stct','#b9ac72',.9,bump=.6,scale=60),o,False);return o
def pumpkin_(n,parent,m=None,w=RW,h=RH,nu=288,nv=90):
    e=empty(n,(0,0,0),parent);grid('pk',lambda u,v:pumf(u,v,w,h),nu,nv,m or SK,e);stem(e,h*.955-.20*h-.03,h/2.22);return e
def surf(az,z,off=0):   # point and outward direction on the big pumpkin's skin (az in degrees, -90 = front)
    u=(az%360)/360;best=min((abs(pumf(u,v/400)[2]-z),v/400) for v in range(60,400));v=best[1];p=V(pumf(u,v));p2=V(pumf(u,v+.01));tz=(p-p2).normalized();rad=V((math.cos(math.radians(az)),math.sin(math.radians(az)),0));n=(rad-tz*rad.dot(tz)).normalized();return p+n*off,n
# ---------------------------------------------------------------- A: the garden
CA=setcol('A');A=empty('A',(0,0,0));PUM=pumpkin_('PUM',A);PUMH=pumpkin_('PUMH',A)
_o=PUMH.children[0];_f=[tuple(p.vertices) for p in _o.data.polygons];_v=[tuple(q.co) for q in _o.data.vertices]
_in=lambda q:abs(q[0])<.45 and q[1]<-.3 and (q[2]<.94 or q[0]**2+(q[2]-.94)**2<.45**2)
_uv=[tuple(l.uv) for l in _o.data.uv_layers[0].data];_l=[tuple(p.loop_indices) for p in _o.data.polygons];_k=[i for i,f in enumerate(_f) if not all(_in(_v[j]) for j in f)]
_n=mesh('pkh',_v,[_f[i] for i in _k],SK,PUMH);_u=_n.data.uv_layers.new();_c=0
for i in _k:
    for li in _l[i]:_u.data[_c].uv=_uv[li];_c+=1
bpy.data.objects.remove(_o)
SEA={k:empty(k,(0,0,0),A) for k in('aug','oct','win')};GRN=empty('grn',(0,0,0),A);HOU=empty('hou',(0,0,0),A)
SKY={}
for k in('aug','oct','dusk','nite'):
    m=imgmat('sk_'+k,I(f'sky_{k}.png'),1.0,1);m.cycles.emission_sampling='NONE';q=quad('sky',84,56,m,A);q.location=(0,46,-7);q.visible_shadow=False;SKY[k]=(q,m)
fen=[wood_('fen%d'%i,c_,.8,.75,.05,pi/2,.62) for i,c_ in enumerate(('#2f8f96','#2a858c','#379aa0'))];rr=random.Random(4)
for i in range(74):
    x=-6.6+i*.18;h_=1.52+rr.uniform(-.015,.015);box('fb',(.165,.03,h_),(x,3.9+rr.uniform(-.006,.006),h_/2),fen[i%3],A,.006)
for i in range(6):box('fp',(.12,.12,1.72),(-6.6+i*2.6,3.96,.86),fen[1],A,.01);ball('fpb',.075,(-6.6+i*2.6,3.96,1.76),fen[0],A,20)
# cottage behind the fence
crm=mat('crm','#fff0d6',.9,bump=.15,scale=30);rfm=mat('rfm','#c4523a',.85,bump=.7,scale=9);CX,CY=-3.15,8.4
box('cw',(4.6,3.2,3.0),(CX,CY,1.5),crm,A,0);RO=mesh('ro',[(CX-2.6,CY-2.0,2.85),(CX+2.6,CY-2.0,2.85),(CX+2.6,CY,5.0),(CX-2.6,CY,5.0)],[(0,1,2,3)],rfm,A,False);mesh('rg',[(CX+2.3,CY-1.6,3.0),(CX+2.3,CY+1.6,3.0),(CX+2.3,CY,4.8)],[(0,1,2)],crm,A,False);box('chm',(.6,.6,1.5),(CX+1.3,CY-.2,5.2),mat('chb','#b4583e',.9,bump=.5,scale=14),A,.01)
WG={k:[] for k in('d','n')}
for x in(CX-1.2,CX+.9):
    box('wf',(1.0,.1,1.1),(x,CY-1.62,2.05),white,A,.02)
    for k,m in(('d',mat('wgd','#7fb0d0',.1,coat=1)),('n',emi('wgn','#ffb858',2.6))):
        for sx in(-1,1):WG[k].append(box('wg',(.40,.06,.92),(x+sx*.22,CY-1.68,2.05),m,A,0))
# trees
TIPS=[(4.3,8.6,3.6),(1.9,10.5,4.3),(6.9,7.4,3.4),(-7.0,9.8,4.4)]
for i,(x_,y_,h_) in enumerate(TIPS):
    for s_,cols in(('aug',['#4f9f3c','#6cb944','#3c8634','#8acb52']),('oct',['#f08a1d','#e2531c','#ffc02e','#c93a1e'])):leaves('tree'+s_,[((x_+.8*math.cos(k*2.1),y_+.7*math.sin(k*2.1),h_+.35*k-.5),(1.1,1.1,.95)) for k in range(5)],6500,.10,cols,SEA[s_],20+i)
    for s_ in('aug','oct'):tube('trk',[(x_,y_,0),(x_,y_+.1,h_)],.16,mat('bark','#5a4336',.95,bump=.8,scale=40),SEA[s_],rad=[1.3,.6])
#FIR
FT_=[firtree(1),firtree(2)]
for i,(x,y,H_) in enumerate(((3.4,6.4,4.6),(5.6,8.0,5.8),(1.6,9.5,4.4),(-6.6,7.4,5.6),(7.6,11,6.5),(.2,13.0,5.2))):o=bpy.data.objects.new('fir',FT_[i%2]);link(o,SEA['win']);o.location=(x,y,0);o.scale=(H_*1.12,H_*1.12,H_);o.rotation_euler=(0,0,i*1.3)
# lawn, soil bed
quad('gd',60,60,mat('grd','#4c7a2c',.95,bump=.4,scale=30,c2='#5f9336'),GRN,True).location=(0,12,-.035)
RN=np.random.default_rng(5);n=60000;x=RN.uniform(-3.6,3.6,n);y=-5.2+9*RN.random(n)**1.0;ok=((x/2.1)**2+((y-.0)/1.55)**2>1+.05*np.sin(np.arctan2(y,x)*7))&(abs(x)<(y+7.3)*.42);x,y=x[ok],y[ok];n=len(x);L=RN.uniform(.05,.12,n);dx,dy=RN.normal(size=n)*.4,RN.normal(size=n)*.4;strandsob(np.stack([np.stack([x,y,0*x-.03],1),np.stack([x+dx*L*.4,y+dy*L*.4,L*.6-.02],1),np.stack([x+dx*L*1.1,y+dy*L*1.1,L-.02],1)],1),[.0040,.0032,.0008],furmat('grsm','#2f7a22','#8fd04a',.6),GRN)
soil=mat('soil','#4a2f1e',.98,bump=1.0,scale=24,c2='#6b4730')
def bedf(u,v):a=2*pi*u;r=v;x_=2.1*r*math.cos(a);y_=1.55*r*math.sin(a);return(x_,y_,.05*(1-v**4)+.030*nn(x_,y_,5)+.018*nn(x_,y_,16,1))
grid('bed',bedf,90,40,soil,GRN)
straw=mat('straw','#e6c25a',.8);RS=np.random.default_rng(9);n=1500;a_=RS.uniform(0,6.28,n);rq=RS.uniform(.55,.98,n);x=2.0*rq*np.cos(a_);y=1.45*rq*np.sin(a_);b_=RS.uniform(0,3.14,n);l=RS.uniform(.06,.16,n);strandsob(np.stack([np.stack([x-l*np.cos(b_),y-l*np.sin(b_),.06+.0*x],1),np.stack([x,y,.075+RS.uniform(0,.03,n)],1),np.stack([x+l*np.cos(b_),y+l*np.sin(b_),.06+0*x],1)],1),[.004,.004,.004],straw,GRN)
# pumpkin leaves on stalks, tendrils
def leafme(sd):
    R_=random.Random(sd);ph=R_.uniform(0,6)
    def f(u,v):
        a=2*pi*u;r=v*(.86+.13*math.cos(5*a)+.035*math.cos(15*a+ph)+.02*math.cos(27*a))*(1-.40*math.exp(-((math.cos(a/2-pi/4+.0)**2)/.02)));return(r*math.cos(a),r*math.sin(a),.20*v*v*math.cos(5*a)*.35-.32*v*v+.07*v*math.cos(10*a+ph))
    me=grid('plf',f,80,8,None,None);return me
def leafpm(n,c1,c2):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=nodes(m);u=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');L.new(u.outputs['UV'],s.inputs[0]);w=N.new('ShaderNodeMath');w.operation='MULTIPLY';w.inputs[1].default_value=2*pi*5;L.new(s.outputs[0],w.inputs[0]);c=N.new('ShaderNodeMath');c.operation='COSINE';L.new(w.outputs[0],c.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.90;r.color_ramp.elements[1].position=1.0;r.color_ramp.elements[0].color=lin(c1);r.color_ramp.elements[1].color=lin(c2);L.new(c.outputs[0],r.inputs[0]);L.new(r.outputs[0],B_(m,'Base Color'));B_(m,'Roughness').default_value=.6;B_(m,'Sheen Weight').default_value=.3;return m
_lf=[leafme(i) for i in range(3)];[bpy.data.objects.remove(o,do_unlink=False) for o in []]
LFM=[leafpm('plm%d'%i,c1,'#b9d98a') for i,c1 in enumerate(('#3f8f34','#4fa33c','#358030'))]
for o,m in zip(_lf,LFM):o.data.materials.clear();o.data.materials.append(m);o.hide_render=True;o.name='proto'
stk=mat('stk','#7fae4a',.6)
def pleaf(p,x,y,z,s,tilt,rz,i):
    o=bpy.data.objects.new('lf',_lf[i%3].data);link(o,p);o.location=(x,y,z);o.scale=(s,s,s);o.rotation_euler=(tilt*math.cos(rz),tilt*math.sin(rz),rz*1.7);tube('st',[(x*.92,y*.92,.03),(x*.97,y*.97,z*.6),(x,y,z)],.011*s/.25,stk,p);return o
rl=random.Random(7)
def vines(p,n,rmin,rmax,seed,smin=.16,smax=.30):
    q=random.Random(seed)
    for i in range(n):
        a=q.uniform(0,2*pi);r=q.uniform(rmin,rmax)
        if math.sin(a)<-.55 and q.random()<.5:a=-a
        x_,y_=1.25*r*math.cos(a),r*math.sin(a);pleaf(p,x_,y_,q.uniform(.12,.34),q.uniform(smin,smax),q.uniform(-.5,.5),q.uniform(0,6),i)
vines(SEA['aug'],46,.80,1.9,3);vines(SEA['oct'],30,1.42,2.0,5,.16,.27)
for k in range(9):
    a=.7*k;tube('vn',[((.5+.35*j)*math.cos(a+.12*j*j*.5)*1.2,(.5+.35*j)*math.sin(a+.12*j*j*.5),.06+.05*math.sin(j*2.1)) for j in range(5)],.017,stk,SEA['aug'])
#PLANTS
B=SEA['aug']
for i,(x_,y_,h_,s_) in enumerate(((-2.25,3.0,1.9,1.5),(-1.65,3.35,2.3,1.6),(-2.8,3.3,2.15,1.5),(2.0,3.1,2.0,1.5),(2.6,3.35,2.35,1.6))):sunflower(x_,y_,h_,s_,-pi/2+(.2 if i%2 else -.2),i)
leaves('flv',[((0,-.6,.012),(3.4,2.6,.02))],1100,.055,['#f08a1d','#e2531c','#ffc02e','#c93a1e'],SEA['oct'],9)
# ---- the wheelbarrow, k 0 = fine, 1 = flattened
BAR=empty('bar',(0,0,0),SEA['aug']);BAR.rotation_euler=(0,0,.55);red=mat('bred','#d8141f',.30,coat=.8);hwd=wood_('hwd','#d99a55',1.4,.5,.2,0,.6)
def tray(u,v):
    a=2*pi*u;sx=.40+.20*v;sy=.27+.13*v;q=lambda t:math.copysign(abs(t)**.55,t);return(sx*q(math.cos(a))+.06*v*(math.cos(a)<0)*-1,sy*q(math.sin(a)),.30*v)
TRY=empty('try',(0,0,.34),BAR);grid('tr',tray,72,8,red,TRY);grid('tr0',lambda u,v:(tray(u,0)[0]*v,tray(u,0)[1]*v,0),40,2,red,TRY);tube('trr',[tuple(V(tray(j/36,1))) for j in range(36)],.013,red,TRY,cyc=True)
HNL=[]
for s_ in(-1,1):e=empty('hn',(.0,s_*.22,.30),BAR);tube('hd',[(-.72,-s_*.12,-.06),(0,0,.0),(.62,s_*.05,.10),(1.02,s_*.08,.24)],.024,hwd,e);tube('gp',[(.82,s_*.065,.165),(1.03,s_*.08,.245)],.031,mat('grip','#1c1c20',.6),e);HNL.append(e)
WHE=empty('whe',(-.70,0,.19),BAR);w_=grid('tyre',lambda u,v:((.145+.052*math.cos(2*pi*v))*math.cos(2*pi*u),.052*math.sin(2*pi*v),(.145+.052*math.cos(2*pi*v))*math.sin(2*pi*u)),40,16,mat('tyre','#1d1d20',.7,bump=.4,scale=60),WHE);o=lathe('hub',[(0,-.03),(.11,-.03),(.115,.03),(0,.03)],mat('hubm','#f4c21e',.4,coat=.5),(0,0,0),WHE,28);o.rotation_euler=(pi/2,0,0)
LEG=[]
for s_ in(-1,1):e=empty('lg',(.28,s_*.24,.33),BAR);tube('l',[(-.06,0,0),(.02,s_*.02,-.31),(.10,s_*.02,-.31),(.16,0,0)],.013,mat('legm','#2a2c33',.4,metal=.6),e);LEG.append(e)
def barrow(k):
    TRY.location.z=.34-.27*k;TRY.scale=(1+.16*k,1+.24*k,1-.45*k);WHE.location=(-.70-.18*k,.0,.19-.095*k);WHE.rotation_euler=(1.18*k,0,.25*k)
    for s_,e,l_ in zip((-1,1),HNL,LEG):e.location.z=.30-.22*k;e.rotation_euler=(0,-.42*k,s_*.22*k);l_.location.z=.33-.27*k;l_.rotation_euler=(s_*-1.35*k,0,0);l_.location.y=s_*(.24+.16*k)
# ---- the greenhouse (stands on z=0) with tomatoes
GH=empty('gh',(0,0,0),SEA['oct']);alu=mat('alu','#f4f7f4',.35,coat=.4);gls=glassm('ghg','#eafaf4',1.3,.02);GW,GD,GZ,GR=1.50,1.15,1.15,1.62
def bar(a,b,r=.024):a,b=V(a),V(b);o=box('br',(r*2,r*2,(b-a).length+r),(a+b)/2,alu,GH,.004);o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler()
for y in(-GD/2,GD/2):
    for x in(-GW/2,-GW/4,0,GW/4,GW/2):bar((x,y,0),(x,y,GZ));bar((x,y,GZ),(x,0,GR))
    for z in(0,GZ/2,GZ):bar((-GW/2,y,z),(GW/2,y,z))
    q=mesh('g',[(-GW/2,y,0),(GW/2,y,0),(GW/2,y,GZ),(-GW/2,y,GZ)],[(0,1,2,3)],gls,GH,False);mesh('g',[(-GW/2,y,GZ),(GW/2,y,GZ),(GW/2,0,GR),(-GW/2,0,GR)],[(0,1,2,3)],gls,GH,False)
bar((-GW/2,0,GR),(GW/2,0,GR))
for x in(-GW/2,GW/2):
    for z in(0,GZ/2,GZ):bar((x,-GD/2,z),(x,GD/2,z))
    bar((x,0,0),(x,0,GR));mesh('g',[(x,-GD/2,0),(x,GD/2,0),(x,GD/2,GZ),(x,0,GR),(x,-GD/2,GZ)],[(0,1,2,3,4)],gls,GH,False)
tom=mat('tom','#e81d12',.18,coat=.9);TOMS=empty('toms',(0,0,.42),GH);rt=random.Random(3)
box('shf',(1.42,.30,.03),(0,.32,.0),hwd,TOMS,.004)
for i,x in enumerate((-.52,-.18,.18,.52)):
    lathe('pot',[(0,0),(.075,0),(.095,.14),(.105,.14),(.105,.165),(.088,.165),(.085,.14),(0,.13)],mat('terr','#c8653a',.85,bump=.2),(x,.32,.015),TOMS,28);tube('ts',[(x,.32,.12),(x+.02,.30,.4),(x,.32,.62)],.009,stk,TOMS);leaves('tl',[((x,.32,.42),(.13,.13,.22))],170,.05,['#3f8f34','#57ab3f'],TOMS,40+i)
    for j in range(6):ball('t',.036,(x+rt.uniform(-.11,.11),.32-rt.uniform(.06,.14),.26+j*.065),tom,TOMS,18)
GH.scale=(1.18,)*3
def gh(x,z,ry,rx=0,rz=.18):GH.location=(x,0,z);GH.rotation_euler=(rx,ry,rz)
# ---------------------------------------------------------------- the pumpkin is a house now
doorm=wood_('doorm','#1257c0',1.1,.35,.6,0,.72);frm=wood_('frm','#fff3dc',1.2,.5,.2,0,.8);DZ,DW_,DH=.10,.74,1.22;yF=-(RW*1.0)-.045
def arch(w,h,n=22):r=w/2;return [(-r,0),(r,0)]+[(r*math.cos(a),h-r+r*math.sin(a)) for a in np.linspace(0,pi,n)]
def slab(n,P,y0,y1,m,parent,bev=.006):
    k=len(P);v=[(x,y0,z) for x,z in P]+[(x,y1,z) for x,z in P];f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)];o=mesh(n,v,f,m,parent,False,0,bev);me=o.data
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free();return o
FRO=empty('fro',(0,yF,DZ),HOU)
def ring(P1_,P2_,y0,y1,m,parent):   # frame between two outlines with the same number of points (open at the bottom)
    k=len(P1_);v=[(x,y,z) for y in(y0,y1) for P in(P1_,P2_) for x,z in P];f=[]
    for i in range(k-1):f+=[(i,i+1,k+i+1,k+i),(2*k+i,3*k+i,3*k+i+1,2*k+i+1),(i,2*k+i,2*k+i+1,i+1),(k+i,k+i+1,3*k+i+1,3*k+i)]
    return mesh('rg',v,f,m,parent,False,0,.008)
def archo(w,h,n=22):r=w/2;return [(r,0)]+[(r*math.cos(a),h-r+r*math.sin(a)) for a in np.linspace(0,pi,n)]+[(-r,0)]
ring(archo(DW_,DH),archo(DW_+.20,DH+.10),-.05,.55,frm,FRO)
gw=imgmat('dglow',I('w_plain.png'),2.4,1);gw.cycles.emission_sampling='NONE';_dm=imgmat('dglo',I('inside.png'),1.7,1);_dm.cycles.emission_sampling='NONE';dgq=quad('dg',1.70,2.10,_dm,FRO);dgq.location=(0,1.15,-.10)
DR=empty('dr',(-DW_/2,-.02,0),FRO);PLK=[(x+DW_/2,z) for x,z in arch(DW_-.02,DH-.01)];slab('dl',PLK,-.022,.022,doorm,DR)
for i in range(1,5):x=i*DW_/5;top_=DH-DW_/2+math.sqrt(max(0,(DW_/2)**2-(x-DW_/2)**2))-.03;box('pl',(.008,.006,top_),(x,-.0235,top_/2),mat('gap','#0a2f70',.8),DR,0)
for z in(.20,.86):box('hg',(.46,.008,.045),(.25,-.028,z),mat('iron','#20242e',.45,metal=.7),DR,.003);ball('hgt',(.03,.005,.03),(.49,-.028,z),MC['iron'],DR,16)
ball('kn',.032,(DW_-.09,-.055,.56),brass,DR,24);tube('kns',[(DW_-.09,0,.56),(DW_-.09,-.05,.56)],.011,brass,DR);box('lb',(.20,.012,.055),(DW_/2,-.028,.34),brass,DR,.006)
PLT=empty('plt',(DW_/2,-.030,.575),DR);box('pb',(.50,.022,.200),(0,-.008,.100),wood_('plw','#ffe9bf',1.6,.6,.1,0,.8),PLT,.008);q=quad('pt',.485,.170,img('ptx','plate.png',.7,True),PLT);q.location=(0,-.0205,.016);[ball('sc',.0075,(a*.232,-.020,.100),brass,PLT,12) for a in(-1,1)]
SNM=mat('snow','#f3f7ff',.75,sss=.0,bump=.22,scale=70,sheen=.3);B_(SNM,'Specular IOR Level').default_value=.35
# snow blown onto the name plate: it goes where the mitten has been
_pn=nn
def psn(u,v):
    x=(u-.5)*.60;z=-.022+.262*v;e=min(1,min(u,1-u)*9)*min(1,min(v,1-v)*6);return(x*(1+.05*nn(z,2,9)),-.020-(.026+.012*nn(x,z,16)+.007*nn(x,z,40))*e**.5+.010*(1-e),z+.012*nn(x,5,12))
PSN=grid('psn',psn,84,36,SNM,PLT);_ps=np.empty(len(PSN.data.vertices)*3,'f4');PSN.data.vertices.foreach_get('co',_ps);_ps=_ps.reshape(-1,3)
def wiped(x0):   # everything right of x0 is wiped clean
    q=_ps.copy();ed=x0+.020*np.sin(q[:,2]*60)+.012*np.sin(q[:,2]*140);k=np.clip((ed+.022-q[:,0])/.022,0,1);hump=np.exp(-((q[:,0]-ed+.012)/.018)**2);q[:,1]=np.where(k<=0,.004,q[:,1]*k-.016*hump*(k>0));PSN.data.vertices.foreach_set('co',q.reshape(-1));PSN.data.update()
CRB=[ball('cr',rr.uniform(.006,.014),(0,0,0),SNM,PLT,8) for _ in range(46)];_cr=[(rr.uniform(-.25,.25),rr.uniform(.0,.2),rr.uniform(-.25,.25),rr.uniform(-.5,-.05),rr.uniform(0,.5)) for _ in CRB]
def crumbs(t,xf):   # xf(t') = where the mitten was at t'; crumbs start when it passes
    for o,(x,z,vx,vy,vz) in zip(CRB,_cr):
        a=None
        for i in range(60):
            if xf(i/40)<=x:a=t-i/40;break
        on=a is not None and 0<=a<1.0;o.hide_render=not on
        if on:o.location=(x+vx*a-.25*a,-.04+vy*a,z+vz*a-4.9*a*a)
# step, lantern, wellies
stone=mat('stone','#a9a4a0',.9,bump=.5,scale=18);box('stp',(1.05,.55,.10),(0,yF-.24,.05),stone,HOU,.03)
#WELLY
GB=welly(HOU,'#2f6b35',1.22,'#d9c08a');GB.location=(.68,yF-.52,.045);GB.rotation_euler=(0,0,.25);GB2=welly(HOU,'#2f6b35',1.22,'#d9c08a');GB2.location=(.88,yF-.46,.045);GB2.rotation_euler=(0,0,-.05)
MB=empty('mb',(0,0,0),HOU);m1=welly(MB,'#ffc21c',.98);m1.location=(1.10,yF-.55,.045);m1.rotation_euler=(0,0,.12);m2=welly(MB,'#ffc21c',.98);m2.location=(1.26,yF-.48,.045);m2.rotation_euler=(0,.0,-.35)
LAN=empty('lan',(-.70,yF-.36,.05),HOU);irn=MC['iron']
lathe('l0',[(0,0),(.085,0),(.085,.03),(.07,.04),(0,.04)],irn,(0,0,0),LAN,28);lathe('l1',[(.085,.25),(.055,.31),(.03,.33),(0,.34)],irn,(0,0,0),LAN,28);[tube('lr',[(.075*math.cos(a),.075*math.sin(a),.03),(.075*math.cos(a),.075*math.sin(a),.26)],.005,irn,LAN) for a in(.78,2.36,3.93,5.5)];tube('lh',[(-.06,0,.30),(-.05,0,.42),(.05,0,.42),(.06,0,.30)],.005,irn,LAN);LFL=ball('lf',(.020,.020,.045),(0,0,.12),emi('lfm','#ffc15a',14),LAN,14);lathe('lc',[(0,.04),(.030,.04),(.030,.09),(0,.09)],white,(0,0,0),LAN,20);lathe('lgl',[(.066,.04),(.066,.25)],glassm('lglm','#fff6df',.7),(0,0,0),LAN,28)
# round windows
WIN={}
def porthole(k,az,z,r,pic):
    p,n_=surf(az,z,.02);e=empty('ph'+k,p,HOU);e.rotation_euler=n_.to_track_quat('-Y','Z').to_euler();o=lathe('fr',spl([(r-.01,0),(r+.02,.05),(r+.065,.055),(r+.085,.02),(r+.075,-.14)],4),frm,(0,0,0),e,56);o.rotation_euler=(pi/2,0,0)
    L={}
    for q,kk in pic.items():
        m=imgmat('wp'+k+q,I(kk),2.1 if q!='off' else .06,.3);m.cycles.emission_sampling='NONE';g_=mesh('pn',[(r*math.cos(j*2*pi/40),0,r*math.sin(j*2*pi/40)) for j in range(40)],[tuple(range(40))],m,e,False);uv=g_.data.uv_layers.new()
        for j in range(40):uv.data[j].uv=(.5+.5*math.cos(j*2*pi/40),.5+.5*math.sin(j*2*pi/40))
        g_.location=(0,-.012,0);L[q]=(g_,m)
    box('b1',(2*r,.022,.022),(0,-.03,0),frm,e,.004);box('b2',(.022,.022,2*r),(0,-.03,0),frm,e,.004);cp=grid('sn',lambda u,v:((r+.05)*math.cos(pi*(.18+.64*u)),-.025-.055*math.cos(pi*v)*1.0,(r+.055)*math.sin(pi*(.18+.64*u))+.055*math.sin(pi*v)*math.sin(pi*u)**.5*(1+.3*nn(u*3,az,2))),30,10,SNM,e);WIN[k]=(e,L);return e
porthole('L',-128,1.12,.20,{'lit':'w_kettle.png','two':'w_kettle.png'});porthole('R',-52,1.12,.20,{'lit':'w_plain.png','two':'w_two.png'})
def wins(on,two=False,kl=1,kr=1):
    for k,g_ in(('L',kl),('R',kr)):
        for q,(o,m) in WIN[k][1].items():o.hide_render=(q=='two')!=two;B_(m,'Emission Strength').default_value=.05+1.45*g_*on
# stove pipe
PIP=empty('pip',(.52,.10,1.66),HOU);tin=mat('tin','#8d949c',.32,metal=.9,bump=.1,scale=40);lathe('p',[(.085,0),(.085,.62),(.095,.62),(.095,.66),(.080,.66)],tin,(0,0,0),PIP,36);lathe('pc',[(.0,.86),(.15,.77),(.155,.76),(0,.80)],tin,(0,0,0),PIP,36);[tube('pl',[(.08*math.cos(a),.08*math.sin(a),.64),(.09*math.cos(a),.09*math.sin(a),.78)],.006,tin,PIP) for a in(0,2.1,4.2)];lathe('psn',spl([(.157,.765),(.13,.81),(.06,.885),(0,.90)],3),SNM,(0,0,0),PIP,36)
# snow on the pumpkin: thick on top, ragged edge
def snc(u,v):
    a=2*pi*u;ed=.265+.055*nn(math.cos(a)*1.0,math.sin(a),2.3)+.045*nn(math.cos(a),math.sin(a),6)-.035*(1-groove(u));vv=ed*v;p=V(pumf(u,vv));q=V(pumf(u,min(1,vv+.01)));c_=V((0,0,1.0));n_=(p-c_).normalized();th=.105*(1-v**5)**.5*(1+.18*nn(p.x,p.y,3))-.02;return tuple(p+V((n_.x*.6,n_.y*.6,max(.55,n_.z)))*th)
SNC_=grid('snc',snc,220,40,SNM,HOU)
SW_=empty('sw',(0,0,0),SEA['win']);q=quad('sng',80,60,SNM,SW_,True);q.location=(0,24,.015)
RES=.022;GX0,GX1,GY0,GY1=-4.2,4.2,-6.6,3.92;NX,NY=int((GX1-GX0)/RES)+1,int((GY1-GY0)/RES)+1;HB_=base(NY,NX,RES)+.02;XX,YY=np.meshgrid(np.arange(NX)*RES+GX0,np.arange(NY)*RES+GY0);HB_=HB_+.10*np.exp(-((np.hypot(XX/1.0,YY/1.0)-1.35)/.28)**2)*(~((abs(XX)<.62)&(YY<-.8)))+.05*np.clip((YY-2.6)/1.2,0,1);HB_=HB_-.055*np.clip(1-abs(XX+.02)/.62,0,1)**.5*np.clip((-1.25-YY)/.3,0,1)*np.clip((YY+3.4)/1.0,0,1)
Ha=HB_.copy();WLK=[(.35,-6.5),(.10,-5.2),(-.12,-4.2),(.05,-3.2),(.12,-2.4),(.02,-1.95)]
walk(Ha,WLK,'boot',RES,GX0,GY0,.44,.10,.05,0,5);FA=field('fa',cv2.GaussianBlur(HB_,(0,0),.7),GX0,GY0,RES,SW_);FB=field('fb',cv2.GaussianBlur(Ha,(0,0),.7),GX0,GY0,RES,SW_)
for i in range(74):cap(-6.6+i*.18-.082,-6.6+i*.18+.082,3.9,1.50,.055,.060+.012*math.sin(i*1.9),SW_,i)
for i in range(6):ball('fs',(.075,.075,.06),(-6.6+i*2.6,3.96,1.80),SNM,SW_,18)
RSN=mesh('rsn',[(CX-2.65,CY-2.08,2.90),(CX+2.65,CY-2.08,2.90),(CX+2.65,CY,5.10),(CX-2.65,CY,5.10)],[(0,1,2,3)],SNM,SW_,False,0,0);cap(CX-2.65,CX+2.65,CY-2.05,2.80,.25,.17,SW_,2)
# fairy lights from the pipe to the fence, both sides
FAI=empty('fai',(0,0,0),HOU);FLM=[emi('fl%d'%i,c_,9) for i,c_ in enumerate(('#ffc45a','#ff5a4a','#5ad0ff','#7dff8a'))]
for a,b,sg in(((.50,.05,2.25),(3.5,3.8,1.75),.55),((.50,.05,2.25),(-3.3,3.8,1.75),.65)):
    pt_=[V(a).lerp(V(b),u)-V((0,0,sg*4*u*(1-u)*.55)) for u in np.linspace(0,1,26)];tube('wr',[tuple(p) for p in pt_],.007,MC['iron'],FAI)
    for j,p in enumerate(pt_[1:-1]):ball('fb',.034,p-V((0,0,.05)),FLM[j%4],FAI,12)
# smoke / steam: soft noise on a see-through sheet that faces the camera
def steammat(name,c=(1,.93,.88,1),dens=.7,sc=(2.6,1.0)):
    m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];N=nt.nodes.new;tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc[0],sc[1],1);no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=3;no.inputs['Distortion'].default_value=1.0;r=N('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.72
    nt.links.new(tc.outputs['UV'],mp.inputs[0]);nt.links.new(mp.outputs[0],no.inputs[0]);nt.links.new(no.outputs[0],r.inputs[0]);sp=N('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['UV'],sp.inputs[0])
    def ma(op,a,b=None):
        q=N('ShaderNodeMath');q.operation=op
        for i,z in enumerate((a,b)):
            if z is None:continue
            if hasattr(z,'links'):nt.links.new(z,q.inputs[i])
            else:q.inputs[i].default_value=z
        return q.outputs[0]
    w_=ma('ADD',ma('MULTIPLY',sp.outputs[1],.36),.10);dx=ma('DIVIDE',ma('ABSOLUTE',ma('SUBTRACT',sp.outputs[0],.5)),w_);ux=ma('MAXIMUM',ma('SUBTRACT',1.0,ma('POWER',dx,2.0)),0.0);uz=ma('MULTIPLY',ma('SUBTRACT',1.0,sp.outputs[1]),ma('MINIMUM',ma('MULTIPLY',sp.outputs[1],12.0),1.0));k=ma('MULTIPLY',ma('MULTIPLY',ma('MULTIPLY',r.outputs[0],ux),uz),dens)
    em=N('ShaderNodeEmission');em.inputs[0].default_value=c;em.inputs[1].default_value=.9;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');ou=N('ShaderNodeOutputMaterial');nt.links.new(k,mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0]);m.cycles.emission_sampling='NONE';return m,mp,em
SMK,SMP,SME=steammat('smoke',(.95,.80,.85,1),1.15,(1.5,1.5));SMO=quad('smk',.95,1.9,SMK,HOU);SMO.location=(.60,.10,2.48);SMO.visible_shadow=False
def smoke(t,c='#f3d6e0',k=.9):SMP.inputs['Location'].default_value=(0,-t*.55,t*.1);SME.inputs[0].default_value=lin(c);SME.inputs[1].default_value=k
P_=empty('sky_',(0,0,0),HOU)
#BURST
# ---------------------------------------------------------------- J: July, the marble (centimetre world, true metres)
CJ=setcol('J');J=empty('J',(0,0,0));soJ=mat('soj','#4a2d1c',.98,bump=1.0,scale=190,c2='#71492f')
grid('gj',lambda u,v:((u-.5)*.9,-.25+.9*v,.010*nn(u*9,v*9,1.2)+.0045*nn(u*9,v*9,5,2)+.002*nn(u*9,v*9,14,4)),150,150,soJ,J,None,False)
SKS=skinm('skins','skin_s.png','skin_h.png',.35,.4,.25);SPM=empty('spm',(0,0,0),J);grid('sp',lambda u,v:pumf(u,v,.0125,.0205),120,50,SKS,SPM);o=stem(SPM,.0150,.021);tube('vj',[(.0015,-.001,.0245),(.004,.004,.032),(.018,.016,.034),(.05,.035,.020),(.11,.06,.006)],.0018,mat('stj','#8fbf52',.5),SPM);pet=mat('pet','#ffb51f',.6,sss=.1)
MRB=ball('mrb',.0118,(0,0,0),mat('mrbg','#d9f2ff',.02,coat=1),J,48);m=MC['mrbg'];B_(m,'Transmission Weight').default_value=1.0;B_(m,'IOR').default_value=1.45
for k,c_ in enumerate(('#1b5cff','#ffd21c','#e8202c')):
    a0=k*2.1;grid('sw',lambda u,v,a0=a0:(lambda a,r:(r*math.cos(a),r*math.sin(a),.0085*(2*v-1)))(a0+2.6*v+ .9*(u-.5),.0045*math.sin(pi*(.12+.76*v))+.001),8,24,mat('swl'+c_,c_,.3,emit=.25),MRB)
LFJ=[]
for i,(x,y,z,s,tl,rz) in enumerate(((-.075,.09,.060,.075,.5,.4),(.085,.085,.070,.085,-.4,2.0),(.02,.16,.085,.09,.3,4.0),(-.11,.0,.045,.05,.7,1.0),(.11,-.005,.04,.045,-.7,3.0),(-.03,.20,.05,.10,.2,5.2))):o=bpy.data.objects.new('lfj',_lf[i%3].data);link(o,J);o.location=(x,y,z);o.scale=(s,)*3;o.rotation_euler=(tl,.2,rz);tube('sj',[(x*.8,y*.9+.01,0),(x*.9,y,z*.6),(x,y,z)],.0024,mat('stj','#8fbf52',.5),J)
LBJ=empty('lbj',(-.0135,.040,0),J);LBJ.scale=(.74,)*3;LBJ.rotation_euler=(-.10,.03,.10);box('lb',(.040,.0025,.075),(0,.0016,.034),wood_('lbw','#e8cf9a',12,.7,0,0,.8),LBJ,.0008);q=quad('lq',.038,.0623,img('lbx','label.png',.8),LBJ);q.location=(0,0,.008)
# ---------------------------------------------------------------- P: the phone on a knitted blanket
CP=setcol('P');P=empty('P',(0,0,0));KB=knitm('kb',c='#f6b22e');KB2=knitm('kb2',c='#ff8a1f')
def blk_(u,v):x=(u-.5)*1.1;y=(v-.5)*1.3;return(x,y,-.014+.020*nn(x,y,3.2)*min(1,(abs(x)/.10)**2+(abs(y)/.16)**2)+.004*nn(x,y,9,2)*min(1,(abs(x)/.07)**2+(abs(y)/.12)**2))
kuv(grid('bl',blk_,140,160,KB,P),30,23)
PH,SC=phone(SCR,P)
MUG=empty('mug',(-.085,.115,-.012),P);lathe('m',spl([(0,0),(.036,0),(.041,.006),(.042,.05),(.041,.092),(.038,.092),(.037,.05),(.030,.010),(0,.008)],4),mat('mugo','#1b57c8',.2,coat=.8),(0,0,0),MUG,48);lathe('t',[(0,.080),(.0375,.080)],mat('team','#9a4a18',.08,coat=1),(0,0,0),MUG,40);tube('h',[(-.038,0,.075),(-.068,0,.070),(-.066,0,.030),(-.036,0,.024)],.0055,MC['mugo'],MUG)
SED=mat('seed','#fff0cf',.6,coat=.2)
for i in range(9):o=ball('sd',(.0055,.0085,.0018),(.066+.022*(i%3)+rr.uniform(-.006,.006),-.075+.022*(i//3)+rr.uniform(-.006,.006),.002),SED,P,16);o.rotation_euler=(rr.uniform(-.3,.3),rr.uniform(-.3,.3),rr.uniform(0,3))
# ---------------------------------------------------------------- I: inside the pumpkin
CI=setcol('I');Q=empty('Q',(0,0,0));FLS=skinm('flesh','flesh.png','flesh_h.png',.42,.25,.9,.10)
grid('in',lambda u,v:(lambda p,g_:(p.x*(1-.07*g_),p.y*(1-.07*g_)+.25,p.z-.02))(V(pumf(u,v,1.70,2.75)),1-groove(u)),288,90,FLS,Q)
fb=wood_('fbw','#c98a4c',.8,.5,.15,0,.55)
for i in range(18):box('fl',(.176,3.2,.03),(-1.53+i*.18,.25,.055+.001*(i%3)),fb,Q,.004)
RG=lathe('rg',[(0,.080),(.72,.080),(.735,.074),(.735,.070)],img('rugm','rug.png',.95,sheen=.4),(0,.45,0),Q,64);uv=RG.data.uv_layers.new()
for l in RG.data.loops:c_=RG.data.vertices[l.vertex_index].co;uv.data[l.index].uv=(c_.x*1.1+.5,c_.y*1.1+.5)
def chair(x,y,rz,m,m2,s=1):
    e=empty('ch',(x,y,.08),Q);e.rotation_euler=(0,0,rz);cush('st',.46,.48,.17,(0,0,.32),(0,0,0),.05,m2,e,.03);cush('bk',.60,.15,.62,(0,.25,.52),(-.14,0,0),.05,m,e,.03)
    for a in(-1,1):cush('am',.13,.54,.14,(a*.31,-.01,.45),(0,0,0),.05,m,e,.012);cush('as',.09,.48,.30,(a*.31,0,.28),(0,0,0),.05,m,e,.01);[tube('lg',[(a*.27,y_,.16),(a*.31,y_*1.1,.0)],.018,hwd,e,rad=[1.2,.7]) for y_ in(-.20,.24)]
    return e
CH1=chair(-.60,.72,.62,mat('tv1','#0f8a92',.95,sheen=.6,bump=.3,scale=300),mat('tv1b','#13a0a8',.95,sheen=.6,bump=.3,scale=300));CH2=chair(.60,.72,-.62,mat('tv2','#c21a4a',.95,sheen=.6,bump=.3,scale=300),mat('tv2b','#dc2a5c',.95,sheen=.6,bump=.3,scale=300))
TB=empty('tb',(0,.42,.08),Q);lathe('tp',[(0,.36),(.215,.36),(.222,.368),(.222,.382),(.215,.39),(0,.39)],hwd,(0,0,0),TB,56);[tube('tl',[(.13*math.cos(a),.13*math.sin(a),.36),(.19*math.cos(a),.19*math.sin(a),0)],.014,hwd,TB) for a in(.5,2.6,4.7)]
# kettle on a little camping stove
KS0=empty('ks0',(0,.05,.39),TB);lathe('sv',[(0,0),(.075,0),(.08,.03),(.05,.05),(0,.05)],mat('svm','#e23a22',.35,coat=.5),(0,0,0),KS0,36);KT=empty('kt',(0,.05,.39),TB);ken=mat('ken','#1b57c8',.16,coat=1);lathe('k',spl([(0,.068),(.078,.068),(.090,.085),(.088,.125),(.062,.170),(.034,.182),(0,.184)],5),ken,(0,0,0),KT,56);ball('kk',.013,(0,0,.196),blk,KT,16);tube('kh',[(-.062,0,.165),(-.060,0,.245),(.060,0,.245),(.062,0,.165)],.0075,hwd,KT);tube('ks',[(.075,0,.105),(.115,0,.135),(.135,0,.172)],.016,ken,KT,rad=[1.3,1,.7]);BLF=lathe('bf',[(.045,.052),(.050,.066)],emi('bfm','#4aa8ff',9),(0,0,0),KS0,36)
KSM,KSP,KSE=steammat('kst',(1,.97,.92,1),1.0,(2.0,1.2));KSO=quad('ks',.26,.62,KSM,KT);KSO.location=(.150,-.01,.175);KSO.visible_shadow=False
def mug_(x,y,c,rz):
    e=empty('mg',(x,y,.39),TB);e.rotation_euler=(0,0,rz);m=mat('mg'+c,c,.2,coat=.8);lathe('m',spl([(0,0),(.034,0),(.038,.006),(.038,.080),(.035,.080),(.034,.012),(0,.008)],4),m,(0,0,0),e,44);lathe('t',[(0,.068),(.0345,.068)],MC['team'],(0,0,0),e,36);tube('h',[(.036,0,.065),(.062,0,.060),(.060,0,.026),(.035,0,.020)],.005,m,e)
mug_(-.135,-.075,'#ffcf2e',2.6);mug_(.135,-.085,'#ffffff',-.5)
# Grandad's arm: oven glove, green cardigan. It pours the tea.
#ARM
# round window at the back with dusk snow in it; strings of lights and seeds
bw=empty('bw',(0,1.60,1.40),Q);bw.rotation_euler=(-.12,0,0);R0=.30;o=lathe('fr',spl([(R0-.01,0),(R0+.02,.05),(R0+.065,.055),(R0+.09,.02),(R0+.08,-.10)],4),frm,(0,0,0),bw,56);o.rotation_euler=(pi/2,0,0);sm_=imgmat('bwp',I('sky_dusk.png'),1.3,.4);sm_.cycles.emission_sampling='NONE';g_=mesh('pn',[(R0*math.cos(j*2*pi/40),0,R0*math.sin(j*2*pi/40)) for j in range(40)],[tuple(range(40))],sm_,bw,False);uv=g_.data.uv_layers.new()
for j in range(40):uv.data[j].uv=(.5+.13*math.cos(j*2*pi/40),.36+.2*math.sin(j*2*pi/40))
box('b1',(2*R0,.022,.026),(0,-.03,0),frm,bw,.004);box('b2',(.026,.022,2*R0),(0,-.03,0),frm,bw,.004)
WB=[emi('wb%d'%i,c_,11) for i,c_ in enumerate(('#ffd98a','#ffc45a'))]
for a,b,sg in(((-1.25,.55,1.55),(0,.95,2.02),.35),((0,.95,2.02),(1.25,.55,1.55),.35),((-1.15,.1,1.75),(1.15,.1,1.75),.30)):
    pt_=[V(a).lerp(V(b),u)-V((0,0,sg*4*u*(1-u)*.6)) for u in np.linspace(0,1,17)];tube('wr',[tuple(p) for p in pt_],.005,MC['iron'],Q)
    for j,p in enumerate(pt_[1:-1]):ball('fb',.021,p-V((0,0,.03)),WB[j%2],Q,12)
# flat cap on a nail
cpm=mat('cpm','#5b6b52',.95,sheen=.4,bump=.5,scale=260,c2='#74866a')
CAPE=empty('cape',(-.84,.50,.615),Q);CAPE.rotation_euler=(.0,.05,.9);ball('c',1,(0,0,0),cpm,CAPE,40,lambda d:(d[0]*.125,d[1]*.145-.02,max(-.012,d[2]*.055)));ball('c2',1,(0,0,0),cpm,CAPE,30,lambda d:(d[0]*.10,-.13+d[1]*.055,.004+d[2]*.010-.02*(abs(d[0])**2)))
# ---------------------------------------------------------------- my mitten (goes with the garden)
col=CA;MTN=empty('mtn',(0,-2,1),A);MA=empty('ma',(0,0,0),MTN);MR=knitm('mr',c='#ffbe1a');MW=knitm('mw',c='#fff4e0')
#MITT
slm=mat('coat','#d4145a',.92,sheen=.6,bump=.55,scale=420);grid('sl',lambda u,v:((.050+.010*v)*math.cos(2*pi*u)*(1+.03*math.sin(v*17+u*6)),(.038+.012*v)*math.sin(2*pi*u)*(1+.03*math.sin(v*17+u*6)),-.108-.75*v),48,40,slm,MA)
