import os;exec(open(os.environ.get("SET","set.py")).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.85;S.cycles.transparent_max_bounces=18;S.cycles.max_bounces=5
FPS=24;LEN=46.0
#  0 hook wide | 1 umbrella | 2 my bath | 3 January | 4 the card | 5 April ferns | 6 July wellies | 7 October frog | 8 notes to myself | 9 from above | 10 sunny and dry | 11 chat | 12 ping | 13 fixed | 14 quiet | 15 the frog looks up | 16 new reminder | 17 rain | 18 the two of us | 19 two of them | 20 end
CUT=[0,2.74,4.20,5.56,7.86,10.60,12.38,14.12,15.98,17.66,21.00,22.35,26.55,27.12,28.60,30.36,34.42,37.04,38.04,39.02,42.30]
T_R1,T_PING,T_P2=23.75,26.62,36.40;SUB=[9.15,25.30]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def pop_(t,t0,d=.32):return 0 if t<t0 else max(.03,back((t-t0)/d))
def top(at,h,yaw=0,tilt=0,fs=8,lens=50):
    at=V(at);d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,yaw)).to_quaternion();co.rotation_euler=q.to_euler();cam.lens=lens;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def room(ferns=1,jungle=1,pool=1,umb=1,um=0,cup=0,me=0,can=0,leg=0,tv=1,ceil=1,chair=1):
    use('A');off();tree(CUP,cup);tree(CJ,cup);tree(UM,umb);tree(UC,um);tree(JG,jungle);tree(PO,pool);tree(ME,me);tree(CAN,can);tree(LEG,leg);tree(TV,tv);tree(LP,True);tree(CH,chair);CE.hide_render=STN.hide_render=not ceil;BWL.hide_render=True
    for f in FN:tree(f,ferns);f.scale=(1,1,1)
    for q in(CO,CD_,CY,F_1.e,F_2.e):tree(q,False)
    x=.25 if me and umb else .02;UM.location.x=x;CAN.location.x=x+.24;PD[0].location=(-.42,-.72,WZ+.004);PD[1].location=(.46,-.76,WZ+.004)
    PRH.rotation_euler=(0,0,0);STN.scale=(1,1,1) if pool else (.5,.5,.5)
def hz(x,y):r=min(UR,math.hypot(x-UM.location.x,y-UM.location.y));return UM.location.z+.30*(1-(r/UR)**1.9)
def rain1(t,P,src,umb=True,k=2,on=True,lv=1.0):   # one drip a second from the ceiling, and what runs off the ribs
    n=int(math.floor(t-.5))
    x,y=(UM.location.x+.10,-.15) if umb else (.0,-.80);z=hz(x,y) if umb else .075
    for i in(n,n+1):
        a=drip(P,(x-.01,y,2.49),(x,y,z),t,i+.5,.0150);splash(P,(x,y,z),a,13,1.25,.0065,i&1023,.75)
    if umb:
        g_=WZ if lv else 0;T=math.sqrt(2*(1.60-g_)/9.8)
        for q in range(8):
            X,Y=TIP[q][0]-.02+UM.location.x,TIP[q][1]
            for i in range(int(t*k)-2-k,int(t*k)+2):
                t0=(i+.37*q%1)/k+.11;a=t-t0
                if -.16<a<=0:P.append((X,Y,1.612,0.0092*(a+.16)/.16,1.3))
                elif 0<a<T:P.append((X,Y,1.605-4.9*a*a,.0088*(1 if k==2 else .80),(1.2+1.1*a/T)*(1 if k==2 else 1+3.2*a/T)))
                elif T<=a<T+.4:splash(P,(X,Y,g_),a-T,6,.75,.0042,i*8+q&1023,.35)
                if a>T:src.append((X,Y+.02,t0+T))
