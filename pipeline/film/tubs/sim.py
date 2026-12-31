exec(open('set16.py').read().split("S.render.engine='CYCLES'")[0])
# the avalanche: every tub is a real rigid body; the doors are already open
SC_=bpy.data.collections.new('sim');S.collection.children.link(SC_);NF=64
try:bpy.ops.rigidbody.world_add()
except Exception as e:print('w',e)
RW=S.rigidbody_world;RW.collection=SC_;RW.substeps_per_frame=30;RW.solver_iterations=30;S.render.fps=24;S.frame_start=1;S.frame_end=NF+1;RW.point_cache.frame_start=1;RW.point_cache.frame_end=NF+1
def rb(o,kind,shape='BOX',m=.1):
    SC_.objects.link(o) if o.name not in SC_.objects else None
    bpy.context.view_layer.objects.active=o
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]):bpy.ops.rigidbody.object_add(type=kind)
    b=o.rigid_body;b.collision_shape=shape;b.mass=m;b.friction=.32;b.restitution=.28;b.use_margin=True;b.collision_margin=.0006;b.linear_damping=.02;b.angular_damping=.04;return b
SO_=[]
def cube(s,l,rz=0):
    me=bpy.data.meshes.new('q');me.from_pydata([(a*s[0]/2,b*s[1]/2,c*s[2]/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=bpy.data.objects.new('q',me);o.location=l;o.rotation_euler=(0,0,rz);return o
for s,l in(((3,.66,.10),(0,-.01,-.05)),((3,.1,2),(0,.35,.8)),((.05,.335,.61),(-.349,.132,.775)),((.05,.335,.61),(.349,.132,.775)),((.62,.322,.012),(0,.138,.4835)),((.62,.300,.014),(0,.138,.683)),((.62,.300,.014),(0,.138,.875)),((.7,.335,.05),(0,.132,1.09)),((3,.1,.6),(0,-.215+.0,-.42)),((6,6,.1),(0,-2,-.90)),((3,.02,.08),(0,-.350,-.010))):rb(cube(s,l),'PASSIVE')
for a in(-1,1):rb(cube((.02,.320,.60),(a*.345,-.21,.775),a*.10),'PASSIVE')
R=random.Random(5);DY=[];offs=[]
def cyl(w,d,h,n=20):
    P=[(w/2*math.cos(2*pi*j/n),d/2*math.sin(2*pi*j/n)) for j in range(n)];me=bpy.data.meshes.new('c');me.from_pydata([(x*.90,y*.90,-h/2) for x,y in P]+[(x,y,h/2) for x,y in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]);return bpy.data.objects.new('c',me)
for i in range(NT):
    if i not in _L:continue
    k=TK[i];w,d,h,r=KIND[k];x,y,z,rz=_L[i];o=cube((w*.985,d*.985,h),(x,y,z+h/2+.0004),rz) if r else cyl(w*.985,d*.985,h);o.location=(x,y,z+h/2+.0004);o.rotation_euler=(0,0,rz);DY.append((i,o,h));b=rb(o,'ACTIVE','BOX' if r else 'CONVEX_HULL',.06+.4*w*d*h*60);b.angular_damping=.06
for j,L_o in enumerate(LIDS):   # loose lids stuck in front of the piles
    k=L_o['k'];w,d,h,r=KIND[k];o=cube((w,d,.014),(0,0,0)) if r else cyl(w,d,.014);o.location=(-.25+.0625*j,-.020,.60+.42*((j*5)%9)/9);o.rotation_euler=(pi/2,0,R.uniform(-.2,.2));DY.append((100+j,o,None));rb(o,'ACTIVE','BOX' if r else 'CONVEX_HULL',.03)
OUT=np.zeros((NF+1,NT+9,7),'f4');bpy.context.view_layer.update()
for f in range(NF+1):
    t=f/24;S.gravity=(0,-8.0,-8.0) if t<.16 else (0,-1.0,-9.8) if t<.75 else (0,0,-9.8)
    S.frame_set(f+1);dg=bpy.context.evaluated_depsgraph_get()
    for i,o,h in DY:
        M=o.evaluated_get(dg).matrix_world;l,q,_=M.decompose();hh=h if h else KIND[LIDS[i-100]['k']][2]*2-.014;p=l+q@V((0,0,-(h/2 if h else KIND[LIDS[i-100]['k']][2]-.007)));OUT[f,i if i<100 else NT+i-100]=(*p,*q)
np.save('fall.npy',OUT);print('SIM',OUT[0,3],OUT[10,3],OUT[30,3],'below worktop',(OUT[-1,:,2]<-.05).sum(),'still in',(OUT[-1,:NT,2]>.47).sum())
