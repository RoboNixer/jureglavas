exec(open('bikeonly.py').read())
from scipy.spatial import Delaunay
from matplotlib.path import Path
CB=setcol('L');O=empty('o',(0,0,0));bike('rb','#d7263d',O,(0,0,.012),0,0)
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
vs=[];fs=[]
for o in list(O.children_recursive):
    if o.type not in('MESH','CURVE') or o.name.startswith('ds'):continue
    e=o.evaluated_get(dg);m=e.to_mesh();n=len(vs);vs+=[tuple(o.matrix_world@v.co) for v in m.vertices];fs+=[tuple(n+i for i in p.vertices) for p in m.polygons];e.to_mesh_clear()
for o in list(bpy.data.objects):o.hide_viewport=True
cm=bpy.data.meshes.new('col');cm.from_pydata(vs,[],fs);C=bpy.data.objects.new('col',cm);S.collection.objects.link(C)
fl=bpy.data.meshes.new('fl');fl.from_pydata([(-3,-3,.012),(3,-3,.012),(3,3,.012),(-3,3,.012)],[],[(0,1,2,3)]);FL=bpy.data.objects.new('fl',fl);S.collection.objects.link(FL)
wl=bpy.data.meshes.new('wl');wl.from_pydata([(-3,.52,-1),(3,.52,-1),(3,.52,3),(-3,.52,3)],[],[(0,1,2,3)]);WL=bpy.data.objects.new('wl',wl);S.collection.objects.link(WL)
def coll(o,th=.006):
    m=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=th;o.collision.cloth_friction=14;o.collision.damping=.6
coll(C);coll(FL);coll(WL)
def outline(k):
    if k=='tee':return [(-.12,.34),(-.05,.30),(.05,.30),(.12,.34),(.40,.24),(.35,.05),(.24,.09),(.25,-.36),(-.25,-.36),(-.24,.09),(-.35,.05),(-.40,.24)]
    if k=='long':return [(-.11,.36),(-.05,.33),(.05,.33),(.11,.36),(.26,.28),(.62,-.18),(.52,-.26),(.27,.03),(.28,-.38),(-.28,-.38),(-.27,.03),(-.52,-.26),(-.62,-.18),(-.26,.28)]
    if k=='jeans':return [(-.21,.52),(.21,.52),(.25,.25),(.20,-.52),(.04,-.52),(.0,.20),(-.04,-.52),(-.20,-.52),(-.25,.25)]
    if k=='towel':return [(-.32,.55),(.32,.55),(.32,-.55),(-.32,-.55)]
    if k=='scarf':return [(-.11,.75),(.11,.75),(.11,-.75),(-.11,-.75)]
def garment(k,sc,cell=.026):
    P=np.array(outline(k))*sc;p=Path(P);b=[]
    for a,c in zip(P,np.roll(P,-1,0)):n=max(1,int(np.hypot(*(c-a))/cell));b+=[a+(c-a)*i/n for i in range(n)]
    b=np.array(b);xs=np.arange(P[:,0].min(),P[:,0].max(),cell);ys=np.arange(P[:,1].min(),P[:,1].max(),cell*.87);g_=np.array([(x+(cell/2 if j%2 else 0),y) for j,y in enumerate(ys) for x in xs]);g_=g_[p.contains_points(g_,radius=0)];d=np.min(np.hypot(g_[:,None,0]-b[None,:,0],g_[:,None,1]-b[None,:,1]),1);g_=g_[d>cell*.55];Q=np.vstack([b,g_]);T=Delaunay(Q).simplices;ce=Q[T].mean(1);T=T[p.contains_points(ce)]
    return Q,[tuple(int(i) for i in (t if ((Q[t[1]]-Q[t[0]])[0]*(Q[t[2]]-Q[t[0]])[1]-(Q[t[1]]-Q[t[0]])[1]*(Q[t[2]]-Q[t[0]])[0])>0 else t[::-1])) for t in T]
# kind, size, material, where it's dropped (x,y,z), rotation (tilt x, tilt y, yaw)
L=[('towel',1.0,'towel',(-.18,.02,1.02),(0,0,.25)),('jeans',1.0,'jeans',(.30,.0,1.25),(0,0,1.45)),('long',1.0,'check',(-.10,-.02,1.22),(0,0,.15)),('scarf',1.0,'pink',(.22,-.05,1.38),(0,0,1.75)),('long',.95,'stripe',(.24,.03,1.45),(0,0,-.35)),('tee',1.0,'flower',(-.28,-.06,1.32),(0,0,.6)),('long',1.02,'hood',(.06,.0,1.55),(0,0,-1.25)),('tee',1.0,'tee',(.36,-.05,1.60),(0,0,.4)),('jeans',.9,'green',(-.45,-.18,.75),(0,.2,.9)),('tee',1.0,'pink',(.55,-.35,.35),(0,0,2.2)),('towel',.8,'stripe',(-.42,-.42,.35),(0,0,.5)),('tee',1.0,'towel',(.12,-.48,.5),(0,0,-.5))]
out=dict(n=len(L));import time
for k,(kd,sc,m,loc,rot) in enumerate(L):
    T0=time.time();Q,T=garment(kd,sc);M=Euler(rot).to_matrix();r=np.random.default_rng(k);w=[M@V((x,y,.012*math.sin(x*9+k)+.010*math.sin(y*11)+r.normal()*.001))+V(loc) for x,y in Q]
    me=bpy.data.meshes.new('g');me.from_pydata(w,[],T);o=bpy.data.objects.new('g',me);S.collection.objects.link(o)
    c=o.modifiers.new('cl','CLOTH');s=c.settings;s.quality=6;s.mass=.12;s.tension_stiffness=s.compression_stiffness=12;s.shear_stiffness=6;s.bending_stiffness=.25 if 'jeans' not in kd else .8;s.air_damping=2.2;cs=c.collision_settings;cs.collision_quality=3;cs.distance_min=.007;cs.use_self_collision=True;cs.self_distance_min=.006;cs.friction if 0 else None
    c.point_cache.frame_start=1;c.point_cache.frame_end=64;S.frame_start=1;S.frame_end=64
    for f in range(1,65):S.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());v=[tuple(q.co) for q in e.to_mesh().vertices];e.to_mesh_clear();o.modifiers.remove(c)
    me.vertices.foreach_set('co',[a for p in v for a in p]);me.update();coll(o,.005)
    out[f'v{k}']=np.array(v,'f4');out[f'f{k}']=np.array(T);out[f'u{k}']=np.array(Q)+.7;out[f'm{k}']=m;z=np.array(v)[:,2];print(k,kd,m,len(v),'z',z.min().round(2),z.max().round(2),round(time.time()-T0,1),flush=True)
np.savez('laundry.npz',**out)
