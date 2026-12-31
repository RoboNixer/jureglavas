exec(open('set13.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.70;S.cycles.transparent_max_bounces=12
TSN=[o for o in SEA['snow'].children if o.name.startswith('ts')];FARW=[o for o in FAR.children if o.name.startswith('fg')]
FPS=24;LEN=40.0
# 0 a year of Thursdays | 1 HIM, ME | 2 the notes | 3 how sweet | 4 it snowed | 5 footprints | 6 slipper, stick | 7 to Walter's door | 8 his doormat | 9 his shadow, January | 10 our turn | 11 chat | 12 two phones | 13 two bins | 14 New Year's Eve morning | 15 the card
CUT=[0,2.85,4.40,8.45,9.80,11.40,13.02,15.55,17.18,18.85,22.60,23.50,28.35,30.75,32.15,33.80,35.95]
T_N1,T_N2,T_ME,T_REPLY,T_PING=4.56,6.90,24.02,26.62,29.86
T_SL,T_ST,T_BEN=13.42,14.62,28.95
def L_(a,b,u):return V(a).lerp(V(b),u)
OUT=lambda u:1-(1-min(1,max(0,u)))**3
def back(u,s=1.6):u=min(1,max(0,u))-1;return u*u*((s+1)*u+s)+1
OF_,OP,OW,ON=V((80,0,0)),V((60,0,0)),V((40,0,0)),V((20,0,0))
def top(at,h,yaw=0,tilt=0,fs=8,o=V((0,0,0))):
    at=V(at)+o;d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,0)).to_quaternion();co.rotation_euler=(q@Euler((0,0,yaw if tilt<=.02 else 0)).to_quaternion()).to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def rollout(B,x0,x1,y0,u,a,snow=False,z=0):   # u = way done 0..1, a = seconds since it stopped (<0: still rolling)
    e=u;x=x0+(x1-x0)*sm((e-.60)/.40);y=y0+(.20-y0)*e
    if a<0:B.at(x,y,.40+.03*math.sin(e*30),-(y0-y)/.10,.10*math.sin(e*9),snow,z+.004*abs(math.sin(e*40)))
    else:B.at(x1,.20,.40*(1-OUT(a/.16)) -.05*math.exp(-a*9)*math.sin(a*30)*(a>.1),-(y0-.2)/.10,0,snow,z)
