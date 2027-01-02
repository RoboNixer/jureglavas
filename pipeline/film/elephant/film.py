import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;S.cycles.transparent_max_bounces=8;S.cycles.max_bounces=4
FPS=24;LEN=43.2
# 0 hook head -> both halves | 1 my shears | 2 September | 3 he cuts | 4 ear | 5 eye | 6 trunk | 7 bike | 8 gate | 9 postman | 10 granddaughter | 11 where's his bum | 12 next door | 13 night | 14 phone | 15 cutaway | 16 got it | 17 ping | 18 I cut | 19 whole | 20 bum | 21 giraffe | 22 end
CUT=[0,4.10,5.30,7.20,9.15,9.95,10.75,11.45,13.40,14.50,16.50,19.25,20.85,23.25,25.05,28.30,29.02,29.60,30.75,32.60,34.35,36.35,38.70]
T_K=[25.15+.155*i for i in range(len(KT))];T_C1,T_C2=26.92,29.10;T_PING=29.85
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def off(*L):
    for q in L:fill(q,(0,0,1),(0,0,0),0,1,'#ffffff')
def vis(o,v):o.hide_render=not v
NOV=-9
def env(k,t,his='el',my='jun',g=1.0,sway=True):
    use('A');snow={'win':.95,'jan':.55,'ngt':.95,'dec':.8}.get(k,0);warm={'oct':.07,'nov':.03}.get(k,0)
    e,c,az,el,wc,wk,sk={'sep':(5.2,'#ffe0a8',-146,40,'#bfe0ff',.50,'sep'),'oct':(4.8,'#ffc98a',-140,28,'#ffe0c4',.46,'oct'),'nov':(4.0,'#ffd8a8',-120,30,'#d8e2f4',.50,'oct'),'dec':(4.6,'#fff0dc',-150,34,'#d5e4ff',.52,'jan'),'win':(2.2,'#fff2e4',-150,40,'#d6e0f6',.78,'win'),'jan':(5.2,'#ffe2b8',-156,32,'#cfe4ff',.52,'jan'),'ngt':(1.15,'#86a4ff',-60,44,'#3a56b8',.20,'ngt')}[k]
    day(e,c,(0,0,1.5),az,el,t,1,win=False);world(wc,wk);off(FL,F2,F3)
    for q,o in SKY.items():vis(o,q==sk)
    for a,b in WN:vis(a,k!='ngt');vis(b,k=='ngt')
    vis(WME,k=='ngt' and t>=23.80);tree(FPR,snow>.5 and k!='ngt');vis(SNG,snow>.5);vis(RSN,snow>.5);vis(LIT.o,k in('oct','nov'))
    vis(HIS.o,his=='el');vis(cHIS,his=='el');vis(BXL.o,his=='box');vis(cBL,his=='box');vis(MYE.o,my=='el');vis(cMYE,my=='el');vis(BXR.o,my=='box');vis(cBR,my=='box');vis(JUN.o,my=='jun');vis(cJ,my=='jun')
    HIS.paint(snow,warm);MYE.paint(snow*.35);JUN.paint(snow*.62,warm*1.6);BXL.paint(0,warm);GF.paint(snow*.5)
    if his=='box':BXL.set()
    if my=='jun':jungle(g,t if sway else 0)
    EARE.scale=(1,1,1);vis(EARF.o,his=='el');vis(cEAR,his=='el');EARF.paint(snow*.25);ear(-.16*max(0,math.sin(t*3.1))**3)
    tree(EYE,his=='el');EYE.scale=(1,1,1);tree(TAIL,my=='el');TAIL.rotation_euler=(.42*math.sin(t*9),-.45,0)
    for q in(GF.o,cG):vis(q,False)
    tree(GEY,False);tree(ROB,his=='el' and k in('dec','win','jan'));ROB.location=(-1.80,-.02,2.845);ROB.rotation_euler=(0,0,0);RHD.rotation_euler=(.25*math.sin(math.floor(t*1.7)*2.1),0,.7*math.sin(math.floor(t*1.7)*1.3))
    ate=my=='jun' and g>.5 and k not in('sep',);tree(BIK,ate);BIK.location=(.66,-1.16,.02);BIK.rotation_euler=(-.10,0,.30);tree(GAT,ate);GAT.location=(1.52,-.98,0);GAH.rotation_euler=(0,0,0);tree(GA2,False)
    tree(PSM,False);tree(PCAP,False);[vis(q,False) for q in LET];tree(POST,True);tree(ART.P,False);tree(KID,False);tree(KLG,False);tree(LAD,False);tree(SIL,False);tree(SHA.P,False);tree(SHM.P,False)
    for S_ in(SHA,SHM):
        for a in S_.A:vis(a.o,False);tree(a.h,False)
    GRD.location=(0,-4.4,-.10)
