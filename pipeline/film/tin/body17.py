# ================================================================== THE GARDEN CUT OPEN (metres; lawn z=0, cut face y=0, camera looks to +y)
#HELP
#FURMAT
#KNIT
#KUV
LC=bpy.data.collections.new('light');S.collection.children.link(LC);col=LC
SUN=bpy.data.lights.new('sun','SUN');SUN.angle=.02;SO=link(bpy.data.objects.new('sun',SUN))
def sun_(e,c='#ffffff',az=230,el=40,soft=.02):
    d=V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))));SUN.energy=e;SUN.angle=soft;SUN.color=lin(c)[:3];SO.rotation_euler=d.to_track_quat('Z','Y').to_euler();SO.hide_render=e<=0
FL=area('fill',(0,0,1),(0,0,0),1,1.5,'#ffffff');F2=area('fill2',(0,0,1),(0,0,0),1,.5,'#ffffff');F3=area('fill3',(0,0,1),(0,0,0),1,.5,'#ffffff')
def fill(L,loc=(0,0,1),tgt=(0,0,0),e=0,size=1,c='#ffffff'):L.data.energy=e;L.data.size=size;L.data.color=lin(c)[:3];L.location=loc;L.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();L.hide_render=e<=0
def pt(n,r=.08):o=bpy.data.objects.new(n,bpy.data.lights.new(n,'POINT'));o.data.shadow_soft_size=r;col.objects.link(o);o.visible_camera=False;return o
P1,P2=pt('p1',.03),pt('p2')
def point(o,loc=(0,0,0),e=0,c='#ffffff'):o.location=loc;o.data.energy=e;o.data.color=lin(c)[:3];o.hide_render=e<=0
def off():
    for p in(P1,P2):point(p)
    fill(FL);fill(F2);fill(F3);sun_(0)
def dynmesh(o,co_):o.data.vertices.foreach_set('co',np.asarray(co_,'f4').reshape(-1));o.data.update()
def gridmesh(name,co_,m,parent,uv=None):   # (h,w,3) array -> smooth mesh that can be moved later
    h,w_=co_.shape[:2];i=(np.arange(h-1)[:,None]*w_+np.arange(w_-1)[None]).reshape(-1);F_=np.stack([i,i+1,i+w_+1,i+w_],1).astype('i4');me=bpy.data.meshes.new(name);me.vertices.add(h*w_);me.vertices.foreach_set('co',co_.astype('f4').reshape(-1));me.loops.add(F_.size);me.loops.foreach_set('vertex_index',F_.reshape(-1));me.polygons.add(len(F_));me.polygons.foreach_set('loop_start',np.arange(0,F_.size,4,dtype='i4'));me.polygons.foreach_set('loop_total',np.full(len(F_),4,'i4'))
    if uv is not None:l=me.uv_layers.new();l.data.foreach_set('uv',uv.reshape(-1,2)[F_.reshape(-1)].astype('f4').reshape(-1))
    me.update(calc_edges=True);me.polygons.foreach_set('use_smooth',np.ones(len(F_),bool));return link(bpy.data.objects.new(name,me),parent,m)
def nfield(X,Z,s,sd):   # smooth noise on a grid, fast
    h,w_=X.shape;r=np.random.default_rng(sd);k=max(4,int((X.max()-X.min())*s)),max(4,int((abs(Z.max()-Z.min()))*s));return cv2.resize(r.normal(size=(k[1],k[0])).astype('f4'),(w_,h),interpolation=cv2.INTER_CUBIC)
# ---------------------------------------------------------------- A: soil face, with shafts and rooms that open
CA=setcol('A');A=empty('A',(0,0,0))
SOIL=imgmat('soil',I('soil.png'),0,.95);N,L=nodes(SOIL);_t=N.new('ShaderNodeTexImage');_t.image=bpy.data.images.load(I('soil_h.png'));_t.image.colorspace_settings.name='Non-Color';_tc=N.new('ShaderNodeTexCoord');_n=N.new('ShaderNodeTexNoise');_n.inputs['Scale'].default_value=34;_n.inputs['Detail'].default_value=5;L.new(_tc.outputs['Object'],_n.inputs['Vector'])
_b=N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.75;_b.inputs['Distance'].default_value=.035;L.new(_t.outputs[0],_b.inputs['Height']);_b2=N.new('ShaderNodeBump');_b2.inputs['Strength'].default_value=.6;_b2.inputs['Distance'].default_value=.02;L.new(_n.outputs[0],_b2.inputs['Height']);L.new(_b.outputs[0],_b2.inputs['Normal']);L.new(_b2.outputs[0],B_(SOIL,'Normal'))
clodm=mat('clod','#4a2c1a',.98,bump=.9,scale=30,c2='#6f4526')
X0,X1,Z1=-2.4,2.4,-4.6;NXs,NZs=369,355;xs=np.linspace(X0,X1,NXs);zs=np.linspace(0,Z1,NZs);SX,SZ=np.meshgrid(xs,zs);SY0=.030*nfield(SX,SZ,3,1)+.014*nfield(SX,SZ,11,2)+.006*nfield(SX,SZ,30,3);EDG=.030*nfield(SX,SZ,5,4)+.012*nfield(SX,SZ,18,5);INN=.05*nfield(SX,SZ,6,6)+.02*nfield(SX,SZ,16,7)
FACE=gridmesh('face',np.stack([SX,SY0,SZ],-1),SOIL,A,np.stack([(SX-X0)/(X1-X0),1+SZ/abs(Z1)],-1))
def cap2(ax,az,bx,bz,r):   # distance to a fat line
    px,pz=SX-ax,SZ-az;dx,dz=bx-ax,bz-az;h_=np.clip((px*dx+pz*dz)/(dx*dx+dz*dz+1e-9),0,1);return np.hypot(px-dx*h_,pz-dz*h_)-r
def rbx(cx,cz,w,h,r):qx,qz=abs(SX-cx)-w/2+r,abs(SZ-cz)-h/2+r;return np.hypot(np.maximum(qx,0),np.maximum(qz,0))+np.minimum(np.maximum(qx,qz),0)-r
MOLE=(-.52,-1.58)   # the mole's room
def room():a=rbx(MOLE[0],MOLE[1],.98,.62,.27);return np.minimum(a,np.minimum(cap2(MOLE[0]-.35,MOLE[1]-.12,-1.62,-1.35,.095),cap2(-1.62,-1.35,-1.78,.1,.085)))
def shaft(x,d,w=.33,k=1):return rbx(x,-d*k/2+.30,2*w*(.55+.45*k),d*k+.60,.16) if k>.01 else SX*0+9
def carve(S_,deep=.62):   # list of distance fields -> moves the face; returns the front edge of the lawn
    Y_=SY0.copy()
    for s,D in S_:k=np.clip(-(s+EDG)/.055,0,1);k=k*k*(3-2*k);Y_=np.maximum(Y_*1,(D+INN)*k+Y_*(1-k))
    dynmesh(FACE,np.stack([SX,Y_,SZ],-1));return Y_
