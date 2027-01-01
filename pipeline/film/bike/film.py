import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set19.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=50.3
# 0 a man at night | 1 lamp on: a bike | 2 1 January | 3 2 January | 4 3 January | 5 March | 6 June | 7 October | 8 the screen | 9 inside of a hat | 10 Memopai | 11 split | 12 a bike again | 13 the armchair
CUT=[0,4.70,6.42,8.22,9.72,12.0,13.35,15.05,18.45,24.45,28.5,34.8,41.0,42.75]
T_LAMP=4.74;T_CAR=11.05;T_COAT=12.70;T_HAT=13.62;T_SHD=14.45;T_WAVE=17.05;T_OFF=19.45;T_BACK=26.95;T_C1,T_C2=31.72,32.20;T_SHK=32.95;T_STRIP=5.34;T_SCF=37.05;T_B1=37.65;T_PING=38.35;T_B2=39.02;T_B3=39.95
SW11=[T_B1,T_B2,T_B3]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def fall(a,h=.8,d=.20):return h*max(0,1-(a+d)/d)**1.0*(a<0) if a>-d else 9   # a<0: still above, a=0: lands
def light(m,t=0):
    point(P1o);point(P2o);fill(F3,(0,0,1),(0,0,0),0,.5,'#ffffff');B_(SHM,'Emission Color').default_value=lin('#ffc98a');B_(SHM,'Emission Strength').default_value=0;curtains(0)
    LX=(1.60,-.31,.92)
    if m=='night':window('night',2.1);day(0,'#ffffff',(0,0,0),0,40);world('#26367e',.26);fill(FL,(.55,-.14,2.0),(-.10,-1.5,.9),85,.7,'#a8c0ff');fill(F2,(-2.0,-1.6,1.9),(-.1,-1.2,1.0),16,.6,'#7a94ff')
    if m=='lamp':window('night',1.1);day(0,'#ffffff',(0,0,0),0,40);world('#6a5a8a',.34);B_(SHM,'Emission Strength').default_value=2.2;point(P1o,LX,30,'#ffb878',.10);fill(FL,(1.6,-3.4,2.1),(-.1,-1.0,.8),58,.8,'#ffdcb0');fill(F2,(-1.7,-2.6,1.9),(-.1,-1.1,.8),14,.7,'#a8b4ff')
    if m=='jan':window('jan',1.25);day(5.0,'#fff0d8',(.1,-.4,1.0),-58,26,t,1.5);world('#e4eeff',.62);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),32,.9,'#fff2e0');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),14,.7,'#dfe8ff')
    if m=='mar':window('mar',1.2);day(4.6,'#ffeccc',(.0,-.4,1.1),-52,30,t,1.5);world('#e8f0ff',.60);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),32,.9,'#fff2e4');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),14,.7,'#ffe4ea')
    if m=='jun':window('jun',1.3);day(6.6,'#ffe2a8',(.0,-.4,1.1),-48,38,t,1.5);world('#fff2dc',.66);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),34,.9,'#fff0d2');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),14,.7,'#ffffff')
    if m=='oct':day(2.8,'#ffd6a0',(-.3,-.4,1.0),-60,22,t,1.5);world('#e8e6f4',.56);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),34,.9,'#ffeedd');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),12,.7,'#ffe0c0')
    if m=='mon':window('dawn',1.35);day(2.4,'#ffb08a',(-.2,-.4,1.0),-56,16,t,1.5);world('#b8b4e0',.50);B_(SHM,'Emission Strength').default_value=1.6;point(P1o,LX,10,'#ffb878',.10);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),34,.9,'#ffe4d0');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),14,.7,'#c8ccff')
    if m=='sun':window('sun',1.35);day(6.2,'#ffe9bc',(.0,-.5,.9),-54,32,t,1.5);world('#f4f2ff',.66);fill(FL,(-1.5,-3.2,2.0),(0,-1,.9),34,.9,'#fff4e0');fill(F2,(1.8,-2.2,1.7),(0,-1,.9),14,.7,'#ffffff')
    if m=='screen':window('night',1.0);day(0,'#ffffff',(0,0,0),0,40);world('#2c3a80',.30);fill(FL,(-.9,-.5,2.3),(-.1,-1.4,1.3),13,.5,'#8fa8ff');fill(F2,(.9,-2.6,2.0),(-.1,-1.3,1.2),20,.6,'#ffb27a');point(P2o,(.6,-3.4,2.2),16,'#ff9a5a',.4)
