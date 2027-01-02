import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;c=S.cycles;c.transparent_max_bounces=8;c.max_bounces=3;c.diffuse_bounces=1;c.glossy_bounces=2;c.caustics_reflective=c.caustics_refractive=False;c.denoising_quality='BALANCED'
for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
FPS=24;LEN=50.1
# 0 the first theft | 1 for a girl | 2 pegs | 3 flip-flop | 4 toothbrush | 5 never saw a thing | 6 hallway | 7 blue | 8 waits | 9 moves a peg | 10 a card | 11 card | 12 last year's | 13 he waited | 14 candle out | 15 phone | 16 cutaway | 17 got it | 18 ping | 19 my hallway | 20 plate | 21 Dave | 22 so did she | 23 end
CUT=[0,2.72,4.36,5.42,6.61,7.86,9.51,12.55,13.40,14.60,17.77,20.55,22.90,24.10,27.35,29.22,32.56,33.43,34.36,35.85,38.62,42.00,43.92,46.12]
T_K=[29.50+.235*i for i in range(len(KT))];T_C1,T_C2=31.85,33.50;T_PING=34.44
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def sg(t,a,b):return sm((t-a)/(b-a))
def keys(t,*K):   # (time, value) smooth steps
    v=K[0][1]
    for (a,x),(b,y) in zip(K,K[1:]):
        if t>=a:v=x+(y-x)*sm((t-a)/(b-a))
    return v
def vis(o,v):o.hide_render=not v
def off(*L):
    for q in L:fill(q,(0,0,1),(0,0,0),0,1,'#ffffff')
def lookr(a,b,lens,f=None,fs=6,r=0):look(a,b,lens,f,fs);co.rotation_euler=(co.rotation_euler.to_matrix()@Matrix.Rotation(r,3,'Z')).to_euler()
GRP=[LN,SHE.o,TOW.o,TO2.o,ME,WI,TB,BW,HW,HO,SHED,DV.P,MEM.P,LEG,ENV2,HND,HNP,CRD]
col=CA
FFA=flip(A,BL);FFB=flip(A,BL)
STI=empty('sti',(0,0,0));tube('st',[(-.15,0,0),(0,.006,0),(.16,0,.004)],.0032,mat('stm','#8a5a30',.8),STI,rad=[.7,1.2,.5]);MA.grip('stick',STI)
def env(k,*on,x=0):   # light, sky and which corner of the garden exists
    use('A');e,cl,az,el,wc,wk,sk={'noon':(4.9,'#ffdca0',-128,44,'#ffe9c8',.62,'day'),'back':(5.4,'#ffd08a',62,34,'#ffe4c4',.80,'day'),'morn':(4.8,'#ffcf90',-140,26,'#ffe6cc',.62,'day'),'dusk':(1.7,'#ff9a5a',-20,14,'#d08a98',.60,'dusk'),'gold':(4.4,'#ffb868',-140,26,'#ffd0b0',.62,'dusk'),'ngt':(.5,'#b8a0e0',-60,40,'#4a3060',.26,'ngt')}[k]
    day(e,cl,(x,0,1),az,el,0,1,win=False);world(wc,wk);off(FL,F2,F3);CL1.energy=0
    for q,o in SKY.items():vis(o,q==sk)
    for g in GRP:(tree(g,g in on) if g.type=='EMPTY' else vis(g,g in on))
    MA.pose(on=False);FE.pose(on=False);tree(FFA,False);tree(FFB,False)
    for m_ in(MA,FE):pass
    if BW in on:blu(0);tree(MP,False);tree(EN1,False);vis(SHED,True);STK.set(1)
    if TB in on:tree(DN,False);tree(ENT,False);tree(MUG,False);tree(PHT,False);tree(CH1,True);tree(CH2,True);tree(FL1,False)
    if LN in on:
        for H_ in(SHE,TOW,TO2):[tree(e,False) for e,_ in H_.pg]