def pour(t,P,src):   # the rose of the can: fine rain on the umbrella, a curtain off its edge
    O,d=rose_pos();R=np.random.default_rng(int(t*24));v0=d*.55
    for i,o in enumerate(O):
        ph=(i*.37)%1*.030
        for j in range(12):
            a=(t+ph)%.030+j*.030;sx,sy=(i*.618%1-.5)*.34,(i*.382%1-.5)*.34;x,y,z=o[0]+(v0.x+sx)*a,o[1]+(v0.y+sy)*a,o[2]+v0.z*a-4.9*a*a
            if z<hz(x,y)+.004:
                if j%1==0 and R.random()<.55:splash(P,(x,y,hz(x,y)),R.uniform(.02,.20),3,.8,.0036,R.integers(1000),.7)
                break
            P.append((x,y,z,.0030,3.0))
    T=math.sqrt(2*(1.60-WZ)/9.8)
    for q in range(16):
        an=q*pi/8;rr=UR*(1 if q%2==0 else .955);X,Y=UM.location.x+rr*math.cos(an),-.02+rr*math.sin(an);per=.075 if q%2==0 else .14
        for j in range(int(T/per)+1):
            a=(t+q*.031)%per+j*per
            if a<T:P.append((X+.006*math.sin(q+j*3),Y,1.60-(0 if q%2==0 else .0)-4.9*a*a,.0056,1.4+7*a))
        if q%2==0 and R.random()<.7:splash(P,(X,Y,WZ),R.uniform(.02,.25),5,.7,.0042,R.integers(1000),.35)
        for j in range(3):src.append((X,Y,t-(t+q*.031)%.35-.35*j))
WARM='#fff0d6'
def lit(k,t=0):   # wet = the usual light, low = quiet, joy = Sunday sun
    if k=='wet':day(3.4,'#ffe2b4',(.0,1.65,1.35),246,30,t,1.35);world('#ffd9c0',.36);fill(FL,(-1.5,-2.4,2.2),(0,0,1.1),38,1.6,WARM);fill(F2,(.9,1.35,2.1),(0,-.2,1.2),26,.5,'#d8f0ff');point(P1,(-.98,1.10,1.45),9,'#ffb45a')
    elif k=='low':world('#a9bfe0',.34);fill(FL,(-1.6,-2.2,2.1),(0,0,.8),24,1.4,'#c9dcff');fill(F2,(1.0,1.3,2.0),(0,-.2,.9),8,.6,'#bcd4ff');point(P1,(-.98,1.10,1.45),7,'#ffb45a')
    elif k=='joy':day(5.0,'#ffe0a0',(.0,1.65,1.35),246,30,t,1.35);world('#ffe2c4',.42);fill(FL,(-1.5,-2.4,2.2),(0,0,1.1),40,1.6,WARM);fill(F2,(1.0,1.35,2.2),(0,-.2,1.6),48,.5,'#ffffff');point(P1,(-.98,1.10,1.45),9,'#ffb45a')
def bathroom(t,fixed=False):
    use('B');off();world('#dff2ff',.50);fill(FL,(20-.9,-1.9,1.1),(20,-.1,.2),24,1.1,'#fff6e8');fill(F2,(20+1.0,.55,.55),(20,-.1,.15),10,.5,'#c4f0ff');fill(F3,(20.2,-1.3,.10),(20,-.05,.2),4,.6,'#fff0d8')
    NUT.hide_render=fixed;NEW.hide_render=not fixed;tree(TAG,fixed);PUD.hide_render=fixed
def chair_wob(t):
    k_=sm(.5+.5*math.sin(t*1.1));ARM.rotation_euler=(.05*k_,-.05*k_,.05*k_)
    PRH.rotation_euler=(.035*math.sin(t*1.9),.05*math.sin(t*1.2),.06*math.sin(t*.9))
