import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set19.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=48.7
# 0 the tower | 1 the room | 2 JANUARY door | 3 MARCH table | 4 JUNE cat | 5 Ruth asks | 6 April | 7 100 SOUPS | 8 windy night | 9 page 112 made me think of you | 10 doorstop | 11 Memopai | 12 ping 21:00 | 13 snooze | 14 ping 21:10 | 15 pages | 16 page 112 | 17 I texted Ruth | 18 welcome | 19 the end
CUT=[0,2.35,4.60,6.48,8.32,10.55,13.60,15.72,16.86,19.72,23.62,25.52,29.82,30.55,32.02,34.00,36.50,40.45,42.90,45.12]
CH_T=[10.55,11.10,11.45,11.85,12.15,12.55,13.60,14.55];T_SLAM=17.92;T_C1,T_C2=28.50,28.82;T_P1,T_P2=29.90,33.36;T_S1,T_S2=31.00,31.62;FL_T=[34.05,34.45,34.85,35.25,35.65,36.02];T_HAD=39.48;T_E1,T_E2=42.0,43.0
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def L2(a,b,u):return V(a).lerp(V(b),u)
def lamp(k,at=None):
    B_(shm,'Emission Color').default_value=lin('#ffb46a');B_(shm,'Emission Strength').default_value=1.5*k+.02;point(P1o,(-.055,-.40,ZT+.15),5.0*k if k else 0,'#ffb26a',.06)
def light(m,at=(0,-.4,.3),t=0):
    point(P2o);fill(F3,(0,0,1),(0,0,0),0,.5,'#ffffff');x,y,z=at
    if m=='day':day(4.6,'#ffdca4',at,-62,32,t,.9);world('#dff0ff',.55);fill(FL,(x-1.3,y-1.7,z+1.2),at,26,.9,'#fff0da');fill(F2,(x+1.3,y-.9,z+1.0),at,14,.6,'#ffe2c0');lamp(0)
    if m=='night':day(.45,'#8fb4ff',at,-62,34,t,.9);world('#3a5a9a',.34);fill(FL,(x-1.2,y-1.6,z+1.1),at,7,.9,'#9fc0ff');fill(F2,(x+1.2,y-1.0,z+.9),at,7,.5,'#ffb878');lamp(1)
    point(P2o,(XD+.55,.75,1.9),22 if m=='day' else 20,'#ffd08a',.15)