box('deep',(8,.5,4.0),(0,.30,-6.56),SOIL,A,0)
# lawn: the front edge follows the holes
NY=60;_v=np.linspace(0,1,NY)[:,None]**1.6
def lawnco(edge):y=edge[None]+(9.0-edge[None])*_v;x=np.broadcast_to(xs[None]*(1+_v*2.2),y.shape);return np.stack([x,y,.012*np.sin(x*3.1+y*1.7)*_v+.006*np.sin(x*9)*np.cos(y*7)*(_v>0)],-1)
GRD={k:mat('grd_'+k,c1,.95,bump=.4,scale=30,c2=c2) for k,c1,c2 in(('grn','#3f6d25','#558a30'),('fro','#7d9a72','#c9d8cf'),('oct','#5a7a2a','#7d8f35'))}
LAWN=gridmesh('lawn',lawnco(xs*0),GRD['grn'],A)
_r=np.random.default_rng(5);_n=46000;gx=_r.uniform(-2.4,2.4,_n)*(1+_r.random(_n)*.0);gy=np.abs(_r.normal(size=_n))**1.25*1.15;gx=gx*(1+gy*.30);ok=gy<6.5;gx,gy=gx[ok],gy[ok];_n=len(gx);gL=_r.uniform(.045,.105,_n)*(1+gy*.10);gd=_r.normal(size=(_n,2))*.42
def bladeco(ed):
    y=gy+np.interp(gx,xs,ed)*(gy<.75)*0+.004;hid=(y<np.interp(gx,xs,ed)+.01)
    for px,py,pr in PITS:hid|=np.hypot(gx-px,gy-py)<pr*1.05
    z=np.where(hid,-50,0);return np.stack([np.stack([gx,y,z-.01],1),np.stack([gx+gd[:,0]*gL*.4,y+gd[:,1]*gL*.4,z+gL*.6],1),np.stack([gx+gd[:,0]*gL*1.1,y+gd[:,1]*gL*1.1,z+gL],1)],1)
PITS=[]
GRS={k:strandsob(bladeco(xs*0),[.0046,.0036,.0010],furmat('grs_'+k,a,b,.6),A) for k,a,b in(('grn','#2f7a1c','#97d944'),('fro','#5f8f4a','#f4fbff'),('oct','#5f8424','#c9c24a'))}
_h=np.random.default_rng(8);hn=2600;hx_=_h.uniform(-2.3,2.3,hn);hl=_h.uniform(.05,.20,hn)*_h.random(hn)**.5;hd_=_h.normal(size=hn)*.25   # little grass roots that hang out of the cut
def rootco(Y_):
    ed=np.interp(hx_,xs,Y_[3]);z=np.where(ed>.10,-50,0);y=ed-.012;return np.stack([np.stack([hx_,y+.01,z-.01],1),np.stack([hx_+hd_*hl*.5,y-.006,z-.01-hl*.6],1),np.stack([hx_+hd_*hl,y,z-.01-hl],1)],1)
GRR=strandsob(rootco(SY0),[.0022,.0018,.0008],mat('groot','#c9a67c',.9),A)
# stones, some big; the ones inside a hole vanish
_q=random.Random(3);STN=[];stm=[mat('sto%d'%i,c,.85,bump=.5,scale=20,c2=c2) for i,(c,c2) in enumerate((('#8d8478','#b0a698'),('#6f6a66','#8f8a84'),('#a98a66','#c9ab86')))]
for i in range(74):
    x,z=_q.uniform(-2.2,2.2),-_q.uniform(.35,4.3);r=_q.uniform(.018,.05)*(1 if _q.random()<.8 else 2.0);o=ball('st',(r*_q.uniform(1,1.6),r*.8,r),(x,-.0,z),stm[i%3],A,16,None);o.rotation_euler=(0,_q.uniform(0,3),0);STN.append((o,x,z,r))
def stones(Y_):
    for o,x,z,r in STN:
        d=Y_[int(round((0-z)/abs(Z1)*(NZs-1))),int(round((x-X0)/(X1-X0)*(NXs-1)))];o.hide_render=bool(d>.12 or (abs(x-TX)<.32 and abs(z-TZ)<.25))
TX,TZ=.70,-1.62     # the tin
# apple tree with roots that hold the tin
bark=mat('bark','#6b4a35',.95,bump=.9,scale=26,c2='#8a6348');TRE=empty('tre',(0,0,0),A);AX=1.06
tube('trk',[(AX,.42,-.25),(AX,.42,.25),(AX+.03,.45,1.0),(AX-.02,.48,1.7)],.150,bark,TRE,rad=[1.55,1.15,.9,.8])
for p_ in([(AX,.45,1.5),(AX-.35,.45,2.0),(AX-.75,.4,2.5)],[(AX,.45,1.6),(AX+.35,.5,2.1),(AX+.6,.5,2.8)],[(AX,.45,1.6),(AX-.05,.6,2.3),(AX-.1,.6,3.1)],[(AX-.35,.45,2.0),(AX-.9,.4,2.2)]):tube('br',p_,.080,bark,TRE,rad=[1,.75,.35][:len(p_)])
rootm=mat('rootm','#94694a',.92,bump=.9,scale=30,c2='#6d4a33')
def rt_(p,r,rad=None):
    q=random.Random(len(p)*7+int(r*1000));P=[(x+q.uniform(-.02,.02)*(i>0),y,z) for i,(x,y,z) in enumerate(p)];tube('ro',P,r,rootm,TRE,rad=rad or [1.9,1.25,.95,.72,.55,.40,.2][:len(p)],res=12)
rt_([(AX-.02,.40,.22),(AX-.05,.12,.02),(AX-.16,-.045,-.30),(AX-.33,-.055,-.72),(TX-.12,-.055,-1.10),(TX-.35,-.05,-1.50),(TX-.36,-.03,-2.05)],.062)
rt_([(AX+.02,.40,.22),(AX+.06,.10,.02),(AX+.10,-.05,-.40),(AX+.04,-.06,-.95),(TX+.36,-.06,-1.42),(TX+.31,-.05,-1.90),(TX+.05,-.02,-2.35)],.058)
rt_([(AX+.05,.40,.20),(AX+.24,.08,.0),(AX+.42,-.04,-.34),(AX+.68,-.05,-.72),(AX+1.0,-.02,-1.4)],.050)
rt_([(AX-.06,.40,.20),(AX-.26,.10,.02),(AX-.46,-.045,-.14),(AX-.60,-.045,-.30),(AX-.70,-.0,-.52)],.036)
rt_([(TX-.10,-.05,-1.06),(TX+.02,-.07,-1.22),(TX+.10,-.05,-1.36)],.020,[1.2,.8,.3]);rt_([(AX+.05,-.055,-.86),(AX+.24,-.05,-1.20),(AX+.30,-.02,-1.85)],.026,[1.2,.8,.25]);rt_([(AX-.24,-.05,-.52),(AX-.06,-.06,-.80),(AX-.10,-.03,-1.10)],.018,[1.2,.8,.25])
_s=[]
for i in range(70):q=random.Random(i+9);x,z=TX+q.uniform(-.45,.5),-q.uniform(.3,2.1);l=q.uniform(.06,.2);w=q.uniform(-1,1);_s.append([(x,-.04,z),(x+w*l*.5,-.05,z-l*.5),(x+w*l*.8+.02,-.035,z-l)])
strands('rfi',_s,.0045,rootm,TRE)
TL={}
for k,cols,n_ in(('grn',['#4f9f3c','#6cb944','#3c8634','#8acb52'],5200),('oct',['#f0a21d','#e2631c','#ffc83e','#b9b43a'],3300)):e=empty('tl'+k,(0,0,0),TRE);TL[k]=e;leaves('tl_'+k,[((AX-.70,.45,2.55),(.55,.5,.45)),((AX+.5,.5,2.8),(.65,.55,.55)),((AX-.1,.6,3.2),(.75,.6,.5)),((AX-.95,.4,2.25),(.35,.3,.3))],n_,.055,cols,e,7)
apm=mat('apm','#e01a1a',.25,coat=.8,c2='#f0a030',scale=3);APP=empty('app',(0,0,0),TRE)
for i in range(11):q=random.Random(i);ball('ap',.050,(AX-1.05+q.random()*1.7,.16+.3*q.random(),2.0+q.random()*.8),apm,APP,20)
TW=empty('tw',(0,0,0),TRE);_s=[]
for i in range(260):
    q=random.Random(i);x,y,z=AX-.1+q.gauss(0,.55),.5+q.gauss(0,.15),2.4+q.random()*.9;a=q.uniform(-1.3,1.3);l=q.uniform(.15,.4);_s.append([(x,y,z),(x+l*.5*math.sin(a),y,z+l*.55*math.cos(a)),(x+l*math.sin(a*1.3),y+.02,z+l*math.cos(a*1.3))])
