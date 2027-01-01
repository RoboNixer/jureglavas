# ================================================================== C: the wardrobe (x=40): my mug between the jumpers
CC=setcol('C');C=empty('C_',(40,0,0));WDR=wood_('wdr','#a8633a',1.6,.5,.15);LIL=mat('lil','#b79ae6',.9)
box('bk',(1.2,.02,1.6),(0,.34,.1),LIL,C,0)
for s in(-1,1):box('sd',(.03,.56,1.6),(s*.36,.08,.1),WDR,C,.003)
box('s1',(.74,.50,.024),(0,.10,-.012),WDR,C,.004);box('s2',(.74,.50,.024),(0,.10,.40),WDR,C,.004)
KNS={c:knitm('k'+c,c=c) for c in('#ffb400','#ff6a8a','#2f86e0','#fff0d2','#0fa39a','#8a3ad0','#ff7a2a')}
def boxuv(o,q=.052):   # stitches projected from the sides and from above, so that they keep their size on a folded jumper
    me=o.data;l=me.uv_layers[0];l.name='knit';n=np.zeros(len(me.polygons)*3,'f4');me.polygons.foreach_get('normal',n);n=abs(n.reshape(-1,3));c=np.zeros(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',c);c=c.reshape(-1,3);li=np.zeros(len(me.loops),'i4');me.loops.foreach_get('vertex_index',li);pt=np.repeat(np.arange(len(me.polygons)),4);p=c[li];nn_=n[pt]
    uv=np.where((nn_[:,2]>.62)[:,None],p[:,[0,1]],np.where((nn_[:,1]>nn_[:,0])[:,None],p[:,[0,2]],p[:,[1,2]]))/q;l.data.foreach_set('uv',uv.reshape(-1).astype('f4'));return o
def fold(loc,w,d,h,c,rz=0):   # a folded jumper: two soft layers
    for i in range(2):o=cush('fj',w*(1-.02*i),d,h/2*1.15,(loc[0]+.004*i,loc[1],loc[2]+h/4+i*h/2),(0,0,rz),.05,KNS[c],C,.004);boxuv(o)
def pile(x,cs,w=.25,d=.30):
    z=0
    for i,(c,h) in enumerate(cs):fold((x+.006*math.sin(i*3),.08,z),w,d,h,c,.03*math.sin(i*2.3));z+=h
    return z
ZL=pile(-.215,(('#2f86e0',.062),('#fff0d2',.056),('#ff6a8a',.060),('#0fa39a',.055)));ZR=pile(.215,(('#ff7a2a',.060),('#8a3ad0',.058),('#ffb400',.056)))
ZM=pile(0,(('#fff0d2',.058),('#0fa39a',.052)),.19,.26)
for i,(x,c) in enumerate(((-.27,'#e0182d'),(-.19,'#ffd21a'),(-.10,'#2f6fe0'),(.0,'#fff6e2'),(.09,'#ff7ab0'),(.18,'#1f9a5a'),(.27,'#f07a1e'))):   # hems of hanging clothes above
    grid('hm',lambda u,v,x=x,i=i:(x+.040*math.cos(2*pi*u)*(1+.10*math.sin(u*40+i)),.10+.15*math.sin(2*pi*u),.44+.5*v+.012*math.sin(u*12+i)),60,4,mat('cl'+c,c,.95,sheen=.5,bump=.4,scale=200),C)
CUC=Cup('mug',C,(0,-.02,ZM),.35,tag=True)
# ================================================================== D: the fridge (x=60): next to the butter
CD=setcol('D');D=empty('D_',(60,0,0));FW=mat('frw','#f2f8fb',.25,coat=.5)
for s in(-1,1):box('fs',(.03,.50,1.3),(s*.30,.10,.10),FW,D,.01)
box('fb',(.62,.02,1.3),(0,.34,.10),FW,D,0);FS=glassm('fshelf','#dff4f4',1.0,.05)
for z in(0,.34):box('sh',(.58,.44,.008),(0,.09,z-.004),FS,D,0);box('shr',(.58,.012,.016),(0,-.13,z-.004),mat('shrim','#cfe6ee',.2,coat=.6),D,.003)
def carton(x,y,w,d,h,png):box('mk',(w,d,h),(x,y,h/2),mat('mkw','#eaf6ff',.4),D,.003);q=quad('mq',w*.98,h*.98,img('im'+png,png,.4),D);q.location=(x,y-d/2-.0012,.002);mesh('mt',[(x-w/2,y-d/2,h),(x+w/2,y-d/2,h),(x+w/2,y+d/2,h),(x-w/2,y+d/2,h),(x-w/2,y,h+.04),(x+w/2,y,h+.04),(x-w/2,y,h+.06),(x+w/2,y,h+.06)],[(0,1,5,4),(3,2,5,4),(0,4,3),(1,2,5),(4,5,7,6)],mat('mkb','#1660c8',.4),D,False)
carton(-.20,.10,.085,.085,.20,'milk.png')
box('bu',(.13,.07,.045),(.155,-.01,.0225),mat('bub','#ffe27a',.5),D,.004);q=quad('bq',.126,.043,img('ibut','butter.png',.5),D);q.location=(.155,-.0462,.001)
BRO=('#3f8f34','#4fa33c','#2f7a2c')
for x,y,z,r in((.18,.16,.115,.045),(.225,.19,.10,.040),(.14,.19,.10,.040),(.18,.20,.14,.038)):leaves('bro',[((x,y,z),(r,r,r*.8))],1500,.009,BRO,D,3);ball('brb',r*.86,(x,y,z-.004),mat('brog','#3a8430',.9),D,20)
tube('brs',[(.18,.18,.0),(.18,.18,.07)],.022,mat('brst','#9ac86a',.6),D)
for i,(x,y) in enumerate(((-.20,-.06),(-.145,-.075))):o=ball('lm',1,(x,y,.029),LEM,D,32,lambda d:(d[0]*.029,d[1]*.029,d[2]*.034+.010*math.copysign(abs(d[2])**9,d[2])));o.rotation_euler=(1.5,0,.6+i*1.4)
for i,(x,c) in enumerate(((-.19,'#e0301e'),(-.06,'#3a8a2a'),(.07,'#7a1f5a'),(.19,'#f0a818'))):lathe('jc',[(0,.004),(.040,.004),(.040,.075),(0,.076)],mat('ju'+c,c,.3,sss=.1),(x,.08,.344),D,32);lathe('jg',spl([(0,0),(.043,0),(.043,.085),(.038,.095)],3),GLS,(x,.08,.344),D,40);lathe('jl',[(0,.112),(.040,.112),(.041,.094)],mat('jld','#f0f0ea',.3),(x,.08,.344),D,40)
for i in range(6):ball('eg',(.021,.021,.028),(-.055+.048*(i%3),.15+.05*(i//3),.030),mat('egg_','#e6b48a',.5,sss=.1),D,24)
box('eb',(.16,.11,.022),(-.007,.175,.011),mat('ebx','#8aa0a8',.95,bump=.6,scale=160),D,.006)
CUD=Cup('mug',D,(0,-.04,0),.35,tag=True)
