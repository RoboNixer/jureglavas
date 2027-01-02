SHP=np.array([.30,.72,.97,1.0,.86,.50,.0]);SV=np.array([0,.16,.36,.58,.78,.93,1.0])
def feathers(n,P,D,NR,L,Wd,C,parent,curl=.18,lift=.10,shp=SHP):   # one mesh of real single feathers: root, direction, normal, length, width, colour
    P,D,NR,C=[np.asarray(q,'f8') for q in(P,D,NR,C)];m=len(P);L=np.broadcast_to(np.asarray(L,'f8'),(m,));Wd=np.broadcast_to(np.asarray(Wd,'f8'),(m,))
    NR=NR/np.linalg.norm(NR,axis=1,keepdims=True);D=D-(D*NR).sum(1,keepdims=True)*NR;D=D/np.linalg.norm(D,axis=1,keepdims=True);B=np.cross(D,NR);K=len(SV);X=np.zeros((m,K,3,3));UV=np.zeros((m,K,3,2))
    for k in range(K):
        u=SV[k];c=P+D*(L*u)[:,None]+NR*(L*(lift*u-curl*u*u)+.0006)[:,None]
        for j,s in enumerate((-1,0,1)):X[:,k,j]=c+B*(Wd*.5*shp[k]*s)[:,None]-NR*(Wd*.16*abs(s)*shp[k])[:,None];UV[:,k,j]=(.5+.5*s*max(.05,shp[k]),u)
    v=X.reshape(-1,3);f=np.array([(k*3+j,k*3+j+1,(k+1)*3+j+1,(k+1)*3+j) for k in range(K-1) for j in range(2)]);F_=(f[None]+(np.arange(m)*K*3)[:,None,None]).reshape(-1,4)
    me=bpy.data.meshes.new(n);me.from_pydata(v.tolist(),[],F_.tolist());me.polygons.foreach_set('use_smooth',[True]*len(F_));uv=me.uv_layers.new();idx=np.empty(len(me.loops),'i4');me.loops.foreach_get('vertex_index',idx);uv.data.foreach_set('uv',UV.reshape(-1,2)[idx].astype('f4').reshape(-1))
    ca=me.color_attributes.new('fc','FLOAT_COLOR','POINT');cc=np.repeat(np.concatenate([C,np.ones((m,1))],1),K*3,0);ca.data.foreach_set('color',cc.astype('f4').reshape(-1));me.update();return link(bpy.data.objects.new(n,me),parent,FM)
RG=np.random.default_rng(11);LC_=lambda h:np.array(lin(h)[:3])
def vary(c,m,a=.16):return np.clip(np.asarray(c)*(1+RG.uniform(-a,a,(m,1)))+RG.uniform(-.01,.01,(m,3)),0,1)
def cover(ells,n,skip=None,seed=1,front=None):   # points spread evenly over a group of ellipsoids
    r=np.random.default_rng(seed);P=[];Nn=[]
    A_=[a*b+b*c+a*c for _,(a,b,c) in ells]
    for (c0,rr),ar in zip(ells,A_):
        m=int(n*ar/sum(A_));k=np.arange(m)+.5;ph=np.arccos(1-2*k/m);th=pi*(1+5**.5)*k;d=np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)+r.normal(0,.35/m**.5,(m,3));d/=np.linalg.norm(d,axis=1,keepdims=True);p=np.array(c0)+d*np.array(rr);nn=d/np.array(rr);nn/=np.linalg.norm(nn,axis=1,keepdims=True);ok=np.ones(m,bool)
        for (c1,r1) in ells:
            if c1 is c0:continue
            ok&=(((p-np.array(c1))/np.array(r1))**2).sum(1)>.94
        P.append(p[ok]);Nn.append(nn[ok])
    P=np.concatenate(P);Nn=np.concatenate(Nn)
    if skip is not None:k=~skip(P);P,Nn=P[k],Nn[k]
    o=np.argsort(P[:,2]);return P[o],Nn[o]
