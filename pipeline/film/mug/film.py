import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set19.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=14;S.cycles.max_bounces=5
FPS=24;LEN=46.4
# 0 mug on the car | 1 X-ray from above | 2 I put it down | 3 wardrobe | 4 fridge | 5 car again | 6 the cups shrink | 7 egg cup on the car | 8 he washes it | 9 he tries again | 10 thimble | 11 Memopai | 12 ping | 13 I drink it | 14 the row | 15 coffee | 16 YES | 17 the car
CUT=[0,4.30,6.25,9.95,10.97,11.95,13.18,17.80,19.28,21.05,22.95,24.45,28.50,29.60,32.85,36.62,38.95,41.20]
T_LAND=8.06;T_SW=[14.05,15.12,16.85];T_K=[24.70+.235*i for i in range(9)];T_C1,T_C2=26.72,27.42;T_PING=28.62
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def drop(a,h=.5,d=.2):return h*max(0,1-a/d)**2*(a<d)+.006*abs(damp(a-d,12,30))*(a>=d) if a>=0 else 9
def carlight(k='sum'):
    off()
    if k=='aut':day(4.6,'#ffc98a',(0,0,1),-130,26,win=False);world('#ffd9b8',.72)
    else:day(5.2,'#fff0d0',(0,0,1),-125,42,win=False);world('#bfe0ff',.80)
def rattle(t,g=1):return V((.0016*math.sin(t*31)*g,.0012*math.sin(t*27+1)*g,abs(.0035*math.sin(t*23))*g))
def carset(t,who,kind='sum',sign=False):
    use('A');road(t,kind);carlight(kind);fly_(t,kind=='aut');tree(SGN,sign);tins(t,sign)
    for c_,k in((MUA,'mug'),(EGA,'egg'),(BLA,'blue')):c_.show(k in who)
    CAR.location=(.012*math.sin(t*2.1),0,.006*math.sin(t*13))
def table(mood,t,dr):
    use('B');off();dress(dr);tree(MIT,False);tree(PHB,False);FLM.hide_render=dr!='dec';FLM.scale=(1+.06*math.sin(t*17),1,1+.10*math.sin(t*13))
    if mood=='morn':day(4.6,'#ffe2ae',(19.98,.35,.28),-118,23,t,.62);world('#dfeeff',.52);fill(FL,(19.3,-1.3,.9),(20,0,.1),8,.6,'#fff2e0')
    if mood=='noon':day(5.0,'#fff2d2',(19.98,.35,.28),-112,30,t,.62);world('#e4f1ff',.56);fill(FL,(19.3,-1.3,.9),(20,0,.1),8,.6,'#ffffff')
    if mood=='aut':day(4.4,'#ffc88a',(19.98,.35,.28),-122,20,t,.62);world('#ffe6cc',.48);fill(FL,(19.3,-1.3,.9),(20,0,.1),8,.6,'#ffe8cc')
    if mood=='xmas':day(3.4,'#ffd09a',(19.98,.35,.28),-120,20,t,.62);world('#cfdcff',.48);fill(FL,(19.3,-1.3,.9),(20,0,.1),9,.6,'#ffe6cc');point(P1,(20.18,.30,.16),.35,'#ffa04a',.03) if 0 else point(P1,(20.18,.27,.17),.35,'#ffa04a')
    for o in BARS:o.hide_render=True
    SPL.hide_render=SPT.hide_render=True