def man(M,x,y,z,rz=0,**k):tree(M.P,True);[vis(b,True) for b in M.B];M.at(x,y,z,rz,**k)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH_.location=(bz,0,0);h=h0+(h1-h0)*z;co.location=V((100+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s==0:
        env('back',LN,SHE.o,ME,HO);SHE.set(t);ME.location=(-.10,2.7,0);fill(FL,(1.0,-2.4,2.4),(.4,0,1.8),26,1.0,'#ffe8cc');b=(1-sg(t,.68,.86));tg=.10*abs(math.sin(t*13))*(t<.66);h=.05*abs(math.sin(pi*min(1,max(0,(t-1.68)/.3))))
        MA.pose(.630,0,LZ+.004,crouch=.052*b,yaw=-1.50+1.05*sg(t,1.75,1.95),pitch=.42-1.02*b+tg,hp=-.05+.42*b,hy=.15*b+(.6*sg(t,1.0,1.15)*(1-sg(t,1.7,1.9))),up=.5*sg(t,.8,1.0),hr=.25*sg(t,2.1,2.3),hold='peg' if t>=TP-.06 else None,beak=.30*b,hop=h if 1.68<t<1.98 else 0,tail=.35*damp(t-.70,5,20)+tg,flap=.30*sg(t,.66,.74)*(1-sg(t,.85,1.05)),k=1.12)
        z=sm((t-.66)/1.15);p=L_((.46,-1.02,1.90),(.47,-.96,1.89),sm(t/.9)).lerp(V((.44,-1.95,1.92)),z);q=V((.565,0,1.815)).lerp(V((.44,0,1.62)),z);look(p,q,46,None,7)
    elif s==1:
        env('noon',LN,HO);tl=sg(t,3.35,3.6);fill(FL,(1.3,-1.4,2.1),(.6,0,1.9),9,.5,'#fff0dc')
        MA.pose(.60,0,LZ+.004,yaw=.30-.1*tl,pitch=.50,hy=keys(t,(2.75,-.1),(3.05,.75),(3.45,.75),(3.65,-.10)),hr=.34*tl,hp=-.04,up=.35,hold='peg',lid=.04+.30*sg(t,3.55,3.75)+(.9 if 3.02<t<3.10 else 0),puff=.5*sg(t,3.5,3.9),k=1.12);z=sm(r/1.6);look(L_((.62,-.78,1.95),(.615,-.66,1.945),z),(.60,0,1.905),46,None,7)
    elif s==2:
        env('back',LN,TOW.o,TO2.o,HO);TOW.set(t-4.36);TO2.set(0);vis(TO2.o,True);[tree(e,True) for e,_ in TO2.pg];a=t-4.36;b=sg(a,.18,.40)*(1-sg(a,.54,.66));fill(FL,(.8,-2.0,2.2),(.1,0,1.7),20,1.0,'#ffe8cc')
        MA.pose(.30,0,LZ+.004,yaw=-1.45+.9*sg(a,.68,.82),pitch=.42-.92*b,hp=-.05+.35*b,up=.4*sg(a,.6,.7),hold='peg3' if a>=.52 else 'peg',tail=.3*damp(a-.55,5,20),k=1.12);z=sm(a/1.0);look(L_((.17,-1.34,1.80),(.18,-1.24,1.79),z),(.19,0,1.71),46,None,7)
    elif s==3:
        env('noon',ME,HO,x=8);ME.location=(7.60,1.7,0);ME.rotation_euler=(0,0,.25);u=min(1,max(0,(t-5.62)/.95));st=math.floor(u*4);f_=u*4-st;X=(st+sm(f_/.55))/4*.46;jx=abs(math.sin(pi*min(1,f_/.55)))*(0<u<1);fx=8.10-X
        tree(FFA,True);tree(FFB,True);FFB.location=(8.34,-.30,.045);FFB.rotation_euler=(0,0,-.12);FFA.location=(fx+.08,-.50,.045+.012*jx);FFA.rotation_euler=(0,-.10*jx,1.62)
        MA.pose(fx-.235,-.50,.035,yaw=1.56,pitch=-.32-.12*jx,hp=.28,walk=-u*4,crouch=.018,tail=.25*jx,beak=.25,k=1.15);z=sm(r/1.2);look((fx-.07+.06*(1-z),-1.58,.56),(fx-.07+.06*(1-z),-.42,.15),46,None,7)
    elif s==4:
        env('back',WI,x=-12);a=t-6.61;up_=back(min(1,a/.20))*(1-sg(t,7.62,7.80));g=sg(t,7.10,7.24);got=t>=7.24
        tree(BRB,not got);MA.pose(WX+.085,.075,1.0-.26*(1-up_),yaw=-.10-.75*g*(1-sg(t,7.34,7.46)),pitch=.42-.20*g*(1-sg(t,7.34,7.46)),hy=keys(t,(6.76,0),(6.84,.95),(6.93,.95),(7.0,-.75),(7.08,-.3),(7.14,0)),hp=-.02+.10*g,up=.5,hold='brush' if got else None,lid=.9 if 7.50<t<7.57 else .02,k=1.0);fill(FL,(WX+.3,-.9,1.7),(WX,0,1.1),9,.6,'#fff2e0');z=sm(a/1.2);look(L_((WX+.035,-.78,1.16),(WX+.035,-.72,1.155),z),(WX+.035,0,1.125),46,None,7)
    elif s==5:
        env('noon',TB,ME,x=8);tree(DN,True);tree(CH1,False);tree(CH2,False);ME.location=(8.16,2.0,0);ME.rotation_euler=(0,0,-.05);u=keys(t,(7.90,0),(8.50,.52),(8.98,.52),(9.55,1.05));w=(8.50>t or t>8.98);x=8.32-.58*u
        MA.pose(x,-.395,.748,yaw=-1.52+1.05*sg(t,8.50,8.62)*(1-sg(t,8.94,9.06)),pitch=.46,hy=.45*sg(t,8.5,8.62)*(1-sg(t,8.9,9.0)),up=.3,walk=u*4.4 if w else None,hold='env',lid=.9 if 8.74<t<8.82 else .02,k=1.12);z=sm(r/1.6);fill(FL,(7.2,-2.2,1.8),(8,-.4,.9),16,.8,'#fff0dc');look(L_((8.03,-1.66,1.18),(8.02,-1.58,1.16),z),(8.02,0,.985),46,1.25,7)
    elif s==6:
        env('noon',BW,x=16);g=sg(t,10.15,11.75);STK.set(.10+.90*g if t<11.9 else 1);fill(FL,(15.2,-1.6,1.0),(16,0,.15),3.2,.6,'#fff0dc');b=sg(t,9.65,9.85)*(1-sg(t,9.98,10.15));tn=sg(t,11.65,11.85)
        MA.pose(BX-.135+.03*b,-.235,.008,yaw=2.35-1.80*tn,pitch=.42-.62*b,hp=.20*b,up=.4*tn,hy=.35*math.sin(t*9)*(10.3<t<11.5),hold='stick' if t<9.95 else None,puff=.4*tn,hr=.18*sg(t,11.95,12.15),hop=.022*abs(math.sin((t-10.3)*9))*(10.3<t<11.5));z=sm(r/3.0);look(L_((BX+.02,-1.34,.34),(BX-.05,-1.14,.28),z),(BX-.055,0,.175),46,None,8)
    elif s==7:
        env('noon',BW,x=16);blu(1,t,12.55,.62);tree(MP,t>12.7);fill(FL,(15.2,-1.6,1.0),(16,0,.15),3.2,.6,'#fff0dc');z=sm(r/.85);look(L_((BX,-.90,.62),(BX,-.82,.60),z),(BX,-.13,.05),46,None,8)
    elif s==8:
        env('noon',BW,x=16);blu(1);tree(MP,True);fill(FL,(15.2,-1.6,1.0),(16,0,.15),3.2,.6,'#fff0dc')
        MA.pose(BX-.02,-.17,.008,yaw=.12,pitch=.50,hy=keys(t,(13.45,0),(13.62,-1.05),(13.95,-1.05),(14.12,1.0),(14.45,1.0),(14.6,.5)),up=.7,hr=.05,lid=.9 if 14.0<t<14.07 else .02);z=sm(r/1.2);look(L_((BX+.01,-1.16,.26),(BX,-1.08,.25),z),(BX,0,.165),46,None,8)
    elif s==9:
        env('noon',BW,x=16);blu(1);tree(MP,True);fill(FL,(15.2,-1.6,1.0),(16,0,.15),3.2,.6,'#fff0dc');P0=.000;k1=sg(t,14.92,15.18);k2=sg(t,16.78,17.05);px=BX+P0-.062*k1+.062*k2
        MP.location=(px-BX,-.255,.008);MP.rotation_euler=(0,0,.5*k1-.5*k2);dn=sg(t,14.64,14.84)*(1-sg(t,15.20,15.38))+sg(t,16.50,16.72)*(1-sg(t,17.06,17.24));bk=.135*(sg(t,15.48,15.98)-sg(t,16.26,16.50));hw=(15.48<t<15.98) or(16.26<t<16.50)
        MA.pose(px+.190+bk+.02*(1-dn)*0,-.255,.008,yaw=-1.50+.35*(1-dn)*(15.4<t<16.5),pitch=.40-.98*dn,crouch=.018*dn,hp=.26*dn-.02+.16*(1-dn),hr=keys(t,(15.85,0),(15.98,.50),(16.10,.50),(16.22,-.50),(16.34,-.50),(16.44,0)),up=.5*(1-dn),walk=bk*16 if hw else None,lid=keys(t,(17.25,.02),(17.38,.34)) if t>17.2 else(.9 if 15.42<t<15.48 else .02),hy=.95*sg(t,17.26,17.40),beak=.2*dn);z=sm(r/3.1)
        if 15.42<=t<16.42:look(L_((BX+.155,-1.14,.25),(BX+.155,-1.06,.24),z),(BX+.155,-.255,.115),46,None,8)
        else:look(L_((BX-.24,-.66,.17),(BX-.22,-.63,.165),z),(BX+.050,-.255,.075),46,None,7)
    elif s==10:
        env('noon',BW,HNP,x=16);blu(1);tree(MP,True);MP.location=(.0,-.255,.034);tree(EN1,True);fill(FL,(15.2,-1.6,1.2),(16,-.2,.15),3.2,.6,'#fff0dc');h=sg(t,18.35,18.95);k=sg(t,19.05,19.95);a=V((-.03,-.270,.027));b=V((.010,-.50,.325));EN1.location=a.lerp(b,k);EN1.rotation_euler=(-pi/2+.05+(pi/2-.15)*k,0,.22-.17*k);M_=Euler(EN1.rotation_euler).to_matrix()
        H_=V((BX,0,0))+EN1.location+M_@V((.083,-.003,-.045));HNP.location=(H_+V((.30,-.16,.34))).lerp(H_,h);HNP.rotation_euler=(.10,-.55+.25*k,-.35);MP.location.x=.0-.10*k;MP.location.y=-.255-.03*k
        MA.pose(BX-.215,-.02,.008,yaw=.75,pitch=.46,hy=.3-.4*k,hp=.25*(1-k)-.10*k,up=.8*sg(t,18.5,18.8),lid=.02+.34*sg(t,19.6,19.9),hr=.2*sg(t,18.9,19.2));z=sm((t-18.9)/1.2);look(L_((BX,-.98,.50),(BX,-1.10,.40),z),L_((BX-.01,-.24,.05),(BX,-.30,.245),z),46,L_((.85,0,0),(.56,0,0),z).x,8)
    elif s in(11,12):
        env('noon',BW,CRD,HNP,x=16);blu(1);CRD.location=(BX,-.62,.30);vis(CQ[0],s==11);vis(CQ[1],s==12);HNP.location=(BX+.066,-.626,.222);HNP.rotation_euler=(0,.35,-.15);fill(FL,(15.7,-1.5,.8),(16,-.62,.3),1.8,.5,'#fff4e4')
        if s==11:z=sm(r/2.3);look(L_((BX,-1.10,.288),(BX,-1.05,.290),z),(BX,-.62,.284),46,None,8);CRD.rotation_euler=(.02*math.sin(t*2),0,.02*math.sin(t*1.6))
        else:
            a=back(min(1,(t-22.97)/.18)) if t>22.97 else 0;CRD.rotation_euler=(0,0,0);MA.pose(BX-.005,-.42,.262-.20*(1-a),yaw=.0,pitch=.46,up=.4,hp=.02,hr=.28*sg(t,23.45,23.62),lid=.9 if 23.28<t<23.36 else .30*sg(t,23.5,23.7));z=OUTC(r/.9);look(L_((BX,-1.06,.340),(BX,-1.04,.352),z),(BX,-.62,.362),46,.46,14)
    elif s in(13,14):
        o_=t>=27.92;env('ngt' if o_ else 'dusk',TB,DV.P,HO,x=8);tree(DN,True);tree(FL1,not o_);ln=sg(t,27.42,27.72)*(1-sg(t,28.05,28.6))
        man(DV,7.90,-.66,.52,0,nod=-.10-.10*sg(t,26.4,26.9)*(t<27.3)-.14*sg(t,28.3,28.9)-.05*ln,yaw=keys(t,(24.45,0),(24.80,1.0),(25.45,1.0),(25.90,-.75),(26.45,-.75),(26.85,0)),lean=.06+.22*ln);DV.arms(((-.31,.10,.20),(-.17,.34,.265)),((.31,.10,.20),(.16,.34,.265)))
        fl_=.85+.15*math.sin(t*23)*math.sin(t*9.1);CLO.location=(8.14,.01,.985);CL1.energy=0 if o_ else 5.5*fl_;FL1.scale=(1,1,1+.18*math.sin(t*17));FL1.rotation_euler=(.9*ln*(t>27.7),.06*math.sin(t*5),0)
        if o_:fill(FL,(6.4,-2.0,2.6),(8,0,.9),12,.8,'#9a86d0')
        else:fill(FL,(9.6,-2.4,2.3),(8,-.4,1),24,1.0,'#ffb896')
        z=sm((t-24.1)/5.1);look(L_((8.62,-2.80,1.66),(8.48,-2.50,1.56),z),(7.97,0,.93),46,2.45,7)
    elif s in(15,17):
        use('P');i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(2.6,'#ffdca8',(100,0,0),-120,50,t,.35,win=True);world('#ffe9cc',.50);off(FL,F2,F3);CL1.energy=0;b=0<=t-T_C2<.12;phoneP(sm((t-29.22)/2.6),(0,.022),.300,.248,.0005*math.sin(t*130)*b)
    elif s==16:
        env('noon',BW,x=16);blu(1);tree(MP,True);MP.location=(.05,-.255,.008);fill(FL,(15.2,-1.6,1.0),(16,0,.15),3.2,.6,'#fff0dc');MA.pose(BX-.01,-.22,.008,yaw=.28,pitch=.50,up=.6,hr=.50*sg(t,32.72,32.86)-.95*sg(t,33.04,33.16),hy=.1,hold='peg',lid=.02);look((BX,-.80,.25),(BX,-.22,.205),46,None,8)
    elif s==18:
        env('morn',TB,x=8);tree(CH1,False);tree(CH2,False);tree(PHT,True);on=t>=T_PING;show(SCT,'l1' if on else 'l0');b=0<=t-T_PING<.38;PHT.location=(8-8+.0012*math.sin(t*140)*b,-.045,.833);PHT.rotation_euler=(pi/2-.20,0,0);MUG.location=(0,.045,.747);a=back(min(1,max(0,t-34.60)/.20)) if t>34.60 else 0
        MA.pose(8-.005,.155,.752-.16*(1-a),yaw=0,pitch=.50,up=.5,hp=.16*sg(t,34.95,35.1)*(1-sg(t,35.35,35.5)),hr=.35*sg(t,35.35,35.5),lid=.9 if 35.2<t<35.27 else .02);fill(FL,(7.6,-1.2,1.3),(8,0,.85),2.0,.4,'#fff2e0');z=OUTC(r/1.3);look(L_((8,-.52,.885),(8,-.485,.880),z),(8,-.03,.897),48,None,10)
    elif s==19:
        env('dusk',HW,x=26);g=sg(t,35.70,37.05);BST.set(.06+.94*g);z=sm(r/2.8);fill(FL,(22.5,-7,4.5),(26,0,1.0),520,2.0,'#ffb48a');fill(F2,(26,-.2,2.6),(26,-.9,0),30,.6,'#ffc070')
        for (b,q) in BU:vis(b,t>37.0+.5*q)
        for i,o in enumerate(JAR+BLN+LAN+[BT,BC1,BC2]):
            n=len(JAR+BLN+LAN);a=(t-(37.25+.95*i/n if i<n else 36.95))/.20;tree(o,a>0);q=back(a) if a>0 else .01;o.scale=(max(.01,q),)*3
        look(L_((BX+10+.55,-9.9,2.3),(26.1,-8.3,1.95),z),(26,0,1.22),46,None,7)
    elif s==20:
        hall(t);tree(BC1,False);tree(BC2,False);k1=sg(t,39.00,39.34);k2=sg(t,41.05,41.38);PL2.location=(.165-.075*k1+.075*k2,-.19,.747);sb=sg(t,39.84,40.30)-sg(t,40.55,40.95)*.75;on=(t<39.55 or t>40.72);tree(HND,on);inn=sg(t,38.62,38.92)*(1-sg(t,39.36,39.54)) if t<40 else sg(t,40.74,41.00)*(1-sg(t,41.50,41.75));HND.location=V((26+PL2.location.x+.085,.30-.19-.06,.783)).lerp(V((26.70,-.60,.95)),1-inn);HND.rotation_euler=(-pi/2+.10,.10,-.75)
        ti=keys(t,(40.12,0),(40.27,.16),(40.38,.16),(40.52,-.16),(40.64,-.16),(40.80,0));lookr(L_((26.05,-.95,1.66),(26.05,-1.60,1.80),sb),L_((26.05,.13,.72),(26.05,.14,.80),sb),46,None,7,ti)
    elif s==21:
        hall(t);w=min(1,r/.75);y=-3.55+.55*sm(w);bob=.012*abs(math.sin(r*8))*(w<1);tree(LEG,True);LEG.location=(25.80,y,bob);man(DV,25.80,y,.92+bob,-.10,nod=.05+.07*sg(t,43.0,43.4),yaw=-.18*sg(t,42.8,43.2),lean=.02);DV.arms(((-.30,.02,.16),(-.26,.14,-.08)),((.27,-.07,.15),(.075,-.185,.065)))
        tree(ENV2,True);ENV2.location=(25.80+.075+.02,y-.215,.92+.075+bob);ENV2.rotation_euler=(.04,.10,-.10);hp=sg(t,42.5,42.9);MA.pose(26.44,-2.95,.03,yaw=-1.55,pitch=.62,up=.9,hp=-.25,hr=.35*sg(t,43.1,43.3),k=1.25);z=sm(r/1.9);look(L_((26.10,-7.15,1.05),(26.08,-6.75,1.08),z),(26,0,1.02),46,4.0,7);fill(F3,(26.9,-5.2,1.3),(26.44,-2.95,.15),60,.5,'#ffe0c8')
    elif s==22:
        env('gold',BW,x=16);blu(1);tree(MP,False);fill(FL,(15.2,-1.6,1.0),(16,0,.15),4.5,.6,'#ffdcb8');u=min(1,r/.85);dr=t-44.96;se=sg(t,44.80,44.92);fx=BX+.50-.34*sm(u)
        FE.pose(fx,-.20,.008,yaw=-1.45+.15*u,pitch=.44,walk=u*4.5 if u<1 else None,hy=-.25+.5*sg(t,45.1,45.3)-.3*sg(t,45.5,45.7),hp=.12*sg(t,45.1,45.3),up=.4,lid=.9 if 45.45<t<45.53 else .03)
        MA.pose(BX-.125,-.235,.008+.0,yaw=.25+.95*se,pitch=.48,hy=-.3*(1-se),up=.3+.7*se,hold='peg' if dr<0 else None,beak=.85*sg(t,44.92,45.02),puff=.7*se,tail=.5*se,lid=0,hop=.05*max(0,math.sin(pi*(t-45.02)/.24)) if 45.02<t<45.26 else 0)
        if dr>=0:tree(MP,True);zf=max(.014,.20-4.9*dr*dr*.6);MP.location=(-.085+.02*min(dr,.3),-.285,zf);MP.rotation_euler=(0,0,1.2+3*min(dr,.24))
        z=sm(r/2.2);look(L_((BX+.01,-1.17,.27),(BX,-1.08,.255),z),(BX+.005,0,.165),46,None,8)
    else:
        hall(t);LT=.10*sg(t,47.2,48.2);man(DV,25.73,-.42,.52,0,nod=-.05,yaw=-.35*sg(t,46.8,47.3),roll=LT,lean=.05);DV.arms(((-.30,.10,.20),(-.10,.34,.26)),((.30,.04,.22),(.42,.10,.12)));man(MEM,26.27,-.42,.52,0,nod=-.02,yaw=.35*sg(t,47.0,47.5),roll=-LT,lean=.05);MEM.arms(((-.28,.10,.20),(-.10,.34,.26)),((.28,.10,.20),(.12,.34,.26)))
        u=(t-46.12)/1.85;st=.10*sg(t,46.95,47.05);x=27.05-2.35*(u if u<.45 else .45 if u<.66 else u-.21)*1.0;w_=u<.45 or u>.66;v=u<1.45
        if v:MA.pose(x,-4.55,.035,yaw=-1.5+1.0*(.45<=u<=.66),pitch=.46,up=.4,walk=(x*3.1)%1 if w_ else None,hold='env',lid=.9 if .53<u<.57 else .02,k=1.45)
        z=sm(r/4);look(L_((26,-7.05,.80),(26,-7.35,.86),z),(26,0,.74),46,L_((2.9,0,0),(6.6,0,0),sg(t,47.3,48.0)).x,7)
    return s
def hall(t):
    env('dusk',HW,x=26);BST.set(1);[vis(b,True) for b,_ in BU];[(tree(o,True),setattr(o,'scale',(1,1,1))) for o in JAR+BLN+LAN+[BT,BC1,BC2]];PL2.location=(.165,-.19,.747)
    fill(FL,(22.5,-7,4.5),(26,0,1.0),520,2.0,'#ffb48a');fill(F2,(26,-.2,2.6),(26,-.5,0),36,.6,'#ffc070');CLO.location=(25.80,.38,.98);CL1.energy=3.0*(.9+.1*math.sin(t*21));[setattr(f,'scale',(1,1,1+.15*math.sin(t*17+i))) for i,f in enumerate((FL2,FL3))]
    for i,e in enumerate(BLN):e.rotation_euler=(.03*math.sin(t*1.3+i),.05*math.sin(t*1.1+i*2),0)
    for i,e in enumerate(LAN):e.rotation_euler=(0,.05*math.sin(t*1.5+i),0)
FAST=[(.1,2.6),(2.95,3.7),(4.4,5.3),(5.6,6.6),(6.61,7.84),(7.86,9.5),(9.6,12.1),(12.55,13.35),(13.45,14.55),(14.62,17.5),(18.4,19.9),(22.95,23.7),(27.4,28.1),(32.56,33.43),(34.4,34.95),(35.85,38.5),(38.65,41.7),(42.0,42.8),(43.92,45.5),(46.12,48.4)]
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
