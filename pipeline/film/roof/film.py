import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.40;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=51.0
# 0 he lives up there, ladder next door | 1 April: the ladder walks away | 2 my phone rings | 3 dinner in a bucket | 4 from above: what was it? | 5 tomatoes | 6 telly | 7 over his shoulder | 8 Memopai | 9 ping | 10 up | 11 five minutes | 12 the second chair | 13 since April | 14 both of us
CUT=[0,4.86,8.72,10.42,13.60,16.92,19.02,20.74,28.20,33.20,34.55,36.90,40.25,42.70,44.45]
T_B=[11.50,12.56];T_S=[24.24,24.88,25.50,26.34];T_Y=[42.98,43.26];T_K=[29.42+.125*i for i in range(len(KT))];T_C1,T_C2=31.60,32.20;T_PING=33.86
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
SKY=dict(night=dict(a='night',moon=True),dusk=dict(a='late'),apr=dict(a='apr'),jun=dict(a='apr'),jul=dict(a='jul'),oct=dict(a='oct'),win=dict(a='win'),dawn=dict(a='gold',sun=1.7,sx=.50,glow=.9),pink=dict(a='pink',b='gold',u=.35))
def cartesian(az,el):return V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))
#        sun e, colour, az, el, world colour, k
LT=dict(night=(.55,'#a8c0ff',-70,40,'#5a70c8',.42),apr=(4.4,'#fff0d4',-62,46,'#c4e0ff',.80),jun=(4.8,'#fff4de',-60,52,'#c4e0ff',.80),jul=(4.4,'#ffc27c',-48,24,'#ffd2c8',.62),oct=(4.2,'#ffa860',-52,20,'#dcb4d4',.58),win=(3.6,'#fff0d6',-58,34,'#c2dcff',.86),dawn=(3.6,'#ffb878',-78,15,'#c6b6f2',.72),pink=(2.8,'#ffbe90',-70,14,'#c8baf4',.78))
def env(k,t,at=(0,-.4,5)):
    use('A');world_view(k,**SKY[k]);e,c,az,el,wc,wk=LT[k];day(e,c,at,az,el,t,1,win=False);world(wc,wk);w=k in('win','dawn','pink','night')
    tree(SNW,w);tree(LSN,w);GRD.hide_render=w;[setattr(g,'hide_render',w) for g in GRS];tree(LTS,w or k=='oct');BSH.hide_render=False
    for m_,c0,c1 in zip(RLF.data.materials,('#3f8f3a','#2f7a34','#5aa84a'),('#e8a020','#c8541a','#8a9a3a')):B_(m_,'Base Color').default_value=lin(c1 if k=='oct' else c0)
    FLB.hide_render=w or k=='oct';BLK.hide_render=not(w or k=='oct')
    for o in WIN:o.data.materials[0]=WGW if k in('dawn','pink','oct','night') else WGL
    bl=dict(apr=.0,jun=.8,jul=1,oct=.5).get(k,0)
    for i,(o,s,z) in enumerate(ROS):g=min(1,max(0,bl*1.6-z*.16-(i%7)*.05)) if k!='oct' else (1 if i%3==0 else 0);o.hide_render=bool(g<=.02);o.scale=(s*max(.02,g),)*3
    RLF.hide_render=k in('apr','win','dawn','pink','night');[setattr(o,'hide_render',k=='apr') for o in RST.children]
    tree(DK,True);tree(CHH,True);tree(CHM,True);tree(WL,True);tree(MUG1,True);tree(MUG2,True);tree(FOLD,True);tree(ARMB,True);tree(TV,False);TVL.hide_render=True;toms(1,k in('jun','jul'));CSN.hide_render=not w
    tree(GD.P,True);paper_('news_win');tree(SPN,False);tree(ME,False);tree(MG,False);tree(BU,True);ROP.hide_render=False;ROP2.hide_render=False;tree(BNC,False);tree(LD,True)
    if w:RLF.hide_render=True;[setattr(o,'hide_render',True) for o,_,_ in ROS];[setattr(o,'hide_render',True) for o in RST.children];tree(LSN,True)
    else:
        for o,s,z in ROS:pass
        tree(LSN,False)
    if k=='apr':[setattr(o,'hide_render',True) for o,_,_ in ROS];RLF.hide_render=True;[setattr(o,'hide_render',True) for o in RST.children]
    elif not w:
        for i,(o,s,z) in enumerate(ROS):o.hide_render=bool(o.scale.x<.004)
        RLF.hide_render=False;[setattr(o,'hide_render',False) for o in RST.children]
    for o in CLM:tree(o,False)
    for o in MSL:o.hide_render=True
    ladder(GLX,-3.86);WL.rotation_euler=(0,0,0);LJ.rotation_euler=(.10*math.sin(t*1.7),.10*math.sin(t*2.3),0);[setattr(e,'rotation_euler',(.16*math.sin(t*2.1+i),.10*math.sin(t*2.9+i),0)) for i,e in enumerate(SK)];NP.rotation_euler=(.0+.02*math.sin(t*2.6),0,0);NP.location=(0,-.215,.865+.004*math.sin(t*2.2))
    for L in(FL,F2,F3):fill(L,(0,0,1),(0,0,0),0,1,'#ffffff')
