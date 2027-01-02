import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=49.2
# 0 hook | 1 his answer | 2 Sam upstairs | 3 going cold | 4 drumstick | 5 November | 6 wouldn't miss it | 7 Friday | 8 glass still | 9 the list | 10 at his gig | 11 ten o'clock | 12 the chair | 13 poster | 14 stairs | 15 voice note | 16 ping | 17 I ran | 18 oven gloves | 19 rename | 20 the hall | 21 mum stop | 22 end
CUT=[0,2.10,4.85,6.42,7.96,9.62,12.10,13.72,15.55,17.42,19.72,21.40,23.60,25.40,27.02,28.66,32.24,33.62,34.50,36.30,39.24,40.88,43.95]
Q=.25
UP=[(.10+Q*k,1.0 if k%2==0 else .55) for k in range(0,int(13.4/Q))]   # drums through the ceiling, until Friday
END_=[(44.0+Q*k,1.0 if k%2==0 else .55) for k in range(0,24)]
GIG=[(19.70+Q*k,1.0 if k%2==0 else .6) for k in range(0,8)]+[(34.25+Q*k,1.0 if k%2==0 else .6) for k in range(0,int((40.3-34.25)/Q))]
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def L_(a,b,u):return V(a).lerp(V(b),u)
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def off(*L):
    for q in L:fill(q,(0,0,1),(0,0,0),0,1,'#ffffff')
def last(t,H):   # seconds since the last hit, its strength
    q=[(t-h,a) for h,a in H if h<=t+1e-6];return q[-1] if q else (9,0)
def env(t,hits,lamp=1.0,**k):   # everything a shot may have hidden is switched on again here
    use('A');c=dict(pan=False,nov=False,glove=False,blob=False,pos=False,hand=False,plb=False,pla=True,fork=True,chair=False,hf=False,mum=False,mg=False,router=True,glass=True,mill=True,ph=True);c.update(k)
    for q,o in dict(pan=PAN,nov=NOV,glove=OGT,blob=BLOB,pos=POS,hand=SH,plb=PLB,pla=PLA,fork=FK,chair=KCH,hf=HF,glass=GL,mill=MIL,mum=MA.P,router=RT).items():tree(o,c[q])
    tree(PHE,c['ph']);[tree(q,c['mg']) for q in MG];ripple(t,hits);a,g=last(t,hits);d=damp(a,6,34)*g
    LP.rotation_euler=(.03*math.sin(t*2.1)*min(1,len(hits)),.045*math.sin(t*2.9)*min(1,len(hits))+.02*d,0);LP.location.z=1.30+.004*d;GL.location.z=.0016*abs(d);PLA.location.z=.0030*abs(damp(a,9,30))*g;FK.rotation_euler=(0,0,.10+.012*d);pl.energy=9*lamp
    for i,o in enumerate(LED):o.hide_render=not(math.sin(t*(9+i*3.7)+i*2)>-.3) or not c['router']
    return d*.0016
def kit(t):
    world('#8ea6ff',.34);day(0,'#ffffff',(0,0,0),0,40);fill(FL,(-1.1,-1.2,1.3),(0,.05,.1),13,.8,'#ffe6c4');fill(F2,(1.1,-.5,.9),(.1,.6,.3),6,.6,'#ffd0a0');off(F3)
def scr(k):show(SCR,k)
def drums(t,H,play=1.0):   # Sam plays: two-bone arms, sticks that stop on the skins
    a,g=last(t,H);nx=[h-t for h,_ in H if h>t];n_=nx[0] if nx else 9;k=[i for i,(h,_) in enumerate(H) if h<=t+1e-6];i=k[-1] if k else 0
    up=lambda a,n:min(1,a/.10)*min(1,n/.09) if a+n<1 else .5
    u=up(a,n_);s=i%2==0;R_up=.05+.13*u;L_up=.05+(.26*u if not s else .16+.1*math.sin(t*12))
    [setattr(o,'hide_render',False) for o in LEG];SAM.at(0,1.76,.52+.012*abs(damp(a,8,20)),pi,nod=-.22*math.exp(-a*9)+.05,yaw=.22*math.sin(t*3.1),roll=.10*math.sin(t*6.28),lean=.10+.03*math.sin(t*6.28))
    big_=i%8==0 and a<.30;rh=V((.33,.36,.48+R_up)) if not big_ else V((.40,.50,.66+R_up*.6));lh=V((-.22,.34,.28+L_up))
    SAM.arms(((-.33,.06,.16+.05*u),lh),((.36,.10,.22+.06*u),rh))
    for o,h,uu,q in zip(STK,(lh,rh),((L_up-.05)/.26,u),(-1,1)):
        p=V((-h.x,1.76-h.y,.52+h.z));dr=V((q*.30,-.75,-.30+1.45*uu)).normalized();o.location=p-dr*.05;o.rotation_euler=dr.to_track_quat('Z','Y').to_euler()
    CY1.rotation_euler=(.22*math.exp(-(t-H[i-i%8][0])*2.2)*math.sin((t-H[i-i%8][0])*15),0,0) if H else (0,0,0);CY2.rotation_euler=(.03*math.sin(t*5),0,0);HH.location.z=.86-.010*(a<.06)
