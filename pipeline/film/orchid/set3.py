# WINTER WINDOWSILL (real scale, metres; sill top z=0, window at y=.20, camera looks +y). Reusable: Orchid (open buds, wilt, drop), Can (pours), sheet() notes, key, food bottles, frost, snow, hour(h)
exec(open('pup.py').read().split('class Pup')[0])
import os,sys
pi=math.pi
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def lathe(n,prof,m,loc,parent=None,N=48):
    v=[(r*math.cos(2*pi*j/N),r*math.sin(2*pi*j/N),z) for r,z in prof for j in range(N)];o=mesh(n,v,[(i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j) for i in range(len(prof)-1) for j in range(N)],m,parent);o.location=loc;return o
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
# picture material that lets light through and is tinted by the object colour (wilting)
def leafmat(name,png,rough,tr,coat=0,bump=0):
    m=imgmat(name,os.path.abspath(png),0,rough);nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');t=next(n for n in nt.nodes if n.type=='TEX_IMAGE');oi=nt.nodes.new('ShaderNodeObjectInfo');mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1
    nt.links.new(t.outputs['Color'],mx.inputs[6]);nt.links.new(oi.outputs['Color'],mx.inputs[7]);nt.links.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Coat Weight'].default_value=coat
    if tr:
        tl=nt.nodes.new('ShaderNodeBsdfTranslucent');ms=nt.nodes.new('ShaderNodeMixShader');ms.inputs[0].default_value=tr;out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL');nt.links.new(mx.outputs[2],tl.inputs['Color']);nt.links.new(b.outputs[0],ms.inputs[1]);nt.links.new(tl.outputs[0],ms.inputs[2]);nt.links.new(ms.outputs[0],out.inputs['Surface'])
    return m
PW,PP=leafmat('pw','pw.png',.55,.38),leafmat('pp','pp.png',.55,.38);PWP=leafmat('pwp','pw.png',.30,.30,.25);LW,LP_=leafmat('lw','lw.png',.4,.2),leafmat('lp','lp.png',.4,.2);LFm=leafmat('lf','lf.png',.32,.12,.3);LFP=leafmat('lfp','lfp.png',.22,.08,.6)
stm=leafmat('stm','lf.png',.5,0);bk=mat('bark','#5b3c28',.95,bump=.9,scale=220,c2='#3a2417');roo=mat('root','#a9b59a',.7);tie=mat('tie','#e9e5da',.5);stk=mat('stick','#c9a467',.7,bump=.2,scale=80)
def uvmesh(n,v,NU,NV,m,parent):
    me=bpy.data.meshes.new(n);f=[(i*(NV+1)+j,i*(NV+1)+j+1,(i+1)*(NV+1)+j+1,(i+1)*(NV+1)+j) for i in range(NU) for j in range(NV)];me.from_pydata(v,[],f);uv=me.uv_layers.new();k=0
    for i in range(NU):
        for j in range(NV):
            for a,b in((i,j),(i,j+1),(i+1,j+1),(i+1,j)):uv.data[k].uv=(.02+.96*b/NV,.02+.96*a/NU);k+=1
    me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));return link(bpy.data.objects.new(n,me),parent,m)
# a petal grows along +x, faces -y; L long, W half width
def petalmesh(n,L,Wd,m,parent,round_=1.0,cup=.10,wav=.0,seed=0,NU=10,NV=8):
    r=random.Random(seed);p1,p2=r.uniform(0,6),r.uniform(0,6);v=[]
    for i in range(NU+1):
        u=i/NU;w=Wd*(math.sin(pi*min(1,u**(.62 if round_>.5 else .8)))**(.55 if round_>.5 else .75)*(.96)+.05*(1-u))
        if i==NU:w=Wd*.08
        for j in range(NV+1):
            q=(j/NV-.5)*2;x=L*(u-(.10*q*q*u if round_>.5 else 0));z=w*q;y=-L*cup*(q*q*.9*math.sin(pi*u)-.6*math.sin(pi*u*.9))+wav*L*math.sin(q*3+p1)*u*math.sin(u*5+p2);v.append((x,y,z))
    return uvmesh(n,v,NU,NV,m,parent)
