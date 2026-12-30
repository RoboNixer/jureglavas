exec(open('set10.py').read())
FPS=24;END=42.4;RW,RH=720,1280
# 0 museum | 1 sign, the light comes on | 2 January, frame | 3 label | 4 rope | 5 Grandma's shadow | 6 ticket | 7 night, she waves | 8 the square, close | 9 bedtime, chat | 10 lock | 11 wall 1 | 12 wall 2 | 13 wall 3 | 14 the lens | 15-17 good night, walls | 18 old wall, logo
CUT=[0,3.66,6.42,7.90,11.10,12.60,13.85,15.28,18.95,21.30,27.05,28.45,30.35,31.70,32.35,33.62,34.72,35.68,36.60]
def L_(a,b,u):return V(a).lerp(V(b),u)
def cols(xs,z0,z1):
    P=[]
    for i,x in enumerate(xs):P+=[(x,z0),(x,z1)] if i%2==0 else [(x,z1),(x,z0)]
    return P
P1_=cols([.70-.27*i for i in range(6)],.10,2.46);P2_=cols([1.66-.27*i for i in range(6)],.10,2.46);P3_=cols([-1.66+.27*i for i in range(6)],.10,2.46);PL3=cols([-.135,0,.135],-.36,.36)
full=lambda w:np.full_like(w.base,2.0)
def walls(b,l,r):   # 0 white, 1 green, 'sq' the test square, 'old' green with a white square, (path, metres)
    for w,k in((WB,b),(WL,l),(WR,r)):
        if k==0:paint(w,0,lambda:w.base)
        elif k==1:paint(w,1,lambda:full(w))
        elif k=='sq':paint(w,'sq',square)
        elif k=='old':
            def f():
                M=full(w);c=(SQ[0],SQ[1]);a,b_=w.px(c[0]-.185,c[1]+.185),w.px(c[0]+.185,c[1]-.185);M[int(a[1]):int(b_[1]),int(a[0]):int(b_[0])]=0;return M
            paint(w,'old',f)
        else:
            P,m=k[:2];T=track(P,m);paint(w,('p',round(m,3)),lambda:stripe(square() if w is WB else np.zeros_like(w.base),w,T,.30));rollat(w.n,T[-1][0],T[-1][1]);RL.scale=(1,1,1)
    if not any(isinstance(k,tuple) for k in(b,l,r)):tree(RL,False)
