def img(name,png,rough=.7,alpha=False,sx=1,sy=1,sheen=0,obj=False):
    m=imgmat(name,os.path.abspath(png),0,rough);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE')
    if sx!=1 or sy!=1 or obj:
        tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sx,sy,1);L.new(tc.outputs['UV'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector'])
    if alpha:L.new(t.outputs['Alpha'],B_(m,'Alpha'))
    if sheen:B_(m,'Sheen Weight').default_value=sheen
    return m
def wood_(name,c,sc=1.0,rough=.55,coat=.1,rot=0,lo=.45):
    m=mat(name,c,rough,coat=coat);N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(sc,sc,sc);mp.inputs['Rotation'].default_value=(0,0,rot);t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('grain.png'),check_existing=True);t.projection='BOX';t.projection_blend=.1;L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],t.inputs['Vector']);r=N.new('ShaderNodeValToRGB');k=lin(c);r.color_ramp.elements[0].position=.45;r.color_ramp.elements[0].color=tuple(q*lo for q in k[:3])+(1,);r.color_ramp.elements[1].color=k;L.new(t.outputs[0],r.inputs['Fac']);L.new(r.outputs[0],B_(m,'Base Color'));return m
def paperm(name,png,back):   # picture in front, plain paper behind, a little light shines through
    m=img(name,png,.8);N,L=nodes(m);t=next(n for n in N if n.type=='TEX_IMAGE');ge=N.new('ShaderNodeNewGeometry');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin(back);L.new(ge.outputs['Backfacing'],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],B_(m,'Base Color'));return m
def recalc(o):
    import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(o.data);b.free();return o
def extr(n,pts,h,m,parent,bev=.002):   # flat shape in xz, thickness h towards -y
    k=len(pts);o=mesh(n,[(x,0,z) for x,z in pts]+[(x,-h,z) for x,z in pts],[tuple(range(k)),tuple(range(k,2*k))[::-1]]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],m,parent,False,0,bev);return recalc(o)
# ==== A the kitchen wall. Calendar hangs at x=0, top z=ZT, wall y=0
CA=setcol('A');Ao=empty('A',(0,0,0));ZT=1.86;PW_,PL=.40,.57;Y0=-.016
yel=mat('lemon','#ffd21a',.85,bump=.16,scale=60);quad('wall',3.4,2.2,yel,Ao).location=(0,0,1.0)
tm_=img('tilem','x_tile.png',.16,False,1,1);B_(tm_,'Coat Weight').default_value=.8;random.seed(4)
for i in range(-9,9):
    for j in range(6):
        o=quad('ti',.148,.148,tm_,Ao);o.location=(i*.150+.075,-.006,.862-j*.150);o.rotation_euler=(random.uniform(-.012,.012),0,random.uniform(-.012,.012))
box('grout',(3.4,.004,.95),(0,-.001,.53),mat('grout','#d9d3c2',.9),Ao,0)
shw=mat('shelfw','#f7f3ea',.4,coat=.3,bump=.03,scale=30);box('shelf',(1.5,.17,.026),(0,-.085,1.045),shw,Ao,.004)
for x in(-.42,.42):box('br',(.022,.12,.05),(x,-.06,1.010),shw,Ao,.004)
cob=mat('cobalt','#1546b0',.18,coat=.9,bump=.03,scale=30);wce=mat('wceram','#f4f1e8',.2,coat=.8)
# nail, string, spiral binding
ball('nail',(.006,.010,.006),(0,-.010,1.955),brass,Ao,16);tube('str',[(-.12,-.012,ZT),(0,-.013,1.955),(.12,-.012,ZT)],.0016,mat('twine','#c9a15f',.9),Ao,res=2)
SPm=mat('wire','#1546b0',.3,metal=.3,coat=.6);WR=[]
for k in range(24):x=-.184+k*.016;tube('wr',[(x,Y0+.007*math.cos(a)-.002,ZT-.004+.0085*math.sin(a)) for a in [q*2*pi/10 for q in range(10)]],.00095,SPm,Ao,res=3,cyc=True)
box('bk',(PW_,.0016,PL),(0,Y0+.012,ZT-PL/2-.004),mat('card','#b98a55',.9),Ao,.0005)
BGC=['#cfe6f5','#ffc9d3','#d9ecb4','#c9e8e2','#ffd9a8','#fff0a6','#a9dcee','#ffd3bd','#f3dfa2','#ffc48a','#e6cbb0','#cfe3cf']
class Page:
    def __init__(s,i,png):
        s.i=i;s.NV=36;s.NU=6;s.y=Y0-.0009*(12-i)*.8;s.it=[]
        s.o=grid('pg%d'%i,lambda u,v:((u-.5)*PW_,s.y,ZT-.006-v*PL),s.NU,s.NV,paperm('pgm%d'%i,png,'#f3ecdc'),Ao,lambda u,v:(u,1-v),False);s.a=None;s.set(0)
    def pt(s,sl):   # point, angle at length sl
        n=24;y=0;z=0
        for k in range(n):q=sl*(k+.5)/n;a=s.f(q);y-=math.sin(a)*sl/n;z-=math.cos(a)*sl/n
        return s.y+y,ZT-.006+z,s.f(sl)
    def set(s,a,bend=0,wave=0,t=0):   # a = angle at the top (0 hangs, pi over the top), bend = how far the lower edge lags
        s.f=lambda q:a+bend*(q/PL)+wave*math.sin(q*13+t)*(q/PL)
        key=(round(a,4),round(bend,4),round(wave*math.sin(t),4),t if wave else 0)
        if key!=s.a:
            s.a=key;c=[];y,z=s.y,ZT-.006;Y=[(y,z)];h=PL/s.NV
            for k in range(s.NV):w_=s.f((k+.5)*h);y-=math.sin(w_)*h;z-=math.cos(w_)*h;Y.append((y,z))
            v=s.o.data.vertices;nvx=len(v);cols=nvx//(s.NV+1)
            for idx in range(nvx):j=idx//cols if ORD else idx%(s.NV+1);v[idx].co.y,v[idx].co.z=Y[j]
            s.o.data.update()
        for o,u,sl,off,rz in s.it:
            y,z,an=s.pt(sl);o.rotation_mode='QUATERNION';o.rotation_quaternion=(Matrix.Rotation(-an,3,'X')@Matrix.Rotation(rz,3,'Y')).to_quaternion();o.location=((u-.5)*PW_,y-math.cos(an)*off,z+math.sin(an)*off)
    def add(s,o,u,sl,off=.0012,rz=0):s.it.append((o,u,sl,off,rz));s.a=None;return o
    def vis(s,v,items=True):
        s.o.hide_render=not v
        for o,*_ in s.it:
            for q in[o]+list(o.children_recursive):
                if q.type in('MESH','CURVE'):q.hide_render=not(v and items)