strands('tws',_s,.008,bark,TW)
# the chair, the blanket and the flask that stand right on top of it
CHR=empty('chr',(TX-.10,.42,0),A);CHR.rotation_euler=(0,0,.35);alu=mat('alu','#d9dde0',.25,metal=1);cloth_=mat('chc','#1553c8',.85,sheen=.4,bump=.3,scale=300)
for s_ in(-1,1):tube('cf',[(s_*.24,-.22,.0),(s_*.24,.16,.42),(s_*.24,.20,.44)],.011,alu,CHR);tube('cf',[(s_*.24,.24,.0),(s_*.24,-.18,.40),(s_*.24,-.21,.42)],.011,alu,CHR);tube('cf',[(s_*.24,.16,.40),(s_*.24,.26,.84)],.011,alu,CHR)
grid('cs',lambda u,v:(-.24+.48*u,-.20+.38*v,.415-.035*math.sin(pi*v)*math.sin(pi*u)),16,12,cloth_,CHR);grid('cb',lambda u,v:(-.24+.48*u,.19+.07*v+.02*math.sin(pi*v),.50+.33*v),16,12,cloth_,CHR)
FLK=empty('flk',(0,0,.40),CHR);FLK.scale=(1.3,)*3;lathe('fk',[(0,0),(.040,0),(.042,.01),(.042,.20),(.030,.225),(.030,.235)],mat('flkm','#e8372c',.35,coat=.6),(0,-.02,0),FLK,36);lathe('fc',[(.034,.235),(.034,.29),(.030,.30),(0,.30)],chrome,(0,-.02,0),FLK,36)
# background: brick wall, coral house, firs, hedge
bwm=mat('bwm','#b5583c',.9,bump=.6,scale=16,c2='#94432c');box('bw',(14,.18,1.25),(0,6.4,.62),bwm,A,.02);box('bwc',(14,.26,.09),(0,6.4,1.29),mat('stn','#d8cdb8',.85,bump=.3),A,.02)
hsm=mat('hsm','#ffd35a',.9,bump=.12,scale=30);HSE=empty('hse',(-1.9,8.2,0),A);box('hw',(4.0,2.6,3.1),(0,0,1.55),hsm,HSE,0);rfm=mat('rfm','#8f3b32',.85,bump=.7,scale=9);mesh('hg',[(-2.0,-1.31,3.1),(2.0,-1.31,3.1),(0,-1.31,4.7)],[(0,1,2)],hsm,HSE,False)
for s_ in(-1,1):o=box('hr',(2.85,3.0,.12),(s_*1.08,-.05,3.86),rfm,HSE,.01);o.rotation_euler=(0,s_*.675,0)
for x,z in((-1.0,2.2),(1.0,2.2),(-1.0,.9)):
    box('wf',(.92,.1,1.0),(x,-1.32,z),white,HSE,.02)
    for sx in(-1,1):box('wg',(.36,.06,.84),(x+sx*.20,-1.38,z),mat('wgd','#86b6d6',.1,coat=1),HSE,0)
box('hd',(.86,.1,1.75),(1.0,-1.32,.87),white,HSE,.02);box('hd2',(.70,.06,1.62),(1.0,-1.38,.81),mat('hdd','#0f8a8a',.35,coat=.6),HSE,.01)
hdg=leaves('hdg',[((x_,6.0,.75),(.55,.35,.62)) for x_ in np.linspace(1.0,6.2,9)],9000,.055,['#2f6f2c','#478a35','#2a5c28','#5da042'],A,5)
SKY={}
for k in('jan','mar','oct','dawn'):m=imgmat('sk_'+k,I(f'sky_{k}.png'),1.0,1);m.cycles.emission_sampling='NONE';q=quad('sky',66,44,m,A);q.location=(0,34,-9);q.visible_shadow=False;SKY[k]=q
# spoil heaps and pits behind the cut
def heap(x,y,r,h,sd,p=None):
    q=random.Random(sd);f=lambda u,v:(x+r*v*math.cos(2*pi*u)*(1+.12*nn(math.cos(2*pi*u),math.sin(2*pi*u),2,sd)),y+r*v*math.sin(2*pi*u)*(1+.12*nn(math.cos(2*pi*u),math.sin(2*pi*u),2,sd+3)),h*(1-v)**1.15*(1+.0*v)+.022*nn(x+r*v*math.cos(2*pi*u),y+r*v*math.sin(2*pi*u),19,sd)*(v<.98)-.01+.05*h*math.cos(6*pi*u)*v*(1-v));e=empty('hp',(0,0,0),p or A);grid('h',f,40,14,clodm,e)
    for i in range(16):a=q.uniform(0,6.3);s=q.random();ball('c',q.uniform(.012,.032),(x+r*s*1.1*math.cos(a),y+r*s*1.1*math.sin(a),h*max(0,1-s)**1.15+.006),clodm,e,10)
    return e