_s=0
def pose(t):
    global _s
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);_s=s;r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u);P=[];src=[]
    if s in(0,1):
        room();lit('wet',t);rain1(t,P,src,k=4);chair_wob(t)
        if s==0:look(L_((.12,-3.10,1.40),(.05,-2.42,1.46),e),L_((.03,0,1.25),(.02,0,1.36),e),35,fs=7)
        else:look(L_((-.46,-1.75,1.98),(-.36,-1.52,1.98),e),L_((.05,-.06,1.70),(.05,-.06,1.74),u),35,1.6,fs=6)
    elif s in(2,8):
        bathroom(t);tree(N1,s==8);tree(N2,s==8);tree(N3,s==8);n=int(math.floor(t-.5))
        for i in(n,n+1):a=drip(P,PIPE,(PIPE[0],PIPE[1]-.05,.006),t,i+.5,.0085);splash(P,(PIPE[0],PIPE[1]-.05,.006),a,11,.85,.0038,i,.42)
        PUD.scale=(1+.02*math.exp(-((t-.5)%1)*6)*math.sin(((t-.5)%1)*40),)*2+(1,)
        if s==2:look(L_((.15,-.98,.36),(.06,-.84,.32),e)+V((20,0,0)),L_((.02,-.08,.075),(.01,-.08,.065),u)+V((20,0,0)),35,fs=6)
        else:
            for q,t0,x0 in((N1,15.98,-.18),(N2,16.30,0),(N3,16.62,.17)):tree(q,t>=t0);b=boing(t-t0,9,30);q.scale=(1+.18*b,)*3
            f=max(0,t-17.22);N2.location=(20-20,-.352-.10*f,.49-4.9*f*f*.35 if f<.75 else .02);N2.rotation_euler=(-.10-2.4*f,.8*f,0)
            look(L_((.10,-1.30,.40),(.06,-1.16,.36),e)+V((20,0,0)),L_((.0,-.05,.33),(.0,-.05,.30),u)+V((20,0,0)),35,fs=7)
        for q in(N1,N2,N3):pass
    elif s in(3,4):
        room(0,0,0,0,cup=1);lit('wet',t);rain1(t,P,src,False);n=(t-.5)%1;CUW.location.z=.060+.0014*(t-5.5);j_=boing(n,8,60)*(t>5.6);CUP.rotation_euler=(.02*j_,.02*j_,-.5);CUP.location=(0,-.80,0)
        if s==3:look(L_((.26,-1.95,.62),(.12,-1.62,.46),e),L_((.0,-.60,.42),(.0,-.68,.16),e),35,fs=8)
        elif t>=9.15:v=(t-9.15)/1.45;look(L_((.26,-1.22,.30),(.20,-1.16,.27),v),L_((.0,-.80,.075),(.0,-.80,.080),v),50,fs=8)
        else:look(L_((.03,-1.56,.36),(.01,-1.46,.33),e),L_((.0,-.66,.105),(.0,-.66,.100),u),50,fs=11)
        fill(F3,(.5,-1.2,.7),(0,-.55,.1),3,.4,'#fff4e0')
    elif s==5:
        room(1,0,0);lit('wet',t);rain1(t,P,src,lv=0);chair_wob(t)
        for f,t0 in zip(FN,(10.66,10.98,11.30,11.62)):k=pop_(t,t0,.42);tree(f,k>0);f.scale=(k,k,k*(1+.10*boing(t-t0-.2,6,22)));f.rotation_euler=(0,0,.3*(1-k))
        look(L_((-.10,-2.75,1.25),(.02,-2.50,1.18),e),L_((.02,0,1.02),(.02,0,.98),e),35,fs=7)
    elif s==6:
        room(1,0,1,1,leg=1,tv=0);tree(LP,False);BWL.hide_render=False;lit('wet',t);day(4.2,'#fff0c8',(0,.55,.35),62,40,t,1.1);fill(FL,(1.1,1.5,1.5),(0,.4,.4),26,.9,WARM);fill(F2,(-1.2,-.5,1.4),(0,.5,.3),18,.6,'#d8f0ff');rain1(t,P,src)
        for i,w_ in enumerate([o for o in LEG.children if o.type=='EMPTY']):k_=.5+.5*math.sin((t-12.5)*2*pi+i*pi);w_.rotation_euler=(-.30-.30*k_,0,pi+(-1,1)[i]*.14);w_.location=((-1,1)[i]*.105,.66,.13+.13*k_)
        tree(UM,False);bpy.data.objects['sh'].hide_render=True;look(L_((.34,1.68,.58),(.18,1.66,.50),e),L_((.0,.50,.275),(.0,.52,.265),e),46,fs=9)
        for i in range(6):src.append(((-1)**i*.10,.72,12.5+i*.5))
    elif s in(7,15,19):
        room(1,1,1,umb=s!=15,um=0);bpy.data.objects['sh'].hide_render=False;lit({7:'wet',15:'low',19:'joy'}[s],t);PD[0].location=(-.01,-.70,WZ+.004);PD[1].location=(.30,-.42,WZ+.004);F_1.e.hide_render=False;tree(F_1.e,True);FN[3].scale=(.001,)*3
        c_={7:CO,15:CD_,19:CY}[s];tree(c_,True);c_.location=(0,-.46,.345);th=.5+.5*math.sin(t*9);pdz=WZ+.012
        fill(F3,(.55,-1.75,.75),(0,-.6,.3),7 if s!=15 else 4,.5,'#fff6e6' if s!=15 else '#d4e4ff')
        if s==7:
            rain1(t,P,src);a=t-14.42;pop=OUTC(a/.22) if a>0 else 0;z=.34*max(0,a/.36)*(1-a/.36)*4*.7 if 0<a<.36 else 0
            F_1.pose((-.01,-.72+.18*(1-min(1,max(0,a/.36))),pdz+z-.16*(a<=0)),.10,1.55,.10+.35*(0<a<.36),th,1 if 15.25<t<15.36 else 0,0,1-.22*boing(a-.36,10,30)*(a>.36));tree(F_1.e,a>0);PD[0].location.z-=.012*boing(a-.36,6,18)*(a>.36);a>.36 and src.append((0,-.7,14.78));k=pop_(t,14.86,.3);c_.scale=(1,1,1);c_.location.z=.345-.30*(1-OUTC((t-14.62)/.35));tree(c_,t>14.6)
            look(L_((.03,-1.80,.60),(.01,-1.66,.56),e),L_((0,-.60,.345),(0,-.60,.36),u),50,1.05,fs=9)
        elif s==15:
            c_.location.z=.345-.34*(1-OUTC((r-.25)/.6));tree(c_,r>.2);pi_=.05+.72*sm((t-32.45)/.7);F_1.pose((-.01,-.72,pdz),.10,1.55,pi_,th*.6,1 if(33.5<t<33.62 or 31.4<t<31.5) else 0,.22*math.sin(t*1.1)*(1-sm((t-32.2)/.5)))
            look(L_((.03,-1.84,.60),(.01,-1.66,.55),u),L_((0,-.60,.36),(0,-.60,.365),u),50,1.05,fs=9)
        else:
            tree(F_2.e,True);c_.location.z=.36;h=lambda q,p:abs(math.sin((t-39)*pi*q+p))
            PD[0].location=(.0,-.70,WZ+.004);PD[0].scale=(1.25,)*3;F_1.pose((-.095,-.715,pdz),.32,1.40,.10,th,1 if 40.1<t<40.2 else 0,-.20+.1*math.sin(t*2)-.25*sm((t-41.3)/.3));a=t-41.06;q=min(1,max(0,a/.36));F_2.pose((.095+.34*(1-q),-.715+.05*(1-q),pdz+.50*q*(1-q)*(a>0)),-.32-.5*(1-q),1.28,.10+.30*(0<a<.36),1-th,1 if 41.75<t<41.86 else 0,.20,1-.22*boing(a-.36,10,30)*(a>.36));tree(F_2.e,a>0);PD[0].location.z-=.010*boing(a-.36,6,18)*(a>.36);a>.36 and src.append((.1,-.7,41.42))
            rain1(t,P,src);look(L_((.03,-1.80,.60),(.01,-1.64,.56),e),L_((0,-.60,.365),(0,-.60,.37),u),50,1.05,fs=9)
        if s!=19:PD[0].scale=(1,1,1)
    elif s==9:
        room(ceil=0);lit('wet',t);day(4.6,'#fff0d0',(0,0,.8),215,52,t,2.2);rain1(t,P,src);tree(LP,True);z=sm(r/3.3)
        for i in(int(t-.5),int(t-.5)+1):   # the drop comes past the lens
            a=t-(i+.5);X,Y=UM.location.x+.10,-.15
            if -.62<a<-.33:P.append((X-.05*(1+a/.33) if 0 else X,Y,1.90+4.9*((a)**2)*1.35,.0135,1.4))
        co.location=(.02+.10*math.sin(z*1.2),-.36,6.25-.55*z);co.rotation_euler=(0,0,-.20+.42*z);cam.lens=42;cam.dof.focus_distance=4.3-.5*z;cam.dof.aperture_fstop=9
    elif s==10:
        room();lit('wet',t);rain1(t,P,src);chair_wob(t);PRH.rotation_euler=(.03,-.16*boing((t-.5)%1,5,16),.10);look(L_((-.40,-1.95,1.42),(-.34,-1.72,1.40),e),L_((.22,.2,1.27),(.22,.2,1.27),u),35,2.4,fs=8)
    elif s==11 and t>=25.30:   # the drip, very close, while she says 'ring a plumber'
        bathroom(t);[tree(q,False) for q in(N1,N2,N3)];n=int(math.floor(t-.5))
        for i in(n,n+1):a=drip(P,PIPE,(PIPE[0],PIPE[1]-.05,.006),t,i+.5,.0085);splash(P,(PIPE[0],PIPE[1]-.05,.006),a,11,.85,.0038,i,.42)
        v=(t-25.3)/1.25;look(L_((-.16,-.66,.17),(-.10,-.58,.15),v)+V((20,0,0)),L_((.0,-.06,.095),(.0,-.06,.09),v)+V((20,0,0)),35,fs=6);DB.set(P);return s
    elif s in(11,12,16):
        use('P');off();PH.rotation_euler=(0,0,0);PH.location=(0,0,.0075);HXP.hide_render=PPU.hide_render=s==16;world('#eaf0ff',.52);day(3.4,'#ffe8c0',(60,0,0),222,42,t,.34);fill(FL,(59.6,.3,.7),(60,0,0),2,.3,'#ffffff');b=False
        if s==11:show(SC,'c2' if t>=T_R1 else 'c1');b=0<=t-T_R1<.12;z=OUTC(r/2.4);top((60,.014,0),.345-.060*z,0,.06)
        elif s==12:show(SC,'l1' if t>=T_PING else 'l0');b=0<=t-T_PING<.4;top((60,.012,0),.300-.02*OUTC((t-T_PING)/.2),0,.06)
        elif t<T_P2:show(SC,'w2' if t>35.55 else 'w1');b=0<=t-35.55<.12;z=OUTC(r/2.4);top((60,.016,0),.345-.055*z,0,.06)
        else:show(SC,'w0');b=0<=t-T_P2<.4;top((60,.012,0),.300-.02*OUTC((t-T_P2)/.2),0,.06)
        P2=[]
        if s==11:
            for i in(int(t-.5),int(t-.5)+1):
                a=t-(i+.5);-.30<a<0 and P2.append((-.052,.070,.007+4.9*a*a,.0042,2.0));splash(P2,(-.052,.070,.008),a,9,.55,.0022,i,.20)
        DPH.set(P2)
        PH.location.x=math.sin(t*138)*.0012*b;PH.rotation_euler=(0,0,math.sin(t*120)*.008*b)
    elif s==13:
        bathroom(t,True);[tree(q,False) for q in(N1,N2,N3)];TAG.rotation_euler=(0,.35*boing(r,1.6,7),0);k=boing(r,7,30);NEW.rotation_euler=(0,0,-1.6*OUTC(r/.5));look(L_((.12,-.66,.20),(.08,-.58,.17),OUTC(u))+V((20,0,0)),V((20.03,-.05,.120)),35,fs=7)
    elif s==14:
        room(umb=0,um=1);lit('low',t);chair_wob(t*.5);PRH.rotation_euler=(-.10*sm((r-.4)/.6),0,.0);look(L_((.05,-2.90,1.30),(.04,-2.62,1.26),u),L_((.03,0,1.10),(.03,0,1.08),u),35,fs=7)
    else:   # 17 the can | 18 the two of us | 20 end
        room(me=1,can=1);lit('joy',t);k=OUTC((t-37.02)/.35);CB_.rotation_euler=(0,-.78*k-.05*math.sin(t*3),0);CAN.rotation_euler=(.03*math.sin(t*2.3),.05*math.sin(t*2.0),.45+.10*math.sin(t*1.3));pour(t,P,src);chair_wob(t);M_H.rotation_euler=(.04*math.sin(t*2.2),.10+.04*math.sin(t*1.6),-.10);PRH.rotation_euler=(.03*math.sin(t*2),-.10,.10)
        if s==17:look(L_((-.55,-1.62,1.62),(-.48,-1.45,1.70),e),L_((.16,0,1.98),(.16,0,2.03),u),35,1.7,fs=5)
        elif s==18:look(L_((.42,-2.45,1.40),(.36,-2.75,1.46),e),L_((.24,0,1.40),(.24,0,1.40),u),35,fs=7)
        else:look(L_((.32,-2.75,1.48),(.26,-3.00,1.40),e),L_((.24,0,1.42),(.22,0,1.18),e),35,fs=7)
    if s in(2,8):DB.set(P)
    else:
        DB.set([]);DA.set(P)
        if s in(0,1,5,6,7,9,10,14,15,17,18,19,20):water(t,src)
    return s
def fast(t):return t<4.2 or CUT[17]<=t<CUT[19] or 14.4<=t<14.95 or 10.6<=t<11.95 or 17.2<=t<17.66 or any(-.36<=((t-.5+.5)%1-.5)<.40 for _ in(0,)) and (t<21 and not 5.6<t<10.6) or 5.6<t<10.6 and -.42<=((t-.5+.5)%1-.5)<.30 or any(c-.05<=t<c+.42 for c in(T_PING,T_P2)) or 25.3<t<26.55 or 41.0<t<42.0 or 39.0<t<42.3 and -.36<=((t-.5+.5)%1-.5)<.35
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS)
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):
            if not os.path.exists(f'an/{i:04d}.jpg'):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+SUB+[T_R1,T_PING,T_P2,35.55]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
