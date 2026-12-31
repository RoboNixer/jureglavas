exec(open('set15.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=16;S.cycles.max_bounces=5
FPS=24;LEN=45.0
#  0 house at dusk | 1 door opens | 2 marble | 3 chat July | 4 barrow | 5 greenhouse | 6 chat promise | 7 chat December | 8 one lit window | 9 Sunday night | 10 Memopai | 11 ping | 12 the path | 13 the plate | 14 inside | 15 fireworks
CUT=[0,2.36,3.96,5.92,9.14,12.10,15.08,17.62,23.52,25.14,28.24,32.98,33.90,34.96,37.44,39.80]
T_NOV=19.42;T_S2,T_S3=26.16,27.16
T_WL,T_WR=.18,.52;T_R1=7.60;T_SQ,T_B1=10.35,11.24;T_GH=13.15;T_P2,T_P3=15.12,16.45;T_Q1,T_TY,T_Q3=19.45,21.0,22.16;T_C1,T_C2,T_PING=29.02,31.75,33.04;T_WIPE0,T_WIPE1=35.10,36.30
BANG={0:40.02,2:40.55,1:41.2,4:41.9,3:42.45,5:43.0}
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def top(at,h,yaw=0,tilt=0,fs=8):
    at=V(at);d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,yaw)).to_quaternion();co.rotation_euler=q.to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def off():
    for p in(P1,P2,P3):point(p)
    fill(FL);fill(F2);fill(F3);sun_(0)
def garden(sea,t,house=True):
    use('A');off()
    for k,(q,m) in SKY.items():q.hide_render=k!=sea;q.location.x=0
    s='win' if sea in('dusk','nite') else sea
    for k,e in SEA.items():tree(e,k==s)
    tree(GRN,s!='win');tree(HOU,house);tree(PUMH,house);tree(PUM,not house);tree(MTN,False);PUM.scale=(1,1,1);PUM.location=(0,0,0);PUM.rotation_euler=(0,0,0)
    for k in('d','n'):
        for o in WG[k]:o.hide_render=(k=='n')!=(s=='win')
    for i,l in enumerate(HOU.children_recursive):pass
    if house:
        tree(MB,False);wins(1);DR.rotation_euler=(0,0,0);dgq.hide_render=True;FA.hide_render=True;FB.hide_render=False
        for b in BU:b.set(-9)
        for o in CRB:o.hide_render=True
        PSN.hide_render=False;wiped(9)
    if sea=='aug':sun_(4.6,'#fff0cf',215,42);world('#bfe0ff',.75);fill(FL,(3,-5,3),(0,0,1),160,3,'#ffffff')
    if sea=='oct':sun_(4.4,'#ffbf72',208,24);world('#ffd9b0',.55);fill(FL,(3,-5,3),(0,0,1),160,3,'#ffe9d0')
    if sea=='dusk':sun_(.9,'#ff9f86',160,14,.2);world('#8f86e0',.50);fill(FL,(-3.5,-6,4.5),(0,0,1),330,4,'#b9b4ff');fill(F2,(4.5,3.0,3.5),(0,0,1.6),210,1.5,'#ff8f7a');smoke(t)
    if sea=='nite':sun_(.25,'#9db4ff',150,40,.1);world('#4d62c0',.34);fill(FL,(-3.5,-6,4.5),(0,0,1),190,4,'#8ea6ff');fill(F2,(4.5,3.0,3.5),(0,0,1.6),110,1.5,'#7f8cff');smoke(t,'#8f9cd8',.7)
def glow(k=1,kl=1,kr=1,door_=0):   # warm light out of the windows and the door
    wins(k,WIN['R'][1]['two'][0].hide_render is False,kl,kr);l,n1=surf(-128,1.12,.32);point(P1,l+V((0,0,-.05)),16*k*(kl+.02),'#ffa040');r,n2=surf(-52,1.12,.32);point(P2,r+V((0,0,-.05)),16*k*(kr+.02),'#ffa040');point(P3,(-.70,yF-.40,.30) if door_<=0 else (.0,yF-.12,.75),3.2*k if door_<=0 else 34*door_,'#ffa848')
