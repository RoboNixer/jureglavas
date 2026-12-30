# ---------------------------------------------------------------- light: one sun through an invisible window with leaves, for any set
dark=mat('dk0','#120a06',.9);LC=bpy.data.collections.new('light');S.collection.children.link(LC);col=LC
SUN=bpy.data.lights.new('sun','SUN');SUN.angle=.014;SO=link(bpy.data.objects.new('sun',SUN));GB=empty('gobo');LV=empty('lv',(0,.05,0),GB);_g=[];random.seed(12)
for x in(-.62,0,.62):_g.append(box('g',(.05,.02,2.4),(x,0,0),dark,GB,0))
for z in(-.95,-.32,.32,.95):_g.append(box('g',(1.4,.02,.045),(0,0,z),dark,GB,0))
for s,l_ in(((4,.02,6),(-2.6,0,0)),((4,.02,6),(2.6,0,0)),((1.4,.02,3),(0,0,2.45)),((1.4,.02,3),(0,0,-2.45))):_g.append(box('g',s,l_,dark,GB,0))
for k in range(46):
    x=random.choice((-1,1))*random.uniform(.30,.66);z=random.uniform(-.4,1.0);s_=random.uniform(.05,.09);a=random.uniform(0,6);_g.append(mesh('lf',[(x+s_*math.cos(a)*c-s_*.42*math.sin(a)*d,0,z+s_*math.sin(a)*c+s_*.42*math.cos(a)*d) for c,d in((1,0),(.4,1),(-.4,.9),(-1,0),(-.4,-.9),(.4,-1))],[tuple(range(6))],dark,LV,False))
for o in _g:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
def day(e,c,at,az,el,t=0,k=1.0,win=True):   # e strength, az/el in degrees = where the sun stands, k = size of the window pattern
    d=V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))));SUN.energy=e;SUN.color=lin(c)[:3];SO.rotation_euler=d.to_track_quat('Z','Y').to_euler();SO.hide_render=e<=0
    GB.location=V(at)+d*2.2;GB.rotation_euler=d.to_track_quat('Y','Z').to_euler();GB.scale=(k,1,k);LV.rotation_euler=(0,.03*math.sin(t*1.7),0);LV.location.x=.03*math.sin(t*1.1)
    for o in _g:o.hide_render=not(win and e>0)
FL=area('fill',(0,0,1),(0,0,0),1,1.5,'#ffffff');F2=area('fill2',(0,0,1),(0,0,0),1,.5,'#ffffff')
def fill(L,loc,tgt,e,size,c):L.data.energy=e;L.data.size=size;L.data.color=lin(c)[:3];L.location=loc;L.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();L.hide_render=e<=0