# vertex order of grid(): find out once
_t=grid('tst',lambda u,v:(u,0,v),2,3,None and yel or yel,Ao,lambda u,v:(u,v),False);ORD=abs(_t.data.vertices[0].co.z-_t.data.vertices[1].co.z)<1e-6;bpy.data.objects.remove(_t)
PG=[Page(i,'x_page%d.jpg'%i) for i in range(12)]
tapem=mat('tape','#f7e6b0',.35);B_(tapem,'Alpha').default_value=.62
def flat(png,w,h,alpha=False,name=None,rough=.75):   # a flat paper, centre at its origin
    e=empty('fl',(0,0,0),Ao);m=img(name or 'f_'+png,png,rough,alpha);o=quad('q',w,h,m,e);o.location=(0,0,-h/2)
    if not alpha:box('b',(w,.0005,h),(0,.0006,0),mat('pback','#f4eedd',.9),e,0)
    return e
def tape(e,x,z,a,L=.034,y=-.0011):o=box('tp',(L,.0003,.013),(x,y,z),tapem,e,0);o.rotation_euler=(0,a,0);return o
# presents
def coin():
    e=empty('coin',(0,0,0),Ao);g_=mat('foil','#f5b41c',.20,metal=1,bump=.35,scale=260);o=lathe('c',spl([(0,.0085),(.020,.0085),(.030,.0078),(.0318,.0105),(.0345,.0100),(.0352,.005),(.0345,0),(0,0)],4),g_,(0,0,0),e,72);o.rotation_euler=(pi/2,0,0)
    st=[((.0165 if k%2==0 else .0072)*math.sin(k*pi/5),(.0165 if k%2==0 else .0072)*math.cos(k*pi/5)) for k in range(10)];q=extr('st',st,.0022,g_,e,.0005);q.location=(0,-.0084,0)
    for k in range(60):a=k*2*pi/60;box('r',(.0009,.010,.0009),(.0352*math.cos(a),-.005,.0352*math.sin(a)),g_,e,0)
    return e
def heartpts(s,n=60):return[(s*16*math.sin(t)**3/17,s*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17) for t in [k*2*pi/n for k in range(n)]]
def biscuit():
    e=empty('bis',(0,0,0),Ao);extr('b',heartpts(.046),.008,mat('bisc','#c98436',.85,bump=.5,scale=260,c2='#a8641f'),e,.0028);o=extr('i',heartpts(.039),.0032,mat('icing','#ff3f66',.25,coat=.7),e,.0014);o.location=(0,-.0078,0)
    P=heartpts(.034,28);w_=mat('pipe','#fff4ee',.4,coat=.4)
    for x,z in P:ball('d',(.0022,.0018,.0022),(x,-.0115,z),w_,e,10)
    tube('x1',[(-.008,-.0116,.012),(.0,-.0122,.002),(.008,-.0116,-.008)],.0015,w_,e);tube('x2',[(.008,-.0116,.012),(.0,-.0122,.002),(-.008,-.0116,-.008)],.0015,w_,e);return e
def parcel(c,r,sx=.056,sz=.040,sy=.026):
    e=empty('par',(0,0,0),Ao);box('p',(sx,sy,sz),(0,-sy/2,0),mat('pc'+c,c,.45,coat=.3),e,.002);rm_=mat('rb'+r,r,.3,coat=.6);box('r1',(.007,sy+.0012,sz+.0012),(0,-sy/2,0),rm_,e,.0006);box('r2',(sx+.0012,sy+.0012,.007),(0,-sy/2,0),rm_,e,.0006)
    for s in(-1,1):tube('bw',[(0,-sy,.0),(s*.010,-sy-.008,.009),(s*.019,-sy-.004,.004),(s*.010,-sy-.003,-.003),(0,-sy,0)],.0022,rm_,e)
    return e
