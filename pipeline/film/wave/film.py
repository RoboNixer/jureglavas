import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.40;S.cycles.transparent_max_bounces=14;S.cycles.max_bounces=4
FPS=24;LEN=43.4
# 0 duvet, front | 1 duvet, the train | 2 me on my phone | 3 March hanky | 4 phone | 5 June tablecloth | 6 crisps | 7 October | 8 crisps fall | 9 the whole carriage | 10 Doris | 11 the cup | 12 I sink | 13 so WE wave | 14 Memopai | 15 ping | 16 up I jump | 17 her duvet drops | 18 hanky | 19 tea towels | 20 end
CUT=[0,1.92,3.48,5.08,6.66,7.82,9.28,10.60,13.38,15.98,19.42,20.93,22.78,24.42,26.15,31.05,32.36,33.95,35.10,36.75,38.68]
T_K=[27.42+.10*i for i in range(len(KT))];T_C1,T_C2=29.15,29.80;T_A,T_B=12.0,27.36;T_PING=31.72
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
SKY=dict(mar=dict(a='mar',sun=2.2,sx=.30,glow=.8),jun=dict(a='jun'),oct=dict(a='oct',sun=.9,sx=.66,glow=.9),win=dict(a='win',moon=True))
#        sun e, colour, az, el, world colour, k, lamps inside
LT=dict(mar=(3.6,'#ffdcae',-28,26,'#d6d4ff',.66,26),jun=(4.8,'#fff4de',-52,50,'#c4e0ff',.80,16),oct=(4.0,'#ffa65c',-30,17,'#dcb0d4',.55,34),win=(.9,'#a8b8ff',-60,38,'#6a74d8',.50,62))
SHP=(SDX,SDY-.15,SDZ+.20)
def env(k,t):
    use('A');world_view(k,**SKY[k]);e,c,az,el,wc,wk,li=LT[k];day(e,c,(0,0,0),az,el,t,1,win=False);world(wc,wk)
    w=k=='win';tree(SNW,w);GRD.hide_render=w;[setattr(g,'hide_render',w) for g in GRS];tree(MAR,k=='mar');tree(JUN,k=='jun');tree(OCT,k=='oct');tree(TBL,k=='jun');tree(WLN,k=='oct');tree(SHED,True);tree(LTS,w);tree(SGN,w);tree(LAD,w)
    for l in TLS:l.data.energy=li
    for o in WIN:o.data.materials[0]=WGW if k in('win','oct') else WGL
    for c_ in(DUV,HNK,GNG,MYD):c_.o.hide_render=True
    for c_ in TT:c_.o.hide_render=True
    POLE.hide_render=True;duem(.34 if w else .04);tree(BAG,False);[setattr(o,'hide_render',True) for o,_ in CRI];tree(PHT,False);tree(CUP,True);[myhand(i,(0,0,0),(0,0,1),False) for i in(0,1)];tree(GR,True);eyes(w);gl(False);tree(ME.P,True);[setattr(o,'hide_render',True) for o in ME.L]
    for L in(FL,F2,F3):fill(L,(0,0,1),(0,0,0),0,1,'#ffffff')
    silw(t,1 if w else 0)
def duem(k):B_(DUV.m,'Emission Strength').default_value=k
def gl(on):
    for q in GL:q.hide_render=not on
def silw(t,k=1):
    for a,e,i,ph in SIL:a.rotation_euler=(0,(.28*math.sin(t*6.6+ph)-.05)*k+(1-k)*2.6,0);e.location.z=FZ+.60+.03*abs(math.sin(t*3.3+ph))*k
def tx(x):T.location.x=x
def inside(f,t,cx,g,tc,v=2.6,f0=None):   # the train moves so that the garden point g crosses the middle of the picture at tc; camera rides along
    X=g-cx+(t-tc)*v;tx(X);return X