def topl(c='#fff1da',amb=.62,e=4.2,az=-130,el=44,t=0,sz=.9,at=(120,0,0)):use('E');off();day(e,c,at,az,el,t,sz);world('#e6f0ff',amb);fill(FL,(at[0]-.5,at[1]+.35,.8),(at[0],at[1],0),3.2,.35,'#ffffff')
def top(x,y,h,ty=0,lens=50,foc=None,fs=7,rz=0):co.location=(120+x,y,h);d=V((120+x,y+ty,0))-co.location;co.rotation_euler=(math.atan2(ty,h),0,rz);cam.lens=lens;cam.dof.focus_distance=foc or h-.03;cam.dof.aperture_fstop=fs
def phoneP(k,z,at=(0,.012),bz=0,h0=.300,h1=.226):
    use('P');off();show(SCR,k);PH.location=(bz,0,0);c_=V((100+at[0],at[1],0));h=h0+(h1-h0)*z;co.location=c_+V((0,0,h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    world('#e6ecff',.50);fill(FL,(100.45,.5,.8),(100,0,0),5.0,.35,'#ffe6c4');fill(F2,(99.4,-.3,.7),(100,0,0),2.2,.3,'#9fd8ff')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];F_ull=.082
    if s==0:
        carset(t,('mug',));z0=roofz(0,-.36);b=rattle(t);MUA.at(V((0,-.36,z0))+b,(.02*math.sin(t*9),.025*math.sin(t*7),.5));MUA.set(.083,.11*math.sin(t*8.5)+.05*math.sin(t*13),.12*math.sin(t*7.3+1),t,wob=1)
        u=sm((t-1.70)/2.15);z=sm(t/2.0);p0=L_((.52,-3.55,1.86),(.10,-1.62,1.56),z);p1=V((.0,-.52,2.05));p=p0.lerp(p1,u)+V((0,0,.16*math.sin(pi*u)));look(p,L_((.0,-.36,z0+.045-.22*(1-z)),(.0,-.345,z0+.06),u),50,None,7)
        if u>.9:pass
    elif s==1:
        topl(t=t);BLE.show(False);MUE.show(True);tree(SPN,True);tree(TPT,False);STR_.hide_render=True;c=sm((t-4.75)/.75);MUE.at((0,0,0),(0,0,.35));MUE.set(.082,.004*math.sin(t*3),.004*math.cos(t*2.6),t,clear=c,rip=.05*(1-.75*sm((t-5.1)/.6)),wob=.25);z=OUTC(r/1.9);top(0,-.004,.44-.165*z,0,50,.33-.062*z,8)
    elif s==2:
        table('morn',t,'jan');cups('mug');a=t-T_LAND;dn=sm((t-7.15)/.9);up=sm((t-6.35)/.5);h=.115*(1-dn) if a<0 else 0;tilt=.38*(1-sm((t-7.05)/.6))
        c_=CUPB['mug'];p=V((-.045-.05*(1-dn),-.05-.08*(1-dn),h));c_.at(p,(tilt,0,pi+.25));c_.set(.078,0,-tilt*.9+.06*damp(a,4,16)*(a>0),t,wob=.6*(a<.8))
        tree(MIT,True);rel=sm((t-8.18)/.45);MIT.location=p+V((-.074,-.012,.052))+V((-.42,-.34,.02))*rel;MIT.rotation_euler=(-1.05,.42,-.25-.2*rel);tree(MIT,rel<.98)
        w=min(1,max(0,(t-8.35)/1.35));k=sm((t-9.0)/.5);L=[(sam(k,sm((t-6.3)/.6)*(1-k)*.9,t),-.10,.02,1,.78)]
        if w>0 and w<1:L.append((me_(math.sin(t*6)),.06-.50*w,-.98,-1,.88))
        shadows(L,-SD(-118,23));z=sm(r/3.6);look(L_((20.02,-.86,.27),(20.02,-.98,.30),z),L_((20.0,.05,.165),(20.0,.10,.205),z),40,.85,5)
    elif s==3:
        use('C');off();world('#dcd6ff',.45);fill(FL,(39.6,-1.0,.55),(40,0,.1),11,.35,'#ffe8c8');fill(F2,(40.6,-.7,-.1),(40,0,.1),3,.3,'#c8b0ff');a=t-10.0;CUC.at((0,-.02,ZM+drop(a,.10,.16)),(0,0,.35));CUC.set(.076,0,.05*damp(a-.1,4,16),t,wob=.5);z=OUTC(r/1.0);look(L_((39.95,-.80,.27),(39.97,-.66,.24),z),(40,.0,ZM+.050),45,None,3.5)
    elif s==4:
        use('D');off();world('#e2f2ff',.40);fill(FL,(60,-.10,.72),(60,.05,0),9,.35,'#f2fbff');fill(F2,(59.5,-1.0,.5),(60,0,.1),7,.4,'#ffe2c0');a=t-11.02;CUD.at((0,-.045,drop(a,.10,.16)),(0,0,.35));CUD.set(.076,0,.05*damp(a-.1,4,16),t,wob=.5);z=OUTC(r/1.0);look(L_((60.05,-.90,.24),(60.03,-.72,.20),z),L_((60,0,.085),(60,0,.075),z),45,None,4)
    elif s==5:
        carset(t,('mug',));z0=roofz(0,-.36);MUA.at(V((0,-.36,z0))+rattle(t,1.4),(.05*math.sin(t*9),.05*math.sin(t*7),.9));MUA.set(.078,.22*math.sin(t*8.5),.22*math.sin(t*7.3+1),t,wob=1);z=sm(r/1.2);look(L_((.85,-1.25,1.50),(.62,-1.40,1.42),z),(.0,-.30,z0+.06),42,None,6)
    elif s==6:
        i=sum(t>=q for q in T_SW);table(('morn','morn','noon','aut')[i],t,('jan','apr','jul','oct')[i]);k=('mug','tea','esp','egg')[i];cups(k);a=t-(T_SW[i-1] if i else 13.1);c_=CUPB[k];g_=.007 if k in SAU else 0;y=-.03
        c_.at((0,y,g_+(drop(a,.07,.13) if i else 0)),(0,0,.35),1+.0*a);c_.set({'mug':.080,'tea':.050,'esp':.040,'egg':.060}[k],0,.06*damp(a-.1,4,18),t,wob=.5)
        if k in SAU:SAU[k].location=(0,y,0)
        hp=.9*math.exp(-max(0,a)*2.2) if i else .3;shadows([(sam(0,hp,t),-.11,.03,1,.66)],-SD((-118,-118,-112,-122)[i],(23,23,30,20)[i]));z=sm(r/4.4);look(L_((20.02,-.80,.24),(20.01,-.60,.19),z),L_((20.02,.05,.150),(20.02,.05,.120),z),42,.72-.17*z,5)
    elif s==7:
        carset(t,('egg',),'aut');z0=roofz(0,-.36);EGA.at(V((0,-.36,z0))+rattle(t,1.6),(.05*math.sin(t*9),.05*math.sin(t*7),.6));EGA.set(.060,.25*math.sin(t*8.5),.25*math.sin(t*7.3+1),t,wob=.6);z=sm(r/1.6);look(L_((.16,-1.06,1.47),(.34,-1.75,1.62),z),L_((.0,-.30,z0+.055),(0,-.30,z0+.04),z),50,None,6)
    elif s==8:
        use('F');off();world('#5a6aa0',.50);fill(FL,(79.55,.10,.95),(80,0,.05),13,.20,'#ffd09a');fill(F2,(80.7,-.5,.6),(80,0,.05),1.6,.3,'#8fb0ff');fill(F3,(80.0,-.55,.85),(80,0,.1),4,.3,'#ffe6cc')
        w=sm((t-20.05)/.45);ci=(t-19.28)*9;sp=V((.006+.016*math.cos(ci),.004+.014*math.sin(ci),.088)).lerp(V((.20,-.10,.01)),w);CUF.location=(-.012,-.03,.045);CUF.rotation_euler=(.42,.05+.02*math.sin(ci),.0);soap(1-sm((t-20.05)/.75));MUF.set(0);M_=CUF.matrix_basis;SPO.location=M_@sp;SPO.rotation_euler=(.42,.0,-.35+.1*math.sin(ci));z=sm(r/1.8);look(L_((80.01,-.44,.50),(80.0,-.33,.40),z),L_((79.995,-.055,.075),(79.99,-.060,.062),z),50,None,4)
    elif s==9:
        topl('#ffe0a8',.56,4.8,-140,30,t);BLE.show(False);MUE.show(True);tree(MUE.tag,False);tree(SPN,False);f=sm((t-21.35)/1.35);lv=.009+.070*f;on=21.30<t<22.72;MUE.at((0,0,0),(0,0,.35));MUE.set(lv if t>21.38 else 0,.03*math.sin(t*14)*on,.03*math.sin(t*12)*on,t,rip=.10*on,wob=1.0*on+.2)
        tp=sm((t-21.05)/.3)*(1-sm((t-22.68)/.25));TPT.location=(.010,.030+.12*(1-tp),.135+.03*(1-tp));TPT.rotation_euler=(-.25+.45*(1-tp),0,-.45);tree(TPT,True);STR_.hide_render=not on;o=TPT.location;setpts(STR_,[(.009,.028,.131),(.002,.012+.001*math.sin(t*30),.105),(0,.004,max(lv,.01))]);z=sm(r/1.9);top(0,.028,.43-.03*z,0,50,.36,7)
    elif s==10:
        table('xmas',t,'dec');cups('thm');SPL.hide_render=SPT.hide_render=False;shadows([],None);z=OUTC(r/1.5);THB.at((0,-.06,0),(0,0,.1));THB.set(.0185,0,0,t);look(L_((20.05,-.26,.075),(20.012,-.168,.044),z),L_((20.008,-.05,.022),(20.003,-.055,.015),z),50,None,9)
    elif s==11:
        i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else KEYS[max(0,i)];b=0<=t-T_C2<.12;THP.set(.0185);phoneP(k,sm((t-24.5)/1.8),at=(-.016*(1-sm((t-24.9)/1.2)),.001),bz=.0005*math.sin(t*130)*b,h1=.236)
    elif s==12:
        table('xmas',t,'dec');cups('mug');shadows([],None);tree(PHB,True);on=t>=T_PING;b=0<=t-T_PING<.38;show(SCB,'l1' if on else 'l0');PHB.location=(.030+.0010*math.sin(t*140)*b,-.02,0);PHB.rotation_euler=(0,0,-.06);c_=CUPB['mug'];c_.at((-.058,.085,0),(0,0,2.6));c_.set(.082,0,0,t,wob=.3);tree(DR['dec'],True);point(P2,(20.055,-.05,.12),.10 if on else .02,'#ffd8c8');z=OUTC(r/1.1);look(L_((20.0,-.60,.170),(20.018,-.405,.118),z),L_((20.005,.0,.090),(20.018,.0,.080),z),50,None,6)
    elif s==13:
        topl('#ffe6bc',.60,4.4,-135,38,t);BLE.show(False);MUE.show(True);tree(MUE.tag,False);tree(SPN,True);tree(TPT,False);STR_.hide_render=True
        g1=[29.78,30.16,30.52,30.86];f=sum(sm((t-q)/.26) for q in g1)/4;tl=max(sm((t-q+.06)/.10)*(1-sm((t-q-.16)/.16)) for q in g1);lv=.080*(1-f)**1.15+.0095*f;e=sm((t-31.05)/.55);lv=lv*(1-e)+.0068*e
        MUE.at((0,-.0,.012*tl),(.16*tl,0,.35));MUE.set(lv if e<.98 else 0,.02*math.sin(t*9)*(1-e),(.10*tl+.05*damp(t-30.95,3,11)*(t>30.95))*(lv>.012)+.0*e,t,rip=.10*(1-e),wob=.8*(1-e));z=sm((t-29.6)/1.5);z2=sm((t-31.2)/1.6);top(0,.0,.34-.045*z-.055*z2,0,50,.30-.05*z-.055*z2,6)
    elif s==14:
        topl('#ffe6bc',.60,4.6,-135,40,t,.9,(120.35,-.20,0));BLE.show(False);MUE.show(False);tree(SPN,False);tree(TPT,False);STR_.hide_render=True;[c_.set(0) for c_,_ in ROW]
        q=[(32.85,0),(33.35,-.003),(33.80,-.137),(34.22,-.264),(34.60,-.352),(34.92,-.4075)];yy=np.interp(t,[a for a,_ in q],[b for _,b in q]);hh=np.interp(t,[32.85,33.35,33.80,34.22,34.60,34.92],[.30,.27,.235,.165,.13,.075]);z=sm((t-35.34)/.65);top(.35,yy*(1-z)+(-.25)*z,hh*(1-z)+.92*z,0,50,(hh-.008)*(1-z)+.88*z,9)
        if t>32.85:pass
    elif s==15:
        table('xmas',t,'dec');cups('blue');a=t-36.72;BLB.at((0,-.03,drop(a,.10,.16)),(0,0,.35));BLB.set(.080,0,.06*damp(a-.1,4,16),t,wob=.5);k=0;h=-.9*sm((t-38.0)/.25);sh=sam(0,h,t);shadows([(sh,-.11+.035*sm((t-38.0)/.25)+.006*math.sin(t*26)*(38.1<t<38.7),.03,1,.68)],-SD(-120,20));z=sm(r/2.3);look(L_((20.02,-.84,.25),(20.01,-.72,.215),z),L_((20.02,.05,.155),(20.02,.05,.150),z),42,.75-.12*z,5)
    elif s==16:
        topl('#ffe6bc',.60,4.6,-135,40,t);BLE.show(True);MUE.show(True);tree(MUE.tag,False);MUE.set(0);tree(SPN,False);tree(TPT,False);STR_.hide_render=True;f=sm((t-39.48)/.92);lv=.080*(1-f)+.0085;e=sm((t-40.38)/.25);lv-=.002*e;c=sm((t-40.0)/.35);MUE.at((0,.066,0),(0,0,.20));BLE.at((0,-.064,.010*math.sin(pi*f)),(.14*math.sin(pi*min(1,f*1.02)),0,.25));BLE.set(lv if e<.95 else 0,0,.16*math.sin(pi*f)+.02*math.sin(t*20)*(f<1),t,clear=0,rip=.1*(1-e),wob=(.2 if t<39.46 else 1.1)*(1-e))
        z=sm((t-40.15)/.75);top(0,-.060*(1-z)-.020*z,.30+.14*z,0,50,.25+.14*z,7)
    else:
        carset(t,('mug','blue'),'sum',True);z0=roofz(0,-.36);z0b=roofz(.13,-.36);b=rattle(t);MUA.at(V((-.125,-.36,z0b))+b,(.03*math.sin(t*9),0,2.6));BLA.at(V((.125,-.36,z0b))+rattle(t+.3),(.03*math.sin(t*8),0,.5));MUA.set(0);BLA.set(0);SGN.rotation_euler=(-.10+.03*math.sin(t*7),0,.02*math.sin(t*5));z=OUTC(r/2.4);z=sm((t-41.95)/1.3);look(L_((.10,-4.05,.42),(.06,-5.45,1.95),z),L_((0,-2.0,.16),(0,-.9,.42),z)+V((0,0,.02*math.sin(t*3))),50,None,10)
    return s
def SD(az,el):return V((math.cos(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(az))*math.cos(math.radians(el)),math.sin(math.radians(el))))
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
        for i in range(0,int(LEN*FPS),8):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(i/FPS);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