PCOL=[('#e8243f','#ffe08a'),('#ffffff','#e8243f'),('#1546b0','#ffffff'),('#ff8a1e','#ffffff'),('#12a59a','#ffe08a'),('#d6248a','#ffffff'),('#ffd21f','#1546b0'),('#3f9a3a','#ffffff'),('#7a3fc0','#ffe08a'),('#e8243f','#ffffff'),('#1fa0d8','#ffe08a'),('#c8102e','#ffd45e')]
HK=[]   # the twelve wrapped parcels, only in the hook
for i,(a_,b_) in enumerate(PCOL):p=parcel(a_,b_,.074,.050,.032);PG[i].add(p,(.40,.68,.36,.76,.28,.58,.34,.74,.46,.30,.62,.42)[i],PL-.030,.001,(-.15,.1,.05,-.1,.12,-.08,.1,-.12,.06,.1,-.1,.05)[i]);HK.append(p)
COIN=coin();PG[0].add(COIN,.5,.405,.0012);NJ=flat('n_jan.png',.150,.064);PG[0].add(NJ,.5,.500,.0012,.05);tape(NJ,0,.030,.1)
BIS=biscuit();PG[1].add(BIS,.5,.405,.0012,.06);NF=flat('n_feb.png',.150,.064);PG[1].add(NF,.5,.507,.0012,-.05);tape(NF,0,.030,-.1)
CRB=empty('crb',(0,0,0),Ao);random.seed(5);[ball('c',(random.uniform(.0012,.003),.0015,random.uniform(.0012,.003)),(random.uniform(-.035,.035),-.001,random.uniform(-.03,.03)),mat('bisc','#c98436'),CRB,8) for _ in range(16)];tape(CRB,-.03,.028,.5);tape(CRB,.03,.028,-.5);PG[1].add(CRB,.5,.405,.0008)
SD=flat('x_n_mar.png',.115,.148);PG[2].add(SD,.5,.440,.0014,-.06);tape(SD,0,.072,.05,.045)
EGG=empty('egg',(0,0,0),Ao);ball('e',(.030,.018,.040),(0,-.012,0),mat('foil2','#d6248a',.18,metal=.9,bump=.5,scale=170),EGG,32);[tube('s',[(-.029,-.016,z),(-.012,-.030,z+.004),(.012,-.030,z-.004),(.029,-.016,z)],.0022,mat('foil3','#ffe08a',.2,metal=.8),EGG) for z in(-.012,.010)];PG[3].add(EGG,.5,.430)
SWT=empty('sw',(0,0,0),Ao);ball('e',(.028,.014,.020),(0,-.012,0),mat('sweet','#ff5a1e',.15,coat=1),SWT,28);[extr('w',[(s*.024,.003),(s*.052,.020),(s*.046,.0),(s*.052,-.020),(s*.024,-.003)],.004,mat('sweet','#ff5a1e'),SWT,.001) for s in(-1,1)];[p.__setattr__('location',(0,-.010,0)) for p in SWT.children if p.name.startswith('w')];PG[4].add(SWT,.5,.430,.001,.2)
NJU=flat('n_jun.png',.300,.216);PG[5].add(NJU,.5,.432,.0012,.02);LATE=quad('late',.215,.120,img('latem','late.png',.8,True),NJU);LATE.location=(.004,-.0016,-.110);LATE.rotation_euler=(0,-.10,0)
for x,z,a in((-.088,-.018,-.75),(.088,-.018,.75),(-.088,-.090,.75),(.088,-.090,-.75)):tape(NJU,x,z,a,.036,-.0013)
MON=empty('mon',(0,0,0),Ao);quad('m',.182,.080,img('mony','money.png',.7),MON).location=(0,-.0022,-.040);PG[5].add(MON,.5,.486,.0012,.02);tape(MON,-.080,.030,-.7,.036,-.003);tape(MON,.080,.030,.7,.036,-.003)
for i in(6,7,9,10):p=parcel(*PCOL[i]);PG[i].add(p,.5,.43)
TW,TH=.150,.241
def pair(a,b,al,note):
    A_=flat(a,TW,TH,al);B__=flat(b,TW,TH);return A_,B__,flat(note,.200,.0556) if note else None
S1,S2,NS=pair('x_t_torn.png','x_t_me.png',True,'n_sep.png');PG[8].add(S1,.275,.425,.0012,.035);PG[8].add(S2,.725,.425,.0012,-.02);PG[8].add(NS,.5,.215,.0014,-.03)
for q in(S2,):tape(q,0,TH/2-.002,.06,.05)
tape(S1,0,-TH/2+.006,-.04,.05);tape(NS,0,.028,.04,.04)
D1,D2,ND_=pair('x_t2_mum.png','x_t2_me.png',False,'n_dec.png');PG[11].add(D1,.275,.425,.0012,.03);PG[11].add(D2,.725,.425,.0012,-.025);PG[11].add(ND_,.5,.215,.0014,-.03)
for q in(D1,D2):tape(q,0,TH/2-.002,.06,.05)
tape(ND_,0,.028,.04,.04)
HKS=set(HK)
def pages(cur,lift=0,bend=0,t=0,real=True):   # cur = index of the page in front; lift 0..1 = it goes up and over
    for i,p in enumerate(PG):
        v=i in(cur,cur+1) or(i==cur+2 and lift>0);
        for o in HK:pass
        if i==cur:p.set(pi*.98*sm(lift)+.0,bend,0)
        else:p.set(0)
        p.vis(v and not(i==cur and lift>=.995),i==cur or(i==cur+1 and lift>.02))
    for o in HK:tree(o,False)
