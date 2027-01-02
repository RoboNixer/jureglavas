# REAL PEOPLE: MakeHuman body (CC0) built, dressed, posed and skinned with numpy, drawn by Cycles. Metres, z up, faces -y.
import sys;sys.path.insert(0,'/root/vid/human')
import mhp,numpy as np,math,json
import scipy.sparse as sps
_B,_BA=mhp.load('base.pack');_T,_TA=mhp.load('targets.pack');POS0=_BA['positions'].reshape(-1,3).astype('f8');NV=len(POS0)
BN=[b['name'] for b in _B['bones']];BI={n:i for i,n in enumerate(BN)};BP=[BI.get(b['parent'],-1) if b['parent'] else -1 for b in _B['bones']]
ORD=[];_s=set()
while len(ORD)<len(BN):
    for i,p in enumerate(BP):
        if i not in _s and (p<0 or p in _s):ORD.append(i);_s.add(i)
WM=sps.csr_matrix((_BA['wVal'],_BA['wBone'],_BA['wOff']),shape=(NV,len(BN)));WM=sps.diags(1/np.maximum(1e-9,np.asarray(WM.sum(1)).ravel()))@WM
def target(P,n,k):
    o,c,s=_T['targets'][n];i=_TA['idx'][o:o+c];g=lambda a:(_TA[a+'lo'][o:o+c].astype('u2')|(_TA[a+'hi'][o:o+c].astype('u2')<<8)).astype('i2').astype('f8')*s
    P[i]+=k*np.stack([g('x'),g('y'),g('z')],1)
C2=np.array([[1,0,0],[0,0,-1],[0,1,0]],'f8')   # y up -> z up, and she looks at -y
def rot(ax,a):
    ax=np.array(ax,'f8');ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
def align(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);c=np.cross(a,b);s=np.linalg.norm(c);d=a@b
    return np.eye(3) if s<1e-8 and d>0 else rot(c if s>1e-8 else np.cross(a,[1,0,.01]),math.atan2(s,d))
def proxy(name):
    m,a=mhp.load('proxies/'+name+'.pack');a=dict(a,refs=a['refs'].reshape(-1,3),weights=a['weights'].reshape(-1,3),offsets=a['offsets'].reshape(-1,3),uvs=a['uvs'].reshape(-1,2));return m,a
TEXD=mhp.A+'textures/'
def bmesh_(n,V_,fv,sizes,fuv,uv,m,parent,sub=0):
    me=bpy.data.meshes.new(n);me.vertices.add(len(V_));me.vertices.foreach_set('co',V_.reshape(-1).astype('f4'));me.loops.add(len(fv));me.loops.foreach_set('vertex_index',fv.astype('i4'));me.polygons.add(len(sizes));st=np.r_[0,np.cumsum(sizes)[:-1]];me.polygons.foreach_set('loop_start',st.astype('i4'));me.polygons.foreach_set('loop_total',np.asarray(sizes).astype('i4'));me.polygons.foreach_set('use_smooth',[True]*len(sizes));l=me.uv_layers.new();u=uv[fuv];l.data.foreach_set('uv',u.reshape(-1).astype('f4'));me.update(calc_edges=True)
    o=link(bpy.data.objects.new(n,me),parent,m)
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=sub;q.render_levels=sub
    return o