class Flower:
    def __init__(s,parent,R,pm,lm,seed,mat_bud):
        r=random.Random(seed);s.e=empty('fl',(0,0,0),parent);s.R=R;s.P=[]
        for ang,L,W_,rd,d in((90,1.0,.40,0,.012),(215,.98,.38,0,.012),(325,.98,.38,0,.012),(8,1.08,.62,1,.0),(172,1.08,.62,1,.0)):
            h=empty('ph',(0,d*R*4*.25,0),s.e);h.rotation_euler=(0,-math.radians(ang+r.uniform(-4,4)),0);h2=empty('p2',(R*.04,0,0),h);petalmesh('pt',R*L,R*W_,pm,h2,rd,.13+.05*r.random(),.05,seed*7+ang);s.P.append(h2)
        s.L=[];l=empty('lip',(0,-R*.10,-R*.05),s.e)
        for ang,L,W_,yy in((270,.48,.22,-.9),(205,.32,.20,-.5),(335,.32,.20,-.5)):
            h=empty('lh',(0,0,0),l);h.rotation_euler=(0,-math.radians(ang),0);h2=empty('l2',(0,0,0),h);h2.rotation_euler=(0,0,yy);petalmesh('lp',R*L,R*W_,lm,h2,1,-.35,.0,seed+ang);s.L.append(h2)
        ball('clm',(R*.075,R*.13,R*.085),(0,-R*.13,R*.05),lm,l,14);s.lip=l
        s.bud=ball('bud',1,(0,0,0),mat_bud,s.e,18,lambda d:(d[0]*R*.30*(1-.25*max(0,d[2])),d[1]*R*.30*(1-.25*max(0,d[2])),d[2]*R*.42))
    def set(s,o,tint=(1,1,1),wilt=0):   # o: 0 bud .. 1 open
        o=min(1,max(0,o));k=sm(o);s.bud.hide_render=o>.30;s.bud.scale=(1+.25*o*3,)*3;s.bud.color=(*tint,1)
        for i,h in enumerate(s.P):
            h.rotation_euler=(0,0,-1.45*(1-k)*(1-wilt)-wilt*(1.05+.35*math.sin(i*2.3)));q=.40+.60*k;h.scale=(q*(1-.18*wilt),q,q*(1-.45*wilt))
            for c in h.children:c.hide_render=o<.10;c.color=(*tint,1)
        s.lip.scale=(max(.01,k),)*3
        for c in s.lip.children_recursive:
            if c.type=='MESH':c.hide_render=o<.3;c.color=(*tint,1)
    def show(s,v):
        for c in s.e.children_recursive:
            if c.type=='MESH' and not v:c.hide_render=True
def pot(e,glaze,band=None):
    lathe('pot',[(0,0),(.046,0),(.050,.004),(.062,.095),(.066,.098),(.067,.108),(.063,.110),(.058,.108),(.055,.092),(0,.092)],glaze,(0,0,.006),e)
    if band:
        for k in range(18):a=k/18*2*pi;ball('dt',(.0052,.0052,.0052),(.0572*math.cos(a),.0572*math.sin(a),.062),band,e,10);ball('dt',(.0036,.0036,.0036),(.0550*math.cos(a+.17),.0550*math.sin(a+.17),.044),band,e,8)
    lathe('sauc',[(0,.0),(.060,0),(.080,.012),(.082,.014),(.079,.014),(.060,.005),(0,.005)],glaze,(0,0,0),e)
    r=random.Random(5)
    for i in range(46):a=r.uniform(0,6.28);q=.052*r.random()**.5;o=box('bk',(.016,.010,.007),(q*math.cos(a),q*math.sin(a),.103+r.uniform(0,.006)),bk,e,.002,(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3)))
