exec(open('set11.py').read())
FPS=24;END=40.6;RW,RH=720,1280
# 0 the clock is wound | 1 Dad sneaks off | 2 the children's midnight | 3 small feet | 4 our feet | 5-10 2019-2024 | 11 six packets | 12 one in the morning | 13 chat | 14 two phones | 15 the feet jump | 16 sparklers | 17 toe to toe | 18 midnight again? | 19 morning, logo
CUT=[0,2.40,3.98,5.58,7.46,8.70,9.16,9.62,10.08,10.54,11.00,11.46,12.98,17.02,22.95,24.62,26.25,29.12,32.80,35.14]
def L_(a,b,u):return V(a).lerp(V(b),u)
def back(u,s=1.9):u=min(1,max(0,u))-1;return u*u*((s+1)*u+s)+1
def hop(t,ph):   # a child on a sofa: height 0..1, arms
    q=(t*2.15+ph)%1;return max(0,math.sin(pi*q))**.8
YRS=[('bottle',0,(('#ff5a7a',.28,.22),('#ffd45e',.74,.36))),('bricks',1,(('#5ac8ff',.70,.20),('#ff8ac0',.30,.38))),('duck',2,(('#8dff7a',.30,.20),('#ffd45e',.75,.30))),('cars',3,(('#ffb02e',.66,.20),('#7ad0ff',.25,.33))),('crayons',4,(('#c77bff',.32,.20),('#ff6a4a',.74,.34))),('bowl',5,(('#5affc8',.68,.20),('#ff5a7a',.28,.32)))]
FL_=[((.40,-.30,.03),(.46,.22,.04),(.42,-.20,.02),(.50,.36,.04)),((.52,-.10,.05),(.44,.40,.02),(.55,-.42,.04),(.48,.16,.05)),((.45,-.44,.02),(.55,.10,.05),(.40,-.12,.02),(.58,.46,.05)),((.56,-.24,.05),(.50,.34,.03),(.52,-.32,.04),(.44,.22,.02)),((.42,-.38,.02),(.58,.24,.05),(.58,-.16,.05),(.52,.44,.03)),FLOP]
FLOP4=((.62,-.66,.05),(.60,.42,.06),(.58,-.40,.04),(.70,.70,.06))
SIT=((0,-.06,1.0),(0,2.9,.63))   # my place on the sofa
def lit(i,t):   # sparkler i: when it catches fire
    y=SPK[i][1];n=len(SPK)
    if i==FIRST:return 26.32
    return 27.42+.95*(((SPK[i][0]-SPK[FIRST][0])**2+(y-SPK[FIRST][1])**2)**.5/1.45)+.03*math.sin(i*7)
FIRST=min(range(35),key=lambda i:abs(SPK[i][0]+.02)+abs(SPK[i][1]+1.45))
def burn(t):
    n=[0]*7
    for i,q in enumerate(SPK):
        a=t-lit(i,t)
        if a>0:
            j=min(range(7),key=lambda j:(SL[j].location.x-60-q[0])**2+(SL[j].location.y-q[1])**2);n[j]+=min(1,a/.12)*(1.5 if a<.35 else 1)
    for j,k in enumerate(n):SL[j].data.energy=.50*k*(1+.16*math.sin(t*47+j*2)+.12*math.sin(t*81+j*5));SL[j].location.z=.27
def tips(t,near=True):   # (x,y in 0..1 from the top left, distance, age) of every burning tip
    from bpy_extras.object_utils import world_to_camera_view as wc
    bpy.context.view_layer.update();R=[]
    for i,q in enumerate(SPK):
        a=t-lit(i,t)
        if a>0 and (near or not MID[i]):p=tipof(q,1-.010*a);c=wc(S,co,p+V((60,0,0)));R.append([round(c.x,4),round(1-c.y,4),round(c.z,3),round(a,3),i,round(1920*cam.lens/(36*c.z),1)])
    return R
def balr(dx):   # the two balloons on the right step aside
    for i in(3,4):BL_[i][0].location.x+=dx