def eaten(v):tree(BIS,not v and not PG[1].o.hide_render);tree(CRB,v and not PG[1].o.hide_render)
def fan(k,t):   # k 1 = all twelve pages open like a fan with their parcels, 0 = shut on FEBRUARY
    for i,p in enumerate(PG):
        c=.985-.83*(11-i)/11;a0=math.acos(c);d=(11-i)/11*.50;q=min(1,max(0,((1-k)*1.5-d)/.5)) if k<1 else 0;fl=.020*math.sin(t*3.1+i*.9)
        if i==0:a=a0+(pi*.98-a0)*sm(q*1.0+.0) if k<1 else a0;p.vis(a<3.0)
        else:a=(a0)*(1-q*q);p.vis(True)
        p.set(max(0,a+fl*(1-q)),(.16*math.sin(t*2.3+i*.7)-.10)*(1-q)*min(1,a*3)+(-.5*q*(1-q) if i else .8*q*(1-q)))
        for o,*_ in p.it:tree(o,False)
        if p.o.hide_render is False:tree(HK[i],a>.10)
    if k<=0:pages(1);eaten(False)
# ---- things on the shelf (z=1.058)
ZS=1.058
def group(n):return empty(n,(0,0,ZS),Ao)
# always there: cobalt jar with wooden spoons on the right edge
JAR=group('jar');JAR.location.x=.36;lathe('j',spl([(0,0),(.040,0),(.050,.01),(.056,.05),(.050,.10),(.047,.115),(.050,.12),(.044,.12),(.042,.10),(.045,.02),(0,.02)],4),cob,(0,0,0),JAR)
JAR.location.y=-.085;bw=wood_('spoon','#c98f4c',3,.6)
for x,a in((-.014,-.16),(.012,.12),(.0,.02)):
    e=empty('sp',(x,0,.03),JAR);e.rotation_euler=(.05,a,0);tube('h',[(0,0,0),(0,0,.17)],.0045,bw,e);ball('b',(.017,.007,.026),(0,0,.19),bw,e,20)
# Easter: jug of daffodils, bowl of painted eggs
EA=group('easter');jg=empty('jg',(-.20,-.085,0),EA);lathe('j',spl([(0,0),(.036,0),(.046,.012),(.050,.045),(.040,.085),(.034,.105),(.038,.120),(.034,.120),(.030,.10),(.044,.04),(0,.02)],4),wce,(0,0,0),jg);tube('jh',[(-.036,0,.10),(-.066,0,.095),(-.066,0,.05),(-.047,0,.035)],.0055,wce,jg)
dy,do=mat('daf','#ffd400',.55,sss=.1),mat('dafo','#ff8a00',.55,bump=.4,scale=200);gst=mat('gst','#4c9a2a',.6)
def daff(p,h,tx,ty,rz):
    top=V((tx,ty,h));tube('st',[(tx*.15,ty*.15,.06),(tx*.5,ty*.4,h*.6),tuple(top)],.0022,gst,p);f=empty('f',tuple(top),p);f.rotation_euler=(pi/2-.15,0,rz)
    for k in range(6):
        a=k*pi/3;o=mesh('pt',[(0,0,0),(.012*math.cos(a+.45),.012*math.sin(a+.45),.002),(.030*math.cos(a+.30),.030*math.sin(a+.30),-.001+.003*(k%2)),(.036*math.cos(a),.036*math.sin(a),.004),(.030*math.cos(a-.30),.030*math.sin(a-.30),-.001+.003*(k%2)),(.012*math.cos(a-.45),.012*math.sin(a-.45),.002)],[(0,1,2,3),(0,3,4,5)],dy,f)
    lathe('tr',[(.007,0),(.010,.014),(.016,.022),(.013,.021),(.008,.012),(.0,.004)],do,(0,0,.001),f,18)
random.seed(2)
for h,x,y,r in((.175,-.050,-.02,-.4),(.195,-.008,-.03,.1),(.172,.045,-.02,.4),(.150,-.022,-.045,-.2),(.148,.024,-.045,.25),(.205,.034,.01,.3),(.200,-.040,.012,-.3)):daff(jg,h,x,y,r)
for k in range(8):a=k*.8;tube('lf',[(0,0,.09),(.03*math.cos(a),.02*math.sin(a),.14),(.055*math.cos(a),.03*math.sin(a),.17+.01*(k%3))],.0034,gst,jg,rad=[1,.9,.2])
bo=empty('bo',(.12,-.085,0),EA);lathe('b',spl([(0,0),(.030,0),(.034,.008),(.062,.028),(.080,.052),(.076,.052),(.058,.032),(0,.014)],4),cob,(0,0,0),bo)
for x,y,c,a in((-.036,-.012,'#ff5a7a',.4),(.004,-.034,'#2fb7c9',-.3),(.040,-.010,'#ffffff',.5),(.004,.016,'#ff8a1e',.1),(-.012,-.010,'#7fc241',-.6)):
    z=.060 if (x,y)!=(-.012,-.010) else .088;e=empty('eg',(x,y,z),bo);e.rotation_euler=(.4*a,a,0);ball('e',(.021,.021,.028),(0,0,0),mat('eg'+c,c,.35,coat=.6),e,28);w2=mat('egw','#ffffff',.4,coat=.4) if c!='#ffffff' else mat('egr','#e8243f',.4);tube('z',[(.0214*math.cos(q)*.98,.0214*math.sin(q)*.98,.004*(-1)**i) for i,q in enumerate([k*2*pi/14 for k in range(14)])],.0013,w2,e,cyc=True)