class Orchid:
    def __init__(s,loc,side,glaze,band,pm,lm,lfm,R=.044,nf=7,seed=1,budc='#e9efc9',H=.40):
        s.e=empty('orc',loc);s.side=side;s.nf=nf;s.R=R;pot(s.e,glaze,band);s.st=[];r=random.Random(seed);s.H=H
        s.path=[V((0,.006,.10)),V((side*-.012,.008,.20)),V((side*-.012,.006,.30)),V((side*.015,.0,H-.02)),V((side*.075,-.008,H+.015)),V((side*.130,-.016,H-.02)),V((side*.165,-.022,H-.085))]
        s.stem=tube('stem',s.path,.0030,stm,s.e,rad=[1.25,1.1,1,.9,.75,.6,.35],res=8);s.dead=[V((0,.006,.10)),V((side*-.012,.008,.20)),V((side*-.010,.006,.29)),V((side*.022,.0,.345)),V((side*.062,-.008,.335)),V((side*.088,-.016,.285)),V((side*.092,-.022,.222))]
        s.stick=tube('sk',[(side*-.006,.014,.09),(side*-.014,.014,.33)],.0024,stk,s.e)
        for z in(.21,.30):tube('ti',[(-side*.012+.006*math.cos(a*1.05),.010+.007*math.sin(a*1.05),z) for a in range(6)],.0009,tie,s.e,cyc=True)
        s.LV=[]
        for i,(a,L) in enumerate(((-.25,.150),(pi+.30,.160),(.45,.125),(pi-.55,.120),(-.9,.095))):
            h=empty('lh',(0,0,.108+.004*i),s.e);h.rotation_euler=(0,0,a);h2=empty('l2',(.006,0,0),h);v=[];NU,NV=12,6
            for q in range(NU+1):
                u=q/NU;w=.026*(math.sin(pi*min(1,u**.75*.97+.03))**.6)+.004*(1-u)
                for j in range(NV+1):c=(j/NV-.5)*2;v.append((L*u*(1-.16*u*u),w*c,L*(.52*u-.62*u*u)+abs(c)*w*.30))
            o=uvmesh('leaf',v,NU,NV,lfm,h2);o.shape_key_add(name='b');ky=o.shape_key_add(name='limp')
            for n_,p_ in enumerate(ky.data):   # dry leaf: over the rim of the pot, then straight down
                q=n_//(NV+1);u=q/NU;l_=L*1.12*u;w_=v[n_][1]*(.72 if q else 1);rm=.064
                p_.co=(l_,w_,.012*math.sin(min(1,l_/rm)*pi*.8)) if l_<rm else (rm+.010*min(1,(l_-rm)/.02)-.10*(l_-rm),w_*(1-.3*u),.007-(l_-rm)*.98)
            sd=o.modifiers.new('s','SOLIDIFY');sd.thickness=.0016;s.LV.append((h2,o,i))
        for i in range(4):a=.9+i*1.7;tube('rt',[(.02*math.cos(a),.02*math.sin(a),.105),(.05*math.cos(a),.05*math.sin(a),.125),(.070*math.cos(a+.2),.070*math.sin(a+.2),.108),(.074*math.cos(a+.3),.074*math.sin(a+.3),.075)],.0026,roo,s.e,rad=[1,1,.9,.5])
        s.F=[];s.ped=[]
        bm=mat('bud'+budc,budc,.45,sss=.1)
        for i in range(nf):s.F.append(Flower(s.e,R*(1-.02*i),pm,lm,seed*10+i,bm));s.ped.append(tube('pd',[(0,0,0),(0,0,.001),(0,0,.002)],.0015,stm,s.e))
        s.r=[(r.uniform(-.16,.16),r.uniform(-.18,.18),r.uniform(-.2,.2)) for _ in range(nf)];s.state=None
    def P(s,path,u):
        n=len(path)-1;x=min(n-1e-6,max(0,u*n));i=int(x);f=x-i;p=[path[max(0,min(n,i+k))] for k in(-1,0,1,2)]
        return .5*((2*p[1])+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f*f*f)
    def set(s,opens=1.0,dead=0.0,wind=0.0,t=0.0):   # opens: float or list; dead 0..1 = stem and leaves dry, flowers wilt and drop one by one from the tip
        pth=[a.lerp(b,sm(dead)) for a,b in zip(s.path,s.dead)];setpts(s.stem,pth);g=sm(dead);s.stem.color=(1+.5*g,1-.25*g,1-.45*g,1)
        for h,o,i in s.LV:
            k=sm(dead*1.25-.08*i);o.data.shape_keys.key_blocks[1].value=k;o.color=(1+1.5*k,1+.15*k,1-.35*k,1)
        for i,(f,pd) in enumerate(zip(s.F,s.ped)):
            u=.555+.395*i/max(1,s.nf-1);b=s.P(pth,u);sg=1 if i%2 else -1;op=opens[i] if hasattr(opens,'__len__') else opens
            fall=.22+.095*(s.nf-1-i);w=sm((dead-fall+.16)/.16);gone=dead>fall
            off=V((sg*.020,-.026,-.018 if sg>0 else .010));tip=b+off*(1-.3*w)+V((0,0,-.014*w));setpts(pd,[b,b.lerp(tip,.5)+V((0,-.003,.006)),tip+V((0,.004,0))]);pd.color=(1+.5*g,1-.2*g,1-.4*g,1)
            a,b2,c=s.r[i];sw=wind*math.sin(t*1.7+i*1.3)
            if gone:   # on the sill around the pot
                q=random.Random(i*31+7);x_,y_=((.092,-.085),(-.118,-.045),(.118,-.130),(.150,-.050),(.060,-.150),(-.150,-.110),(.105,-.030))[i%7];f.e.location=(x_,y_,.012);f.e.rotation_euler=(-1.35+q.uniform(-.2,.2),q.uniform(-.4,.4),q.uniform(-1,1));f.set(.72,(.86,.68,.42),.55)
            else:f.e.location=tip;f.e.rotation_euler=(-.12+b2*.6+.55*w,a+c*.4,s.side*.28*(i/s.nf)+a+sg*.16+sw*.03);f.set(op,(1-.10*w,1-.22*w,1-.42*w),.55*w)
    def vis(s,v):
        for o in s.e.children_recursive:
            if not v:o.hide_render=True
            elif o.type in('MESH','CURVE'):o.hide_render=False
