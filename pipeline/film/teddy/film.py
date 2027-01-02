import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.40;S.cycles.transparent_max_bounces=14;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=1
FPS=24;LEN=45.6
# 0 he holds up the tower | 1 mum takes his picture | 2 my seat | 3 two tickets | 4 book the time off | 5 in bed | 6 click | 7 beach | 8 pyramids | 9 in bed | 10 in bed | 11 the photos | 12 three ice creams | 13 hers, Gerald's | 14 and mine | 15 the gap | 16 Memopai | 17 ping | 18 I'm coming | 19 three in a row | 20 the window | 21 two hold the tower | 22 it's gone | 23 green nose | 24 end
CUT=[0,2.14,3.12,4.20,6.55,9.27,10.85,12.42,13.35,14.40,15.66,16.75,18.90,20.20,21.55,23.70,25.45,30.10,30.95,32.50,34.42,36.05,37.30,38.72,40.05]
T_K=[25.75+.16*i for i in range(len(KT))];T_C1=T_K[-1]+.35;T_C2=T_C1+.75;T_M3=8.35;T_PING=30.34;T_W2=31.75;T_CLICK=11.72
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def ease(u):return sm(u)
def off():
    for L in(FL,F2,F3):fill(L,(0,0,1),(0,0,0),0,1,'#ffffff')
def envA(t,mood='jan'):
    use('A');off();e=mood=='eve';SKD.hide_render=e;SKS.hide_render=not e;tree(MUM.P,False);tree(ME.P,False);tree(PHA,False);[tree(h,False) for h in(HME,HGR,HMU)];tree(CNA.P,True);CNA.set();CNA.P.location=(-.02,-.06,.80);CNA.P.rotation_euler=(0,0,0);CNA.P.scale=(1,)*3
    if e:day(3.4,'#ff9a5a',(0,0,0),118,11,t,1,win=False);world('#c79adf',.62)
    else:day(4.6,'#fff0d4',(0,0,0),-118,34,t,1,win=False);world('#bcdcff',.72)
def envB(t,d=True):
    use('B');off();day(3.2,'#fff0dc',(30,0,0),12,24,t,1,win=False);world('#e6eefc',.34);tree(MUB.P,False);tree(MEB.P,False);[tree(h,False) for h in(HB1,HB2)];tree(BELT,False);[setattr(o,'hide_render',False) for o in PILB]
    [tree(q,True) for q in SEATS]
    for q,o in((SKA,0),(SKA2,9)):q.location.y=1.4+o-(t*.55)%9+ (0 if True else 0)
def envC(t):
    use('C');off();day(5.0,'#fff2d6',(60,0,0),-62,46,t,1,win=False);world('#c6e6ff',.80);tree(HCC,False);CNC.set()
def envD(t):
    use('D');off();day(5.0,'#ffe6b8',(90,0,0),-128,36,t,1,win=False);world('#cfe4ff',.66);CND.set();tree(CAM,True);chew=math.sin(t*7.5);JAW.location=(.0,.014*math.cos(t*7.5),-.07-.011*max(0,chew));JAW.rotation_euler=(0,0,.10*math.cos(t*7.5))
def envE(t,nph=5,on=True):
    use('E');off();day(0,'#ffffff',(0,0,0),0,40);world('#5a6ad8' if not on else '#7a6ac0',.20 if not on else .24);B_(bpy.data.materials['lsh'],'Emission Strength').default_value=3.0 if on else .0
    for i,e in enumerate(PHO):tree(e,i<nph)
    fill(FL,(121.58,-.25,1.35),(119.9,.2,.95),26 if on else 0,.35,'#ffc478');fill(F2,(118.3,-1.6,2.6),(120,.1,.8),22 if on else 52,1.2,'#8f9cff');tree(MEE.P,True)
def cones(c,t=0,G=1,drip=None,flags=True):c.set(1,1,G,flags,drip)
def ellie_bed(u,t=0):   # 0 asleep on her side, 1 bolt upright
    P=MEE.P;MEE.at(0,0,0,0,nod=.05*(1-u)-.12*u,yaw=.0,roll=0,lean=.0);P.location=V((-.13,.06,.67)).lerp(V((-.13,.06,.60)),u);P.rotation_euler=(0,-1.45*(1-u),0);MEE.arms(((-.27,.02,.16),(-.14,.24,.10)),((.27,.02,.16),(.14,.24,.10)))
