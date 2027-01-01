import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=52.4
# 0 Dad rings | 1 the bell plate | 2 Greg opens | 3 from above: two thoughts | 4 April tap | 5 June slippers | 6 October aprons | 7 the table, two plates | 8 the address, typed | 9 toast | 10 the photo: a third plate | 11 Memopai | 12 two phones | 13 my door | 14 the card | 15 feet | 16 my table
CUT=[0,3.05,4.86,8.05,11.72,13.42,15.40,17.45,21.40,24.10,25.45,33.35,38.45,39.95,43.12,46.35,48.0]
T_SW=[18.75,20.05];T_BACK=[30.95,31.45,31.95,32.45];T_A=[21.62+.10*i for i in range(len(AT))];T_K=[33.75+.172*i for i in range(len(KT))];T_C1,T_C2=37.00,37.55;T_PING=39.05
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def drop(a,h=.5,d=.2):return h*max(0,1-a/d)**2*(a<d)+.006*abs(damp(a-d,12,30))*(a>=d) if a>=0 else 9
def out(t,sun=1,top=False):
    use('A');[setattr(o,'hide_render',top) for o in HDR];day(4.6*sun,'#ffe3b0',(0,-.1,1.2),-62,40,t,1.5,win=not top);world('#cfe2ff',.62);fill(FL,(-1.6,-3.0,2.4),(0,-.3,1.2),46,1.0,'#fff2e0');fill(F2,(.1,1.5,2.5),(0,.9,1.0),14,.6,'#ffe2b0');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