MUS=('frame','plight','label','rope','cot','mobile','bench')
def rl(P,u):return plen(P)*(u*.90+.10*sm(u))
def wv(t):return math.sin(t*8.2)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);tree(LZ,False);WB.wet.default_value=.55
    if s not in(6,9,10):use('A');mob(t);BN.location=(0,-1.02,0)
    if s==0:
        show_(*MUS);walls('sq',0,0);day(t,(0,0,1.30),(.42,1,-.40));piclight(1);PL1.h.rotation_euler=(.10,0,.10+.12*math.sin(t*1.3));PL2.h.rotation_euler=(.12,0,-.10-.14*math.sin(t*1.1+1));look(L_((-.10,-2.95,1.30),(-.03,-2.45,1.30),e),L_((-.05,0,1.18),(0,0,1.20),e),37,fs=8)
    elif s==1:
        show_('frame','plight','label','rope','sign','cot','mobile');walls('sq',0,0);on=sm((r-.42)/.10);day(t,(0,0,1.30),(.42,1,-.40),k=.75-.25*on,fill=.85-.2*on);piclight(1.35*on);look(L_((.37,-2.16,1.12),(.36,-2.03,1.14),e),L_((.355,-.3,1.25),(.35,-.3,1.26),e),38,f=1.60,fs=11)
    elif s==2:
        jan=r<.42;q=r-.42;show_(*(('stool','tin') if jan else ('stool','tin','frame')));walls('sq',0,0);WB.wet.default_value=.18 if jan else .55;day(t,(0,0,1.35),(.42 if jan else .30,1,-.42 if jan else -.36),'#fff0dc' if jan else '#ffe3b4');z=max(0,1-q/.16)**2;w=math.exp(-q*4.5)*math.sin(q*26)*.05 if q>.16 else 0
        FR.location=(SQ[0],-.05*z,SQ[1]+.55*z);FR.rotation_euler=(0,w,0);look(L_((.10,-2.16,1.24),(.10,-2.06,1.24),e),L_((.09,0,1.20),(.09,0,1.20),e),37,fs=8)
    elif s==3:
        show_('frame','label','plight');walls('sq',0,0);day(t,(.2,0,1.42),(.10,1,-.34),'#ffe9c6');piclight(.6);k=sm(r/1.5);look(L_((.20,-1.15,1.36),(.425,-.68,1.250),k),L_((.20,0,1.36),(.430,0,1.225),k),42,fs=7)
    elif s==4:
        show_('frame','label','plight','rope','cot','mobile');walls('sq',0,0);day(t,(0,0,1.25),(-.30,1,-.46),'#fff3d6',1.1);piclight(.4);k=sm(r/.42);dz=.030*math.exp(-max(0,r-.42)*5)*math.sin(max(0,r-.42)*24)
        for i,(x,y,z) in enumerate(ROP0):rope.data.splines[0].points[i].co=(x,0,z+(.10*(1-k)+dz)*(1-(2*i/12-1)**2),1)
        for o,x in((P1,PSX[0]),(P2,PSX[1])):o.location=(x+(1-k)*(.5 if x>0 else -.5),PSY,0)
        look(L_((-.02,-2.38,1.16),(0,-2.26,1.16),e),L_((0,0,1.20),(0,0,1.20),e),36,fs=8)
    elif s==5:
        show_('frame','label','plight','rope');walls('sq',0,0);day(t,(.34,0,1.16),(.34,1,-.34),'#ffd6a0',1.45,.5);piclight(.5);person('gran',.84-.13*sm(r/.8),1);GR_.rotation_euler=(0,-.05*sm((r-.4)/.5),0);look(L_((.32,-2.60,1.18),(.32,-2.50,1.18),e),L_((.33,0,1.16),(.33,0,1.16),e),36,fs=8)
    elif s==6:use('E');table();look(OE+L_((.003,-.10,.315),(.003,-.06,.285),e),OE+V((.003,.004,0)),36,fs=7)
    elif s==7:
        show_('frame','plight','label');walls('sq',0,0);piclight(0);a=sm((r-.35)/.4);night('B',-.665,.42,1.10,(-.95,1.5,.50),wave=a*wv(t),bob=.010*abs(math.sin(t*4.1))*a,E=.66,moon=.9,rail=1);look(L_((-.27,-2.44,1.18),(-.27,-2.26,1.19),e),L_((-.28,0,1.16),(-.28,0,1.17),e),36,fs=5)
    elif s==8:
        show_('frame','plight');walls('sq',0,0);piclight(0);k=sm(r/2.2);night('B',-.60-.02*k,.46,1.10,(-.95,1.6,.50),wave=.55*wv(t)*(1-sm((r-.9)/.8))-.6*sm((r-.9)/.8),E=.62,moon=.9,rail=0);look(L_((-.20,-1.78,1.32),(-.18,-1.62,1.33),e),L_((-.21,0,1.31),(-.19,0,1.32),e),36,fs=5)
    elif s==9:
        use('C');shelf();show(RC,'chat1' if t<25.75 else 'chat2');j=math.sin(t*140)*.0005*(1 if 25.75<t<25.9 else 0);PC.location=OC+V((j,-.055,0));k=sm(r/1.9);look(OC+L_((-.05,-.50,.34),(-.004,-.116,.205),k),OC+L_((-.05,.05,.06),(0,-.036,.004),k),L_((38,0,0),(45,0,0),k)[0],fs=8)
    elif s==10:
        use('D');dust();show(RD,'lockA');j=math.sin(t*140)*.0013*(1 if .15<r<.6 else 0);PD.location=OD+V((j,0,.004));PD.rotation_euler=(0,0,-.05+j*2);look(OD+L_((.012,-.13,.285),(.004,-.085,.235),sm(r/1.1)),OD+L_((.010,.022,0),(.002,.018,0),sm(r/1.1)),46,fs=7)
    elif s==11:
        show_('cot','mobile','roll');q=min(1,.04+1.0*u);walls((P1_,rl(P1_,q)),0,0);WB.wet.default_value=.20;day(t,(0,0,1.35),(.42,1,-.42));look(L_((0,-2.72,1.28),(0,-2.60,1.28),e),L_((0,0,1.20),(0,0,1.20),e),36,fs=8)
    elif s==12:
        show_('cot','mobile','roll');walls(1,(P2_,rl(P2_,min(1,.03+u))),0);day(t,(-1.4,-.9,1.35),(-1,.42,-.44));look(L_((.95,-2.85,1.32),(.88,-2.75,1.32),e),L_((-1.12,-.30,1.14),(-1.15,-.30,1.14),e),30,fs=8)
    elif s==13:
        show_('chest','roll');walls(1,1,(P3_,rl(P3_,min(1,.05+u))));day(t,(1.4,-.9,1.35),(1,.42,-.44));look(L_((-.95,-2.85,1.32),(-.88,-2.78,1.32),e),L_((1.12,-.30,1.14),(1.15,-.30,1.14),e),30,fs=8)
    elif s==14:
        show_('cot','mobile','chest');walls(1,1,1);day(t,(0,0,1.35),(.42,1,-.42));look((0,-3.35,1.28),(0,0,1.22),34,f=.62,fs=16);lens(PL3,plen(PL3)*min(1,max(0,(r-.10)/1.02)))
    elif s==15:
        show_('cot','mobile');walls(1,1,1);night('B',.22,.46,1.05,(-.30,1.8,.50),wave=wv(t),bob=.010*abs(math.sin(t*4.1)),E=1.2,moon=1.5);look(L_((.12,-2.5,1.18),(.12,-2.38,1.18),e),(.12,0,1.10),36,fs=6)
    elif s==16:
        show_('cot','mobile');walls(1,1,1);night('L',.72,.46,1.05,(.35,1.75,.50),wave=wv(t+.4),bob=.010*abs(math.sin(t*4.1)),E=1.2,moon=1.5,flip=-1);look(L_((.98,-2.45,1.22),(.94,-2.38,1.22),e),(-1.38,-.88,1.10),32,fs=6)
    elif s==17:
        show_('chest');walls(1,1,1);night('R',-1.30,.46,1.05,(-.85,1.75,.50),wave=wv(t+.8),bob=.010*abs(math.sin(t*4.1)),E=1.2,moon=1.5);look(L_((-.98,-2.35,1.22),(-.94,-2.28,1.22),e),(1.38,-.62,1.10),32,fs=6)
    else:
        show_('frame','plight','old','rope','cot','mobile');walls('old',1,1);day(t,(0,0,1.40),(.42,1,-.42));piclight(1);k=sm((r+.1)/.75);k2=sm((r-1.42)/.62);look(L_(L_((.10,-2.00,1.32),(.22,-1.72,1.30),k),(.17,-2.15,1.10),k2),L_(L_((.12,0,1.34),(.225,0,1.30),k),(.17,0,1.02),k2),38,fs=8)
    return s