def pose(t,cam_only=False):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s in(0,1,2,4,5,6,7,8,9,10,11,12,14,15):
        use('A');confetti(None);balloons(t,s<3);tree(BUN,s<3);tree(PHM,False);tree(PHP,False);tree(TG,s>4);legs=s>2
        for f in ME+PE:tree(f.e,legs)
        shadows()
    if s==0:
        items();packets(0);night((),.9);a=sm((r-.12)/1.92);h=8+4*a;w_=.10*math.exp(-max(0,r-2.04)*9)*math.sin(max(0,r-2.04)*40);clock(int(h+1e-6),(h%1)*60+w_*4,t*6);ang=2*pi*(h%1);X=.875-.02*math.sin(ang);balr(.42);shadows([(dad(CX+.265*math.sin(ang)-X+.02,CZ+.265*math.cos(ang)),X,0,1)]);room(key=3.0,fill=5,lamp_=1.2,top=0,clk=1.5,w=('#3a4690',.10));look(L_((.46,.05,1.50),(.47,.22,1.52),e),L_((.50,2.9,1.56),(.50,2.9,1.58),e),36,fs=8)
    elif s==1:
        items();packets(0);night((),.9);clock(12,0,t*6);q=max(0,r-.25);balr(.42);X=.84+.95*max(0,q/1.35)**1.5;b=.035*abs(math.sin(q*8.5));shadows([(dad(-.24+.08*sm(q/.3),1.90-.42*sm(q/.35)),X,b-.05,1)]+([(kid(H,0,.10,.018*math.sin(r*9+x),hr),x,-.80+.66*back((r-.62-dl)/.34,1.5),1) for H,x,hr,dl in((1.17,.02,'pig',0),(1.04,.76,'',.16)) if r>.62+dl]));room(key=3.0,fill=5,lamp_=1.2,clk=1.5,w=('#3a4690',.10));look(*[L_(a,b_,e) for a,b_ in(((.10,-.10,1.20),(.08,-.16,1.18)),((.10,2.9,1.22),(.08,2.9,1.20)))],31,fs=8)
    elif s==2:
        items();packets(0);night((),.9);clock(12,0,t*6);confetti(r-.02);q=t-.08;S_=[]
        for H,x,ph,hr in((1.17,.0,0,'pig'),(1.02,.70,.45,'')):j=hop(q,ph);S_.append((kid(H,j,.35+.65*j,.030*math.sin(q*6.5+ph*5),hr),x,.03+.17*j,1))
        shadows(S_);room(key=3.0,fill=6,lamp_=1.2,clk=1.5,w=('#3a4690',.10));look(L_((.24,.05,1.20),(.28,.30,1.22),e),L_((.24,2.9,1.34),(.30,2.9,1.34),e),34,fs=8)
    elif s==3:
        use('B');world('#2a3a78',.16);br=math.sin(t*2.2);tw=math.exp(-((r-1.05)/.10)**2)
        for f,q in zip(KF,((.30,.40,.03),(.44,-.26,.05),(.22,.20,.02),(.34+.12*tw,-.34,.04))):f.pose(q[0]+.012*br,q[1],q[2])
        fx_=.34+.12*tw+.012*br;HAT1.location=(0,math.sin(fx_)*.222,math.cos(fx_)*.222);HAT1.rotation_euler=(-fx_-.10,-.12,0)
        look(L_((20,-.90,.36),(20,-.79,.33),e),L_((20,.10,.095),(20,.10,.090),e),41,f=.86,fs=7);BA.data.energy=11;BB.data.energy=8
    elif s==4:
        items('bricks');packets(0);night((),.8);clock(1,0,t*6);k=[back((r-.16-.07*i)/.34,2.4) for i in(1,0,3,2)];q=[tuple(a+(b-a)*w for a,b in zip(A_1,B_1)) for A_1,B_1,w in zip(UP,FLOP4,k)];feet(q);wear('');room(key=.5,fill=16,lamp_=15,top=7,clk=3,w=('#3a4690',.08));look(L_(SIT[0],(0,-.06,1.0),e),SIT[1],30,f=1.35,fs=6)
    elif 5<=s<=10:
        i=s-5;it,n,B=YRS[i];items(it);packets(i+1,min(1,r/.17));feet(FL_[i],t);wear(str(n));clock(4,0,t*6);night([(u_,v_,c,.16+r*1.1+.22*j,1.0-.12*j) for j,(c,u_,v_) in enumerate(B)]);room(key=0,fill=11,lamp_=13,top=6,clk=2.6,w=('#3a4690',.09));look(L_(SIT[0],(0,-.07,1.0),e),SIT[1],30,f=1.35,fs=6)
    elif s==11:
        items('bowl');packets(6);feet(FL_[5],t,1);wear('5');clock(4,1,t*6);night([('#5affc8',.68,.2,9,1)] and [(.70,.24,'#ffd45e',.3+r*.8,1),(.3,.3,'#ff5a7a',r*.9,.9)]);room(key=0,fill=16,lamp_=11,top=4,clk=2.4,w=('#3a4690',.10));look(L_((.0,.52,.80),(.0,.66,.74),e),L_((0,1.42,.565),(0,1.42,.560),e),40,f=.86,fs=9)
    elif s==12:
        items('bowl');packets(6);wear('5');clock(5,0,t*6);night([(.7,.24,'#ff8f5a',.75+r*.5,.55)] if r<.8 else (),.75,.8);A=[list(q) for q in FLOP]
        k=sm((r-1.52)/.16)*(1-sm((r-1.86)/.22))+.8*sm((r-2.12)/.14)*(1-sm((r-2.38)/.2));A[1][1]+=.42*k;A[1][0]-=.22*k;A[2][1]-=.10*k;A[2][1]+=.16*math.exp(-((r-1.80)/.10)**2)   # my foot nudges his
        y=sm((r-3.02)/.12)*(1-sm((r-3.26)/.18))+.7*sm((r-3.50)/.12)*(1-sm((r-3.70)/.2));A[2][0]-=.42*y;A[3][0]-=.34*y   # his feet say yes
        feet([tuple(q) for q in A],t,1);room(key=0,fill=7,lamp_=3,top=4,clk=3.0,w=('#4a60c8',.24));look(L_((0,-.02,1.0),(0,.10,.97),e),L_((0,2.9,.60),(0,2.9,.56),e),L_((30,0,0),(31,0,0),e)[0],f=1.3,fs=6)
    elif s==13:
        use('C');world('#aac0ff',.25);on2=t>=21.05;show(RC,'x_chat2' if on2 else 'x_chat1');j=math.sin(t*140)*.0005*(21.05<t<21.2);PHC.location=(j,-.02,.004);k=sm(r/2.3);look((40,)+tuple(L_((0,-.42,.40),(0,-.205,.232),k))[1:],(40,)+tuple(L_((0,.010,0),(0,-.006,0),k))[1:],L_((40,0,0),(46,0,0),k)[0],fs=9)
    elif s in(14,15):
        items('cards');packets(7);wear('');clock(3,45,t*6);tree(PHM,True);tree(PHP,True);b=1 if (.10<r<.52 or .72<r<1.12) else 0
        if s==15:b=0
        j=math.sin(t*150)*.0022*b;PHM.location=(-.056+j,1.085,TZ+.001);PHP.location=(.056-j,1.085,TZ+.001);PHM.rotation_euler=(0,0,.05+j*3);PHP.rotation_euler=(0,0,-.05-j*3);night([(.70,.20,'#ffd45e',r*.8-.2,.8)] if s==15 else ())
        if s==14:feet([(q[0]+.02*math.sin(t*90+i)*b,q[1]+.02*math.sin(t*110+i)*b,q[2]) for i,q in enumerate(FLOP)],t,1);room(key=0,fill=8,lamp_=8,top=5,clk=2.2,w=('#3f55b8',.13));show(RA,'x_lockA');show(RB,'x_lockB');look(L_((.0,.68,.86),(0,.74,.80),e),L_((0,1.135,.44),(0,1.125,.44),e),L_((40,0,0),(42,0,0),e)[0],f=.52,fs=11)
        else:
            k=[back((r-.05-.05*i)/.20,3.2) for i in(0,1,3,2)];w_=[.16*math.sin((r-.4)*17+i*1.7)*sm((r-.40)/.2)*(1-.55*sm((r-1.1)/.5)) for i in range(4)];Q=[(a[0]+(b_[0]-.10-a[0])*z+.5*q_*(i%2),a[1]+(b_[1]-a[1])*z+q_,a[2]+(b_[2]-a[2])*z-.1*abs(q_)) for i,(a,b_,z,q_) in enumerate(zip(FLOP,UP,k,w_))];feet(Q);room(key=.3,fill=13,lamp_=14,top=7,clk=3,w=('#3a4690',.10));look(L_(SIT[0],(0,.02,1.0),e),SIT[1],30,f=1.35,fs=6)
    elif s==16:
        use('D');step('night');mids(True);tree(KID,False);kiss(0);burn(t);k=sm(r/2.8);DF.data.energy=10*max(0,math.exp(-((r-2.35)/.18)**2));look(L_((60.0,-2.95,.62),(60,-3.12,.80),k),L_((60,-.6,.20),(60,-.6,.21),k),46,f=2.0,fs=7)
    elif s==17:
        use('D');step('night');mids(False);tree(KID,False);k=sm((r-.95)/.55);kiss(k,.010*math.sin(t*2.4)*k);burn(t);DF.data.energy=9*(max(0,math.exp(-((r-1.6)/.2)**2))+max(0,math.exp(-((r-2.9)/.2)**2)));DF.data.color=lin('#ff6a8a' if r<2.3 else '#5affc8')[:3];look(L_((59.92,-2.28,.31),(60.03,-2.02,.32),e),L_((60,0,.245),(60,0,.265),e),48,f=1.80,fs=4)
    elif s==18:
        use('D');step('night');mids(False);tree(KID,True);k=sm((r-.05)/.75);stp_=lambda ph:.030*abs(math.sin((min(1,max(0,(r+.05)/.8))*3+ph)*pi))
        for i,g_ in enumerate(KG):g_.location=(g_.location.x,(.86,.82)[i]-.16+(1-sm((r-.02-.16*i)/.62))*.62,stp_(.0 if i else .3)*(r<.72+.16*i));g_.rotation_euler=(0,0,.05*math.sin(t*2+i*2))
        BEAR.location=(.225,.66+(1-sm((r-.18)/.62))*.62,.205);BEAR.rotation_euler=(.14*math.sin(t*6)*math.exp(-r*1.0),.10*math.sin(t*5+1)*math.exp(-r*.8),0);dn=sm((r-1.05)/.16);kiss(1-dn,0);burn(t);DH.data.energy=75;DK.data.energy=34;look(L_((60.0,-1.62,.36),(60.0,-1.42,.36),e),L_((60,.5,.25),(60,.5,.235),e),60,f=L_((1.42,0,0),(2.10,0,0),sm(r/.5))[0],fs=3.5)
    else:
        use('D');step('morning');tree(KID,False);tree(KID,False)
        for q in SL:q.data.energy=0
        DF.data.energy=0;look(L_((59.90,-2.02,.40),(59.98,-1.72,.42),sm(r/3)),L_((60,.2,.24),(60,.2,.22),sm(r/3)),40,f=2.0,fs=9)
    return s
def fast(t):return t<5.6 or 7.5<=t<8.4 or 8.70<=t<11.46 or 14.4<t<17.0 or 17.0<=t<19.4 or 22.95<=t<26.25 or 27.3<t<29.12 or 29.9<t<31 or 32.8<=t<34.4
if __name__=='__main__' and len(sys.argv)>1:
    import time,json;T0=time.time()
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();t=float(q);pose(t);shoot(f"p_{t:05.2f}.jpg",int(720*sc),int(1280*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in sorted(set(range(0,int(END*FPS),6))|{int(math.ceil(c*FPS-1e-6)) for c in CUT}):
            p=f"an/{i:04d}.jpg"
            if not os.path.exists(p):pose(i/FPS);shoot(p,360,640,5)
        print('ANIM DONE')
    elif sys.argv[1]=='proj':
        P={};S.render.resolution_x,S.render.resolution_y=1080,1920
        for i in range(int(26.25*FPS),int(35.14*FPS)+1):
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            if 16<=s<=18:pose(t);P[i]=tips(t,s==16)
        json.dump(P,open('tips.json','w'));print('PROJ DONE')
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,RW,RH,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDER DONE')