# birthday: cake with candles, balloon strings, a present
BD=group('bday');ck=empty('ck',(-.05,-.088,0),BD);lathe('pl',spl([(0,.0),(.030,0),(.034,.030),(.10,.040),(.104,.046),(0,.046)],3),wce,(0,0,0),ck);cr=mat('cream','#fff3ea',.5,sss=.1,bump=.08,scale=40);pk=mat('pinki','#ff5d86',.35,coat=.4)
lathe('c1',spl([(.0,.046),(.082,.046),(.084,.052),(.084,.108),(.078,.114),(0,.115)],3),cr,(0,0,0),ck,64)
v=[];
for j in range(64):a=j*2*pi/64;v.append((.0855*math.cos(a),.0855*math.sin(a),.100-.022*(.5+.5*math.sin(a*9))*(.6+.4*math.sin(a*4+1))))
n_=64;mesh('dr',v+[(.0858*math.cos(j*2*pi/64),.0858*math.sin(j*2*pi/64),.112) for j in range(64)]+[(.080*math.cos(j*2*pi/64),.080*math.sin(j*2*pi/64),.1175) for j in range(64)]+[(0,0,.118)],[(j,(j+1)%64,64+(j+1)%64,64+j) for j in range(64)]+[(64+j,64+(j+1)%64,128+(j+1)%64,128+j) for j in range(64)]+[(128+j,128+(j+1)%64,192) for j in range(64)],pk,ck)
CND=[];flm=mat('flame','#ffb43a',.5,emit=14);MC['flame'].cycles.emission_sampling='NONE'
for k in range(7):
    a=k*2*pi/7+.2;x,y=.052*math.cos(a),.052*math.sin(a);lathe('cd',[(0,.0),(.0033,.0),(.0033,.045),(0,.046)],mat('cdl'+str(k%3),('#1546b0','#ffd21f','#12a59a')[k%3],.4),(x,y,.116),ck,12);CND.append(ball('fl',(.0040,.0040,.0095),(x,y,.174),flm,ck,12))
for k in range(12):a=k*2*pi/12;ball('ch',(.0085,.0085,.0085),(.074*math.cos(a),.074*math.sin(a),.124),mat('cherry','#c8102e',.12,coat=1),ck,16)
pr=parcel('#1fa0d8','#ffffff',.11,.085,.075);pr.parent=BD;pr.location=(.155,-.05,.0425)
def balloon(x,z,c,r=.085):
    e=empty('bl',(x,-.11,z),BD);ball('b',1,(0,0,0),mat('blm'+c,c,.15,coat=1,sss=.15),e,36,lambda d:(d[0]*r,d[1]*r*.95,d[2]*r*1.18*(1+.10*min(0,d[2]))));tube('s',[(0,0,-r*1.2),(.01,.0,-r*2),(-.02,.02,-r*3.4)],.0008,mat('bstr','#ffffff'),e);return e
BLN=[balloon(-.30,.40,'#e8243f'),balloon(.305,.52,'#ff5d86',.078),balloon(-.285,.66,'#1fa0d8',.070)]
# October: pumpkin and leaves
OC_=group('oct');pu=empty('pu',(-.09,-.09,0),OC_);om=mat('pump','#f0700c',.4,bump=.1,scale=60,coat=.3);ball('p',1,(0,0,.066),om,pu,72,lambda d:(lambda a:(d[0]*.090*(1-.10*abs(math.sin(a*5))**.5*0+.085*abs(math.cos(a*5))-.085),d[1]*.088*(1+.085*abs(math.cos(a*5))-.085),d[2]*.066*(1-.12*max(0,1-math.hypot(d[0],d[1])*3))))(math.atan2(d[1],d[0])));tube('st',[(0,0,.115),(.006,0,.140),(.022,0,.155)],.0085,mat('pst','#5c7a2c',.8,bump=.4,scale=90),pu,rad=[1.3,.9,.8])
pu2=empty('pu2',(.10,-.09,0),OC_);pu2.scale=(.62,)*3;[link(bpy.data.objects.new('c',o.data),pu2).__setattr__('location',o.location) for o in pu.children]
random.seed(9)
for k in range(7):
    s_=random.uniform(.018,.028);x=random.choice((-.30,-.24,-.20,.02,.19,.24));e=extr('lf',[((s_ if j%2==0 else s_*.45)*math.sin(j*pi/5),(s_ if j%2==0 else s_*.45)*math.cos(j*pi/5)) for j in range(10)],.001,mat('lv%d'%(k%3),('#d9481c','#f2a01e','#8a2a16')[k%3],.7),OC_,.0002);o=e;o.location=(x+random.uniform(-.02,.02),random.uniform(-.14,-.06),.004);o.rotation_euler=(-pi/2+random.uniform(-.2,.2),0,random.uniform(0,6))
# December: fir twig in the jug, mandarins, fairy lights, Mum's card, two tickets
DE=group('dec');jd=empty('jd',(-.215,-.085,0),DE);[link(bpy.data.objects.new('c',o.data),jd) for o in jg.children if o.name.startswith(('j','jh')) and o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0]==wce]
L_f=[];random.seed(3)
for a,l_ in((-.7,.19),(-.25,.24),(.2,.23),(.65,.18),(0,.17)):
    P0=V((0,0,.09));D_=V((math.sin(a),-.25,math.cos(a)))
    for k in range(150):
        u=k/150;c=P0+D_*l_*u;c.z-=.05*u*u*abs(a);q=k*2.4;r_=.030*(1-.55*u);L_f.append([tuple(c),tuple(c+V((r_*math.cos(q)*.9+D_.x*.012,r_*math.sin(q)*.7,r_*math.sin(q)*.35+D_.z*.014)))])
