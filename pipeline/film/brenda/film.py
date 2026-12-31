import warnings;warnings.filterwarnings('ignore')
exec(open('set17.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=46.4
# 0 hook | 1 the sign | 2 Brenda has | 3 lunch | 4 my alarm | 5 his alarm | 6 the torch | 7 the flask | 8 Memopai | 9 ping | 10 both sides | 11 there it was | 12 he poured | 13 Brenda sleeps | 14 three cups | 15 tonight
CUT=[0,3.55,5.35,6.72,8.55,12.12,13.20,14.75,22.62,28.35,29.72,31.36,34.22,35.62,38.15,41.75]
T_TURN=5.52;T_RING,T_SLAM=9.25,10.92;T_C1C,T_C2C=17.42,17.78;T_NOTE=20.95;T_DAY=21.25;T_C1,T_C2=25.60,27.42;T_PING,T_P2=29.18,30.10;T_CUP3=40.62
BANG=[(41.85,.36,.36,'#ff4f9a',.85),(42.6,.66,.33,'#ffc23a',.95),(43.3,.47,.30,'#4fc3ff',.9),(43.9,.27,.29,'#8dff7a',.9),(44.5,.74,.31,'#ff6a4a',1.0),(45.1,.48,.25,'#ffe9b0',1.2)]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def drop(a,h=.5,d=.22):return h*max(0,1-a/d)**2*(a<d)+.018*abs(damp(a-d,9,24))*(a>=d) if a>=0 else 9
def hill(on_flask=False):
    use('A');S.view_settings.exposure=.55;point(P1o);point(P2o);fill(F2,(0,0,1),(0,0,0),0,.5,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,.5,'#ffffff')
    for e in(FA,M1,M2,STRM,MTT,BAG):tree(e,False)
    tree(SGN,True);birds(0,False)
def sun_(e,c,az,el,ang=.02):day(e,c,(0,0,1),az,el,0,1,False);SUN.angle=ang
def light(m,u=0):
    if m=='gold':sun_(5.2,'#ffb266',84,9,.03);world('#ffc9a0',.50);fill(FL,(-1.6,-4.2,2.6),(0,0,.8),95,2.6,'#ffd9c0')
    if m=='noon':sun_(4.6,'#fff4df',236,44,.02);world('#cfe6ff',.62);fill(FL,(1.6,-4.2,2.6),(0,0,.8),40,2.4,'#ffffff')
    if m=='night':sun_(.35,'#8fa8ff',130,40,.05);world('#4a5cc0',.42);fill(FL,(-1.4,-4.0,2.8),(0,0,.8),26,2.0,'#9fb4ff')
    if m=='rise':   # u 0 = blue .. 1 = gold
        sun_(5.4*sm((u-.42)/.45),'#ffb266',84,3+7*u,.03);c=[a*(1-u)+b*u for a,b in zip(lin('#4a55b0'),lin('#ffc9a0'))];bg.inputs[0].default_value=(*c[:3],1);bg.inputs[1].default_value=.32+.20*u;fill(FL,(-1.6,-4.2,2.6),(0,0,.8),24+76*u,2.6,'#ffd9c0' if u>.5 else '#c9c4ff')
def bed(cl=False,pm=False):
    use('B');S.view_settings.exposure=.55;point(P1o);point(P2o);fill(F2,(20,0,1),(20,0,0),0,.5,'#ffffff');fill(F3,(20,0,1),(20,0,0),0,.5,'#ffffff');tree(AC,cl);tree(DG,pm);tree(PW,False);[setattr(o,'hide_render',True) for q in BJ for o in q]
    for e,R in BP:tree(e,False)
    for e,sx in zip(BH,(1,-1)):e.location=(sx*.30,.60,.735);e.rotation_euler=(-.50,sx*.10,0)
def hall():
    use('C');S.view_settings.exposure=.55;point(P1o);point(P2o);fill(F3,(40,0,1),(40,0,0),0,.5,'#ffffff');tree(NOT,False)
    for e in(MC1,MC2,MC3):tree(e,False)
    for q in(T1_,T2_,T3_):q.hide_render=True
    for e in HC:tree(e,True)
def hall_light(m,k=0,c='#ffffff'):
    if m=='eve':sun_(0,'#ffffff',0,40);world('#5a64b8',.26);fill(FL,(39.0,-1.7,1.35),(40,.1,.2),27,.45,'#ffc588');fill(F2,(40.1,.30,.95),(40,-.9,.0),.8+7*k,.45,c)
    if m=='day':sun_(0,'#ffffff',0,40);world('#cfe2ff',.62);fill(FL,(39.0,-1.9,1.5),(40,.1,.2),16,1.4,'#e8f1ff');fill(F2,(40.0,.30,1.0),(40,-.8,-.1),16,.55,'#fff6e2')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    br=math.sin(t*3.1)
    if s in(0,1,2):
        hill();light('gold');us(False);fill(F2,(-.6,-2.3,1.6),(0,-.2,1.1),22*(1-sm((t-.62)/.55)) if t<1.2 else 0,.35,'#ffe3c4');world_view(BT_,'gold%d'%int(t*12),a='gold',sun=1.25+.16*t,sx=.655)
        ef=.55*max(0,damp(t-.35,5,22))+.4*max(0,damp(t-2.4,6,24))
        if s==0:g_k=1-sm((t-.62)/.55);brenda(0,0,.10+(pi*.93-.10)*g_k,.10*g_k-.02,0,.26,t*15,(ef,.3*ef),br,hz=.05,hy=-.16*g_k,z=.09,gs=t<1.2,tail=.7*damp(t-.12,2.2,24)+.6*damp(t-2.1,3,24));birds(t);z=OUTC(t/3.0);look(L_((.08,-3.00,1.36),(-.02,-2.62,1.30),z),L_((.02,0,1.10),(.0,0,1.06),z),40,3.0,5.6)
        elif s==1:brenda(0,0,.1,0,0,.3,t*7,(0,0),br,hz=.05,z=.09,tail=.7*damp(t-3.9,2.5,24));SGN.rotation_euler=(.02*math.sin(t*2),.030*math.sin(t*2.6),0);z=OUTC(r/1.6);look(L_((-.09,-2.10,.86),(-.05,-1.78,.80),z),L_((.0,-.2,.80),(0,-.2,.76),z),38,1.65,4)
        else:
            k=back((t-T_TURN)/.42) if t>T_TURN else 0;y=(pi-.10)*k;brenda(0,0,y,.10*k,.0,.30+.55*(1 if 6.30<t<6.42 else 0),(t-5.9)*15 if t>5.9 else 0,(.25*damp(t-5.9,5,26),.25*damp(t-6.0,5,24)),br,hy=-.16*k,hz=.05,z=.09,gs=t>5.62);z=OUTC(r/1.0);fill(F2,(-.5,-1.6,1.5),(0,-.2,1.05),13,.35,'#ffe3c4');look(L_((.05,-1.62,1.28),(.03,-1.20,1.24),z),L_((0,-.10,1.14),(0,-.24,1.150),z),42,1.0,4)
    elif s==3:
        hill();light('noon');world_view(BT_,'noon',a='noon');a=r-.02;dz=lambda a:drop(a,.40,.20)-.018*sm(a/.2)*0
        us(True,.50,-.50,.03*damp(a-.2,6,16),(.10*sm((r-.9)/.3),.02),(.55*sm((r-.55)/.3),-.55*sm((r-.60)/.3)),(dz(a),dz(a-.12)),br)
        y=pi*.52*sm((r-.35)/.25)-pi*1.02*sm((r-1.05)/.3);brenda(0,0,y,.05,0,.30,t*8,(.4*damp(r-.2,6,24),.4*damp(r-.32,6,24)),br,hz=.05,z=.09);SGN.rotation_euler=(0,.05*damp(a-.2,4,20),0)
        tree(BAG,False);BAG.location=(-.79,-.02,.86);BAG.rotation_euler=(.10,-.20+.1*damp(a-.32,5,20),0);z=OUTC(r/1.6);look(L_((.0,-4.25,1.42),(.0,-3.95,1.38),z),(0,0,1.02),40,4,7)
    elif s in(4,5):
        bed(s==4,s==5);duv(math.sin(t*2.2));NX,NY,NZ=.84,.66,.58
        for q,(h_,sx) in enumerate(zip(BH,(1,-1))):h_.location.z=.735+.008*math.sin(t*2.2+q)
        if s==4:
            k=sm((t-11.30)/.62);world_view(WT,'b%d'%int(k*8),**(dict(a='night') if k<=0 else dict(a='noon') if k>=1 else dict(a='blue',b='noon',u=k)))
            sun_(4.4*k,'#fff0d0',174,24,.03);world('#4a55b0' if k<.5 else '#cfe0ff',.34+.28*k);fill(FL,(21.6,-1.5,1.9),(20.6,.6,.6),16+18*k,.8,'#ffc992' if k<.5 else '#ffffff');fill(F2,(18.3,.43,1.3),(20.6,.6,.7),5+20*k,.6,'#8fa4ff' if k<.5 else '#ffffff')
            rg=T_RING<=t<T_SLAM+.05;h=5.985 if t<T_RING else 6.0;sl=t-T_SLAM;AC.location=(20.-20+NX,NY,NZ+.005*abs(math.sin(t*70))*rg);AC.rotation_euler=(0,.09*math.sin(t*75)*rg,1.15);clk(h+(4.6*k if k>0 else 0));HAM.rotation_euler=(0,.25*math.sin(t*90)*rg,0)
            if sl>-.16:
                tree(PW,True);q=min(1,(sl+.16)/.16)**2;PW.location=(NX-.06,NY-.04,NZ+.62*(1-q)+.200-.095*q+.012*damp(sl,9,22)*(sl>0));PW.scale=(1.02,1.02,1.05);PW.rotation_euler=(.10,-.9*(1-q)+.16,.25);AC.scale=(1,1,1);AC.location=(NX+.03*q,NY-.02*q,NZ);AC.rotation_euler=(0,.32*q*(sl>-.03),1.15)
            z=OUTC(r/3.2);look(L_((21.72,-.02,.92),(21.60,-.02,.90),z),L_((20.55,.62,.725),(20.52,.62,.735),z),36,1.0,3.2)
        else:
            world_view(WT,'late',a='late');sun_(1.6,'#ff9a70',176,12,.03);world('#8a6ab8',.42);fill(FL,(21.6,-1.5,1.9),(20.6,.6,.6),14,.8,'#ffc992');fill(F2,(18.3,.43,1.3),(20.6,.6,.7),13,.6,'#ff9f8a')
            DG.location=(NX,NY-.02,NZ+.004*abs(math.sin(t*60))*(t>12.75));DG.rotation_euler=(0,0,1.08+.010*math.sin(t*70)*(t>12.75));z=OUTC(r/1.0);look(L_((21.66,.02,.90),(21.46,.12,.82),z),L_((20.60,.62,.70),(20.70,.63,.675),z),36,.85,3.2)
    elif s==6:
        hill();light('night');world_view(BT_,'n6',a='night',moon=True);us(True,.50,-.50,0,(.0,.12),(-.10,.12),(0,0),br);k=1 if t>13.42 else 0;fl=k*(1 if t>13.52 or int(t*24)%2 else .2)
        brenda(0,0,pi-.12,.10,0,.28+.70*(14.08<t<14.18),0,(.25*damp(t-14.2,5,26),0),br,hy=-.16,hz=.05,z=.09);fill(F2,(.10,-2.7,1.25),(0,-.2,1.05),30*fl,.10,'#fff1d2')
        for (e_,u_,l_,p_,g_,_) in EYE:B_(g_.data.materials[0],'Emission Strength').default_value=2.5+10*fl
        z=OUTC(r/1.3);look(L_((.0,-3.55,1.36),(.0,-2.75,1.24),z),L_((0,0,1.02),(0,-.1,1.03),z),40,3.0,5)
    elif s==7:
        hall();k=sm((t-T_DAY)/.75);a=t-14.75;fl_a=(t-15.2)%1.9/1.9;bg_=[(.40,.22,'#ff4f9a',t-14.9,.8),(.62,.26,'#ffc23a',t-16.6,.8),(.45,.16,'#4fc3ff',t-18.4,.8)] if t<20.4 else []
        gl_=max([max(0,1-x[3]/1.7) if 0<=x[3]<1.7 else 0 for x in bg_] or [0]);cc=next((x[2] for x in bg_ if 0<=x[3]<1.7),'#ffffff')
        world_view(HT_,('n%d'%int(t*24) if gl_>0 else 'dark') if k<=0 else 'd%d'%int(k*10),**(dict(a='night',bangs=bg_) if k<=0 else dict(a='noon') if k>=1 else dict(a='blue',b='noon',u=k)))
        hall_light('eve' if k<.5 else 'day',gl_*.7,cc);z_=drop(a-.02,.0,.2);FC.location=(0,0,.0+drop(a,.30,.20) if a<.6 else 0);FC.rotation_euler=(0,.05*damp(a-.2,6,20),.4);tree(MC1,t>T_C1C-.2);tree(MC2,t>T_C2C-.2)
        MC1.location=(.122,-.035,drop(t-T_C1C+.2,.35,.2));MC1.rotation_euler=(0,.08*damp(t-T_C1C,8,26),-.12);MC2.location=(-.122,-.035,drop(t-T_C2C+.2,.35,.2));MC2.rotation_euler=(0,.08*damp(t-T_C2C,8,26),.14)
        if t>T_NOTE-.16:tree(NOT,True);q=OUTC((t-T_NOTE+.16)/.2);NOT.location=(.0,-.098-.10*(1-q),.10*(1-q)*.6);NOT.rotation_euler=(-.10,.05,.0)
        z=sm(a/6.0);look(L_((40.14,-1.62,.46),(40.04,-1.22,.34),z),L_((40,0,.30),(40,0,.235),z),40,None,5)
    elif s==8:
        use('P');S.view_settings.exposure=.55;point(P1o);point(P2o);sun_(0,'#ffffff',0,40);world('#cdbcff',.42);fill(FL,(60.5,.5,.8),(60,0,0),5.2,.35,'#ffdcae');fill(F2,(59.4,-.3,.7),(60,0,0),2.4,.3,'#9fb0ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff')
        KS=[0, 4, 8, 11, 14, 18, 21, 25, 29, 33, 37, 41, 44];show(SCR,'c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KS[int(min(12,max(0,(t-23.05)/.17)))]);b=0<=t-T_C2<.12;PH.location=(math.sin(t*130)*.0006*b,0,0);z=sm((t-23.2)/2.2);h=.300-.075*z;at=V((60,.012+.014*z,0));co.location=at+V((0,0,h));co.rotation_euler=(0,0,.06*(1-z));cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    elif s==9:
        bed();duv(math.sin(t*2.2));world_view(WT,'night',a='night');sun_(0,'#ffffff',0,40);on=t>=T_PING;world('#4a55b0',.40);fill(FL,(21.7,-1.4,1.9),(20.8,.6,.6),10,.7,'#a9b6ff');fill(F2,(18.3,.43,1.3),(20.6,.6,.7),7,.6,'#8fa4ff')
        e_,R_=BP[0];e_.scale=(1,1,1);tree(e_,True);show(R_,'a1' if on else 'a0');b=0<=t-T_PING<.40;e_.location=(.80+.0014*math.sin(t*140)*b,.60,.590);e_.rotation_euler=(pi/2-.22,.0,1.15)
        e_.location.z=.582+.080*math.cos(.22);point(P1o,(20.93,.53,.72),(.9+1.2*OUTC((t-T_PING)/.1)) if on else .45,'#cfd6ff',.03);n_=V((math.sin(1.15),-math.cos(1.15),.10));c_=V((20.80,.60,.655));z=OUTC(r/1.2);look(c_+n_*(.46-.10*z)+V((0,0,.02)),c_+V((0,0,.012)),50,None,4)
    elif s==10:
        bed();a=t-T_P2;up=[back((t-30.50)/.26) if t>30.5 else 0,back((t-30.68)/.26) if t>30.68 else 0];duv(math.sin(t*2.2)*.5,(-.5*up[1],-.5*up[0]));world_view(WT,'night',a='night');sun_(0,'#ffffff',0,40);world('#4a55b0',.42);fill(FL,(20.4,-2.6,2.5),(20,.4,.6),20,.9,'#9fb0ff');fill(F2,(18.3,.43,1.3),(20.2,.6,.7),10,.6,'#8fa4ff')
        for i,(e_,R_) in enumerate(BP):
            sx=1-2*i;tree(e_,True);o_=t>=(T_PING if i==0 else T_P2);show(R_,'a1' if o_ else 'a0');b=(0<=t-(T_P2 if i else T_PING)<(1.0 if i==0 else .5));e_.scale=(1.75,)*3;e_.location=(sx*.80+.003*math.sin(t*140+i)*b,.56,.582+.140*math.cos(.25));e_.rotation_euler=(pi/2-.25,0,-sx*.25)
            point((P1o,P2o)[i],(20+sx*.80,.42,.80),(2.4 if o_ else .5)*(1+.25*math.sin(t*26)*b),'#dfe4ff' if i==0 else '#ffd9e6',.05)
        for q in(0,1):[setattr(o,'hide_render',up[q]<.05) for o in BJ[q]]
        for q,(h_,sx) in enumerate(zip(BH,(1,-1))):h_.location=(sx*.30,.60-.16*up[q],.735+.20*up[q]);h_.rotation_euler=(-.50+.50*up[q],sx*.10*(1-up[q])+.10*damp(t-30.9-q*.18,5,18),0)
        z=OUTC(r/1.4);look(L_((20,-2.62,1.62),(20,-2.36,1.52),z),(20,.50,.80),33,None,6)
    elif s in(11,12,13):
        k=sm((t-31.36)/2.35) if s==11 else 1;sn=-1.6+3.1*sm((t-31.55)/2.4) if s==11 else 1.55+.12*(t-34.2);w=min(1,k*2);w2=max(0,k*2-1)
        hill();light('rise',k);world_view(BT_,'r%d'%int(t*24),**(dict(a='blue',b='pink',u=w,sun=sn,glow=.35+.65*w,sx=.40) if k<.5 else dict(a='pink',b='gold',u=w2,sun=sn,glow=1,sx=.40)))
        if s==11:
            us(True,.02,-.44,.075*sm((t-32.4)/.6),(0,0),(0,0),(0,0),br,(0,0));brenda(.64,.02,pi-.30,.13,.12,1,0,(-.55,-.50),math.sin(t*1.9),hz=-.030,hy=-.235,lean=.05);tree(SGN,True);birds(t-31.0,t>33);z=OUTC(r/2.8);look(L_((.10,-4.35,1.36),(.06,-3.75,1.32),z),L_((.06,0,1.10),(.06,0,1.07),z),40,3.9,6)
            for M,x in((M1,-.10),(M2,-.36)):tree(M,True);M.location=(x,-.277,.916);M.rotation_euler=(0,0,.15)
            for q in(TE1,TE2):q.hide_render=False
        elif s==12:
            us(False);brenda(on=False);tree(SGN,False);tree(M1,True);tree(M2,True);TE1.hide_render=False;TE2.hide_render=False;M1.location=(.045,-.277,.916);M1.rotation_euler=(0,0,.10);M2.location=(-.100,-.277,.916);M2.rotation_euler=(0,0,-.10)
            p=.62+.38*sm((r+.02)/.24)-.55*sm((r-1.18)/.24);tree(FA,True);tree(FCA,False);tp=V((.052,-.277,1.075));an=-(.55+1.20*p);FA.rotation_euler=(0,an,0);n_=Euler((0,an,0)).to_matrix()@V((0,0,.246));FA.location=tp-n_+V((.055*(1-p),0,.035*(1-p)))
            tree(MTT,True);m_=FA.location+Euler((0,an,0)).to_matrix()@V((.0,-.052,.135));MTT.location=m_;MTT.rotation_euler=(pi/2+.1,0,0);MA.rotation_euler=(0,0,0);MTT.rotation_euler=(1.25,-1.25,0.0)
            fl_=p>.95;STRM.hide_render=not fl_
            if fl_:y_=tp.z-.006;zz=.916+.03+.045*sm((r-.3)/.85);setpts(STRM,[(tp.x-.004,-.277,y_),(tp.x-.010,-.277,y_-.02),(tp.x-.012,-.277,(y_+zz)/2),(tp.x-.012,-.277,zz)])
            TE1.location.z=.012+.058*sm((r-.3)/.85);z=OUTC(r/1.3);look(L_((.05,-1.24,1.13),(.06,-1.10,1.11),z),(.045,-.277,1.035),42,None,3.2)
        else:
            us(True,.02,-.44,.075,(0,0),(0,0),(0,0),br);b2=math.sin((t-35.6)*2.7);brenda(.64,.02,pi-.10,.15+.03*b2,.14,1,0,(-.55+.05*b2,-.50),b2*1.6,hz=-.030+.004*b2,hy=-.235,lean=.05);tree(SGN,True);fill(F2,(.2,-1.8,1.5),(.62,-.2,.98),13,.35,'#ffe3c4')
            for M,x in((M1,-.10),(M2,-.36)):tree(M,True);M.location=(x,-.277,.916);M.rotation_euler=(0,0,.15)
            z=OUTC((t-36.0)/.9);look(L_((.42,-2.05,1.18),(.62,-1.28,1.07),z),L_((.45,-.1,1.03),(.62,-.25,.98),z),42,None,4.5)
    elif s==14:
        hall();bg_=[(.40,.22,'#ff4f9a',t-38.3,.8),(.60,.18,'#8dff7a',t-39.5,.8),(.45,.26,'#ffc23a',t-40.75,.9)];gl_=max([max(0,1-x[3]/1.7) if 0<=x[3]<1.7 else 0 for x in bg_]);cc=[x[2] for x in bg_ if 0<=x[3]<1.7][-1] if gl_ else '#ffffff'
        world_view(HT_,'e%d'%int(t*24),a='night',bangs=bg_);hall_light('eve',gl_*.7,cc);FC.location=(.0,.075,0);FC.rotation_euler=(0,0,.4);a=t-T_CUP3
        for M,x,y,rz in((MC1,-.012,-.098,.0),(MC2,-.128,-.040,.12)):tree(M,True);M.location=(x-.035*back((a+.25)/.2)*(a>-.25)*(M is MC1)*0,y,.006*abs(damp(a,9,26))*(a>0));M.rotation_euler=(0,.04*damp(a,8,24),rz)
        tree(MC3,a>-.2);MC3.location=(.112,-.052,drop(a+.2,.35,.2));MC3.rotation_euler=(0,.09*damp(a,7,24),-.10)
        if a<=-.2:pass
        z=OUTC((t-39.9)/1.0);look(L_((40.05,-1.45,.42),(40.035,-.80,.235),z),L_((40,0,.27),(40.025,0,.105),z),40,None,5)
    else:
        hill();bg_=[(u_,v_,c_,t-t0,sz) for t0,u_,v_,c_,sz in BANG];world_view(BT_,'f%d'%int(t*24),a='night',bangs=bg_);light('night');world('#5066c8',.55);c=np.zeros(3)
        for u_,v_,c_,ag,sz in bg_:
            if 0<=ag<1.7:c+=np.array(lin(c_)[:3])*(1-ag/1.7)
        mx=float(max(c.max(),1e-6));fill(F2,(0,3.2,2.6),(0,0,.9),1+60*min(1.3,mx),1.2,'#ffffff');F2.data.color=tuple(c/mx) if mx>1e-4 else (1,1,1);fill(FL,(-1.4,-3.6,2.4),(0,0,.9),105,1.6,'#ffd2a8');us(False);y=.75*sm((t-42.9)/.35)*0
        g_k=1-sm((t-42.75)/.6);fill(F3,(.3,-1.8,1.6),(0,-.2,1.1),16*g_k,.35,'#ffe3c4');brenda(0,0,.15*math.sin(t*1.1)+(pi*.95-.1)*g_k,(-.12-.05*math.sin(t*1.4))*(1-g_k)+.08*g_k,0,.28,t*15 if g_k>.5 else 0,(.35*damp((t-41.95)%.9-.1,6,24),.3*damp((t-41.95)%1.3-.1,6,24)),br,hz=.05,hy=-.16*g_k,z=.09,scf=True,ht=True,gs=g_k>.6,tail=.5*math.sin(t*14)*(1 if 42.2<t<43.4 else .2));z=sm(r/2.0);look(L_((.0,-3.05,1.34),(.0,-4.95,1.30),z),L_((0,0,1.00),(0,0,.60),z),40,None,6)
    return s
def fast(t):return t<1.5 or T_TURN-.05<=t<6.1 or 6.72<=t<8.4 or T_RING<=t<11.95 or 12.7<=t<14.0 or 14.75<=t<15.3 or T_C1C-.2<=t<18.3 or T_NOTE-.2<=t<22.05 or T_PING-.05<=t<31.3 or 33.4<=t<35.62 or 35.9<=t<36.9 or T_CUP3-.75<=t<41.3 or 41.75<=t<43.9 or any(c-.05<=t<c+.12 for c in(T_C1,T_C2))
SWT=CUT[1:]+[23.05+.17*k for k in range(1,13)]+[T_C1,T_C2,T_PING]
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',324,576,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.043 for c in SWT) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