# ---------------------------------------------------------------- A: the jigsaw. Real interlocking pieces, any picture.
P_=.04;NC,NR=13,18;HI,HJ=6,7;TH=.0026;OX,OY=-(HI+.5)*P_,(HJ+.5)*P_      # the missing piece sits at (0,0)
def bz(p0,p1,p2,p3,n=11):return [tuple((1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c+u**3*d for a,b,c,d in zip(p0,p1,p2,p3)) for u in [i/n for i in range(n)]]
_r=random.Random(21)
def edge(flat):
    if flat:return [(i/10,0) for i in range(10)]
    t=.098;j=lambda:_r.uniform(-.035,.035);a,b,c,d,e=j(),j(),j(),j(),j();s=_r.choice((-1,1))
    q=bz((0,0),(.2,a),(.5+b+d,-t+c),(.5-t+b,t+c))+bz((.5-t+b,t+c),(.5-2*t+b-d,3*t+c),(.5+2*t+b-d,3*t+c),(.5+t+b,t+c))+bz((.5+t+b,t+c),(.5+b+d,-t+c),(.8,e),(1,0));return [(x,s*y) for x,y in q]
HE=[[edge(j in(0,NR)) for i in range(NC)] for j in range(NR+1)];VE=[[edge(i in(0,NC)) for j in range(NR)] for i in range(NC+1)]
def outline(i,j):   # metres, relative to the centre of the piece, y up, counter-clockwise
    top=[(x,-y) for x,y in HE[j][i]];bot=[(x,-1-y) for x,y in HE[j+1][i]];lef=[(y,-x) for x,y in VE[i][j]];rig=[(1+y,-x) for x,y in VE[i+1][j]]
    p=bot+[(1,-1)]+rig[::-1][:-1]+[(1,0)]+top[::-1][:-1]+[(0,0)]+lef[1:]
    q=[p[0]]
    for a in p[1:]:
        if math.hypot(a[0]-q[-1][0],a[1]-q[-1][1])>.004:q.append(a)
    if math.hypot(q[0][0]-q[-1][0],q[0][1]-q[-1][1])<.004:q.pop()
    return np.array([((x-.5)*P_,(y+.5)*P_) for x,y in q])
def inset(p,k):
    a=np.roll(p,1,0);b=np.roll(p,-1,0);d=b-a;d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;n=np.stack([-d[:,1],d[:,0]],1);return p+n*k
def pgeo(i,j):
    p=outline(i,j);A,B,C=inset(p,.00010),inset(p,.00010),inset(p,.00065);n=len(p);v=np.concatenate([np.c_[A,np.zeros(n)],np.c_[B,np.full(n,TH-.0006)],np.c_[C,np.full(n,TH)]])
    f=[(r*n+k,r*n+(k+1)%n,(r+1)*n+(k+1)%n,(r+1)*n+k) for r in(0,1) for k in range(n)]+[tuple(range(2*n,3*n))];return v,f,n
def jigmat(name,emi=None):
    m=mat(name,'#ffffff',.34,coat=.25);N,L=nodes(m);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('village.jpg'),check_existing=True);L.new(t.outputs[0],B_(m,'Base Color'))
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=900;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.05;b.inputs['Distance'].default_value=.001;L.new(n.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'))
    e=N.new('ShaderNodeTexImage');e.name='EM';L.new(e.outputs[0],B_(m,'Emission Color'));B_(m,'Emission Strength').default_value=0;return m
JM=jigmat('jig');card=mat('card','#a99373',.9)
def build(ids,name,parent):
    VV=[];FF=[];UV=[];PI=[];MI=[];o0=0
    for k,(i,j) in enumerate(ids):
        v,f,n=pgeo(i,j);VV.append(v);PI.append(np.full(len(v),k));cx,cy=(i+.5)/NC,1-(j+.5)/NR
        for q in f:FF.append(tuple(a+o0 for a in q))
        MI+=[1]*n+[0]*(n+1);UV.append(np.c_[cx+v[:,0]/(NC*P_),cy+v[:,1]/(NR*P_)]);o0+=len(v)
    VV=np.concatenate(VV);UV=np.concatenate(UV).clip(.001,.999);me=bpy.data.meshes.new(name);me.from_pydata(VV.tolist(),[],FF);l=me.uv_layers.new();ix=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',ix);l.data.foreach_set('uv',UV[ix].ravel());o=link(bpy.data.objects.new(name,me),parent);me.materials.append(JM);me.materials.append(card);me.polygons.foreach_set('material_index',MI);return o,VV.astype('f4'),np.concatenate(PI)
CA=setcol('A');A=empty('A');IDS=[(i,j) for j in range(NR) for i in range(NC) if (i,j)!=(HI,HJ)]
JO,JV,JP=build(IDS,'jigsaw',A);CEN=np.array([((i+.5)*P_+OX,-(j+.5)*P_+OY,0) for i,j in IDS],'f4');DIS=np.hypot(CEN[:,0],CEN[:,1])
def pose_(off,rot):   # per piece: offset (n,3), rotation (n,3) = tilt x, tilt y, spin z
    r=rot[JP];v=JV.copy();cx,sx=np.cos(r[:,0]),np.sin(r[:,0]);y=v[:,1]*cx-v[:,2]*sx;z=v[:,1]*sx+v[:,2]*cx;v[:,1],v[:,2]=y,z
    cx,sx=np.cos(r[:,1]),np.sin(r[:,1]);x=v[:,0]*cx+v[:,2]*sx;z=-v[:,0]*sx+v[:,2]*cx;v[:,0],v[:,2]=x,z;cx,sx=np.cos(r[:,2]),np.sin(r[:,2]);x=v[:,0]*cx-v[:,1]*sx;y=v[:,0]*sx+v[:,1]*cx;v[:,0],v[:,1]=x,y
    v+=(CEN+off)[JP];JO.data.vertices.foreach_set('co',v.astype('f4').ravel());JO.data.update()
_n=len(IDS);_q=np.random.default_rng(8);ANG=np.arctan2(CEN[:,1],CEN[:,0])
RAD=_q.uniform(.10,.42,_n);SPN=_q.uniform(-3.4,3.4,_n);TLT=_q.uniform(-1.1,1.1,(_n,2));HGT=_q.uniform(.06,.40,_n)
rank=np.argsort(np.argsort(-DIS+_q.uniform(-.10,.10,_n)))/_n;ARR=.10+1.18*rank**1.1                 # the ones round the hole come last
def fly(t):
    u=np.clip((t-ARR+.62)/.62,0,1);k=(1-u)**2.2;hop=np.exp(-np.clip(t-ARR,0,9)*18)*np.sin(np.clip(t-ARR,0,9)*40)*.0016*(t>ARR)
    off=np.stack([np.cos(ANG+k*1.2)*RAD*k,np.sin(ANG+k*1.2)*RAD*k,HGT*k+abs(hop)],1);pose_(off.astype('f4'),np.stack([TLT[:,0]*k,TLT[:,1]*k,SPN*k],1).astype('f4'))
def still():pose_(np.zeros((_n,3),'f4'),np.zeros((_n,3),'f4'))
def wave(a,amp=.013,sp=.62,wd=.055):   # the click runs through the whole picture
    r=DIS-a*sp;h=amp*np.exp(-(r/wd)**2)*np.exp(-DIS*1.1)*(a>0);s=-2*r/wd**2*h
    pose_(np.stack([0*h,0*h,h],1).astype('f4'),np.stack([s*np.sin(ANG)*1.0,-s*np.cos(ANG)*1.0,0*h],1).clip(-.5,.5).astype('f4'))
def hero(parent,m=None):
    o,_,_=build([(HI,HJ)],'hero',parent)
    if m:o.data.materials[0]=m
    return o
HP=hero(A)
# Dad's own piece: the same outline, a bit too big, felt-tip on cardboard
om=img('own','own.png',.85);v,f,n_=pgeo(HI,HJ);OWN=mesh('own',[(x*1.17,y*1.17,z) for x,y,z in v.tolist()],f,om,A,False);l=OWN.data.uv_layers.new()
for q in OWN.data.loops:c=OWN.data.vertices[q.vertex_index].co;l.data[q.index].uv=(.5+c.x/.068,.5+c.y/.068)
OWN.data.materials.append(mat('edge','#8a6238',.95));OWN.data.polygons.foreach_set('material_index',[1]*(2*n_)+[0])
# table cloth
def linen(name,c,c2,sc=2600):
    m=mat(name,c,.85,sheen=.25);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');a=[]
    for ax in(0,1):
        w_=N.new('ShaderNodeTexWave');w_.bands_direction='XY'[ax];w_.inputs['Scale'].default_value=170;w_.inputs['Distortion'].default_value=1.2;w_.inputs['Detail'].default_value=2;w_.inputs['Detail Scale'].default_value=3;L.new(tc.outputs['Object'],w_.inputs['Vector']);a.append(w_)
    mu=N.new('ShaderNodeMath');mu.operation='ADD';L.new(a[0].outputs[1],mu.inputs[0]);L.new(a[1].outputs[1],mu.inputs[1]);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.0008;L.new(mu.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'))
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c2);r.color_ramp.elements[1].color=lin(c);r.color_ramp.elements[0].position=.2;r.color_ramp.elements[1].position=1.0;L.new(mu.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
clo=linen('cloth','#ff7d12','#e85a00');T_=quad('table',3,3,clo,A,True);T_.location=(0,0,-.0004)
def mug(parent,loc,rz,c,png=None):
    e=empty('mug',loc,parent);e.rotation_euler=(0,0,rz);m=mat('mug'+c,c,.15,coat=.8);lathe('m',spl([(0,.0),(.034,.0),(.040,.004),(.042,.05),(.042,.092),(.0405,.0955),(.038,.092),(.037,.05),(.034,.008)],4),m,(0,0,0),e,56);lathe('c',[(0,.080),(.0375,.080)],mat('coffee','#4a2410',.08,coat=1),(0,0,0),e,40);tube('h',[(.040,0,.078),(.060,0,.080),(.072,0,.055),(.062,0,.026),(.041,0,.022)],.0055,m,e);return e
MUG=mug(A,(.315,.12,0),.6,'#1a49c8')
def glasses(parent,loc,rz,c='#c8202c'):
    e=empty('gls',loc,parent);e.rotation_euler=(0,0,rz);m=mat('gl'+c,c,.2,coat=.8)
    for s in(-1,1):
        tube('r',[(s*.034+.026*math.copysign(abs(math.cos(a))**.8,math.cos(a)),.021*math.copysign(abs(math.sin(a))**.8,math.sin(a)),.020) for a in [k*pi/10 for k in range(20)]],.0021,m,e,cyc=True)
        lathe('l',[(0,.020),(.0245,.020)],glassm('lens','#eef6ff',.7),(s*.034,0,0),e,30).scale=(1,.8,1);tube('a',[(s*.060,.004,.020),(s*.064,.020,.016),(s*.060,.080,.008),(s*.050,.120,.003)],.0018,m,e)
    tube('b',[(-.009,.006,.021),(0,.009,.022),(.009,.006,.021)],.002,m,e);return e
GLS=glasses(A,(-.325,-.12,0),1.2)
def biscuit(parent,x,y,z,rz):
    e=empty('bi',(x,y,z),parent);e.rotation_euler=(0,0,rz);lathe('b',spl([(0,0),(.030,0),(.0325,.003),(.031,.0075),(.026,.0085),(0,.0085)],3),mat('bisc','#d99a4e',.85,bump=.5,scale=240,c2='#c17f34'),(0,0,0),e,40)
    for k in range(14):a=k*2.4;r_=.0065*math.sqrt(k);ball('c',.0032,(r_*math.cos(a),r_*math.sin(a),.0085),mat('choc','#3a1a0c',.4),e,10)
PLT=empty('plate',(-.33,.20,0),A);lathe('p',spl([(0,.002),(.045,.002),(.062,.006),(.080,.013),(.081,.015),(.062,.009),(.045,.005),(0,.005)],3),mat('plate','#f4f1ea',.15,coat=.7),(0,0,0),PLT,56);[biscuit(PLT,x,y,z,a) for x,y,z,a in((-.02,.01,.005,0),(.03,-.015,.006,1),(.005,.035,.012,2))]
# Dad's shadow: a head and shoulders only the lamp sees
CB_=mat('dk0','#120a06',.9)
def shade():
    p=[]
    for k in range(61):a=pi*1.12-(k/60)*pi*1.24;ea=1+.17*math.exp(-((abs(a-pi/2)-pi/2-.02)/.13)**2);p.append((.098*ea*math.cos(a),.23+.118*math.sin(a)*(1+.05*math.sin(9*a)*math.exp(-((a-pi/2)/.5)**2))))
    p=[(-.42,-.9),(-.40,-.20),(-.33,-.04),(-.20,.035),(-.085,.075),(-.075,.13)]+p+[(.075,.13),(.085,.075),(.20,.035),(.33,-.04),(.40,-.20),(.42,-.9)];o=mesh('shade',[(x,y,0) for x,y in p],[tuple(range(len(p)))],CB_,A,False)
    for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission'):setattr(o,a,False)
    return o
SH=shade();SH.scale=(.42,.42,1);LMP=bpy.data.lights.new('lamp','POINT');LMP.shadow_soft_size=.035;LO=link(bpy.data.objects.new('lamp',LMP),A)
# felt tips, scissors, offcuts (October)
OCT=empty('oct',(0,0,0),A)
def pen(p,x,y,rz,c):
    e=empty('pen',(x,y,.006),p);e.rotation_euler=(pi/2,0,rz);m=mat('pen'+c,c,.3,coat=.5);lathe('b',[(0,-.055),(.0055,-.055),(.0058,.02),(.0052,.022),(.0052,.030),(.0022,.036),(.0016,.042),(0,.043)],mat('penw','#f2f2f0',.35,coat=.4),(0,0,0),e,20);lathe('c',[(.0060,-.056),(.0062,-.025),(.0056,-.025)],m,(0,0,0),e,20);lathe('t',[(.0022,.036),(.0016,.042),(0,.043)],m,(0,0,0),e,12)
pen(OCT,.105,.02,.5,'#1b2f8a');pen(OCT,.120,-.035,-.35,'#c8202c')
def scissors(p,x,y,rz):
    e=empty('sc',(x,y,.004),p);e.rotation_euler=(0,0,rz)
    for s in(-1,1):
        q=empty('s',(0,0,.0012*s),e);q.rotation_euler=(0,0,.22*s);mesh('bl',[(-.006*s,0,0),(.004*s,0,0),(.0015*s,.075,0),(-.002*s,.075,0),(-.006*s,0,.0014),(.004*s,0,.0014),(.0015*s,.075,.0014),(-.002*s,.075,.0014)],[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],chrome,q,False)
        tube('h',[(.012*math.cos(a)-s*.010,-.040+.022*math.sin(a),.001) for a in [k*pi/8 for k in range(16)]],.0040,mat('sch','#1aa08a',.3,coat=.5),q,cyc=True);tube('n',[(0,0,.001),(-s*.004,-.018,.001)],.0045,mat('sch','#1aa08a',.3,coat=.5),q)
    lathe('r',[(0,.004),(.003,.0035),(.0035,0)],brass,(0,0,0),e,14)
scissors(OCT,-.115,-.02,-.5)
v,f,n_=pgeo(3,4);rng_=random.Random(4)
for k in range(5):q=mesh('off',[(x*(.8+.1*k),y*(.7+.1*k),z*.6) for x,y,z in v.tolist()],f,mat('edge','#8a6238',.95),OCT,False);q.location=((-.10,-.075,.08,.13,-.13)[k],(-.115,.09,-.10,.095,.055)[k],0);q.rotation_euler=(0,0,k*1.7)
# the next one: 5,000 pieces of clear blue sky
BX=empty('box',(0,0,0),A);sd=img('bside','boxside.png',.4);BB=box('bx',(.300,.212,.050),(0,0,.025),mat('bxb','#0a62c4',.35,coat=.4),BX,.0015);q=quad('bt',.299,.211,img('btop','boxtop.png',.28),BX,True);q.location=(0,0,.0504);B_(q.data.materials[0],'Coat Weight').default_value=.5
NT=quad('nbox',.172,.110,img('nboxm','n_box.png',.8),BX,True);NT.location=(.045,-.124,.0520);NT.rotation_euler=(0,0,-.09)

# ---------------------------------------------------------------- B: my red duffel coat, lying down, a pocket and what sticks out of it
CB=setcol('B');OB=V((20,0,0));B=empty('B',OB);BCO=B
wool=mat('wool','#e0122e',.92,sheen=.5,bump=.55,scale=520,c2='#b80a24');woolB=mat('woolb','#c40d28',.95,sheen=.4,bump=.5,scale=520,c2='#9c0a20')
def cz(x,y):return .010*math.sin(x*9+1.2*math.sin(y*5))*(.4+.6*abs(math.sin(y*3.1+.6)))+.004*math.sin(x*23+y*13)+.006*nz.noise(V((x*6,y*6,1.7)))
grid('coat',lambda u,v:((u-.5)*.60,(v-.5)*.9,cz((u-.5)*.60,(v-.5)*.9)*min(1,(abs((u-.5)*.6)/.10)**2+.15)),90,130,wool,B)
PW_,PT,PB=.150,.012,-.185
def pk(u,v):   # patch pocket, the mouth stands open a little
    x=(u-.5)*PW_;r=.018;y=PB+(PT-PB)*v;e=min(1,min(u,1-u)/.06,v/.05);z=.0135*math.sqrt(max(0,e*(2-e)))+.010*v**5*(1-(2*u-1)**2)+.0015*math.sin(x*60+y*20);bx=x*(1+.02*math.sin(y*20));return(bx,y+(.006*(1-(2*u-1)**2) if 0 else 0)-(.004*(1-(2*u-1)**2) if v>.9 else 0),z)
o=grid('pocket',pk,50,50,wool,B);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.0035;q.offset=-1
tube('hem',[pk(u,1.0) for u in [k/24 for k in range(25)]],.0032,wool,B);tube('hem2',[(pk(u,.90)[0],pk(u,.90)[1],pk(u,.90)[2]+.0002) for u in [k/24 for k in range(25)]],.0012,woolB,B)
st=mat('stitch','#ffd9a8',.8)
for s in(.045,.955):[tube('st',[(lambda p:(p[0],p[1],p[2]+.0010))(pk(s,v_+d)) for d in(0,.009,.018)],.00055,st,B,res=2) for v_ in [k*.034 for k in range(1,29)]]
[tube('st',[(lambda p:(p[0],p[1],p[2]+.0010))(pk(u_+d,.045)) for d in(0,.011,.022)],.00055,st,B,res=2) for u_ in [.05+k*.040 for k in range(23)]];[tube('st',[(lambda p:(p[0],p[1],p[2]+.0010))(pk(u_+d,.885)) for d in(0,.011,.022)],.00055,st,B,res=2) for u_ in [.05+k*.040 for k in range(23)]]
quad('in',.142,.05,mat('pin','#5a0512',.95),B,True).location=(0,PT-.020,.0035)
HB=hero(B);HB.location=(.004,PT+.014,.0085);HB.rotation_euler=(.10,-.05,.20)
def balm(p,loc,rot):e=empty('ba',loc,p);e.scale=(.8,.8,.8);e.rotation_euler=rot;lathe('b',[(0,0),(.0085,0),(.009,.001),(.009,.045),(.0085,.046)],mat('balm','#ffd23c',.25,coat=.6),(0,0,0),e,28);lathe('c',[(.0092,.046),(.0092,.066),(.008,.068),(0,.068)],mat('balm2','#ffffff',.25,coat=.6),(0,0,0),e,28)
balm(B,(-.050,PT-.036,.0045),(-pi/2,0,.12));TK=quad('tick',.060,.026,img('tick','ticket.png',.8),B,True);TK.location=(.047,PT+.006,.0105);TK.rotation_euler=(.05,0,1.35)
# toggles down the front edge
TX=.128
box('plk',(.050,.95,.006),(TX,0,.008),wool,B,.0025);horn=mat('horn','#d8a45c',.35,coat=.4,bump=.15,scale=60,kind='wood',c2='#a8702c');cord=mat('cord','#3a1c12',.7)
for y in(-.26,-.09,.10,.27):
    o=lathe('tg',spl([(0,-.032),(.004,-.031),(.0078,-.018),(.0085,0),(.0078,.018),(.004,.031),(0,.032)],4),horn,(TX,y,.022),B,24);o.rotation_euler=(pi/2,.10,.12)
    for s in(-1,1):tube('cd',[(TX+s*.006,y+.004,.027),(TX+s*.030,y+.007,.016),(TX+s*.060,y+.003,.013),(TX+s*.030,y-.007,.016),(TX+s*.006,y-.004,.027)],.0021,cord,B);box('lp',(.024,.030,.003),(TX+s*.066,y,.012),mat('leath','#5a2a16',.5,coat=.2),B,.001)
PH,SC=phone(['d0','d1','me0','me','chat0','chat1','chat2'],B)

# ---------------------------------------------------------------- C: what was in the hoover, sorted on a newspaper
CC=setcol('C');OC=V((40,0,0));C=empty('C',OC);carp=mat('carpet','#0d9a90',.98,sheen=.4,bump=.8,scale=420,c2='#0a7f78')
quad('fl',3,3,carp,C,True).location=(0,0,-.002);news=grid('news',lambda u,v:((u-.5)*.40,(v-.5)*.533,.0015+.0012*math.sin(v*22)*math.sin(u*9)+.004*max(0,abs(u-.5)*2-.93)*8),40,50,img('news','news.png',.9),C)
def fluff(p,x,y,s,seed,c='#8d8a86'):
    r=random.Random(seed);L=[]
    for k in range(46):
        a=[r.gauss(0,1) for _ in range(3)];n=math.sqrt(sum(q*q for q in a));b=V([q/n*s*r.uniform(.4,1) for q in a]);pts=[(b.x,b.y*.8,s*.55+b.z*.5)]
        for _ in range(4):b=b+V([r.gauss(0,1)*s*.45 for _ in range(3)]);b=b*min(1,s*1.1/max(1e-6,b.length));pts.append((b.x,b.y*.8,s*.55+b.z*.5))
        L.append(pts)
    e=empty('fl',(x,y,.002),p);strands('f',L,.00045,mat('fluff'+c,c,.95),e);ball('fc',(s*.72,s*.6,s*.42),(0,0,s*.5),mat('fluffc'+c,c,1,bump=1,scale=260),e,20)
def brick(p,x,y,rz,c,n=2):
    e=empty('br',(x,y,.002),p);e.rotation_euler=(0,0,rz);m=mat('brk'+c,c,.25,coat=.4);box('b',(.008*n,.016,.0096),(0,0,.0048),m,e,.0004)
    for i in range(n):[lathe('s',[(.0024,0),(.0024,.0016),(0,.0016)],m,((i-(n-1)/2)*.008,s*.004,.0096),e,14) for s in(-1,1)]
def coin(p,x,y,c='#c8772e',r_=.011):lathe('c',[(0,0),(r_,0),(r_,.0018),(r_*.9,.0018),(r_*.88,.0014),(0,.0014)],mat('coin'+c,c,.3,metal=1),(x,y,.002),p,30)
def button(p,x,y,c,r_=.010):
    lathe('b',[(0,.001),(r_*.72,.001),(r_*.8,.003),(r_,.003),(r_,.0),(0,0)],mat('btn'+c,c,.3,coat=.5),(x,y,.002),p,30);[lathe('h',[(0,.0013),(.0011,.0013)],blk,(x+a*.0028,y+b*.0028,.002),p,8) for a in(-1,1) for b in(-1,1)]
def clip(p,x,y,rz,c='#d0d4da'):o=tube('cl',[(-.012,.004,0),(.010,.004,0),(.014,0,0),(.010,-.004,0),(-.010,-.004,0),(-.013,-.0005,0),(-.010,.0022,0),(.006,.0022,0)],.0006,chrome,p);o.location=(x,y,.003);o.rotation_euler=(0,0,rz)
def grip(p,x,y,rz):o=tube('gr',[(-.022,.001,0),(.020,.001,0),(.023,.0,0),(.020,-.0012,0),(.010,-.002,.001),(.004,-.001,0),(-.004,-.0025,.001),(-.022,-.0015,0)],.0009,mat('grip','#2a1c14',.3,metal=.6),p);o.location=(x,y,.003);o.rotation_euler=(0,0,rz)
xs=(-.125,-.0625,0,.0625,.125)
for i,x in enumerate(xs):fluff(C,x,.072,(.018,.022,.016,.024,.019)[i],i,('#8d8a86','#a79f94','#7d7b80','#97908a','#85868c')[i])
for i,x in enumerate(xs):(coin(C,x,.028,('#c8772e','#d9b24a','#c8772e','#cfd3d8','#d9b24a')[i],(.010,.012,.011,.013,.011)[i]))
for i,x in enumerate(xs):(button(C,x,-.014,('#e8433f','#1b7fd0','#ffffff','#19a06a','#ffc021')[i],(.010,.008,.011,.009,.010)[i]) if i%2==0 else brick(C,x,-.014,(.1,-.5,.3,.9,-.2)[i],('#e8202c','#ffc400','#0a62d0','#12a04a','#e8202c')[i],(3,2,4,2,2)[i]))
clip(C,-.120,-.170,.4);clip(C,-.075,-.172,-.6);grip(C,-.015,-.170,.3);grip(C,.045,-.173,-.2);ball('pea',.004,(.100,-.169,.006),mat('pea','#6fbf3a',.5),C,16);ball('mar',.0075,(.130,-.170,.0095),mat('marb','#2a6ae0',.05,coat=1,c2='#ffffff',bump=.01,scale=60),C,24)
brick(C,.062,-.066,.2,'#e8202c',4);brick(C,.110,-.062,-.6,'#0a62d0',2);grip(C,.085,-.092,.3)
NH=quad('nh',.110,.075,img('nh','n_hoov.png',.8),C,True);NH.location=(-.075,-.078,.0046);NH.rotation_euler=(0,0,.10)
# magnifying glass that wanders over the rows
MG=empty('mg',(0,0,.030),C);tube('r',[(.036*math.cos(a),.036*math.sin(a),0) for a in [k*pi/12 for k in range(24)]],.0036,brass,MG,cyc=True);lathe('l',[(0,0),(.035,0)],glassm('lens2','#f2fbff',.9),(0,0,0),MG,40);tube('h',[(.036,-.012,0),(.050,-.018,0)],.004,brass,MG);tube('h',[(.050,-.018,0),(.125,-.050,0)],.0075,mat('mgh','#7a2230',.3,coat=.6),MG,rad=[.8,1.2])
hs=mat('hose','#2c3038',.45);HOS=empty('hos',(0,0,0),C);[lathe('hr',[(.0165,0),(.0195,.003),(.0165,.006)],hs,tuple(V((.215,-.10,.02)).lerp(V((.10,-.42,.02)),k/42)),HOS,20).__setattr__('rotation_euler',(pi/2,0,.35)) for k in range(43)]

# ---------------------------------------------------------------- D: the sofa, taken apart
CD=setcol('D');OD=V((60,0,0));D=empty('D',OD);vel=mat('velvet','#6a2fd6',.75,sheen=.25,bump=.06,scale=500);vel2=mat('velvet2','#5a22c0',.8,sheen=.2)
quad('fl',6,6,mat('floorD','#e9b87c',.45,coat=.2,bump=.05,scale=30),D,True);w_=quad('wa',6,4,mat('wallD','#ffd84a',.9,bump=.04,scale=200,emit=.55),D);w_.rotation_euler=(0,0,0);w_.location=(0,.62,0);box('sk',(6,.02,.10),(0,.61,.05),white,D,.003)
cush('bk',1.06,.20,.70,(0,.36,.56),(-.12,0,0),m=vel,p=D,puff=.012)
for s in(-1,1):cush('ar',.17,.78,.50,(s*.56,.0,.36),m=vel,p=D,puff=.012);[lathe('lg',[(.012,0),(.022,.10)],mat('leg','#7a4a22',.4,coat=.3),(s*.52,y,0),D,16) for y in(-.30,.30)]
box('fr',(1.0,.06,.20),(0,-.33,.22),vel2,D,.02);box('ba',(1.0,.66,.02),(0,0,.14),mat('hess','#b98a4e',.95,bump=.6,scale=300),D,0)
SPR=[]
for i in range(6):
    for j in range(3):x,y=-.40+i*.16,-.20+j*.17;o=tube('sp',[((.040-.012*math.sin(pi*k/40))*math.cos(k*.98),(.040-.012*math.sin(pi*k/40))*math.sin(k*.98),k/40) for k in range(41)],.0042,mat('steel','#c9ced6',.22,metal=1),D,res=3);o.location=(x,y,.15);o.scale=(1,1,.20);SPR.append(o)
stuff=[box('rem',(.05,.16,.02),(.12,-.05,.36),mat('remo','#1c1e24',.35),D,.006,(.3,.2,.6)),ball('tb',.033,(-.10,-.12,.375),mat('tball','#c8e02a',.95,bump=.5,scale=300),D,28)]
CUSH=[]
for k,(w1,h1,c) in enumerate(((.50,.16,vel),(.50,.16,vel),(.44,.15,mat('cu1','#ff5f94',.85,sheen=.6)),(.40,.14,mat('cu2','#12b3a6',.85,sheen=.6)),(.36,.13,mat('cu3','#ff8a2a',.85,sheen=.6)))):CUSH.append(cush('cu',w1,.46-.02*k,h1,(0,0,0),m=c,p=D,puff=.02));_s=lambda x,k_:math.copysign(abs(x)**k_,x);_d=.46-.02*k
for k,(w1,c) in enumerate(((.50,'#8f5cf0'),(.50,'#8f5cf0'),(.44,'#ffffff'),(.40,'#ffffff'),(.36,'#ffffff'))):
    _d=.46-.02*k;o=CUSH[k]
    for zz in(-.030,.034):tube('pip',[(1.004*_s(math.cos(a),.22)*w1/2*.985,1.004*_s(math.sin(a),.22)*_d/2*.985,zz) for a in [q_*2*pi/64 for q_ in range(64)]],.0050,mat('pip'+c,c,.6),o,cyc=True,res=2)
    tube('zip',[(-w1*.30,-_d/2-.004,.002),(w1*.30,-_d/2-.004,.002)],.0035,mat('zipm','#d8dbe2',.25,metal=1),o)
TOR_=empty('torch',(0,0,0),D);o=lathe('t',[(0,0),(.016,0),(.016,.10),(.026,.125),(.027,.145),(.024,.145)],mat('torch','#e8202c',.25,coat=.6),(0,0,0),TOR_,32);lathe('tl',[(0,.143),(.024,.143)],mat('tlit','#fff4c8',.2,emit=9),(0,0,0),TOR_,24)
ND=quad('nd',.24,.165,img('nd','n_sofa.png',.8),D);ND.location=(0,-.374,.135)
# ---------------------------------------------------------------- E: the dog's X-ray
CE=setcol('E');OE=V((80,0,0));E=empty('E',OE);tl=mat('tileE','#8fe0c4',.18,coat=.6)
rt=random.Random(6)
for i in range(-5,6):
    for j in range(-7,8):o=box('ti',(.0970,.012,.0970),(i*.10,.012,j*.10),tl,E,.004,(rt.uniform(-.012,.012),0,rt.uniform(-.012,.012)))
quad('gr',2,2,mat('grout','#e8f6f0',.9),E).location=(0,.017,-1)
box('lb',(.392,.034,.306),(0,-.012,0),mat('lbx','#f2f4f5',.3,coat=.5),E,.010);XM=screenm('xray.png',2.2);XR=quad('xr',.360,.2688,XM,E);XR.location=(0,-.0300,-.1344);box('cl',(.370,.012,.016),(0,-.031,.1400),chrome,E,.003)
COL=empty('co',(.115,-.036,-.158),E);tube('k',[(.0,.0,.012),(-.036,-.006,-.018),(-.042,-.010,-.062),(0,-.014,-.092),(.042,-.010,-.062),(.036,-.006,-.018),(0,0,.012)],.0062,mat('coll','#e8202c',.5,coat=.2),COL);TG=lathe('tg',[(0,0),(.0225,0),(.0225,.002),(0,.002)],brass,(0,-.016,-.117),COL,40);TG.rotation_euler=(pi/2,0,0);TQ=quad('tq',.030,.030,img('tagb','tag_b.png',.35),TG,True);TQ.location=(0,0,.0022);TQ.rotation_euler=(0,0,0);tube('hk',[(0,.02,.010),(0,-.006,.010),(0,-.008,.020)],.003,brass,COL)
NE=quad('ne',.112,.0766,img('ne','n_dog.png',.8),E);NE.location=(-.085,-.0355,-.232);NE.rotation_euler=(0,.07,0)
# ---------------------------------------------------------------- F: the doormat, three seasons
CF=setcol('F');OF=V((100,0,0));F_=empty('F',OF);quad('step',4,4,mat('stone','#8f97a8',.8,bump=.25,scale=60,c2='#7a8294'),F_,True).location=(0,0,-.016)
coir=img('coir','mat.png',.98);N,L=nodes(coir);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=420;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],n.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=1.0;b.inputs['Distance'].default_value=.006;L.new(n.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(coir,'Normal'))
box('mb',(.70,.45,.014),(0,0,-.0085),mat('rub','#1c1a1c',.8),F_,.003);quad('mt',.70,.45,coir,F_,True).location=(0,0,-.0008)
def key(p,x,y,z,rz,c='#e0b04a',k=1.0,kind=0):
    e=empty('ky',(x,y,z),p);e.rotation_euler=(0,0,rz);e.scale=(k,k,k);m=mat('key'+c,c,.24,metal=1);tube('r',[(.012*math.cos(a)*(1 if kind==0 else .9),.012*math.sin(a)*(1 if kind==0 else 1.15),.002) for a in [k_*pi/6 for k_ in range(12)]],.0026,m,e,cyc=True);box('s',(.040,.0050,.0028),(.032,0,.002),m,e,.0006);[box('q',(.0035,.004+.003*((k_*7)%3)/2,.0024),(.036+k_*.0052,-.005,.002),m,e,.0004) for k_ in range(3)];return e
KY=empty('keys',(0,0,0),F_);tube('ring',[(.017*math.cos(a),.017*math.sin(a),.004) for a in [k*pi/10 for k in range(20)]],.0013,chrome,KY,cyc=True)
for a,c,k in((-.35,'#e0b04a',1.15),(-1.05,'#d5d9df',1.0),(-1.85,'#e0b04a',.9)):key(KY,.027*math.cos(a),.027*math.sin(a),.002+.002*k,a,c,k,int(c[1]=='d'))
hrt=[(.016*math.sin(a)**3*1.35,(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16*.0205) for a in [k*2*pi/40 for k in range(40)]];hm=mat('heart','#ff2f6e',.3,coat=.6);HK=empty('hk',(-.040,.022,.002),KY);HK.rotation_euler=(0,0,1.0);HK.scale=(1.35,1.35,1.35)
mesh('ht',[(x,y,0) for x,y in hrt]+[(x*1.0,y*1.0,.005) for x,y in hrt]+[(x*.82,y*.82,.0075) for x,y in hrt],[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)]+[(40+i,40+(i+1)%40,80+(i+1)%40,80+i) for i in range(40)]+[tuple(range(80,120))],hm,HK);tube('hc',[(-.010,.008,.005),(-.020,.013,.005),(-.034,.018,.005)],.0012,chrome,KY)
HF=hero(F_)
SEA={k:empty(k,(0,0,0),F_) for k in('mar','jul','dec')}
def boots(p,c,c2,y=-.30,x=.060):
    for s in(-1,1):e=empty('bo',(s*x,y+.165,-.014),p);e.rotation_euler=(0,0,pi+s*.10);welly(e,c,.86,c2)
boots(SEA['mar'],'#ffc400','#7a4a1a');boots(SEA['dec'],'#0f7a4a','#f3e6c8')
rs=random.Random(5);col_t=('#ff4a6e','#ffb0d0','#ffd23c')
def petal(p,x,y,rz,c,s=.022):
    o=grid('pt',lambda u,v:((u-.5)*s*.75*math.sin(pi*(v*.86+.10))*1.4,(v-.5)*s*1.5,.002+.006*(2*u-1)**2+.004*v*v),8,10,mat('pt'+c,c,.5,sss=.2,sheen=.3),p);o.location=(x,y,0);o.rotation_euler=(0,0,rz)
for k in range(17):petal(SEA['mar'],rs.choice((-1,1))*rs.uniform(.055,.19),rs.uniform(-.13,.24),rs.uniform(0,6),col_t[k%3])
drop=mat('drop','#dff0ff',.02,coat=1);[ball('dr',(r_,r_,r_*.5),(rs.uniform(-.2,.2),rs.uniform(-.3,.3),-.0145 if 0 else .0),glassm('dropm','#e6f4ff',1.6,.02),SEA['mar'],14) for r_ in [rs.uniform(.002,.005) for _ in range(40)]]
def flip(p,x,y,rz,c,s):   # flip-flop seen from above
    e=empty('ff',(x,y,-.012),p);e.rotation_euler=(0,0,rz);pts=[]
    for k in range(48):a=k*2*pi/48;yy=.125*math.sin(a);w=.044+.007*math.sin(a)-.006*math.cos(2*a+.3);pts.append((w*math.cos(a)+s*.006*math.sin(a),yy))
    mesh('so',[(x_,y_,0) for x_,y_ in pts]+[(x_,y_,.016) for x_,y_ in pts],[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)]+[tuple(range(48,96))],mat('ff'+c,c,.6,bump=.2,scale=300),e,False,0,.003);tube('st',[(-.046,-.015,.014),(-.030,.030,.034),(s*.004,.062,.030),(s*.004,.066,.016)],.0055,mat('ffs','#ffffff',.3,coat=.5),e);tube('st',[(.046,-.015,.014),(.030,.030,.034),(s*.004,.062,.030)],.0055,mat('ffs','#ffffff',.3,coat=.5),e)