HP=[(x,y,r,h) for x,y,r,h in((-1.10,.62,.25,.20),(.02,1.05,.27,.22),(-.72,1.75,.26,.21),(.62,1.95,.24,.19),(1.75,1.3,.27,.22),(-1.95,2.4,.29,.24),(.05,2.9,.27,.21),(1.35,3.2,.28,.22),(-1.1,3.6,.27,.21),(2.6,2.6,.3,.24),(-3.0,3.8,.3,.24),(.7,4.4,.3,.22),(-.4,5.0,.3,.2),(2.3,4.6,.3,.22),(-2.3,5.2,.3,.22),(-.30,2.15,.27,.23),(.42,2.55,.25,.20),(-.85,2.75,.26,.21),(.95,2.65,.25,.20),(-.35,3.45,.28,.22),(.45,3.65,.27,.21),(-1.5,2.0,.27,.22),(1.35,2.0,.26,.21),(-1.35,4.4,.3,.22),(1.4,4.2,.3,.22))]
HEAPS=[heap(*q,i) for i,q in enumerate(HP)];darkp=mat('pit','#150c07',1)
SPO=[heap(x,.62,r,h,30+i) for i,(x,r,h) in enumerate(((-.78,.30,.26),(.42,.28,.24),(-1.30,.27,.22),(.30,.20,.15)))]   # heaps next to the shafts
LMH=heap(0,0,.17,.15,77);LMH.name='lmh'
# ---- water pipe, fork, Gerald
PIP=empty('pip',(0,.30,-1.02),A);pm=mat('pipm','#c8743c',.28,metal=1);tube('pi',[(-2.4,0,0),(-.42,0,0)],.034,pm,PIP);tube('pi',[(-.30,0,.02),(-.05,.02,-.02)],.034,pm,PIP);ball('pj',.05,(-.44,0,0),mat('brsj','#d9a441',.3,metal=1),PIP,20)
FRK=empty('frk',(-.62,-.06,-.46),A);stl=mat('stl','#d5d8da',.18,metal=1,bump=.1,scale=60)
def flat3(n,loop,t,m,p):k=len(loop);return mesh(n,[(x,-t/2,z) for x,z in loop]+[(x,t/2,z) for x,z in loop],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)],m,p,False,0,.0012)
flat3('fk',[(-.008,-.10),(.008,-.10),(.006,.0),(.016,.02),(.016,.085),(.0105,.085),(.0105,.035),(.0055,.035),(.0055,.085),(.0,.085),(-.0,.035),(-.0055,.035),(-.0055,.085),(-.0105,.085),(-.0105,.035),(-.016,.035),(-.016,.02),(-.006,.0)],.004,stl,FRK);FRK.scale=(1.5,)*3
GX=-1.16;GER=empty('ger',(GX,0,0),A);SBX=empty('sbx',(0,.02,-.62),GER);SBX.rotation_euler=(0,.05,0);sbm=imgmat('sbm',I('shoebox.png'),0,.8);box('sb',(.38,.20,.150),(0,.02,0),mat('sbo','#e07f4e',.85),SBX,.004);q=quad('sbq',.37,.146,sbm,SBX);q.location=(0,-.083,-.073);box('sbl',(.40,.22,.045),(0,.02,.085),mat('sbl','#c9582c',.8),SBX,.004)
tube('rb',[(-.08,-.095,-.075),(-.08,-.095,.115)],.007,mat('rbn','#fff3df',.6),SBX);tube('rb',[(-.08,-.095,.112),(-.08,.12,.112)],.007,mat('rbn','#fff3df',.6),SBX)
stnm=imgmat('stnm',I('stone.png'),0,.85);HST=empty('hst',(-.17,.20,0),GER);HST.rotation_euler=(-.05,.04,0)
def archp(w,h,n=20):r=w/2;return [(-r,0),(r,0)]+[(r*math.cos(a),h-r+r*math.sin(a)) for a in np.linspace(0,pi,n)]
flat3('hs',archp(.36,.46),.07,mat('hsb','#9b9a92',.9,bump=.4,scale=40),HST);_o=mesh('hsf',[(x,-.0365,z) for x,z in archp(.35,.452)],[tuple(range(22))],stnm,HST,False);_u=_o.data.uv_layers.new()
for l_ in _o.data.loops:x_,_,z_=_o.data.vertices[l_.vertex_index].co;_u.data[l_.index].uv=((x_+.18)/.36,z_/.463)
#DAISY
# ---------------------------------------------------------------- the biscuit tin
def Tin(name,parent,top,side,rust=0,co_=.5):
    e=empty(name,(0,0,0),parent);sm_=img('sd'+name,side,.35);B_(sm_,'Coat Weight').default_value=.4;ins=mat('tinin','#d9c98f',.25,metal=1);w,d,h=.34,.24,.105
    def ring(w,d,r,n=8):
        P=[]
        for cx,cy,a0 in((w/2-r,-d/2+r,-pi/2),(w/2-r,d/2-r,0),(-w/2+r,d/2-r,pi/2),(-w/2+r,-d/2+r,pi)):
            for k in range(n+1):a=a0+k/n*pi/2;P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
        return P
    def wall(n,w,d,r,z0,z1,m,p):
        R_=ring(w,d,r);R_=R_+[R_[0]];s=[0]
        for a,b in zip(R_,R_[1:]):s.append(s[-1]+math.dist(a,b))
        o=mesh(n,[(x,y,z0) for x,y in R_]+[(x,y,z1) for x,y in R_],[(i,i+1,i+1+len(R_),i+len(R_)) for i in range(len(R_)-1)],m,p);u=o.data.uv_layers.new()
        for l in o.data.loops:i=l.vertex_index;u.data[l.index].uv=(s[i%len(R_)]/.34*1.0,(0 if i<len(R_) else (z1-z0)/.10))
        return o
    def plate(n,w,d,r,z,m,p):
        R_=ring(w,d,r);o=mesh(n,[(x,y,z) for x,y in R_],[tuple(range(len(R_)))],m,p,False);u=o.data.uv_layers.new()
        for l in o.data.loops:x,y,_=o.data.vertices[l.vertex_index].co;u.data[l.index].uv=(x/w+.5,y/d+.5)
        return o
    wall('tw',w,d,.030,0,h,sm_,e);wall('ti',w-.004,d-.004,.028,.002,h,ins,e);plate('tb',w-.004,d-.004,.028,.004,ins,e);gold=mat('gld','#d9a83a',.25,metal=1);tube('tr',[(*q,h) for q in ring(w,d,.030,4)],.0030,gold,e,cyc=True)
    li=empty(name+'l',(0,0,h),e);tp=img('tp'+name,top,.32);B_(tp,'Coat Weight').default_value=co_;B_(tp,'Roughness').default_value=.32 if co_ else .85;B_(tp,'Specular IOR Level').default_value=.5 if co_ else .1;wall('lw',w+.012,d+.012,.034,-.026,.006,sm_,li);plate('lt',w+.012,d+.012,.034,.006,tp,li);tube('lr',[(*q,.004) for q in ring(w+.012,d+.012,.034,4)],.0040,gold if not rust else mat('gldr','#8a5a28',.6,metal=.6),li,cyc=True);return e,li