def stage(t,a=1.0,warm=1.0):   # lamps of the town hall
    use('G');tree(MPH,False);[tree(c_,True) for c_ in FRC];[o_.__setattr__('hide_render',False) for o_ in STK];day(0,'#ffffff',(0,0,0),0,40);world('#3a2a9a',.10+.08*a);p=.75+.25*math.exp(-last(t,GIG)[0]*7)
    fill(FL,(58.3,2.9,2.7),(60,1.5,.9),190*a*p,.35,'#ff2fa0');fill(F2,(61.7,2.9,2.7),(60,1.5,.9),170*a*p,.35,'#28d0ff');fill(F3,(60.2,-1.0,2.9),(60,1.5,.8),95*warm,.35,'#ffe0b0')
    for i,o in enumerate(LMP):o.hide_render=a<.3 or (i+int(t/Q))%3==2
def people(gs=True,bk=True,empty_=True):
    for e,_ in GS:tree(e,gs)
    for e,_ in BK_:tree(e,bk)
def gloves(on):tree(GV,on)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];z=sm(r/d)
    if s==0 and t>=1.12:   # Sam from straight above
        use('R');day(0,'#ffffff',(0,0,0),0,40);world('#7a6aff',.36);fill(FL,(58.4,2.6,2.9),(60,1.4,.6),70,.7,'#ffd0a0');fill(F2,(61.7,.4,2.6),(60,1.2,.6),50,.5,'#ff8ad0');off(F3);drums(t,UP);tree(SPH,False);SS1.hide_render=True;gloves(False);tree(SAM.P,True);zz=sm((t-1.12)/.98)
        co.location=(60.0,1.46,3.05-.22*zz);co.rotation_euler=(0,0,pi+.10-.16*zz);cam.lens=46;cam.dof.focus_distance=2.0;cam.dof.aperture_fstop=8;return fin(s,t)
    if s in(0,1):
        b=env(t,UP);kit(t);lean();scr('w1');PHE.location.z=abs(b);MIL.location.z=0
        scr('w1' if t<2.10 else 'wa' if t<2.60 else 'wb' if t<2.90 else 'w1b' if t<3.55 else 'w1')
        if s==0:z=sm(r/2.1);PLA.location.z*=2.2;LP.rotation_euler=(.05*math.sin(t*5),.13*math.sin(t*5.2+.6),0);look(L_((.035,-.62,.255),(.02,-.56,.235),z),L_((.0,.04,.142),(0,.05,.146),z),44,.66,5)
        else:z=sm(r/1.2);look(L_((.0,-.43,.185),(.0,-.345,.172),z),L_((0,.07,.108),(0,.08,.112),z),46,None,6)
    elif s==2:
        use('R');day(0,'#ffffff',(0,0,0),0,40);world('#7a6aff',.34);fill(FL,(58.2,3.0,2.5),(60,1.6,.9),60,.7,'#ffd0a0');fill(F2,(61.6,.2,2.4),(60,1.2,.8),46,.5,'#ff8ad0');fill(F3,(60,2.4,2.8),(60,-.7,1.2),30,.8,'#9ab0ff');drums(t,UP);tree(SPH,False);SS1.hide_render=True;gloves(False);tree(SAM.P,True)
        z=OUTC(r/1.5);look(L_((60.72,3.35,1.95),(60.55,3.05,1.80),z),L_((59.98,1.0,.86),(59.98,1.05,.88),z),38,2.0,6)
    elif s==3:
        env(t,UP);kit(t);lean(0,.16);scr('w2b' if t>=7.05 else 'w1');MIL.location.x=.14;z=OUTC(r/1.4);look(L_((-.06,-.60,.34),(-.05,-.52,.29),z),L_((-.02,-.03,.06),(-.025,-.03,.06),z),46,None,6)
    elif s==4:
        env(t,UP,hand=True,fork=False);kit(t);lean(0,.16);scr('w2' if t>=8.52 else 'w2b');MIL.location.x=.14;u=sm((t-8.30)/.75);a0=sm((t-7.96)/.28);p=V((.155,-.15,.150)).lerp(V((.165,-.16,.245)),u);p+=V((.20*(1-a0),-.05*(1-a0),.05*(1-a0)));SH.location=p;SH.rotation_euler=(.25*math.sin((t-8)*9)*(1-u)*a0,.0-.10*u,.15);z=sm(r/1.66);look(L_((.06,-.70,.245),(.06,-.66,.262),z),L_((.062,-.10,.100),(.065,-.10,.128),z),41,None,6)
    elif s in(5,6):
        b=env(t,UP,nov=True,pla=False,fork=False);kit(t);world('#ffb890',.34);fill(FL,(-1.1,-1.2,1.3),(0,.05,.1),15,.8,'#ffd8a8');lean();MIL.location.x=.012;scr('w3' if t<12.72 else 'w4');PHE.location.z=abs(b)
        if s==5:z=OUTC(r/2.2);look(L_((.05,-.52,.205),(.03,-.40,.180),z),L_((0,.05,.100),(0,.07,.108),z),46,None,6)
        else:z=OUTC(r/1.5);look(L_((-.03,-.40,.180),(-.02,-.345,.172),z),L_((0,.07,.108),(0,.08,.112),z),46,None,6)
    elif s==7:
        env(t,[]);kit(t);lean(0,.16);scr('w5');MIL.location.x=.14;k=(t-13.70)/.30;f=min(1,max(0,k));PLA.location=(0,-.150,.34*(1-f**2));PLA.rotation_euler=(0,0,-1.2*(1-f));sq=damp(t-14.00,12,40);PLA.scale=(1+.035*sq,1+.035*sq,1-.07*sq);FK.location.z=.012*abs(damp(t-14.00,9,24));z=OUTC(r/1.8);look(L_((.03,-.66,.42),(.02,-.58,.36),z),L_((0,-.08,.070),(0,-.08,.068),z),44,None,6);return fin(s,t)
    elif s==8:   # I'm waiting. Nothing moves
        env(t,[],chair=True,mum=True,ph=True);kit(t);fill(FL,(-1.3,-1.5,1.5),(0,-.2,.2),20,.8,'#ffe6c4');lean(.0,.12);MIL.location.x=.14;KCH.location=(.05,.88,-.74);KCH.rotation_euler=(0,0,pi);scr('w5' if t<16.25 else 'w5b');PLA.location.y=-.03
        MA.at(-.13,-.66,-.28,-.10,nod=-.02-.06*sm((t-16.4)/.5),yaw=.10-.30*sm((t-16.3)/.45),lean=.05);MA.arms(((-.32,.10,.14),(-.14,.33,.30)),((.32,.10,.14),(.12,.34,.30)));MA.S.hide_render=True;z=sm(r/1.9);look(L_((.10,-1.95,.66),(.09,-1.80,.62),z),L_((.02,.10,.14),(.02,.10,.15),z),42,1.9,6)
    elif s==9:
        env(t,[]);kit(t);lean();MIL.location.x=.012;scr('w5b');z=sm(r/2.3);look(L_((.0,-.40,.180),(.0,-.315,.166),z),L_((0,.07,.108),(0,.082,.112),z),46,None,6)
    elif s==10:
        stage(t,1,.55);people(True,True);tree(MUMP,True) if 0 else None;gloves(False);drums(t,GIG);tree(SAM.P,True);tree(SPH,False);SS1.hide_render=True;fill(F3,(60.3,-.9,2.6),(60,-1.75,-.2),110,.22,'#ffe6b8');z=OUTC(r/1.7);fill(F2,(61.7,2.9,2.7),(60,1.5,.9),90,.35,'#7a8cff');look(L_((60.66,3.25,2.22),(60.52,2.95,2.02),z),L_((60.09,-1.7,-.16),(60.06,-1.7,-.20),z),52,4.6,7)
    elif s==11:
        env(t,[],.25);world('#5a78d8',.20);day(0,'#ffffff',(0,0,0),0,40);fill(FL,(-1.1,-1.2,1.3),(0,.05,.1),4,.8,'#8fb0ff');fill(F2,(1.0,.3,.9),(.1,.1,.1),2.5,.4,'#ffb060');off(F3);lean();MIL.location.x=.012;scr('w5b' if t<22.45 else 'w6');z=sm(r/2.2);look(L_((.0,-.43,.185),(.0,-.345,.170),z),L_((0,.07,.106),(0,.08,.111),z),46,None,6)
    elif s==12:
        stage(t,.12,0);people(False,False);gloves(False);tree(SAM.P,False);tree(SPH,False);world('#4a50b8',.16);fill(F3,(60.5,-.7,2.3),(60,-1.75,-.2),80,.20,'#ffe6b8');z=sm(r/1.8);look(L_((60.26,.15,.52),(60.16,-.25,.36),z),L_((60.02,-1.80,-.10),(60,-1.85,-.10),z),46,None,5)
    elif s==13:
        env(t,[],pos=True,ph=False,mill=False,glass=False,router=False,pla=False,fork=False);kit(t);fill(FL,(-.6,-.6,1.3),(.44,1.16,.8),14,.7,'#ffe6c4');a=t-25.55;k=OUTC((t-25.40)/.16);POS.location=(.44+.25*(1-k),1.165-.12*(1-k),.60+.10*(1-k));POS.rotation_euler=(0,.35*(1-k)+.06*damp(a,5,22),0);z=OUTC(r/1.5);look(L_((.42,-.55,1.05),(.43,-.35,1.0),z),L_((.44,1.16,.945),(.44,1.16,.925),z),46,None,6)
    elif s==14:
        use('B');world('#fff0d8',.42);day(4.0,'#fff0cc',(20,.6,.7),-118,46,t,1.0);fill(FL,(20.0,-1.6,1.9),(20,.7,.5),22,.9,'#fff2e0');off(F2,F3);u=sm((t-27.02)/.5);b_=.012*abs(math.sin(u*pi*1));MB.at(.03,.66,.555+.86+b_,.10,nod=.10+.10*sm((t-27.5)/.3),yaw=.42*math.sin((t-27.5)*4.2)*(t>27.5),lean=.03);sc_=.012*math.sin(t*26)*(t>27.6);MB.arms(((-.30,-.02,.16),(-.24,.10,-.10)),((.38,.02,.50),(.115+sc_,-.035,.80+sc_)))
        z=OUTC(r/1.5);look(L_((20.05,-2.75,1.72),(20.03,-2.45,1.66),z),L_((20.0,.60,1.63),(20,.60,1.65),z),34,None,7)
    elif s==15:
        b=env(t,[],pan=True,glove=True,blob=True,pla=False,fork=False,glass=False);kit(t);lean();MIL.location.x=.05;PAN.location=(-.165,.17,0);scr('m0' if t<29.9 else 'm1' if t<30.35 else 'm2' if t<31.15 else 'm3');z=sm(r/2.2);p0=L_((.03,-.47,.20),(.0,-.335,.170),z);look(p0,L_((0,.06,.104),(0,.082,.115),z),46,None,6)
    elif s==16:
        env(t,[],pan=True,glove=True,pla=False,fork=False,glass=False);kit(t);b=0<=t-32.98<.40;lean(.0011*math.sin(t*150)*b,.062,.0008*abs(math.sin(t*110))*b);MIL.location.x=.05;scr('l1' if t>=32.98 else 'l0');z=OUTC(r/1.2);look(L_((.03,-.46,.20),(.0,-.36,.175),z),L_((0,.06,.100),(0,.075,.108),z),46,None,6)
    elif s==17:
        env(t,[],chair=True,ph=False,mill=False,mum=True,mg=True);kit(t);a=sm((t-33.66)/.45);KCH.rotation_euler=(-1.45*a*a,0,pi);KCH.location=(-.16,.80+.10*a,-.74);LP.rotation_euler=(.10*math.sin((t-33.6)*7),.20*math.sin((t-33.6)*6+.5),0);PLA.rotation_euler=(.05*damp(t-33.6,2,26),.05*damp(t-33.62,2,26),8*OUTC((t-33.6)/1.0));GL.rotation_euler=(.12*damp(t-33.66,3,20),0,0)
        u=max(0,t-33.62);x=-.16+2.1*u*u+.12*u;st=math.sin(u*19);MA.at(x,.74,.13+.030*abs(st),-.95,nod=.05,yaw=-.1,lean=.26,roll=.05*st);MA.S.hide_render=False
        for a_,g_ in zip(MA.A,MG):g_.parent=a_.h;tree(a_.h,True) 
        MA.arms(((-.34,.10,.30),(-.30,.34,.52+.16*st)),((.34,.10,.30),(.30,.34,.52-.16*st)));z=OUTC(r/.8);look(L_((.0,-1.32,.62),(.05,-1.22,.58),z),L_((.0,.25,.22),(.08,.25,.24),z),36,None,7);return fin(s,t)
    elif s==18:
        stage(t,1,.7);people(False,False);tree(SPH,False);SS1.hide_render=True;drums(t,GIG);tree(SAM.P,True);gloves(True);tree(MPH,False);[tree(c_,False) for c_ in FRC];c=(t-34.25)/Q*.5*2*pi;w=.020+.115*(.5-.5*math.cos(c))
        for q,A_ in zip((-1,1),AR):A_.set((q*.34,-1.95,-.22),(q*.36,-1.50,.06),(q*w,-1.13,.40+.02*math.cos(c)),up='Y',roll=q*1.45)
        z=OUTC(r/1.6);look(L_((60.0,-2.05,.56),(60.0,-1.92,.52),z),L_((60,1.2,.70),(60,1.2,.66),z),40,3.1,7)
    elif s==19:
        stage(t,1,.5);people(False,False);tree(SPH,False);SS1.hide_render=True;drums(t,GIG);tree(SAM.P,True);gloves(True);tree(MPH,True);[tree(c_,False) for c_ in FRC];MPH.location=(59.985,-1.30,.42);MPH.rotation_euler=(pi/2-.16,0,.06);K_=[(36.3,'n0'),(36.85,'n1'),(37.35,'n2'),(37.85,'n3'),(38.35,'n4'),(38.85,'n5')];show(SCM,[k for q,k in K_ if t>=q-1e-6][-1])
        tp=abs(math.sin((t-36.3)*13))*(t<38.9);AR[0].set((-.30,-1.90,-.35),(-.24,-1.6,-.10),(-.085,-1.285,.335),up='Y',roll=-1.2);AR[1].set((.34,-1.9,-.30),(.30,-1.62,0),(.135,-1.385+.03*(1-tp),.345+.012*(1-tp)),up='Y',roll=1.3);z=sm(r/2.9);look(L_((60.0,-1.80,.50),(60.0,-1.74,.485),z),L_((60,-1.28,.445),(60,-1.28,.450),z),44,None,6);fill(F3,(60.2,-2.3,1.3),(60,-1.3,.4),4,.4,'#ffe0c0')
    elif s==20:
        stage(t,1,.8);people(True,True);gloves(False);drums(t,GIG);tree(SAM.P,True);tree(SPH,False);SS1.hide_render=True
        for i,(e,a) in enumerate(BK_):
            k=back((t-39.20-.10*((i*3)%7))/.28) if t>39.2 else 0;a.location.z=1.0-.42*(1-k);a.rotation_euler=(-.10,.03*math.sin(t*5+i),a.rotation_euler.z)
        z=OUTC(r/1.6);look(L_((60.0,-5.9,1.16),(60.0,-5.55,1.10),z),L_((60,0,.56),(60,0,.58),z),46,2.7,5);world('#5a4ad0',.42)
    elif s==21:
        stage(t,.8,.6);people(False,False);gloves(False);tree(SAM.P,False);drums(t,GIG);tree(SPH,True);tree(SAM.P,False);SS1.hide_render=False;show(SCK,'n5' if t<42.50 else 'w8');z=sm(r/3);[setattr(o,'hide_render',True) for o in LEG];look(L_((60.24,1.86,1.16),(60.215,1.66,1.02),z),L_((60.20,1.385,.640),(60.20,1.380,.640),z),50,None,7);world('#7a5af0',.34)
    elif s==22:
        b=env(t,END_,plb=True,fork=False);kit(t);lean(.0,.075);scr('w9');MIL.location.x=.012;PLA.location=(-.125,-.165,0);PLB.location=(.135,-.120,0);PLB.scale=(1,1,1);GL.location.x=-.15;u=sm((r-.0)/4.6);look(L_((.0,-.56,.215),(.0,-.90,.31),u),L_((0,.05,.085),(0,.02,.000),u),46,None,7)
    fin(s,t);return s
def fin(s,t):
    for o in ESK:o.hide_render=s!=22
    if s!=22:PLB.location=(0,.34,0)
    if s not in(7,17):PLA.scale=(1,1,1);PLA.rotation_euler=(0,0,0)
    if s not in(7,22):PLA.location.x,PLA.location.y=0,-.150
    if s!=17:GL.rotation_euler=(0,0,0)
    if s!=7:FK.location.z=0
    tree(MUMP,True) if 0 else None;return s
FAST=[(0,9.62),(12.6,13.4),(13.72,15.0),(16.2,16.5),(19.72,21.4),(22.4,22.7),(25.4,28.66),(32.2,40.9),(43.95,49.2)]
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
