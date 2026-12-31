exec(open('set14.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.70;S.cycles.transparent_max_bounces=16
FPS=24;LEN=42.0
#  0 pop x3 | 1 pull back | 2 cobweb | 3 fault, wide | 4 dial | 5 cone lands | 6 my job | 7 Monday | 8 scarf | 9 hat | 10 stocking | 11 Gran's chat | 12 two plates | 13 Memopai | 14 split phones | 15 split clocks | 16 number four | 17 home | 18 the scarf in the door
CUT=[0,1.32,3.52,4.74,5.86,7.02,8.46,11.62,14.26,16.68,18.10,20.26,24.98,25.76,29.86,32.22,34.02,37.02,38.20]
T_FL,T_TY,T_KN,T_M1,T_M2,T_PING,T_4,T_IN=13.20,22.62,24.10,26.25,27.95,31.62,34.24,35.36
SPLIT=(14,15);CA0,CA1=21.55,22.50;CX=7.58,33.32
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def top(at,h,yaw=0,tilt=0,fs=8,o=V((0,0,0))):
    at=V(at)+o;d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,0)).to_quaternion();co.rotation_euler=(q@Euler((0,0,yaw if tilt<=.02 else 0)).to_quaternion()).to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def sdir(az,el):return V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))
def lit(m,t,at=(0,-.05,.50),k=.55):
    if m=='sun':day(4.6,'#ffedc8',at,236,36,t,k);fill(FL,(.5,-1.3,1.1),(0,0,.4),26,1.4,'#e4ecff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#dfe8ff',.50);return sdir(236,36)
    if m=='hard':day(6.6,'#ffe2b0',at,236,36,t,k,False);fill(FL,(.5,-1.3,1.1),(0,0,.4),13,1.4,'#dce6ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#cddaff',.36);return sdir(236,36)
    if m=='oct':day(4.4,'#ffc27a',at,228,24,t,k);fill(FL,(.5,-1.3,1.1),(0,0,.4),20,1.4,'#ffe4c8');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#ffd9b0',.42);return sdir(228,24)
    if m=='nov':day(0,'#ffffff',at,236,36);fill(FL,(-.7,-1.0,1.1),(0,0,.55),24,1.2,'#a9c3f0');fill(F2,(.55,-.45,.75),(0,-.12,.6),3.0,.12,'#ffb060');world('#8fa8dc',.55)
    if m=='dec':day(0,'#ffffff',at,236,36);fill(FL,(-.6,-.9,1.0),(0,0,.5),13,1.1,'#ffc890');fill(F2,(.5,-.7,.4),(0,-.1,.55),3.5,.3,'#ffb46a');world('#7d8fd0',.42)
    if m=='grey':day(0,'#ffffff',at,236,36);fill(FL,(-.7,-1.2,1.1),(0,0,.40),17,1.3,'#b4c2d8');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#93a3bd',.55)
def wear(scf=0,hat=0,stk=0,fai=0,tail=0):
    tree(SCF,scf);tree(HT,hat);tree(STK,stk);tree(FAI,fai);tree(SCT,tail);bpy.data.objects['nail'].hide_render=not stk