def topl(c='#fff1da',amb=.60,e=4.0,az=-130,el=46,t=0,sz=1.0,f=5.0):use('T');day(e,c,(40,.05,0),az,el,t,sz);world('#e6f0ff',amb);fill(FL,(39.3,.6,1.2),(40,.05,0),f,.5,'#ffffff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
def tcam(y,w,rz=0,x=0):h=w/(36/50*720/1280)*1.0;co.location=(40+x,y,h);co.rotation_euler=(0,0,rz);cam.lens=50;cam.dof.focus_distance=h-.02;cam.dof.aperture_fstop=9   # w = width of the picture in metres
MOODS=dict(mar=('#fff2d4',.62,4.0,-125,44),jul=('#ffffff',.66,4.8,-110,56),oct=('#ffc98a',.50,4.4,-140,32),dec=('#ffd09a',.44,2.8,-130,30))
def tab(k,t,cl='old'):
    c,a,e,az,el=MOODS[k];table(k,cl);topl(c,a,e,az,el,t)
    FLM.scale=(1+.06*math.sin(t*17),1,1+.10*math.sin(t*13))
def eat(t,g=1.0,on=True):
    a=math.sin(t*3.1);b=math.sin(t*3.1+2.2);hands(-PX-.072+.020*a*g,PY-.092+.016*abs(a)*g,-.55+.10*a*g,PX+.072-.020*b*g,PY-.092+.016*abs(b)*g,.55-.10*b*g,on)
def nofeet():
    for q in(SLP,TRN):tree(q,False)
def hall(k,t):   # old | new | ut
    use('H');tree(WO,k=='old');tree(UT,k=='ut');HF.hide_render=False;nofeet()
    if k=='ut':tree(HF,True)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH.location=(80+bz,0,0) if PH.parent is None else (bz,0,0);h=h0+(h1-h0)*z;co.location=V((80+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s==0:
        out(t);DA.rotation_euler=(0,0,0);tree(GRE,False);tree(DHD,True);w=sm((t-.05)/.5)*(1-sm((t-.5)/.4));dadpose(.06,-.60,-.66+.02*math.sin(t*2),.36,1.10,.004*math.sin(t*4),nod=-.05+.05*math.sin(t*3.5),lean=.012*math.sin(t*2.2))
        ring=sm((t-.25)/.35)*(1-sm((t-1.15)/.4));M_=(Matrix.Translation(DAD.location)@DAD.rotation_euler.to_matrix().to_4x4()).inverted();g=M_@V((DW/2+.285-.03,-.055,1.386));pr=.012*(math.sin((t-.55)*18)>0)*(.55<t<1.15);h0=V((.155,.365,1.112));DAR[1].set((.205,0,1.40),V((.285,.06,1.13)).lerp(V((.33,.20,1.20)),ring),h0.lerp(g+V((0,-.02+pr,0)),ring))
        z=OUTC(t/3.0);look(L_((1.35,-2.75,1.66),(1.20,-2.45,1.64),z),L_((.29,-.35,1.20),(.30,-.32,1.22),z),40,None,5)
    elif s==1:
        out(t);DA.rotation_euler=(0,0,0);tree(GRE,False);dadpose(-.45,-.9,.2);z=OUTC(r/1.5);g=V((DW/2+.235,0,1.36));p=sm((t-3.10)/.18)*(1-sm((t-3.40)/.16));BTN[0].location.y=-.0072+.005*p;GRG.rotation_euler=(0,-.07,0)
        look(g+L_((-.10,-.60,.05),(-.04,-.36,.02),z),g+L_((.0,0,-.0),(-.004,0,.004),z),50,None,7)
    elif s==2:
        out(t);a=sm((t-6.15)/.55);DA.rotation_euler=(0,0,1.45*a+.03*damp(t-6.7,6,18));on=a>.02;tree(GRE,on);dadpose(-.02,-.78,0,.36,1.10,.003*math.sin(t*4),nod=-.05-.04*a,lean=.012*math.sin(t*2.6))
        wv=.07*math.sin((t-6.9)*14)*sm((t-6.75)/.2);h=sm((t-6.45)/.35);gregpose(-.02,.50,0,((-.34,-.10,1.20),(-.24,-.26,1.10)),((.40,-.06,1.26),(.36,-.16,1.24)))
        for A_,s_ in zip(GAR,(-1,1)):A_.set((s_*.195,0,1.44),V((s_*.36,-.10,1.20)).lerp(V((s_*.43,-.04,1.38)),h),V((s_*.24,-.28,1.10)).lerp(V((s_*(.44+wv*s_),-.10,1.64)),h))
        z=sm(r/3.1);look(L_((.0,-3.05,1.66),(.0,-2.75,1.68),z),(.0,0,1.30),42,2.4,5)
    elif s==3:
        out(t,0,True);DA.rotation_euler=(0,0,1.5);tree(GRE,True);u=sm((t-8.35)/1.0);b=.006*math.sin(t*5);dadpose(0,-.60,0,.34+.03*u,1.14,b,nod=-.10+.10*math.sin(t*2.6)*.5,lean=0);DHD.rotation_euler=(-.10,0,.10*math.sin(t*2.3))
        gregpose(.0,.34,0,((-.33,-.10,1.20),(-.185,-.53+.0*u,1.17+b)),((.33,-.10,1.20),(.185,-.53,1.17+b)));GHD.rotation_euler=(.05,0,pi+.12*math.sin(t*2.0+1))
        day(4.2,'#ffe3b0',(0,-.1,1.2),-60,58,t,1.2,win=False);world('#dfe9ff',.72);fill(FL,(-1.2,-1.2,3.2),(0,-.1,1.3),34,1.0,'#fff6ea')
        z=sm(r/d);look((.0,-.145,4.35-.18*z),(.0,-.13,1.3),48,None,8);co.rotation_euler=(0,0,0)
    elif s==4:
        use('K');day(4.2,'#fff0d0',(60,.2,.2),-125,40,t,.8);world('#e6f2ff',.55);fill(FL,(59.2,-1.1,.9),(60,.1,.2),9,.5,'#fff2e0');fill(F2,(60.9,-.6,.5),(60,.1,.2),4,.4,'#ffd9b8');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        tree(SPA,True);k=sm((t-12.50)/.35);a=.55*sm((t-11.78)/.28)-.55*sm((t-12.10)/.08)+.55*sm((t-12.18)/.26);SPA.location=V((0,.040,.216))+V((-.34,-.16,-.10))*k;SPA.rotation_euler=(0,0,.35-a);q=(t-11.72)/.42;DRP.hide_render=not(0<q<1.0 and t<12.3);DRP.location=(0,.040,.198-.9*(max(0,q-.25)*.42)**2*5)
        nz_=sm((t-12.45)/.16);tree(NOT,nz_>0);NOT.location=(-.135,.335,.255+.02*(1-nz_));NOT.scale=(1.25*(.6+.4*back((t-12.45)/.22)),)*3;NOT.rotation_euler=(0,-.06+.12*damp(t-12.5,7,20),0);HN.rotation_euler=(0,0,.4);z=OUTC(r/1.7);look(L_((.20+60,-.80,.50),(60.10,-.66,.43),z),L_((60.0,.05,.20),(59.965,.12,.215),z),44,None,5)
    elif s==5:
        hall('old',t);tree(SLP,True);tree(TRN,True);tree(LDAD,t>13.9);day(4.8,'#fff2d0',(20,.1,.1),-118,36,t,.9);world('#e6f2e0',.55);fill(FL,(19.2,-1.6,1.0),(20,.1,.1),14,.5,'#fff2e0');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        TRN.location=(-.19,.02,.0);TRN.rotation_euler=(0,0,.06)
        for i,(o,q,dx) in enumerate(zip(SL,(13.72,13.92),(-.062,.062))):a=t-q;o.location=(dx,0,.012+(drop(a,.42,.22) if a<.6 else 0));o.rotation_euler=(.25*max(0,1-a/.22) if a>0 else .2,0,(-.10,.10)[i]);tree(o,a>-.02)
        SLP.location=(.19,.02,0);LDAD.scale=(back((t-14.05)/.22) if t>14.05 else .01,)*3;z=OUTC(r/1.9);look(L_((20.06,-1.30,.82),(20.02,-1.16,.74),z),L_((20,.06,.04),(20,.08,.05),z),38,None,5)
    elif s==6:
        use('K');day(4.4,'#ffcf96',(64,0,.25),-120,30,t,.85);world('#ffeeda',.52);fill(FL,(63.2,-1.6,.9),(64,0,.2),16,.6,'#fff2e0');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        a=t-15.80;tree(APR[1],a>-.2);APR[1].location=(.235,-.046,.580+(.40*max(0,-a/.2) if a<0 else 0));APR[1].rotation_euler=(0,.16*damp(a,2.6,11) if a>0 else .1,0);APR[0].rotation_euler=(0,.03*math.sin(t*2.2)+.05*damp(a-.05,3,11)*(a>.05),0);tree(LBS[1],t>16.15);LBS[1].scale=(back((t-16.15)/.2) if t>16.15 else .01,)*3
        z=OUTC(r/2.0);look(L_((64.05,-1.95,.32),(64,-1.72,.30),z),(64,0,.265),42,None,6)
    elif s==7:
        i=sum(t>=q for q in T_SW);tab(('mar','jul','oct')[i],t);eat(t);z=sm(r/3.9);tcam(-.215,.56-.02*z,.012*math.sin(t))
    elif s in(8,9):
        use('P');[tree(e,False) for e,_ in PM];fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        if s==8:
            BED.hide_render=False;DAYT.hide_render=True;tree(TO,False);i=sum(t>=q for q in T_A)-1;show(SCR,'a%d'%AT[max(0,i)]);day(0,'#ffffff',(0,0,0),0,40);world('#6a78c8',.35);fill(FL,(80.45,.5,.8),(80,0,0),4.2,.35,'#ffce9a');phoneP(sm(r/2.2),(0,.014),.296,.252)
        else:
            BED.hide_render=True;DAYT.hide_render=False;show(SCR,'a31');a=t-24.52;tree(TO,a>-.02);TO.location=(.030,-.062,.0088+(drop(a,.25,.16) if a<.6 else 0));TO.rotation_euler=(0,0,.5);day(4.6,'#fff0c8',(80,0,0),-130,42,t,.8);world('#e6f0ff',.66);fill(FL,(79.5,.4,.8),(80,0,0),2.5,.35,'#ffffff');z=OUTC(r/1.2);phoneP(z,(.006,.004),.42,.375)
    elif s==10:
        k='dec' if t<T_BACK[0] else ('mar','jul','oct','dec')[sum(t>=q for q in T_BACK)-1];tab(k,t)
        g=max(0,1-sm((t-26.9)/.4)) if t<28 else 0;eat(t if t<26.9 else 26.9+.15*(t-26.9),1,True)
        if t<T_BACK[0]:
            b=sm((t-26.85)/1.05);c_=sm((t-28.02)/.95);y=L_((-.215,0,0),(.150,0,0),b).lerp(V((.43,0,0)),c_).x;w=L_((.55,0,0),(.82,0,0),b).lerp(V((.42,0,0)),c_).x;e=sm((t-29.3)/1.6);w-=.022*e;tcam(y,w)
        else:z=(t-T_BACK[0])/2.4;tcam(.150,.83-.03*z)
    elif s==11:
        use('P');[tree(e,False) for e,_ in PM];BED.hide_render=False;DAYT.hide_render=True;tree(TO,False);i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#e0d8ff',.48);fill(FL,(80.45,.5,.8),(80,0,0),5.0,.35,'#ffe0b8');fill(F2,(79.4,-.3,.7),(80,0,0),2.2,.3,'#9fd8ff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        b=0<=t-T_C2<.12;phoneP(sm(r/2.4),(0,.022),.300,.248,.0005*math.sin(t*130)*b)
    elif s==12:
        use('P');[tree(e,True) for e,_ in PM];on=t>=T_PING;b=0<=t-T_PING<.38
        for i,(e,_) in enumerate(PM):screenof(i,('l','d')[i]+('1' if on else '0'));e.location=((-.049,.049)[i]+.0011*math.sin(t*140+i*2)*b,0,0);e.rotation_euler=(0,0,(.05,-.05)[i])
        day(4.2,'#fff0d0',(84,.3,.15),-118,32,t,.7);world('#fff0e4',.50);fill(FL,(83.4,-1.0,.7),(84,0,.1),5,.4,'#fff2e0');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff');z=OUTC(r/1.5);look(L_((84.0,-.66,.17),(84,-.54,.135),z),L_((84,.0,.080),(84,0,.072),z),50,None,9)
    elif s==13:
        use('N');[setattr(o,'hide_render',False) for o in HDR];op=.55*sm((t-42.74)/.36);DN.rotation_euler=(0,0,op);gx=sm((t-42.08)/.44);tree(GR2,gx>0);tree(TS2,gx>0)
        day(4.0,'#ffdca8',(100,-.1,1.2),-58,34,t,1.5);world('#c8dcff',.66);fill(FL,(98.6,-3.0,2.2),(100,-.3,1.0),40,1.0,'#fff2e0');fill(F2,(100.1,1.0,1.9),(100,.2,1.0),22*op/.55,.5,'#ffc890');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        x0=-.20*gx;bb=.004*math.sin(t*5);DA2.location=(100*0+.02+x0,-.66,0);DA2.rotation_euler=(0,0,-.50+.42*gx);DH2.rotation_euler=(-.05+.04*math.sin(t*3),0,-.35*sm((t-42.50)/.25));DCR2.location=(0,.36,1.10+bb)
        for s_,A_ in zip((-1,1),DR2):A_.set((s_*.205,.0,1.40),(s_*.275,.06,1.13),(s_*.155,.365,1.112+bb))
        DS2.location=(.02+x0,-.66,.006);DS2.rotation_euler=(0,0,pi-.50+.42*gx);hp=.035*abs(math.sin(pi*gx*2))*(gx<1);XG=.30+.75*(1-gx);GR2.location=(XG,-.70,hp);GR2.rotation_euler=(0,0,pi+.06);GH2.rotation_euler=(0,0,pi+.28*sm((t-42.55)/.25));TS2.location=(XG,-.68,.006+hp);TS2.rotation_euler=(0,0,pi+.1)
        for s_,A_ in zip((-1,1),GA2):A_.set((s_*.195,0,1.44),(s_*.290,.13,1.17),(s_*.030,.190,1.02+.02*(s_>0)))
        BUN.location=(.0,.225,.96);BUN.rotation_euler=(-.10,.12+.05*math.sin(t*7),0)
        z=sm((t-41.28)/.34)*(1-sm((t-42.16)/.38));q0=OUTC(r/1.3);z2=sm((t-42.16)/.38);p=L_((101.35,-2.95,1.62),(101.22,-2.70,1.60),q0).lerp(V((100.45,-2.10,.62)),z).lerp(V((100.25,-3.35,1.50)),z2);q=V((100.18,-.35,1.16)).lerp(V((100.03,-.66,.10)),z).lerp(V((100.06,-.5,1.06)),z2);look(p,q,42,None,6)
    elif s==14:
        tab('mar',t,'new');topl('#fff0cc',.62,4.2,-125,42,t);hands(0,0,0,0,0,0,False);u=OUTC((t-43.05)/.55);o=sm((t-44.05)/.6);y_=.10+.30*u;CBO.location=(0,y_,0);CBO.rotation_euler=(0,0,.05*(1-u));HNDS['d'].location=(.055+.10*o,y_-.128-.75*o,.012);HNDS['d'].rotation_euler=(0,0,.16-.10*o);tree(HNDS['d'],o<.99);tree(DFK,False);z=sm(r/2.8);tcam(.335-.02*(1-z),.50-.13*z,.02*math.sin(t*.8))
    elif s==15:
        hall('ut',t);day(4.0,'#ffe6bc',(20,-.3,.15),-112,20,t,1.0);world('#ffe6d4',.55);fill(FL,(19.3,-2.2,.6),(20,-.3,.15),12,.6,'#fff0dc');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
        tp=.10*max(0,math.sin(t*9));UL['dad'][0].set(-.40,-.42,-.12,-.42,0,0);UL['dad'][1].set(-.27,-.43,.12,-.30,0,0)
        u=sm((t-46.75)/.42);n=.016*max(0,math.sin((t-47.25)*17))*(47.25<t<47.62);UL['greg'][0].set(-.02+.085*u+n,-.42,.10+.45*u,.02,.03*math.sin(pi*u),0);UL['greg'][1].set(.0+0-.14,-.38,-.10,-.10,0,0)
        v=sm((t-47.40)/.35);UL['me'][0].set(.20-.012*v,-.43,-.25-.25*v,.25,0,-.0);UL['me'][1].set(.335-.045*v,-.41,.15-.35*v,.36,0,0);z=sm(r/1.65);look(L_((20.0,-1.95,.30),(20.09,-1.55,.235),z),L_((20.0,-.35,.205),(20.09,-.38,.165),z),44,None,5)
    else:
        CBO.location=(0,.400,0);CBO.rotation_euler=(0,0,0);tab('mar',t,'new');topl('#fff0cc',.62,4.2,-125,42,t);a=math.sin(t*2.8);hands(-.085,-.0+.006*a,0,0,0,0,False);z=sm(r/3.5);tcam(-.005,.70+.05*z,0)
    return s
FAST=[(0,1.2),(6.1,7.9),(11.72,12.9),(13.6,14.3),(15.6,16.6),(24.45,24.8),(26.8,29.0),(39.95,44.75),(46.35,48.0)]   # 24 fps here, 12 elsewhere
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS)
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
