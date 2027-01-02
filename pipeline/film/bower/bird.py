# ================================================================== THE BOWERBIRD (satin bowerbird, real size ~30 cm). Origin = between his feet, he looks to -y, z up. Metres.
def feamat(n,gloss,rim=None,metal=0,rough=.52,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N,L=nodes(m);b=next(q for q in N if q.type=='BSDF_PRINCIPLED');t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(I('barb.png'),check_existing=True);t.image.colorspace_settings.name='Non-Color';a=N.new('ShaderNodeAttribute');a.attribute_name='fc';x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=.55 if gloss else 1;L.new(a.outputs['Color'],x.inputs[6]);L.new(t.outputs['Color'],x.inputs[7]);o=x.outputs[2]
    if rim:
        w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.42;y=N.new('ShaderNodeMix');y.data_type='RGBA';L.new(w.outputs['Facing'],y.inputs[0]);L.new(o,y.inputs[6]);y.inputs[7].default_value=lin(rim);o=y.outputs[2]
    L.new(o,b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.25;b.inputs['Specular IOR Level'].default_value=.5 if gloss else .3
    p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=.3;p.inputs['Distance'].default_value=.0005;L.new(t.outputs['Color'],p.inputs['Height']);L.new(p.outputs['Normal'],b.inputs['Normal']);return m
FMM=feamat('fe_m',True,'#2238d0',.40,.30,.5);FMF=feamat('fe_f',False)
class Bird:
    def __init__(s,par,sex='m'):
        global FM
        M=s.m=sex=='m';FM=FMM if M else FMF;R=s.R=empty('bird',(0,0,0),par);B=s.B=empty('bb',(0,0,.118),R);B.rotation_mode='ZXY';c1,c2=('#080d34','#0b1250') if M else ('#7d8a3c','#8f9a4a');r_=np.random.default_rng(3)
        sk=mat('bsk'+sex,'#060a26' if M else '#a8a468',.8)
        E=[((0,.010,0),(.045,.078,.047)),((0,-.045,-.004),(.0425,.050,.0455)),((0,-.088,.020),(.033,.042,.034))]
        for c_,q in E:ball('bo',tuple(.955*k for k in q),c_,sk,B,40)
        P,Nn=cover(E,4200,seed=4);D=np.tile([0,1.0,-.10],(len(P),1));C=vary(LC_(c1),len(P),.18)
        if not M:
            low=P[:,2]<.006;C[low]=vary(LC_('#efe6c0'),low.sum(),.08)
        feathers('bf',P,D,Nn,.0195,.0112,C,B,.10,.05)
        if not M:   # dark scallops: a small dark feather under every pale one
            k=np.where(low)[0];k=k[r_.random(len(k))<.5];feathers('sc',P[k]+Nn[k]*.0004+[0,.0030,0],D[k],Nn[k],.0195,.0108,vary(LC_('#4f4a22'),len(k),.2),B,.10,.045)
        s.W=[]
        for q in(-1,1):   # folded wings: rows of feathers on a shell that hugs the body
            W=empty('wing',(q*.034,-.050,.022),B);Pw,Dw,Nw,Lw,Ww,Cw=[],[],[],[],[],[]
            def sh(a,b,q=q):y=-.070+.150*a;z=.040-.058*b+.010*a;x=.0465*math.sqrt(max(.02,1-((y-.012)/.098)**2))*math.sqrt(max(.05,1-((z-.002)/.056)**2))+.0015;return np.array([q*(x-.034),y+.050,z-.022])
            rows=((.66,.118,.017,7),(.58,.108,.0175,8),(.50,.094,.018,8),(.42,.080,.018,8),(.345,.066,.018,9),(.27,.052,.0175,9),(.20,.044,.017,9),(.135,.037,.0165,9),(.07,.033,.016,8),(.01,.029,.0155,7),(-.05,.026,.015,6))
            for i,(a0,ln,wd,nb) in enumerate(rows):
                for j in range(nb):
                    b=(j+.3+.4*(i%2))/nb;p=sh(a0,b);e=.002;n_=np.cross(sh(a0+e,b)-p,sh(a0,b+e)-p);n_/=np.linalg.norm(n_);n_=n_ if n_[0]*q>0 else -n_;Pw.append(p+n_*.0007*(i+1));Dw.append([-.10*q,1,.10-.20*b]);Nw.append(n_);Lw.append(ln*(1-.25*b*(i<4)));Ww.append(wd);Cw.append(np.clip(LC_(c2 if M else ('#96602c' if i<4 else '#8a7a34'))*r_.uniform(.8,1.2),0,1))
            feathers('wf',Pw,Dw,Nw,Lw,Ww,Cw,W,.05,.05);s.W.append((W,q))
        T=s.T=empty('tail',(0,.072,.006),B);Pt,Dt,Nt,Lt,Ct=[],[],[],[],[]
        for k in range(11):u=(k-5)/5;Pt.append((u*.014,0,.0016*(5-abs(k-5))));Dt.append((u*.16,1,-.05));Nt.append((u*.25,0,1));Lt.append(.110-.012*abs(u));Ct.append(LC_(c2 if M else '#96602c')*r_.uniform(.85,1.15))
        feathers('tf',Pt,Dt,Nt,Lt,.0195,Ct,T,.04,.02);feathers('tu',np.array(Pt)-[0,0,.004],Dt,[(-a,b,-c) for a,b,c in Nt],np.array(Lt)*.97,.0195,np.array(Ct)*.8,T,.0,.0)
        # legs: thigh feathers on the body, tarsus and toes planted on the ground
        lg=mat('leg'+sex,'#c9b98a' if M else '#a89a6a',.55,bump=.6,scale=900);s.L=[]
        for q in(-1,1):
            P,Nn=cover([((q*.020,.012,-.036),(.017,.022,.024))],90,seed=6);feathers('th',P,np.tile([0,.2,-1.],(len(P),1)),Nn,.020,.012,vary(LC_(c1 if M else '#d8d0a0'),len(P)),B)
            f=empty('foot',(q*.020,0,0),R);tar=tube('tar',[(0,.012,.085),(0,.016,.060),(0,.012,.030),(0,0,.005)],.0030,lg,f,rad=[1.3,1.25,1,1.1])
            for a,l in((-.42,.026),(0,.031),(.42,.026),(pi,.020)):x,y=math.sin(a)*l,-math.cos(a)*l;tube('toe',[(0,0,.005),(x*.5,y*.5,.0052),(x*.9,y*.9,.0026)],.0026,lg,f,rad=[1.1,1,.8]);tube('cl',[(x*.88,y*.88,.003),(x*1.08,y*1.08,.0035),(x*1.22,y*1.22,.0)],.0015,mat('claw','#1a1614',.3),f,rad=[1,.8,.2])
            s.L.append((f,q,tar))
        N=s.N=empty('neck',(0,-.100,.030),B);N.rotation_mode='ZXY';H=s.H=empty('head',(0,0,0),N);H.rotation_mode='ZXY';HE=[((0,-.014,.012),(.0285,.0325,.0275)),((0,.006,-.002),(.0295,.030,.031))]
        for c_,q in HE:ball('hb',tuple(.955*k for k in q),c_,sk,H,40)
        ey=(.0235,-.0265,.0170)
        skip=lambda p:(np.abs(np.abs(p[:,0])-ey[0])**2+(p[:,1]-ey[1])**2+(p[:,2]-ey[2])**2)**.5<.0088
        P,Nn=cover(HE,2000,skip=skip,seed=7);D=np.tile([0,1.,-.28],(len(P),1));C=vary(LC_(c1),len(P),.14)
        if not M:low=P[:,2]<-.004;C[low]=vary(LC_('#d9cf9a'),low.sum(),.1)
        feathers('hf',P,D,Nn,.0102,.0064,C,H,.12,.09)
        k=(P[:,1]<-.036)&(P[:,2]>-.004);feathers('hp',P[k],np.tile([0,-.55,.5],(k.sum(),1)),Nn[k],.0105,.0060,vary(LC_(c1),k.sum(),.14),H,.1,.25)   # the velvet over his bill
        bk=mat('bill'+sex,'#c6d2c4' if M else '#4a3c2c',.28,coat=.5,bump=.1,scale=300)
        def beak(n,S_,par,sq=.9):
            T_=smoothT(S_,6);K=len(T_)-1
            def f(u,v):y,z,w,h=T_[min(K,int(round(v*K)))];a=2*pi*u;return(max(0,w)*math.cos(a)*(1-.18*max(0,math.sin(a))),y,z+h*math.sin(a))
            return grid(n,f,28,K,bk,par)
        beak('ub',[(-.030,.0085,.0110,.0085),(-.044,.0080,.0098,.0078),(-.056,.0058,.0075,.0060),(-.066,.0020,.0042,.0036),(-.0715,-.0016,.0014,.0014),(-.0722,-.0022,.0002,.0002)],H)
        J=s.J=empty('jaw',(0,-.028,.002),H);beak('lb',[(0,-.0010,.0098,.0062),(-.014,-.0016,.0088,.0054),(-.027,-.0016,.0062,.0040),(-.037,-.0010,.0030,.0022),(-.0410,-.0006,.0003,.0003)],J);ball('mi',(.0078,.018,.0052),(0,-.044,.0030),mat('mth','#e8b84a' if M else '#c09030',.6),H,20)
        s.E=[]
        for q in(-1,1):   # the violet eyes
            e=empty('eye',(q*ey[0],ey[1],ey[2]),H);e.rotation_euler=(0,0,q*1.02);ball('er',(.0086,.0030,.0086),(0,-.0006,0),mat('erg'+sex,'#04061a' if M else '#6a6430',.7),e,24);iri=ball('ew',(.0071,.0056,.0071),(0,-.0012,0),mat('iri','#3a22c8',.10,coat=1,emit=.35),e,28);ball('e2',(.0052,.0020,.0052),(0,-.0054,0),mat('iri2','#5b48f0',.10,coat=1,emit=.45),e,24);pu=ball('pu',(.0040,.0016,.0040),(0,-.0066,0),mat('pup','#020106',.05,coat=1),e,20);g_=ball('gl',(.0009,.0005,.0009),(-q*.0018,-.0083,.0022),mat('glint','#ffffff',.2,emit=5),e,10)
            up=empty('ul',(0,-.0010,0),e);grid('lid',lambda u,v:(lambda a,b:(.0080*math.cos(a),-.0070*math.sin(a)*math.cos(b),.0080*math.sin(a)*math.sin(b)))(pi*u,v*pi*.62),20,12,mat('lid'+sex,'#131d6a' if M else '#8a9040',.6),up);s.E.append((up,pu,g_))
        s.hold={};s.bill=empty('bill',(0,-.060,.0020),H)
    def grip(s,k,o):o.parent=s.bill;s.hold[k]=o
    def pose(s,x=0,y=0,z=0,yaw=0,pitch=.42,roll=0,hy=0,hp=0,hr=0,up=0,beak=0,lid=0,hold=None,walk=None,hop=0,flap=0,tail=0,puff=0,crouch=0,on=True,k=1.0):
        # yaw 0 = looks at the camera (-y). pitch = body angle, head stays level by itself. hy: + = his left (picture right when yaw 0)
        tree(s.R,on)
        if not on:return
        s.R.location=(x,y,z+hop);s.R.rotation_euler=(0,0,yaw);s.R.scale=(k,)*3;bob=0
        for f,q,tar in s.L:
            if walk is None:f.location=(q*.020,0,-.0 if hop<=0 else .006);f.rotation_euler=(-.5*min(1,hop*20),0,-q*.12)
            else:
                a=walk*2*pi+(pi if q>0 else 0);f.location=(q*.018,-.030*math.cos(a),max(0,.016*math.sin(a)));f.rotation_euler=(-.35*max(0,math.sin(a)),0,0);bob=.004*abs(math.cos(a))
        s.B.location=(0,0,.118-crouch+bob);s.B.rotation_euler=(-pitch,roll,0);s.B.scale=(1+.10*puff,1+.03*puff,1+.10*puff)
        s.N.location=(0,-.100-.012*up,.030+.030*up);s.N.rotation_euler=(pitch+hp,hr,hy)
        s.J.rotation_euler=(beak*.50,0,0);s.T.rotation_euler=(-.10+tail,0,0)
        for W,q in s.W:W.rotation_euler=(-.15*flap,-q*1.25*flap,q*.55*flap)
        for u,p,g in s.E:u.rotation_euler=(-(1-lid)*1.75+.10,0,0);p.hide_render=g.hide_render=lid>.9
        for n,o in s.hold.items():tree(o,n==hold)
        if hold=='env':a_=-(yaw+hy)*.93;s.hold['env'].rotation_euler=(-hp*.5,0,a_);s.hold['env'].location=(-.050*math.cos(a_),-.050*math.sin(a_),0)