SEAS=[('day','jan',2.6,'#ffe9d0',(.55,.75,-.38),.50,'#cfdcf4'),('day','apr',4.4,'#fff0d8',(.45,.80,-.62),.62,'#cfe2ff'),('day','jul',6.0,'#ffe6b4',(-.35,.75,-.80),.62,'#bfe0ff'),('day','oct',4.0,'#ffc98a',(.75,.70,-.42),.50,'#dcdcf0')]
def dawn(e=2.6,far=False,lamp=26):street('dawn','snow',e,'#ffb893',(.80,.62,-.30),.52,'#a9b6f0','lit',lamp,far,60,'#b9c6ff')
def night(lamp=95,far=False):street('night','snow',.7,'#8fa8ff',(-.5,.6,-.7),.24,'#3a50b0','lit',lamp,far,150,'#7f96f0')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s!=9:wshadow(0,0,on=False);tree(TR,True)
    if s==0:
        k=min(3,int(t/.66));street(*SEAS[k]);T1=2.42;q=min(1,t/T1);rollout(B8,XO,BX8[0],1.75,.10*q+.90*(q*q*(3-2*q)),t-T1);look(L_((-1.62,-3.25,1.18),(-1.36,-2.75,1.02),e),L_((-1.66,1.2,1.02),(-1.36,1.2,.90),e),44,fs=5.6)
        cam.dof.focus_distance=(V(B8.e.location)-co.location).length
    elif s in(1,3):
        use('W');world('#dcdcf0',.55);tree(MH,True);tree(MM,True);VW['day'].hide_render=False;VW['eve'].hide_render=True;tree(PWA,False);tree(PWB,False)
        if s==1:
            hp=lambda T0:abs(math.sin((t-T0)*pi/.26))*.022*(0<=t-T0<.26)+abs(math.sin((t-T0-.26)*pi/.14))*.006*(.26<=t-T0<.40);wg=lambda T0:.16*math.exp(-max(0,t-T0)*6)*math.sin(max(0,t-T0)*22)*(t>=T0)
            MH.location=(-.070,-.02,hp(3.22));MM.location=(.070,-.02,hp(3.80));MH.rotation_euler=(0,wg(3.22),.06);MM.rotation_euler=(0,wg(3.80),-.06);look(OW+V((0,-.90+.06*e,.17)),OW+V((0,0,.085)),50,fs=4)
        else:
            q=OUT((r-.15)/.30);w=.10*math.exp(-max(0,r-.45)*7)*math.sin(max(0,r-.45)*26);MH.location=(-.070+.016*q,-.02,0);MM.location=(.070-.016*q,-.02,0);MH.rotation_euler=(0,.05*q+w,.06);MM.rotation_euler=(0,-.05*q-w,-.06);look(OW+V((0,-.84+.05*e,.17)),OW+V((0,0,.085)),50,fs=4)
    elif s==2:
        use('N');world('#dcdcf0',.55);a1,a2=t-T_N1,t-T_N2
        for S_,O_,a,x,z,ro in((S1,O1,a1,-.030,.225,.05),(S2,O2,a2,.035,-.005,-.06)):
            tree(S_,a>-.16);f=min(1,max(0,-a/.16));S_.location=(x,-.012-.35*f,z+.10*f);S_.rotation_euler=(.7*f,0,ro+.5*f);curl(O_,.030+.045*math.exp(-max(0,a)*6)*(1+math.cos(max(0,a)*30))*.5+.004*math.sin(t*2.2+x*30),.02*math.exp(-max(0,a)*5))
        z=sm((t-T_N2+.35)/.5);look(ON+L_((.01,-.80,.13),(.02,-1.02,-.01),z)+V((0,.04*u,0)),ON+L_((-.02,0,.105),(0,0,-.022),z),50,fs=6)
    elif s==4:
        dawn();snowv('a');B8.at(*BX8,snow=True,z=.03);look(L_((-1.40,-3.15,1.30),(-1.30,-2.85,1.12),e),L_((-1.42,1.2,1.05),(-1.30,1.2,.92),e),44,fs=5.6);cam.dof.focus_distance=(V(B8.e.location)-co.location).length
    elif s==5:
        dawn();snowv('a');B8.at(*BX8,snow=True,z=.03);tree(B8.e,False);look(L_((-1.52,.98,1.02),(-1.18,.92,.92),e),L_((-.30,.62,.0),(.18,.62,.04),e),34,fs=8)
    elif s==6:
        use('F');world('#a9b6f0',.52);z=sm((t-14.05)/.50);q=min(1,max(0,(t-T_SL+.20)/.20));bz=.010*math.exp(-max(0,t-T_SL)*14)*abs(math.sin(max(0,t-T_SL)*34))
        FSL.location=(-.090-.10*(1-q),.045+.05*(1-q),.022+.55*(1-q*q)+bz);FSL.rotation_euler=(.5*(1-q),.4*(1-q),pi+.10+.7*(1-q));tree(FSL,t>T_SL-.20)
        k=min(1,max(0,(t-T_ST+.18)/.18));FST.location=V((.235,.16,.004))+V((-.13,.20,.42))*(1-k*k);FST.rotation_euler=(-.46,-.30,0);tree(FST,t>T_ST-.18);top(L_((-.02,-.08,0),(.105,.12,0),z),.98-.03*u,.02,.44,8,OF_)
    elif s==7:
        dawn();snowv('a');tree(B8.e,False);w=sm(r/1.55)*.97+.03*u;P=[(-1.0,.35,1.15),(.05,.20,1.15),(1.20,.05,1.30),(1.63,1.15,1.28)];Q=[(.45,.62,.0),(1.40,.78,.0),(1.67,2.2,.30),(1.68,3.8,.92)];f=w*3;i=min(2,int(f));f-=i;bz=lambda A_:tuple(.5*((2*A_[i][j])+(A_[i+1][j]-A_[max(0,i-1)][j])*f+(2*A_[max(0,i-1)][j]-5*A_[i][j]+4*A_[i+1][j]-A_[min(3,i+2)][j])*f*f+(3*A_[i][j]-A_[max(0,i-1)][j]-3*A_[i+1][j]+A_[min(3,i+2)][j])*f**3) for j in range(3));look(bz(P),bz(Q),30,fs=5.6)
    elif s==8:
        dawn();snowv('a');AF1.data.energy=95;look(L_((1.35,2.40,1.30),(1.42,2.62,1.18),OUT(u)),L_((1.70,3.60,.33),(1.72,3.60,.31),OUT(u)),50,fs=5.6)
    elif s==9:
        street('night','jan',.35,'#8fa8ff',(-.5,.6,-.7),.17,'#3a50b0','lit',0,False,22,'#6f86e8');tree(OSTP,False);tree(BAL,True);BAL.rotation_euler=(.02*math.sin(t*1.3),.05*math.sin(t*.9),0);tree(WSTP,False);tree(B8.e,False);SPT.location=(-1.0,-5.2,1.9);SPT.rotation_euler=(V((-1.05,4,1.35))-V(SPT.location)).to_track_quat('-Z','Y').to_euler();SPT.data.spot_size=.62;SPT.data.energy=1350;wins(HO,'shut');tree(TR,False);[o.__setattr__('hide_render',True) for o in TSN];x=.75-2.9*(r/3.75);wshadow(x,(.75-x)/.17*pi/2*.95);look(L_((-1.0,-3.0,1.85),(-1.05,-2.6,1.75),e),L_((-1.0,4,1.50),(-1.05,4,1.50),e),50,fs=8)
    elif s==10:
        dawn(3.0);AF1.data.energy=110;snowv('a');tree(OSTP,True)
        for k,w in enumerate(WL):
            T0=.06+.07*(k%2)+.20*(k//2);h=.30*max(0,1-max(0,r)/T0)**1 if r<T0 else .012*math.exp(-(r-T0)*18)*abs(math.sin((r-T0)*38));w.location.z=.018+h
        look(L_((-1.93,2.22,.80),(-1.91,2.36,.74),e),L_((-1.88,3.55,.27),(-1.88,3.55,.27),e),42,fs=5.6)
    elif s==11:
        use('P');world('#b4bcf0',.50);show(SP,'chat2' if t>=T_REPLY else 'chat1' if t>=T_ME else 'chat0');b=.0006*math.sin(t*130)*(0<=t-T_REPLY<.18);PP.location=(b,0,.018);PP.rotation_euler=(.02,0,.02);z=OUT(r/.5);q=OUT((t-T_REPLY)/.35);top(L_((0,.010,.02),(0,.004,.02),q),.43-.105*z-.014*sm((r-.5)/4)-.012*q,.10*(1-z)+.03*math.sin(r*.8),.30-.10*sm(r/4),9,OP)
    elif s==12:
        use('W');world('#a9b6f0',.52);VW['day'].hide_render=True;VW['eve'].hide_render=False;tree(MH,False);tree(MM,False);on=t>=T_PING;bz=.0016*math.sin(t*150)*(0<=t-T_PING<.45)
        tree(PWA,True);tree(PWB,True);show(SWA,'me' if on else 'me0');show(SWB,'ben' if on else 'ben0')
        for P_o,x,rz,g_ in((PWB,-.041,.04,1),(PWA,.041,-.04,-1)):P_o.rotation_euler=(pi/2-.22,0,rz);P_o.location=(x+bz*g_-(.20*(1-back((t-T_BEN+.22)/.30)) if P_o is PWB else 0),-.055,.0815)
        z=OUT((t-T_PING)/.35);look(OW+L_((0,-.62,.13),(0,-.515,.110),z*.85+.15*u),OW+L_((0,0,.090),(0,0,.092),z),50,fs=5.6)
    elif s==13:
        night(150);snowv('b');tree(B6.e,True);T1=1.00;q=min(1,(r+.25)/(T1+.25));q=q*q*(3-2*q)
        rollout(B8,XO,BX8[0],1.9,q,r-T1,False,.03);rollout(B6,XW,BX6[0],1.9,q,r-T1-.0,False,.03);tree(WSTP,False);look(L_((0,-11.0,1.80),(0,-9.6,1.60),OUT(u*1.2)),L_((0,2,1.95),(0,2,1.75),e),50,fs=8)
    elif s==14:
        dawn(3.2,lamp=0);snowv('b');tree(B6.e,True);B8.at(*BX8,z=.03);B6.at(*BX6,z=.03);tree(TIN,True);TIN.location=(BX6[0],.18,1.125);TIN.rotation_euler=(0,0,.10);z=sm(u);look(L_((1.05,-4.3,1.70),(1.22,-2.0,1.55),z),L_((1.05,.3,1.05),(1.29,.2,1.10),z),46,fs=5.6)
    elif s==16:
        dawn(3.2,lamp=0);snowv('b');tree(B6.e,True);a=r-.30;ng=max(0,1-abs(a)/.16);B8.at(1.02+.05*OUT(max(0,a+.12)/.12)*(a>-.12)+0,.12,.0,0,.10-.04*ng,False,.03);B8.e.rotation_euler=(0,.07*math.exp(-max(0,a)*5)*math.sin(max(0,a)*20),.10);B6.at(1.86,.16,0,0,-.08,False,.03);B6.e.rotation_euler=(0,.055*math.exp(-max(0,a-.05)*5)*math.sin(max(0,a-.05)*20),-.08);tree(TIN,True);TIN.location=(1.86,.14,1.125);look(L_((1.45,-4.75,1.62),(1.45,-4.35,1.52),sm(r/4)),(1.45,.4,.30),42,fs=5.6)
    else:
        dawn(3.2,lamp=0);snowv('b');tree(B6.e,True);B8.at(*BX8,z=.03);B6.at(*BX6,z=.03);tree(TIN,True);TIN.location=(BX6[0],.18,1.125);TIN.rotation_euler=(0,0,.10);z=OUT(r/1.2);look(L_((1.23,-1.15,1.50),(1.25,-.98,1.42),z)+V((.0,.05*sm((r-1.2)/5),0)),L_((1.29,.03,1.19),(1.30,.03,1.105),z),50,fs=5.6)
    return s
def fast(t):return t<2.9 or 18.85<=t<22.6 or 3.18<=t<4.25 or T_N1-.2<=t<T_N1+.35 or T_N2-.4<=t<T_N2+.4 or 8.55<=t<9.1 or T_SL-.22<=t<T_SL+.2 or 14.0<=t<14.95 or 15.55<=t<16.9 or 22.6<=t<23.05 or 23.5<=t<24.0 or T_REPLY-.03<=t<T_REPLY+.35 or T_BEN-.25<=t<T_BEN+.15 or T_PING-.03<=t<T_PING+.5 or 30.75<=t<32.0 or 35.95<=t<36.6
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H__=864,1536
    if sys.argv[1]=='pics':   # what we see from the kitchen window
        street(*SEAS[2],'day',0,True);B8.at(*BX8);look((-.6,3.3,1.50),(-1.1,-2.0,1.45),32,fs=11);tree(SEA['jul'],False);tree(TR,False);[q.__setattr__('hide_render',True) for q in FARW];shoot('v_day.jpg',720,1280,16)
        night(150,True);snowv('b');look((-.6,3.3,1.50),(-1.1,-2.0,2.05),32,fs=11);AF1.data.energy=420;tree(B8.e,False);tree(TR,False);[o.__setattr__('hide_render',True) for o in TSN];shoot('v_eve.jpg',720,1280,16)
    elif sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc),int(H__*sc),7);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for ps in(0,1):
            for i in range(int(LEN*FPS)):
                t=i/FPS
                if ps==0 and i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
                if ps==0 and t>37.2 and i%4:continue
                if ps==1 and (t>38.5 or 'all' not in sys.argv):continue
                p=f"fr/{i:04d}.jpg"
                if not os.path.exists(p):pose(t);shoot(p,W_,H__,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