ROP0=[tuple(p.co[:3]) for p in rope.data.splines[0].points]
def fast(t):return 6.8<=t<7.4 or 7.9<=t<9.45 or 21.45<=t<23.25 or 36.6<=t<37.3 or 38<=t<38.7 or 11.1<=t<11.9 or 27.15<=t<27.7 or 28.45<=t<33.62
def poly_reset():
    FR.location=(SQ[0],0,SQ[1]);FR.rotation_euler=(0,0,0)
    for i,(x,y,z) in enumerate(ROP0):rope.data.splines[0].points[i].co=(x,0,z,1)
    for o,x in((P1,PSX[0]),(P2,PSX[1])):o.location=(x,PSY,0)
_pose=pose
def pose(t):poly_reset();return _pose(t)
if __name__=='__main__' and len(sys.argv)>1:
    import time;T0=time.time()
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();t=float(q);pose(t);shoot(f"p_{t:05.2f}.jpg",int(720*sc),int(1280*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in sorted(set(range(0,int(END*FPS),6))|{int(math.ceil(c*FPS-1e-6)) for c in CUT}):
            p=f"an/{i:04d}.jpg"
            if not os.path.exists(p):pose(i/FPS);shoot(p,360,640,5)
        print('ANIM DONE')
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,RW,RH,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDER DONE')
