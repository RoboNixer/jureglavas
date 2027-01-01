KEYS=["st"]+["k%d"%k for k in (0,5,10,16,22,28,34,40,46,50)]+["c1","c2"]
#LIGHT
F4=area('fill4',(0,0,1),(0,0,0),1,.5,'#ffffff')
def pinvert(o,f):   # push single vertices
    for v in o.data.vertices:v.co=f(v.co)
# ================================================================== A: our fridge (x=0). main shelf z=0, top shelf z=.315, lower z=-.30, open front y=0
CA=setcol('A');A_=empty('A');COB=mat('cob','#1746c8',.16,coat=.9);FRW=mat('frw','#cfeaf4',.28,coat=.4);FGS=glassm('fgs','#e6f7f7',1.0,.05);SHG=mat('shg','#dff0f4',.12,coat=1);B_(SHG,'Alpha').default_value=.62;RIM=mat('rim','#bfe0ee',.2,coat=.7)
TIL=imgmat('tiles',I('x_tiles.png'),0,.22);_N,_L=nodes(TIL);_t=next(n for n in _N if n.type=='TEX_IMAGE');_t.extension='REPEAT';_h=_N.new('ShaderNodeTexImage');_h.image=bpy.data.images.load(I('tiles_h.png'));_h.image.colorspace_settings.name='Non-Color';_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.6;_b.inputs['Distance'].default_value=.003;_L.new(_h.outputs[0],_b.inputs['Height']);_L.new(_b.outputs[0],B_(TIL,'Normal'))
grid('wall',lambda u,v:(-1.8+3.6*u,.55,-1.0+2.8*v),2,2,TIL,A_,lambda u,v:(3.6*u/.56,2.8*v/.56))
FI,FT,ZB,ZT=.29,.46,-.74,.66
for a in(-1,1):box('fo',(.045,.50,ZT-ZB+.10),(a*(FI+.0325),.25,(ZT+ZB)/2),COB,A_,.014);box('fi',(.010,.47,ZT-ZB),(a*(FI+.005),.235,(ZT+ZB)/2),FRW,A_,.002)
box('ft',(2*FI+.11,.50,.055),(0,.25,ZT+.0275),COB,A_,.014);box('ftt',(2*FI,.47,.01),(0,.235,ZT-.005),FRW,A_,0);box('fb',(2*FI+.11,.50,.055),(0,.25,ZB-.0275),COB,A_,.014);box('fbk',(2*FI,.01,ZT-ZB),(0,FT,(ZT+ZB)/2),FRW,A_,0);box('fbb',(2*FI,.45,.006),(0,.225,ZB+.004),FRW,A_,0)
for z in(-.50,-.08,.34):box('rib',(2*FI,.006,.010),(0,FT-.006,z),FRW,A_,.002)
LAM=emi('lam','#fff8ea',5);box('lam',(.16,.05,.012),(0,.20,ZT-.016),LAM,A_,.004)
for z in(0,.315,-.30,-.56):grid('sh',lambda u,v,z=z:(-FI+.002+(2*FI-.004)*u,.032+.428*v,z-.0005),2,2,SHG,A_);box('shr',(2*FI-.004,.012,.015),(0,.030,z-.0050),RIM,A_,.003)
DR=empty('DR',(-FI-.055,-.004,0),A_);_dw=2*FI+.11;box('do',(_dw,.055,ZT-ZB+.11),(_dw/2,-.0275,(ZT+ZB)/2),COB,DR,.022);box('di',(_dw-.09,.02,ZT-ZB-.02),(_dw/2,.010,(ZT+ZB)/2),FRW,DR,.006)
for z in(-.62,-.22,.20):box('dr',(_dw-.11,.075,.05),(_dw/2,.055,z),FGS,DR,0);box('drr',(_dw-.11,.006,.055),(_dw/2,.092,z),RIM,DR,.002)
tube('hd',[(_dw-.07,-.055,.28),(_dw-.07,-.100,.26),(_dw-.07,-.105,.10),(_dw-.07,-.100,-.06),(_dw-.07,-.055,-.08)],.011,chrome,DR)
def pinned(png,w,h,loc,rz=0,c='#ffd21a'):q=grid('pn',lambda u,v:((u-.5)*w,-.003*(1-v)*math.sin(pi*u)-.0015,(v-1)*h),10,10,img('m_'+png,png,.8),DR);q.location=loc;q.rotation_euler=(0,rz,0);ball('mg',(.012,.008,.012),(loc[0],loc[1]-.005,loc[2]-.012),mat('mg'+c,c,.2,coat=.8),DR,20)
pinned('x_draw.png',.21,.163,(.20,-.058,.46),.05);pinned('x_cal.png',.17,.209,(.43,-.058,.50),-.03,'#ff4e7a')
# ---- food
GLS=glassm('jgl','#f2fffb',1.1,.04)
def jar(x,y,z,c,r=.036,h=.085,par=None,lid='x_ging.png'):
    e=empty('jar',(x,y,z),par or A_);lathe('jc',[(0,.004),(r-.003,.004),(r-.003,h*.86),(0,h*.87)],mat('ju'+c,c,.25,sss=.1,coat=.3),(0,0,0),e,32);lathe('jg',spl([(0,0),(r,0),(r,h),(r*.9,h+.008)],3),GLS,(0,0,0),e,40)
    grid('jl',lambda u,v:((r*1.04+(.0 if v<.6 else (v-.6)*.018*(1+.5*math.sin(2*pi*u*9))))*math.cos(2*pi*u)*min(1,v/.45),(r*1.04+(.0 if v<.6 else (v-.6)*.018*(1+.5*math.sin(2*pi*u*9))))*math.sin(2*pi*u)*min(1,v/.45),h+.016-.024*max(0,(v-.45)/.55)),72,12,img('ging',lid,.9,sx=1.4,sy=.6),e);return e