def mumA(x,y,z,rz,nod=0,yaw=0,lean=0,arms=None,stand=True):
    tree(MUM.P,True);MUM.at(x,y,z,rz,nod=nod,yaw=yaw,lean=lean);MUM.arms(*(arms or(((-.30,.02,.10),(-.20,.20,.02)),((.30,.02,.10),(.20,.20,.02)))))
    for o in MUM.P.children:
        if o.name.startswith(('ml','msk')):o.hide_render=not stand
def meA(x,y,z,rz,nod=0,yaw=0,lean=0,arms=None):
    tree(ME.P,True);ME.at(x,y,z,rz,nod=nod,yaw=yaw,lean=lean);ME.arms(*(arms or(((-.30,.02,.10),(-.20,.20,.02)),((.30,.02,.10),(.20,.20,.02)))))
def hnd(h,loc,rot,k=None):
    tree(h,True);h.location=loc;h.rotation_euler=rot
HOLD=dict(aL=(-.35,0,-.30),aR=(-.05,-1.72,0),lL=(0,0,-.25),lR=(0,0,.30))
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0,rz=0):
    PH.location=(bz,0,.004);h=h0+(h1-h0)*z;co.location=V((150+at[0],at[1],h));co.rotation_euler=(0,0,rz);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def envP(desk,t):
    use('P');off();PB1.hide_render=desk;PB2.hide_render=not desk;tree(OFF,desk);tree(BDT,not desk);gerald((0,0,0),on=False)
    if desk:day(1.6,'#fff0d8',(150,0,0),-140,40,t,1,win=False);world('#e6f0ff',.62);fill(FL,(149.5,.4,.8),(150,0,0),3.0,.35,'#fff0dc')
    else:day(0,'#ffffff',(0,0,0),0,40);world('#9a8af0',.30);fill(FL,(150.5,.5,.8),(150,0,0),5.2,.35,'#ffc98a');fill(F2,(149.3,-.4,.7),(150,0,0),1.6,.3,'#8fa0ff')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];z=sm(r/d)
    if s in(0,21):
        envA(t);puttower(2.38,14);w=.012*math.sin(t*9)*math.exp(-r*1.5);gerald((-.11,-.06,.80),ac=('hat','scarf'),head=(.10,0,-.10+w),**HOLD);CNA.P.location=(-.25,-.02,.80);tree(CNA.P,False)
        if s==0:k=OUTC(r/1.9);look(L_((-.005,-1.16,.905),(.0,-1.40,.90),k),L_((-.005,0,1.085),(.0,0,1.10),k),36,1.25,11);fill(FL,(-1.2,-1.6,1.9),(0,0,1.0),16,.8,'#fff4e4')
        else:
            k=OUTC(r/1.1);look(L_((.03,-1.45,.90),(.03,-1.53,.90),k),L_((.03,0,1.12),(.03,0,1.12),k),37,1.4,11);fill(FL,(-1.2,-1.6,1.9),(0,0,1.0),16,.8,'#fff4e4');p=back(r/.35);hnd(HME,(.262+.30*(1-p),-.05,1.20-.10*(1-p)),(0,.75,0))
    elif s==1:
        envA(t);puttower(2.38,14);gerald((-.11,-.06,.80),ac=('hat','scarf'),head=(.10,0,-.10),**HOLD);CNA.P.location=(.42,-.03,.80)
        mumA(.20,-1.02,.70,.16,nod=.06,yaw=.30,lean=.12,arms=(((-.34,.10,.22),(-.34,.36,.40)),((.20,.28,.22),(-.16,.42,.38))));tree(PHA,True);show(SCA,'cam');PHA.location=(-.10,-.68,1.10);PHA.rotation_euler=(pi/2-.12,pi/2,.0);PHA.scale=(1.3,)*3;b=.02*math.sin(t*5);MUM.H.rotation_euler=(-.02,b,0)
        k=OUTC(r/.9);look(L_((-.55,-1.95,1.48),(-.66,-2.25,1.54),k),L_((.16,-.25,1.06),(.18,-.25,1.12),k),33,1.9,8);fill(FL,(1.6,-2.4,2.4),(0,-.8,1.0),40,1.2,'#fff0e0')
    elif s in(2,19):
        envB(t);tree(MUB.P,True);b=.05*math.sin(t*2.2)
        if s==2:MUB.at(.0,.20,.56,0,nod=0,yaw=b-.25);gerald((30.52,.21,.845),rz=pi,ac=('hat','scarf'),head=(0,0,0))
        else:
            MUB.at(-.52,.20,.56,0,nod=0,yaw=-.35*sm((r-.2)/.4)+b);tree(MEB.P,True);MEB.at(.0,.20,.60,0,nod=0,yaw=-1.0*sm((r-.9)/.35)+.1*math.sin(t*3));gerald((30.52,.21,.90),rz=pi,ac=(),head=(0,0,0))
        q=MUB;q.arms(((-.28,.12,.14),(-.16,.34,.10)),((.28,.12,.14),(.16,.34,.10)));MEB.arms(((-.28,.12,.14),(-.16,.34,.10)),((.28,.12,.14),(.16,.34,.10)))
        k=sm(r/d);
        if s==2:look(L_((30.22,-1.55,1.50),(30.23,-1.40,1.48),k),(30.25,.3,1.14),33,None,7)
        else:look(L_((30.06,-1.95,1.60),(30.07,-1.80,1.58),k),(30.07,.3,1.13),30,None,8)
        fill(FL,(29.5,-1.5,2.0),(30.1,.2,1.1),34,.8,'#ffeed8');fill(F2,(30,2.2,2.0),(30,1.0,1.0),16,1.0,'#dfeaff')
    elif s in(3,4):
        envP(False,t);show(SCR,'m1' if s==3 else 'm3' if t>=T_M3 else 'm2')
        if s==3:b=0<=r<.14;phoneP(OUTC(r/2.2),(0,.036),.262,.196,.0006*math.sin(t*140)*b)
        else:phoneP(sm(r/2.6),(0,.026),.215,.205) if t<T_M3 else phoneP(sm((t-T_M3)/.9),(0,.0),.222,.214)
    elif s in(5,9,10):
        nph={5:0,9:3,10:4}[s];t0={5:.42,9:.28,10:.16}[s];u=back((r-t0)/.20) if r>t0 else 0;envE(t,nph,False);gerald((0,0,0),on=False);ellie_bed(u,t);B_(bpy.data.materials['lsh'],'Emission Strength').default_value=.9;fill(FL,(121.58,-.25,1.35),(119.9,.2,.95),16,.35,'#ffc478');CLK.location=(0,0,0)
        k=sm(r/d) if s!=10 else 4+2*sm(r/d);look(L_((119.62,-2.60,1.30),(119.65,-2.46,1.30),k),L_((119.62,.2,1.08),(119.65,.2,1.08),k),30,None,7)
    elif s==6:
        envB(t);[tree(q,False) for q in SEATS[3:]];tree(BELT,t>11.30);k=OUTC((r)/.45);h=.20*(1-k);q=.5*math.exp(-max(0,r-.4)*9)*math.sin(max(0,r-.4)*26)*.10;gerald((30.52,.235,.845+h),rz=pi,ac=('hat','scarf'),head=(.06+q,0,0),aL=(-.9,0,-.2),aR=(-.9,0,.2))
        c=sm((t-11.42)/(T_CLICK-11.42));ST1.location=(-.20*(1-c),.02*(1-c),.05*(1-c));ST2.location=(.20*(1-c),.02*(1-c),.05*(1-c));BUK.hide_render=c<.97;bpy.data.objects['bu2'].hide_render=c<.97;BELT.location=(.52,.235,.845)
        if t<11.34:hnd(HB1,(.52+.118,.235+.02,.845+h+.14),(0,0,.0));hnd(HB2,(.52-.118,.235+.02,.845+h+.14),(0,0,.0))
        elif t<12.0:g=sm((t-T_CLICK-.08)/.25);hnd(HB1,(.52+.030+.20*(1-c)+.3*g,.235+.130+.02*(1-c),.845+.065+.05*(1-c)),(0,0,0));hnd(HB2,(.52-.030-.20*(1-c)-.3*g,.235+.130+.02*(1-c),.845+.065+.05*(1-c)),(0,0,0))
        look(L_((30.33,1.42,1.14),(30.36,1.30,1.12),sm(r/1.5)),L_((30.50,.2,1.03),(30.50,.2,1.03),z),38,None,6);fill(FL,(29.5,1.5,1.9),(30.5,.2,1.0),14,.6,'#ffe8cc')
    elif s==7:
        envC(t);gerald((60.0,.10,.375),k=1.15,ac=('sun','cream'),lean=-.42,head=(.30,0,.0),aL=(-2.5,0,-.75),aR=(-2.5,0,.75),lL=(.34,0,-.10),lR=(.34,0,.16))
        k=OUTC(r/.85);g=sm((r-.25)/.3);hnd(HCC,(-.03-.30*g,-.205-.06*g,.755+.10*g),(0,0,0)) if r<.6 else tree(HCC,False)
        look(L_((60.26,-2.05,1.02),(60.26,-1.90,1.0),k),L_((60.255,.0,.66),(60.255,.0,.67),k),36,None,8);fill(FL,(58.8,-2.0,2.0),(60,0,.6),30,1.0,'#fff4e0')
    elif s==8:
        envD(t);CND.P.location=(.235,-.16,.56);gerald((89.82,-.10,.56),k=1.15,ac=('straw',),head=(0,0,-.12*math.sin(r*1.2)),lean=0);CAM.location=(.37,.42,1.33+.01*math.sin(t*3));CAM.rotation_euler=(0,-.10,.42);k=OUTC(r/1.0)
        look(L_((89.92,-2.35,.93),(89.94,-2.16,.93),k),L_((90.02,0,.99),(90.03,0,1.00),k),36,None,9);fill(FL,(88.6,-2.2,2.2),(90,0,1.0),30,1.0,'#fff0d8')
    elif s==11:
        envE(t,5,True);gerald((0,0,0),on=False);P=MEE.P;MEE.at(-.05,.02,.60,0,nod=-.10,yaw=.30*math.sin((t-16.7)*1.7));MEE.arms(((-.27,.02,.16),(-.14,.24,.10)),((.27,.02,.16),(.14,.24,.10)));k=sm(r/2.15);look(L_((119.85,-2.1,1.38),(119.98,-1.28,1.40),k),L_((119.95,.6,1.25),(119.99,.6,1.36),k),30,None,7)
    elif s==12:
        envA(t);puttower(2.9,14);CNA.P.location=(-.0,-.10,.80);CNA.P.scale=(1.25,)*3;cones(CNA);gerald((-.27,.10,.80),ac=('hat','scarf'),**HOLD);look(L_((.05,-1.30,1.00),(.055,-1.10,1.00),z),L_((.045,-.1,.965),(.05,-.1,.965),z),40,None,4);fill(FL,(-1.0,-1.4,1.8),(0,-.1,.95),10,.6,'#fff4e4')
    elif s==13:
        envC(t);gerald((60.0,.10,.375),k=1.15,ac=('sun','cream'),lean=-.42,head=(.30,0,.0),aL=(-2.5,0,-.75),aR=(-2.5,0,.75),lL=(.34,0,-.10),lR=(.34,0,.16));cones(CNC)
        X0,X1=60.475-.106,60.475;k=sm((t-20.68)/.30);x=X0+(X1-X0)*k;look((x+.03,-.86,.60),(x+.004,-.36,.522),44,None,3.2);fill(FL,(59.8,-1.6,1.4),(60.5,-.36,.5),9,.6,'#fff4e0')
    elif s==14:
        envD(t);CND.P.location=(.10,-.16,.56);dr=max(0,t-22.05)%0.85;cones(CND,G=1,drip=.25*dr**2*4 if dr<.35 else 0);gerald((89.68,.05,.56),k=1.15,ac=('straw',));CAM.location=(.45,.62,1.10+.01*math.sin(t*3));CAM.rotation_euler=(0,.10,.42);k=sm(r/2.1);look(L_((90.20,-.92,.77),(90.21,-.74,.755),k),L_((90.19,-.16,.72),(90.20,-.16,.715),k),44,None,3.4);fill(FL,(89.4,-1.4,1.6),(90.2,-.1,.7),9,.6,'#fff0d8')
    elif s in(15,24):
        envA(t,'eve');puttower(1.05,14,.86);CNA.P.location=(.02,-.02,.80) if s==15 else (.02,.30,.80);cones(CNA)
        mumA(-.47,.06,.84,0,stand=False,yaw=-.35 if s==15 else -.10+.05*math.sin(t*1.3));gerald((.42,.08,.80) if s==15 else (.0,.02,.80),rz=pi,k=1.12,ac=('hat','scarf'),head=(0,0,0))
        if s==24:
            tree(CNA.P,False);meA(.47,.06,.84,0,yaw=.10+.06*math.sin(t*1.1),arms=(((-.27,-.04,.15),(-.30,-.02,-.02)),((.30,.02,.10),(.20,.20,.02))));mumA(-.47,.06,.84,0,stand=False,yaw=-.10+.05*math.sin(t*1.3),arms=(((-.30,.02,.10),(-.20,.20,.02)),((.27,-.04,.15),(.30,-.02,-.02))));k=sm(r/5.0);look(L_((.0,-2.25,1.22),(.0,-2.55,1.25),k),L_((.0,.3,1.33),(.0,.3,1.05),sm((r-1.9)/1.0)),31,2.4,8)
        else:k=sm(r/1.75);look(L_((.0,-2.45,1.22),(.0,-2.20,1.20),k),(.0,.3,1.33),31,2.4,8)
        fill(FL,(-1.4,-2.2,2.3),(0,0,1.1),26,1.2,'#ffc09a');fill(F2,(1.8,-1.8,2.0),(0,0,1.1),12,1.0,'#b09aff')
    elif s==16:
        envP(False,t);i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);b=0<=t-T_C2<.12
        if t<T_C1:phoneP(sm(r/2.0),(0,.026),.245,.205)
        else:phoneP(sm((t-T_C1)/1.4),(0,.030),.232,.196,.0005*math.sin(t*130)*b)
    elif s==17:
        envP(True,t);on=t>=T_PING;show(SCR,'l1' if on else 'l0');b=0<=t-T_PING<.38;phoneP(OUTC(r/.8),(0,.014),.340,.285,.0011*math.sin(t*140)*b)
    elif s==18:
        envP(True,t);show(SCR,'w2' if t>=T_W2 else 'w1');phoneP(OUTC(r/1.0),(0,.015),.240,.200)
    elif s==20:
        envB(t);[tree(q,False) for q in SEATS[3:]];a=sm((r-.0)/1.5);gerald((30.60,.23,.845),rz=pi-.35,ac=('mask',),head=(.16+.02*math.sin(t*2.4),-.32,.25),lean=0);look(L_((30.10,1.12,1.20),(30.14,1.05,1.18),a),L_((30.66,.16,1.07),(30.67,.16,1.07),a),40,None,5);fill(FL,(29.5,1.4,1.9),(30.6,.2,1.0),11,.6,'#ffe8cc')
    elif s==22:
        envA(t);puttower(2.9,14);CNA.P.location=(-.0,-.10,.80);CNA.P.scale=(1.25,)*3;cones(CNA,G=2);gerald((-.27,.10,.80),ac=(),on=False);p=OUTC(r/.5);h=.018*math.sin(r*17)*(r>.55)*(r<1.0);hnd(HGR,(.145+.24*(1-p),-.13,1.045+h),(0,.10,0));k=sm(r/1.4);look(L_((.04,-1.10,1.02),(.05,-.96,1.02),k),L_((.035,-.1,.975),(.05,-.1,.975),k),40,None,4);fill(FL,(-1.0,-1.4,1.8),(0,-.1,.95),10,.6,'#fff4e4')
    elif s==23:
        envA(t);puttower(2.38,14);tree(CNA.P,False);gerald((-.02,-.06,.80),ac=('hat','scarf','green'),head=(.02,0,.0));k=back(r/.22);look(L_((.0,-1.05,1.10),(.0,-.74,1.085),min(1,k)),L_((.0,-.06,1.07),(.0,-.06,1.065),min(1,k)),40,None,4);fill(FL,(-.9,-1.4,1.8),(0,0,1.0),12,.7,'#fff4e4')
    return s
FAST=[(0,45.6)]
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
        for i in range(0,int(LEN*FPS),6):
            if len(sys.argv)>2 and not any(a<=i/FPS<b for a,b in [tuple(map(float,q.split('-'))) for q in sys.argv[2:]]):continue
            pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
