exec(open('set16.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=16;S.cycles.max_bounces=5
FPS=24;LEN=45.0
#  0 the feet | 1 the afternoon goes by | 2 counting | 3 the phone rings | 4 a torch | 5 cushion | 6 sandwiches | 7 her house | 8 post | 9 Greece | 10 somebody comes | 11 arrows | 12 STILL IN HERE | 13 Memopai | 14 ping | 15 found you | 16 the hug | 17 our turn | 18 her cartoon | 19 still here
CUT=[0,2.25,5.55,7.25,9.30,10.85,12.60,14.10,15.28,16.65,19.30,21.90,24.50,25.45,30.40,31.36,32.45,33.80,35.65,38.65]
T_RING=7.95;T_TORCH=9.78;T_C1,T_C2,T_PING=27.05,29.45,30.62;T_OPEN=31.52;T_LET=15.72
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def pop_(t,t0,d=.28):return 0 if t<t0 else max(.03,back((t-t0)/d))
def top(at,h,yaw=0,tilt=0,fs=8):
    at=V(at);d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,yaw)).to_quaternion();co.rotation_euler=q.to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def wig(t,a=.10,w=9):return a*max(0,math.sin(t*w))*(1 if math.sin(t*1.7)>0 else .3)
def living(stool='clock',kid=1):
    use('A');off();family(False);home({});still(False);onstool(stool);tree(STO,stool is not None);tree(CSH,False);tree(PLT,False);tree(ARR,False);LET.hide_render=True;tree(SOF,False);tree(PTY,False);glow(0);shadows([],V((0,1,0)),0)
    STO.location=(-.36,-.32,0);CK.location.x=-.36;_b.location.x=-.36
    for f in(E1,E2):tree(f.e,bool(kid))
    tree(TBL,False);tree(PHW,False);PST.hide_render=True
def legs(t,A=((.0,0,0,0),(.0,0,0,0)),x=(-.068,.068),y=-.138):   # standing: (yaw, lift, tip, curl) for each foot
    for f,xx,q,s in zip((E1,E2),x,A,(-1,1)):stand(f,xx,y,s*(.10)+q[0],q[1],q[2],q[3])
# how she passes the time: one pose for every bit of the afternoon   (xL, xR, yL, yR, yawL, yawR, liftR, tip, hours)
AFT=[(-.062,.062,0,0,0,0,0,0),(-.060,.060,0,0,.0,.0,0,.30),(-.05,.045,0,0,-.55,.55,0,0),(-.055,-.010,0,-.075,0,-.35,.065,0),(.075,-.070,0,-.05,.25,-.25,0,0),(-.11,.11,0,0,.35,-.35,0,0),(-.062,.02,0,-.06,0,.0,.09,0),(-.055,.055,0,0,0,0,0,0)]
_s=0
def wall(t,s):
    r=t-CUT[s];u=r/(CUT[s+1]-CUT[s])
    living(None,0);tree(TBL,True);tree(PHW,True);PST.hide_render=False;sd=V((-.42,1,-.30));b=.020*abs(math.sin((t-5.6)*pi/.42)) if t<T_RING else 0
    day(5.0,'#ffe9c0',(W0+.38,WY,1.15),293,16.6,t,2.6,True);dd=-V((math.cos(math.radians(293))*math.cos(math.radians(16.6)),math.sin(math.radians(293))*math.cos(math.radians(16.6)),math.sin(math.radians(16.6))))
    world('#cfe0ff',.36);fill(FL,(W0+1.0,-2.6,2.0),(W0,0,1),16,1.6,'#fff2e2')
    rg=t>=T_RING;PHW.rotation_euler=(1.18,0,-.06+(math.sin(t*95)*.05 if rg else 0));show(RCw,'call' if rg else 'idle');tree(PHW,t<8.40);show(RCw,'call' if rg else 'idle') if t<8.40 else None
    if t<8.25:P,x,sx=count_(b),W0-.17,1
    else:w=sm((t-8.25)/.8);P,x,sx=call_(math.sin((t-8.2)*7)),W0-.17-.46*w*w,1 if t<8.42 else -1
    shadows([(P,x-W0,0,sx)],dd,W0)
    if s==2:look(L_((W0+.10,-2.10,1.22),(W0+.03,-1.88,1.25),OUTC(u)),L_((W0-.04,0,1.20),(W0-.03,0,1.22),u),35,fs=9)
    else:look(L_((W0+.20,-1.45,1.20),(W0+.03,-1.95,1.25),sm((t-8.0)/.6)),L_((W0+.07,0,1.14),(W0-.04,0,1.20),sm((t-8.0)/.6)),35,fs=6)