def shears(S_,loc,rot,op,**k):
    tree(S_.P,True)
    for a in S_.A:vis(a.o,True);tree(a.h,True)
    S_.set(loc,rot,op,**k)
def snip(t,f=3.4):return .06+.26*abs(math.sin(t*math.pi*f))
WIDE=((-.02,-8.5,1.75),(-.02,0,1.30))
def arthur(x,y,rz=0,nod=0,yaw=0,lean=.03,t=0,arms=None):
    tree(ART.P,True);ART.at(x,y,.90+.0,rz,nod=nod,yaw=yaw,lean=lean);ART.arms(*(arms or (((-.27,.02,.17),(-.25,.12,-.06)),((.27,.02,.17),(.25,.12,-.06)))))
def kidon(*a,**k):tree(KID,True);tree(KLG,True);kid(*a,**k)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH_.location=(bz,0,0);h=h0+(h1-h0)*z;co.location=V((100+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s==0:
        env('jan',t);z=sm((t-1.72)/.95);z0=sm(t/1.9);z1=sm((t-2.6)/1.6);p=L_((-1.10,-5.1,2.42),(-1.10,-4.7,2.34),z0).lerp(V((0,-10.9,1.95)),z);q=V((-1.10,0,1.92)).lerp(V((0,0,1.22)),z);look(p+V((0,.45*z1,0)),q,46,None,6)
        h=abs(math.sin(max(0,t-.5)*9))*.05*(.5<t<1.2);ROB.location=(-1.80,-.02,2.845+h)
    elif s==1:
        use('B');day(4.0,'#ffe0b0',(20,0,1.25),-128,36,t,.8);world('#ffe6d2',.45);fill(FL,(19.5,-1.6,1.9),(20,0,1.25),6,.7,'#fff0dc');off(F2,F3)
        SHB.P.location=(0,-.045,1.10);SHB.P.rotation_euler=(pi,0,.0);SHB.P.rotation_euler=(0,pi,0);SHB.P.rotation_euler=(0,0,0)
        for (e,q) in SHB.h:e.rotation_euler=(0,q*.16,0)
        SPI.location=(.03+.006*math.sin(t*3),-.008,.05-.055*sm(r/1.1));[setattr(n_,'rotation_euler',((.05*math.sin(t*4+i)),n_.rotation_euler.y,0)) for i,n_ in enumerate(NTS)];z=sm(r/1.2);look(L_((20.05,-1.32,1.22),(20.01,-1.16,1.215),z),(20.0,0,1.205),46,None,8)
    elif s==2:env('sep',t,'box','box');tree(GA2,True);tree(GAT,True);GA2.location=(-1.98,-.3,0);GAT.location=(1.98,-.3,0);z=OUTC(r/1.9);look(L_((0,-9.3,1.9),(0,-8.7,1.8),z),(0,0,1.35),46,None,6)
    elif s==3:
        env('sep',t,'el','box');vis(BXL.o,True);tree(EYE,False);vis(EARF.o,False);vis(cEAR,False);tr=7.30+1.35*np.clip((BXL.P[:,0]+1.8)/1.8,0,1)+.22*BXL.r+.10*np.sin(BXL.P[:,2]*5);fly(BXL,BXL.P,tr,t,.09)
        x=-1.75+1.75*min(1,max(0,(t-7.25)/1.4));z_=2.45+.18*math.sin(t*6);shears(SHA,(x*.55-.42,-2.9,z_-.42),(-.30,.25,0),snip(t),elb=((-.30,-.10,-.75),(.30,-.10,-.75)),sh=((-.42,-.5,-1.7),(.42,-.5,-1.7)));z=sm(r/1.9);look(L_((-1.05,-5.6,2.20),(-1.02,-5.3,2.15),z),(-1.02,0,1.80),46,None,6)
    elif s==4:
        env('oct',t,'el','box');tree(EYE,False);a=(t-9.20)/.20;EARE.scale=(max(.02,1.08*back(a)) if a>0 else .02,)*3;ear(-.42*abs(damp(t-9.32,3.2,9)));z=OUTC(r/.8);look(L_((-.95,-3.1,2.25),(-.93,-2.85,2.22),z),(-.72,0,2.06),46,None,6)
    elif s==5:
        env('nov',t,'el','box');a=(t-10.05)/.22;EYE.scale=(max(.01,1.15*back(a)) if a>0 else .01,)*3;z=OUTC(r/.8);look(L_((-1.20,-2.05,2.30),(-1.18,-1.80,2.28),z),(-1.10,0,2.20),46,None,6)
        h=sm((t-10.30)/.3);tree(SHA.A[1].h,True);vis(SHA.A[1].o,True);g_=V((-1.02,-.53,2.17)).lerp(V((-.60,-1.1,1.75)),h)+V((0,-.10,0))*(1-sm((t-9.95)/.12));SHA.A[1].set(g_+V((.55,-.75,-.70)),g_+V((.30,-.35,-.35)),g_)
    elif s==6:
        env('dec',t,'el','box');a=OUTC((t-10.80)/.28);ROB.location=V((-2.5,-.3,3.5)).lerp(V((-1.80,-.02,2.845)),a);ROB.rotation_euler=(0,.5*(1-a),0);z=OUTC(r/.7);look(L_((-1.50,-3.3,2.45),(-1.50,-3.05,2.47),z),(-1.48,0,2.34),46,None,6)
    elif s==7:
        gr=.25+.75*sm((t-11.50)/.75);env('dec',t,g=gr);tree(BIK,True);z=sm((t-12.15)/.5);look(L_((.86,-5.9,1.75),(.76,-3.45,1.02),z),L_((.90,0,1.45),(.80,-1.1,.74),z),46,None,6);BEL.scale=(1+.25*abs(damp(t-12.62,5,40)),)*3;WH1.rotation_euler=(0,-t*.8,0)
    elif s==8:
        env('dec',t);b=damp(t-13.62,3.5,16);GAH.rotation_euler=(0,0,.05*b);GAT.rotation_euler=(0,.03*b,0);z=OUTC(r/1.0);look(L_((1.72,-4.1,1.15),(1.72,-3.75,1.10),z),(1.74,-.5,.92),46,None,6)
    elif s==9:
        env('dec',t);tree(PSM,True);PSM.scale=(1.35,)*3;PSM.location=(.90,-1.18,1.66);legs(t,1);tree(PCAP,True);PCAP.scale=(1.35,)*3;PCAP.location=(.96,-1.22,2.28+.012*math.sin(t*9));PCAP.rotation_euler=(.10,.16+.05*math.sin(t*9),.3);[vis(q,True) for q in LET];tree(BIK,False);z=OUTC(r/1.6);look(L_((.90,-5.5,1.70),(.90,-5.1,1.62),z),(.92,-.9,1.42),46,None,6)
    elif s==10:
        env('win',t);arthur(-.52,-3.3,0,nod=-.06,yaw=.30*sm((t-17.9)/.5),t=t);kidon(.10,-3.15,0,nod=-.10,yaw=-.2+.5*sm((t-18.3)/.5));z=sm(r/2.7);look(L_((-.05,-10.7,1.80),(-.05,-10.1,1.75),z),(-.05,0,1.20),46,None,7)
    elif s==11:
        env('win',t);l=sm((t-19.35)/.45);kidon(-.22+.22*l,-3.1,-.0,nod=-.06,yaw=-.45*l,tilt=.30*l);z=sm(r/1.6);look(L_((-.12,-5.9,1.36),(-.02,-5.55,1.34),z),(.02,-3.1,1.27),46,2.5,5)
    elif s==12:
        env('win',t);y_=-.95*sm((t-21.0)/.35)*(1-sm((t-22.25)/.4));arthur(-.34,-3.1,0,nod=-.04-.16*sm((t-22.35)/.4),yaw=y_,t=t);kidon(.26,-3.05,0,nod=-.10,yaw=.55*sm((t-21.1)/.4)*(1-sm((t-22.3)/.4))-.3*sm((t-22.3)/.4));z=sm(r/2.4);look(L_((-.02,-6.1,1.62),(-.02,-5.75,1.60),z),(-.03,-3.1,1.34),46,2.7,5)
    elif s==13:
        env('ngt',t,g=.5);fill(FL,(-2.6,-3.2,4.0),(-.6,0,1.9),60,1.2,'#9fb8ff');z=sm(r/1.8);look(L_((0,-10.9,1.9),(0,-10.4,1.85),z),(0,0,1.24),46,None,6)
    elif s in(14,16):
        use('P');i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#5a68c8',.34);fill(FL,(100.5,.5,.8),(100,0,0),2.8,.35,'#ffb878');fill(F2,(99.4,-.3,.7),(100,0,0),1.2,.3,'#8fc0ff');off(F3);b=0<=t-T_C2<.12;phoneP(sm((t-25.05)/2.6),(0,.022),.300,.248,.0005*math.sin(t*130)*b)
    elif s==15:
        env('ngt',t);fill(FL,(-2.6,-3.2,4.0),(-.9,0,2.1),70,1.2,'#9fb8ff');EYE.scale=(1,1,1);z=sm(r/.7);look(L_((-1.15,-4.2,2.35),(-1.12,-4.0,2.33),z),(-.98,0,2.0),46,None,6)
    elif s==17:
        env('jan',t);tree(SIL,True);on=t>=T_PING;b=0<=t-T_PING<.38;show(SC2,'l1' if on else 'l0');P2e.location=(.0012*math.sin(t*140)*b,0,1.0);fill(FL,(.1,-5.6,1.5),(.62,-4.6,1.08),1.6,.4,'#fff2e0');z=OUTC(r/1.2);look(L_((.62,-5.13,1.14),(.62,-5.03,1.115),z),(.62,-4.58,1.085),50,None,7)
    elif s==18:
        env('jan',t);vis(MYE.o,True);vis(cMYE,True);vis(cJ,t<30.95);P_=JUN.P;tr=30.85+1.25*np.clip(P_[:,0]/1.9,0,1)+.20*JUN.r+.10*np.sin(P_[:,2]*5);fly(JUN,P_,tr,t,.10);tree(BIK,False);tree(GAT,False);x=.05+1.6*min(1,max(0,(t-30.8)/1.35));shears(SHM,(x*.55+.34,-3.3,1.86+.16*math.sin(t*6)),(-.30,-.22,0),snip(t,3.8),elb=((-.30,-.10,-.75),(.30,-.10,-.75)),sh=((-.42,-.5,-1.7),(.42,-.5,-1.7)));z=sm(r/1.9);look(L_((.95,-5.9,2.0),(.90,-5.6,1.95),z),(.80,0,1.62),46,None,6)
    elif s==19:env('jan',t,my='el');tree(GA2,True);tree(GAT,True);GA2.location=(-2.05,-.3,0);GAT.location=(2.05,-.3,0);z=OUTC(r/2.0);look(L_((0,-11.8,1.95),(0,-10.6,1.85),z),(-.02,0,1.22),46,None,6)
    elif s==20:env('jan',t,my='el');tree(POST,False);z=sm((t-34.50)/1.35);p=V((1.0,0,1.78))+V((math.cos(-pi/2+.02+1.33*z),math.sin(-pi/2+.02+1.33*z),0))*(5.0+.1*z);look(p,L_((.62,0,1.62),(1.0,0,1.60),z),46,None,6)
    elif s==21:
        env('jan',t,my='el');[vis(q,True) for q in(GF.o,cG)];tree(GEY,True);tree(LAD,True);LAD.location=(-.22,1.02,0);LAD.rotation_euler=(-.06,0,0);z=sm((t-36.55)/1.0);ART.P.scale=(1,1,1);tree(ART.P,True);ART.at(-.16,.72,3.25,.20,nod=-.05,yaw=.45,lean=.05);o=snip(t,2.6);M_=V((-.52,1.02,3.86));tree(SHA.P,True);SHA.set(M_,(-.25,-.95,0),o);[(vis(a.o,False),tree(a.h,False)) for a in SHA.A];ART.arms(((-.30,.16,.30),(-.26,.34,.50)),((.30,.10,.22),(.10,.36,.42)))
        look(L_((-.95,-4.9,1.9),(-.66,-5.3,2.50),z),L_((-.95,0,1.75),(-.68,1.0,2.86),z),46,None,6)
    else:
        env('jan',t,my='el');[vis(q,True) for q in(GF.o,cG)];tree(GEY,True);j=max(0,math.sin((t-38.9)*7.2))*.13*(39.0<t<41.2);arthur(-.62,-3.3,0,nod=-.08,yaw=-.35*sm((t-40.0)/.4),t=t);kidon(.05,-3.15,0,nod=-.12,yaw=.1*math.sin(t*2),dz=j);z=sm(r/4.2);tree(GA2,True);tree(GAT,True);GA2.location=(-2.15,-.3,0);GAT.location=(2.15,-.3,0);look(L_((-.10,-10.9,1.90),(-.10,-11.5,1.95),z),(-.10,0,.86),46,None,7)
    return s
FAST=[(.4,1.3),(1.72,2.9),(7.2,9.15),(9.95,11.2),(11.45,12.8),(13.5,14.4),(14.5,16.4),(30.75,32.6),(32.6,33.1),(34.4,36.0),(36.5,37.6),(39.0,41.2)]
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