def buried(e):e.location=(TX,-.03,TZ-.10);e.rotation_euler=(1.25,0,.0);e.scale=(1.42,)*3
TO,TOL=Tin('to',A,'lid_sec.png','side_r.png',1,0);TN,TNL=Tin('tn',A,'lid_new.png','side_b.png',0,0)
for q in(TO,TN):buried(q)
TN.location.z=TZ-.06
# ---------------------------------------------------------------- the mole at home (origin = middle of the floor of his room)
MR_=empty('mr',(MOLE[0],.16,MOLE[1]-.275),A);MOL=empty('mol',(0,0,0),MR_);mfm=furmat('molef','#17151a','#5a5660',.4);mb=mat('molb','#1b191e',.8,sheen=.6);pnk=mat('pnk','#f29a9a',.45,sss=.25,bump=.2,scale=90)
def mole_():   # sitting up, turned a little to the light: velvet body, pink nose, big pink hands
    BE=[((0,0,.105),(.088,.084,.110)),((0,-.004,.215),(.066,.066,.070)),((.030,-.030,.236),(.044,.042,.038))]
    for i,(c_,r_) in enumerate(BE):ball('mb',tuple(q*.985 for q in r_),c_,mb,MOL,32)
    fur('mf',BE,15000,.017,lambda p:(p[0]*.5,p[1]*.5,-1.0),mfm,MOL,3,.35,.002,.5,r=.00060,drop=.25)
    d=V((.74,-.62,.10)).normalized();b=V((.055,-.052,.238));tube('sn',[tuple(b),tuple(b+d*.035),tuple(b+d*.068)],.020,pnk,MOL,rad=[1.35,.85,.50]);ball('nt',.0125,tuple(b+d*.072),mat('nt','#e8707a',.3,coat=.5,sss=.2),MOL,18);HA={}
    for s_ in(-1,1):
        e=empty('ha',(.070*s_+.02,-.066,.135),MOL);HA[s_]=e;ball('hp',(.026,.012,.028),(0,0,0),pnk,e,20)
        for k in range(5):a=-1.1+k*.55;tube('fg',[(.016*math.sin(a),-.002,.018*math.cos(a)),(.034*math.sin(a),-.006,.040*math.cos(a)),(.043*math.sin(a),-.012,.054*math.cos(a))],.0062,mat('claw','#ffd9cf',.4) if 0 else pnk,e,rad=[1.2,.9,.4])
        ball('ft',(.026,.042,.013),(.05*s_+.01,-.080,.013),pnk,MOL,18)
    w=mat('wsk','#e8e4e0',.5)
    for s_ in(-1,1):
        for k in range(4):tube('wk',[tuple(b+d*.040),tuple(b+d*.040+V((.62,.74,0))*s_*.03+V((0,0,.010-.007*k))),tuple(b+d*.034+V((.62,.74,0))*s_*.060+V((0,0,.014-.011*k)))],.0007,w,MOL)
    return HA
MHA=mole_();HOM=empty('hom',(0,0,0),MR_)
def cushm(*a,**k):return cush(*a,**k)
gv=mat('gv','#0f8f7a',.8,sheen=.6);AR=empty('ar',(-.20,.06,0),HOM);AR.rotation_euler=(0,0,.35);cush('s',.24,.22,.085,(0,0,.075),m=gv,p=AR);cush('b',.26,.07,.25,(0,.10,.175),(-.12,0,0),m=gv,p=AR)
for s_ in(-1,1):cush('a',.055,.22,.13,(s_*.135,-.005,.115),m=gv,p=AR)
LMP=empty('lmp',(.235,.10,0),HOM);lathe('lb',spl([(0,0),(.045,0),(.045,.008),(.008,.018),(.006,.05),(.006,.24)],3),brass,(0,0,0),LMP,24);SHD=mat('shd','#ffcf6a',.8,emit=0);lathe('ls',[(.072,.205),(.045,.300)],SHD,(0,0,0),LMP,32)
RUG=lathe('rug',[(0,.004),(.24,.005),(.25,0)],mat('rgm','#e8453c',.95,sheen=.4,bump=.5,scale=200,c2='#f7e2c0'),(0,-.03,.0),HOM,48);RUG.scale=(1.35,.42,1);RUG.location.y=.02
box('pf',(.13,.012,.10),(-.02,.30,.36),wood_('pfw','#d99a45',6,.5),HOM,.003);quad('pp',.105,.076,mat('ppm','#fff2dc',.8),HOM).location=(-.02,.292,.322);ball('pw',(.030,.004,.010),(-.02,.288,.352),pnk,HOM,16)   # his favourite worm
TBL=empty('tbl',(.24,-.05,0),HOM)
CSE=empty('cse',(0,0,0),MR_);cm_=mat('csm','#a65a26',.45,coat=.4,bump=.25,scale=120);box('cs',(.15,.062,.105),(0,0,.0525),cm_,CSE,.012);[box('cb',(.014,.066,.108),(s_*.042,0,.0525),mat('cbm','#5b2d12',.5),CSE,.003) for s_ in(-1,1)];tube('ch',[(-.028,0,.105),(-.024,0,.130),(.024,0,.130),(.028,0,.105)],.0052,mat('cbm','#5b2d12',.5),CSE);[box('cl',(.014,.004,.016),(s_*.042,-.034,.08),brass,CSE,.002) for s_ in(-1,1)]
WRM=empty('wrm',(-1.45,-.03,-2.55),A)
def worm(t):
    global col
    col=CA
    while WRM.children:bpy.data.objects.remove(WRM.children[0])
    tube('w',[(-.12+.04*i,-.01,.022*math.sin(i*1.3+t*2.2)) for i in range(8)],.0125,mat('wrmm','#ee8f94',.35,coat=.4,bump=.3,scale=140),WRM,rad=[.4,.9,1,1.1,1.15,1,.9,.4])
# ---------------------------------------------------------------- Tom, from behind (feet z=0, looks to +y)
T_=empty('tom',(0,0,0),A);jn=mat('jean','#24406e',.95,bump=.9,scale=300,c2='#35588f');BDY=empty('bdy',(0,0,.90),T_);JK=knitm('jk',c='#f2a413');JK2=knitm('jk2',c='#fff2d8');RH_=knitm('rh',c='#e02a22');CRM=knitm('crm',c='#fff2de')
WLY=[]
for s_ in(-1,1):w=welly(T_,'#157a3a',1.06);w.location=(s_*.13,.06,0);w.rotation_euler=(0,0,pi-s_*-.10);WLY.append(w)
LGS={s_:tube('lg',[(s_*.095,0,.93),(s_*.12,.02,.55),(s_*.13,-.01,.30)],.092,jn,T_,rad=[1.12,.86,.74]) for s_ in(-1,1)};HIP=ball('hip',(.170,.122,.115),(0,.0,.90),jn,T_,36)
for s_ in(-1,1):box('pk',(.095,.010,.10),(s_*.085,-.118,.845),mat('jean2','#1c3560',.9,bump=.5,scale=420),T_,.004)
TOR=smoothT([(-.05,.198,.158),(.05,.198,.154),(.20,.198,.146),(.36,.214,.142),(.44,.196,.120),(.50,.125,.092),(.535,.075,.072)],5)
kuv(grid('tor',lambda u,v:(lambda q,a:(q[1]*math.copysign(abs(math.cos(a))**.85,math.cos(a))+.004*math.sin(q[0]*55+2*math.sin(a*2)),q[2]*math.sin(a)+.004*math.sin(q[0]*48+a),q[0]))(TOR[int(round(v*(len(TOR)-1)))],2*pi*u),88,len(TOR)-1,JK,BDY),13,8)
kuv(grid('hem',lambda u,v:((.200+.010*math.cos(2*pi*v))*math.cos(2*pi*u),(.160+.010*math.cos(2*pi*v))*math.sin(2*pi*u),-.03+.030*math.sin(2*pi*v)),88,14,JK,BDY),13,1)
SCF=mat('scfm','#2f7fd6',.95,bump=.6,scale=180,sheen=.5);[kuv(grid('sc',lambda u,v,z_=z_,r_=r_:((r_+.028*math.cos(2*pi*v))*math.cos(2*pi*u),(r_+.026*math.cos(2*pi*v))*math.sin(2*pi*u)*.95,z_+.026*math.sin(2*pi*v)+.010*math.sin(4*pi*u)),60,14,CRM,BDY),8,1.2) for z_,r_ in((.525,.080),(.565,.074))]
HD=empty('hd',(0,.015,.60),BDY);skn=mat('skn','#e0a17c',.5,sss=.2);ball('he',(.076,.094,.115),(0,.012,.085),skn,HD,40)
for s_ in(-1,1):ball('ea',(.011,.024,.032),(s_*.078,.012,.072),mat('skn2','#d98c70',.5,sss=.2),HD,20)
fur('hr',[((0,.010,.080),(.078,.096,.112))],3600,.020,lambda p:(p[0]*2,-.3,-1.0),furmat('thair','#4a2c18','#8a5a34',.6),HD,4,.35,.004,.7,r=.0006,drop=.35,keep=lambda P:(P[:,2]<.125)&(P[:,2]>.022)&(P[:,1]<.030))
kuv(grid('hat',lambda u,v:(lambda b,r:(r*.093*math.cos(2*pi*u),.010+r*.110*math.sin(2*pi*u),.095+.125*math.sin(b)))(v*pi/2,math.cos(v*pi/2)**.72),72,30,RH_,HD),9,3);kuv(grid('brm',lambda u,v:((.090+.014*math.cos(2*pi*v))*math.cos(2*pi*u),.010+(.107+.014*math.cos(2*pi*v))*math.sin(2*pi*u),.098+.034*math.sin(2*pi*v)),72,14,CRM,HD),9,1)
fur('bob',[((0,.010,.242),(.026,.026,.026))],1700,.030,lambda p:(p[0],p[1],p[2]-.24),mat('bobm','#fff6e6',.9,sheen=.5),HD,6,.95,.004,.3,r=.0010,drop=.05)
ARG={}
def armco(S_,E_,W_):   # a sleeve through three points
    P=[V(S_),V(S_).lerp(V(E_),.5)+V((0,0,0)),V(E_),V(E_).lerp(V(W_),.5),V(W_)];C_=np.zeros((25,28,3))
    pts=[]
    for j in range(25):
        u=j/24;a=V(S_).lerp(V(E_),min(1,u*2)) if u<.5 else V(E_).lerp(V(W_),u*2-1);q=max(0,1-abs(u-.5)/.17);m_=(V(S_).lerp(V(E_),.66)+V(E_).lerp(V(W_),.34))/2;pts.append(a.lerp(m_,q*.5))
    for j in range(25):
        d=(pts[min(24,j+1)]-pts[max(0,j-1)]).normalized();n=d.cross(V((0,1,.2))).normalized();b=d.cross(n);u=j/24;r=.068-.022*u+.003*math.sin(u*38)
        for i in range(28):a=2*pi*i/27;C_[j,i]=pts[j]+n*r*math.cos(a)+b*r*math.sin(a)
    return C_