STUCK=dict(yaw=-.42,roll=.30,pitch=.16,nod=.10)
def stuck(t,s=1,beak=.35):bird(1.0,-.42,.30+.015*math.sin(t*1.9),.16+.02*math.sin(t*1.3),beak,0,-.004,.10,-.10)
def pend(a):PE.rotation_euler=(0,a,0)
def pose(t,half=None):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u);LS=CA0<=t<CA1
    if s in(7,11,13,14) and not LS:use('B')
    else:
        use('A');hands(4.0);web(False);spider(False);shadows([],V((0,-1,0)));wear();SLI[0][1].rotation_euler=(0,0,0);tree(DOM,True);[tree(q[0],True) for q in SLI]
        tree(CUPS[0][0],True);tree(CUPS[1][0],True);tree(MTN,False);CK.location=(.185,-.165,0)
    if LS:   # he listens in
        r=t-CA0;lit('dec',t);twinkle(t);stuck(t,beak=.1);door(2.12);weights(0);wear(1,1,1,1);SCF.location=(0,-.0085,.0040);SCF.rotation_euler=(.42,0,0);HT.location=(0,-.0035,.0105);HT.scale=(.150,)*3;STK.location.z=.566;BH.rotation_euler=(.10-.10*sm(r/.35),.10*sm(r/.35),-.10+.42*sm(r/.35));look(L_((.02,-.47,.645),(.02,-.44,.643),r/1.0),(.0,-.17,.638),50,fs=8)
    elif s==0:
        lit('sun',t,at=(.0,-.14,.60),k=.62);hits=(-.04,.40,.78);x=0;bk_=0;fl_=0
        for k,h in enumerate(hits):
            a=t-h
            if a>=0:
                x=min(1,a/.07)*(1+.16*boing(a-.07,11,40)) if k==2 or a<.24 else 1-.55*sm((a-.24)/.12);bk_=1 if .02<a<.20 else .15;fl_=max(0,1-abs(a-.10)/.10)
        dr=OUTC((t+.05)/.10)*2.15+.10*boing(t-.05,8,30)*(t>.05)
        if t>=.78:a=t-.94;j=sm(a/.10) if a>0 else 0;bird(x,-.18-.24*j,.30*j+.10*boing(a,5,26)*(a>0),.16*j,1 if j<=0 else .35,fl_,-.004*j+.003*boing(a,6,30)*(a>0),.10*j,-.10*j)
        else:bird(x,-.18,0,0,bk_,fl_)
        door(dr);weights(.005);pend(.10*math.cos(t*2*pi/.76)*(1-sm((t-.80)/.2)));z=OUTC(r/1.2);look(L_((.03,-.70,.60),(.05,-.60,.605),z),L_((0,-.11,.592),(.004,-.13,.612),z),50,fs=9)
    elif s==1:
        lit('sun',t,at=(.0,-.14,.60),k=.62);stuck(t);door(2.12);weights(0);pend(0);z=sm(u);look(L_((.07,-.62,.61),(.02,-1.36,.47),z),L_((.004,-.13,.612),(0,-.08,.395),z),50,fs=8)
    elif s==2:
        lit('sun',t,at=(.0,-.14,.60),k=.62);stuck(t);door(2.12);weights(0);web(True,(.004,-.217,.645));spider(True,.040,.668-.040*sm((r-.10)/.9),.705,-.160);look(L_((.150,-.44,.640),(.125,-.43,.638),e),L_((.000,-.185,.638),(.000,-.185,.638),e),50,fs=9)
    elif s==3:
        lit('sun',t,at=(.0,-.14,.60),k=.62);stuck(t);door(2.12);weights(0);web(True,(.004,-.217,.645));spider(True,.040,.628,.705,-.160);look(L_((-.02,-.50,.60),(-.02,-.44,.612),OUTC(u)),(-.002,-.17,.634),50,fs=8)
    elif s==4:
        lit('sun',t,at=(.0,-.14,.60),k=.62);stuck(t);door(2.12);weights(0);hands(4-.10*(1-sm(r/.45)));look(L_((-.05,-.62,.57),(-.03,-.54,.575),e),L_((0,-.12,.566),(0,-.13,.575),e),50,fs=9)
    elif s==5:
        stuck(t);door(2.12);k=max(0,1-r/.24);weights(.10*k)
        if r<.56:lit('sun',t,at=(0,-.07,.1),k=.55);pend(.05*math.cos(r*8)*max(0,1-r/.5));look(L_((-.10,-.52,.13),(-.09,-.48,.115),r/.56),L_((0,-.06,.085),(0,-.06,.075),r/.56),50,fs=7)
        else:
            q=(r-.56)/.88;lit('sun',t,at=(.0,-.14,.60),k=.62);stuck(t,beak=.35+.65*max(0,math.sin(min(1,q/.35)*pi))*.6);BIR.location.z-=.006*sm(q/.3);BH.rotation_euler=(.10+.28*sm((q-.35)/.3),0,-.10);look(L_((.03,-.44,.640),(.03,-.40,.636),q),(-.005,-.17,.632),50,fs=8)
    elif s==6:
        D=lit('hard',t);bird(-.0);door(0);q=.86*sm((r-.45)/1.75);weights(q,.02*math.sin(r*9)*(0<q<1));pend(.11*math.sin(r*2*pi/.76)*sm((r-.2)/.8));pz=.300-.235*q;hz=pz+.012;inn=OUTC((r+.05)/.45)
        out_=.5*sm((r-2.35)/.5);shadows([[(x_+.55*(1-inn)+out_*.0,z_) for x_,z_ in P] for P in me_(.030,hz+.10*sm((r-2.3)/.3),0)],D);go=sm((r-2.45)/.45);tree(MTN,True);MTN.location=(.30*(1-inn)+.30*go,-.078-.02*go,pz+.004-.20*(1-inn)-.10*go);MTN.rotation_euler=(0,.05*math.sin(r*9)*(0<q<1),0);hands(3+r*.02);look(L_((.085,-1.50,.42),(.080,-1.38,.42),e),L_((.066,-.05,.415),(.056,-.05,.420),e),50,fs=9)
    elif s==7:
        day(4.2,'#fff0d0',OB+V((0,.05,.1)),232,38,t,.6);fill(FL,OB+V((.5,-1,1)),OB+V((0,.1,.08)),15,1,'#e4ecff');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#dfe8ff',.5);tree(PH,False);k=OUTC((t-T_FL)/.42);flip(.03+.02*math.sin(t*2)+.95*k);[tree(o_,False) for o_ in(MU2,)];tree(GLA,True);[setattr(o_,'hide_render',False) for o_ in BIS];CAL.location.z=.004*abs(boing(t-T_FL-.2,9,40))*(t>T_FL+.2);z=OUTC((t-T_FL)/.35);look(OB+L_((.02,-.50,.21),(.02,-.47,.20),e)+V((0,.06*z,-.01*z)),OB+L_((.010,.08,.078),(.004,.10,.082),z),50,fs=7)
    elif s==8:
        lit('oct',t,k=.70);stuck(t,beak=.2);door(2.12);weights(0);wear(1);k=OUTC((r-.12)/.40);SCF.location=(0,-.0085,.0040+.060*(1-k));SCF.rotation_euler=(.42,0,2.6*(1-k));tree(SCF,r>.12);web(True,(.004,-.217,.645));look(L_((-.12,-.43,.655),(-.09,-.41,.640),e),L_((-.002,-.165,.632),(-.002,-.165,.626),e),50,fs=8)
    elif s==9:
        lit('nov',t);b_h=OUTC((r-.02)/.24);sq=.25*boing(r-.26,10,38)*(r>.26);stuck(t,beak=.15);BIR.location.z-=.004*max(0,boing(r-.26,8,30))*(r>.26);door(2.12);weights(0);wear(1,1);SCF.location=(0,-.0085,.0040);SCF.rotation_euler=(.42,0,0);HT.location=(0,-.0035,.0105+.055*(1-b_h));HT.scale=(.150*(1+sq*.4),.150*(1+sq*.4),.150*(1-sq));look(L_((.080,-.45,.655),(.062,-.42,.65),e),L_((-.022,-.165,.645),(-.022,-.165,.640),e),50,fs=8)
    elif s==10:
        lit('dec',t);stuck(t,beak=.15);door(2.12);weights(0);wear(1,1,1,1);HT.location=(0,-.0035,.0105);HT.scale=(.150,)*3;k=OUTC((r-.55)/.35);tree(STK,r>.50);STK.location.z=.566+.05*(1-k);STK.rotation_euler=(0,.35*boing(r-.70,3,9)*(r>.7),0);twinkle(t);look(L_((.00,-.74,.63),(.080,-.72,.600),e),L_((.025,-.13,.615),(.066,-.13,.590),e),50,fs=8)
    elif s in(11,13):
        day(0,'#ffffff',(0,0,0),0,45);fill(FL,OB+V((-.45,.35,.75)),OB,9,.35,'#ffbe74');fill(F2,OB+V((.6,-.6,.7)),OB,3,.5,'#8fb0ff');world('#6f86c8',.60);tree(PH,True);[tree(o_,True) for o_ in(MU,MU2,GLA)]
        for o_ in BIS:o_.hide_render=True
        for o_ in(MU,):o_.location=(.092,.125,0)
        for o_ in(MU2,):tree(o_,False)
        CAL.location=(0,.30,0);GLA.location=(.105,-.085,0);GLA.rotation_euler=(0,0,1.35);PH.location=(0,0,.0);PH.rotation_euler=(0,0,.02)
        if s==11:show(SC,'g2' if t>=T_KN else 'g1' if t>=T_TY else 'g0');z=OUTC(r/.7);q=sm((t-T_KN+.05)/.45);bz_=0<=t-T_KN<.14;PH.location.x=math.sin(t*130)*.0005*bz_;top(L_((0,.004,0),(-.006,.012,0),q),.36-.09*z-.012*sm(r/3.5)-.045*q,0,.05,9,OB)
        else:show(SC,'c2' if t>=T_M2 else 'c1' if t>=T_M1 else 'c0');q=OUTC((t-T_M2)/.3);PH.location.x=math.sin(t*130)*.0005*(0<=t-T_M2<.14);top(L_((0,.014,0),(0,.006,0),q),.262-.012*sm(r/2.5)+.0*q,0,.05,9,OB)
    elif s==12:
        lit('grey',t);stuck(t,beak=0);door(2.12);weights(0);wear(1,1,1,0);SCF.location=(0,-.0085,.0040);SCF.rotation_euler=(.42,0,0);HT.location=(0,-.0035,.0105);HT.scale=(.150,)*3;k=sm((r-.12)/.45);BH.rotation_euler=(.10+.42*k,.10*k,-.10-.05*k);BIR.location.z-=.0035*k;look(L_((.02,-.54,.640),(.02,-.52,.638),u),(-.002,-.17,.634),50,fs=8)
    elif s==14:
        tree(PH,True);[tree(o_,False) for o_ in(MU,MU2,GLA)]
        for o_ in BIS:o_.hide_render=True
        PH.rotation_euler=(0,0,0);PH.location=(0,0,0);CAL.location=(0,.4,0)
        if half=='a':day(0,'#ffffff',(0,0,0),0,45);fill(FL,OB+V((-.4,.3,.8)),OB,6,.6,'#aebfd6');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#8494ad',.55);show(SC,'l0');top((-.0156,-.016,0),.555-.010*u,0,.04,9,OB)
        else:
            bz_=0<=t-T_PING<.42;day(4.2,'#ffedc8',OB,232,48,t,.55);fill(FL,OB+V((-.4,.3,.8)),OB,7,.6,'#e8efff');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#dfe8ff',.45);show(SC,'r1' if t>=T_PING else 'r0');PH.location.x=math.sin(t*140)*.0011*bz_;PH.rotation_euler=(0,0,math.sin(t*120)*.006*bz_);top((.0156,-.016,0),.555-.010*u-.022*OUTC((t-T_PING)/.2),0,.04,9,OB)
    elif s==15:
        door(2.12);wear(1,1,1,0);z=sm(u)
        if half=='a':lit('grey',t);stuck(t,beak=0);weights(0);pend(0)
        else:
            D=lit('hard',t);q=sm((r-.10)/.95);stuck(t,beak=.2+.5*q);BIR.rotation_euler=(0,.05*math.sin(t*46)*sm((r-.8)/.3),0);weights(q);pend(.11*math.sin(r*2*pi/.76)*sm((r-.3)/.5));shadows(me_(.030,.312-.235*q),D);tree(MTN,r<1.10);MTN.location=(0,-.078,.304-.235*q)
        if r<1.10:sx=-.022 if half=='a' else .030;look((sx,-1.52,.44),(sx,-.10,.425),50,fs=9)
        else:v=(r-1.10)/.70;sx=-.010 if half=='a' else .002;look((sx+.02,-.66+.05*v,.640),(sx,-.16,.632),50,fs=9)
    elif s==16:
        BIR.rotation_euler=(0,0,0);D=lit('sun',t,at=(.0,-.14,.60),k=.62);a=t-T_4;weights(1);pend(.11*math.sin(t*2*pi/.76));b=t-T_IN
        if a<0:stuck(t,beak=.1);BIR.location.x=.0022*math.sin(t*95);BIR.rotation_euler=(0,.05*math.sin(t*80),0);x=1
        else:
            x=1+.28*math.exp(-a*5)*math.cos(a*26);op=1 if a<.42 else max(.0,1-(a-.42)/.2)
            if b>0:x=1-OUTC(b/.10)
            bird(x,-.40+.25*sm((a-.5)/.3),.06*boing(a,4,22),-.16*math.exp(-a*3),op,max(0,math.sin(min(a,.9)*pi/.9*3))*.9 if a<.9 else 0,.002,-.18*math.exp(-a*4),0)
        door(2.12+.12*boing(a,6,30)*(a>0) if b<.07 else 2.12*(1-OUTC((b-.07)/.09))+.05*abs(boing(b-.16,14,40))*(b>.16));wear(b<.09,b<.09,1,0,b>=.10);SCF.location=(0,-.0085,.0040);SCF.rotation_euler=(.42,0,0);HT.location=(0,-.0035,.0105+(.034*math.sin(min(1,a/.42)*pi) if 0<a<.42 else 0));HT.scale=(.150,)*3;SCT.rotation_euler=(.5*boing(b-.12,5,18)*(b>.12),0,0);z=OUTC((a+.02)/.18) if a>-.02 else 0;look(L_((.05,-.46,.640),(.06,-.53,.628),z)+V((0,.03*sm((a-.3)/1.4),0)),L_((0,-.17,.640),(0,-.14,.622),z),50,fs=9)
    else:
        BIR.rotation_euler=(0,0,0);bird(0);door(0);weights(1);pend(.11*math.sin(t*2*pi/.76));wear(0,0,1,0,1);SCT.rotation_euler=(.03*math.sin(t*2.2),.05*math.sin(t*1.7),0);hands(4+(t-36.1)*.003)
        if s==17:
            D=lit('hard',t);rise=OUTC((r+.1)/.35);CK.location=(0,-.150,0);shadows([[(x_-.085+.30*(1-rise),z_-.300) for x_,z_ in P] for P in me_(.30,.32+.02*math.sin(r*2.2),math.sin(r*2))]+[[(x_+.095-.25*(1-rise),z_-.135) for x_,z_ in P] for P in gran_(.008*math.sin(r*4.2),0)],D);look(L_((.02,-1.60,.42),(.0,-1.74,.37),e),L_((0,-.12,.36),(0,-.12,.32),e),50,fs=9)
        else:lit('sun',t,at=(.0,-.14,.60),k=.62);q=sm(r/3.5);look(L_((.05,-.90,.52),(.0,-.82,.51),q),L_((0,-.12,.500),(0,-.12,.495),q),50,fs=9)
    return s