strands('fir',L_f,.0011,mat('fir2','#1f7a45',.6),jd);[ball('bb',(.0135,)*3,p_,mat('bb%d'%i,c_,.1,metal=.6,coat=1),jd,24) for i,(p_,c_) in enumerate((((-.075,-.05,.20),'#e8243f'),((.035,-.06,.235),'#ffd21f'),((.090,-.04,.17),'#e8243f')))]
mdm=mat('mand','#ff7a0a',.35,coat=.4,bump=.12,scale=380)
for x,y,z in((.175,-.10,.022),(.225,-.085,.022),(.198,-.075,.056)):ball('m',(.026,.026,.0225),(x,y,z),mdm,DE,30)
FA=[];FL_=[mat('fy%d'%i,c,.4,emit=9) for i,c in enumerate(('#ffcf6a','#ff6a5a','#6ad0ff'))];[setattr(m.cycles,'emission_sampling','NONE') for m in FL_]
fp=[(-.70+1.4*i/20,-.176-.004*(i%2),1.030-.030*math.sin(pi*((i/20*3)%1))) for i in range(21)];FW=tube('fw',[(x,y,z-ZS) for x,y,z in fp],.0014,mat('fwire','#1f5a34',.6),DE);[ball('fb',(.0062,.0062,.0095),(x,y-.002,z-ZS-.010),FL_[i%3],DE,12) for i,(x,y,z) in enumerate(fp)]
EN=group('end');EN.location.y=-.10
c20=flat('n_20.png',.160,.0996);c20.parent=EN;c20.scale=(.88,)*3;c20.location=(.0,.092,.180);c20.rotation_euler=(0,.03,0);tape(c20,0,.048,.05,.045)
E1,E2,_=pair('x_t2_mum.png','x_t2_me.png',False,None)
for e,x,r in((E1,-.050,-.05),(E2,.050,.05)):e.parent=EN;e.scale=(.50,)*3;e.location=(x*.9,.030 if x<0 else .024,.061);e.rotation_euler=(-.10,r,0)
GRP=dict(feb=None,easter=EA,bday=BD,oct=OC_,dec=DE)
FB_=group('febs');tm2=lathe('mug',spl([(0,0),(.034,0),(.040,.006),(.041,.08),(.039,.085),(.036,.08),(.035,.012),(0,.012)],4),mat('mugr','#e8243f',.2,coat=.9),(-.16,-.085,0),FB_);tube('mh',[(-.198,-.085,.066),(-.226,-.085,.064),(-.226,-.085,.026),(-.198,-.085,.020)],.0055,MC['mugr'],FB_);lathe('tea',[(0,.072),(.036,.072)],mat('teaq','#7a3a10',.05,coat=1),(-.16,-.085,0),FB_)
sn=empty('sn',(.10,-.085,0),FB_);lathe('p',spl([(0,0),(.036,0),(.046,.06),(.048,.064),(.043,.064),(.040,.052),(0,.052)],3),mat('terr','#c4572c',.8,bump=.1,scale=90),(0,0,0),sn);snm=mat('snowd','#ffffff',.4,sss=.15,emit=.08)
for k in range(9):
    a=k*2.4;x,y=.020*math.cos(a)*(k/9)**.5,.02*math.sin(a)*(k/9)**.5;h_=.10+.012*(k%4);tube('s',[(x,y,.05),(x*1.4,y*1.4,h_),(x*2.2,y*2.2-.008,h_+.012),(x*2.7,y*2.7-.012,h_)],.0013,gst,sn)
    for w in range(3):o=ball('b',(.0050,.0036,.0115),(x*2.7+.004*math.cos(w*2.1),y*2.7-.012+.004*math.sin(w*2.1),h_-.012),snm,sn,12);o.rotation_euler=(.25*math.sin(w*2.1),.25*math.cos(w*2.1),0)
    tube('l',[(x,y,.05),(x*2,y*2,.085),(x*4,y*3,.115+.008*(k%3))],.0026,gst,sn,rad=[1,1,.2])
GRP['feb']=FB_
def shelf(k,end=False):
    for q,e in GRP.items():tree(e,q==k)
    tree(EN,end)
sl=bpy.data.lights.new('sunA','SUN');sl.angle=.012;SUNA=bpy.data.objects.new('sunA',sl);col.objects.link(SUNA)
# window that only the sun sees: bars and leaves throw their shadow on the wall
GO=empty('gobo',(-1.2,-1.2,2.45),Ao);GB=[]
for x in(-.72,-.285,.325,.80):GB.append(box('g',(.032 if abs(x)<.5 else .09,.02,2.2),(x,0,0),blk,GO,0))
for z in(-.80,-.29,.47,.95):GB.append(box('g',(1.6,.02,.030),(0,0,z),blk,GO,0))
for s,l_ in((((3,.02,4)),(-2.24,0,0)),((3,.02,4),(2.30,0,0)),((1.7,.02,2),(0,0,1.95)),((1.7,.02,2),(0,0,-1.80))):GB.append(box('g',s,l_,blk,GO,0))
LVG=empty('lvg',(0,-.05,0),GO);random.seed(12)
for k in range(46):
    x=random.choice((-1,-1,1))*random.uniform(.33,.72);z=random.uniform(.15,.95);s_=random.uniform(.035,.06);a=random.uniform(0,6);GB.append(mesh('lf',[(x+s_*math.cos(a)*c-s_*.42*math.sin(a)*d,0,z+s_*math.sin(a)*c+s_*.42*math.cos(a)*d) for c,d in((1,0),(.4,1),(-.4,.9),(-1,0),(-.4,-.9),(.4,-1))],[tuple(range(6))],blk,LVG,False))
