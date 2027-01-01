import os;exec(open(os.environ.get("SET","set.py")).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.85;S.cycles.transparent_max_bounces=18;S.cycles.max_bounces=5
FPS=24;LEN=50.90
# 0 hook close | 1 hook wide | 2 he looks at us | 2 Rocket | 3 Daddy's sun | 4 Mummy's rain | 5 the raincoat | 6 chart | 7 she waits | 8 the door shuts | 9 SHUT | 10 the door, close | 11 desert | 12 he waits | 13 she waits | 14 chat | 15 ping | 16 rain | 17 one eye, the other | 18 comes out | 19 sprint | 20 Friday: snow | 21 Daddy | 22 end
CUT=[0,.96,1.80,2.98,4.40,5.98,8.30,11.05,13.60,16.02,18.36,21.06,23.70,25.28,27.10,30.14,35.70,36.63,37.56,39.38,40.96,42.52,44.50,46.28]
T_R0,T_R1,T_PING=34.75,35.22,35.96;SUB=[31.75]
TYP=[(30.14,0),(31.85,4),(32.12,8),(32.39,12),(32.66,16),(32.96,20),(33.28,24),(33.56,28),(33.84,32),(34.10,36),(34.36,39)]
PC=V((-.075,-.030,.0715))   # where he sits when he is shut
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def pop_(t,t0,d=.32):return 0 if t<t0 else max(.03,back((t-t0)/d))
WARM='#ffeed2'
def base(kid=0,mum=0,glass=1,shut=0,name=1,d=0,rib=1,fin=1):
    use('A');off();fill(F4,(0,0,1),(0,0,0),0,1,'#ffffff');[tree(q,kid) for q in(KID,KST,KB)];[tree(q,mum) for q in(MUM,MST,MB)];FGL.hide_render=not glass;[setattr(o,'hide_render',not glass) for o in EDG+TOPE];tree(SG_S,shut);SG_S.scale=(1,1,1);tree(SG_R,name);tree(FIN,fin);snow(0,0,False);dry(d)
    for i,o in enumerate(RIB):o.hide_render=(i==0)!=bool(rib) if fin else True
    tree(ROC.e,True);CL.location=(-.095,0,.455);CL.rotation_euler=(0,0,0);TGMg.rotation_euler=TGDg.rotation_euler=(0,0,0);TGD_.location=(.125,0,.475);TGD_.rotation_euler=(0,0,0);KHD.rotation_euler=MHD.rotation_euler=(0,0,0);KID.location=(0,-.455,-.345)
def lit(k,t=0):
    if k=='eve':world('#a9b6f0',.40);fill(FL,(-.95,-1.75,1.35),(0,0,.15),42,.9,WARM);fill(F2,(.95,-.5,1.05),(0,.05,.25),12,.45,'#dfe9ff');fill(F4,(.02,-.36,.62),(0,.0,.10),3.0,.25,'#fff6e6')
    elif k=='wait':world('#9a98dc',.30);fill(FL,(-1.1,-1.5,1.35),(0,-.2,.0),13,.8,'#e6d8e6');fill(F2,(1.0,-1.2,.9),(0,-.3,-.1),6,.5,'#9fb4ff');fill(F4,(.05,-.34,.55),(0,0,.10),1.2,.25,'#ffe9c8')
    elif k=='joy':world('#b9c4f6',.46);fill(FL,(-.95,-1.9,1.45),(0,-.1,.1),54,.9,WARM);fill(F2,(1.0,-.6,1.1),(0,.05,.25),16,.45,'#e6eeff');fill(F4,(.02,-.36,.62),(0,.0,.10),4.0,.25,'#fff6e6')
def mac(at,e=1.5,rim=.9,c='#fff4e0',dim=1):   # light for the very small world
    a=V(at);world('#9fb0f0',.42*dim);fill(FL,a+V((-.24,-.34,.30)),a,e*1.25*dim,.16,c);fill(F2,a+V((.26,.10,.26)),a,rim*dim,.10,'#dfeaff');fill(F4,a+V((.10,-.40,.05)),a,.35*dim,.25,'#fff0dc')
def sway(t,k=1):KHD.rotation_euler=(.03*k*math.sin(t*1.7),.05*k*math.sin(t*1.25),.06*k*math.sin(t*.9));[setattr(w_,'rotation_euler',(.16*k*math.sin(t*3.1+i*pi),0,pi+(-1,1)[i]*.14)) for i,w_ in enumerate(KBs)]
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u);P=[]
    CLs=.05*math.sin(t*1.3);dk=(s in(2,8,9,10,11,13,14))
    if s==0:
        base(glass=0,d=.35);lit('eve');mac((-.080,RY,.095),1.3,.9);fill(F2,(-.45,-.50,.62),(-.095,0,.44),5,.3,'#eef2ff');sun(1);q=sm((t-.42)/.28);ROC.crawl((-.078,RY,RZ),0,t,(1,1),-.55-.35*q,.34,look=(.05,-.1-.8*q,.95-.85*q),k=1.55);CL.location=(-.090,.0,.283);CL.rotation_euler=(0,.05*math.sin(t*3),0);TGMg.rotation_euler=(0,.14*math.sin(t*4),0)
        look(L_((-.072,-.440,.140),(-.072,-.415,.135),u),L_((-.084,-.03,.142),(-.084,-.03,.140),u),38,.37,fs=18)
    elif s==1:
        base(1,d=.35);lit('eve');sun(1);sway(t);CL.rotation_euler=(0,.03*math.sin(t*2.2),0);TGMg.rotation_euler=(0,.10*math.sin(t*3),0);TGDg.rotation_euler=(0,.08*math.sin(t*2.7+1),0);ROC.crawl((-.055+.004*t,RY,RZ),0,t)
        look(L_((.03,-1.80,.55),(.0,-1.50,.50),e),L_((0,0,.270),(0,0,.300),e),42,fs=8)
    elif s==2:
        base(glass=0,d=.85);at=(-.070,RY,RZ+.012);mac(at);sun(.9);q=sm((r-.42)/.30);ROC.crawl((-.075,RY,RZ),0,t*.5,(1,1),-.75*q,.3+.12*(1-q),look=(.25*(1-q),-1.1*q,.9*(1-q)+.15*q),k=1.15)
        look(L_((-.060,-.285,.135),(-.060,-.262,.125),u),L_((-.071,RY,.0985),(-.067,RY,.0955),e),52,fs=13)
    elif s==3:
        base(glass=0,name=1);at=(-.095,RY,RZ+.012);mac(at);sun(1);x=-.116+.010*r;ROC.crawl((x,RY,RZ),0,t,(1,1),-.35-.15*math.sin(t*2),.3,look=(.15*math.sin(t*3),-.25,.1),k=1.15)
        look(L_((-.060,-.315,.155),(-.090,-.290,.135),e),L_((-.119,RY+.01,.106),(-.113,RY+.01,.103),u),48,fs=11)
    elif s==4:
        base();lit('eve');k=OUTC((t-4.86)/.12);sun(k);pl=.016*math.exp(-((t-4.80)/.07)**2);TGDg.location.z=-.030-pl;TGD_.rotation_euler=(0,.05*boing(t-4.86,2.6,11)*(t>4.86),0);TGDg.rotation_euler=(0,.22*boing(t-4.86,2.0,9)*(t>4.86),0);ROC.crawl((0,RY,RZ),0,t)
        if k<1:fill(FL,(-.95,-1.75,1.35),(0,0,.15),42*(.45+.55*k),.9,WARM)
        look(L_((.105,-.80,.44),(.115,-.70,.45),e),L_((.118,0,.440),(.120,0,.440),u),50,fs=6)
    elif s==5:
        base(d=.25*(1-sm(r/1.4)));lit('eve');sun(1);ROC.crawl((-.075+.004*r,RY,RZ),0,t,(1,1),-.2,.5,look=(0,-.1,.8));CL.rotation_euler=(0,.05*math.sin(t*2.6),0);TGMg.rotation_euler=(0,.14*math.sin(t*3.4),0);rain(t,P,6.22,99)
        q=sm((r-.35)/1.5);look(L_((-.07,-.78,.47),(-.055,-.96,.36),q),L_((-.095,0,.425),(-.075,0,.285),q),44,fs=7)
    elif s==6:
        base(1);lit('eve');sun(1);sway(t,1.6);ROC.crawl((-.07,RY,RZ),0,t);rain(t,P,6.22,99);CL.rotation_euler=(0,.04*math.sin(t*2.6),0)
        z=.012*abs(math.sin((t-9.0)*5.2))*(t>9.0);KID.location.z=-.345+z
        look(L_((.36,-1.62,.40),(.20,-1.70,.42),e),L_((-.005,-.22,.10),(-.01,-.22,.13),e),40,fs=7)
        for i in range(10):   # what gets over the edge
            a=(t*1.9+i*.317)%1;x=-.13+.026*i;P.append((x,-.16-.24*a,.262+.55*a-1.5*a*a*.9,.0036,1.1)) if .0<a<.62 else None
    elif s in(7,21):
        use('C');off();PSUN.hide_render=True;world('#cfd8ff',.50);fill(FL,(19.3,-1.3,.9),(20,0,0),22,.5,WARM);fill(F2,(20.8,-.9,.2),(20,0,0),5,.4,'#dfe9ff');tree(CHT,s==7);tree(FRI,s==21)
        if s==7:
            for k,(q,a,b) in enumerate(STK):
                t0=(11.10+k*.085) if k<7 else (11.72+(k-7)*.085) if k<9 else 12.10+(k-9)*.105;p=pop_(t,t0,.22);ok=k<9;a.hide_render=not(ok and p>0);b.hide_render=not(not ok and p>0);q.scale=(max(p,.01),)*3
            look(L_((20.05,-.92,.0),(20.0,-.84,-.02),e),L_((20,0,.00),(20,0,-.025),u),42,fs=8)
        else:
            k=back(r/.35);FRI.rotation_euler=(0,-.05+.30*(1-k)+.03*math.sin(t*2)*0,0);FRI.location.z=.12+.25*(1-OUTC(r/.28));look(L_((20.02,-.58,.02),(20.0,-.52,.01),e),(20,0,.0),44,fs=8)
    elif s==8:
        base(1,d=.55+.25*u);lit('wait');sun(.8);KHD.rotation_euler=(.02+.16*sm((t-15.0)/.6),.09*sm((t-14.5)/.5),0);ROC.crawl((-.07,RY,RZ),0,t*.3,(.8,.8),-.3,.2)
        look(L_((-.60,-1.42,.36),(-.70,-1.62,.38),u),L_((-.01,-.16,.16),(-.01,-.20,.12),u),42,fs=7)
    elif s==9:
        base(glass=0,d=1);mac(PC+V((0,0,.015)),1.3);sun(.8);o=1-sm((t-16.22)/.72);k=sm((t-16.98)/.80);x0=1-sm((t-16.10)/.25);ROC.peek(PC,o,(min(1,o*1.3),min(1,max(0,o*1.3-.15*(1-o)))),k,0,look=(0,-.6*x0,.1),t=t);ROC.e.location.z+=.0012*boing(t-17.80,16,60)*(t>17.80)
        look(L_((-.055,-.245,.128),(-.062,-.205,.116),e),L_((-.068,-.045,.1005),(-.068,-.045,.0975),u),55,fs=13)
    elif s==10:
        base(glass=0,d=1,shut=1);mac(PC+V((0,0,.015)),1.3);sun(.7);ROC.peek(PC,0,(0,0),1,.25*math.sin(t*2.0));p=pop_(t,18.72,.34);tree(SG_S,p>0);SG_S.scale=(1,1,max(.02,p));SG_S.rotation_euler=(-.08,.10*boing(t-18.9,4,20)*(t>18.9),-.12)
        look(L_((-.008,-.305,.165),(-.036,-.268,.148),e),L_((-.0455,-.040,.108),(-.0455,-.040,.104),u),48,fs=11)
    elif s==11:
        base(glass=0,d=1,shut=0);a=PC+V((0,0,.014));day_=2*pi*u*2;mac(a,1.1,.7,dim=.62+.38*math.cos(day_));sun(.4);ROC.peek(PC,0,(0,0),1,.18*math.sin(t*2.4))
        FL.location=a+V((-.26*math.cos(day_*.5),-.30,.24));FL.rotation_euler=(a-V(FL.location)).to_track_quat('-Z','Y').to_euler();look(L_((-.064,-.150,.106),(-.066,-.112,.098),e),L_((-.0695,-.045,.0915),(-.0695,-.045,.0905),u),55,fs=45)
    elif s==12:
        use('D');off();PSUN.hide_render=True;v=u*3.0+.30;n,a=sky(v%1);world('#ffd9b0' if n>.5 else '#4a50a0',.14+.46*n);day(4.2*n,'#fff0cc',(60,0,0),180+150*((v%1)-.5)+90,18+50*max(0,math.sin(a)),0,1,False);fill(F2,(59.5,-.6,.5),(60,0,.02),1.2+.8*(1-n),.3,'#aab8ff' if n<.5 else '#fff2dc')
        DSH.place((-.012,-.120,.0185-.0060*u),(.30,-.90,.20),(-.45,.12,.85),3.0);look(L_((60.02,-.43,.095),(60.01,-.385,.085),e),L_((60.0,0,.068),(60,0,.064),u),34,fs=13)
    elif s==13:
        base(glass=0,d=1,shut=0);a=PC+V((0,0,.014));world('#8a9ae6',.34);fill(FL,a+V((-.22,-.34,.28)),a,1.2,.16,'#ffeccc');fill(F2,(-.35,-.45,.55),(-.095,0,.43),3.2,.3,'#dfe8ff');sun(.5);ROC.peek(PC,0,(0,0),1,.2*math.sin(t*2));TGMg.rotation_euler=(0,.10*math.sin(t*2.2),0);CL.rotation_euler=(0,.03*math.sin(t*1.6),0)
        q=sm((r-.55)/.85);look(L_((-.045,-.270,.125),(-.066,-.50,.335),q),L_((-.068,-.045,.098),(-.086,-.05,.405),q),46,fs=16)
    elif s==14:
        base(1,d=1,shut=1);lit('wait');sun(.75);KHD.rotation_euler=(.13,.10*sm((r-.5)/.8),.03*math.sin(t*.8));[setattr(w_,'rotation_euler',(.20*math.sin(t*2.2+i*pi),0,pi+(-1,1)[i]*.14)) for i,w_ in enumerate(KBs)];ROC.peek(PC,0,(0,0),1)
        look(L_((.10,-2.75,.34),(.06,-2.50,.30),u),L_((.0,-.2,-.03),(.0,-.2,-.02),u),42,fs=8)
    elif s in(15,16):
        use('P');off();[setattr(o,'hide_render',True) for o in DEC];PSUN.hide_render=True;world('#e6ecff',.55);fill(FL,(39.5,-.35,.8),(40,0,0),7,.35,WARM);fill(F2,(40.5,.3,.6),(40,0,0),2,.3,'#ffffff');PH.location=(0,0,.001);PH.rotation_euler=(0,0,0);b=False
        if s==15:
            k=[q for a,q in TYP if t>=a-1e-6][-1];show(SC,'st' if t<31.75 else 'c2' if t>=T_R1 else 'c1' if t>=T_R0 else 'k%d'%k);b=0<=t-T_R1<.12;z=OUTC(r/1.6);co.location=(40+.006*(1-z),.036 if t>=31.75 else .030,(.330-.085*z if t<31.75 else .258)-.010*sm((r-3)/2.4));co.rotation_euler=(.05*(1-z),0,.05*(1-z))
        else:show(SC,'l1' if t>=T_PING else 'l0');b=0<=t-T_PING<.4;co.location=(40,.014,.300-.018*OUTC((t-T_PING)/.2));co.rotation_euler=(0,0,0)
        cam.lens=50;cam.dof.focus_distance=co.location.z;cam.dof.aperture_fstop=9;PH.location.x=math.sin(t*138)*.0012*b;PH.rotation_euler=(0,0,math.sin(t*120)*.008*b)
    elif s==17:
        base(0,0,d=1-.5*u,shut=1);lit('joy');sun(1);ROC.peek(PC,0,(0,0),1);rain(t,P,36.50,99);CL.rotation_euler=(0,.09*boing(r,3,16),0);TGMg.rotation_euler=(0,.3*boing(r,2,10),0)
        look(L_((-.10,-1.05,.50),(-.08,-.94,.44),e),L_((-.05,0,.36),(-.05,0,.33),e),38,fs=7)
    elif s in(18,19):
        base(glass=0,d=max(0,.55-.30*(t-37.56)));a=PC+V((0,0,.016));mac(a,1.7,1.3);sun(1);rain(t,P,36.50,99,260,sz=.42);rs=np.random.default_rng(3)
        if s==18:
            k=1-sm((t-37.48)/.34);e1=back((t-37.76)/.36)*(t>37.76);e2=back((t-38.62)/.34)*(t>38.62);o=.30*sm((t-37.60)/.35)+.20*sm((t-38.50)/.5);bl=.10*math.sin(t*6);ROC.peek(PC,o,(e1,e2),k,0,look=(.25*math.sin(t*4)*(t>38.20),-.35,.25+bl),t=t)
            look(L_((-.055,-.205,.118),(-.060,-.180,.113),e),L_((-.0680,-.045,.0995),(-.0680,-.045,.1005),u),55,fs=13)
        else:
            v=OUTC(u);ROC.peek(PC,.5+.62*v,(1,1),0,0,look=(.5*math.sin(t*3.2),-.25,.35),t=t);FL.location=a+V((-.24+.30*u,-.34,.30));FL.rotation_euler=(a-V(FL.location)).to_track_quat('-Z','Y').to_euler();look(L_((-.030,-.230,.130),(-.045,-.205,.125),e),L_((-.066,-.045,.1030),(-.066,-.045,.1040),u),52,fs=13)
        for i in range(7):   # drops on his shell
            q=(t*2.3+i*.39)%1;c_=int(t*2.3+i*.39);rr=np.random.default_rng(c_*7+i);splash(P,(PC.x-.010+rr.uniform(-.012,.012),PC.y+rr.uniform(-.008,.004),PC.z+.030),q/2.3,6,.30,.0008,c_*9+i,.18)
    elif s==20:
        x=.046+.042*(r/.86) if r<.86 else .088+.034*(r-.86)/.7;br=t>=40.96+.86;base(glass=0,rib=not br,name=0);mac((x+.03,RY,RZ+.015),1.7,1.5);fill(F4,(.30,-.22,.16),(.1,RY,.09),.9,.14,'#fff4e0');sun(1);rain(t,P,36.50,99,sz=.5)
        ROC.crawl((x,RY,RZ),0,t*3.2,(1,1),-.22*sm((r-.95)/.3),.30,look=(.75,-.15,.05),k=1.15,view=(.85,-.5,0))
        if br:
            a=r-.86
            for i,sg in((1,-1),(2,1)):w_=OUTC(a/.5);setpts(RIB[i],[(0,sg*.022,.012),(.010*w_,sg*(.018),.014-.004*w_),(.020*w_+.002*math.sin(a*18),sg*(.010+.010*w_),.014-.010*w_)])
        look(L_((.268,-.172,.122),(.246,-.160,.116),e),L_((.108,RY+.002,.1045),(.114,RY,.1025),e),44,fs=14)
    elif s==22:
        base(1);lit('joy');sun(1);snow(t,44.32);KID.location.z=-60;ROC.crawl((.05,RY,RZ),0,t);TGDg.rotation_euler=(0,.25*boing(t-44.75,1.6,8)*(t>44.75),0);look(L_((.150,-.74,.46),(.150,-.66,.46),e),L_((.138,0,.425),(.140,0,.430),u),46,.70,fs=6)
    else:
        base(1,1);lit('joy');sun(1);snow(t,40);sway(t,1.3);MHD.rotation_euler=(.02*math.sin(t*1.4),.12+.03*math.sin(t*1.1),-.12);rain(t,P,36.50,99);ROC.crawl((-.06+.004*r,RY,RZ),0,t);CL.rotation_euler=(0,.04*math.sin(t*2.6),0);KHD.rotation_euler[1]-=.10
        look(L_((.10,-2.20,.56),(.12,-2.40,.54),e),L_((.08,-.1,.10),(.10,-.1,-.11),e),42,fs=8)
    if s not in(7,12,15,16,21):DA.set(P)
    return s
def fast(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);return s in(0,1,5,6,13,17,18,19,20,23) and not(s==23 and t>49.10) or s==4 and 4.7<t<5.3 or s==7 or s==9 and 16.05<t<18.0 or s==10 and t<19.3 or s==12 or s==2 and 2.15<t<2.6 or s==15 and(T_R1-.05<t<T_R1+.2) or s==16 and T_PING-.05<t<T_PING+.45 or s==21 and t<43.00 or s==22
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
        print('ANIMOK')
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+SUB+[a for a,_ in TYP]+[T_R0,T_R1,T_PING]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