_uvA=np.stack(np.meshgrid(np.linspace(0,5,28),np.linspace(0,9,25)),-1)
MIT={}
for s_ in(-1,1):
    o=gridmesh('arm',armco((s_*.19,0,.43),(s_*.3,0,.2),(s_*.2,.2,.1)),JK,BDY,_uvA);o.data.uv_layers[0].name='knit';ARG[s_]=o
    e=empty('mit',(0,0,0),BDY);MIT[s_]=e;kuv(ball_:=grid('mt',lambda u,v:(lambda b:(.045*math.cos(b)*math.cos(2*pi*u),.050*math.cos(b)*math.sin(2*pi*u),.060*math.sin(b)))(pi*(v-.5)),28,16,RH_,e),4,2)
SPD=empty('spd',(0,0,0),BDY);ash=wood_('ash','#d9a35c',3,.5,.2,0,.6);tube('sh',[(0,0,.24),(0,0,.86)],.0175,ash,SPD);tube('dh',[(-.055,0,.985),(-.060,0,.90),(0,0,.85),(.060,0,.90),(.055,0,.985)],.012,ash,SPD);tube('dg',[(-.060,0,.985),(.060,0,.985)],.0165,mat('dgm','#23262c',.5),SPD)
grid('bl',lambda u,v:((.088-.004*v)*(2*u-1)*(1 if v>.12 else .62+.38*(v/.12)**.6),.022*(1-(2*u-1)**2)-.010,.28*v),16,18,mat('bld','#8c959c',.42,metal=1,bump=.12,scale=22,c2='#6d6258'),SPD);lathe('so',[(.020,.24),(.023,.36),(.018,.38)],mat('sok','#e8372c',.4,coat=.4),(0,0,0),SPD,20)
def tom(x,z,lean,tip,dr=(0,0,1),turn=0,nod=0,y=.24,knee=0,world_=False):   # tip = where the blade ends, dr = from there to the handle (body space, or world space)
    T_.location=(x,y,z);T_.rotation_euler=(0,0,turn);BDY.location=(0,0,.90-knee);HIP.location.z=.90-knee;BDY.rotation_euler=(-lean,0,0);HD.rotation_euler=(-nod,0,0);tip,dr=V(tip),V(dr).normalized()
    if world_:M=(Matrix.Translation((x,y,z))@Euler((0,0,turn)).to_matrix().to_4x4()@Matrix.Translation((0,0,.90-knee))@Euler((-lean,0,0)).to_matrix().to_4x4()).inverted();tip=M@tip;dr=(M.to_3x3()@dr).normalized()
    for s_ in(-1,1):setpts(LGS[s_],[(s_*.095,0,.93-knee),(s_*(.12+knee*.5),.02+knee*1.2,.55-knee*.3),(s_*.13,-.01,.30)])
    q_=dr.to_track_quat('Z','Y');SPD.location=tip;SPD.rotation_euler=(q_@Euler((0,0,pi/2)).to_quaternion() if world_ else q_).to_euler();h1=tip+dr*.95;h2=tip+dr*.54
    for s_,h in((1,h1),(-1,h2)):
        S_=V((s_*.185,0,.415));d=h-S_;l=d.length;q=min(l,.555);h=S_+d*(q/max(l,1e-5)) if l>.555 else h;d=h-S_;mid=(S_+h)/2;k=math.sqrt(max(0,.285**2-(q/2)**2));w_=V((s_*.9,-.45,-.55));o_=(w_-d*(w_.dot(d)/max(1e-6,d.length_squared))).normalized();dynmesh(ARG[s_],armco(S_,mid+o_*k,h));MIT[s_].location=h;MIT[s_].rotation_euler=SPD.rotation_euler
def dig(x,z,c,**k):   # one stroke, c 0..1: drive it in, lift, throw to the left, come back.  (moment, tip, direction, lean, nod)
    K=((0,(.05,.34,-.52),(0,-.02,1),.30,.30),(.16,(.05,.36,-.80),(0,-.03,1),.50,.40),(.30,(.03,.40,-.72),(.05,-.25,1),.55,.40),(.50,(-.25,.50,.0),(.62,-.45,.60),.22,.10),(.63,(-.72,.18,.44),(.93,-.05,-.36),-.02,-.10),(.76,(-.66,.24,.30),(.93,-.05,-.22),.03,.0),(1,(.05,.34,-.52),(0,-.02,1),.30,.30))
    i=max(j for j in range(len(K)) if c>=K[j][0]-1e-9);i=min(i,len(K)-2);a,b=K[i],K[i+1];u=sm((c-a[0])/(b[0]-a[0]));l=a[3]+(b[3]-a[3])*u;tom(x,z,l,V(a[1]).lerp(V(b[1]),u),V(a[2]).lerp(V(b[2]),u),nod=a[4]+(b[4]-a[4])*u,knee=.10*max(0,l),**k)