def tin(png,x,y,z,r=.037,h=.108,par=None,rz=0):
    e=empty('tin',(x,y,z),par or A_);e.rotation_euler=(0,0,rz);m=img('t_'+png,png,.32);B_(m,'Coat Weight').default_value=.4;grid('tw',lambda u,v:(r*math.cos(2*pi*u),r*math.sin(2*pi*u),.005+(h-.010)*v),64,1,m,e,lambda u,v:(u+.0,v),False);tn=mat('tinm','#c9ccd2',.22,metal=1)
    lathe('tt',[(0,h-.004),(r-.005,h-.004),(r-.003,h),(r+.0012,h),(r+.0012,h-.005)],tn,(0,0,0),e,48);lathe('tb',[(r+.0012,.005),(r+.0012,0),(0,0)],tn,(0,0,0),e,48);return e
def carton(x,y,z,png,w=.082,h=.17,par=None,rz=0):
    e=empty('ct',(x,y,z),par or A_);e.rotation_euler=(0,0,rz);box('mk',(w,w,h),(0,0,h/2),mat('mkw','#eef8ff',.4),e,.002);q=quad('mq',w*.99,h*.99,img('m_'+png,png,.4),e);q.location=(0,-w/2-.0012,.001);mesh('mt',[(-w/2,-w/2,h),(w/2,-w/2,h),(w/2,w/2,h),(-w/2,w/2,h),(-w/2,0,h+.035),(w/2,0,h+.035),(-w/2,0,h+.052),(w/2,0,h+.052)],[(0,1,5,4),(3,2,5,4),(0,4,3),(1,2,5),(4,5,7,6)],mat('mkb','#1b62d8',.4),e,False);return e
def pack(x,y,z,png,w,h,d,par=None,rz=0,c='#ffb02e'):
    e=empty('pk',(x,y,z),par or A_);e.rotation_euler=(0,0,rz);box('pb',(w,d,h),(0,0,h/2),mat('pk'+c,c,.4,coat=.3),e,.004);q=quad('pq',w*.98,h*.96,img('m_'+png,png,.4),e);q.location=(0,-d/2-.0012,h*.02);return e
def fruit(x,y,z,c,r,par=None,sq=.9,st=None):
    o=ball('fr',(r,r,r*sq),(x,y,z+r*sq),fine(mat('fr'+c,c,.3,sss=.08,coat=.4),.12,160,.0006),par or A_,32,lambda d:(d[0]*r,d[1]*r,d[2]*r*sq-.28*r*math.exp(-(d[0]**2+d[1]**2)/.06)*(d[2]>0)))
    if st:
        for k in range(5):a=k*2*pi/5;tube('st',[(x,y,z+r*2*sq-.012),(x+.007*math.cos(a),y+.007*math.sin(a),z+r*2*sq-.008),(x+.016*math.cos(a),y+.016*math.sin(a),z+r*2*sq-.010)],.0022,mat('stm',st,.5),par or A_,[1.2,1,.3])
    return o