def dress(car=0,coat=0,jeans=0,ht=0,shd=0,scf=0,feet=0,bow=0,rider=0,who=0,far=0,scr=None,yaw=-.30,bed=0):
    BK.rotation_euler=(0,0,yaw);tree(CAR,car);[tree(h,car and not coat) for h in CSL];tree(COT,coat);tree(JNS,jeans);tree(TWL,False);tree(HAT,ht);tree(SHD,shd);tree(SCF,scf);tree(FT,feet);tree(BOW,bow);tree(RD,rider);tree(SIT,who);tree(MUG,who);tree(FAR,far);tree(BED,bed);tree(HG,not coat);screen(scr)
    for e,l in((CAR,(0,0,0)),(COT,(0,0,0)),(HAT,(0,-.285,1.505)),(SHD,(0,-.310,1.440)),(SCF,(0,FC,1.300)),(JNS,(0,0,0))):e.location=l;e.scale=(1,1,1)
    HAT.rotation_euler=(.06,.05,.10);SHD.rotation_euler=(.16,0,0);SCF.rotation_euler=(0,0,0)
    for h in CSL+OSL:h.rotation_euler=(0,0,0)
    if not rider:crank(1.05)
def land(e,a,base,h=.75,d=.22,sq=.06,sl=None):   # falls from above, lands at a=0, squashes and settles
    if a<-d:tree(e,False);return
    u=min(1,(a+d)/d);e.location=V(base)+V((0,0,h*(1-u*u) if a<0 else 0));q=damp(a,8,26);e.scale=(1+sq*.5*q,1+sq*.5*q,1-sq*q)
    if sl:
        for k,o in enumerate(sl):o.rotation_euler=(0,(-1 if k else 1)*(.9*(1-u) if a<0 else .35*damp(a,4.5,11)),0)