for o in GB:[setattr(o,a,False) for a in('visible_camera','visible_diffuse','visible_glossy','visible_transmission')]
AK=area('ak',(-1.3,-1.9,2.3),(0,0,1.4),20,1.2,'#fff3dc');AF=area('af',(1.5,-2.2,1.5),(0,0,1.4),12,1.4,'#e8eeff')
def day(e=5.5,c='#ffe9c4',dx=0,dz=0,t=0,fill=1.0):
    SUNA.data.energy=e;SUNA.data.color=lin(c)[:3];SUNA.rotation_euler=V((.62,.62,-.48)).to_track_quat('-Z','Y').to_euler();GO.location=(-1.2+dx,-1.2,2.45+dz);LVG.rotation_euler=(0,.03*math.sin(t*1.3),0);AK.data.energy=16*fill;AF.data.energy=11*fill;world('#fff3dc',.40*fill)
# ==== B theatre seats (x=20), seen from the stage
CB=setcol('B');Bo=empty('B',(20,0,0));vel=mat('velvet','#a80f22',.75,sheen=.8,bump=.10,scale=420);wdk=wood_('mah','#7a3212',2.4,.3,.6);gld=mat('gold','#d9a03a',.28,metal=1,bump=.1,scale=60)
def cushion(n,w,d,h,m,parent,loc,p=5,puff=.22):   # pillow-like block
    o=ball(n,1,(0,0,0),m,parent,56,lambda q:(lambda e:(w/2*e(q[0]),d/2*e(q[1]),h/2*e(q[2])))(lambda v:v/( (abs(q[0])**p+abs(q[1])**p+abs(q[2])**p)**(1/p))));o.location=loc;return o
def seat(x,y=0,num=None,k=1.0):
    e=empty('seat',(x,y,0),Bo);cushion('bk',.50,.13,.62,vel,e,(0,.23,.80),6);cushion('st',.50,.50,.15,vel,e,(0,-.05,.46),5)
    fr_=[(-.275,.40),(-.275,1.10),(-.20,1.19),(0,1.235),(.20,1.19),(.275,1.10),(.275,.40)];tube('fr',[(a,.24,b) for a,b in fr_],.017,gld,e)
    for i in range(2):
        for j in range(3):ball('bt',(.011,.006,.011),(-.11+j*.11,.158,.72+i*.17),vel,e,14)
    if num:
        q=lathe('pl',[(0,.004),(.056,.004),(.058,0)],gld,(0,.150,1.01),e,48);q.rotation_euler=(pi/2,0,0);o=quad('n',.100,.100,img('np'+num,f's{num}.png',.35,True),e);o.location=(0,.1455,.96)
    return e
for i,n_ in enumerate(('11','12','13','14')):seat(-.87+i*.58,0,n_)
for i in range(5):box('ar',(.055,.44,.035),(-1.16+i*.58,-.02,.665),wdk,Bo,.012);tube('leg',[(-1.16+i*.58,.05,.0),(-1.16+i*.58,.05,.65)],.018,gld,Bo)
for r_ in range(1,4):
    for i in range(6):seat(-1.45+i*.58,r_*.95)
[setattr(o,'location',V((0,0,.17*round(o.location.y/.95)))+V(o.location)) for o in Bo.children if o.name.startswith('seat') and o.location.y>.5]
quad('fl',9,9,mat('carp','#7a1428',.95),Bo,True);quad('bw',9,5,mat('bwall','#5a0f20',.9),Bo).location=(0,4.6,0)
glw=mat('glow','#ffc870',.5,emit=26);MC['glow'].cycles.emission_sampling='NONE'
for i in range(9):ball('gl',.038,(-2.4+i*.6,4.4,2.35+.15*math.sin(i*pi/8)),glw,Bo,10)
for i in range(7):ball('gl',.03,(-2.1+i*.7,4.3,3.1),glw,Bo,10)
# Mum: teal scarf over the back, her handbag | me: sunflower-yellow scarf, programme, popcorn
def scarf(name,x,c,c2,parent):
    m=mat('sc'+c,c,.95,sheen=.5,bump=.9,scale=70,kind='knit')
    pth=spl([(.33,.62),(.325,.95),(.30,1.215),(.235,1.262),(.165,1.20),(.145,1.02),(.140,.80),(.128,.60),(.02,.545),(-.12,.555)],5)
    def f(u,v):
        q=v*(len(pth)-1);i=min(len(pth)-2,int(q));a,b=pth[i],pth[i+1];w=q-i;y,z=a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w;ww=.066+.016*math.sin(v*7+1);xx=(u-.5)*2*ww;return(x+xx+.022*math.sin(v*6),y-.016-.013*math.sin(u*19+v*4)-.007*math.sin(u*41+v*9),z+.010*math.sin(u*9+v*4))
    o=grid(name,f,40,110,m,parent,None,False);e=[o];w_=mat('fr'+c2,c2,.95)
    e.append(strands('fr',[[(x-.058+k*.0092,-.128,.560),(x-.058+k*.0095+.004*math.sin(k*2),-.170,.550),(x-.060+k*.0098,-.205,.530)] for k in range(14)],.0028,w_,parent));return e