BEA=tin('x_beans.png',.205,.090,0,rz=-pi/2);BEA0=V(BEA.location)
carton(-.235,.33,0,'x_milk.png',rz=.10);pack(-.10,.37,0,'x_cheese.png',.15,.085,.07);jar(.04,.37,0,'#c8102e');jar(.125,.36,0,'#f08a10');tin('x_soup.png',.23,.33,0,rz=-pi/2+.3)
EGB=box('egb',(.20,.11,.03),(-.03,.37,.100),mat('egbx','#8fa9b4',.95,bump=.6,scale=160),A_,.008);[ball('eg',(.021,.021,.027),(-.105+.05*(i%4),.345+.05*(i//4),.128),mat('egg','#e9b88c',.5,sss=.1),A_,24) for i in range(8)]
for k,(x,y,c) in enumerate(((.235,.20,'#ff7ab5'),(.165,.22,'#8a4ae0'))):lathe('yo',[(0,0),(.024,0),(.031,.062),(.033,.064),(.033,.067),(0,.0675)],mat('yo'+c,c,.3,coat=.5),(x,y,0),A_,36)
# top shelf
jar(-.22,.36,.315,'#7a1f5a',.040,.10);carton(-.11,.38,.315,'x_milk.png',.07,.14);tin('x_peas.png',.0,.37,.315,rz=-pi/2);pack(.17,.38,.315,'x_cheese.png',.19,.10,.07)
# lower shelf
for x,y,c,r,sq,s_ in((-.22,.10,'#e0281c',.036,.86,'#3c8a2a'),(-.225,.19,'#e0281c',.034,.86,'#3c8a2a'),(.215,.10,'#ff8a10',.037,.95,None),(.225,.20,'#ff8a10',.036,.95,None),(-.13,.33,'#ffc81a',.045,1.05,'#3c8a2a'),(.13,.34,'#d81e2c',.045,1.05,'#3c8a2a')):fruit(x,y,-.30,c,r,None,sq,s_)
for k in range(5):o=tube('car',[(-.20+.045*k,.06,-.535),(-.19+.045*k,.14,-.535),(-.185+.045*k,.26,-.532)],.018,mat('carr','#ff7a14',.5,bump=.3,scale=90),A_,[.25,.85,1.1])
jar(.16,.30,-.56,'#2f8f3a',.045,.12);jar(.23,.16,-.56,'#f0c020',.04,.09)
# ---- lettuce with a bite in it
def lettuce(parent,loc,R=.098,bite=None):
    e=empty('let',loc,parent);r_=random.Random(5);BS=bite or [];G=[mat('le%d'%i,c,.45,sss=.12,coat=.25,bump=.5,scale=70) for i,c in enumerate(('#3d9a24','#62bb32','#8fd04a'))];PAL=mat('lepal','#d2ec7e',.45,sss=.2,coat=.3,bump=.6,scale=130)
    ins=lambda p:any((p-c).length<q for c,q in BS)
    BC=sum((c for c,_ in BS),V((0,0,0)))/max(1,len(BS))
    def carve(p):
        n=0
        if (p-BC).length>.075:return p,0
        while ins(p) and n<80:p=p*.972+V((0,.0004,0));n+=1
        return p,n
    def add(f,nu,nv,m):
        pts=[];mk=[]
        for j in range(nv+1):
            for i in range(nu+1):p,n=carve(V(f(i/nu,j/nv)));pts.append(p);mk.append(n>0)
        o=mesh('lf',[tuple(p) for p in pts],[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],m,e);o.data.materials.append(PAL)
        for p in o.data.polygons:
            if any(mk[v] for v in p.vertices):p.material_index=1
    add(lambda u,v:tuple(V((math.sin(pi*v)*math.cos(2*pi*u),math.sin(pi*v)*math.sin(2*pi*u),-math.cos(pi*v)))*R*.905*(1+.03*math.sin(u*40)*math.sin(pi*v))),220,130,G[2])
    for k in range(13):
        a0=k*2.399;tl=.15+.06*(k%4);rr=R*(.90+.018*(k%6)+.008*(k//6));w=1.25+.2*r_.random();ph=r_.random()*6
        def f(u,v):
            a=a0+(u-.5)*2*w*math.sin(pi*(.12+.80*v))**.6;z=-1+1.93*v+.0;q=math.sqrt(max(0,1-min(1,abs(z))**2.0)) if z<.72 else math.sqrt(1-.72**2)-(z-.72)*.2;ed=max(abs(u-.5)*2,v)**7;ru=1+.10*ed*math.sin(u*46+v*30+ph)+.035*math.sin(u*17+ph)*v+.10*ed+.018*math.exp(-((u-.5)/.03)**2)
            return(rr*q*math.cos(a)*ru,rr*q*math.sin(a)*ru,rr*z*(1+.06*ed*math.sin(u*38+ph)))
        add(f,230,140,G[k%2] )
    return e
_bc=V((.022,-.088,.030));LT0=lettuce(A_,(-.01,.150,-.208),.098);LET=lettuce(A_,(-.01,.150,-.208),.098,[(_bc+V(d),q) for d,q in(((0,0,0),.043),((-.030,.004,.010),.021),((-.020,.002,-.026),.020),((.012,-.002,-.032),.020),((.034,.004,-.012),.020),((.030,.004,.020),.021),((.004,0,.032),.021))])
# ---- butter: clean and with footprints
DSH=empty('DSH',(-.205,.085,0),A_);_ch=mat('dch','#f6fbff',.12,coat=1);box('ds',(.158,.098,.010),(0,0,.005),_ch,DSH,.006);box('dsr',(.150,.090,.003),(0,0,.0112),mat('dcb','#1f6fe0',.15,coat=1),DSH,.002)
BX,BY,BZ=.128,.072,.046
def prints():
    n,m=384,216;x=np.linspace(-BX/2,BX/2,n);y=np.linspace(-BY/2,BY/2,m);X,Y=np.meshgrid(x,y);H=np.zeros_like(X);R=np.random.default_rng(2)
    for k in range(5):
        for s_ in(-1,1):
            cx=-.052+.0262*k+(.0131 if s_>0 else 0);cy=s_*.0165+.0016*math.sin(k*1.7)
            u,v=(X-cx)/.0062,(Y-cy)/.0060;d=np.sqrt(u*u+v*v);H=np.minimum(H,-.0060*np.clip(1.3-d,0,.5)/.5);H=np.where(H<-.0002,H,np.maximum(H,.0022*np.exp(-((d-1.5)/.25)**2)))
            for q in range(4):u,v=(X-cx-.0092-.0009*(1.5-abs(q-1.5)))/.0024,(Y-cy-(q-1.5)*.0036)/.0011;H=np.minimum(H,-.0050*np.clip(1.3-np.sqrt(u*u+v*v),0,.5)/.5)
    H+=.0016*np.exp(-(Y/.0035)**2)*0-.0011*np.exp(-(Y/.0030)**2)*(.6+.4*np.sin(X*260));return X,Y,cv2.GaussianBlur(H,(0,0),1.1)
BUM=mat('but','#ffd84a',.30,sss=.35,coat=.35);B_(BUM,'Subsurface Scale').default_value=.006;fine(BUM,.25,260,.0006)
BUP=BUM.copy();BUP.name='butp';_N,_L=nodes(BUP);_a=_N.new('ShaderNodeVertexColor');_a.layer_name='C';_q=_N.new('ShaderNodeMix');_q.data_type='RGBA';_q.blend_type='MULTIPLY';_q.inputs[0].default_value=1;_q.inputs[6].default_value=lin('#ffd84a');_L.new(_a.outputs[0],_q.inputs[7]);_L.new(_q.outputs[2],B_(BUP,'Base Color'))
_X,_Y,_H=prints();_n,_m=_X.shape[1],_X.shape[0]
BU1=mesh('bu1',np.stack([_X,_Y,.0125+BZ+_H],-1).reshape(-1,3).tolist(),[(j*_n+i,j*_n+i+1,(j+1)*_n+i+1,(j+1)*_n+i) for j in range(_m-1) for i in range(_n-1)],BUP,DSH);_at=BU1.data.color_attributes.new('C','FLOAT_COLOR','POINT');_k=np.clip(1+_H/.0042,0,1).reshape(-1);_at.data.foreach_set('color',np.stack([.42+.58*_k,.20+.80*_k,.10+.90*_k,_k*0+1],-1).reshape(-1).astype('f4'));box('bub',(BX,BY,BZ-.008),(0,0,.0125+BZ/2-.004),BUM,DSH,.0);[box('bur',(BX,.0012,.0067),(0,a*(BY/2-.0006),.0125+BZ-.00465),BUM,DSH,0) for a in(-1,1)];[box('bur',(.0012,BY-.0030,.0067),(a*(BX/2-.0006),0,.0125+BZ-.00465),BUM,DSH,0) for a in(-1,1)]
BU0=box('bu0',(BX+.0006,BY+.0006,BZ+.0016),(0,0,.0125+BZ/2),BUM,DSH,.004)
# ---- strawberries
SBM=mat('sbm','#e01428',.18,sss=.15,coat=.8);_N,_L=nodes(SBM);_tc=_N.new('ShaderNodeTexCoord');_v=_N.new('ShaderNodeTexVoronoi');_v.inputs['Scale'].default_value=210;_r=_N.new('ShaderNodeValToRGB');_r.color_ramp.elements[0].color=lin('#ffd85a');_r.color_ramp.elements[0].position=.16;_r.color_ramp.elements[1].color=lin('#e01428');_r.color_ramp.elements[1].position=.24;_L.new(_tc.outputs['Object'],_v.inputs['Vector']);_L.new(_v.outputs['Distance'],_r.inputs[0]);_L.new(_r.outputs[0],B_(SBM,'Base Color'));_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.7;_b.inputs['Distance'].default_value=.0008;_L.new(_v.outputs['Distance'],_b.inputs['Height']);_L.new(_b.outputs[0],B_(SBM,'Normal'))
LGR=mat('lgr','#3f9a2a',.5,sss=.1)
def straw(parent,loc,rot=(0,0,0),k=1.0,fl=1,eaten=0):   # tip down, stalk up, origin = the middle
    e=empty('str',loc,parent);e.rotation_euler=rot;e.scale=(k,)*3
    if not eaten:lathe('sb',spl([(0,-.021),(.006,-.018),(.0135,-.004),(.0165,.006),(.0150,.013),(.006,.0150),(0,.0145)],5),SBM,(0,0,0),e,36)
    else:lathe('sb',spl([(0,.007),(.009,.0075),(.0125,.0105),(.0125,.013),(.006,.0150),(0,.0145)],4),mat('sbw','#ffb0a0',.4,sss=.2,coat=.5),(0,0,0),e,30)
    for q in range(7):a=q*2*pi/7;mesh('sl',[(.002*math.cos(a+1.5),.002*math.sin(a+1.5),.0150),(.008*math.cos(a)+.0032*math.cos(a+1.5),.008*math.sin(a)+.0032*math.sin(a+1.5),.0178),(.0165*math.cos(a),.0165*math.sin(a),.0140),(.008*math.cos(a)-.0032*math.cos(a+1.5),.008*math.sin(a)-.0032*math.sin(a+1.5),.0178)],[(0,1,2,3)],LGR,e)
    tube('ss',[(0,0,.015),(.001,0,.021),(.004,0,.026)],.0011,LGR,e);return e
TPS=empty('TPS',(0,0,0),A_)   # what stands on the top shelf after he moved in
PUN=empty('PUN',(.185,.115,.345),TPS);PUN.rotation_euler=(0,-1.25,.35);_pm=mat('pun','#2f86e0',.4,coat=.3)
for s_,l_ in(((.10,.075,.002),(0,0,-.027)),((.002,.075,.055),(-.05,0,0)),((.002,.075,.055),(.05,0,0)),((.10,.002,.055),(0,-.0375,0)),((.10,.002,.055),(0,.0375,0))):box('pu',s_,l_,_pm,PUN,0)
for x,y,rx,rz,k,ea in((.118,.060,1.5,.5,1.0,1),(.150,.040,1.2,2.2,.95,1),(.062,.040,1.7,1.0,1.1,0),(.215,.050,1.4,3.5,1.05,0),(-.135,.060,1.5,.2,1.0,1),(-.175,.110,1.3,1.6,1.05,0),(.170,.085,1.55,-.6,1,0)):straw(TPS,(x,y,.315+.0145*k),(rx,0,rz),k,1,ea)
def leafsheet(parent,loc,w,l,rot,seed=1,col_='#62bb32'):   # one lettuce leaf lying about
    def f(u,v):
        x=(u-.5)*w*(math.sin(pi*(.06+.90*v))**.6);ed=max(abs(u-.5)*2,abs(2*v-1))**4;return(x,(v-.5)*l,.010*ed*math.sin(u*30+seed)+.008*ed*math.cos(v*34+seed)+.006*math.exp(-((u-.5)/.05)**2)-.9*(x/w)**2*w*.35)
    o=grid('lsh',f,60,60,mat('le1',col_),parent);o.location=loc;o.rotation_euler=rot;return o
BLK=leafsheet(TPS,(-.045,.155,.395),.165,.155,(-.10,0,.15),2);leafsheet(TPS,(-.20,.055,.325),.07,.09,(0,0,1.0),3)
CKM=mat('cuke','#1f7a2c',.34,coat=.5);_N,_L=nodes(CKM);_tc=_N.new('ShaderNodeTexCoord');_mp=_N.new('ShaderNodeMapping');_mp.inputs['Scale'].default_value=(1,1,.035);_t=_N.new('ShaderNodeTexNoise');_t.inputs['Scale'].default_value=150;_L.new(_tc.outputs['Object'],_mp.inputs['Vector']);_L.new(_mp.outputs[0],_t.inputs['Vector']);_r=_N.new('ShaderNodeValToRGB');_r.color_ramp.elements[0].color=lin('#17661f');_r.color_ramp.elements[0].position=.46;_r.color_ramp.elements[1].color=lin('#3f8f33');_r.color_ramp.elements[1].position=.66;_L.new(_t.outputs[0],_r.inputs[0]);_L.new(_r.outputs[0],B_(CKM,'Base Color'));_v=_N.new('ShaderNodeTexVoronoi');_v.inputs['Scale'].default_value=85;_L.new(_tc.outputs['Object'],_v.inputs['Vector']);_b=_N.new('ShaderNodeBump');_b.invert=True;_b.inputs['Strength'].default_value=.6;_b.inputs['Distance'].default_value=.0025;_L.new(_v.outputs['Distance'],_b.inputs['Height']);_L.new(_b.outputs[0],B_(CKM,'Normal'))
CUK=tube('cuk',[(-.146,-.022,.030),(-.156,-.026,.120),(-.170,-.026,.245),(-.182,-.020,.325),(-.190,-.012,.372)],.0200,CKM,A_,[.80,1,1,1,.72],12)
CUP_=[]
for k in range(11):   # butter footprints all the way up
    u=.10+.074*k;p=V((-.146,-.024,.030)).lerp(V((-.190,-.016,.372)),u);o=ball('bp',(.0052,.0022,.0042),tuple(p+V((.0085*(-1)**k,-.0235,0))),BUM,A_,12);CUP_.append(o)
# ---- his box: travels with him
CZ_=col;col=CZ;BOX=empty('BOX',(0,.135,0));BW,BD,BH=.250,.215,.082;CRD=mat('crd','#c8945a',.9);_fm=img('boxm','x_box.png',.9)
def side(n,f,m):o=grid(n,f,24,6,m,BOX,None,False);o.modifiers.new('s','SOLIDIFY').thickness=.0035;return o
side('bf',lambda u,v:((u-.5)*BW,-BD/2-.0015*math.sin(pi*u),BH*v),_fm);side('bb',lambda u,v:((.5-u)*BW,BD/2,BH*v),CRD)
for a in(-1,1):side('bs',lambda u,v:(a*(BW/2-.0005),(u-.5)*(BD-.0085)*a,(BH-.0006)*v),CRD)
box('bt',(BW,BD,.003),(0,0,.0015),CRD,BOX,0)
NOT=grid('not',lambda u,v:((u-.5)*.068,-.010*(1-v)**2.2-.0005,(v-1)*.068),8,14,img('notm','x_note.png',.85),BOX);NOT.location=(.078,-BD/2-.0045,BH-.004);NOT.rotation_euler=(0,.07,0)
_R=np.random.default_rng(8);n_=3400;_x=_R.uniform(-BW/2+.006,BW/2-.006,n_);_y=_R.uniform(-BD/2+.006,BD/2-.006,n_);_ed=np.maximum(np.abs(_x)/(BW/2),np.abs(_y)/(BD/2));_z=.034+.030*_ed**2+_R.uniform(-.010,.006,n_);_a=_R.uniform(0,6.28,n_);_L=_R.uniform(.018,.055,n_);_t=_R.normal(0,.22,n_)
_X=np.stack([np.stack([np.clip(_x+np.cos(_a)*_L*q,-BW/2+.004,BW/2-.004),np.clip(_y+np.sin(_a)*_L*q,-BD/2+.004,BD/2-.004),_z+_t*_L*q+.006*np.sin((q+.5)*3)],-1) for q in(-.5,-.17,.17,.5)],1)
STR=[]
for i,c in enumerate(('#f2cf74','#dba843','#fbe6a4')):k=_R.integers(0,3,n_)==i;STR.append(strandsob(_X[k],[.0011,.0011,.0011,.0009],mat('straw%d'%i,c,.6,sss=.1),BOX))
col=CZ_
def boxat(loc,rz=0,on=True,straw_=True):
    BOX.location=loc;BOX.rotation_euler=(0,0,rz);tree(BOX,on)
def inbox(loc,rz=0,**k):   # Clive in his box
    boxat(loc,rz);p=V(loc)+Matrix.Rotation(rz,3,'Z')@V((0,.012,.042));kw=dict(ext=.62,nod=.02,lid=1,lift=-.001);kw.update(k);CL.pose(tuple(p),rz,**kw)
def clive(on=True,cap=True):
    tree(CL.e,on)
    for o in CL.e.children_recursive:
        if o.type=='CURVES':o.hide_render=not on
    if not cap or not on:
        for o in [CAP]+list(CAP.children_recursive):
            if o.type!='EMPTY':o.hide_render=True
# ---- hands
def hand(parent,kind,skinc,sl,cu,side=1):   # comes from +x (side=1) pointing to -x. origin = finger tip ('point') or the axis of the tin ('grip')
    e=empty('hand',(0,0,0),parent);g=empty('hg',(0,0,0),e);g.scale=(side*(.80 if kind=='point' else 1),)+((.80 if kind=='point' else 1),)*2;sk=fine(mat('hs'+skinc,skinc,.5,sss=.18),.25,500,.0004);B_(sk,'Subsurface Scale').default_value=.006
    if kind=='point':
        C=[((.0,0,0),(.030,0,.002),.0068,.0078),((.030,0,.002),(.062,.001,.004),.0078,.0092)]
        for k in range(3):z=-.016-.0155*k;C+=[((.066,0,z+.006),(.040,-.006,z),.0090,.0080),((.040,-.006,z),(.046,-.022,z-.001),.0080,.0072),((.046,-.022,z-.001),(.062,-.022,z),.0072,.0070)]
        C+=[((.068,0,-.004),(.105,0,-.014),.0120,.0190),((.070,0,-.040),(.108,0,-.026),.0110,.0180),((.084,-.010,-.022),(.100,-.004,-.022),.014,.016),((.096,-.012,.0),(.066,-.022,.010),.0100,.0082),((.066,-.022,.010),(.046,-.020,.012),.0082,.0068),((.105,0,-.020),(.150,0,-.022),.0195,.0200)]
        ax=.135;zz=-.021;nail=(-.001,-.0052,.0012)
    else:
        C=[]
        for k in range(4):z=.020-.018*k;C+=[((.050,-.014,z),(.022,-.046,z),.0095,.0090),((.022,-.046,z),(-.012,-.047,z+.001),.0088,.0080),((-.012,-.047,z+.001),(-.034,-.034,z+.001),.0078,.0066)]
        C+=[((.060,-.008,.016),(.085,.004,-.006),.015,.020),((.060,-.008,-.032),(.085,.004,-.010),.015,.020),((.050,.030,.018),(.082,.010,.004),.0095,.014),((.050,.030,.018),(.020,.046,.026),.0095,.0080),((.085,.004,-.008),(.135,.006,-.010),.0195,.0195)];ax=.120;zz=-.010;nail=None
    sdfmesh('hn',C,.0030,sk,g,.0021);m,mb=knitm('ks'+sl,c=sl),knitm('kc'+cu,c=cu)
    kuv(grid('sv',lambda u,v:(ax+.012+.42*v,(.026+.020*v)*math.cos(2*pi*u),zz+(.027+.020*v)*math.sin(2*pi*u)),40,24,m,g),4,8);kuv(grid('cu',lambda u,v:(ax+.004+.022*v,(.0275+.003*math.sin(pi*v))*math.cos(2*pi*u),zz+(.0285+.003*math.sin(pi*v))*math.sin(2*pi*u)),40,8,mb,g),4,.5);return e
HME=hand(A_,'point','#eab08a','#ffb400','#fff4e0',1);HIM=hand(A_,'point','#c98a60','#8a3ad0','#ffd0f0',-1);HGR=hand(A_,'grip','#c98a60','#8a3ad0','#ffd0f0',1)
# ---- thermometer on the wall of the fridge
TH_=empty('TH',(.0,.446,.20),A_);lathe('td',[(.0,0),(.050,0),(.055,.004),(.055,.014),(.050,.016)],chrome,(0,0,0),TH_,56).rotation_euler=(pi/2,0,0);q=mesh('tq',[(.050*math.cos(2*pi*k/48),-.0125,.050*math.sin(2*pi*k/48)) for k in range(48)],[tuple(range(48))],img('dial','x_dial.png',.35),TH_,False);uv=q.data.uv_layers.new()
for l in q.data.loops:a=2*pi*l.vertex_index/48;uv.data[l.index].uv=(.5+.5*math.cos(a),.5+.5*math.sin(a))
NDL=empty('ndl',(0,-.0145,0),TH_);tube('nd',[(.010,0,0),(-.010,0,0),(-.034,0,0)],.0014,mat('ndr','#e0182d',.3,coat=.6),NDL,[1.3,1.3,.5]);ball('nc',(.004,.003,.004),(0,0,0),blk,NDL,16)
FLI=area('fli',(0,.20,ZT-.03),(0,.20,-1),1,.34,'#fff6e6');FLV=area('flv',(0,-.03,.0),(0,1,.0),1,.5,'#f2f8ff');FLV.data.shape='RECTANGLE';FLV.data.size=.5;FLV.data.size_y=1.2
def inside(k=1,room=1):   # k = the fridge light, room = the kitchen behind us
    FLI.data.energy=6.0*k;FLV.data.energy=2.6*k;FLI.hide_render=FLV.hide_render=k<=.01;LAM.node_tree.nodes  # lamp
    next(n for n in LAM.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength'].default_value=6*k+.02
    world('#aebfe8',.20*room+.012)
# ================================================================== W (x=40): lots of owners do. six fridges
CW=setcol('W');W_=empty('W',(40,0,0))
def dup(e,parent,loc,k=1,rz=0,skip=()):
    n=empty('dup',loc,parent);n.scale=(k,)*3;n.rotation_euler=(0,0,rz)
    def go(a,b):
        for c in a.children:
            if c in skip or c.name.startswith(('fl','cw')) and e is CL.e:continue
            o=c.copy();col.objects.link(o);o.parent=b;o.hide_render=False;go(c,o)
    go(e,n);return n
WPOSE=dict(ext=.62,nod=.02,lid=1,lift=-.001)
CL.pose((0,0,0),0,**WPOSE);bpy.context.view_layer.update();WC=[]
for i,(c,h1,h2,h3) in enumerate((('#ff5a3c','#1b62d8','#fff4e0','#ffd21a'),('#ffc21a','#19a08c','#fff4e0','#ff8fbf'),('#12a594','#ff8fbf','#ffffff','#e8203a'),('#ff7ab5','#ffb400','#fff4e0','#1b62d8'),('#1746c8','#e8203a','#fff4e0','#ffffff'),('#8a4ae0','#4cb52e','#fff4e0','#ff7a1a'))):
    x,z=(-.232,.232)[i%2],(.37,0,-.37)[i//2];e=empty('mf',(x,0,z),W_);m=mat('mf'+c,c,.18,coat=.9);w,h,d=.44,.345,.36
    for a in(-1,1):box('ms',(.030,d,h),(a*(w/2-.015),d/2,h/2),m,e,.010);box('msi',(.006,d-.02,h-.05),(a*(w/2-.032),d/2,h/2),FRW,e,0)
    box('mt',(w,d,.030),(0,d/2,h-.015),m,e,.010);box('mb',(w,d,.030),(0,d/2,.015),m,e,.010);box('mk',(w-.05,.01,h-.05),(0,d-.01,h/2),FRW,e,0);box('mr',(w-.06,.10,.010),(0,.30,.200),SHG,e,0)
    b=dup(BOX,e,(0,.135,.030),.98,(-.06,.05,.03,-.05,.0,.06)[i],[]);o=dup(CL.e,e,(0,.135,.070),1.14,(-.06,.05,.03,-.05,.0,.06)[i],[CAP]);H_=next(q for q in o.children if q.name.startswith('chd'))
    CP=capm(H_,h1,h2,h3,'W%d'%i);WC.append(o)
    for q in b.children_recursive:
        if q.name.startswith(('bf','not')):
            if q.name.startswith('bf'):q.data=q.data.copy();q.data.materials[0]=CRD
            else:q.hide_render=True
    [(lambda:tin('x_soup.png',-.13,.30,.206,.03,.085,e,-pi/2),lambda:jar(.11,.30,.206,'#f08a10',.03,.07,e),lambda:tin('x_peas.png',.12,.30,.206,.03,.085,e,-pi/2),lambda:jar(-.12,.30,.206,'#c8102e',.03,.07,e),lambda:pack(.08,.30,.206,'x_cheese.png',.14,.08,.05,e),lambda:jar(-.10,.30,.206,'#2f8f3a',.03,.07,e))[i]() for _ in(0,)]
    la=area('ml',(0,.10,h-.05),(0,.16,0),1.5,.20,'#fff6e6');la.parent=e;lb=area('ml2',(0,-.02,h*.55),(0,1,h*.3),1.1,.34,'#f2f8ff');lb.parent=e
grid('ww',lambda u,v:(-1.8+3.6*u,.38,-1.2+3.2*v),2,2,TIL,W_,lambda u,v:(3.6*u/.56,3.2*v/.56))
# ================================================================== P (x=60): the kitchen table from above
CP_=setcol('P');CP=CP_;P_E=empty('P',(60,0,0));_tb=wood_('tabl','#e8b06a',1.5,.42,.35);grid('tp',lambda u,v:(-1+2*u,-1+2*v,0),2,2,_tb,P_E)
RUN=grid('tw',lambda u,v:((u-.5)*.50,(v-.5)*.95,.0016+.0009*math.sin(u*9+v*4)),40,60,img('twm','x_towel.png',.95,sx=3.2,sy=6.1,sheen=.3),P_E);RUN.rotation_euler=(0,0,.05)
PH,SC=phone(KEYS+['l0','l1'],P_E);PG,SG=phone(['g0','g1'],P_E);box('gc',(.088,.170,.006),(0,0,.0032),mat('gcase','#ff6aa8',.5,bump=.5,scale=200),PG,.003)
PS=[straw(P_E,(.085,-.090,.0145),(1.5,0,.5)),straw(P_E,(-.095,.115,.0145),(1.4,0,2.2),.9)]
# ================================================================== H (x=80): the first of March. a warm bath
CH=setcol('H');H_E=empty('H',(80,0,0));grid('ht',lambda u,v:(-1.2+2.4*u,-2.2+3.2*v,-.022),2,2,_tb,H_E);grid('hw',lambda u,v:(-1.6+3.2*u,1.0,-.9+2.8*v),2,2,TIL,H_E,lambda u,v:(3.2*u/.56,2.8*v/.56))
YEL=mat('yelb','#fdfaf2',.16,coat=.9);o=lathe('bas',spl([(0,-.018),(.120,-.018),(.150,-.010),(.180,.045),(.190,.062),(.196,.066),(.192,.060),(.182,.056),(.150,.002),(.120,-.008),(0,-.008)],5),YEL,(0,0,0),H_E,80);o.scale=(1,.92,1);tube('bar',[(.194*math.cos(k*pi/20),.194*.92*math.sin(k*pi/20),.064) for k in range(40)],.0042,mat('barw','#1746c8',.2,coat=.8),H_E,cyc=True)
WTM=wmat('bw','#c4ecff',.55);WAT=grid('wat',lambda u,v:(.172*v*math.cos(2*pi*u),.158*v*math.sin(2*pi*u),0),96,50,WTM,H_E);_wc=np.zeros(97*51*3,'f4');WAT.data.vertices.foreach_get('co',_wc);_wc=_wc.reshape(-1,3).copy()
def water(t,z=.030):
    c=_wc.copy();x,y=c[:,0],c[:,1];r=np.hypot(x,y+.05);c[:,2]=z+.0011*np.sin(r*210-t*7)*np.exp(-r*7)+.0005*np.sin(x*80+t*2.1)+.0004*np.sin(y*95-t*1.6);WAT.data.vertices.foreach_set('co',c.reshape(-1));WAT.data.update()
skin=mat('gskin','#f0bd98',.5,sss=.2);prl=mat('prl','#fff6ea',.12,coat=1)
#HEAD
GRP,GRH=head(H_E,(-.185,-.43,.255),'#c9c6d2','#ffffff','bun');GSH=cush('gsh',.42,.20,.34,(-.205,-.43,-.035),(0,0,0),.09,mat('gcd','#12a594',.9,sheen=.6,bump=.5,scale=300),H_E,.004)
GHA=hand(H_E,'point','#f0bd98','#12a594','#fff4e0',1);GSB=straw(GHA,(-.008,-.003,-.012),(.3,1.9,0),1.05)
DAF=empty('daf',(.26,.34,-.022),H_E);lathe('dv',spl([(0,0),(.040,0),(.052,.05),(.040,.11),(.046,.14),(.043,.14),(.036,.11),(0,.02)],4),COB,(0,0,0),DAF,40)
for k in range(7):
    a=k*2.4;x,y,z=.075*math.cos(a)*(k%3+1)/3*1.2,.05*math.sin(a),.25+.035*(k%3);tube('ds',[(0,0,.10),(x*.5,y*.5,.20),(x,y,z)],.0035,LGR,DAF);f=empty('df',(x,y-.008,z),DAF);f.rotation_euler=(.15*math.sin(k),0,.35*math.cos(k*2));dm=mat('dafy','#ffd21a',.5,sss=.2)
    for q in range(6):b=q*pi/3+.2;mesh('dp',[(0,0,0),(.016*math.cos(b+.35),-.002,.016*math.sin(b+.35)),(.036*math.cos(b),.003,.036*math.sin(b)),(.016*math.cos(b-.35),-.002,.016*math.sin(b-.35))],[(0,1,2,3)],dm,f)
    lathe('dc',[(.006,0),(.010,.010),(.014,.020)],mat('dafo','#ff9a14',.5,sss=.2),(0,0,0),f,20).rotation_euler=(pi/2,0,0)
TWL=cush('twl',.17,.15,.05,(-.27,.10,.006),(0,0,.3),.05,mat('twl','#ff8fbf',.98,sheen=.8,bump=.9,scale=160),H_E,.005)
CP=CP_