def phoneP(k,z,at=(0,.012),bz=0,h0=.300,h1=.232):
    use('P');show(SCRP,k);PH.location=(bz,0,0);at=V((60+at[0],at[1],0));h=h0+(h1-h0)*z;co.location=at+V((0,0,h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    point(P1o);point(P2o);day(0,'#ffffff',(0,0,0),0,40);world('#aeb8f0',.40);fill(FL,(60.45,.5,.8),(60,0,0),5.0,.35,'#ffce9a');fill(F2,(59.4,-.3,.7),(60,0,0),2.2,.3,'#8fa4ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff')
MANL,MANT=(-.86,-3.66,1.20),(-.02,-1.10,1.00)
def pose(t,half=None):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s!=10:use('A');show(MPR,'a0')
    if s==0:
        light('night',t);dress(1,1,1,1,1,0,1,bed=1);z=sm(r/4.9);look(L_((-.98,-4.15,1.26),(-.84,-3.62,1.28),z),L_((.00,-1.0,1.00),(.02,-1.1,1.12),z),50,None,5)
    elif s==1:
        on=t>=T_LAMP;light('lamp',t);dress(1,1,1,1,1,0,1);z=OUTC(r/1.3);a=t-T_STRIP
        if a>-.02:
            u=max(0,a)/.30;k=u*u*1.9;COT.location=(-.35*u,-.10*u,k);COT.scale=(1,1,1+.10*min(1,u));[h.__setattr__('rotation_euler',(0,(1 if i==0 else -1)*-.5*min(1,u),0)) for i,h in enumerate(OSL)];tree(COT,k<2.2);tree(CAR,False);tree(JNS,a<.04);FT.location=(0,0,0);tree(FT,a<.04);tree(HG,True);HAT.rotation_euler=(.06,.05+.16*damp(a,4,17),.10)
        look(L_((1.52,-3.10,1.10),(1.34,-3.42,1.06),z),L_((-.10,-1.10,.98),(-.10,-1.05,.86),z),47,None,6)
    elif s==2:
        light('jan',t);dress(bow=1,yaw=-1.15+.55*OUTC(r/1.6),scr='s_new');k=back(r/.32);BF.scale=(1,1,.90+.10*k);z=OUTC(r/1.8);look(L_((.55,-3.75,1.30),(.42,-3.50,1.20),z),(-.02,-1.05,.90),50,None,6)
    elif s==3:
        BF.scale=(1,1,1);light('jan',t);ph=r*12.5;dress(rider=1,scr='s_r%d'%min(3,int(r/.4)),yaw=-.95);ride(ph);z=r/1.5;look(L_((1.15,-3.0,.66),(1.0,-2.75,.58),z),L_((-.07,-1.05,.57),(-.07,-1.05,.52),z),50,None,5)
    elif s==4:
        light('jan',t);dress(1,yaw=-.30);land(CAR,t-T_CAR,(0,0,0),.9,.24,.07,CSL);z=OUTC(r/2.2);look(L_((-.55,-3.55,1.22),(-.45,-3.15,1.18),z),L_((-.04,-1.10,1.10),(-.04,-1.15,1.13),z),48,None,5)
    elif s==5:
        light('mar',t);dress(1,1,1);tree(JNS,t>=T_COAT);land(COT,t-T_COAT,(0,0,0),.95,.24,.06,OSL);[tree(h,t<T_COAT-.06) for h in CSL];z=OUTC(r/1.3);look(L_((-.62,-3.60,1.22),(-.55,-3.30,1.18),z),(-.04,-1.12,1.13),48,None,5)
    elif s==6:
        light('jun',t);dress(1,1,1,1,1,0,1);land(HAT,t-T_HAT,(0,-.285,1.505),.5,.18,.10);land(SHD,t-T_SHD,(0,-.310,1.440),.35,.15,.1);z=OUTC(r/1.5);look(L_((-.50,-2.95,1.38),(-.40,-2.42,1.44),z),L_((-.05,-1.25,1.34),(-.06,-1.3,1.43),z),50,None,4)
    elif s==7:
        light('oct',t);c=int((t-15.3)/.14);seq=[0,1,2,3,3,2,1,0];window('c%d'%(seq[c%8] if t>15.3 else 0),1.05);a=t-T_WAVE;dress(1,1,1,1,1,0,1);w=sm(a/.24)*(1-sm((a-.95)/.25)) if a>0 else 0
        OSL[0].rotation_euler=(-.25*w,w*(2.95+.20*math.sin(a*21)),0);HAT.rotation_euler=(.06,.05+.07*w*math.sin(a*10),.10);curtains(.55*OUTC((a+.35)/.4)*math.exp(-max(0,a)*1.0) if a>-.35 else 0);z=OUTC(r/2.6);look(L_((-.28,-4.70,1.36),(-.25,-4.45,1.36),z),L_((.05,-1.0,1.30),(.04,-1.0,1.33),z),50,None,11)
    elif s in(8,9):
        light('screen',t);dress(1,1,1,1,1,0,1,far=1,scr='s_well',yaw=.0);window('night',.6);h=HAT
        if s==8:
            u=sm((t-T_OFF)/.55);HAT.location=(0+.10*u*u,-.285,1.452+.55*u);HAT.rotation_euler=(-.35*u+.0,.30*u,.1);tree(HAT,u<.999);g=.015+1.63*sm((t-T_OFF-.05)/.4);screen('s_well',g);point(P1o,(-.08,-1.24,1.46),.9*sm((t-T_OFF-.1)/.4),'#7dffd0',.08);z=sm((t-20.0)/3.6);look(L_((-.02,-.42,1.66),(-.06,-.70,1.53),z),L_((-.07,-1.42,1.45),(-.08,-1.40,1.435),z),40,None,4)
        else:
            a=t-T_BACK;u=sm((t-26.35)/.62);tree(HAT,t>26.3);HAT.location=(.10*(1-u)**2,-.285,1.452+.55*(1-u)+.006*damp(a,8,24));HAT.rotation_euler=(-.35*(1-u),.30*(1-u),.1);g=1.66-1.10*sm((t-26.72)/.25);screen('s_well',g);point(P1o,(-.08,-1.24,1.46),.9*(1-.8*sm((t-26.7)/.25)),'#7dffd0',.08);z=sm(r/3.6);look(L_((.10,-.30,1.70),(.14,-.22,1.74),z),L_((-.07,-1.40,1.36),(-.07,-1.40,1.36),z),34,None,5)
    elif s==10 and t>=T_SHK:
        use('A');light('lamp',t);dress(1,1,1,1,1,0,1);a=t-33.72;SHD.location=(0,-.310-.012*sm(a/.25),1.440-.052*sm(a/.25)-.004*damp(a-.2,8,26));SHD.rotation_euler=(.16+.22*sm(a/.25),.05*sm(a/.25),0);HAT.rotation_euler=(.06+.10*sm((t-34.2)/.3),.05,.10);point(P2o,(-.5,-2.6,1.3),7,'#9fe8d8',.3);z=sm((t-T_SHK)/1.9);look(L_((-.55,-2.95,1.40),(-.42,-2.50,1.44),z),L_((-.06,-1.27,1.36),(-.07,-1.3,1.38),z),50,None,4)
    elif s==10:
        i=int(min(15,max(0,(t-28.72)/.19)));b=0<=t-T_C2<.12;phoneP('c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%TXN[i],sm((t-28.5)/1.8),bz=.0006*math.sin(t*130)*b)
    elif s==11:
        light('mon',t);z=sm(r/6)
        if half=='a' or t<T_B1:
            dress(1,1,1,1,1,half=='a',1);a=t-T_SCF
            if half=='a':
                land(SCF,a,(0,FC,1.300),.7,.22,.10);HAT.rotation_euler=(.06,.05+.05*damp(a,5,18),.10)
                look(L_((-.66,-3.30,1.34),(-.60,-3.10,1.36),z),L_((-.06,-1.15,1.67),(-.06,-1.15,1.66),z),54,None,6)
            else:look(L_((-.66,-3.30,1.30),(-.60,-3.05,1.32),z),L_((-.06,-1.15,1.12),(-.06,-1.15,1.14),z),50,None,6)
        elif t<T_B2:
            dress(1,1,1,1,1,0,1);on=t>=T_PING;show(MPR,'a1' if on else 'a0');b=0<=t-T_PING<.4;MP.location=(.0016*math.sin(t*140)*b,.010,.092);point(P2o,(1.36,-.60,.78),(1.2 if on else .3),'#e0e8ff',.03);z=OUTC((t-T_B1)/1.0);look(L_((1.35,-.78,.745),(1.362,-.685,.726),z),L_((1.405,-.42,.712),(1.405,-.42,.716),z),50,None,6)
        elif t<T_B3:
            ph=(t-T_B2)*13;dress(rider=1,car=0,scr='s_m%d'%min(3,int((t-T_B2)/.2)),yaw=-.95);ride(ph);z=(t-T_B2)/.9;look(L_((1.00,-2.55,.60),(.92,-2.42,.56),z),L_((-.08,-1.05,.54),(-.08,-1.05,.52),z),50,None,5)
        else:
            a=t-T_B3-.18;dress(1,yaw=-.30);u=max(0,a)/.26;CAR.location=(0,0,1.25*u*u);CAR.scale=(1-.03*min(1,u),1,1+.10*min(1,u));[h.__setattr__('rotation_euler',(0,(1 if k==0 else -1)*-.25*min(1,u),0)) for k,h in enumerate(CSL)];tree(CAR,u<1.25);z=OUTC((t-T_B3)/.9);look(L_((-.60,-3.20,1.15),(-.52,-3.0,1.12),z),(-.06,-1.10,.95),50,None,6)
    elif s==12:
        light('sun',t);crank(1.05);dress(yaw=-.62+.20*OUTC(r/1.7),scr='s_new');FW.rotation_euler=(-r*3*(1-r/4),0,0);z=OUTC(r/1.6);look(L_((.60,-3.95,1.15),(.46,-3.70,1.10),z),(-.08,-1.05,.82),50,None,6)
    else:
        on=t>=42.95;light('lamp' if on else 'night',t);dress(who=1,yaw=-.42);tree(MUG,False)
        if on:point(P2o,(-.95,-2.05,1.75),26,'#ffc890',.25)
        k=sm((t-44.15)/.80);e=sm((t-45.6)/3.2);g=OUTC((t-46.0)/1.0);look(L_((.55,-3.55,1.14),L_((-.84,-3.35,1.16),(-.80,-3.62,1.12),e),k),L_((-.08,-1.05,.82),L_((-1.60,-.95,.93),(-1.58,-.95,.66),sm((t-45.9)/1.2)),k),50,None,6);tp=damp(t-45.02,2.5,13);SFT.rotation_euler=(.25+.16*math.sin(max(0,t-45)*5)*(t>45),-.95,-.55);HEA.rotation_euler=(.10*sm((t-45.0)/.3)*(1-sm((t-45.5)/.4)),0,0)
    return s
def out_(t,p,w,h,spp):
    if CUT[11]-1e-6<=t<CUT[12]-1e-6:
        from PIL import Image
        ha=int(h*.4375)//2*2;q=p[:-4];pose(t,'a');shoot(q+'a.tmp.jpg',w,ha,spp);pose(t,'b');shoot(q+'b.tmp.jpg',w,h-ha,spp);im=Image.new('RGB',(w,h));im.paste(Image.open(q+'a.tmp.jpg'),(0,0));im.paste(Image.open(q+'b.tmp.jpg'),(0,ha));im.save(p,quality=95);os.remove(q+'a.tmp.jpg');os.remove(q+'b.tmp.jpg')
    else:pose(t);shoot(p,w,h,spp)
FAST=[(4.70,6.1),(8.22,9.72),(10.75,11.9),(12.4,13.3),(13.4,15.0),(16.6,18.45),(36.8,37.6),(39.0,41.0),(19.42,20.12),(26.3,27.1),(28.5,30.4),(33.6,34.5),(44.1,45.0)]   # rendered at 24 fps, everything else at 12
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();out_(float(q),f"p_{float(q):05.2f}.jpg",int(720*sc)//2*2,int(1280*sc)//2*2,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS,'a');pose(i/FPS,'b') if 34.8<=i/FPS<41 else None
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),8):out_(i/FPS,f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='time':
        os.makedirs('tt',exist_ok=True)
        for q in(1,5.3,10,17.4,22,31,37.2,39.5,46):T0=time.time();out_(q,f'tt/{q}.jpg',W_,H_,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):out_(t,p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