flip(SEA['jul'],-.062,-.265,.10,'#1f8fe8',1);flip(SEA['jul'],.062,-.250,-.06,'#1f8fe8',-1)
sand=mat('sand','#f2cf8a',.95)
for k in range(260):a=rs.uniform(0,6.3);r_=abs(rs.gauss(0,.05));ball('sd',rs.uniform(.0008,.0016),(-.02+r_*1.7*math.cos(a),-.115+r_*math.sin(a),.0008),sand,SEA['jul'],6)
def shell(p,x,y,rz,s,c):o=grid('sh',lambda u,v:(s*v*math.sin((u-.5)*2.3)*(1+.05*math.cos(u*60)),s*v*math.cos((u-.5)*2.3),.35*s*math.sin(pi*min(1,v*.9+.1))+.0010*math.cos(u*60)*v),60,14,mat('shl'+c,c,.4,coat=.3),p);o.location=(x,y,0);o.rotation_euler=(0,0,rz)
shell(SEA['jul'],.120,.045,.5,.030,'#ffb59a');shell(SEA['jul'],-.135,-.02,-.8,.024,'#fff0dc');shell(SEA['jul'],.105,-.075,2.2,.018,'#ff8fa0')
for i in range(560):
    x,y=rs.uniform(-.22,.22),rs.uniform(-.36,.36)
    if abs(x)<.045 and -.10<y<.06:continue
    r_=rs.uniform(.0012,.0042)*(2.2 if abs(y)>.225 else 1);ball('sn',(r_*rs.uniform(.8,1.5),r_*rs.uniform(.7,1.2),r_*.45),(x,y,-.013 if abs(y)>.225 else .0),mat('snow','#ffffff',.6,sss=.3),SEA['dec'],10)
