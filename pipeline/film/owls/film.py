import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;S.cycles.transparent_max_bounces=8;S.cycles.max_bounces=4
FPS=24;LEN=45.4
# 0 hook: the room | 1 they all look at me | 2 January mug | 3 tomorrow / forgot | 4 a better one | 5 lamp | 6 clock | 7 the shelves fill up | 8 October, the giant | 9 tiny parcel | 10 card | 11 heads go down | 12 Memopai | 13 ping, call | 14 I love them | 15 two a week | 16 lights out
CUT=[0,2.10,4.24,7.10,9.66,12.18,13.90,15.56,17.33,20.14,24.12,26.42,27.62,33.0,34.24,37.12,39.64]
T_K=[27.72+.108*i for i in range(len(KT))];T_C1,T_C2=29.56,32.10;T_PING=33.06;T_CALL=33.72
TONS=-1.25
_kr=random.Random(4);KEYP=[(_kr.uniform(-.024,.024),_kr.choice((-.036,-.045,-.054))) for _ in KT];KEYP[-1]=(.018,-.045)
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def fall(a,h=.45,d=.18):return h*max(0,1-a/d)**2 if 0<=a<d else (.012*abs(damp(a-d,12,30)) if a>=d else h)
HIDE=[MUG,XM,CX,PST]+list(CD.values())
_tv={}
def tv(e,v):
    if _tv.get(e.name)!=bool(v):_tv[e.name]=bool(v);tree(e,bool(v))
def rig(c=None):   # empty table
    LPL.energy=0
    for e in HIDE:tv(e,False)
    for o in [BET,LMP]+NEW:o.show(0)
    for p in [PB,PS]+PN:tv(p.e,False)
    tv(CK,False);tv(LIFE,False);tv(GIA.root,False)
def life(on):tv(LIFE,on)
NS=len(SHELF);ORD=list(range(NS));random.Random(5).shuffle(ORD)
def shelf(k):
    for i,j in enumerate(ORD):SHELF[j].show(i<k)
def light(kind,t=0,x=0):
    use('A');fl=1
    if kind=='day':day(3.4,'#ffe2b4',(0,-.1,1.55),-52,34,t,1.5);world('#aebfe8',.50);fill(FL,(-1.7,-3.1,2.3),(0,-.3,1.3),62,1.1,'#ffeeda');fill(F2,(1.5,-2.2,1.0),(0,-.6,.9),14,.8,'#ffd2a8');sl=.9
    elif kind=='table':day(3.8,'#ffe6bc',(0,-1.25,.6),-130,38,t,.9);world('#aebfe8',.50);fill(FL,(-1.1,-2.6,1.5),(0,-1.25,.6),22,.7,'#ffeeda');fill(F2,(1.0,-1.9,1.1),(0,-.3,1.0),14,.6,'#ffe0bc');sl=.9
    elif kind=='eve':day(0,'#ffffff',(0,0,0),0,40);world('#5a6cc0',.34);fill(FL,(-1.5,-2.9,2.0),(0,-.9,.8),34,.8,'#ffb878');fill(F2,(1.4,-2.4,1.4),(0,-.5,1.2),11,.8,'#9fb4ff');sl=1.3
    elif kind=='sad':day(0,'#ffffff',(0,0,0),0,40);world('#4a5cae',.40);fill(FL,(-1.6,-2.9,2.2),(0,-.3,1.4),26,1.0,'#cfd8ff');fill(F2,(1.5,-2.4,1.0),(0,-.5,1.2),9,.8,'#8fa4ff');sl=.35
    elif kind=='dark':day(0,'#ffffff',(0,0,0),0,40);world('#4a5cc0',.30);fill(FL,(-1.7,-2.6,2.4),(0,-.3,1.3),12,1.2,'#9fb0ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');sl=0
    for l in SL:l.data.energy=sl;l.hide_render=sl<=0
    for m in EYM:B_(m,'Emission Strength').default_value=1.0 if kind=='dark' else .12
    GIA.sk
def blink(o,t,p=3.1):
    a=(t+o.ph)%p;return 1 if a<.10 else .06