_FM=[]
def twinkle(t):
    for k in range(4):m=bpy.data.materials['fl%d'%k];B_(m,'Emission Strength').default_value=6*(.55+.45*math.sin(t*5+k*1.6))
def fast(t):return t>=7.02 and t<8.46 or 24.95<=t<25.76 or 36.95<=t<37.6 or t<1.32 or 7.02<=t<7.6 or 8.46<=t<11.3 or 13.15<=t<13.75 or 14.30<=t<14.95 or 16.68<=t<17.5 or 18.55<=t<19.2 or any(c-.05<=t<c+.18 for c in(T_KN,T_M1,T_M2)) or T_PING-.05<=t<34.02 or 34.02<=t<37.0 or t<1.8 or 20.26<=t<20.7
def shoot_all(t,p,w,h,spp):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6)
    if s in SPLIT:
        for q in 'ab':
            pq=p.replace('.jpg','_'+q+'.png') if 0 else p.replace('.jpg','_'+q+'.jpg')
            if not os.path.exists(pq) or 'test' in sys.argv:pose(t,q);shoot(pq,w//2,h,spp)
        import cv2 as c2
        A_=c2.imread(p.replace('.jpg','_a.jpg'));B2=c2.imread(p.replace('.jpg','_b.jpg'));c2.imwrite(p,np.hstack([A_,B2]),[1,95]);[os.remove(p.replace('.jpg',f'_{q}.jpg')) for q in 'ab']
    else:pose(t);shoot(p,w,h,spp)
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=648,1152
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();shoot_all(float(q),f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc),7);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):shoot_all(i/FPS,f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+[CA0,CA1,*CX]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):shoot_all(t,p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