# earth that flies
_c=np.random.default_rng(4);CN=420;_ico=[(0,0,1),(.9,0,.3),(.28,.86,.3),(-.73,.53,.3),(-.73,-.53,.3),(.28,-.86,.3),(0,0,-.8)];_if=[(0,i,i%5+1) for i in range(1,6)]+[(6,i%5+1,i) for i in range(1,6)]
IC=np.array(_ico);cs=_c.uniform(.3,1,CN)**2.6*.036+.005;cr=_c.uniform(-1,1,(CN,7,3))*.35+1;CLB=(IC[None]*cr)*cs[:,None,None]
CLO=mesh('clods',(CLB.reshape(-1,3)-50).tolist(),[tuple(j+7*k for j in f) for k in range(CN) for f in _if],clodm,A,False)
cv=np.stack([_c.normal(-1.25,.42,CN),_c.normal(-.10,.35,CN),_c.normal(3.3,.75,CN)],1);cd=_c.uniform(0,.10,CN)
def clods(t,src,throws,vel=(1,1,1),n=CN):   # throws = moments; the youngest one decides
    P=np.full((CN,3),-50.);ts=[q for q in throws if t>=q]
    for j,q in enumerate(ts[-3:]):
        a=t-q-cd;I_=(np.arange(CN)%3==(len(ts[:-3])+j)%3)&(a>0)&(np.arange(CN)<n) if len(throws)>1 else (a>0)&(np.arange(CN)<n);p=np.array(src)+cv*np.array(vel)*a[:,None]+np.array([0,0,-4.9])*(a**2)[:,None];g=p[:,2]<.02;I_=I_&((~g)|(a<1.2));p[:,2]=np.maximum(p[:,2],.02);P[I_]=p[I_]
    dynmesh(CLO,(CLB+P[:,None]).reshape(-1,3))
# water
WTM=mat('wtm','#e6f6ff',.04,coat=1);B_(WTM,'Emission Color').default_value=lin('#bfe6ff');B_(WTM,'Emission Strength').default_value=.35;WN=2600;_w=np.random.default_rng(6);wsz=_w.uniform(.006,.022,WN);WB=(IC[None]*np.array([.8,.8,1.5]))*wsz[:,None,None];WAT=mesh('wat',(WB.reshape(-1,3)-50).tolist(),[tuple(j+7*k for j in f) for k in range(WN) for f in _if],WTM,A,True);wv=np.stack([_w.normal(0,1,WN)*_w.uniform(.05,.62,WN),_w.normal(-.10,.22,WN),_w.uniform(5.6,7.6,WN)],1);wph=_w.random(WN)
JTM=glassm('jtm','#e4f4ff',2.2,.05);JET=tube('jet',[(0,0,0),(0,0,.5),(0,0,1)],.034,JTM,A,rad=[1,1.2,.5])
def water(t,src,on):
    JET.hide_render=not on;WAT.hide_render=not on
    if on:
        a=((t*1.0+wph*1.35)%1.35);a=np.where(a>t,-1,a);p=np.array(src)+wv*a[:,None]+np.array([0,0,-4.9])*(a**2)[:,None];p[(a<0)|(p[:,2]<-1.0)]=-50;dynmesh(WAT,(WB+p[:,None]).reshape(-1,3));h=1.7*min(1,t/.25);setpts(JET,[tuple(src),(src[0]+.02*math.sin(t*31),src[1]-.05,src[2]+h*.5),(src[0]+.05*math.sin(t*23),src[1]-.08,src[2]+h)])
# falling leaves in October
FLV=empty('flv',(0,0,0),A);leaves('fl_g',[((0,1.2,.03),(2.4,1.5,.02))],420,.050,['#f0a21d','#e2631c','#ffc83e','#c94a1e'],FLV,9);lfm=[mat('fl_g'+c,c,.55) for c in('#f0a21d','#e2631c','#ffc83e','#c94a1e')];FAL=[]
for i in range(16):o=mesh('fl',[(-.05,0,0),(0,.024,.01),(.05,0,0),(0,-.024,.01)],[(0,1,2,3)],lfm[i%4],FLV,False);FAL.append(o)
def falling(t):
    for i,o in enumerate(FAL):q=random.Random(i);T0=q.uniform(0,3);u=((t+T0)%3)/3;o.location=(q.uniform(-1.6,1.4)+.18*math.sin(u*9+i),q.uniform(-.25,.8),2.4-2.4*u);o.rotation_euler=(u*7+i,u*5,u*9)
# snow caps for the last morning
SNM=mat('snm','#f4f8ff',.6,sheen=.3,bump=.25,scale=50);SNC=empty('snc',(0,0,0),A);cap(-7,7,6.4,1.33,.26,.07,SNC,2)
# ---------------------------------------------------------------- T: from straight above. A patch of lawn with a hole and a tin in it (x=20)
CT=setcol('T');T=empty('T',(20,0,0));N2=150;tx=np.linspace(-.42,.42,N2);ty=np.linspace(-.62,.62,int(N2*1.476));QX,QY=np.meshgrid(tx,ty)
def pitz(k,w=.44,d=.34,dep=.22):qx,qy=np.maximum(abs(QX)-w/2+.07,0),np.maximum(abs(QY+.0)-d/2+.07,0);s=np.hypot(qx,qy)-.07+.022*nfield(QX,QY,14,3)+.008*nfield(QX,QY,50,4);u=np.clip(-s/.05+.35,0,1);u=u*u*(3-2*u);rim=np.exp(-((s-.03)/.030)**2)*.022;return (-dep*u+rim)*k+.007*nfield(QX,QY,40,5)+.005*nfield(QX,QY,90,6),s
_z,_s2=pitz(1);PAT=gridmesh('pat',np.stack([QX,QY,_z],-1),clodm,T)
_r=np.random.default_rng(15);n=15000;bx,by=_r.uniform(-.42,.42,n),_r.uniform(-.62,.62,n);sd_=_s2[np.clip(((by+.62)/1.24*(len(ty)-1)).astype(int),0,len(ty)-1),np.clip(((bx+.42)/.84*(N2-1)).astype(int),0,N2-1)];ok=sd_>.045;bx,by,sd_=bx[ok],by[ok],sd_[ok];n=len(bx);bL=_r.uniform(.022,.050,n);bd=_r.normal(size=(n,2))*.5
TB_=np.stack([np.stack([bx,by,0*bx-.004],1),np.stack([bx+bd[:,0]*bL*.5,by+bd[:,1]*bL*.5,bL*.6],1),np.stack([bx+bd[:,0]*bL*1.2,by+bd[:,1]*bL*1.2,bL*.95],1)],1)
TGR={k:strandsob(TB_,[.0016,.0013,.0004],furmat('tg_'+k,a,b,.6),T) for k,a,b in(('grn','#2f7a1c','#97d944'),('fro','#5f8f4a','#f4fbff'),('oct','#5f8424','#c9c24a'))}
n=17000;bx,by=_r.uniform(-.29,.29,n),_r.uniform(-.25,.25,n);bL=_r.uniform(.026,.056,n);bd=_r.normal(size=(n,2))*.5
def newgrass(k):return np.stack([np.stack([bx,by,0*bx-.006],1),np.stack([bx+bd[:,0]*bL*.5*k,by+bd[:,1]*bL*.5*k,bL*.6*k-.006*(1-k)],1),np.stack([bx+bd[:,0]*bL*1.2*k,by+bd[:,1]*bL*1.2*k,bL*.95*k-.006*(1-k)],1)],1)
TNG=strandsob(newgrass(1),[.0016,.0013,.0004],furmat('tg_new','#2f7a1c','#9fe04c',.6),T)
for i in range(60):q=random.Random(i+50);a=q.uniform(0,6.3);r=q.uniform(.0,.05);ball('cl',q.uniform(.004,.014),((.25+r)*math.cos(a),(.20+r)*math.sin(a),.012),clodm,T,8)
OT,OTL=Tin('ot',T,'lid_old.png','side_r.png');RT,RTL=Tin('rt',T,'lid_rust.png','side_r.png',1);NT,NTL=Tin('nt',T,'lid_new.png','side_b.png')
E1=quad('e1',.170,.112,img('e1m','env1.png',.8),T,True);E2=quad('e2',.170,.112,img('e2m','env2.png',.8),T,True)
mpm=img('mpm','map.png',.85);MAP=empty('mapo',(0,0,0),T)
def foldp(name,m,w,h,parent):   # a sheet folded once: k 0 = closed, 1 = flat
    N,L=nodes(m);t_=next(n for n in N if n.type=='TEX_IMAGE');ge=N.new('ShaderNodeNewGeometry');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=lin('#f3ead2');L.new(ge.outputs['Backfacing'],mx.inputs[0]);L.new(t_.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],B_(m,'Base Color'))
    e=empty(name,(0,0,0),parent);R_={}
    def set_(k,curl=.0):
        global col
        col=CT
        while e.children:bpy.data.objects.remove(e.children[0])
        a=(1-k)*2.75
        def f(u,v):
            y=(v-.5)*h;x=(u-.5)*w;z=.0016+curl*(abs(2*u-1)**2.2)*.018+.0008*math.sin(u*9+v*7)
            if v>.5:q=(v-.5)*h;y,z=q*math.cos(a)-.0015*math.sin(a),z+q*math.sin(a)+.002*(a>1)
            return(x,y,z+curl*.010*max(0,1-abs(v-.0)*6)+curl*.012*max(0,1-abs(1-v)*6))
        grid('pg',f,16,40,m,e)
    return e,set_