def face(t,k=1,turn=None,nod=0,lid=None,gz=(0,0),hopf=None,toward=None):
    for o in SHELF:
        if not o.vis:continue
        if toward is not None:dx=toward[0]-o.home.x;dy=-(toward[1]-o.home.y);tu=max(-1.3,min(1.3,math.atan2(dx,dy)))-o.rz;no=max(-.5,min(.35,-(toward[2]-o.home.z)/max(.5,dy)*.55))
        else:tu=(turn or 0)-o.rz*.6;no=nod
        o.pose(tu*k+(1-k)*.5*math.sin(t*.7+o.ph),no*k+(1-k)*.0,.0,gz,blink(o,t) if lid is None else lid,hopf(o) if hopf else 0)
def land(o,a,h=.45,d=.18,z=0):   # an owl (or anything with .root) comes down and squashes a little
    return z+fall(a,h,d),.16*max(0,damp(a-d,9,24))
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s<8 or s>8 and s!=12:rig()
    if s==0:
        light('day',t);shelf(NS);tv(CK,False);tv(GIA.root,True);z=OUTC(r/2.1)
        # a new parcel has just come: a red owl stretches out of it
        tv(PB.e,True);u=back((t-.30)/.45);PB.e.location=(-.10,-.02,0);PB.e.rotation_euler=(0,0,.12);PB.open(.20+.8*OUTC((t-.12)/.3));o=NEW[0];o.show(1);o.home=V((-.10,-.02,.015+.125*u));o.pose(.5*math.sin((t-.7)*3.2)*(t>.7),0,0,(0,0),1 if 1.35<t<1.45 else .05)
        kk=sm((t-.45)/.25);face(t,kk,toward=(-.10,-1.3,.8));GIA.pose(-.95*kk,.22*kk,0,(-.2*kk,-.1),.10)
        look(L_((.28,-4.05,1.50),(.24,-3.55,1.42),z),L_((.24,-.4,1.24),(.20,-.4,1.20),z),33,None,7)
    elif s==1:
        light('day',t);shelf(NS);tv(GIA.root,True);k=sm((t-2.22)/.20);tv(PB.e,True);PB.e.location=(-.10,-.02,0);PB.open(1);o=NEW[0];o.show(1);o.home=V((-.10,-.02,.14));o.pose(0,-.05*k,0,(0,.1),.05)
        for q in SHELF:tu=math.atan2(-.0-q.home.x,3.1+q.home.y)-q.rz;e=math.atan2(-.6,2.2);kk=sm((t-2.20-.10*abs(math.sin(q.ph*7)))/.16);q.pose((1-kk)*(.9 if q.ph>3 else -.9)+kk*tu,0,0,(0,0),1 if 3.28<t<3.38 else .05)
        GIA.pose(-.95+(.95+.28)*k,.22-.18*k,0,(0,0),.34 if t>2.6 else .1);z=OUTC(r/2.0)
        look(L_((.50,-3.25,1.52),(.50,-2.95,1.50),z),L_((.46,-.3,1.25),(.46,-.3,1.25),z),36,None,8)
    elif s in(2,3):
        light('table',t);shelf(0);life(True);tv(MUG,True);tv(CD['jan'],True);a=t-4.42;MUG.location=(-.075,-.05,.0+(fall(a,.35,.18) if a<.9 else 0));MUG.rotation_euler=(0,0,.10+.06*damp(a-.18,8,26));MUG.scale=(1.55,1.55,1.55);CD['jan'].location=(.128,.05,0);CD['jan'].rotation_euler=(0,0,-.10)
        if s==2:
            g=(0,0)
            q=sm((t-5.0)/.14)*(1-sm((t-5.72)/.14))
            for y in MEY:y.rotation_euler=(-.02*q,0,.62*q)
            j=t-6.20;MUG.location.z+=.022*abs(math.sin(j*pi/.21))*(0<j<.42);MUG.rotation_euler=(0,.07*math.sin(j*2*pi/.42)*(0<j<.42),MUG.rotation_euler.z)
            z=OUTC(r/2.8);look(L_((.04,-2.42,.90),(.035,-2.22,.85),z),L_((.035,-1.25,0.645),(.035,-1.25,0.640),z),46,None,5)
        else:
            tv(CD['jan'],False);tv(PST,True);PST.location=(.118,.02,.118);PST.rotation_euler=(1.28,0,-.12);off=t>=8.62;[setattr(o_,'hide_render',k_!=(None if off else 'r0')) for k_,o_ in SCA.items()];PST.scale=(1.5,1.5,1.5)
            q=sm((t-7.5)/.2)*(1-sm((t-8.86)/.14))
            for y in MEY:y.rotation_euler=(-.05*q,0,.62*q)
            z=sm(r/1.6);z2=sm((t-8.66)/.45);look(L_((.04,-2.36,.84),(.035,-2.26,.81),z).lerp(V((-.03,-2.02,.76)),z2),L_((.03,-1.25,.645),(.03,-1.25,.640),z).lerp(V((-.035,-1.25,.620)),z2),46,None,5)
    elif s==4:
        light('table',t);shelf(0);life(True);tv(MUG,True);MUG.location=(-.185,-.0,0);MUG.scale=(1.2,)*3;MUG.rotation_euler=(0,0,.3);BET.show(1);a=t-10.62;z_,sq=land(BET,a);BET.home=V((-.0,-.05,z_ if a>-.02 else 3));BET.pose(.35*sm((t-11.1)/.3)*(1-sm((t-11.55)/.2)),0,0,(0,0),1 if 11.62<t<11.72 else .05,0,sq)
        for y in MEY:y.rotation_euler=(-.35*sm((t-10.8)/.15),0,.60*sm((t-10.7)/.15))
        tv(CD['feb'],True);CD['feb'].location=(.185,.04,0);CD['feb'].rotation_euler=(0,0,-.16);tv(PB.e,False)
        z=OUTC(r/2.4);look(L_((.01,-2.62,.90),(.01,-2.46,.86),z),L_((.02,-1.25,0.680),(.02,-1.25,0.675),z),44,None,5)
    elif s==5:
        light('eve',t);fill(FL,(-1.5,-2.9,2.0),(0,-.9,.8),24,.8,'#ffb878');shelf(16);face(t,sm((t-12.9)/.2),toward=(0,-1.3,.8));on=t>=12.92;LMP.show(1);LPL.energy=6 if on else 0;B_(LMP.shm,'Emission Color').default_value=lin('#ff9a50');B_(LMP.shm,'Emission Strength').default_value=2.0 if on else 0
        LMP.home=V((-.06,-.03,0));LMP.pose(.0,0,.10*damp(t-12.92,5,20),(0,0),.55 if not on else .05);tv(CD['apr'],True);CD['apr'].location=(.150,-.04,0);CD['apr'].rotation_euler=(0,0,-.2);z=OUTC(r/1.8);look(L_((.02,-2.60,.92),(.02,-2.42,.88),z),L_((.02,-1.25,0.720),(.02,-1.25,0.715),z),44,None,5)
    elif s==6:
        light('day',t);shelf(0);life(False);tv(CK,True);clockhands(7+.0+(t-13.9)*.02+.0);w=math.sin((t-13.9)*2*pi/.9);PEN.rotation_euler=(0,.30*w,0);CKO.pose(0,0,0,(.62*(1 if w>0 else -1)*min(1,abs(w)*3),0),.05);CK.location=(.0,-.36,1.44);z=OUTC(r/1.7)
        look(L_((.10,-1.75,1.62),(.04,-1.55,1.60),z),L_((0,-.3,1.545),(0,-.3,1.545),z),36,None,4)
        for i,j in enumerate(ORD):o=SHELF[j];ok=i<34 and(abs(o.home.x)>.27 or o.home.z>1.9 or o.home.z<.9);o.show(ok);o.pose(0 if not ok else math.atan2(-o.home.x,.4)-o.rz,0,0,(0,0),blink(o,t))
    elif s==7:
        light('day',t+3*r);n=int(34+(NS-34)*min(1,(t-15.56)/1.45));shelf(n);tv(CK,False);life(False)
        for i,j in enumerate(ORD[:n]):
            o=SHELF[j];t0=15.56+(i-34)/(NS-34)*1.45 if i>=34 else -9;a=t-t0;z_,sq=land(o,a,.16,.14);tu=math.atan2(0-o.home.x,3.3)-o.rz;o.pose(tu*.8+.3*damp(a-.1,6,20),0,0,(0,0),blink(o,t),z_ if a<.6 else 0,sq if a<.8 else 0)
        z=sm(r/1.75);look(L_((.0,-3.55,1.56),(0,-3.15,1.54),z),L_((0,-.2,1.50),(0,-.2,1.50),z),33,None,8)
    elif s==8:
        use('B');day(3.6,'#ffd9a0',(20,1.0,1.2),118,30,t,2.0,win=False);world('#cfe0ff',.50);fill(FL,(18.6,-3.0,2.1),(20,0,1.0),64,1.0,'#ffeeda');fill(F2,(21.3,-2.0,.7),(20,0,.9),12,.6,'#ffd9b0')
        # push 1, push 2, plop
        p1=sm((t-17.62)/.22);p2=sm((t-18.16)/.22);p3=sm((t-18.84)/.26);y=.62-.20*p1-.16*p2-.72*p3;stuck=(1-p3)*sm((t-17.5)/.2);jig=.010*math.sin(t*26)*stuck*(1-.5*p3);ho=.07*math.sin(pi*min(1,max(0,(t-18.84)/.30)));dn=.10*max(0,damp(t-19.12,8,20))
        GIB.root.location=(jig,y,.47*(1-sm((t-18.94)/.18))+ho*.4);GIB.pose(.10*math.sin(t*7)*stuck,-.02+.05*p3,.05*math.sin(t*9)*stuck,((.5*math.sin(t*5))*stuck,.12*stuck),(.30 if stuck>.5 else (1 if 19.42<t<19.52 else .34 if t>19.52 else .05)),1-.17*stuck*p1+.10*dn,1+.05*stuck*p1-dn)
        for i,k_,e in MEN:
            st=math.sin(t*15+(0 if k_>0 else pi)+i)*stuck;e.location=((-.27 if i==0 else .27)+k_*.105,y+.52+.05*st,.0+.03*max(0,st));e.rotation_euler=(.10,0,.1*k_)
        for i,e in enumerate(GLV):
            sg=-1 if i==0 else 1;e.location=(sg*(.375+.0*p3)+jig,y-.17,1.12+.03*math.sin(t*11+i));e.rotation_euler=(0,0,sg*.25+(pi if i==0 else 0));e.hide_render=False;tree(e,p3<.25)
        for i,o in enumerate(LV_):
            a=t-18.86-.006*i;q=random.Random(i);x0=q.uniform(-.45,.45);o.location=(x0*(1+.4*max(0,a)),.02-.8*max(0,min(a,.9))*q.uniform(.3,1),max(.012,q.uniform(.1,1.7)+1.2*max(0,a)-4.2*max(0,a)**2));o.rotation_euler=(a*9*q.random()*(o.location.z>.02),a*7*(o.location.z>.02),i);o.hide_render=a<0
        DO.rotation_euler=(0,0,1.75);z=sm(r/2.8)
        for o,w in zip(BO,(.6,-.6)):o.pose(w*1.2-o.rz*0,-.28*(y>-.2)-.1,0,(0,.1),blink(o,t,2.0),.02*max(0,damp(t-19.13,6,18)))
        look(L_((20.0,-3.15,1.02),(20,-2.98,1.0),z),L_((20,0,.97),(20,0,.93),z),31,None,9)
    elif s==9:
        light('eve',t);shelf(NS);tv(XM,True);tv(PS.e,True);a=t-20.42;PS.e.location=(0,-.03,fall(a,.30,.16) if a>-.02 else 3);PS.e.rotation_euler=(0,0,.10);PS.open(OUTC((t-21.55)/.45));PS.e.scale=(1.25,)*3
        face(t,1,toward=(0,-1.3,.56));tv(CX,t>22.5);u_=back((t-22.62)/.3);CX.scale=(.66,)*3;CX.location=(0,.016,.030+.030*u_);CX.rotation_euler=(1.05,0,.10);z=sm(r/3.7);look(L_((0,-2.42,.98),(0,-1.72,1.13),z),L_((0,-1.20,.66),(0,-1.27,.53),z),42,None,5)
    elif s==10:
        light('eve',t);shelf(NS);tv(XM,True);tv(PS.e,True);PS.e.scale=(1.25,)*3;PS.open(1);PS.e.location=(0,.07,0);PS.e.rotation_euler=(0,0,.10);tv(CX,True);CX.scale=(1,1,1);u=OUTC((t-24.12)/.5);CX.location=(.0,-.075-.03*(1-u),.012+.05*(1-u));CX.rotation_euler=(0,0,-.04)
        fill(FL,(-.9,-2.3,1.5),(0,-1.3,.5),17,.6,'#ffc48a');z=sm(r/2.3);look(L_((0,-1.62,1.06),(0,-1.585,.97),z),L_((0,-1.31,.5),(0,-1.315,.5),z),42,None,7)
    elif s==11:
        light('sad',t);shelf(NS);tv(GIA.root,True);k=sm((t-26.52)/.75)
        for o in SHELF:q=sm((t-26.48-.05*o.ph)/.45);o.pose(-o.rz+.0,.42*q,.10*q*(1 if o.ph>3 else -1),(0,-.25*q),.05+.40*q)
        GIA.pose(.25,.34*k,.06*k,(0,-.3*k),.10+.42*k);z=sm(r/1.3);look(L_((.36,-3.05,1.52),(.36,-3.2,1.50),z),(.34,-.3,1.34),36,None,8)
    elif s==12:
        use('P');i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#e0d8ff',.46);fill(FL,(80.45,.5,.8),(80,0,0),5.0,.35,'#ffe0b8');fill(F2,(79.4,-.3,.7),(80,0,0),2.2,.3,'#9fb8ff')
        b=0<=t-T_C2<.12;z=sm(r/1.3);z2=OUTC((t-29.56)/.5);h=.262-.018*z-.028*z2;y_=.004+.006*z+.016*z2;co.location=(80.0,y_,h);co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h-.004;cam.dof.aperture_fstop=18;PH.rotation_euler=(0,0,.0006*math.sin(t*130)*b)
        o=PO[0];PO[1].show(0);j_=(t-27.72)/.108;n_=int(max(0,min(j_,len(KT)-1)));u=max(0,min(1,j_-n_)) if j_<len(KT)-1 else 1;q0=KEYP[n_];q1=KEYP[min(n_+1,len(KT)-1)]
        if t>=T_C1:q0=q1=(.0262,-.0290);u=1
        hp=.012*4*u*(1-u) if 27.72<t<T_C1 else .016*max(0,1-abs(t-32.34)/.13);o.home=V((q0[0]+(q1[0]-q0[0])*u,q0[1]+(q1[1]-q0[1])*u,.0095+hp))
        a=sm((t-29.62)/.18)*(1-sm((t-30.9)/.2));a2=sm((t-31.0)/.2);o.pose(0,-.34*a-.25*(1-a2)*(t<T_C1)*0,0,(0,.35*a+.35*sm((t-32.12)/.12)*(1-sm((t-32.6)/.12))),1 if 31.35<t<31.45 else .03)
    elif s==13:
        light('table',t);shelf(NS);tv(GIA.root,False);k='r1' if t>=T_CALL else 'l1' if t>=T_PING else 'l0';tv(PST,True);[setattr(o_,'hide_render',k_!=k) for k_,o_ in SCA.items()];PST.scale=(1.75,)*3;bz=.0016*math.sin(t*140)*(0<=t-T_PING<.36);PST.location=(bz,-.02,.143);PST.rotation_euler=(1.40,0,.0)
        tv(MUG,True);MUG.scale=(1.3,)*3;MUG.location=(-.135,-.06,0);MUG.rotation_euler=(0,0,.5);[setattr(y,'rotation_euler',(-.2,0,.75)) for y in MEY];BET.show(1);BET.home=V((.150,-.03,0));BET.pose(-.85,-.05,0,(-.25,0),.05)
        face(t,1,toward=(0,-1.3,.7));z=OUTC(r/1.2);look(L_((0,-2.10,.70),(0,-1.98,.685),z),L_((0,-1.25,.652),(0,-1.25,.650),z),45,None,5)
    elif s==14:
        light('day',t);shelf(NS);tv(GIA.root,True);q0=sm((t-34.36)/.3);B=60/118
        for o in SHELF:
            a=max(0,t-34.34-.03*o.ph);hp=.030*abs(math.sin(pi*(t-34.24)/.42+(pi/2 if o.ph>3.1 else 0)))*(a>0);o.pose(-o.rz+.22*math.sin(pi*(t-34.24)/.42+o.ph),-.10*q0,.14*math.sin(pi*(t-34.24)/.42+(pi if o.ph>3.1 else 0)),(0,.1),.04,hp)
        GIA.pose(.22+.10*math.sin(pi*(t-34.24)/.42),-.06,.10*math.sin(pi*(t-34.24)/.42),(0,0),.05,1+.02*math.sin(2*pi*(t-34.24)/.42),1-.02*math.sin(2*pi*(t-34.24)/.42));z=sm(r/2.9);look(L_((-.22,-2.60,1.22),(.38,-3.15,1.52),z),L_((-.18,-.3,1.14),(.34,-.3,1.36),z),36,None,8)
    elif s==15:
        light('day',t);shelf(NS);tv(GIA.root,True);kk=sm((t-37.35)/.2);k2=sm((t-38.95)/.18)
        for i,(p,o,x,t0) in enumerate(zip(PN,NEW,(-.17,.15),(37.28,37.56))):
            a=t-t0;tv(p.e,a>-.02);p.e.location=(x,-.04+.03*i,fall(a,.5,.17) if a>-.02 else 3);p.e.rotation_euler=(0,0,(.12,-.10)[i]);p.open(OUTC((t-38.02-.12*i)/.25));o.show(t>38.0);u=back((t-38.15-.12*i)/.4);o.home=V((x,-.04+.03*i,.012+.13*u));o.pose((.5,-.5)[i]*sm((t-38.5)/.2)*(1-k2),0,0,(0,0),1 if 39.2<t<39.3 else .05)
        for o in SHELF:
            dx=0-o.home.x;tu=max(-1.2,min(1.2,math.atan2(dx,1.1+o.home.y)))-o.rz;no=max(-.4,min(.4,(o.home.z-.7)*.4));te=math.atan2(-o.home.x,3.2)-o.rz;o.pose(tu*kk*(1-k2)+te*k2,no*kk*(1-k2),0,(0,0),.05+.42*k2)
        GIA.pose(-.95*kk*(1-k2)+.20*k2,.25*kk*(1-k2),0,(0,0),.08+.42*k2);z=OUTC(r/2.5);look(L_((.26,-3.95,1.42),(.25,-3.62,1.36),z),L_((.23,-.5,1.20),(.22,-.5,1.16),z),33,None,7)
    else:
        off=t>=41.36;light('dark' if off else 'eve',t);shelf(NS);tv(GIA.root,True)
        for i,(p,o,x) in enumerate(zip(PN,NEW,(-.17,.15))):tv(p.e,True);p.e.location=(x,-.04+.03*i,0);p.e.rotation_euler=(0,0,(.12,-.10)[i]);p.open(1);o.show(1);o.home=V((x,-.04+.03*i,.142));o.pose(0,0,0,(0,0),1 if off and ((t+i*.3)%1.9)<.1 else .05)
        for j,o in enumerate(SHELF):
            te=math.atan2(-o.home.x,3.2)-o.rz;sh=1 if t>43.5+1.5*((j*.618)%1) and j%13 else 0;a=(t+o.ph)%2.3;o.pose(te,0,0,(0,0),1 if off and (a<.11 or sh>.5) else .05)
        GIA.pose(.20,0,0,(0,0),1 if 42.5<t<42.62 or t>44.90 else .34+.12*sm((t-43)/1.5) if off else .15);z=sm(r/5.5);look(L_((.28,-3.65,1.28),(.28,-3.50,1.28),z),L_((.26,-.5,1.06),(.26,-.5,1.06),z),33,None,7)
    return s
FAST=[(0,1.0),(2.10,2.6),(4.4,4.9),(6.18,6.66),(8.6,9.15),(10.5,11.0),(15.56,17.33),(17.5,19.6),(20.4,20.75),(34.24,37.12),(37.2,38.7),(38.9,39.2)]   # 24 fps here, 12 elsewhere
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