MUMS=empty('mums',(-.29,0,0),Bo);scarf('sm',.155,'#0f8f96','#ffd45e',MUMS)
hb=empty('hb',(-.09,-.12,.535),MUMS);hb.rotation_euler=(0,0,.25);cushion('b',.235,.095,.165,mat('bagl','#e8a01e',.35,coat=.4,bump=.12,scale=130),hb,(0,0,.088),5);[tube('hh',[(-.07,s*.028,.155),(-.055,s*.030,.245),(.055,s*.030,.245),(.07,s*.028,.155)],.0060,mat('bagh','#8a4a14',.4,coat=.4),hb) for s in(-1,1)];box('cl',(.030,.012,.026),(0,-.050,.120),gld,hb,.003)
ME=empty('mes',(.29,0,0),Bo);scarf('sy',-.155,'#1f57c9','#ffffff',ME)
pc=empty('pc',(.11,-.13,.535),ME);bx=[];n_=4
for k in range(4):
    a=k*pi/2+pi/4;b=a+pi/2;r0,r1=.048,.066
    for j in range(5):
        u0,u1=j/5,(j+1)/5;P=lambda r,u,z:tuple((V((r*math.cos(a),r*math.sin(a),z)).lerp(V((r*math.cos(b),r*math.sin(b),z)),u)));mesh('s',[P(r0,u0,0),P(r0,u1,0),P(r1,u1,.15),P(r1,u0,.15)],[(0,1,2,3)],mat('pr','#d9142c',.6) if j%2==0 else mat('pw','#fff8ea',.6),pc,False)
random.seed(6);pcm=mat('popc','#fff0c0',.8,sss=.1,bump=.6,scale=120)
for k in range(46):a=random.uniform(0,6.28);r_=.050*random.random()**.5;ball('p',(random.uniform(.009,.013),)*3,(r_*math.cos(a),r_*math.sin(a),.150+.022*(1-(r_/.05)**2)+random.uniform(0,.008)),pcm,pc,8)
BK=area('bk',(20.2,-2.6,3.0),(20,0,.8),60,.8,'#ffe2b0');BF=area('bf',(18.2,-1.5,1.6),(20,.2,.8),14,1.0,'#ffb27a')
sp_=bpy.data.lights.new('spt','SPOT');sp_.energy=0;sp_.spot_size=.36;sp_.spot_blend=.5;sp_.shadow_soft_size=.04;sp_.color=lin('#fff0d8')[:3];SPT=bpy.data.objects.new('spt',sp_);col.objects.link(SPT);SPT.location=(20.9,-2.4,3.0);SPT.rotation_euler=(V((20.29,.05,.70))-V(SPT.location)).to_track_quat('-Z','Y').to_euler()
# ==== C phone on a striped tea towel with lemons (x=40)
CC=setcol('C');Co=empty('C',(40,0,0))
def rum(x,y,s,a=1):return a*(.012*nz.noise(V((x*9+s,y*7,s)))+.006*nz.noise(V((x*21,y*24+s,s+2))))
twm=img('towel','x_stripe.png',.95,False,3.2,3.2,.25);grid('tw',lambda u,v:(lambda x,y:(x,y,-.004-abs(rum(x,y,1))*(1 if max(abs(x)/.055,abs(y)/.095)>1.25 else .25)))((u-.5)*1.0,(v-.5)*1.0),150,150,twm,Co,lambda u,v:(u,v),False)
PC,SCR=phone(['chat1','chat2','lock0','lock'],Co)
lem=mat('lemonf','#ffd000',.38,coat=.35,bump=.25,scale=420);lfm=mat('lleaf','#2f8a2f',.4,coat=.4)
def lemon(x,y,rz,s=1):
    e=empty('lem',(x,y,.024*s),Co);e.rotation_euler=(0,.1,rz);e.scale=(s,)*3;ball('l',1,(0,0,0),lem,e,40,lambda d:(d[0]*.036+(.010*max(0,abs(d[0])-.86)/.14*(1 if d[0]>0 else -1)),d[1]*.0265,d[2]*.0265));return e
def leaf(x,y,rz,s=.05):o=mesh('lf',[(s*u,s*.42*w,.004+.012*math.sin(u*3)-.004*abs(w)) for u,w in((0,0),(.25,.7),(.55,.9),(.85,.45),(1.1,0),(.85,-.45),(.55,-.9),(.25,-.7))]+[(s*.5,0,.008)],[(i,(i+1)%8,8) for i in range(8)],lfm,Co);o.location=(x,y,.004);o.rotation_euler=(0,0,rz)
lemon(-.085,.070,.5);lemon(.088,.085,-.4,.95);lemon(.092,-.075,1.1,.9);leaf(-.075,.095,2.2);leaf(-.07,.10,1.3);leaf(.080,-.040,-.5);leaf(.075,.115,.9)
CK_=area('c1',(39.55,.40,.60),(40,0,0),4,.28,'#fff0d0');CF_=area('c2',(40.5,-.35,.5),(40,0,0),2,.4,'#e6eeff')