ng=[]
for k in range(300):q=k/300;x=-.20+.17*q;y=.03+.035*q+.02*math.sin(q*3);a=rs.uniform(0,6.3);l_=.020*(1-.4*q);ng.append([(x,y,.005),(x+l_*.75,y+l_*math.cos(a)*.8,.005+l_*max(-.1,math.sin(a))*.6)])
strands('fir',ng,.0007,mat('needle','#14663c',.6),SEA['dec']);tube('tw',[(-.205,.028,.004),(-.12,.05,.005),(-.03,.078,.006)],.002,mat('twig','#6a4226',.8),SEA['dec']);[ball('be',.0055,(-.15+.02*k,.045+.012*(k%2),.009),mat('berry','#e01228',.2,coat=.8),SEA['dec'],16) for k in range(4)]
PF,SF=phone(['chat0','chat1','chat2'],F_)
# ---------------------------------------------------------------- G: the passenger seat, belt on
CG=setcol('G');OG=V((120,0,0));G=empty('G',OG)
def tweed(n,c,c2):m=mat(n,c,.95,sheen=.3,bump=.35,scale=700,c2=c2);return m
sf=tweed('seat','#2f86c8','#256fa8');sf2=tweed('seat2','#24689e','#1c5686')
cush('sb',.46,.50,.17,(0,.02,-.085),m=sf,p=G,puff=.03);cush('sk',.50,.17,.66,(0,.30,.30),(-.20,0,0),m=sf,p=G,puff=.03);[cush('bol',.10,.44,.19,(s*.225,.0,-.06),m=sf2,p=G,puff=.02) for s in(-1,1)];[cush('bol2',.10,.19,.60,(s*.225,.27,.30),(-.20,0,0),m=sf2,p=G,puff=.02) for s in(-1,1)]
quad('door',4,3,mat('cardk','#20283a',.8),G).location=(0,.75,-1);belt=mat('belt','#17181d',.55,bump=.5,scale=900);cush('hr',.26,.11,.17,(0,.47,.80),(-.20,0,0),m=sf,p=G,puff=.02);[tube('hp',[(s*.06,.42,.60),(s*.06,.44,.74)],.006,chrome,G) for s in(-1,1)]
import cv2 as _c
_w=np.zeros((400,3000,3),'f4');_w[:]=(np.linspace(0,1,400)[:,None,None]*np.array([-.25,-.05,.0])+np.array([.60,.82,1.0]));_rr=np.random.default_rng(4)
for _ in range(60):x_=int(_rr.integers(0,3000));h_=int(_rr.integers(60,240));w_2=int(_rr.integers(60,190));_c.ellipse(_w,(x_,400),(w_2,h_),0,0,360,tuple(float(q) for q in np.array([.16,.50,.22])*_rr.uniform(.6,1.3)),-1)
_w=_c.GaussianBlur(_w,(0,0),sigmaX=22,sigmaY=3);Image_=__import__('PIL.Image',fromlist=['Image']);Image_.fromarray((_w.clip(0,1)*255).astype('u1')).save('road.png')
WNM=screenm('road.png',1.5);WN=[]
for x_ in(-.43,.43):q=quad('win',.42,.52,WNM,G);q.location=(x_,.66,.40);WN.append(q);box('wf',(.46,.05,.05),(x_,.66,.385),mat('cardk2','#2c3650',.5,coat=.2),G,.02);box('wf2',(.05,.05,.60),(x_-.225*(1 if x_>0 else -1),.66,.66),mat('cardk2','#2c3650',.5,coat=.2),G,.02)
def road(t):
    for w__,x0 in zip(WN,(.0,.45)):
        l=w__.data.uv_layers[0]
        for i_,(a_,b_) in enumerate(((0,0),(.16,0),(.16,1),(0,1))):l.data[i_].uv=((x0+a_-t*.42)%1000,b_)