# ------------------------------------------------------------------ window
wh=mat('white','#f1f0ea',.42,bump=.03,scale=30);wallm=mat('wallm','#9cc7b6',.9,bump=.22,scale=140);mint2=mat('mint2','#86b5a3',.6,bump=.05)
box('sill',(2.4,.46,.04),(0,.05,-.02),wh,None,.008);box('apron',(2.4,.03,.9),(0,-.10,-.49),mint2,None,.004)
for x in(-.95,.95):box('wl',(.8,.10,3),(x,.20,.6),wallm,None,.004)
for x in(-.5,.5):box('jamb',(.055,.09,1.5),(x,.25,.70),wh,None,.006)
box('rl',(1.0,.07,.055),(0,.26,.0275),wh,None,.006);box('md',(.034,.045,1.4),(.10,.262,.70),wh,None,.006);box('mh',(1.0,.040,.030),(0,.264,.47),wh,None,.005);box('head',(1.0,.07,.06),(0,.26,1.15),wh,None,.006)
for z in(.50,.44):box('mo',(1.0,.008,.006),(0,.241,z),wh,None,.002)
hd=empty('handle',(.10,.232,.20));box('h1',(.020,.012,.06),(0,0,0),mat('brass','#b08d45',.25,metal=1),hd,.004);tube('h2',[(0,-.01,0),(0,-.030,.0),(-.03,-.034,.0),(-.075,-.034,0)],.006,mat('brass','#b08d45'),hd)
# frost in the corners of the panes
fm=imgmat('frost',os.path.abspath('frost.png'),0,.9);nt=fm.node_tree;ti=next(n for n in nt.nodes if n.type=='TEX_IMAGE');nt.links.new(ti.outputs['Alpha'],B_(fm,'Alpha'))
def quad(n,w,h,loc,m,parent=None,rot=(0,0,0)):
    me=bpy.data.meshes.new(n);me.from_pydata([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    o=link(bpy.data.objects.new(n,me),parent,m);o.location=loc;o.rotation_euler=rot;return o
for x,w in((-.195,.55),(.295,.36)):
    quad('fr',w,.40,(x,.268,.055),fm);quad('fr',w,.62,(x,.268,.49),fm)
# linen curtains
cur=mat('cur','#f3ece0',.95,sheen=.3)
for s in(-1,1):
    v=[];f=[];N=50;M=6
    for a in range(M+1):
        for b in range(N+1):u=b/N;q=a/M;x=s*(.72-.30*u*(1-.0*q));v.append((x,.150+.020*math.sin(u*34+q),1.30-1.62*q))
    for a in range(M):
        for b in range(N):i=a*(N+1)+b;f.append((i,i+1,i+N+2,i+N+1))
    mesh('cur',v,f,cur)
# ------------------------------------------------------------------ outside: snow, firs, a cottage with lit windows, string lights
sky=bpy.data.materials.new('sky');sky.use_nodes=True;nt=sky.node_tree;[nt.nodes.remove(n) for n in list(nt.nodes)];em=nt.nodes.new('ShaderNodeEmission');ou=nt.nodes.new('ShaderNodeOutputMaterial');rp=nt.nodes.new('ShaderNodeValToRGB');tc=nt.nodes.new('ShaderNodeTexCoord');sp=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sp.inputs[0]);nt.links.new(sp.outputs['Z'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],em.inputs['Color']);nt.links.new(em.outputs[0],ou.inputs['Surface']);sky.cycles.emission_sampling='NONE'
box('sky',(40,.05,22),(0,20,5),sky,None,0).visible_shadow=False;rp.color_ramp.elements[0].position=.22;rp.color_ramp.elements[1].position=.60
snw=mat('snw','#eef4ff',.9,bump=.3,scale=3);box('gr',(40,20,.1),(0,10.3,-1.3),snw,None,0);random.seed(8)
for i in range(9):ball('hill',(3.6,1.5,random.uniform(1.2,2.4)),(-10+i*2.5,17,-1.2),snw,None,24)
fir=mat('fir','#2f4d40',.95,bump=.6,scale=14)
for x,y,h in((-2.6,8,3.0),(-1.7,9.6,2.5),(2.9,9,3.3),(1.9,11,2.6),(-4.2,11,3.4),(4.6,12,3.2),(-.4,13,2.4)):
    for k in range(5):
        r=h*.30*(1-k*.18);z=-1.3+h*(.12+.18*k);lathe('f',[(0,h*.30),(r*.35,h*.18),(r,0),(0,.02)],fir,(x,y,z),None,14);lathe('fs',[(0,h*.31),(r*.33,h*.195),(r*.80,h*.055)],snw,(x,y-.02,z+.02),None,14)
hs=mat('hs','#a4473a',.9);box('hou',(2.2,1.6,1.5),(.75,12,-.6),hs,None,.01)
rf=mesh('roof',[(-.55,10.9,.12),(2.05,10.9,.12),(2.05,12,1.05),(-.55,12,1.05),(-.55,13.1,.12),(2.05,13.1,.12)],[(0,1,2,3),(3,2,5,4)],snw,None,False);WN=mat('wlit','#ffb54a',.5,emit=4);MC['wlit'].cycles.emission_sampling='NONE'
for x in(.2,1.3):box('hw',(.34,.02,.42),(x,11.19,-.55),WN,None,0)
fairy=mat('fairy','#ffcf7a',.5,emit=22);MC['fairy'].cycles.emission_sampling='NONE'
for i in range(26):u=i/25;ball('fy',.022,(-3.4+6.6*u,7.2,.62-.55*math.sin(pi*((u*2)%1))),fairy,None,6)
SNM=mat('snowf','#ffffff',.9,emit=.55);MC['snowf'].cycles.emission_sampling='NONE'
SN=[ball('snow',(random.uniform(.0035,.010),)*3,(0,0,0),SNM,None,6) for _ in range(120)];SPn=[(random.uniform(-1.3,1.3),random.uniform(.5,2.6),random.random(),random.uniform(.25,.5)) for _ in SN]
def snow(t,k=1):
    for o,(x,y,p,v) in zip(SN,SPn):o.location=(x*(.5+y*.6)+.04*math.sin(t*1.4+p*9),y,1.7-((p*2.3+t*v)%2.3));o.hide_render=k<=0
ball('ssn',(.62,.09,.028),(0,.36,.0),snw,None,30)
# ------------------------------------------------------------------ props
glz=mat('glz','#2f6f8f',.12,coat=1,bump=.03,scale=40);dots=mat('dots','#f4ead2',.25,coat=.6);ter=mat('ter','#c4683f',.75,bump=.15,scale=90);terd=mat('terd','#f2d9c2',.7)
W1=Orchid((0,0,0),1,glz,dots,PW,LW,LFm,seed=1);W2=Orchid((0,0,0),1,glz,dots,PWP,LW,LFP,seed=1);PK=Orchid((.0,0,0),1,ter,terd,PP,LP_,LFm,R=.042,nf=7,seed=4,budc='#c9568f',H=.37)
def sheet(png,w,h,back='#efe6cf',th=.0008):
    e=empty('sh');quad('s',w,h,(0,-.0002,0),imgmat('i'+png,os.path.abspath(png),0,.85),e);box('sb',(w,th,h),(0,th/2+.0001,h/2),mat('bk'+back,back,.9),e,0);return e
NT1=sheet('note1.png',.105,.091);NT2=sheet('note2.png',.120,.124,'#f4f2e8');NT3=sheet('note3.png',.076,.040,'#f2d66a')
TG=empty('tagp');TGi=sheet('tag.png',.050,.0726,'#f4f4f0',.0010);TGi.parent=TG;TGi.location=(0,0,-.0726)
TGS=tube('ts',[(0,.004,.052),(-.004,.0,.03),(0,-.002,-.005)],.0006,mat('string','#d8d2c4',.8),TG)
# brass key on a ribbon
brs=mat('brass','#b08d45',.25,metal=1);KEY=empty('key');tube('kr',[(.011*math.cos(a/12*2*pi),.011*math.sin(a/12*2*pi),0) for a in range(12)],.0024,brs,KEY,cyc=True);tube('ks',[(.012,0,0),(.05,0,0)],.0022,brs,KEY);[box('kt',(.004,l,.002),(.040+.007*i,-l/2,0),brs,KEY,.0004) for i,l in enumerate((.010,.007))]
rib=mat('rib','#c9263f',.6,sheen=.4);tube('rb',[(-.010,0,.001),(-.03,.012,.004),(-.052,.004,.001),(-.03,-.008,.003),(-.010,0,.001)],.0016,rib,KEY)
# copper watering can: origin = spout tip, spout to the left, body to the right
cop=mat('cop','#c97848',.22,metal=1,bump=.02,scale=30);CAN=empty('can');CAN.scale=(.8,)*3;CB=empty('cb',(0,0,0),CAN)
lathe('cbody',[(0,0),(.060,0),(.063,.004),(.056,.10),(.057,.106),(.052,.106),(.050,.10),(.05,.02),(0,.02)],cop,(.245,0,-.10),CB);tube('sp',[(0,0,0),(.045,0,-.020),(.12,0,-.062),(.195,0,-.085)],.0068,cop,CB,rad=[.75,.75,1,1.6]);tube('hn',[(.20,0,.0),(.215,0,.075),(.285,0,.085),(.325,0,.02),(.300,0,-.06)],.0052,cop,CB)
tube('rm',[(.0045*math.cos(a/8*2*pi)-.001,.0055*math.sin(a/8*2*pi),0) for a in range(8)],.0016,cop,CB,cyc=True)
wat=mat('wat','#f4fbff',.0);B_(wat,'Transmission Weight').default_value=1;B_(wat,'IOR').default_value=1.33;B_(wat,'Emission Color').default_value=(.75,.9,1,1);B_(wat,'Emission Strength').default_value=.06
STR=tube('stream',[(0,0,0)]*7,.0036,wat,None,res=4);DRP=[ball('dr',(.0015,.0015,.0021),(0,0,0),wat,None,12) for _ in range(16)]
dwt=wat;DR2=[ball('d2',(.0022,.0022,.0032),(0,0,0),dwt,None,14) for _ in range(3)]
PUD=ball('pud',(1,1,.0035),(0,0,.0004),mat('pud','#cfe3ea',.03,coat=1),None,36,lambda d:(d[0]*(1+.10*math.sin(3*math.atan2(d[1],d[0])+1)+.06*math.sin(5*math.atan2(d[1],d[0]))),d[1]*(.62+.08*math.sin(2*math.atan2(d[1],d[0]))),d[2]*.0028));B_(MC['pud'],'Alpha').default_value=.55
def can(tip=None,tilt=0,pour=0,z0=.112,t=0):   # tip = where the spout ends; pour 0..1
    v=tip is not None
    for o in CB.children:o.hide_render=not v
    STR.hide_render=not(v and pour>.02)
    for d in DRP:d.hide_render=not(v and pour>.02)
    for d in DR2:d.hide_render=True
    if not v:return
    CAN.location=tip;CAN.rotation_euler=(0,-tilt,0);T_=V(tip)
    if pour>.02:
        h=T_.z-z0;P=[T_+V((-.045*u*pour+.0009*math.sin(t*31+u*9)*u,.0008*math.sin(t*27+u*7)*u,-h*u*u if u<1 else -h)) for u in(0,.18,.36,.54,.70,.86,1)];setpts(STR,P)
        for i,s_ in enumerate(STR.data.splines[0].points):s_.radius=(1.25-.45*i/6)*pour*(1+.18*math.sin(t*37+i*2.1))
        q=P[-1]
        for i,d in enumerate(DRP):
            a=(t*3.4+i/16*7)%1;an=i*2.4;d.location=q+V((math.cos(an)*.030*a,math.sin(an)*.026*a,.030*4*a*(1-a)*(.5+.5*((i*7)%5)/4)+.001))
# plant food
FB_=[]
def food(x,y,rz,lie=0):
    e=empty('fd',(x,y,0));e.rotation_euler=(0,0,rz);g=mat('fdb','#1f8f4d',.3,coat=.5);c=mat('fdc','#f6d33c',.4,coat=.3);lathe('b',[(0,0),(.020,0),(.022,.003),(.022,.056),(.012,.068),(.0085,.071),(.0085,.078),(0,.078)],g,(0,0,0),e,32);lathe('c',[(0,.094),(.0095,.093),(.0105,.076),(0,.076)],c,(0,0,0),e,24)
    v=[];n=16
    for k in range(2):
        for j in range(n+1):a=-pi/2+(j/n-.5)*2.5;v.append((.0223*math.cos(a),.0223*math.sin(a),.012+.036*k))
    uvmesh('lab',v,1,n,imgmat('foodl',os.path.abspath('food.png'),0,.4),e)
    if lie:e.rotation_euler=(pi/2*.0,pi/2,rz);e.location.z=.022
    FB_.append(e);return e
food(-.150,-.035,.25);food(-.098,-.078,-.1);food(-.196,.030,.1)
# tape measure (yellow blade up the plastic stem)
tpm=mat('tpm','#f3c81c',.35,coat=.3);blk=mat('blk','#1a1a1a',.6);TPE=empty('tape',(-.055,.035,0));box('tb',(.016,.0012,.405),(0,0,.2025),tpm,TPE,0)
for i in range(1,41):box('tk',(.0085 if i%5==0 else .005,.0004,.0009 if i%5 else .0016),(.0035,-.0008,i*.01),blk,TPE,0)
# presents a parcel bag for the plastic one
BAG=empty('bag',(-.185,.06,0));kr=mat('kraft','#b98b5a',.9,bump=.35,scale=40)
def bagm():
    w,d,h=.15,.08,.19;v=[];f=[];N=4
    for k in range(7):
        z=h*k/6;q=1+.03*math.sin(k*2.1)
        for x,y in((-w/2,-d/2),(0,-d/2-.004*math.sin(k)),(w/2,-d/2),(w/2,0),(w/2,d/2),(0,d/2),(-w/2,d/2),(-w/2,0)):v.append((x*q,y*q*(1-.25*k/6),z+(.004*math.sin(x*60+k) if k==6 else 0)))
    for k in range(6):
        for j in range(8):f.append((k*8+j,k*8+(j+1)%8,(k+1)*8+(j+1)%8,(k+1)*8+j))
    mesh('bg',v,f,kr,BAG,smooth=False);[tube('bh',[(-.03,s*.03,h),(-.03,s*.034,h+.045),(.03,s*.034,h+.045),(.03,s*.03,h)],.0022,mat('cord','#8a5f38',.9),BAG) for s in(-1,1)]
bagm()
def tree(e,v):
    for o in e.children_recursive:
        if o.type in('MESH','CURVE'):o.hide_render=not v
# ------------------------------------------------------------------ phone, on a white wooden table with a mug, far from the window
def screenm(png):   # a screen only glows: no daylight on it, so the text stays crisp
    m=imgmat('m_'+png,os.path.abspath(png),emit=1.3,rough=.3);nt=m.node_tree
    for l in list(nt.links):
        if l.to_socket.name=='Base Color':nt.links.remove(l)
    B_(m,'Base Color').default_value=(0,0,0,1);B_(m,'Specular IOR Level').default_value=.12;return m
OA=V((30,0,0));bd_=mat('bdw','#6fa594',.5,bump=.12,scale=5,kind='wood',c2='#639787')
for i in range(-4,5):box('bd',(.115,1.6,.03),OA+V((i*.118,.2,-.0155)),bd_,None,.002)
MO=empty('mob',OA+V((0,0,.004)));box('mbb',(.078,.160,.008),(0,0,0),mat('mbk','#0c0d10',.15,coat=.8),MO,.006);SC=[]
for q in('chat1.png','chat2.png','lock.png'):
    me=bpy.data.meshes.new('ms');me.from_pydata([(-.0355,-.0765,.0046),(.0355,-.0765,.0046),(.0355,.0765,.0046),(-.0355,.0765,.0046)],[],[(0,1,2,3)]);uv=me.uv_layers.new()
    for i,u in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=u
    SC.append(link(bpy.data.objects.new('ms',me),MO,screenm(q)))
mg=mat('mug','#c9263f',.3,coat=.5);lathe('mg',[(0,0),(.038,0),(.041,.005),(.041,.085),(.038,.085),(.037,.01),(0,.01)],mg,OA+V((.098,.105,0)));lathe('te',[(0,.072),(.0375,.072)],mat('tea','#7a3a10',.05,coat=1),OA+V((.098,.105,0)))
ff=Flower(None,.036,PP,LP_,77,mat('bud#c9568f','#c9568f'));ff.e.location=OA+V((-.082,.075,.012));ff.e.rotation_euler=(-1.25,.3,.5);ff.set(1)
# ------------------------------------------------------------------ lights
def area(n,loc,tgt,e,size,c):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.size=size;l.color=lin(c)[:3];o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=loc;o.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
WL=area('win',(0,.42,.70),(0,-.2,.25),6,.95,'#ffffff');WL.visible_camera=False
su=bpy.data.lights.new('sun','SUN');su.angle=.03;SU=bpy.data.objects.new('sun',su);col.objects.link(SU)
FL=area('fil',(-.7,-1.5,1.0),(0,0,.2),7,.9,'#f4f1ea');DK=area('dk',OA+V((-.45,.40,.6)),OA,2.6,.45,'#eef6ff')
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=lin('#a8bcd0');bg.inputs[1].default_value=.25
def mix(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))
# hour -> sky top, sky bottom, strength, window colour, window energy, sun energy, sun azimuth, sun colour, fill
HR=[(0,'#0a1330','#1a2850',.20,'#4a68b0',.5,0,-.4,'#ffffff',1.2),(7,'#33406e','#c07a7a',.5,'#8f8fc8',1.6,0,-.5,'#ffb27a',2.5),(9,'#8fb8dc','#fbe6d2',1.15,'#eef4ff',5.5,2.2,-.45,'#ffe2bc',6.5),(12,'#9cc2e0','#eef6ff',1.35,'#ffffff',7,3.0,-.1,'#fff1dc',8),(15.2,'#8fb0d8','#ffdca8',1.2,'#ffe2bc',6,3.6,.40,'#ffc27a',7),(17,'#40508a','#e08a6a',.55,'#9a90c8',2,0,.5,'#ff9a4a',3),(24,'#0a1330','#1a2850',.20,'#4a68b0',.5,0,.4,'#ffffff',1.2)]
def hour(h):
    h%=24;i=0
    while i<len(HR)-2 and h>HR[i+1][0]:i+=1
    a,b=HR[i],HR[i+1];u=min(1,max(0,(h-a[0])/(b[0]-a[0])));f=lambda k:a[k]+(b[k]-a[k])*u
    rp.color_ramp.elements[1].color=mix(a[1],b[1],u);rp.color_ramp.elements[0].color=mix(a[2],b[2],u);em.inputs['Strength'].default_value=f(3);WL.data.color=mix(a[4],b[4],u)[:3];WL.data.energy=f(5);su.energy=f(6);su.color=mix(a[8],b[8],u)[:3];SU.rotation_euler=V((-f(7),-1.0,-.55)).to_track_quat('-Z','Y').to_euler();FL.data.energy=f(9)*1.7;d=f(3)/1.35;bg.inputs[1].default_value=.05+.22*d
    B_(MC['snw'],'Base Color').default_value=lin('#eef4ff')
cam=bpy.data.cameras.new('cam');co=bpy.data.objects.new('cam',cam);col.objects.link(co);S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.dof.use_dof=True;cam.clip_start=.01
def look(loc,tgt,lens,f=None,fs=2.8):
    co.location=loc;co.rotation_euler=(V(tgt)-V(loc)).to_track_quat('-Z','Y').to_euler();cam.lens=lens;cam.dof.focus_distance=f or (V(tgt)-V(loc)).length;cam.dof.aperture_fstop=fs
S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=6;c.sample_clamp_indirect=3;c.use_light_tree=False;c.use_adaptive_sampling=False
S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.exposure=.55;S.view_settings.look='AgX - Medium High Contrast'
S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def shoot(p,w=600,h=1068,spp=6):
    S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.render.filepath=os.path.abspath(p);bpy.ops.render.render(write_still=True)
