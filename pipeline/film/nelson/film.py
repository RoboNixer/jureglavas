exec(open('set12.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55
FPS=24;END=44.2;XC=[6.46,28.45,31.0,32.5]
# 0 clock | 1 cactus | 2 vase | 3 the empty bowl | 4 London | 5 the ball drops | 6 ship's clock | 7 telescope | 8 'after this episode' | 9 Jan pen | 10 Apr tea | 11 Aug trophy | 12 Nov telly | 13, 14 nothing left | 15 chat | 16 ping | 17 biscuits | 18 all mended | 19 his midnight | 20 end
CUT=[0,1.10,2.15,3.35,4.75,8.95,10.65,12.65,14.15,16.35,18.05,19.05,21.30,22.95,25.15,27.40,31.75,33.15,34.75,36.60,39.30]
OB,OC=V((40,0,0)),V((60,0,0))
REST=((.06,.03,.025),(.20,-.03,.02),(.30,.05,.02),(.37,.10,.07))
def mix(A_,B_,k):return tuple(tuple(a+(b-a)*k for a,b in zip(p,q)) for p,q in zip(A_,B_))
def mir(P,s):return tuple((s*p[0]-(.0 if s>0 else .0),p[1],p[2]) for p in P)
def shove(t,t0,x,h=.05,s=1,T=.26,wave=1):   # the tail lies behind the thing, slides it over the edge, swings on, and curls up as if nothing had happened
    a=t-t0;x=abs(x);B0=((.05,.03,.03),(.15,.06,.03),(x-.03,.115,h),(x+.03,.085,h+.02));B1=((.05,.0,.03),(.16,.01,.03),(x-.05,-.03,h),(x+.01,-.075,h+.02));B2=((.05,.0,.03),(.17,-.06,.02),(x-.02,-.13,h-.02),(x+.04,-.10,h+.06))
    if a<0:k=.12*math.sin(a*9)*wave;P=B0[:3]+((B0[3][0]+k*.15,B0[3][1],B0[3][2]+abs(k)*.2),)
    elif a<T:P=mix(B0,B1,(a/T)**1.4)
    else:P=mix(B1,B2,sm((a-T)/.22));w=sm((a-T-.2)/.3);P=P[:3]+((P[3][0]+.02*w*math.sin(a*11),P[3][1],P[3][2]+.03*w*math.sin(a*11+1)),)
    CAT.tail(*mir(P,s))
def crash(t,tc,k=.012):b=t-tc;return k*math.exp(-b*9)*math.sin(b*75) if b>0 else 0
def ph(t,k,rz=0,buzz=0):use('C');show(SCR,k);j=math.sin(t*140)*.0013*buzz;PC.location=(j,0,.001);PC.rotation_euler=(0,0,rz+j*2);world('#dcd4ff',.42)
def view(e=0,x=0,z=.02,d=1.95,lens=38,tx=0,tz=None,fs=3.2):look((x,-d,z+.16),(tx,.05,z if tz is None else tz),lens,f=d+.10,fs=fs)
FW=[]
def bangs(t,ts):   # fireworks drawn over the street picture: a new image for every frame
    a=NY.copy();tot=np.zeros(3);k=cv2
    for t0,u,v,c,z in ts:
        age=t-t0
        if not 0<=age<1.6:continue
        rn=np.random.default_rng(int(u*997+t0*31));r=z*(1-math.exp(-age*4.2))*150;fd=max(0,1-age/1.6)**1.1;cx,cy=u*500,v*750;l=np.zeros(a.shape[:2],'f4');cc=np.array(lin(c)[:3],'f4')
        for R_1,n_ in((1,58),(.72,44),(.44,28)):
            for i in range(n_):
                an=rn.random()*6.283;rr=r*R_1*(1+rn.normal()*.06);p=(cx+rr*math.cos(an),cy+rr*math.sin(an)+age*age*26);q=(cx+rr*.62*math.cos(an),cy+rr*.62*math.sin(an)+age*age*18);k.line(l,(int(q[0]*8),int(q[1]*8)),(int(p[0]*8),int(p[1]*8)),.5,1,k.LINE_AA,3);k.circle(l,(int(p[0]*8),int(p[1]*8)),int(8*1.7),1.0,-1,k.LINE_AA,3)
        g_=k.GaussianBlur(l,(0,0),2)+1.2*k.GaussianBlur(l,(0,0),14);a+=g_[...,None]*cc*fd*3.2+l[...,None]*fd*.7;tot+=cc*fd*z
    im=bpy.data.images.new('fw%d'%len(FW),500,750,float_buffer=True);im.pixels.foreach_set(np.concatenate([a[::-1],np.ones((750,500,1),'f4')],2).reshape(-1));im.update()
    for q in OUT['nye'][1].node_tree.nodes:
        if q.type=='TEX_IMAGE':q.image=im
    if FW:bpy.data.images.remove(FW[-1]);FW.pop()
    FW.append(im);m=float(tot.max())
    if m>0:BNG.data.energy=0;WIN.data.energy=14+45*m;c=tot/m*.5+.5;WIN.data.color=tuple(min(1,x) for x in c)
import cv2
_n=cv2.cvtColor(cv2.resize(cv2.imread('o_nye.jpg'),(500,750),interpolation=cv2.INTER_AREA),4).astype('f4')/255;NY=np.where(_n<.04045,_n/12.92,((_n+.055)/1.055)**2.4).astype('f4')
PK,GD,BL_,GN,WT='#ff3f98','#ffae2a','#3fb4ff','#6cff5a','#ffe2a0'
FWS=[(36.35,.30,.22,PK,.8),(37.15,.72,.16,BL_,.75),(37.75,.40,.30,GD,.7),(39.00,.50,.17,GD,1.35),(39.14,.22,.30,PK,1.0),(39.32,.80,.27,BL_,1.05),(39.75,.42,.12,GN,.95),(40.15,.70,.20,PK,1.1),(40.6,.25,.20,GD,1.1),(41.1,.60,.28,BL_,1.0),(41.6,.35,.14,PK,1.1),(42.1,.75,.18,GD,1.1),(42.6,.45,.24,GN,1.0),(43.1,.22,.17,BL_,1.1),(43.6,.65,.15,PK,1.1)]
ALL=dict(clock=(.120,-.045,0,0,0,-.12),telly=(.275,.075,0,0,0,-.14),troph=(.29,.10,.268,0,0,-.2),cactus=(-.355,.02,0),vase=(-.30,.15,0),mug=(-.235,-.03,0))
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);br=.006*math.sin(t*3.8);CAT.root.location=(-.02,.135,0);TB.rotation_euler=(0,0,0)
    if s in(0,1,2):
        n,x,t0,h,sg=(('clock',.205,.02,.07,1),('cactus',-.225,1.18,.06,-1),('vase',.215,2.32,.06,1))[s];a=t-t0;p=drop(t,t0,x,y0=.0 if s<2 else -.005,rz=(-.12,0,0)[s],spin=(4.5,5,4)[s],side=(.25,-.3,.2)[s]);use('A');scene('hook',{n:p},bits=False)
        fl=math.exp(-abs(a-.72)*7)*(a>.6);CAT.root.location=(-.02 if sg>0 else .03,.135,0);CAT.pose(turn=.10*math.sin(t*1.4)+(.12 if s==1 else -.05),tilt=.05*math.sin(t*2),flick=.9*fl*(sg>0),fl2=.9*fl*(sg<0),breath=br);shove(t,t0,x,h,sg)
        if s==0:view(z=.09-.02*e,d=1.66-.08*e,lens=38)
        elif s==1:look((-.42,-1.30,.44),(-.06,.05,.125),36,fs=3)
        else:view(x=.10,z=.085-.03*e,d=1.66,lens=36,tx=.03)
    elif s==3:
        use('A');scene('hook',{},bits=True);SPt=t-3.62;tree(SP,SPt>0);FLR.data.energy=5
        if SPt>0:
            q=min(1,SPt/.22);b=max(0,SPt-.22);hop=.030*abs(math.sin(min(1,b/.26)*pi))*(b<.26)+.010*abs(math.sin(min(1,max(0,b-.26)/.16)*pi));SP.location=(.028,-.315,FZ+.034+.55*(1-q*q)+hop);SP.rotation_euler=(1.0+(1-q)*4+.25*math.sin(b*30)*math.exp(-b*7),.25,-.35+.5*min(1,b*3))
        CAT.tail(*REST);look(V((.02,-.80+.07*e,FZ+.40-.03*e)),(.025,-.29,FZ+.035),40,fs=3)
    elif s==4:
        london()
        if t<6.46:tball(.0);q=r/1.71;look(OB+L_((8.6,-15.5,9.6),(5.6,-12.6,11.6),q),OB+L_((-1.2,6,8.2),(-.7,4,9.2),q),30,f=16,fs=2.2)
        else:h=sm((t-6.62)/1.75);tball(h);TB.rotation_euler=(0,0,.5*(1-h));look(OB+L_((-3.0,-4.9,11.4),(-2.7,-4.7,12.0),sm((t-6.46)/2.4)),OB+L_((.15,0,9.7),(.15,0,11.9),sm((t-6.55)/1.75)),31,fs=2.8)
    elif s==5:
        london((.62,.55,-.40));b=t-9.86;h=1-min(1,max(0,b)**2*2.9);bn=.05*abs(math.sin(max(0,b-.587)*13))*math.exp(-max(0,b-.587)*6)*(b>.587);tball(max(0,h)+bn);k=sm((r-.95)/.55);look(OB+L_((2.7,-6.3,7.6),(2.5,-6.0,7.3),e)+V((0,0,crash(t,10.45,.05))),OB+L_((0,0,11.35),(0,0,9.35),k),34,fs=2.8)
    elif s==6:london((-.55,-.40,-.62),5.5);tball(0);chrono(t-10.65);tree(TL,False);tree(CR,True);tree(SH[0],False);tree(SH[6],False);dk=V((40,46,-1.6));look(dk+L_((-.07,.36,.245),(-.03,.31,.225),e),dk+V((-.012,-.06,.168)),27,f=.33,fs=5)
    elif s==7:
        london((-.55,-.40,-.62),5.5);b=t-13.45;tball(1-min(1,max(0,b)**2*3.2));tree(TL,True);tree(CR,False);tree(SH[0],False);tree(SH[6],False);k=sm((r-.08)/.62);k2=k+.06*math.sin(max(0,r-.7)*14)*math.exp(-max(0,r-.7)*6);dk=V((40,46,-1.6));TT.rotation_euler=(.42-.62*k2,0,.55*(1-k)+.04);look(dk+L_((.24,1.25,.36),(.22,1.15,.36),e),dk+L_((.05,-.6,.22),(.10,-.6,.56),k),38,f=1.2,fs=9)
    elif s==8:
        use('A');scene('jan',dict(pen=(.20,-.03,0,0,0,.35)),us=1 if (t*1.6)%1<.45 else 0);US[0].location=US[1].location=(.0,-.0035,FZ+.16);j=.05*math.sin(t*21)+.03*math.sin(t*13.7);KEY.data.energy=30;FIL.data.energy=9*(1+j*3);FIL.data.color=lin('#8fb4ff')[:3];CAT.pose(turn=.12*math.sin(t*1.3),ear=.2,breath=br,flick=.8*math.exp(-abs(r-1.1)*8));k=math.sin(t*8);CAT.tail((.06,.03,.025),(.18,-.02,.02),(.27,.08,.03),(.30+.02*k,.11,.07+.035*k));view(z=-.20,d=2.05-.08*e,lens=37)
    elif s==9:
        use('A');t0=16.95;scene('jan',dict(pen=drop(t,t0,.20,y0=-.02,rz=.35,spin=3,side=.5)),us=0);US[0].location=(0,-.0035,FZ+.10);CAT.pose(turn=.1,breath=br);shove(t,t0,.205,.02);look(L_((.62,-.78,.34),(.54,-.70,.28),e),(.13,.02,.035),42,fs=3.2)
    elif s==10:
        use('A');t0=18.26;p=drop(t,t0,.155,y0=-.03,spin=3.2,side=.06,T=.22);scene('apr',dict(mug=p));CAT.root.location=(-.14,.135,0);CAT.pose(turn=-.3,nod=.15,breath=br);shove(t,t0,.17,.05,T=.22);b=t-t0-.22;tea(t,b,p);look(L_((.38,-1.12,-.06),(.36,-1.08,-.12),e),(.03,.05,.10-.38*sm((t-18.46)/.45)),34,fs=3.2)
    elif s==11:
        use('A');t0=20.02;tease=min(0,(t-t0));p=drop(t,t0,-.235,y0=-.01,spin=3.4,side=-.18);scene('aug',dict(troph=p),us=1 if (t*1.4)%1<.4 else 0);US[0].location=US[1].location=(0,-.0035,FZ+.10);wb=.05*math.sin(tease*10)*(tease<0)*math.exp(tease*1.2);P_['troph'].rotation_euler=(p[3],p[4]+wb,p[5]);CAT.root.location=(.05,.135,0);CAT.pose(turn=.16-.3*sm((t-t0-.5)/.3),breath=br,fl2=.9*math.exp(-abs(t-t0-.72)*7));shove(t,t0,.25,.10,-1);view(x=-.12,z=.095-.05*sm((t-t0-.2)/.3),d=1.68,lens=37)
    elif s==12:
        use('A');t0=21.88;p=drop(t,t0,.235,y0=.02,rz=-.10,spin=2.6,side=.10,T=.34);scene('nov',dict(telly=p),us=0 if t<22.45 else 1);US[0].location=US[1].location=(0,-.0035,FZ+.10);CAT.root.location=(-.16,.135,0);CAT.pose(turn=-.12,ear=.5*(t>t0+.3),breath=br,flick=.9*math.exp(-abs(t-t0-.80)*6),fl2=.9*math.exp(-abs(t-t0-.80)*6));shove(t,t0,.28,.13,T=.34);c_=crash(t,22.62,.03);view(x=.0,z=.02+c_,d=1.78,lens=36);B_(TVS.data.materials[0],'Emission Strength').default_value=1.6*(1+.3*math.sin(t*60)*(t>t0))
    elif s in(13,14):
        use('A');scene('xmas',{});k=.35*math.sin((t-23)*1.9);CAT.pose(turn=0 if s==13 else -.30*sm((r-.5)/.9),tilt=0 if s==13 else -.10*sm((r-.5)/.9),nod=.04+.10*sm((t-23.6)/1.0),ear=-.25*sm((t-23.6)/1),breath=br*1.2);CAT.tail((.05,.03,.025),(.11,-.13,.05),(.165,-.19,.03),(.165+.022*k,-.128,-.21+.006*k))
        if s==13:view(z=.10,d=2.45-.14*e,lens=38)
        else:look(L_((.20,-1.18,.42),(.16,-1.05,.40),e),(.0,.08,.27),42,fs=2.6)
    elif s==15:ph(t,'chat0' if t<28.45 else 'chat1' if t<31.0 else 'chat2',rz=.03,buzz=.4*(31.0<t<31.14));look(*((OC+L_((.02,-.095,.235),(.0,-.062,.186),sm(r/3.2)),OC+V((0,.026,0))) if t<31.0 else (OC+L_((-.01,-.060,.190),(-.004,-.055,.178),t-31),OC+V((-.004,.004,0)))),44,fs=9)
    elif s==16:ph(t,'lock' if t>=32.5 else 'lock0',rz=-.04,buzz=(32.5<=t<32.95));look(OC+L_((.02,-.095,.215),(.012,-.075,.188),e),OC+V((0,.014,0)),44,fs=8)
    elif s==17:use('A');scene('xmas',{},bits=False,key=30,fil=8,wd=.30,win=18);FLR.data.energy=5.5;biscuits(r+.10);k=math.sin(t*7);CAT.tail(*REST);look(L_((.05,-.72,FZ+.30),(.03,-.64,FZ+.34),e),(.03,-.29,FZ+.062),40,fs=3)
    elif s==18:
        q=sm((t-35.35)/.55);use('A');scene('xmas',{**ALL,'mug':(-.225,-.092+.075*q,0,0,0,.25)},pl=True,key=30,fil=8,wd=.30,win=18);CAT.root.location=(-.045,.135,0);CAT.pose(turn=.14*math.sin(t*1.6),tilt=.06*math.sin(t*2.1),breath=br);P=mix(((.09,.0,.03),(.15,-.10,.02),(.21,-.195,.03),(.26,-.180,.055)),((.09,.0,.03),(.15,-.05,.02),(.21,-.115,.03),(.26,-.105,.055)),q);w=sm((t-35.95)/.2);P=P[:3]+((P[3][0]+.01*w*math.sin(t*12),P[3][1],P[3][2]+.05*w*abs(math.sin((t-35.95)*8))),);CAT.tail(*mir(P,-1));q2=sm((r-.62)/.85);look(L_((-.28,-1.14,.32),(.0,-1.74,.25),q2),L_((-.15,.0,.145),(.0,.05,.09),q2),38,fs=3.2)
    else:
        use('A');scene('nye',dict(mast=(.215,.03,0,0,0,-.10)));bangs(t,FWS);tp=38.42;h=1-sm((t-tp)/.60)**.9 if t>tp else 1;b=t-tp-.60;hop=.022*abs(math.sin(b*11))*math.exp(-b*5) if b>0 else 0;BAU.location=(0,0,.140+.215*h+hop);BAU.rotation_euler=(0,0,.4+2.2*(1-h))
        k=sm((t-37.95)/.40);k2=sm((t-38.50)/.35);R0=((.05,.03,.03),(.15,-.02,.02),(.22,-.10,.02),(.29,-.13,.03));R1=((.05,.05,.03),(.12,.07,.08),(.14,.06,.25),(.185,.035,.365));P=mix(mix(R0,R1,k),((.05,.05,.03),(.13,.10,.02),(.21,.155,.02),(.30,.15,.05)),k2);w=(t>39.2)*sm((t-39.2)/.5);P=P[:3]+((P[3][0]+.022*w*math.sin(t*5),P[3][1],P[3][2]+.02*w*abs(math.sin(t*5))),);CAT.tail(*P);g_=math.exp(-max(0,t-39.0)*3)*(t>39.0);CAT.root.location=(-.07,.135,0);CAT.pose(turn=-.10-.30*k*(1-k2)+.12*sm((t-39.4)/.8),nod=-.14*sm((t-39.1)/.6),tilt=.10*sm((t-40.2)/.8)*math.sin((t-40.2)*1.1),ear=.6*g_,breath=br)
        if s==19:q=.25*sm(r/1.4)+.75*sm((t-37.72)/.62);look(L_((.20,-1.42,.34),(.17,-.86,.27),q),L_((.06,.05,.20),(.12,.03,.165),q),40,fs=3)
        else:view(x=.03,z=.02+.0*e,d=1.72+.10*e,lens=38,tx=.03,tz=-.055)
    return s
col=CA;TD=[ball('td',.0026+.0052*(((i*7)%11)/11)**2,(0,0,0),mat('tdr','#8a4310',.10,coat=.6),A,12) for i in range(44)]
def tea(t,b,p):   # drops that leave the mug
    for i,o in enumerate(TD):
        on=b>.06+.0022*i;o.hide_render=not on
        if on:a=b-.06;v=((i*37)%19/19-.5,(i*53)%23/23,(i*29)%17/17);o.location=(p[0]+v[0]*.42*a+.02*v[0],EDGE-.05-(.35+.5*v[1])*a,.06+(.55+.9*v[2])*a-4.9*a*a);o.scale=(1,1,1.2+3*a)
_sc=scene
def scene(*a,**k):
    _sc(*a,**k)
    for o in TD:o.hide_render=True
def fast(t):return t<8.5 or 9.75<=t<10.65 or 12.65<=t<13.7 or 16.9<=t<17.6 or 18.05<=t<19.05 or 20.0<=t<20.7 or 21.85<=t<22.95 or 32.45<=t<33.0 or 33.15<=t<34.75 or 37.7<=t<39.9
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(864*sc),int(1536*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(END*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]+XC) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