T_W=26.95
def pose(t):
    global _s
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);_s=s;r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    if 25.45<=t<T_W:wall(t-25.45+7.28,3 if t-25.45+7.28>7.62 else 2);return s
    if s==0:
        living();clock(14,10+t);curt(((0,1.02,1.3),),t=t,sway=.25,pins=((-.068,-.176),(.068,-.176)));w=wig(t+.35,.34,11);w2=wig(t+.9,.34,11);legs(t,((0,0,0,w),(0,0,0,w2)));clock(14,10)
        day(5.2,'#fff0cf',(0,-.05,.62),292,40,t,1.15);world('#dfe9ff',.42);fill(FL,(-1.6,-2.4,1.9),(0,0,.5),30,1.6,'#fff2e2');z=sm((t-1.0)/.62);look(L_((.03,-1.02,.22),(-.12,-1.66,.41),z)+V((0,.10*OUTC(t/1.0)*(1-z),0)),L_((.012,-.10,.135),(-.185,0,.262),z),35,fs=7)
    elif s==1:
        living();h=14.17+2.75*sm(u*1.02);clock(h,(h%1)*60);k=u*len(AFT);i=min(len(AFT)-1,int(k));f=k-i;P=AFT[i];Q=AFT[max(0,i-1)];g=back(f/.45);q=[a+(b-a)*g for a,b in zip(Q,P)];hop=.02*math.sin(pi*min(1,f/.45))
        cx=(q[0]+q[1])/2;curt(((cx*.6,1.02+.07*q[7],1.3),),t=t,sway=.5,pins=((q[0],-.186+q[2]-.24*q[7]),(q[1],-.186+q[3]-.24*q[7])));stand(E1,q[0],-.138+q[2],-.10+q[4],hop*(i%2),q[7]);stand(E2,q[1],-.138+q[3],.10+q[5],max(0,q[6])+hop*(1-i%2),q[7])
        a=292-62*sm(u);el=40-23*sm(u);c=tuple(x+(y-x)*sm(u) for x,y in zip((1,.94,.81),(1,.62,.30)));cc='#%02x%02x%02x'%tuple(int(255*x) for x in c);day(5.2+1.0*u,cc,(0,-.05,.62-.10*u),a,el,t,1.15);world('#dfe9ff' if u<.5 else '#ffe0c4',.42-.10*u);fill(FL,(-1.6,-2.4,1.9),(0,0,.5),30-10*u,1.6,'#fff2e2');look(L_((-.12,-1.66,.41),(-.14,-1.60,.40),u),(-.185,0,.262),35,fs=7)
    elif s in(2,3):wall(t,s)
    elif s==4:   # the lights go down, a torch goes on
        living();clock(16,55);on=min(1,max(0,(t-T_TORCH)/.05))*(1-.75*(.07<t-T_TORCH<.13));fl_=1+.05*math.sin(t*23);curt(((-.02,.70,.42),),legs=.0,t=t,pins=((-.068,-.176),(.068,-.176)));glow(3.0*on*fl_,'torch');legs(t,((0,0,0,wig(t,.3,12)),(0,0,0,0)))
        world('#33468c',.30);fill(FL,(-1.9,-2.2,2.1),(0,0,.5),26,1.0,'#8fa6ff');point(P1,(.12,-.42,.62),2.2*on,'#ff7a4a');look(L_((.10,-2.15,.58),(.03,-1.95,.56),e),(-.08,0,.42),35,fs=7)
    elif s==5:   # October: a cushion
        living();clock(14,40);k=back((r-.10)/.40);tree(CSH,True);CSH.location=(.62*(1-k)+.0,-.09,0);CSH.rotation_euler=(0,0,.9*(1-k));dn=back((r-.55)/.30)
        CSH.scale=(1,1,1-.24*sm((r-.60)/.12)+.10*boing(r-.72,8,30)*(r>.72));curt(((0,1.02-.36*min(1,max(0,dn)),1.0),),legs=.9*sm((r-.55)/.2),t=t,sway=.4,pins=((-.068,-.176),(.068,-.176)) if dn<=.02 else ())
        for f,x,sg in((E1,-.068,-1),(E2,.068,1)):
            if dn<=0.02:stand(f,x,-.138,sg*.1,.10*k)
            else:sit(f,x,-.27-.06*dn,.055*(1-dn*.75)+.012,.16-.10*dn+wig(t+sg*.4,.16,10),sg*.18,0,.05)
        day(4.6,'#ffd79a',(0,-.05,.55),238,30,t,1.15);world('#ffe9d0',.40);fill(FL,(1.6,-2.4,1.9),(0,0,.5),24,1.6,'#fff2e2');look(L_((.08,-1.80,.52),(.02,-1.62,.48),e),(-.13,0,.265),35,fs=6)
    elif s==6:   # November: sandwiches go in, crusts come out
        living(None);tree(CSH,True);CSH.location=(0,-.09,0);CSH.rotation_euler=(0,0,0);CSH.scale=(1,1,.76);curt(((0,.68,1.0),),legs=.9,t=t,sway=.5*(r<.9))
        for f,x,sg in((E1,-.068,-1),(E2,.068,1)):sit(f,x,-.33,.026,.06+wig(t+sg*.4,.20,14),sg*.18+.10*math.sin(t*16)*(.5<r<1.0),0,.05)
        tree(PLT,True);inn=sm((r-.05)/.38);out=OUTC((r-.88)/.40);tree(SND,r<.70);tree(CRS,r>=.70);y=-.86+.90*inn-.64*out;PLT.location=(.265,y,.006);PLT.rotation_euler=(0,0,.4+2.2*out)
        day(4.2,'#ffc98a',(0,-.05,.40),232,26,t,1.0);world('#ffe6d6',.40);fill(FL,(1.6,-2.4,1.9),(0,0,.4),24,1.6,'#fff2e2');look(L_((.20,-1.62,.74),(.16,-1.50,.70),e),(.085,-.22,.165),35,fs=6)
    elif s in(7,8):   # December: a house of her own
        living(None);tree(CSH,True);CSH.location=(0,-.09,0);CSH.scale=(1,1,.76);curt(((0,.68,1.0),),legs=.9,t=t,sway=.25);glow(2.1*(1+.04*math.sin(t*17)),'read')
        for f,x,sg in((E1,-.068,-1),(E2,.068,1)):sit(f,x,-.33,.026,.06+wig(t+sg*.4,.18,10),sg*.18,0,.05)
        B0_=14.06;home({k:(pop_(t,B0_+dt) if s==7 else 1) for k,dt in(('mat',.02),('wel',.14),('plant',.26),('milk',.36),('bell',.46),('post',.56),('sign',.66),('lights',.80))})
        world('#6b78c0',.42);fill(FL,(-1.8,-2.3,2.0),(0,0,.5),26,1.0,'#a9b8ff');fill(F2,(1.3,-1.6,1.4),(.1,0,.4),9,.5,'#ffcf96');point(P1,(0,-.55,1.0),2.0,'#ffb070')
        if s==7:look(L_((.06,-2.75,.78),(.03,-2.45,.76),OUTC(r/1.1)),(0,0,.52),35,fs=8)
        else:
            q=(t-T_LET);px,pz=PB.location.x,PB.location.z;y0=PB.location.y;a=OUTC(r/.30);k=sm(q/.20);g=sm((q-.14)/.22);LET.hide_render=q>.40
            LET.location=(px-.075*(1-k)+.02*(1-a),(y0-.34)*(1-k)+(y0-.165)*k+.17*g-.25*(1-a),(pz+.115+.05*(1-a))*(1-k)+(pz+.166)*k);LET.rotation_euler=(-(pi/2-.03)*k,.05*(1-k),0)
            BTN.location=(0,0,0);hit=boing(q-.40,9,40)*(q>.40);PB.rotation_euler=(0,.05*hit,0)
            look(L_((px-.10,-1.05,pz+.24),(px-.06,-.96,pz+.20),e),(px-.035,0,pz+.13),50,fs=7)
    elif s in(9,10):
        use('G');off();SUN.angle=.012;day(4.4,'#fff0d0',(40,0,.6),236,44,t,1.0,False);world('#a9d4ff',.40);fill(FL,(41.6,-3.2,1.0),(40,0,.5),9,1.6,'#ffe9cc')
        hop=.07*abs(math.sin((t-20.75)*pi/.30))*(t>20.75);j=wig(t,.0,1)
        for i,f in enumerate(GF):f.location.z=.012+hop;f.rotation_euler=((-.16*max(0,math.sin(t*10+i*2.2)) if t<20.4 else 0),0,(-.55,.55)[i]+.12*math.sin(t*5+i*2)*(t<20.2))
        if s==9:gshadow(0,False);tree(SKC,False);tree(TH,True);look(L_((40.30,-3.6,.50),(40.10,-2.35,.55),OUTC(u*1.1)),L_((40.05,0,.95),(40.0,0,.45),OUTC(u*1.1)),35,fs=11)
        else:
            w=sm((t-19.55)/.95);gshadow(0,False);tree(SKC,True);tree(TH,False);x=-.78+.70*w;ph=(x+.78)*2*pi/.30;SKC.location=(x,-.46,0);on=w<.999
            for i,q in enumerate(SKF):c_=math.sin(ph+i*pi)*on;q.location=((-.062,.062)[i]+.055*math.cos(ph+i*pi)*on,0,.012+.05*max(0,c_));q.rotation_euler=(0,0,(1.35,1.45)[i]*on+(.10,.45)[i]*(1-on) if on else (.05,.40)[i])
            look(L_((40.09,-1.75,.36),(40.10,-1.62,.34),u),(40.03,-.1,.305),35,fs=9)
    elif s==11:   # night, paper arrows
        living(None);tree(ARR,True);curt(((0,.68,1.0),),legs=.9,t=t);tree(CSH,True);CSH.location=(0,-.09,0);CSH.scale=(1,1,.76);still(True)
        for f,x,sg in((E1,-.068,-1),(E2,.068,1)):sit(f,x,-.33,.026,.10,sg*(-.12),0,.05)
        g=1.7*(1-.25*(math.sin(t*31)>.75));glow(g,'none');world('#22336f',.34);fill(FL,(-2.0,-2.6,2.4),(0,-1.2,.0),95,.8,'#a4b6ff');point(P1,(.0,-.75,.55),3.2*g/1.7,'#ff9a5a');v=sm(u*1.04)
        look(L_((.05,-3.75,1.02),(.02,-1.95,.60),v),L_((.0,-2.62,.0),(.0,-.02,.32),v),35,fs=11)
    elif s==12:
        living(None);curt(((0,.68,1.0),),legs=.9,t=t);tree(CSH,True);CSH.location=(0,-.09,0);CSH.scale=(1,1,.76);still(True,.012*math.sin(t*2))
        for f,x,sg in((E1,-.068,-1),(E2,.068,1)):sit(f,x,-.33,.026,.10-.05*sm((r-.3)/.3),sg*(-.12),0,.05)
        g=1.7*(1-.40*math.exp(-((r-.34)/.10)**2));glow(g,'none');world('#22336f',.34);fill(FL,(-1.4,-1.8,1.5),(0,0,.35),34,.6,'#b4c2ff');point(P1,(.0,-.75,.55),2.6*g/1.7,'#ff9a5a');look(L_((.05,-1.42,.50),(.03,-1.28,.47),e),(0,0,.315),35,fs=7)
    elif s in(13,14):
        use('P');off();PH.rotation_euler=(0,0,0);PH.location=(0,0,.002)
        if s==13:
            show(SC,'c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'c0');world('#eaf0ff',.52);day(3.6,'#ffe8c0',(60,0,0),222,42,t,.34);fill(FL,(60-.4,.3,.7),(60,0,0),2,.3,'#ffffff');b=0<=t-T_C2<.12;PH.location=(math.sin(t*130)*.0006*b,0,.002);z=OUTC((t-T_W)/3.2);top((60,.016,0),.340-.058*z,0,.06)
        else:
            show(SC,'l1' if t>=T_PING else 'l0');world('#eaf0ff',.52);day(3.6,'#ffe8c0',(60,0,0),222,42,t,.34);b=0<=t-T_PING<.42;PH.location=(math.sin(t*140)*.0014*b,0,.002);PH.rotation_euler=(0,0,math.sin(t*120)*.009*b);top((60,.012,0),.305-.022*OUTC((t-T_PING)/.2),0,.06)
    elif s==15:   # her side of the curtain
        use('D');off();o=OUTC((t-T_OPEN)/.30);dopen(o,t);B_(dcu,'Emission Strength').default_value=.42*(1-o);k=o
        world('#ffb27a',.10+.22*k);fill(FL,(20,2.2,1.1),(20,.3,.3),1.0+38*k,1.0,'#fff0d0');point(P1,(20,.35,1.25),7,'#ff9a5a');RMQ.hide_render=False
        w=boing(t-T_OPEN-.02,5,26)*(t>T_OPEN)
        for f,x,sg in((D1,-.085,-1),(D2,.085,1)):f.pose(.16-.18*w+.05*math.sin(t*20+sg)*(t>T_OPEN+.2),sg*(.20+.20*w),.06);f.e.rotation_euler=(0,0,0);f.at(x+sg*.02*max(0,w),.62,.012+.05*max(0,w))
        gg=1+.05*boing(t-T_OPEN-.10,4,16)*(t>T_OPEN+.1);
        for m in MUMS:m.scale=(gg,1,1);m.location=(0,0,-.10+.05*abs(math.sin((t-T_OPEN)*10))*(t>T_OPEN+.15))
        look(L_((20,-.42,.80),(20,-.36,.78),e),(20,1.0,.56),27,fs=9)
    elif s==16:   # two shadows on the wall
        living(None,0);a=pi*sm((r-.50)/.34)+.22*math.sin(r*9);sx=math.cos(a);sx=math.copysign(max(.16,abs(sx)),sx);z=.045*abs(math.sin(r*6))
        day(5.6,'#ffd896',(W0+.80,WY,1.10),282,14,t,2.6,True);dd=-V((math.cos(math.radians(282))*math.cos(math.radians(14)),math.sin(math.radians(282))*math.cos(math.radians(14)),math.sin(math.radians(14))));world('#cfe0ff',.32);fill(FL,(W0+1.0,-2.6,2.0),(W0,0,1),14,1.6,'#ffe9d0')
        tree(LV,False);shadows([(hug_(1.0),0,z-.02,sx)],dd,W0);look(L_((W0+.05,-3.15,1.05),(W0,-2.95,1.10),u),(W0+.0,0,1.18),35,fs=9)
    else:   # New Year's Eve: everybody behind the curtain
        living('tv' if s==18 else None,0);family(True);tree(PTY,True);PX=dict(gran=-.440,dad=-.215,mum=.015,bro=.205,dog=.420);wob=lambda i:.5*math.sin(t*1.9+i*2)
        curt(((PX['gran'],1.46,.9),(PX['dad'],1.76,1.0),(PX['mum'],1.62,.95),(PX['bro'],1.36,.95),(PX['dog'],.40,.9)),t=t,sway=.35+.5*(s==17)*(r<.7),pins=[(PX[k_]+sg*w_,-.090-rr) for k_,w_,rr in(('dad',.060,.042),('mum',.050,.036),('bro',.046,.030+.045*max(0,math.sin(t*2.3)))) for sg in(-1,1)]+[(PX['gran']+sg*.052,-.135) for sg in(-1,1)]);home({'lights':1})
        for i,e_ in enumerate(GRS):sg=(-1,1)[i];tap=.22*max(0,math.sin(t*7.5))*(i==1);e_.location=(PX['gran']+sg*.052,-.180,0);e_.rotation_euler=(-tap,0,sg*.14)
        for i,(k_,yy) in enumerate((('dad',-.080),('mum',-.085),('bro',-.085))):
            for j,f in enumerate(FAM[k_]):sg=(-1,1)[j];stand(f,PX[k_]+sg*(.060,.050,.046)[i],yy,sg*.13,0,(.18*max(0,math.sin(t*2.3)) if k_=='bro' else 0),wig(t+i*1.3+j*.5,.36,8)*(j==i%2))
        DOG.location=(PX['dog'],-.150,0);SNT.location.z=.004*math.sin(t*3);SNT.rotation_euler=(0,.05*math.sin(t*1.7),.10*math.sin(t*1.3));TAIL.location=(.150,.10,.06);TAIL.rotation_euler=(.1,.75+.45*math.sin(t*13),0)
        c=[('#49c8ff',1.0),('#ff6ab0',.8),('#ffd84a',.95),('#8cf060',.85)][int(t*3.2)%4];kf=int(t*6.4)%4;TVS.data.materials[0]=TVM[(int(t*3.2)*1+0)%4]
        if s==17:
            world('#4a5296',.40);fill(FL,(-1.2,-2.2,1.5),(0,0,.2),58,.7,'#ffd0a0');fill(F2,(1.6,-1.8,1.6),(0,0,.3),24,.8,'#a8b8ff');x=-.40+.80*sm(r/1.70);look((x+.04,-1.45,.36),(x,-.1,.185),35,fs=6)
        elif s==18:
            tree(SOF,True);STO.location=(-.44,-.62,0);TV_.location=(-.435,-.62,.370);TV_.rotation_euler=(0,0,.34)
            for f,x,sg in((G1,-.075,-1),(G2,.045,1)):f.pose(.10+.22*max(0,math.sin(t*9.5+sg)),sg*.22+.18*math.sin(t*9.5),.05);f.e.rotation_euler=(0,0,0);f.at(x,.05,.330)
            world('#39427f',.34);fill(FL,(-1.0,-2.0,1.4),(0,0,.4),24,.8,'#ffc78e');fill(F2,(-.75,-1.15,1.05),(0,-1.6,.3),20*c[1],.5,c[0]);point(P1,(-.05,-.75,.75),4.5*c[1],c[0]);z=OUTC((t-37.0)/1.0)
            look(L_((.03,-2.95,.92),(.02,-2.80,.86),e),L_((-.02,-.6,.40),(.0,0,.36),z*.6),35,f=1.35+1.35*sm((t-37.2)/.6),fs=2.4)
        else:
            c2=tuple(.5+.5*q for q in lin(c[0])[:3]);world('#39427f',.36);fill(FL,(-1.2,-2.4,1.6),(0,0,.2),46,.9,'#ffc78e');point(P1,(-.62,-1.10,.85),6.5*c[1],c[0]);point(P2,(.6,-1.4,.8),2.4*c[1],c[0]);look(L_((.0,-2.14,.44),(.0,-2.04,.42),sm((t-40.4)/2.6)),L_((-.005,0,.31),(-.005,0,.0),sm((t-40.45)/1.1)),35,fs=9)
    return s
def fast(t):return t<2.25 or 25.8<=t<26.95 or 7.9<=t<9.3 or 10.85<=t<16.65 or 20.7<=t<21.4 or T_PING-.05<=t<T_PING+.45 or 31.4<=t<33.8 or 35.65<=t<36.6 or T_TORCH-.05<t<T_TORCH+.2 or any(c-.05<=t<c+.14 for c in(T_C1,T_C2))
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):
            if not os.path.exists(f'an/{i:04d}.jpg'):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        pr=lambda t:next((k for k,(a,b) in enumerate(((19.4,20.8),(21.9,25.45),(2.25,5.55),(35.4,41.9),(7.2,8),(9.3,10.9),(33.8,35.4),(41.9,43.2),(16.6,19.4))) if a<=t<b),99)
        for i in sorted(range(int(LEN*FPS)),key=lambda i:pr(i/FPS)) if 'all' in sys.argv else range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+[T_C1,T_C2,T_W]) and not fast(t):continue
            if t>41.9 and i%4 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