def strap(pts,w,parent,m=belt):
    q=spl3(pts,8);me=[];n=len(q)
    for i,p in enumerate(q):
        a=V(q[max(0,i-1)]);b=V(q[min(n-1,i+1)]);t=(b-a).normalized();s=t.cross(V((0,-.75,.66))).normalized();me+=[tuple(V(p)+s*w*k) for k in(-.5,.5)]
    o=mesh('strap',me,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)],m,parent);k=o.modifiers.new('s','SOLIDIFY');k.thickness=.0018;return o
def spl3(p,k=6):
    out=[];n=len(p)
    for i in range(n-1):
        a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(n-1,i+2)]
        for j in range(k):f=j/k;out.append(tuple(.5*((2*b[w])+(c[w]-a[w])*f+(2*a[w]-5*b[w]+4*c[w]-d[w])*f*f+(3*b[w]-a[w]-3*c[w]+d[w])*f**3) for w in range(3)))
    out.append(p[-1]);return out
HG=hero(G);HG.location=(0,.112,.072);HG.rotation_euler=(pi/2-.24,0,.06);HG.scale=(2.4,2.4,2.4)
strap([(-.26,-.02,.03),(-.13,.050,.026),(0,.078,.018),(.13,.050,.026),(.215,-.02,.02)],.026,G);strap([(-.30,.55,.74),(-.225,.36,.70),(-.190,.205,.60),(-.150,.165,.42),(-.085,.105,.170),(.010,.085,.066),(.10,.052,.034),(.215,-.02,.02)],.026,G)
bk=empty('buck',(.212,-.035,.020),G);bk.rotation_euler=(.4,0,.35);box('b',(.040,.062,.020),(0,0,0),mat('bkl','#0f1014',.3,coat=.5),bk,.005);box('r',(.030,.016,.004),(0,-.018,.011),mat('bkr','#e8101e',.3,coat=.5),bk,.0015)