MPO,mapfold=foldp('mapf',mpm,.198,.252,T);LTO,letfold=foldp('letf',img('ltm','letter.png',.85),.198,.252,T)
OLV=empty('olv',(0,0,0),T);leaves('ol_g',[((0,-.0,.034),(.42,.62,.012))],46,.030,['#f0a21d','#e2631c','#ffc83e','#c94a1e'],OLV,19)
def leafclear():   # none over the hole
    o=OLV.children[0];c=np.zeros(len(o.data.vertices)*3,'f4');o.data.vertices.foreach_get('co',c);c=c.reshape(-1,4,3);m=c.mean(1);b=(abs(m[:,0])<.25)&(abs(m[:,1])<.21);c[b,:,2]-=9;o.data.vertices.foreach_set('co',c.reshape(-1))
leafclear()
SPT=empty('spt',(0,0,0),T);grid('bl2',lambda u,v:((.088-.004*v)*(2*u-1),.022*(1-(2*u-1)**2)-.010,.28*v),16,18,mat('bld','#8c959c',.42,metal=1,bump=.12,scale=22,c2='#6d6258'),SPT);tube('sh2',[(0,0,.24),(0,0,.86)],.0175,ash,SPT)
FILL=gridmesh('fil',np.stack([QX,QY,QX*0-9],-1),clodm,T)
def fillup(k,sink=0):b=(np.maximum(abs(QX)/.24,abs(QY)/.19)<1.05);z=np.where(b,-.20+.215*k-sink+.012*nfield(QX,QY,24,8)+.010*nfield(QX,QY,70,9),-9);dynmesh(FILL,np.stack([QX,QY,z],-1))
#MITT
# ---------------------------------------------------------------- P: phones. Chat on the lawn (october) and a pink gingham quilt (this morning), x=40
CP=setcol('P');P=empty('P',(40,0,0));PH,SC=phone(SCR,P);PH2,SC2=phone(['l0','l1'],P)
QLT=gridmesh('qlt',np.stack([*np.meshgrid(np.linspace(-.5,.5,160),np.linspace(-.7,.7,220)),np.zeros((220,160))],-1),img('gng','gingham.png',.9,sheen=.4),P,np.stack(np.meshgrid(np.linspace(0,2.0,160),np.linspace(0,2.8,220)),-1))
_X,_Y=np.meshgrid(np.linspace(-.5,.5,160),np.linspace(-.7,.7,220));_Z=.010*nfield(_X,_Y,7,3)+.004*nfield(_X,_Y,16,4)
_q2=.011*np.maximum(abs(np.sin(_X*math.pi/.125)),abs(np.sin(_Y*math.pi/.125)))**.5*0;dynmesh(QLT,np.stack([_X,_Y,_Z*np.clip((np.hypot(_X/.12,_Y/.16)-.9),0,1)-.004],-1))
MUG={}
def mug(n,c,x,y,rz):e=empty(n,(x,y,-.002),P);e.rotation_euler=(0,0,rz);lathe('m',spl([(0,.002),(.036,.002),(.041,.010),(.043,.05),(.043,.088),(.041,.090),(.039,.088),(.039,.02),(0,.016)],3),mat('mg'+c,c,.25,coat=.8),(0,0,0),e,48);lathe('t',[(0,.076),(.0392,.076)],mat('tea','#b86a2c',.1,coat=1),(0,0,0),e,40);tube('h',[(.041,0,.072),(.070,0,.066),(.070,0,.030),(.041,0,.022)],.0062,mat('mg'+c,c,.25,coat=.8),e);return e
M1=mug('m1','#f2a413',-.092,.150,2.4);M2=mug('m2','#157a3a',.100,-.150,-.6)
GRP=empty('grp',(0,0,0),P);_r=np.random.default_rng(25);n=9000;bx2,by2=_r.uniform(-.16,.16,n),_r.uniform(-.25,.25,n);o_=(abs(bx2)>.047)|(abs(by2)>.090);bx2,by2=bx2[o_],by2[o_];n=len(bx2);bL2=_r.uniform(.018,.034,n);bd2=_r.normal(size=(n,2))*.55
strandsob(np.stack([np.stack([bx2,by2,0*bx2-.024],1),np.stack([bx2+bd2[:,0]*bL2*.5,by2+bd2[:,1]*bL2*.5,bL2*.6-.022],1),np.stack([bx2+bd2[:,0]*bL2*1.2,by2+bd2[:,1]*bL2*1.2,bL2*.95-.022],1)],1),[.0011,.0009,.0003],furmat('tg_p','#2f7a1c','#a6e04c',.6),GRP);quad('gp',.6,.8,GRD['grn'],GRP,True).location=(0,0,-.024);_gl=leaves('gl_g',[((0,0,.004),(.15,.24,.004))],34,.017,['#f0a21d','#e2631c','#ffc83e','#c94a1e'],GRP,4)

_c=np.zeros(len(_gl.data.vertices)*3,'f4');_gl.data.vertices.foreach_get('co',_c);_c=_c.reshape(-1,4,3);_m=_c.mean(1);_k=(abs(_m[:,0])<.062)&(abs(_m[:,1])<.104);_c[_k,:,2]-=9;_gl.data.vertices.foreach_set('co',_c.reshape(-1))
