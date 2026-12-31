import sys,os
exec(open(os.environ.get('SET','set17.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=5
FPS=24;LEN=45.4
# 0 hook | 1 tin goes in | 2 letters | 3 lid | 4 earth and grass | 5 holes | 6 fork | 7 pipe | 8 Gerald | 9 mole moves | 10 tin! | 11 opens | 12 map | 13 new tin | 14 chat | 15 ping | 16 one hole | 17 letter | 18 end
CUT=[0,4.45,6.85,9.15,11.10,14.00,15.02,16.45,17.35,19.52,21.12,23.30,25.45,27.98,30.45,34.18,35.98,37.22,40.05]
T_L1,T_L2,T_LID=7.30,8.05,9.42;T_HIT=22.30;T_OP,T_UNF=23.62,24.42;T_NEW=28.30;T_C1,T_C2,T_PING=30.88,32.90,35.30
T_POPS=(14.02,14.32,14.62);T_LGT=20.05;T_LET=37.55;T_POP=43.12;THR=(.25,1.05,1.85,2.65,3.45,4.25)
def L_(a,b,u):return V(a).lerp(V(b),u)
L2=lambda a,b,u:a+(b-a)*u
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def top(at,h,yaw=0,tilt=0,fs=8,lens=50):
    at=V(at);d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,yaw)).to_quaternion();co.rotation_euler=q.to_euler();cam.lens=lens;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
_last={}
def garden(sea,holes,heaps=1,tin='old',pits=(),t=0):
    use('A');off()
    for k,q in SKY.items():q.hide_render=k!={'jan':'jan','mar':'mar','oct':'oct','dawn':'dawn','new':'dawn'}[sea]
    g={'jan':'fro','mar':'grn','oct':'oct','dawn':'fro','new':'grn'}[sea];PITS[:]=pits
    key=(tuple(round(float(x),4) for h in holes for x in h[1]),)
    Y_=carve([h[0] for h in holes]+[(room(),.55)]);ed=Y_[0]*0+np.maximum(Y_[2]-.02,0);dynmesh(LAWN,lawnco(ed));LAWN.data.materials[0]=GRD[g];stones(Y_)
    for k,o in GRS.items():
        o.hide_render=k!=g
        if k==g:o.data.attributes['position'].data.foreach_set('vector',bladeco(ed).reshape(-1).astype('f4'));o.data.update_tag()
    GRR.data.attributes['position'].data.foreach_set('vector',rootco(Y_).reshape(-1).astype('f4'));GRR.data.update_tag()
    for k,e in TL.items():tree(e,(k=='grn' and sea in('mar','new')) or (k=='oct' and sea=='oct'))
    tree(APP,sea=='oct');tree(FLV,sea=='oct');tree(SNC,sea in('jan','dawn'))
    for i,h in enumerate(HEAPS):tree(h,heaps>i)
    for h in SPO:tree(h,False)
    tree(TO,tin=='old');tree(TN,tin=='new');tree(LMH,False);tree(CHR,sea!='dawn' and sea!='new');water(0,(0,0,0),False);clods(0,(0,0,0),(99,));tree(T_,True);tree(DAI,False);tree(FRK,True);tree(GER,True);worm(t);WRM.hide_render=False
    if sea=='jan':sun_(3.6,'#ffe6c4',236,33,.03);world('#a9c8f0',.62);fill(FL,(1.5,-5,-.2),(0,0,-1.4),150,3,'#ffe9d2')
    if sea=='mar':sun_(3.4,'#fff2dc',232,42,.05);world('#bcd2ea',.66);fill(FL,(1.5,-5,-.2),(0,0,-1.4),140,3,'#ffeeda')
    if sea=='oct':sun_(4.0,'#ffdcac',236,32,.03);world('#e6ebf4',.58);fill(FL,(1.5,-5,-.2),(0,0,-1.4),150,3,'#fff0dc')
    if sea in('dawn','new'):sun_(3.5,'#ffd2a0',238,24,.03);world('#a8c4f4',.62);fill(FL,(1.5,-5,-.2),(0,0,-1.4),150,3,'#ffe2c4')
def home(on=1,mol=1,case=None,wave=0,look_=0):
    tree(HOM,True);tree(MOL,mol>0);point(P1,(MOLE[0]+.22,.12,MOLE[1]-.02),7.0*on,'#ffb45c');B_(SHD,'Emission Color').default_value=lin('#ffb84a');B_(SHD,'Emission Strength').default_value=4.5*on;fill(F2,(MOLE[0],-.9,MOLE[1]+.25),(MOLE[0],.2,MOLE[1]-.1),5.0*on+1.2,.5,'#ffd9a8');MOL.location=(.035,-.02,.0);MOL.scale=(1.12,)*3;MOL.rotation_euler=(0,0,0);tree(CSE,case is not None)
    if case is not None:CSE.location=case
    for s_,e in MHA.items():e.rotation_euler=(-.35-.4*wave*(s_>0),.2*s_,0);e.location.z=.135+.02*wave*(s_>0)
JANH=lambda k=(1,1,1):[((shaft(-.10,.95,.33,k[0]),.62),(1,k[0])),((shaft(.40,.55,.17,k[1]),.45),(2,k[1])),((shaft(-.72,.62,.19,k[2]),.50),(3,k[2]))]
MARH=lambda:[((shaft(-.10,1.16,.33),.62),(4,)),((shaft(.42,.75,.19),.45),(2,)),((shaft(-.72,.62,.19),.50),(3,))]
OCTH=lambda k=1:[((shaft(.14,1.92,.31),.62),(5,)),((cap2(.20,-1.64,.20+.42*k,-1.62,.20),.50),(6,k)),((shaft(-.72,.80,.19),.50),(3,)),((shaft(-1.02+3.0,.6,.19),.50),(7,))]
ONEH=lambda:[((rbx(TX,-.66,.62,1.92,.10),.55),(8,))]
def patch(kind,hole=1,g=None):
    use('T');off();z,_=pitz(hole);dynmesh(PAT,np.stack([QX,QY,z],-1));g=g or {'2016':'fro','oct':'oct','now':'fro'}[kind]
    for k,o in TGR.items():o.hide_render=k!=g
    TNG.hide_render=True;FILL.hide_render=True;tree(GMT,False);tree(SPT,False);tree(OLV,kind=='oct')
    for e in(OT,RT,NT,MPO,LTO):tree(e,False)
    E1.hide_render=E2.hide_render=True
    if kind=='2016':sun_(3.8,'#fff0da',225,42,.03);world('#b9d2f4',.62);fill(FL,(.5,-.7,.9),(0,0,0),5,.6,'#fff2e0')
    if kind=='oct':sun_(4.2,'#ffe0b4',222,40,.03);world('#eef0f4',.60);fill(FL,(.5,-.7,.9),(0,0,0),5,.6,'#ffe9cc')
    if kind=='now':sun_(4.3,'#ffdcb0',228,34,.03);world('#b4ccf6',.62);fill(FL,(.5,-.7,.9),(0,0,0),5,.6,'#ffe6cc')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        garden('jan',JANH(),25,t=t);tree(SPO[0],True);tree(SPO[1],True);home(1,1,None,.5+.5*math.sin(t*5) if t>2.6 else 0);c=((t+.42)/.80)%1;dig(-.10,-.95,c)
        clods(t,(.04,1.86,.15),(-.02,.50),(.40,.5,.85),380) if t<1.15 else clods(t+.02,(-.55,.22,.55),THR);a=sm((t-1.12)/1.55);b=sm((t-2.9)/1.5);p=L_(L_((.02,.80-.12*min(t,1.12),1.12),(.0,-5.15,.38),a)+V((0,0,.55*math.sin(pi*a))),(.12,-4.35,-.15),b);q=L_(L_((.03,2.75,-.02),(-.02,0,-.88),a),(.10,0,-1.08),b);look(p,q,L2(28,35,a),fs=11);tree(CHR,t>1.12);tree(T_,t>1.15);p_=back((t+.02)/.30)+.45*back((t-.50)/.25)*(t>.5);tree(LMH,True);LMH.location=(.02,1.86,0);LMH.scale=(1.35*p_,1.35*p_,1.45*p_)
    elif s in(1,2,3,4):
        patch('2016',1,'grn');k=OUTC(r/1.0) if s==1 else 1;tree(OT,True);OT.location=(0,.0,-.170+.30*(1-k));OT.rotation_euler=(.10*(1-k),0,.12*(1-k));OTL.location=(0,0,.105);OTL.rotation_euler=(0,0,0)
        if s==1:
            tree(OTL,False);tree(GMT,True);w=sm((r-1.15)/.6);GMT.location=(.185+.30*w,-.055-.18*w,-.045+.30*(1-k)+.25*w);GMT.rotation_euler=V((.62,-.62,.62)).to_track_quat('-Z','Y').to_euler();z=OUTC(r/2.4);v=L_((.04,-.66,1.10),(.02,-.46,1.04),z);look(V((20,0,0))+v,(20.0,-.01,-.04),40,fs=8)
        if s==2:
            tree(OTL,False);z=u;
            for E_,T0,x,y,a in((E1,T_L1,-.045,.035,.16),(E2,T_L2,.035,-.035,-.13)):
                q=(t-T0)/.42;E_.hide_render=q<=-.3
                if q>-.3:k=OUTC((q+.3)/1.3);E_.location=(x+.10*(1-k),y-.30*(1-k),-.155+(.004 if E_ is E2 else 0)+.36*(1-k)**1.0);E_.rotation_euler=(.8*(1-k),.3*(1-k),a+.9*(1-k))
            top((20,-.01,-.05),1.08-.06*u,.04-.05*u,.05)
        if s==3:
            for E_,x,y,a in((E1,-.045,.035,.16),(E2,.035,-.035,-.13)):E_.hide_render=False;E_.location=(x,y,-.155);E_.rotation_euler=(0,0,a)
            k=min(1,max(0,(t-T_LID+.22)/.22))**2;OTL.location=(0,0,.105+.34*(1-k));OTL.rotation_euler=(.35*(1-k),.15*(1-k),.3*(1-k));b=boing(t-T_LID,10,60)*(t>T_LID);top((20,-.012,-.05),.98-.08*OUTC(r/1.9)+.004*b,-.05+.03*u,.04)
        if s==4:
            f=sm((r-.10)/.75);FILL.hide_render=False;fillup(f*1.0,.030*sm((r-1.1)/1.0));g=OUTC((r-1.05)/1.25);TNG.hide_render=g<=0
            if g>0:TNG.data.attributes['position'].data.foreach_set('vector',newgrass(max(.02,g)).reshape(-1).astype('f4'));TNG.data.update_tag()
            pt_=r-.88;tree(SPT,.55<r<1.25)
            if .55<r<1.25:h=.10*abs(math.cos((r-.55)/.7*3*pi/1.0))*1.0+.02+.5*sm((r-1.10)/.15);SPT.location=(.0,-.10,.02+h);SPT.rotation_euler=(-1.32,0,.15)
            if f>=1 and g>=1:tree(OT,False)
            sun_(3.8,'#fff0da',225-30*g,42,.03);top((20,0,0),1.04+.08*u,-.04,.05)
    elif s==5:
        k=[back((t-q)/.26) if t>q else 0 for q in T_POPS];garden('jan',JANH((k[0],k[1],k[2])),0);[tree(HEAPS[i],t>14.0+.035*i) for i in range(25)];home(1,1,None,1);tree(SPO[0],k[2]>.5);tree(SPO[1],k[1]>.5);tom(-.10,-.95*k[0] if k[0]<1 else -.95,.0,(.34,.16,-.90),(-.02,0,1),nod=-.05,y=.24);look(L_((.0,-5.6,.62),(.0,-5.3,.5),e),(-.02,0,-.72),35,fs=11)
    elif s==6:
        garden('mar',MARH(),15,t=t);home(1);tree(SPO[0],True);tree(SPO[2],False);w=sm((r-.12)/.42);tree(FRK,True);FRK.location=(-.72,.16+.0*w,-.40);FRK.rotation_euler=(.12,2.35*0+pi-.35+.25*w+.10*boing(r-.55,5,20)*(r>.55),0);FRK.scale=(2.6,)*3
        tree(T_,False);tree(MIT[1],True);clods(t,(-.72,.1,-.35),(15.15,),(.35,.7,.35),70);BDY.location=(-.72,.24,-.24);BDY.rotation_euler=(0,0,0);T_.location=(0,0,0);tree(MIT[1],False)
        fill(F2,(-.5,-1.2,.2),(-.72,.2,-.4),9,.5,'#fff2e2');look(L_((-.52,-1.42,.06),(-.60,-1.18,-.10),OUTC(r/1.4)),(-.72,.10,-.33),35,fs=8)
    elif s==7:
        garden('mar',MARH(),15,t=t);home(1,1,None,1);tree(SPO[0],True);tree(SPO[1],True);k=max(0,r-.10);water(k,(-.36,.26,-.98),k>0);tom(-.02,-1.16,-.30*back(k/.25),(.36,.16,-.86),(-.04,-.02,1),nod=-.35*back(k/.25),y=.30);look(L_((-.05,-5.0,.62),(-.05,-4.6,.72),OUTC(r/.8)),(-.10,0,-.10),35,fs=11)
    elif s==8:
        garden('mar',MARH(),15,t=t);home(1);tree(T_,False);
        k=min(1,max(0,(r-.05)/.16));z0=-.40+.55*(1-k**2)+.55*sm((t-18.75)/.5);tree(SPD,True);BDY.location=(0,0,0);BDY.rotation_euler=(0,0,0);T_.location=(0,0,0);SPD.location=(GX+.15,-.08,z0);SPD.rotation_euler=(-.02+.03*boing(r-.21,8,55)*(r>.21),.05,0)
        q=back((t-18.95)/.35);DAI.location=(GX+.10,.02,.02);DAI.scale=(max(.001,q)*1.6,)*3;tree(DAI,q>.01);fill(F2,(GX+.4,-2.0,.3),(GX,.1,-.3),16,.6,'#fff2e2');look(L_((GX+.22,-2.15,.22),(GX+.10,-1.92,.10),OUTC(r/2.0)),(GX+.04,.08,-.19),35,fs=9)
    elif s==9:
        garden('mar',MARH(),15,t=t);on=0 if t>=T_LGT else 1;m=(t-T_LGT-.05)/1.05;go=sm(m) if m>0 else 0
        P_=[(.05,-.10),(-.16,-.08),(-.36,.03),(-.58,.14),(-.80,.24)];x_=np.interp(go,np.linspace(0,1,5),[p[0] for p in P_]);z_=np.interp(go,np.linspace(0,1,5),[0,.0,.12,.32,.45]);home(on,1,(x_-.18*(1 if go>0 else 0)+.0,-.10,z_+.012*abs(math.sin(go*20))));CSE.location=(x_-.02,-.13,z_);CSE.rotation_euler=(0,.30*math.sin(go*18)*(0<go<1),0);MOL.location=(x_+.10,-.0,z_+.008*abs(math.sin(go*20)));MOL.rotation_euler=(0,0,-1.9*sm((t-T_LGT+.30)/.35))
        if not on:fill(F2,(MOLE[0]-.2,-1.0,MOLE[1]+.5),(MOLE[0]-.1,.2,MOLE[1]-.1),7,.5,'#a9c4ff')
        g_=sm((r-.6)/.9);look(L_((MOLE[0]-.02,-1.75,MOLE[1]+.12),(MOLE[0]-.34,-1.75,MOLE[1]+.18),g_),L_((MOLE[0]-.03,.1,MOLE[1]-.03),(MOLE[0]-.36,.1,MOLE[1]+.05),g_),35,fs=8)
    elif s==10:
        a=OUTC((t-T_HIT)/.3) if t>T_HIT else 0;garden('oct',OCTH(1),15,t=t);falling(t);home(0,0);tree(SPO[1],False);tree(SPO[3],True);tree(SPO[0],True)
        c=min(1,(t-CUT[10])/(T_HIT-CUT[10]));k=c**2 if c<1 else 1;w=.35*math.cos(min(1,c)*2*pi)+.35;sh=.05*boing(t-T_HIT,7,60)*(t>T_HIT)
        tom(-.02,-1.93,.40-.16*a,(TX-.225-.20*(1-k)*(c<1)-.03*a+.03*sh,-.03,TZ+.02+.10*(1-k)),(-.72,.02,.70),turn=-1.05,nod=.34-.4*a,y=.30,knee=.12,world_=True);z=OUTC((t-T_HIT)/.45);look(L_((.10,-5.0,.05),(.32,-2.75,-1.25),z),L_((.10,0,-.95),(.38,0,-1.42),z),35,fs=11)
        fill(F2,(.7,-1.6,-1.0),(TX,0,TZ),4+7*a,.6,'#fff6e8')
    elif s in(11,12):
        patch('oct');tree(RT,True);RT.location=(0,0,-.170);RT.rotation_euler=(0,0,0);k=OUTC((t-T_OP)/.4);RTL.location=(.0+.50*k,.10*k,.105+.16*k);RTL.rotation_euler=(0,.9*k,.4*k);tree(RTL,k<.98)
        E1.hide_render=E2.hide_render=False;E1.location=(-.055,.045,-.155);E1.rotation_euler=(0,0,.22);E2.location=(.06,.03,-.152);E2.rotation_euler=(0,0,-.2);tree(MPO,k>0)
        if s==11:
            q=sm((t-T_UNF)/.75);up=sm((t-T_UNF+.10)/.6);mapfold(q,.4);tree(MPO,True);MPO.location=(0,-.0+.055*(1-q)-.01*q,-.150+.24*up);MPO.rotation_euler=(0,0,-.06*(1-up));MPO.scale=(1+.35*up,)*3;top((20,0,-.03),1.04-.14*sm(r/2),.03,.05)
        else:
            mapfold(1,.35);MPO.location=(0,-.01,.09);MPO.scale=(1.35,)*3;z=OUTC(r/.55);v=sm((r-.6)/1.9);top(L_((20,-.012,.09),(20+.012,-.030,.09),v),.90-.05*z-.05*v,-.02,.03,fs=11)
    elif s==13:
        patch('oct',1,'oct');tree(NT,True);k=min(1,max(0,(t-T_NEW+.26)/.26))**2;NT.location=(0,0,-.170+.42*(1-k));NT.rotation_euler=(.18*(1-k),-.1*(1-k),.30*(1-k));f_=sm((r-1.35)/.85);FILL.hide_render=f_<=0;fillup(f_);b=boing(t-T_NEW,10,60)*(t>T_NEW);NTL.location=(0,0,.105);top((20,-.005,-.05),1.03-.08*OUTC(r/1.2)+.004*b,.04-.03*u,.05)
    elif s==14:
        use('P');off();tree(GRP,True);tree(PH2,False);QLT.hide_render=True;tree(M1,False);tree(M2,False);show(SC,'c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'c0');sun_(3.4,'#ffdca8',224,42,.05);world('#ffe9d0',.55);b=0<=t-T_C2<.12;PH.location=(math.sin(t*130)*.0006*b,0,0);PH.rotation_euler=(0,0,0);top((40,.016,0),.300-.030*OUTC(r/3.5),0,.06)
    elif s==15:
        use('P');off();tree(GRP,False);tree(PH2,True);QLT.hide_render=False;tree(M1,True);tree(M2,True);k='l1' if t>=T_PING else 'l0';show(SC,k);show(SC2,k);sun_(3.3,'#ffd9b0',230,38,.05);world('#dfe4ff',.58);b=0<=t-T_PING<.5
        PH.location=(-.043+math.sin(t*140)*.0012*b,-.018,0);PH2.location=(.047+math.sin(t*151)*.0012*b,.016,0);PH.rotation_euler=(0,0,.05+math.sin(t*120)*.008*b);PH2.rotation_euler=(0,0,-.06+math.sin(t*131)*.008*b);top((40,.010,0),.615-.035*OUTC((t-T_PING)/.25)-.012*u,0,.05)
    elif s==16:
        garden('dawn',ONEH(),0,'new');home(1,1);tree(LMH,False);tom(-.28,0,.0,(.33,.16,-.90),(-.03,0,1),nod=.10,y=.55,turn=-.25);tree(SPO[2],False);z=OUTC((t-36.72)/.22);TN.location=(TX,.18,TZ-.02);TN.rotation_euler=(.75,0,0);fill(F2,(.9,-1.8,-.6),(TX,.1,TZ),34,.4,'#fff2dc');look(L_((.04,-5.2,.62),(.13,-4.6,.48),z),L_((.04,0,-.62),(.13,0,-.62),z),35,fs=11)
    elif s==17:
        patch('now');tree(NT,True);NT.location=(0,0,-.170);NT.rotation_euler=(0,0,0);k=OUTC((r-.02)/.35);tree(NTL,k<.98);NTL.location=(-.45*k,.15*k,.105+.18*k);NTL.rotation_euler=(0,-.9*k,-.4*k);q=sm((t-T_LET)/.65);up=sm((t-T_LET+.05)/.55);letfold(q,.45);tree(LTO,True);LTO.location=(0,.055*(1-q)-.01*q,-.150+.25*up);LTO.scale=(1+.35*up,)*3;LTO.rotation_euler=(0,0,.05*(1-up));z=sm((t-T_LET-.2)/.7);top(L_((20,0,-.03),(20,-.004,.10),z),1.02-.19*z-.02*u,-.03+.02*u,.05-.02*z)
    else:
        garden('new',[],0,'new',t=t);home(1,1,(.36,-.14,0),.5+.5*math.sin(t*4));tree(CSE,True);tree(T_,False);tree(TN,False);tree(GER,True);p=back((t-T_POP)/.32) if t>T_POP else 0;tree(LMH,p>0);LMH.location=(-.02,.30,0);LMH.scale=(max(.01,p*2.0),max(.01,p*1.6),max(.01,p*2.6));clods(t,(-.02,.25,.25),(T_POP,),(.35,.35,.45),90);z=sm((r-1.0)/1.15);v=OUTC(r/1.0);look(L_(L_((MOLE[0]+.05,-2.35,MOLE[1]+.10),(MOLE[0]+.05,-2.10,MOLE[1]+.10),v),(-.30,-5.30,-.75),z),L_((MOLE[0]+.05,0,MOLE[1]-.12),(-.30,0,-1.50),z),35,fs=11);MOL.scale=(1.3,)*3
    return s
def fast(t):return t<4.45 or 4.45<=t<5.7 or 7.05<=t<8.5 or 9.15<=t<9.7 or 11.1<=t<12.4 or 14.0<=t<14.95 or 16.45<=t<17.75 or 18.8<=t<19.3 or 20.2<=t<22.9 or 23.6<=t<24.0 or 24.4<=t<25.3 or 27.98<=t<28.6 or 29.3<=t<29.9 or T_PING-.05<=t<35.85 or 36.7<=t<37.0 or 37.22<=t<38.3 or 41.0<=t<42.2 or T_POP-.05<=t<T_POP+.6 or any(c-.05<=t<c+.18 for c in(T_C1,T_C2))
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='proj':
        from bpy_extras.object_utils import world_to_camera_view as wv_;S.render.resolution_x,S.render.resolution_y=W_,H_;R={}
        for i in list(range(int(2.4*FPS),int(4.5*FPS)))+list(range(int(14*FPS),int(15.1*FPS))):
            pose(i/FPS);bpy.context.view_layer.update();p=wv_(S,co,V((TX,-.05,TZ)));R[i]=(p.x*1080,(1-p.y)*1920)
        json.dump(R,open('proj.json','w'))
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]):continue
            if i%2 and not fast(t) and not any(abs(t-c)<.06 for c in CUT[1:]):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