def timg(N,f,nc=False):t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f if f[0]=='/' else TEXD+f,check_existing=True);t.image.colorspace_settings.name='Non-Color' if nc else 'sRGB';return t
def mskin(n,f,tone=(1,1,1),wet=0,val=1.0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=nodes(m);b=next(q for q in N if q.type=='BSDF_PRINCIPLED');t=timg(N,f);mu=N.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=(*[c*val for c in tone],1);L.new(t.outputs[0],mu.inputs[6]);L.new(mu.outputs[2],b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value=.10;b.inputs['Subsurface Radius'].default_value=(1,.32,.18);b.inputs['Subsurface Scale'].default_value=.008;b.inputs['Roughness'].default_value=.52-.18*wet;b.inputs['Specular IOR Level'].default_value=.42;b.inputs['Coat Weight'].default_value=.35*wet;b.inputs['Coat Roughness'].default_value=.18
    tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexVoronoi');no.inputs['Scale'].default_value=620;L.new(tc.outputs['UV'],no.inputs['Vector']);n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=90;n2.inputs['Detail'].default_value=6;L.new(tc.outputs['UV'],n2.inputs['Vector']);ad=N.new('ShaderNodeMath');ad.operation='ADD';L.new(no.outputs['Distance'],ad.inputs[0]);L.new(n2.outputs[0],ad.inputs[1]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.0012;L.new(ad.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def mcloth(n,f,nrm=None,tint=None,rough=.85,sat=1,val=1,fab=420,alpha=False,sheen=.25):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=nodes(m);b=next(q for q in N if q.type=='BSDF_PRINCIPLED');t=timg(N,f);out=t.outputs[0]
    if sat!=1 or val!=1:h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L.new(out,h.inputs['Color']);out=h.outputs[0]
    if tint:mu=N.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=lin(tint);L.new(out,mu.inputs[6]);out=mu.outputs[2]
    L.new(out,b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Specular IOR Level'].default_value=.3
    nin=None
    if nrm:nm=N.new('ShaderNodeNormalMap');nt=timg(N,nrm,True);L.new(nt.outputs[0],nm.inputs['Color']);nm.inputs['Strength'].default_value=1.1;nin=nm.outputs[0]
    if fab:tc=N.new('ShaderNodeTexCoord');w=N.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=fab;w.inputs['Distortion'].default_value=1.5;L.new(tc.outputs['UV'],w.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.22;bp.inputs['Distance'].default_value=.0008;L.new(w.outputs[0],bp.inputs['Height']);(L.new(nin,bp.inputs['Normal']) if nin else 0);nin=bp.outputs[0]
    if nin:L.new(nin,b.inputs['Normal'])
    if alpha:L.new(t.outputs['Alpha'],b.inputs['Alpha'])
    return m
def mhair(n,f,tint,wet=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=nodes(m);b=next(q for q in N if q.type=='BSDF_PRINCIPLED');t=timg(N,f);mu=N.new('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;mu.inputs[7].default_value=lin(tint);L.new(t.outputs[0],mu.inputs[6]);L.new(mu.outputs[2],b.inputs['Base Color'])
    if n.startswith('br') and tint!='#ffffff':[L.remove(l) for l in list(L) if l.to_socket==b.inputs['Base Color']];b.inputs['Base Color'].default_value=lin(tint)
    b.inputs['Roughness'].default_value=.58-.18*wet;b.inputs['Specular IOR Level'].default_value=.35
    r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.25;r.inputs[2].default_value=.62;L.new(t.outputs['Alpha'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Alpha']);return m
class Human:
    def __init__(s,parent,g='male',race='caucasian',muscle=.5,weight=.5,height=.5,skin_='skin_young_caucasian_male.jpg',hair=None,hairc='#ffffff',outfit=None,shoes='shoes01',eyes='eyes_brown.png',tweak={},outm=None,wet=0,tone=(1,1,1),brow='#ffffff',scale=1.0):
        P=POS0.copy();mu={'min':max(0,1-2*muscle),'average':1-abs(2*muscle-1),'max':max(0,2*muscle-1)};we={'min':max(0,1-2*weight),'average':1-abs(2*weight-1),'max':max(0,2*weight-1)}
        rs=race if isinstance(race,dict) else {race:1.0}
        for r,k in rs.items():target(P,f'macrodetails/{r}-{g}-young',k)
        for a,x in mu.items():
            for b,y in we.items():
                if x*y>0:
                    target(P,f'macrodetails/universal-{g}-young-{a}muscle-{b}weight',x*y);h=2*height-1
                    if abs(h)>1e-6:target(P,f'macrodetails/height/{g}-young-{a}muscle-{b}weight-{"max" if h>0 else "min"}height',x*y*abs(h))
                    target(P,f'macrodetails/proportions/{g}-young-{a}muscle-{b}weight-idealproportions',x*y*.6)
        for t,k in tweak.items():target(P,t,k)
        P[0]=P[[1,6,4848,6757]].mean(0)   # one vertex of the male targets is broken: a spike on the forehead
        s.race=race if isinstance(race,str) else max(race,key=race.get);s.EX=[t[len('expression/units/'+s.race)+1:] for t in _T['targets'] if t.startswith('expression/units/'+s.race)]
        s.P=P;s.root=empty('human',(0,0,0),parent);s.parts=[];s.k=scale*.1
        fo=min(P[:13380,1]);s.P[:,1]-=fo
        J={n:P[v].mean(0) for n,v in _B['joints'].items()};s.H=np.array([J[b['head']] for b in _B['bones']]);s.Tl=np.array([J[b['tail']] for b in _B['bones']])
        dele=np.zeros(NV,bool);prox=[]
        def add(name,mat_,sub=0,push=0):
            m,a=proxy(name);sc=np.array([abs(P[a_][i]-P[b_][i])/d for i,(a_,b_,d) in enumerate([(x[0],x[1],x[2]) for x in m['scale']])]) if 'scale' in m else np.ones(3);sc=np.array([sc[0],sc[1],sc[2]])
            V_=(P[a['refs']]*a['weights'][...,None]).sum(1)+a['offsets']*sc;W=sps.csr_matrix((np.clip(a['weights'],0,None).ravel(),(np.repeat(np.arange(len(V_)),3),a['refs'].ravel())),shape=(len(V_),NV))@WM;W=sps.diags(1/np.maximum(1e-9,np.asarray(W.sum(1)).ravel()))@W
            dele[a['deleteVerts']]=True;prox.append((name,V_,W,a,mat_,sub,push));return V_
        s.FACE={}
        if outfit:add('outfit_'+outfit,outm or mcloth('of_'+outfit,f'outfit_{outfit}.jpg',f'outfit_{outfit}_normal.jpg'),1)
        if shoes:add('shoes_'+shoes,mcloth('sh_'+shoes,f'outfit_{shoes}.jpg',None,None,.5,fab=0))
        add('eyes_high-poly',None);add('eyebrows_eyebrow0'+('08' if g=='male' else '01'),mhair('br'+g+brow,'eyebrows_eyebrow0%s.png'%('08' if g=='male' else '01'),brow));add('eyelashes_eyelashes0'+('1' if g=='male' else '3'),mhair('el'+g,'eyelashes_eyelashes0%s.png'%('1' if g=='male' else '3'),'#ffffff'))
        if hair:add('hair_'+hair,mhair('ha_'+hair+hairc,f'hair_{hair}.png' if hairc=='#ffffff' else f'hair_{hair}_dye.png',hairc,wet))
        # eyes: cornea with a clear coat
        em=bpy.data.materials.new('eye');em.use_nodes=True;N,L=nodes(em);b=next(q for q in N if q.type=='BSDF_PRINCIPLED');t=timg(N,eyes);L.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.01;b.inputs['Subsurface Weight'].default_value=.05;b.inputs['Subsurface Scale'].default_value=.004;L.new(t.outputs['Alpha'],b.inputs['Alpha'])
        fv=_BA['faceVerts'].reshape(-1,4);fu=_BA['faceUVs'].reshape(-1,4);keep=~dele[fv].all(1);fv,fu=fv[keep],fu[keep];used=np.unique(fv);rm=-np.ones(NV,int);rm[used]=np.arange(len(used));s.used=used
        s.skin=mskin('sk'+skin_+str(tone)+str(wet),skin_,tone,wet);s.bo=bmesh_('body',P[used],rm[fv].ravel(),np.full(len(fv),4),fu.ravel(),_BA['uvs'].reshape(-1,2),s.skin,s.root,1);s.pr=[]
        for name,V_,W,a,mt,sub,push in prox:
            o=bmesh_(name,V_,a['faceVerts'],a['faceSizes'],a['faceUVs'],a['uvs'],em if name.startswith('eyes_') else mt,s.root,sub);s.pr.append((name,o,V_,W));(s.FACE.__setitem__(name,(a['refs'],a['weights'])) if name.startswith(('eyebrows','eyelashes')) else None)
        s.R={};s.ex={};s.pose()
    def height_(s):return s.P[:13380,1].max()*s.k
    def jp(s,n):return s.Gt[BI[n]]@np.r_[s.H[BI[n]],1]
    def fk(s):
        G=np.zeros((len(BN),4,4));
        for i in ORD:
            p=BP[i];M=np.eye(4);R=s.R.get(BN[i])
            if R is not None:h=s.H[i];M[:3,:3]=R;M[:3,3]=h-R@h
            G[i]=(G[p] if p>=0 else np.eye(4))@M
        s.Gt=G;return G
    def put(s):
        s.fk();A_=s.Gt[:,:3,:].reshape(len(BN),12);P=s.P
        if s.ex:
            P=P.copy()
            for e,k in s.ex.items():
                if k:target(P,'expression/units/'+s.race+'/'+e,k)
        def sk(V_,W):M=(W@A_).reshape(-1,3,4);return np.einsum('nij,nj->ni',M,np.c_[V_,np.ones(len(V_))])
        full=sk(P,WM) if s.ex else None
        def send(o,Q):
            Q=(Q@C2.T)*s.k;o.data.vertices.foreach_set('co',Q.reshape(-1).astype('f4'));o.data.update();o.data.update_tag()
        send(s.bo,(full if full is not None else sk(P,WM))[s.used])
        D=P-s.P if s.ex else None
        for name,o,V_,W in s.pr:
            if D is not None and name in s.FACE:r,w_=s.FACE[name];V_=V_+(D[r]*w_[...,None]).sum(1)
            send(o,sk(V_,W))
    # ---- pose helpers, all in body space (x = her left is +x, y up, z forward), decimetres
    def dirR(s,b,d,tail=None):   # turn bone b so that it points along d (world), given its parent's rotation
        i=BI[b];p=BP[i];Gp=s.Gt[p][:3,:3] if p>=0 else np.eye(3);a=(s.H[BI[tail]] if tail else s.Tl[i])-s.H[i];return align(a,Gp.T@np.array(d,'f8'))
    def pose(s,**R):s.R=dict(R);s.put()
    def limb(s,a,c,e,tgt,pole):   # two-bone reach: a = first bone, c = second, e = end joint name; tgt and pole in body space
        s.fk();A_=s.jp(a)[:3];L1=np.linalg.norm(s.H[BI[c]]-s.H[BI[a]]);L2=np.linalg.norm(s.H[BI[e]]-s.H[BI[c]]);t=np.array(tgt,'f8')-A_;D=min(np.linalg.norm(t),(L1+L2)*.999);t/=np.linalg.norm(t);x=(L1*L1-L2*L2+D*D)/(2*D);h=math.sqrt(max(0,L1*L1-x*x));p=np.array(pole,'f8')-A_;p-=t*(p@t);p/=np.linalg.norm(p)+1e-9;K=A_+t*x+p*h
        s.R[a]=s.dirR(a,K-A_,c);s.fk();s.R[c]=s.dirR(c,A_+t*D-K,e);s.fk()
    def worldrot(s,b,M):   # give bone b an absolute rotation
        p=BP[BI[b]];s.fk();s.R[b]=s.Gt[p][:3,:3].T@M
    def curl(s,side,a=(.5,.6,.5),spread=0,thumb=(.3,.3,.2)):   # fingers close towards the palm
        sg=1 if side=='L' else -1
        for f in range(2,6):
            for j in range(1,4):
                b=f'finger{f}-{j}.{side}';i=BI[b];d=s.Tl[i]-s.H[i];n=np.cross(s.H[BI[f'finger5-1.{side}']]-s.H[BI[f'finger2-1.{side}']],s.H[BI[f'finger3-1.{side}']]-s.H[BI[f'wrist.{side}']]);ax=np.cross(n,d);ax/=np.linalg.norm(ax);s.R[b]=rot(ax,a[j-1]*(1 if sg>0 else -1)*-1)
        for j in range(1,4):
            b=f'finger1-{j}.{side}';i=BI[b];d=s.Tl[i]-s.H[i];k=s.H[BI[f'finger5-1.{side}']]-s.H[i];ax=np.cross(d,k);ax/=np.linalg.norm(ax);s.R[b]=rot(ax,thumb[j-1])

    # ---- whole poses
    def look_(s,yaw=0,pitch=0,roll=0):   # split over three neck bones and the head; yaw + = to her left (+x)
        for b,k in(('neck01',.2),('neck02',.2),('neck03',.2),('head',.4)):s.R[b]=rot((0,1,0),yaw*k)@rot((1,0,0),pitch*k)@rot((0,0,1),roll*k)
    def spine(s,bend=0,twist=0,side=0):
        for b in('spine05','spine04','spine03','spine02','spine01'):s.R[b]=rot((1,0,0),bend/5)@rot((0,1,0),twist/5)@rot((0,0,1),side/5)
    def legs(s,stance=1.1,bendk=.0):   # stand: feet under the hips
        for sd,q in(('L',1),('R',-1)):
            hp=s.jp(f'upperleg01.{sd}')[:3];s.limb(f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',(q*stance,s.H[BI[f'foot.{sd}']][1],hp[2]+.3),(q*1.3,hp[1]-4,hp[2]+9));s.worldrot(f'foot.{sd}',rot((0,1,0),q*.22)@align(np.array([0,0,1.]),np.array([0,0,1.])));
    def sit(s,seat,zf=3.6,spread=1.9,drop=None):   # the root goes down so that the hips are on a log of height seat (dm)
        hp=s.H[BI['upperleg01.L']][1];s.dy=seat+.95-hp;s.root_dy=s.dy
        for sd,q in(('L',1),('R',-1)):
            s.fk();p=s.jp(f'upperleg01.{sd}')[:3];s.limb(f'upperleg01.{sd}',f'lowerleg01.{sd}',f'foot.{sd}',(q*spread,s.H[BI[f'foot.{sd}']][1]-s.dy,p[2]+zf),(q*(spread+.9),p[1]+6,p[2]+8));s.worldrot(f'foot.{sd}',rot((0,1,0),q*.25))
    def arm(s,sd,tgt,pole,hand=None,curl=(.35,.45,.35),thumb=(.15,.2,.15)):   # hand = absolute rotation as (direction of the fingers, where the palm looks)
        s.limb(f'upperarm01.{sd}',f'lowerarm01.{sd}',f'wrist.{sd}',tgt,pole)
        w=f'wrist.{sd}';H=s.H;d0=H[BI[f'finger3-1.{sd}']]-H[BI[w]];d0/=np.linalg.norm(d0);ac=H[BI[f'finger5-1.{sd}']]-H[BI[f'finger2-1.{sd}']];pl=np.cross(ac,d0)*(1 if sd=='L' else -1);pl/=np.linalg.norm(pl);s.palm0=pl
        if hand is not None:
            d1=np.array(hand[0],'f8');d1/=np.linalg.norm(d1);p1=np.array(hand[1],'f8');p1-=d1*(p1@d1);p1/=np.linalg.norm(p1);A_=np.stack([d0,pl,np.cross(d0,pl)],1);B_=np.stack([d1,p1,np.cross(d1,p1)],1);s.worldrot(w,B_@np.linalg.inv(A_))
        s.curl(sd,curl,0,thumb)