def door(a):DR.rotation_euler=(0,0,-a)
REST=((.07,-.02,.0),(.21,-.05,-.03),(.25,-.13,-.038),(.155,-.185,-.036))
def jan_at_door(dx=0,rz=0):JAN.open(0);JAN.at(-1.745+dx,-.69,0,rz)
def phoneP(k,at=(0,.012),z=0,h0=.300,h1=.226,bz=0):
    use('P');tree(SOUP,False);tree(APR.e,False);tree(PH,True);show(SCR,k);PH.location=(bz,0,0);at=V((60+at[0],at[1],0));h=h0+(h1-h0)*z;co.location=at+V((0,0,h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    point(P1o);point(P2o);day(0,'#ffffff',(0,0,0),0,40);world('#e6ecff',.46);fill(FL,(60.45,.5,.8),(60,0,0),5.0,.35,'#ffe6c4');fill(F2,(59.4,-.3,.7),(60,0,0),2.2,.3,'#9fb8ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff')
PICS=['pr0','pr1','pr2','pr3','pr4','p113'];LEFT=['pr0','pr1','pr2','pr3','pr4','p112']
def base(tb=0,mp=None,par=False,cat=True):
    use('A');tower(tb,0);tree(MP,False)
    if mp:tree(MP,True);show(MPR,mp)
    tree(PAR,par);JUN.at(4.28,-.66,.011,.03);door(1.30);jan_at_door();tilt(.046)
    LEM.location=(2.66,-.52,.53)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];br=math.sin(t*3.0)
    if s==0:
        base();tower(t,.9);light('day',(0,-.4,.28),t);z=OUTC(r/2.6);look(L2((.14,-1.66,.42),(.05,-1.40,.40),z),L2((.0,-.42,.335),(.0,-.42,.345),z),50,None,3.2)
    elif s==1:
        base();tower(t,.35);light('day',(.25,-.4,.4),t);z=OUTC(r/2.4);look(L2((.12,-1.62,.45),(.20,-2.36,.62),z),L2((.06,-.4,.34),(.16,-.35,.50),z),44,None,6)
    elif s==2:
        base();b=sum(math.exp(-((t-q)/.07)**2) for q in(4.95,5.55,6.10));door(1.30-.030*b);jan_at_door(.006*b,.03*b);light('day',(-1.7,-.6,.15),t);z=OUTC(r/1.9);look(L2((-1.30,-2.05,.34),(-1.34,-1.72,.27),z),L2((-1.75,-.55,.22),(-1.745,-.62,.13),z),46,None,4.5)
    elif s==3:
        base();light('day',(2.62,-.6,.3),t);rollt=6.62;a=t-rollt;j=.004*math.sin(t*16)*math.exp(-r*1.5);tilt(.046+j);q=TBL.rotation_quaternion;nx=(q@V((1,0,0)));x0=-.16;Y0=-.12;x=x0+.5*1.15*max(0,a)**2;edge=.262
        if x<edge:p=TBL.location+q@V((x,Y0+.03*(x-x0),.496+.029));LEM.location=p;ang=(x-x0)/.029
        else:
            te=rollt+math.sqrt((edge-x0)*2/1.15);vx=1.15*(te-rollt);b=t-te;p=TBL.location+q@V((edge,Y0+.03*(edge-x0),.525));zz=p.z-4.9*b*b;xx=p.x+vx*.24*b
            tb=math.sqrt(max(.01,(p.z-.029)/4.9))
            if b>tb:c=b-tb;zz=.029+max(0,1.25*c-4.9*c*c) if c<.255 else .029+max(0,.5*(c-.255)-4.9*(c-.255)**2);xx=p.x+vx*.24*tb+.14*c
            LEM.location=(xx,p.y-.05*b,zz);ang=(edge-x0)/.029+b*12
        LEM.rotation_quaternion=Quaternion((0,1,0),ang)
        z=OUTC(r/1.9);look(L2((2.54,-2.36,.88),(2.56,-2.26,.84),z),L2((2.655,-.62,.22),(2.655,-.62,.21),z),44,None,5)
    elif s==4:
        base();light('day',(4.28,-.6,.25),t);k=sm((t-8.90)/.30);k2=sm((t-9.85)/.35);tp=abs(math.sin((t-9.2)*5.2))*(9.2<t<10.45);CAT.pose(turn=.85*k-1.1*k2+.03*br,nod=.05*k,tilt=.10*k-.10*k2,ear=.2*k,flick=.8*damp(t-8.45,9,25)+.5*damp(t-9.5,9,25),breath=.010*br);P0=REST;tailw(P0[0],P0[1],(P0[2][0],P0[2][1],P0[2][2]+.03*tp),(P0[3][0]-.02,P0[3][1]-.01,P0[3][2]+.070*tp));z=OUTC(r/2.2);look(L2((4.20,-1.98,.50),(4.24,-1.70,.42),z),L2((4.28,-.6,.19),(4.28,-.6,.165),z),46,None,4)
    elif s in(5,6):
        i=max(j for j,q in enumerate(CH_T) if t>=q-1e-6);phoneP(CHT[i],(0,-.022+.0*r),.35*sm((t-10.5)/2.2)+.65*sm((t-13.5)/.5),h0=.262,h1=.226);co.location.y-=.012*sm((t-13.5)/.5)
    elif s==7:
        use('P');tree(SOUP,True);tree(APR.e,True);tree(PH,False);APR.open(0);point(P1o);point(P2o);day(3.6,'#ffe2b0',(60,0,0),-120,50,t,.34);world('#e6f0ff',.50);fill(FL,(59.5,.4,.8),(60,0,0),5,.35,'#fff0dc');fill(F2,(60.6,-.3,.6),(60,0,0),2.5,.3,'#ffe0c0');z=OUTC(r/.5);co.location=V((60,-.006,.80-.17*z));co.rotation_euler=(0,0,.05*(1-z));cam.lens=50;cam.dof.focus_distance=co.location.z-.05;cam.dof.aperture_fstop=5
    elif s==8:
        base();light('night',(-1.6,-.8,.2),t);point(P1o,(-.2,-1.3,.9),4,'#ffb26a',.1);g=sm((t-16.9)/.8);c=min(1,max(0,(t-T_SLAM)/.26))**2;a=(1.30+.10*g+.03*math.sin(t*21)*g)*(1-c);door(max(0,a)+.05*damp(t-T_SLAM-.26,10,40) if c<1 else .02*abs(damp(t-T_SLAM-.26,9,38)))
        u=min(1,max(0,(t-T_SLAM-.06)/.42));u=1-(1-u)**2.2;JAN.at(-1.745+.215*u,-.69-.385*u,.05*math.sin(pi*u)*(u<1),-pi/2*u*1.0,0,0);f=sm((t-T_SLAM-.40)/.42);JAN.open(3.02*f+.10*damp(t-T_SLAM-.82,8,26)*(t>T_SLAM+.82)) 
        lg_=1-c;point(P2o,(XD+.55,.75,1.7),20*lg_+.01,'#ffd08a',.15);sh=.012*damp(t-T_SLAM-.26,9,60);z=sm((t-T_SLAM-.2)/1.3);look(V((sh,0,sh))+L2((-1.22,-2.30,.74),(-1.53,-1.62,.72),z),V((sh,0,0))+L2((-1.68,-.55,.36),(-1.53,-1.16,.03),z),42,None,5)
    elif s in(9,):
        base();door(0);light('night',(-1.53,-1.075,.05),t);point(P1o,(-1.15,-1.45,.45),3.6,'#ffb878',.06);JAN.at(-1.53,-1.075,0,-pi/2);JAN.open(3.02);z=sm(r/3.6);co.location=L2((-1.51,-1.12,.48),(-1.531,-1.080,.372),z);co.rotation_euler=(.06*(1-z),0,.03*(1-z));cam.lens=50;cam.dof.focus_distance=co.location.z-.045;cam.dof.aperture_fstop=5;fill(FL,(-1.9,-1.3,.9),(-1.53,-1.07,0),3.5,.4,'#a9c4ff');fill(F2,(-1.1,-.9,.7),(-1.53,-1.07,0),4.5,.3,'#ffd0a0')
    elif s==10:
        k=int(min(10,max(0,(t-23.62)/.165)));p=(t-23.62)-k*.165;b=math.exp(-((p-.03)/.035)**2)*(k<10 or p<.1);base();door(1.30-.045*b);jan_at_door(.022+.010*b+.001*k,.02*k-.05*b);light('day',(-1.7,-.6,.15),k*.9);SUN.energy=(4.6,3.0,5.2,2.2,4.8,5.6,3.4,4.4,2.6,1.6,2.8)[k];look((-1.34,-1.66,.25),(-1.765,-.62,.12),46,None,4.5)
    elif s==11:
        i=int(min(10,1+max(0,(t-25.75)/.27)));k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KS[i];phoneP(k,(0,.014),sm((t-25.6)/2.4),h0=.285,h1=.228,bz=.0006*math.sin(t*130)*(0<=t-T_C2<.12))
    elif s==12:
        on=t>=T_P1;b=0<=t-T_P1<.40;base(0,'p1' if on else 'p0');light('night',(0,-.4,.45),t);MP.location=(.040+.0014*math.sin(t*140)*b,-.060,.079);z=OUTC(r/.8);look(L2((.02,-.86,ZT+.11),(.035,-.76,ZT+.105),z),(.030,-.45,ZT+.088),50,None,4)
    elif s==13:
        phoneP('s2' if t>=T_S2 else 's1' if t>=T_S1 else 's0',(0,.018),sm(r/1.2),h0=.262,h1=.235)
    elif s==14:
        on=t>=T_P2;b=0<=t-T_P2<.40;base(0,'p2' if on else 'p1');JAN.at(.66,-.62,.505,.02+.0);JAN.open(0);light('night',(.3,-.4,.5),t);z=sm((t-32.1)/1.3);MP.location=(.040+.0014*math.sin(t*140)*b,-.060,.079);look(L2((.20,-2.35,.72),(.055,-.80,ZT+.13),z),L2((.17,-.4,.46),(.030,-.45,ZT+.090),z),46,None,5)
        B_(MPR['p1'].data.materials[0],'Emission Strength').default_value=1.25 if on else .25
    elif s==15:
        use('D');tr=[];done=0
        for i,q in enumerate(FL_T):
            a=(t-q)/.46
            if a>=1:done=i+1
            elif a>0:tr.append((pi*sm(a),PICS[i],LEFT[i]) if i else (pi*sm(a),PICS[0],LEFT[1]))
        tr=[];cur=sum(t>=q+.46 for q in FL_T);beg=sum(t>=q for q in FL_T);SEQ=['pr0','pr1','pr2','pr3','pr4','pr1','p113'];LS=['pr4','pr1','pr2','pr3','pr0','pr2','p112']
        for i in range(cur,beg):tr.append((pi*sm((t-FL_T[i])/.46),SEQ[i],LS[i+1]))
        openbook(.05+.07*cur,LS[cur],SEQ[min(6,beg)],tr);INKQ.hide_render=True;BMK.hide_render=True;bklight(t);z=sm(r/2.5);look(L2((80.03,-.40,.70),(80.0,-.16,.70),z),L2((80.0,-.01,0),(79.99,-.006,0),z),50,None,7)
    elif s==16:
        use('D');openbook(.47,'p112','p113');BMK.hide_render=True;bklight(t);z=sm((t-36.5)/2.2);z2=sm((t-39.1)/.9);look(L2(L2((80.0,-.16,.70),(79.918,-.032,.385),z),(79.920,-.030,.375),z2),L2(L2((79.99,-.006,0),(79.918,-.002,.0),z),(79.920,-.006,.0),z2),50,None,7);tree(D,True) if False else None
        on=t>=T_HAD;INKQ.hide_render=not on
        if on:h=prof(.004+.016*.47);setpage(INKQ,[(-i/NS*PW,h(i/NS)+.0006) for i in range(NS+1)],True)
    elif s==17:
        phoneP('e3' if t>=T_E2 else 'e2' if t>=T_E1 else 'e1' if t>=41.05 else 'e0',(0,.018),sm((t-42.7)/.8),h0=.262,h1=.232,bz=.0006*math.sin(t*130)*(0<=t-T_E2<.14))
    elif s==18:
        base(0,None);light('night',(.4,-.4,.5),t);fill(F2,(-.2,-1.4,1.3),(.7,-.5,.6),13,.4,'#ffc48a');point(P2o,(.15,-.9,.95),3.5,'#ffb46a',.08);catat(.74,-.44,.52);CAT.pose(turn=.55+.05*br-.5*sm((t-44.3)/.4),nod=-.04,tilt=.08,ear=.3,flick=.7*damp(t-43.1,9,25),breath=.010*br);tailw((-.07,-.03,.0),(-.17,-.07,-.01),(-.16,-.20,-.01),(-.05,-.235,.0));JAN.at(.60,-.72,.515,.10);JAN.open(0);z=OUTC(r/2.2);look(L2((.44,-2.25,1.0),(.48,-2.05,.96),z),L2((.53,-.4,.775),(.55,-.4,.775),z),44,None,5)
    else:
        base(par=True);JUN.at(3.9,-3,0);light('day',(4.28,-.6,.25),t);catat(4.28,-.560,.095);k=sm((t-45.9)/.35);k2=sm((t-47.2)/.4);CAT.pose(turn=-.75*k+1.3*k2+.03*br,nod=.06*k,tilt=-.10*k+.12*k2,ear=.2*k,flick=.8*damp(t-45.6,9,25)+.6*damp(t-47.0,9,25),breath=.010*br);tp=abs(math.sin((t-46.2)*3.2))*(t>46.2);tailw((.08,-.01,.0),(.22,-.05,-.05),(.265,-.14,-.075),(.215,-.20,-.070+.04*tp));z=OUTC(r/2.6);look(L2((4.27,-1.60,.34),(4.28,-2.12,.31),z),L2((4.28,-.62,.20),(4.28,-.62,.055),z),46,None,4.5)
    if s not in(18,19) and CAT.o[2]!=.063:catat(4.28,-.585,.063)
    return s
def bklight(t):
    point(P1o,(80.30,.20,.36),3.0,'#ffb878',.05);point(P2o);day(0,'#ffffff',(0,0,0),0,40);world('#4a6aa8',.40);fill(FL,(79.6,.5,.8),(80,0,0),5.5,.5,'#ffe2bc');fill(F2,(79.6,-.4,.7),(80,0,0),2.2,.4,'#a9c4ff');fill(F3,(80,0,1),(80,0,0),0,.5,'#ffffff')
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
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            if not set(sys.argv)&{'all','sub'} and i%2:continue
            if 'sub' in sys.argv and max(k for k,q in enumerate(CUT) if i/FPS>=q-1e-6) in(5,6,7,9,11,12,13,16,17):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(i/FPS);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