def bare():
    tree(RS,False);tree(RST,False);tree(LSN,False)
def front(e=60,c='#fff4e6'):fill(FL,(-2.5,-5.0,6.6),(0,-.3,5),e*3.0,2.0,c)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH.location=(bz,0,.004);h=h0+(h1-h0)*z;co.location=V((60+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def nochairs():
    for e in(DK,CHH,CHM,WL,MUG1,MUG2,FOLD,ARMB,BU,LTS):tree(e,False)
    ROP.hide_render=ROP2.hide_render=True;BLK.hide_render=True
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s==0:
        env('win',t);front(70);pk=1-sm((t-.95)/.45);GD.sit(t,nod=-.02+.10*pk,dz=-.066*pk);NP.location.z-=.066*pk;bucket(3.55,.5*math.sin(t*1.9),None)
        a=sm((t-.45)/1.9);b=sm((t-2.52)/.92);c=OUTC((t-3.25)/1.6);p0=L_((.22,-4.25,5.35),(.02,-10.4,4.60),a);q0=L_((.23,-.3,5.22),(.0,-.3,4.42),a);p1=L_((-3.2,-7.3,3.5),(-3.45,-6.6,3.4),c);q1=L_((-3.95,-2.3,2.75),(-3.95,-2.3,2.80),c);look(p0.lerp(p1,b),q0.lerp(q1,b),42,None,9)
    elif s==1:
        env('apr',t);nochairs();front(70);paper_('',False);bw=.07*math.sin(t*5.2);h=(1.27-.20,.14,0)
        GD.stand(.80,-.02,RZ-.05,t,0,((.24,.14,1.30),(.52,.10,1.42+bw*.6)),nod=.05);tree(SPN,True);SPN.location=(.50,.13,1.50+bw*.6);SPN.rotation_euler=(.0,.5+bw*4,0)
        g=sm((t-6.55)/.35);u=max(0,min(1,(t-6.85)/1.75));st=abs(math.sin(u*pi*4.5))*(0<u<1);x=HLX+(GLX+.9-HLX)*(u*u*(3-2*u)*.6+u*.4);ladder(x,-3.18-.12*g,.16*g+.10*st,LANG_*(1-.85*g),.05*math.sin(u*pi*9)*(0<u<1)+.10*sm((u-.1)/.2)*(u<1))
        z=sm(r/3.9);w=sm((t-6.7)/1.5);look(L_((.05,-12.6,4.1),(.0,-12.1,4.0),z)+V((-.95*w,0,0)),V((.05,0,3.60))+V((-1.05*w,0,-.05)),47,None,9)
    elif s==2:
        env('apr',t);nochairs();fill(FL,(-2.2,-5.6,2.2),(-3.3,-3.5,.5),90,1.2,'#fff4e0');tree(GD.P,False);tree(BNC,True);show(SCR2,'r0');PH2.location=(.06+.002*math.sin(t*150)*((t*1.1)%1<.55),-.02,.466);l=sm((t-8.72)/.5);ladder(GLX,-3.18,.0,LANG_*(.35+.65*l)+.02*damp(t-9.2,8,30),0)
        z=OUTC(r/1.6);look(L_((-3.15,-4.06,.94),(-3.20,-3.92,.84),z),L_((-3.36,-3.46,.50),(-3.33,-3.52,.44),z),38,None,5)
    elif s==3:
        i=sum(t>=q for q in T_B);k=('spring','summer','autumn')[i];env(('apr','jul','oct')[i],t);front(40);GD.sit(t);paper_('news_win')
        q0=([10.42]+T_B)[i];u=(t-q0)/1.15;z0=2.05+1.25*(OUTC(u*.9) if 1 else u)+i*.28;bucket(z0,.35*math.sin(t*3.1),k);B=V((BX,BY,z0))
        look(B+V((.34,-1.22,1.02)),B+V((.10,.10,.22)),40,None,6)
    elif s==4:
        env('jul',t);tree(MG,True);GD.sit(t);bucket(1.55+.9*sm(r/2.6),.25*math.sin(t*2),None);z=sm(r/3.3)
        hd=.30*math.sin((t-13.8)*1.5);MG.rotation_euler=(0,0,-.05);GH.rotation_euler=(.18,.16*math.sin(t*2.0),.10+.5*hd);sc=.030*math.sin(t*17)*(t>14.1)
        GAR[0].set((-.18,0,1.30),(-.38,.02,1.50),(-.120+sc,-.03,1.74));GAR[1].set((.18,0,1.30),(.36,.16,1.42),(.58,.42,1.80))
        fill(FL,(-1.0,-8.5,5.5),(-2.2,-2.5,1.5),330,2.5,'#ffe6cc');look(L_((-2.68,-10.2,3.95),(-2.63,-9.2,3.75),z),L_((-2.60,-2.9,2.62),(-2.57,-2.9,2.42),z),37,None,9)
    elif s==5:
        env('jun',t);toms(.22+.78*sm((t-16.92)/1.35));tree(LD,False);tree(BU,False);ROP.hide_render=True;GD.sit(t);front(50);z=OUTC(r/2.1);look(L_((.62,-4.15,3.55),(.34,-3.85,3.30),z),L_((.06,-1.9,2.98),(.06,-1.9,2.92),z),42,None,5)
    elif s==6:
        env('oct',t);tree(TV,True);TVL.hide_render=False;TVL.data.energy=26+9*math.sin(t*23)*math.sin(t*7);paper_('',False);GD.sit(t,wig=1,yaw=.0)
        for q,a in zip((-1,1),GD.A):a.set((q*.195,.260,.800),(q*.30,.06,.60),(q*.13,-.14,.66))
        tree(BU,False);ROP.hide_render=True;fill(FL,(1.5,2.5,7),(0,0,5),60,1.5,'#ffd0b0');fill(F2,(-.3,-1.6,5.6),(.2,0,5.2),0,.5,'#8ec8ff');z=OUTC(r/1.7);look(L_((.05,3.35,6.05),(.0,2.85,5.90),z),(-.0,-.3,5.42),40,None,7)
    elif s==7:
        i=sum(t>=q for q in T_S);env(('jul','jul','oct','win','win')[i],t);GD.sit(t,wig=0,yaw=-.75*sm((t-21.5)/1.0)+.03*math.sin(t*1.2),nod=-.12);paper_('',False);bucket(3.0,.1,None);tree(WL,False);ladder(-3.35,-3.30,rz=1.10)
        if i==3:tree(LSN,True)
        for q,a in zip((-1,1),GD.A):a.set((q*.195,.260,.800),(q*.31,.05,.56),(q*.20,-.20,.62))
        fill(FL,(1.0,3.0,7.5),(0,0,5),70,1.5,'#ffe8d8')
        if i in(0,4):z=sm(r/3.6) if i==0 else sm((t-26.34)/2.2);look(L_((1.66,1.95,7.62),(1.42,1.72,7.40),z),L_((-1.86,-1.52,3.95),(-2.10,-1.58,3.70),z),37,None,8)
        else:z=(t-24.24)/2.1;fill(FL,(-.5,-5.5,6.5),(-3.9,-3,2),(330,330,300,190,190)[i],2.0,'#fff0e0');look(L_((-.55,-4.15,5.85),(-.85,-4.05,5.55),z),L_((-4.02,-3.02,2.30),(-4.05,-3.02,2.35),z),44,None,8)
    elif s in(8,9):
        use('P')
        if s==8 and t<29.30:
            env('night',t);GD.sit(t,nod=.06,dz=-.055);NP.location.z-=.055;bucket(3.55,.3*math.sin(t*1.9),None);fill(FL,(.6,-3.2,6.0),(.1,-.2,5),46,.8,'#ffb870');fill(F2,(-1.5,1.5,7),(0,0,5),30,1.0,'#7a9cff');fill(F3,(.0,-1.15,4.0),(.1,-.4,5.1),9,1.2,'#ffc890');u=r/1.1;look(L_((.10,-4.6,5.45),(.16,-4.25,5.42),u),L_((.10,-.3,5.25),(.16,-.3,5.22),u),38,None,7);return s
        if s==8:
            i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#ffe6c8',.50);fill(FL,(60.45,.5,.8),(60,0,0),5.2,.35,'#ffd49a');fill(F2,(59.4,-.3,.7),(60,0,0),2.4,.3,'#8fb0ff');b=0<=t-T_C2<.12;phoneP(sm((t-29.3)/2.0),(0,.022),.285,.248,.0005*math.sin(t*130)*b)
        else:
            on=t>=T_PING;show(SCR,'l1' if on else 'l0');b=0<=t-T_PING<.38;day(3.6,'#ffc890',(60,0,0),-140,26,t,.7);world('#d8d0ff',.62);fill(FL,(59.5,.4,.8),(60,0,0),3.0,.35,'#ffe0c8');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');phoneP(OUTC(r/1.2),(0,.016),.320,.262,.0011*math.sin(t*140)*b)
        fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
    elif s==10:
        env('pink',t);bare();ladder(HLX);GD.sit(t);paper_('news_apr');bucket(2.6,.1,None);u=sm(r/2.2)*.85+.15*min(1,r/2.3);z=2.55+2.15*u;yl=lambda z_:-3.18+z_*2.18/5.05
        bob=.05*math.sin(u*pi*7);co_=V((HLX+bob*.5,yl(z)-.62-.25*u,z+.30));look(co_,V((HLX+.10*u,yl(z)+1.2,z+.20+.18*u)),26,1.2,8);fill(FL,(-.8,-4.5,z+1.2),(HLX,-1.5,z+.3),60,1.0,'#ffe0c4')
        for i,(o,m) in enumerate(zip(CLM,MSL)):
            kz=[RUN[j] for j in range(len(RUN)) if j%2==i];zt=z+.38;c=min(range(len(kz)),key=lambda j:abs(kz[j]*math.cos(LANG_)-zt+.1));ph=(zt-(kz[c]*math.cos(LANG_)-.31+.1))/.62;zz=kz[c];nx_=kz[min(len(kz)-1,c+1)];q=sm((ph-.60)/.40);zg=zz+(nx_-zz)*q;zg=min(zg,RUN[15]);h=V((HLX+(-.13,.13)[i],yl(zg*math.cos(LANG_))-.045-.09*math.sin(q*pi),zg*math.cos(LANG_)+.0));e=h+V(((-.14,.14)[i],-.42,-.42));tree(o,True);m.hide_render=False;dr=(h-e).normalized();o.location=h-dr*.03;o.rotation_euler=(dr.to_track_quat('Z','Y')).to_euler();setpts(m,[h-dr*.10,h-dr*.25,h-dr*.4,e+V((0,-.1,-.2))])
    elif s==11:
        env('pink',t);front(64,'#ffe6d0');dp=sm((t-38.95)/.28)*(1-sm((t-39.75)/.3));GD.sit(t,nod=.02+.10*dp,dz=-.066*dp);NP.location.z-=.066*dp;paper_('news_apr');bucket(2.6,.1,None);bare();ladder(HLX,-3.18,-.62);z=OUTC(r/3.0);look(L_((.12,-3.35,5.50),(.20,-2.95,5.46),z),L_((.20,-.2,5.18),(.27,-.2,5.20),z),38,None,7)
    elif s==12:
        env('pink',t);front(60,'#ffe6d0');GD.sit(t);paper_('news_apr');bare();ladder(HLX,-3.18,-.62);bucket(2.6,.1,None);z=sm(r/2.3);look(L_((-.10,-2.75,5.52),(-.42,-1.78,5.36),z),L_((-.10,-.2,5.14),(-.50,-.15,5.02),z),40,None,6)
    elif s==13:
        i=sum(t>=q for q in T_Y);k=('oct','jul','apr')[i];env(k,t);front(56);GD.sit(t);paper_('news_win' if i<2 else 'news_apr');bucket(2.6,.1,None);z=sm((t-43.26)/1.2);tree(FOLD,i<1);look(L_((-.42,-1.78,5.36),(-.36,-2.15,5.38),z),L_((-.50,-.15,5.02),(-.44,-.15,5.05),z),40,None,6)
    else:
        env('dawn',t);bare();tree(LJ,False);[tree(e,False) for e in SK[:2]];tree(FOLD,False);tree(ME,True);paper_('',False);hx_=sm((t-48.95)/.35);GD.sit(t,wig=1,yaw=-.10*(1-hx_)-.62*hx_+.03*math.sin(t*1.3),nod=-.22*hx_)
        for q,a in zip((-1,1),GD.A):a.set((q*.195,.260,.800),(q*.31,.10,.58),(q*.13,-.20,.68))
        mesit(t,.10*(1-sm((t-49.2)/.35))-.45*sm((t-49.2)/.35)+.03*math.sin(t*1.5),-.20*sm((t-49.2)/.35),0);bucket(2.6,.1,None);tree(MUG1,True)
        g=sm((t-48.30)/.35);u=max(0,min(1,(t-48.62)/1.75));st=abs(math.sin(u*pi*3.5))*(0<u<1);ladder(HLX-3.2*(u*u*(3-2*u)*.6+u*.4)+.012*math.sin(t*40)*(48.1<t<48.5),-3.18-.10*g,.95*g+.12*st,LANG_*(1-.45*g),.09*sm(u/.2)*(u<1))
        fill(FL,(.5,3.2,7.2),(0,0,5),120,1.6,'#ffdcc8');z=sm(r/4.5);look(L_((-.04,3.05,5.84),(-.04,3.55,5.90),z),L_((-.04,-.3,5.28),(-.04,-.3,5.10),z),40,None,8)
    return s
FAST=[(0,3.75),(10.42,13.62),(16.92,18.5),(6.5,8.72),(8.72,9.3),(34.55,36.9),(48.1,50.5)]   # 24 fps here, 12 elsewhere
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS)
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