_fr=fire
def fl_(t):
    for k in range(4):B_(FLM[k],'Emission Strength').default_value=8*(.55+.45*math.sin(t*4+k*1.7))
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        garden('dusk',t);fl_(t);kl=OUTC((t-T_WL)/.10)*(1-.7*(.12<t-T_WL<.17));kr=OUTC((t-T_WR)/.10)*(1-.7*(.12<t-T_WR<.17));glow(1,kl,kr);z=OUTC(t/2.6);look(L_((.55,-7.3,1.35),(.18,-5.5,1.22),z),L_((.05,0,1.30),(.02,0,1.18),z),35,fs=11)
    elif s==1:
        garden('dusk',t);fl_(t);a=.05+.40*back((r-.12)/.9);dgq.hide_render=False;DR.rotation_euler=(0,0,-a);glow(1,1,1,.25+.60*sm(r/.6));look(L_((.55,-4.3,.98),(.42,-3.75,.95),e),L_((.02,-1.2,.86),(.03,-1.2,.82),e),35,fs=9)
    elif s==2:
        use('J');off();sun_(4.8,'#fff0cc',222,44,.03);world('#cfe6ff',.55);fill(FL,(.3,-.4,.5),(0,0,.01),1.6,.4,'#ffffff');k=back((r+.12)/.42);SPM.scale=(k*1.0,)*3;SPM.location=(.012,.0,.004);x=-.110+(.110-.0165)*OUTC((r-.28)/.80);MRB.location=(x,-.006,.0155+.0*r);MRB.rotation_euler=(.4,-(x)/.0118,.3);look(L_((.004,-.200,.062),(-.002,-.158,.046),OUTC(r/1.9)),(-.0025,.0,.0195),50,fs=7)
    elif s==7 and t<T_NOV:   # somebody is building something: no door yet, a light behind the pumpkin, hammering
        garden('nite',t);tree(HOU,False);SNC_.hide_render=False;tree(P_,False);PUM.hide_render=False;tree(PUMH,False);tree(PUM,True);tree(FRO,False);u=r/(T_NOV-CUT[7]);hit=max(math.exp(-max(0,t-h)*14)*(t>=h) for h in(17.98,18.34,18.70,19.06));point(P1,(-1.05,1.55,1.0),60+130*hit,'#ffb050');point(P2,(1.15,1.5,1.3),40+90*hit,'#ffb050');PUM.scale=(1+.006*hit,1+.006*hit,1-.012*hit);FA.hide_render=False;FB.hide_render=True;look(L_((.9,-6.6,1.5),(.75,-6.0,1.4),u),L_((.05,0,1.2),(.05,0,1.15),u),35,fs=11)
    elif s in(3,6,7,9,10,11):
        use('P');off();MUG.location.z=-.012;tree(MUG,False)
        if s==3:show(SC,'h2' if t>=T_R1 else 'h1');sun_(3.6,'#fff0d0',228,48,.05);world('#dfeaff',.6);z=OUTC(r/.5);q=OUTC((t-T_R1)/.35);PH.location=(0,0,0);top(L_((0,.016,0),(0,.004,0),q),.325-.045*z-.012*u,.0,.06)
        if s==6:
            show(SC,'p3' if t>=T_P3 else 'p2');sun_(3.2,'#ffcf96',218,34,.05);world('#ffe6cc',.55);q=OUTC((t-T_P3)/.25);b=0<=t-T_P3<.12;PH.location=(math.sin(t*130)*.0006*b,0,0);top(L_((0,.012,0),(0,.0,0),q),.285-.01*u-.015*q,0,.06)
        if s==7:
            show(SC,'q3' if t>=T_Q3 else 'q2' if t>=T_TY else 'q1' if t>=T_Q1 else 'q0');world('#5a70b8',.55);fill(FL,(-.45,.35,.7),(0,0,0),6.0,.30,'#ffb466');fill(F2,(.5,-.5,.7),(0,0,0),3,.6,'#8fa8ff');q=sm((t-T_Q3+.1)/.5);top(L_((0,.016,0),(0,-.0125,0),q),.310-.030*OUTC((t-T_NOV)/5)-.082*q,0,.06-.05*q)
        if s==9:show(SC,'n0' if t>=T_S3 else 'n2' if t>=T_S2 else 'n1');r=t-max(q for q in(CUT[9],T_S2,T_S3) if t>=q);e=OUTC(r/.8);world('#243056',.35);fill(FL,(.0,-.05,.55),(0,0,0),.5,.2,'#8fb0ff');fill(F2,(-.5,.4,.6),(0,0,0),.7,.4,'#5f78c8');top((0,.016,0),.315-.022*e,{0:-.05,1:.05,2:0}[(t>=T_S2)+(t>=T_S3)]*(1),.06)
        if s==10:
            show(SC,'c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'c0');world('#6f80c8',.55);fill(FL,(-.45,.35,.7),(0,0,0),8.0,.30,'#ffbe78');fill(F2,(.5,-.5,.7),(0,0,0),3,.6,'#9fb4ff');b=0<=t-T_C2<.12;PH.location=(math.sin(t*130)*.0006*b,0,0);top((0,.016,0),.305-.035*OUTC(r/4),0,.06)
        if s==11:
            show(SC,'l1' if t>=T_PING else 'l0');sun_(3.2,'#ffc890',214,36,.05);world('#e8dcff',.55);b=0<=t-T_PING<.45;PH.location=(math.sin(t*140)*.0013*b,0,0);PH.rotation_euler=(0,0,math.sin(t*120)*.008*b);top((0,.016,0),.300-.025*OUTC((t-T_PING)/.2),0,.06)
        if s!=11:PH.rotation_euler=(0,0,0)
    elif s==4:
        garden('aug',t,False);g=(t-T_SQ)/.42;k=back(g) if g>0 else 0;kk=min(1.05,max(0,k));w=.33+.11*OUTC((t-CUT[4])/.9)+.08*k;barrow(kk);PUM.scale=(w,w*.98,w*(1-.07*boing(t-T_SQ-.2,7,26)*(t>T_SQ+.2)));PUM.location=(.02,0,.36-.24*kk+.02*(1-kk));PUM.rotation_euler=(.03,.04*kk,.5);z=OUTC((r)/2.2);look(L_((.70,-4.3,1.55),(.46,-3.6,1.30),z),L_((.0,0,.64),(.0,0,.80),z),35,fs=9)
    elif s==5:
        garden('oct',t,False);k=back((t-T_GH)/.55) if t>T_GH else 0;w=.52+.10*min(1,r/1.0)*(t<=T_GH)+(.10 if t>T_GH else 0)+.40*k;b=t-T_GH-.45;PUM.scale=(w,w,w);PUM.rotation_euler=(0,0,.35);zt=max(0,(2.22*w)-1.50);sway=.05*math.exp(-max(0,b)*2.2)*math.cos(b*13)*(b>0);gh(.05*k,max(0,2.22*w-.40)*min(1,max(0,k))+.22*math.sin(pi*min(1,max(0,(t-T_GH)/.55)))*(t>T_GH),.17*min(1,max(0,k))+sway);z=sm((t-T_GH+.25)/.9);look(L_((.45,-6.1,1.35),(.30,-7.7,1.6),z)+V((0,.35*sm((t-14)/1.2),0)),L_((0,0,.95),(0,0,1.78),z),35,fs=11)
    elif s==8:
        garden('nite',t);fl_(0);[setattr(o,'hide_render',True) for o in FAI.children_recursive if o.type!='EMPTY'];tree(P_,False);wins(1,False,1,.0);glow(1,1,.0);FA.hide_render=False;FB.hide_render=True;SKY['nite'][0].location.x=26;w_,n_=surf(-128,1.12);look(L_(w_+n_*2.9+V((.35,0,.12)),w_+n_*2.2+V((.30,0,.08)),e),L_(w_+V((.10,0,.02)),w_+V((.05,0,.0)),e),35,fs=9)
    elif s==12:
        garden('dusk',t);fl_(t);glow(1);b=abs(math.sin(r*2*pi/.62*.5));look(L_((.10,-5.9,1.45),(.03,-3.4,1.18),u)+V((.03*math.sin(r*2*pi/1.24),0,.035*b)),L_((.0,0,1.15),(.0,-1.2,.86),u),35,fs=11)
    elif s==13:
        garden('dusk',t);fl_(t);glow(1);wy=yF-.02
        X=lambda q:.36-.70*sm((q-T_WIPE0)/(T_WIPE1-T_WIPE0))
        x=X(t);z0=DZ+.575+.100;wob=.030*math.sin((t-T_WIPE0)*24)*(T_WIPE0<t<T_WIPE1);inn=OUTC((r)/.16);out_=sm((t-T_WIPE1)/.30);wiped(x+.02);crumbs(t,X);tree(MTN,out_<1);MTN.scale=(1.75,)*3;MTN.location=(x+.02+.35*(1-inn)-.55*out_,wy-.115-.10*out_,z0+wob-.02-.25*out_);MA.rotation_euler=(-.45,.55,0);MTN.rotation_euler=(0,.12*math.sin((t-T_WIPE0)*24),0)
        fill(F3,(.35,-2.6,1.6),(0,yF,.78),9,.5,'#ffd2a0');z=OUTC((t-T_WIPE1+.1)/.5);look(L_((.18,yF-1.55,.92),(.03,yF-1.63,.87),z),L_((-.01,yF,.79),(-.01,yF,.76),z),50,fs=8)
    elif s==14:
        use('I');off();world('#ffd9b8',.22);point(P1,(0,.30,1.60),30,'#ffe2bd');point(P2,(-.2,-.9,1.5),10,'#ffd9b0');point(P3,(0,.40,.62),1.2,'#6fb4ff');fill(FL,(0,-1.0,2.1),(0,.6,.4),15,.8,'#fff0dc');KSP.inputs['Location'].default_value=(0,-t*.8,t*.1)
        a=sm((r-.10)/.55);b=sm((r-.62)/.45)*(1-.25*sm((r-2.0)/.3));KT.location=(-.045*a-.02*b,.05-.135*a,.39+.135*a+.02*b);KT.rotation_euler=(0,.62*b,0);BLF.hide_render=False;KSO.hide_render=False
        MA_.rotation_euler=(0,1.12,0);KSO.rotation_euler=(0,-.62*b,0);GMT.location=(-.012,-.004,.262);GMT.scale=(1.25,)*3;GMT.rotation_euler=(0,-.62*b*.8,0);sp=KT.matrix_basis@V((.138,0,.176));on=r>.98;STR.hide_render=not on;ln=min(1,(r-.98)/.10) if on else 0;zt=.468;tx=.135;setpts(STR,[tuple(sp),(sp.x+.6*(tx-sp.x),sp.y,sp.z-.012),(tx,-.085,sp.z+(zt-sp.z)*ln)])
        look(L_((.22,-1.10,1.10),(.05,-.86,.98),e),L_((0,.62,.72),(0,.62,.72),e),24,fs=8)
    else:
        garden('nite',t);tree(P_,True);fl_(t);tree(MB,True);wins(1,True);glow(1.2);fire({i:t-b for i,b in BANG.items()});PSN.hide_render=True;z=OUTC(r/3.8);look(L_((.45,-5.4,1.15),(.12,-7.6,1.75),z),L_((.16,-.6,.32),(.10,0,.24),z),35,fs=11)
    return s
def fast(t):return 17.9<=t<19.4 or t<2.7 or 2.36<=t<3.5 or 3.96<=t<5.3 or 9.14<=t<11.4 or 12.10<=t<15.08 or T_PING-.05<=t<37.0 or 39.8<=t<43.8 or any(c-.05<=t<c+.18 for c in(T_R1,T_P3,T_NOV,T_S2,T_S3,T_Q1,T_TY,T_Q3,T_C1,T_C2))
def pics():
    pose(38.6);look((0,-1.05,1.05),(0,.62,.90),26,fs=11);shoot('inside.jpg',850,1050,16);from PIL import Image;Image.open('inside.jpg').save('inside.png')
    for t,n,L,T,f in((5.0,'jul',(.004,-.112,.036),(.000,0,.0135),1.0),(11.6,'aug',(.5,-4.4,1.3),(0,0,.52),1),(14.6,'oct',(.3,-7.4,1.6),(0,0,1.45),1)):
        pose(t);look(L,T,50 if n=='jul' else 35,fs=9);w_,h_={'jul':(576,610),'aug':(576,430),'oct':(576,560)}[n];cam.lens*=h_/w_*.0+(1.55 if n!='jul' else 1.2);shoot(n+'.jpg',w_*3//2,h_*3//2,12);from PIL import Image;Image.open(n+'.jpg').save(n+'.png')
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=864,1536
    if sys.argv[1]=='pics':pics()
    elif sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,7);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+[T_NOV,T_S2,T_S3]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
