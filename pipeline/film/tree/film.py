import warnings;warnings.filterwarnings('ignore')
exec(open('set16.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=45.0
# 0 hook | 1 last year's | 2 Feb | 3 Easter | 4 July | 5 ghost | 6 four needles | 7 the neighbours | 8 ours is up | 9 her chair | 10 last January | 11 all year | 12 Memopai | 13 ping | 14 she's here | 15 she's staying | 16 the lock | 17 end
CUT=[0,2.62,4.18,5.88,6.86,8.82,9.98,11.68,14.24,16.38,18.20,21.46,26.0,30.36,32.76,34.14,36.36,39.34]
T_BOX,T_NO,T_OUT=.05,1.12,1.72;T_SHAKE=2.95;T_SG=6.98;T_LN=11.12;T_W=(11.95,12.50,13.02,13.46);T_GO=20.32;T_C1,T_C2,T_PING,T_P2=26.12,29.00,31.02,31.50;T_IN=32.80;T_L0,T_L1,T_CLK=36.62,37.95,38.36
BANG=[(.30,.22,'#ff4f9a',39.6,1.2),(.72,.16,'#ffc23a',40.3,1.3),(.45,.30,'#4fc3ff',41.05,1.1),(.20,.14,'#8dff7a',41.7,1.2),(.80,.28,'#ff6a4a',42.3,1.2),(.50,.13,'#ffe9b0',42.9,1.5),(.28,.26,'#c08aff',43.6,1.2)]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
_wk=0;_wi=None;_b0=cv2.cvtColor(cv2.resize(cv2.imread('w_dec4.png'),(600,800),interpolation=cv2.INTER_AREA),4).astype('f4')/255
def bangs(t):   # fireworks painted into the view from the window, for this frame only
    global _wk,_wi
    a=_b0**2.2;tot=np.zeros(3)
    for u,v,c,t0,sz in BANG:
        age=t-t0
        if not 0<=age<1.6:continue
        cc=np.array(lin(c)[:3],'f4');rn=np.random.default_rng(int(u*991+v*77));R_=sz*95*(1-math.exp(-age*3.6));fd=(1-age/1.6)**1.1;cx,cy=(.13+.74*u)*600,(.18+.8*v)*800;q=np.zeros((800,600),'f4')
        for rg_,num in((1,30),(.66,22),(.34,12)):
            for i in range(num):
                an=6.283*i/num+rn.normal()*.05+rg_;rr=R_*rg_*(1+rn.normal()*.06);p=(cx+rr*math.cos(an),cy+rr*math.sin(an)+age*age*12);p0=(cx+rr*.55*math.cos(an),cy+rr*.55*math.sin(an)+age*age*6);cv2.line(q,(int(p0[0]*8),int(p0[1]*8)),(int(p[0]*8),int(p[1]*8)),.8,2,cv2.LINE_AA,3);cv2.circle(q,(int(p[0]*8),int(p[1]*8)),22,1.6,-1,cv2.LINE_AA,3)
        a=a+(q+1.4*cv2.GaussianBlur(q,(0,0),5))[...,None]*cc*fd*3.2+.25*np.exp(-(np.hypot(np.arange(600)[None]-cx,np.arange(800)[:,None]-cy)/(R_+20))**2)[...,None]*cc*fd;tot+=cc*fd*sz
    o=_wi;_wk+=1;_wi=bpy.data.images.new('nw%d'%_wk,600,800,float_buffer=True);_wi.pixels.foreach_set(np.concatenate([a[::-1],np.ones((800,600,1),'f4')],2).astype('f4').reshape(-1));_wi.update()
    next(n for n in OUT['dec4'].data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE').image=_wi
    if o:bpy.data.images.remove(o)
    return tot
ts0=np.random.default_rng(7).uniform(-1.5,3.6,FN);tsS=T_SHAKE+np.random.default_rng(8).exponential(.16,FN);tsY=21.7+3.3*np.random.default_rng(9).random(FN)**1.2;NEVER=np.full(FN,1e6)
def room(dr,out,k,colour=None,lit=2,g=1.0,rad=True):
    use('A');S.view_settings.exposure=.55;dress(dr);outside(out,g);needles(k,colour);litter(lit);tree(RAD,rad);fall(0,NEVER,0);point(P1);point(P2);fill(F2);fill(F3)
    for e in(MAC,XB,NOs,STY,CHM,CHP,STOOL,CASE,*BOOTS):tree(e,False)
    lock(0);shadows([],V((0,-1,-1)));TR.rotation_euler=(0,0,0);TR.location=(0,0,0);tree(STAR,True);tree(POT,True);TRK.hide_render=False;[setattr(o,'scale',(1,1,1)) for o in OUT.values()];[setattr(o,'location',((WX0+WX1)/2,.80,.10)) for o in OUT.values()]
    for e in EARS:e.rotation_euler=(0,0,0)
def light(m):
    if m=='jul':d=sun_(5.2,'#fff0cc',236,40,(.1,-.3,.95),1.0);world('#cfe8ff',.62);fill(FL,(1.6,-3.6,2.2),(0,-.4,.9),42,2.2,'#ffffff')
    if m=='feb':d=sun_(4.0,'#ffd0c8',238,30,(.1,-.3,1.0),1.0);world('#ffd9ea',.62);fill(FL,(1.6,-3.6,2.2),(0,-.4,.9),44,2.2,'#ffeaf2')
    if m=='apr':d=sun_(4.8,'#fff6e0',232,42,(.1,-.3,.95),1.0);world('#e2f2ff',.68);fill(FL,(1.6,-3.6,2.2),(0,-.4,.9),44,2.2,'#ffffff')
    if m=='jan':d=sun_(4.6,'#fff1dc',297,24,(.45,-.1,1.1),1.25,False);world('#e6f0ff',.55);fill(FL,(-1.8,-3.4,2.2),(0,-.4,.9),26,1.6,'#ffffff')
    if m=='oct':d=sun_(1.3,'#ff9a5a',238,16,(.1,-.3,.95),1.0);world('#6a5ab8',.42);fill(FL,(1.4,-3.2,2.4),(0,-.5,.9),30,1.6,'#c9b2ff')
    if m=='night':d=sun_(0);world('#4a5cc0',.30);fill(FL,(1.5,-2.9,2.1),(0,-.5,.8),30,.7,'#ffc98a')
    if m=='lamp':d=sun_(3.0,'#ffc98c',297,15,(.4,0,1),1,False,.02);world('#5a68c8',.34);fill(FL,(-1.6,-3.2,1.9),(0,-.5,.9),9,1.0,'#ffd9a6')
    if m=='warm':d=sun_(3.2,'#ffc27e',297,16,(.4,0,1),1,False,.02);world('#ffc8b0',.30);fill(FL,(1.4,-3.1,2.2),(0,-.5,.8),26,1.2,'#ffdcae')
    return d
_ks={}
def girl(arm,j=0,H=1.12):
    k=(round(arm*12),round(j*12),H)
    if k not in _ks:_ks[k]=kid(H,j,arm,0,'pig')
    return _ks[k]
def big(H,hf,hair,skirt,arms):
    k=(H,hair,skirt,arms)
    if k not in _ks:_ks[k]=stand(H,hf,hair,0,skirt,0,arms,1.10)
    return _ks[k]
def boots(L):
    for w,(x,y,r) in zip(BOOTS,L):tree(w,True);w.location=(x,y,0);w.rotation_euler=(0,0,r)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        room('jul','jul',1900,1200,3,1.35);light('jul');fall(t+1.5,ts0+1.5,420);bx=1.35-.68*OUTC((t-T_BOX)/.55)+1.35*sm((t-T_OUT)/.62)**1.6;tree(XB,True);XB.location=(bx,-1.02,0);XB.rotation_euler=(0,.05*damp(t-.45,6,26)-.04*damp(t-T_NO,7,30),.12)
        a=(t-T_NO)/.26;tree(NOs,a>0)
        if a>0:NOs.location=(.43,-1.32,-.45+1.30*back(a)-1.6*sm((t-2.42)/.2)*0);NOs.scale=(.9,1,.9);NOs.rotation_euler=(0,.13*math.sin((t-T_NO)*17)*math.exp(-(t-T_NO)*1.2)-.05,0)
        TR.rotation_euler=(0,.035*damp(t-T_NO,4,24),0);z=OUTC(t/2.4);look(L_((.50,-3.75,1.22),(.34,-3.42,1.20),z),L_((.20,-.6,1.00),(.20,-.6,1.02),z),35,fs=6)
    elif s==1:
        room('jul','jul',2600 if t<T_SHAKE+.05 else 1200 if t<T_SHAKE+.2 else 400,1200,3,1.35);light('jul');a=t-T_SHAKE;fall(t,tsS);TR.rotation_euler=(.03*damp(a,5,38),.055*damp(a,4.2,42),0);SG.location=(0,-.30-.0,1.16-.035*OUTC(a/.3)*(a>0));SG.rotation_euler=(0,-.20*back(a/.35)*(a>0),0);z=OUTC(r/1.3);look(L_((.22,-2.75,1.28),(.10,-2.35,1.20),z),L_((.0,-.6,1.02),(.0,-.6,.98),z),35,fs=5)
    elif s==2:
        room('feb','feb',30000,20000,1,1.2);light('feb');TR.rotation_euler=(0,.022*damp(r,3,16),0);z=OUTC(r/1.7);look(L_((-.42,-3.55,1.10),(-.20,-3.05,1.12),z),L_((0,-.6,1.02),(0,-.6,1.08),z),35,fs=5);fall(t,CUT[2]+ts0*1.0,160)
    elif s==3:
        room('apr','apr',7600,5200,2,1.25);light('apr');k=back(r/.22)
        for q,sx in zip(EARS,(-1,1)):q.rotation_euler=(0,sx*(.10+.35*math.exp(-r*4)*math.cos(r*19)),0);q.scale=(1,1,max(.05,k))
        look(L_((.40,-3.10,1.30),(.22,-2.72,1.28),e),L_((0,-.6,1.16),(0,-.6,1.24),e),35,fs=5);fall(t,CUT[3]+ts0*.6-.3,200)
    elif s==4:
        room('jul','jul',900,1200,3,1.35);light('jul');a=t-T_SG;y_=1.16+.75*(1-OUTC((a+.10)/.30))+.030*abs(damp(a-.14,8,20))*(a>.14);SG.location=(0,-.30,y_);SG.rotation_euler=(0,.10*damp(a-.10,5,22),0);TR.rotation_euler=(0,.012*damp(a-.14,5,24),0);z=OUTC(r/1.8);look(L_((-.40,-2.55,.92),(-.15,-2.25,.98),z),L_((-.05,-.6,.90),(-.03,-.6,.92),z),35,fs=4.5);fall(t,CUT[4]+ts0*.8,260)
    elif s==5:
        room('oct','oct',0,0,3,1.0);light('oct');needles(0);point(P1,(-.33,-1.16,.13),4.5,'#ffae3a');fill(F2,(-.9,-2.4,.4),(0,-.6,.9),9,.4,'#ff9a4a');TR.rotation_euler=(0,.03*math.sin(r*7),.05*math.sin(r*4));PMK.location=(-.33,-.60,0);z=OUTC(r/1.1);look(L_((.16,-3.75,.72),(.05,-3.38,.86),z),L_((-.03,-.6,.97),(-.05,-.6,.96),z),35,fs=6)
    elif s==6:
        room(None,'oct',0,0,3,1.0);light('oct');needles(0);tree(TR,False);tree(POT,False);world('#8a78d8',.45);tree(MAC,True);fill(F2,(-.1,-1.9,1.9),tuple(MO),7,.35,'#ffd9a0');fill(F3,(.8,-.75,1.5),tuple(MO),3,.3,'#ff9a5a')
        a=max(0,t-T_LN);LN[0].location=MO+V((.018+.02*a,-.006,.066-.5*3.0*a*a));LN[0].rotation_euler=(0,.5+a*9,0);LN[0].children[0].hide_render=a>.45;z=OUTC(r/1.7);look(L_((.27,-1.42,1.275),(.29,-1.345,1.262),z),tuple(MO+V((.0,0,.012))),35,fs=2.8)
    elif s==7:
        k=sum(t>=q for q in T_W);room(None,'dec%d'%k,60,0,3,1.7);light('night');world('#5a6cd0',.42);[setattr(o,'scale',(.52,1,.52)) for o in OUT.values()];[setattr(o,'location',((WX0+WX1)/2-.10,.45,.70)) for o in OUT.values()];fill(FL,(1.6,-2.4,2.0),(.05,-.6,.9),20,.6,'#ffc890');fill(F2,(-1.05,.35,1.5),(-.4,-1.6,.9),10+7*k,.8,'#ffc27a');look(L_((-.36,-3.15,1.30),(-.38,-2.90,1.32),e),L_((-.52,-.2,1.36),(-.54,-.2,1.37),e),35,fs=8)
    elif s==8:
        room(None,'dec4',60,0,3,1.3,False);dl=light('lamp');a=r>.62;hp=.05*abs(math.sin((r-.62)*9))*(r>.62)*(r<1.35);shadows([(big(1.12,.183,'pigs',1,2 if a else 1),.92,1,hp)],dl);point(P2,(0,-.95,1.9),3,'#ffd9a0');look(L_((.36,-3.35,1.10),(.40,-3.0,1.10),e),L_((.40,-.5,.92),(.42,-.5,.94),e),35,fs=8)
    elif s==9:
        room(None,'dec4',60,0,3,1.2,False);light('night');sun_(0);world('#5468cc',.55);fill(FL,(.1,-1.9,2.1),(.40,-1.0,.35),34,.35,'#ffcf94');tree(CHM,True);CHM.location=(.40,-1.02,0);CHM.rotation_euler=(0,0,-.12);tree(CHP,True);CHP.location=(-.10,-1.22,0);CHP.rotation_euler=(0,0,.42);boots([(-.36,-1.35,-.4),(-.27,-1.40,.5)]);z=u;look(L_((.34,-2.85,.86),(.38,-2.45,.76),z),L_((.24,-.9,.44),(.30,-.9,.44),z),35,fs=5)
    elif s==10:
        room('xmas','jan',M,60000,0,1.25,False);dl=light('jan');g_=OUTC((t-T_GO)/1.0);q=sm((t-T_GO)/1.1);w=.12+.75*(t>T_GO)*(.75+.25*math.sin((t-T_GO)*16))*OUTC((t-T_GO)/.25)
        shadows([(big(1.60,.146,'bob',0,2),1.18+1.1*q,1,.012*abs(math.sin(q*14))),(big(1.12,.183,'pigs',1,2),.60,-1,.0) if t<T_GO else (girl(.45+.25*math.sin((t-T_GO)*15),.42),.70,1,-.035)],dl);tree(CASE,True);CASE.location=(.98+1.4*q,-.75,0);CASE.rotation_euler=(0,.10*sm((t-T_GO)/.2),.1);look(L_((.50,-3.70,1.12),(.52,-3.42,1.10),u),L_((.56,-.5,.99),(.58,-.5,.98),u),35,fs=8)
    elif s==11:
        g=min(1,max(0,(t-21.75)/3.1));k=60 if g>=1 else M*(60/M)**(g**1.15);m=min(5,int((t-21.46)/ .72));o=('jan','feb','apr','jul','oct','dec4')[m];room(None,o,k,None,min(3,int(g*4)),1.25);p=((t-21.46)/.72)%1
        if m<5:sun_(4.6,('#fff1dc','#ffd8d0','#fff6e0','#fff0cc','#ffb070')[m],205+66*p,30+14*math.sin(pi*p),(.1,-.3,.95),1.0);world(('#e6f0ff','#ffdfea','#e2f2ff','#cfe8ff','#ffd0b8')[m],.58);fill(FL,(1.6,-3.6,2.2),(0,-.4,.9),40,2.2,'#ffffff')
        else:light('night');fill(FL,(1.5,-2.9,2.1),(0,-.5,.8),44,.7,'#ffc98a')
        fall(t,tsY);TR.rotation_euler=(0,.008*math.sin(t*9),0);look(L_((-.24,-3.85,1.30),(-.24,-3.60,1.28),e),(-.24,-.6,1.14),35,fs=8)
    elif s in(12,13):
        use('P');S.view_settings.exposure=.55;tree(PH2,False);point(P1);point(P2);fill(F2);fill(F3);d=sun_(2.8,'#ffcf96',222,40,(20,0,0),.35,True,.03);world('#c9b8ff',.50);fill(FL,(20.4,.4,.7),(20,0,0),2.4,.3,'#ffe0b0')
        if s==12:
            show(SC_,'c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'c0');b=0<=t-T_C2<.12;PH.location=(math.sin(t*130)*.0006*b,0,0);PH.rotation_euler=(0,0,0);z=sm((t-26.2)/1.6);z2=sm((t-T_C2+.1)/.5);h=.285-.055*z+.015*z2;at=V((20,.020+.018*z-.010*z2,0))
        else:
            q=back((t-T_P2)/.35) if t>T_P2 else 0;show(SC_,'a1' if t>=T_PING else 'a0');b=(0<=t-T_PING<.40);PH.location=(-.0435*q+math.sin(t*140)*.0013*b,.0,0);PH.rotation_euler=(0,0,.05*q+math.sin(t*120)*.008*b);tree(PH2,q>0);b2=0<=t-T_P2-.18<.40
            if q>0:show(SC2,'m1' if t>=T_P2+.18 else 'm0');tree_=[o for o in PH2.children if o not in SC2.values()];[setattr(o,'hide_render',False) for o in tree_];SC2[None].hide_render=False;PH2.location=(.0485+.16*(1-q)+math.sin(t*140)*.0013*b2,-.012,0);PH2.rotation_euler=(0,0,-.06)
            h=.300-.022*OUTC((t-T_PING)/.2)+.160*OUTC((t-T_P2)/.4)*1.12;at=V((20,.018,0))
        co.location=at+V((0,0,h));co.rotation_euler=(0,0,.05*(1-sm((t-26)/4)) if s==12 else 0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    elif s==14:
        room('new','dec4',0,0,3,1.5,False);dl=light('warm');j=lambda a:abs(math.sin(a*8.5));q=OUTC(r/.42);shadows([(big(1.60,.146,'bob',0,2),1.95-.84*q,1,.022*abs(math.sin(max(0,r-.62)*10))),(big(1.12,.183,'pigs',1,2),.42+.27*sm((r-.10)/.40),-1,.055*abs(math.sin(max(0,r-.5)*10)))],dl);tree(CASE,True);CASE.location=(2.0-1.02*q,-.75,0);CASE.rotation_euler=(0,.12*(1-q)-.05*damp(r-.40,7,22),.1);look(L_((.50,-3.70,1.12),(.52,-3.36,1.06),e),L_((.56,-.5,.99),(.57,-.5,.95),e),35,fs=8);point(P2,(.0,-1.15,1.2),2.5,'#ffd08a')
    elif s==15:
        room('new','dec4',0,0,3,1.5,False);light('warm');sun_(0);world('#ffb9a0',.30);fill(FL,(.1,-2.3,2.2),(.3,-1.0,.35),30,.6,'#ffd8a0');point(P2,(.0,-1.10,.95),4,'#ffcf7a');tree(CHM,True);CHM.location=(.40,-1.02,0);CHM.rotation_euler=(0,0,-.12);tree(HAT,False);tree(CHP,True);CHP.location=(-.30,-1.10,0);CHP.rotation_euler=(0,0,.22);tree(STOOL,True);STOOL.location=(.05,-1.28,0);boots([(.29,-1.42,-.18),(.42,-1.45,.15),(.12,-1.50,.25),(.0,-1.55,-.2)][2:]+[(.50,-1.46,-.12),(.66,-1.42,.22)]) if False else boots([(-.33,-1.44,-.25),(-.23,-1.48,.15),(.36,-1.44,-.12),(.51,-1.41,.22)]);z=OUTC(r/2.2);look(L_((.10,-3.05,1.05),(.10,-3.55,1.20),z),L_((.10,-1.0,.42),(.10,-.8,.72),z),35,fs=5)
    elif s==16:
        room('new','dec4',0,0,3,1.5);light('warm');sun_(0);world('#ffb9a0',.32);fill(FL,(-.4,-2.4,1.7),(.2,-.6,.35),24,.5,'#ffe0b0');point(P2,(.2,-1.2,.9),2.5,'#ffcf7a');k=sm((t-T_L0)/(T_L1-T_L0));lock(k if t>=T_L0 else 0,OUTC((t-T_CLK)/.05));b=damp(t-T_CLK,9,60);PAD.rotation_euler=(0,.10*b+.06*math.sin(t*14)*(t<T_CLK),0);TR.rotation_euler=(0,.010*b,0);pi_=OUTC((t-T_L1-.02)/.22);PAD.location=PADP+V((.0,-.35*(1-pi_),-.25*(1-pi_)));z=sm((t-T_L1+.10)/.5);look(L_((.40,-2.35,.72),(.36,-1.85,.52),z),L_((.28,-.5,.40),(.30,-.6,.37),z),35,fs=6)
    else:
        room('new','dec4',0,0,3,1.7);c=bangs(t);light('night');world('#5a62c8',.34);fill(FL,(1.6,-3.4,2.3),(0,-.5,.7),46,1.0,'#ffcf98');mx=max(c.max(),1e-6);fill(F2,(-1.05,-.15,1.9),(.2,-2.4,.4),float(1+34*min(1.4,mx)),.8);F2.data.color=tuple(c/mx) if mx>1e-4 else (1,1,1);point(P2,(.3,-1.5,1.6),2,'#ffcf7a');lock(1,1);a=t-39.72;tree(STY,bool(a>0));STY.location=(0,-.475,.93+.55*(1-OUTC(a/.20))+.02*abs(damp(a-.18,7,18))*(a>.18));STY.rotation_euler=(.05,.06*damp(a-.15,3.2,12),0)
        tree(CHM,True);CHM.location=(.62,-1.22,0);CHM.rotation_euler=(0,0,-.35);tree(HAT,False);tree(CHP,True);CHP.location=(-.58,-1.22,0);CHP.rotation_euler=(0,0,.42)
        z=sm(r/1.5);look(L_((.20,-3.05,1.02),(.05,-4.55,1.05),z),L_((.05,-.6,.78),(.0,-.6,.34),z),35,fs=8)
    return s
def fast(t):return t<4.18 or 5.88<=t<7.7 or T_LN<=t<11.6 or 14.7<=t<15.3 or T_GO-.05<=t<21.46 or 21.7<=t<24.95 or T_PING-.05<=t<31.45 or T_P2-.05<=t<32.15 or 32.76<=t<34.14 or 36.55<=t<38.7 or 39.34<=t<43.9 or any(c-.05<=t<c+.12 for c in(*T_W,T_C1,T_C2))
SWT=CUT[1:]+list(T_W)+[T_C1,T_C2,T_PING,21.46+.72,21.46+1.44,21.46+2.16,21.46+2.88,21.46+3.6]
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=648,1152
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',324,576,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.043 for c in SWT) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