def lookT(loc,tgt,lens,f=None,fs=4):X=T.location.x;look(V(loc)+V((X,0,0)),V(tgt)+V((X,0,0)),lens,f,fs)
def fT(L,loc,tgt,*a):X=T.location.x;fill(L,V(loc)+V((X,0,0)),V(tgt)+V((X,0,0)),*a)
JIG=lambda t:V((.004*math.sin(t*9.1),0,.006*math.sin(t*12.7)+.004*math.sin(t*23)))
ON_PHONE=((-.07,.38,.36),(.07,.38,.36))
def row(t,wave=(0,)*6,nod=.0,w=7.0):
    for p,q,i in zip(OTH,wave,range(9)):p.pose(t,q,i*1.9,nod=nod if q<.5 else -.05,w=w,yaw=.06*math.sin(t*.7+i*2))
def phoneme(at=(0,1.02,WB+.13),tilt=-.55):   # phone upright in my hands, screen towards me
    tree(PHT,True);show(SCT,'cat');PHT.location=at;PHT.rotation_euler=(pi/2+tilt,0,0)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH.location=(bz,0,.004);h=h0+(h1-h0)*z;co.location=V((60+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];fv=t
    if s in(0,1,10,13,17):
        env('win',t);h=duvetpole(SHP,t+(.95 if s==0 else 0),4.4,.44,side=1 if s in(1,13) else -1);gran(SHP,t,nod=0,hat=False,hands=h,sway=.05*math.sin(4.4*t+.5))
    if s==0:
        tx(30+4*t);fill(FL,(SDX-2.5,2.2,4.4),(SDX,SDY,3.0),420,2.2,'#ffd6a0');fill(F2,(SDX+2.6,SDY+2.4,5.0),(SDX,SDY,3.2),160,1.2,'#8aa0ff');z=sm(r/1.9);look(L_((SDX-.60,2.75,2.35),(SDX-.45,2.95,2.35),z),L_((SDX,SDY,2.70),(SDX,SDY,2.70),z),33,None,8)
    elif s==1:
        tx(-5.5+4.6*(t-1.92));row(t);ME.pose(t,0,nod=.55,rest=ON_PHONE);fill(FL,(SDX+2.0,12.2,5.2),(SDX,SDY,3.0),300,2.0,'#a8b4ff');fill(F2,(SDX-3.0,3.8,3.0),(SDX,SDY,3.0),170,1.2,'#ffb870');z=sm(r/1.6);look(L_((SDX+1.0,12.3,3.25),(SDX+.6,12.1,3.05),z),L_((SDX-.05,SDY,3.35),(SDX-.15,SDY,3.35),z),30,None,8)
    elif s==2:
        env('win',t);h=duvetpole(SHP,t,4.4,.44,side=-1);gran(SHP,t,hat=False,hands=h);inside(0,t,.25,SDX,4.30,3.0);row(t);ME.pose(t,0,nod=.50,rest=ON_PHONE);phoneme((0,1.02,WB+.10));fill(FL,(SDX-1.5,3.9,3.6),(SDX,SDY,3.4),330,2.0,'#ffd6a0')
        j=JIG(t);z=sm(r/1.6);lookT(L_((.42,-1.15,2.16),(.36,-.95,2.16),z)+j,L_((.20,1.36,2.34),(.20,1.36,2.34),z),27,None,9)
    elif s==3:
        env('mar',t);G=(0,6.4,0);h=hanky(G,t);gran(G,t,hands=h);tx(-9+6.5*r);row(t);ME.pose(t,0,nod=.5,rest=ON_PHONE);z=OUTC(r/1.7);fill(FL,(1.5,9.5,3.0),(0,6.4,1.4),90,1.5,'#fff0e0');look(L_((.95,9.9,1.30),(.72,9.1,1.42),z),L_((.0,6.4,1.28),(.02,6.4,1.38),z),38,None,7)
    elif s==4:
        env('mar',t);G=(0,5.3,0);h=hanky(G,t);gran(G,t,hands=h);inside(0,t,.10,0,7.25,2.6);row(t);tree(ME.P,False);tree(CUP,False);z=sm(r/1.2);P0=V((-.02,1.00,WB+.105));tree(PHT,True);show(SCT,'cat');PHT.location=P0;PHT.rotation_euler=(pi/2-.18,0,0);[setattr(h_,'scale',(.72,)*3) for h_ in MPH];myhand(0,P0+V((-.050,-.022,-.010)),(.10,.30,1));myhand(1,P0+V((.050,-.022,-.010)),(-.10,.30,1));j=JIG(t)*.5;lookT(L_((.02,.36,2.06),(.03,.42,2.06),z)+j,(.055,1.36,2.085),27,.95,11);fT(FL,(-.5,.2,2.8),(0,1,1.95),5,.5,'#fff0d8')
    elif s==5:
        env('jun',t);G=(.35,6.5,0);u=(t-7.82);pl=sm((u-.05)/.30);a=V((-.52,-.30,1.52));b=V((.52,-.30,1.52));swx=.22*math.sin(5.2*t);hs=(a+V((swx,0,.04*math.sin(5.2*t))),b+V((swx,0,-.04*math.sin(5.2*t))));gran(G,t,hands=(tuple(hs[0]),tuple(hs[1])),sway=.05*math.sin(5.2*t));GNG.o.hide_render=False;GNG.sheet(V(G)+hs[0]+V((0,-.03,0)),V(G)+hs[1]+V((0,-.03,0)),t,6.2,.50,side=-1,front=6.5-.33);tx(-8+6.0*r);row(t);ME.pose(t,0,nod=.2)
        for i,c in enumerate(CUPS):c.rotation_euler=(0,0,0)
        POT.rotation_euler=(.10*math.sin(t*19)*math.exp(-u*2.2),0,0);z=OUTC(r/1.5);fill(FL,(-2.0,3.8,3.2),(.3,6.4,1.3),200,1.6,'#fff4e4');look(L_((-.75,3.75,1.62),(-.55,3.55,1.55),z),L_((.55,6.5,1.12),(.50,6.5,1.16),z),33,None,7)
    elif s==6:
        env('jun',t);tree(JUN,False);G=(.42,5.8,.30);swx=.22*math.sin(5.2*t);hs=(V((-.52+swx,-.30,1.50)),V((.52+swx,-.30,1.50)));gran(G,t,hands=(tuple(hs[0]),tuple(hs[1])));GNG.o.hide_render=False;GNG.sheet(V(G)+hs[0]+V((0,-.03,0)),V(G)+hs[1]+V((0,-.03,0)),t,6.2,.50,front=5.8-.33);inside(0,t,.26,.35,10.05,1.9);row(t);tree(CUP,True);tp=OUTC((t-9.50)/.45)-sm((t-10.35)/.3)*0;ME.pose(t,0,nod=-.05-.13*tp,rest=((.03,.28,.62+.14*tp),(.33,.26,.62+.14*tp)));tree(BAG,True);BAG.location=(.20,.98,2.26+.14*tp);BAG.rotation_euler=(.25+.55*tp,.08,.06);BAG.scale=(1.35,)*3
        z=sm(r/1.3);lookT(L_((.10,-1.0,2.24),(.12,-.82,2.26),z)+JIG(t),(.16,1.36,2.32),30,None,9);fT(FL,(-.8,-.6,3.0),(0,.8,2.2),9,.6,'#fff4e0')
        for i,(o,q) in enumerate(CRI[:7]):a=max(0,t-9.95-.05*i);o.hide_render=a<=0 or a>.5;o.location=(.03+.06*q[0]+.1*q[1]*a,.86+.05*q[2],2.34-2.4*a*a);o.rotation_euler=(q[3]*9*a,q[4]*9*a,q[5]*6)
    elif s==7 and t>=T_A:
        env('oct',t);G=V((.2,6.6,0));tree(WLN,False);tree(SHED,False);u=sm((t-12.42)/.38);z0=1.98-.56*u+.02*math.sin(t*7)*u;hs=[V((q*.44,-.34,z0)) for q in(-1,1)];gran(G,t,nod=-.05*u,hands=(tuple(hs[0]),tuple(hs[1])),sway=.03*math.sin(t*5)*u);DUV.o.hide_render=False;DUV.sheet(G+hs[0]+V((0,-.03,0)),G+hs[1]+V((0,-.03,0)),t,4.0,.16,front=6.6-.37);z=sm((t-T_A)/1.35);tx(40);fill(FL,(-1.2,3.9,2.9),(.2,6.6,1.5),120,1.6,'#ffe0c0');look(L_((.10,4.55,1.62),(.14,4.30,1.66),z),L_((.2,6.6,1.32),(.2,6.6,1.34),z),33,None,7)
    elif s==7:
        env('oct',t);G=(.55,7.4,0);tu=sm((t-11.95)/.45);gran(G,t,nod=.10*(1-tu),yaw=(1.95)*tu,hands=((-.22,-.10,.78),(.22,-.10,.78)));DUV.o.hide_render=False;g=.10*math.sin(t*1.5)
        P=np.zeros((DUV.nv+1,DUV.nu+1,3));U=np.linspace(0,1,DUV.nu+1);
        for j in range(DUV.nv+1):v=1-j/DUV.nv;P[j,:,0]=-1.72+2.02*U;P[j,:,1]=8.9+.10*v*np.sin(U*9+t*2.1)+(.18*v*v)*math.sin(t*1.7)+.03*np.sin(U*23);P[j,:,2]=2.06-.06*np.sin(np.pi*np.clip((U*2.02+.48)/3.2,0,1))-1.38*v
        DUV.put(P);tx(5.5+5.5*r);row(t);ME.pose(t,0,nod=.3);z=sm(r/2.7);fill(FL,(-1.4,4.2,2.8),(.3,7.6,1.4),110,1.6,'#ffd8b0');look(L_((.62,3.95,1.56),(.20,4.25,1.55),z),L_((.50,7.4,1.34),(-.05,7.8,1.38),z),33,None,7)
    elif s==8:
        env('win',t);h=duvetpole(SHP,t,4.4,.44,side=-1);gran(SHP,t,hat=False,hands=h);inside(0,t,.1,SDX,16.9,2.6);f=max(0,t-13.95);dp=sm((t-14.10)/.35);up=sm((t-14.85)/.45);k=dp-up;tree(CUP,True);row(t,[0]*6)
        ME.pose(t,0,nod=.10+.55*k-.18*up,dz=-.02*k,lean=-.16*k,rest=((.02,.28,.50+.12*(1-dp)),(.33,.28-.03*k,.46-.30*k+.16*(1-dp))));tree(BAG,f<1.0);BAG.location=(.20+.10*f,.96,2.30-4.0*f*f);BAG.rotation_euler=(.35+4.5*f,1.2*f,.1);BAG.scale=(1.35,)*3
        for i,(o,q) in enumerate(CRI):a=max(0,t-13.95-.02*i);o.hide_render=a<=0 or a>.75;o.location=(.20+.08*q[0]+.8*q[1]*a,.86+.10*q[2],2.32+(1.3+.6*q[3])*a-4.9*a*a);o.rotation_euler=(q[3]*9*a,q[4]*9*a,q[5]*6)
        z=sm(r/2.5);lookT(L_((.12,-1.15,2.20),(.10,-.85,2.24),z)+JIG(t),L_((.06,1.0,1.98),(.06,1.36,2.16),up),29,None,9);fT(FL,(-.8,-.6,3.1),(0,.8,2.2),12,.6,'#ffe4c0')
    elif s in(9,12):
        env('win',t);h=duvetpole(SHP,t,4.4,.44,side=-1);gran(SHP,t,hat=False,hands=h)
        if s==9:
            X=inside(0,t,6.9,SDX,17.2,1.5);row(t,(1,1,1,1,1,1),w=7.4);ME.pose(t,0,nod=-.06,yaw=.55*math.sin((t-16.0)*2.0)*(t<17.6)+(.95*sm((t-17.6)/.3)*(t>=17.6)),rest=((-.13,.30,.33),(.13,.30,.33)));z=sm(r/3.3);lookT(L_((-3.30,-1.12,2.56),(-2.45,-1.12,2.46),z)+JIG(t),L_((.15,1.25,2.02),(.35,1.25,2.05),z),25,None,9);fT(FL,(-3.0,-.9,3.1),(0,.7,2.0),40,.8,'#ffe0b8');fill(F2,(SDX-2,3.9,3.6),(SDX,SDY,3.4),330,2.0,'#ffd6a0')
        else:
            inside(0,t,.0,SDX,23.2,1.6);row(t,(1,1,1,1,1,1),w=7.4);k=sm((t-23.35)/.95);ME.pose(t,0,nod=.05+.60*k,yaw=-.25*math.sin(r*2.4)*(1-k),dz=-.03*k,lean=-.42*k,rest=((-.13+.03*k,.30+.16*k,.33+.33*k),(.13-.03*k,.30+.16*k,.33+.33*k)));z=sm(r/1.6);lookT(L_((.05,-1.18,2.25),(.05,-1.0,2.20),z)+JIG(t),(.03,1.2,2.16),25,None,9);fT(FL,(-.8,-.8,3.2),(0,.7,2.1),16,.7,'#ffe0b8');fill(F2,(SDX-2,3.9,3.6),(SDX,SDY,3.4),330,2.0,'#ffd6a0')
    elif s==10:
        tx(40);fill(FL,(SDX-2.2,3.2,3.6),(SDX,SDY,3.0),420,2.2,'#ffd6a0');fill(F2,(SDX+2.6,SDY+2.4,5.0),(SDX,SDY,3.2),160,1.2,'#8aa0ff');z=OUTC(r/1.4);look(L_((SDX-.8,2.7,2.5),(SDX-.50,3.35,2.55),z),L_((SDX,SDY,2.72),(SDX,SDY,2.72),z),33,None,8)
    elif s==11:
        env('win',t);h=duvetpole(SHP,t,4.4,.44,side=-1);gran(SHP,t,hat=False,hands=h);X=inside(0,t,-.52,SDX,21.75,.45);tree(ME.P,False);row(t,(0,)*6);z=sm(r/1.8);CUP.rotation_euler=(0,0,0);lookT(L_((.18,.42,2.06),(.215,.52,2.05),z)+JIG(t)*.4,L_((.18,1.36,2.06),(.215,1.36,2.05),z),30,.85,13);fT(FL,(-.1,.3,2.6),(.3,1.1,1.95),7,.4,'#ffe4c0');fill(F2,(SDX-1.5,4.2,2.8),(SDX,SDY,2.6),380,2.0,'#ffd6a0')
    elif s==13:
        tx(-7.5+4.4*(t-24.42));row(t,(1,1,1,1,1,1),w=7.4);ME.pose(t,0,nod=.3,dz=-.40);fill(FL,(SDX+2.0,12.2,5.2),(SDX,SDY,3.0),260,2.0,'#a8b4ff');fill(F2,(SDX-3.0,3.8,3.0),(SDX,SDY,3.0),170,1.2,'#ffb870');z=sm(r/1.8);look(L_((SDX+1.5,12.2,2.9),(SDX+1.3,12.3,3.0),z),L_((SDX+.08,3.0,2.45),(SDX+.02,3.0,2.45),z),30,None,9)
    elif s==14 and t<T_B:   # everybody looks at me
        env('win',t);tree(GR,False);inside(0,t,0,-7,26.5,1.6);k=sm((t-26.30)/.30);row(t,(0,)*6)
        for p in OTH:p.H.rotation_euler=(.10*k,.0,(-1 if p.x<0 else 1)*1.15*k)
        ME.pose(t,0,nod=.50,dz=-.03,lean=-.10,rest=((-.07,.36,.40),(.07+.004*math.sin(t*31),.36,.40)));z=sm(r/1.2);tree(PHT,True);show(SCT,'k48');PHT.location=(0,1.0,WB+.16);PHT.rotation_euler=(pi/2-.5,0,0);lookT(L_((.04,-1.18,2.50),(.03,-.95,2.46),z)+JIG(t),L_((.0,.9,2.02),(.0,.9,2.02),z),25,None,9);fT(FL,(-.7,-.9,3.1),(0,.7,2.2),16,.7,'#ffe0b8')
    elif s in(14,15):
        use('P')
        if s==14:
            i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#ffe6c8',.55);fl=.75+.25*math.sin(t*2.1)
            fill(FL,(60.45,.5,.8),(60,0,0),5.6,.35,'#ffd49a');fill(F2,(59.4+.9*((t*.5)%1),-.4,.7),(60,0,0),2.4*math.sin(pi*((t*.5)%1)),.3,'#8fb0ff');b=0<=t-T_C2<.12;phoneP(sm((t-T_B)/3.4),(0,.026),.272,.226,.0005*math.sin(t*130)*b)
        else:
            on=t>=T_PING;show(SCR,'l1' if on else 'l0');b=0<=t-T_PING<.38;day(0,'#ffc890',(60,0,0),-140,26);world('#e6dcff',.60);fill(FL,(59.5,.4,.8),(60,0,0),5.0,.35,'#ffdcb0');fill(F2,(60.5,-.3,.7),(60,0,0),2.0,.3,'#8fb0ff');phoneP(OUTC(r/1.2),(0,.016),.320,.262,.0011*math.sin(t*140)*b)
        fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
    elif s==16:
        env('win',t);h=duvetpole(SHP,t,4.4,.44,side=-1);gran(SHP,t,hat=False,hands=h);inside(0,t,.10,SDX,33.25,1.7);up=back((t-32.42)/.42);o_=sm((t-32.60)/.45);row(t,(1,1,1,1,1,1),w=7.4)
        hz=.55+.50*min(1,up);b=.10*math.sin(t*6.0);R=((-.36*o_-.10+b,.16,.50+.48*o_),(.36*o_+.10+b,.16,.50+.48*o_));ME.pose(t,0,nod=-.10,dz=.34*up,rest=R);ME.P.location.y+=.20*min(1,up);[setattr(o,'hide_render',up<.15) for o in ME.L]
        base=V(ME.P.location);MYD.o.hide_render=False;MYD.sheet(base+V(R[0])+V((0,.05,.02)),base+V(R[1])+V((0,.05,.02)),t,6.0,.20*o_,side=1,k=max(.18,o_));z=sm(r/1.5);lookT(L_((.10,-1.20,2.30),(.10,-1.22,2.36),z)+JIG(t)*2,L_((.06,1.0,2.28),(.06,1.0,2.40),z),25,None,9);fT(FL,(-.7,-.9,3.1),(0,.8,2.3),22,.7,'#ffe4c0');fill(F2,(SDX-2,3.9,3.6),(SDX,SDY,3.4),330,2.0,'#ffd6a0')
    elif s==17:
        fr_=sm((t-34.20)/.35);a0=.44*math.sin(4.4*min(t,34.25));h=duvetpole(SHP,min(t,34.25)+.0,4.4,.44,side=-1);g_=1.45*sm((t-34.28)/.50)
        q=Matrix.Rotation(g_,3,'Y');piv=V(SHP)+V((0,-.26,1.20));
        P=np.zeros(len(DUV.o.data.vertices)*3,'f4');DUV.o.data.vertices.foreach_get('co',P);P=P.reshape(-1,3);M_=np.array(q);P=(P-np.array(piv))@M_.T+np.array(piv);P[:,2]=np.maximum(P[:,2]-.25*g_*np.abs(P[:,0]-piv.x)*.0,SDZ+.15*0-1.0);dw=V((0,0,-1.5*sm((t-34.52)/.42)));P[:,2]+=dw.z;DUV.put(P);setpts(POLE,[dw+piv+q@(V(p.co[:3])-piv) for p in POLE.data.splines[0].points])
        hh=[V((-.11,-.30,1.50)),V((.11,-.31,1.47))];hh=[V(x).lerp(y,sm((t-34.25)/.3)) for x,y in zip(h,hh)];eyes(2);gran(SHP,t,nod=-.16*fr_,hat=False,hands=(tuple(hh[0]),tuple(hh[1])));tx(6+4.0*(t-33.95));fill(FL,(SDX-1.6,4.4,3.6),(SDX,SDY,3.2),300,1.6,'#ffd6a0');fill(F2,(SDX+2.6,SDY+2.4,5.0),(SDX,SDY,3.2),160,1.2,'#8aa0ff');z=sm(r/1.15);look(L_((SDX-.30,4.6,3.15),(SDX-.22,5.0,3.18),z),L_((SDX+.02,SDY,3.22),(SDX+.02,SDY,3.26),z),40,None,8)
    elif s==18:
        env('win',t);tree(SGN,True);G=(-.1,6.0,.07);h=hanky(G,t,8.0);gran(G,t,hat=False,hands=h,sway=.03*math.sin(4*t));tx(40);fill(FL,(-1.8,3.9,2.7),(0,6.0,1.5),170,1.4,'#ffd8a8');fill(F2,(2.0,8.4,3.2),(0,6,1.4),110,1.0,'#8aa0ff');z=sm(r/1.6);look(L_((-.55,3.75,1.58),(-.45,3.95,1.62),z),L_((.12,6.0,1.44),(.12,6.0,1.50),z),38,None,7)
    else:
        env('win',t);G=(-.1,6.0,.07);h=hanky(G,t,8.0);gran(G,t,hat=False,hands=h,sway=.03*math.sin(4*t))
        for i,p in enumerate(OTH):
            p.pose(t,1,i*1.9,w=6.2,both=i==4);hh=p.P.location+V(p.h)*p.k;h0=p.P.location+V(p.h0)*p.k;TT[i].o.hide_render=False
            if i==4:TT[i].sheet(hh+V((.02,.08,.03)),h0+V((-.02,.08,.03)),t,5.0,.14,side=1,k=1.2)   # held by both corners, so HELLO DORIS can be read from outside
            else:TT[i].flag(hh+V((0,.07,-.02)),hh+V((0,.07,.40)),t,6.2,i*1.9,3.0,.05,1,.30)
        b=.10*math.sin(t*5.0);R=((-.44+b,.16,.97),(.44+b,.16,.97));ME.pose(t,0,nod=-.10,dz=.20,rest=R);base=V(ME.P.location);MYD.o.hide_render=False;MYD.sheet(base+V(R[0])+V((0,.10,.0)),base+V(R[1])+V((0,.10,.0)),t,5.0,.18,side=1,k=.86)
        if s==19:tx(-2.9+1.9*(t-36.75));z=sm(r/1.9);fill(FL,(0,6.5,3.4),(0,1.3,2.3),60,2.0,'#ffe0b8');look(L_((.25,7.6,2.05),(.15,7.2,2.08),z),L_((-.30,1.36,2.40),(-.28,1.36,2.40),z),31,None,11)
        else:
            tx(-.6+.62*(t-38.68));z=sm(r/4.0);fill(FL,(2.4,10.6,4.4),(0,6,1.4),190,1.8,'#a8b4ff');fill(F2,(-2.2,3.9,2.6),(0,6,1.6),90,1.0,'#ffb870');fill(F3,(0,6.5,3.4),(0,1.3,2.3),50,2.0,'#ffe0b8');look(L_((.55,10.3,2.15),(.60,10.9,2.25),z),L_((.05,1.36,1.25),(.05,1.36,.30),z),31,None,11)
    return s
FAST=[(0,27.36),(32.36,43.4)]   # 24 fps here, 12 elsewhere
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
