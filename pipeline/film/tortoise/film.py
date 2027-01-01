import os;exec(open(os.environ.get("SET","set.py")).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.85;S.cycles.transparent_max_bounces=18;S.cycles.max_bounces=4;S.cycles.diffuse_bounces=1;S.cycles.denoising_quality='BALANCED'
for _m in bpy.data.materials:
    if _m.use_nodes:
        for _n in _m.node_tree.nodes:
            if _n.type=='BSDF_PRINCIPLED':_n.inputs['Subsurface Weight'].default_value=0
FPS=24;LEN=47.8
# 0 hook | 1 butter, Clive, beans | 2 not food | 3 asleep | 4 shut fridge, zzz | 5 six fridges | 6 five degrees | 7 dark, a hand | 8 her note | 9 lettuce | 10 you! you! | 11 butter | 12 up the cucumber | 13 he looks at us | 14 the note again | 15 dark | 16 chat | 17 ping | 18 bath | 19 back in | 20 is it March yet
CUT=[0,1.50,3.12,4.50,6.40,7.55,9.84,10.52,12.34,14.68,16.82,18.95,21.05,22.72,25.15,27.28,29.90,36.20,36.82,38.96,41.90]
T_R0,T_R1,T_PING=34.95,35.42,36.34;SUB=[31.55,37.95,37.88]
TYP=[(29.90,0),(31.80,5),(32.10,10),(32.42,16),(32.74,22),(33.06,28),(33.40,34),(33.74,40),(34.08,46),(34.42,50)]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
WARM='#ffe2bc'
HANDS=(HME,HIM,HGR)
t_=0
def base(light=1,room=1,door=-1.78,moved=0,cuke=0,butter=0):
    use('A');day(0,'#ffffff',(0,0,0),0,0);inside(light,room);fill(FL,(-.7,-1.5,.9),(0,0,0),16*room,.9,WARM);fill(F2,(.9,-1.2,.3),(0,0,0),3*room,.6,'#dfe9ff');F4.hide_render=True
    for h in HANDS:tree(h,False)
    DR.rotation_euler=(0,0,door);tree(TPS,moved);CUK.hide_render=not cuke;[setattr(o,'hide_render',not cuke) for o in CUP_];BU1.hide_render=not butter;BU0.hide_render=bool(butter);BEA.location=BEA0;tree(BEA,True);NDL.rotation_euler=(0,-math.radians(60),0);tree(LET,t_>14.6);tree(LT0,t_<=14.6 or t_>38);tree(LET,14.6<t_<=38);NOT.rotation_euler=(0,.07,0)
def br(t):return math.sin(t*2*pi/2.6)
BX_=(0,.135,0)
def top(t,chew=1,yaw=0,nod=.12,lid=.12,look_=(0,0),ext=.75,**k):
    clive(1);CL.pose((-.050,.120,.316),.72,ext=ext,yaw=yaw,nod=nod,lid=lid,jaw=chew*(.5+.5*math.sin(t*13)),look=look_,**k);CAP.rotation_euler=(-.42,.10,.25)
def pose(t):
    global t_;t_=t;FL.visible_glossy=F2.visible_glossy=True
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u)
    CAP.rotation_euler=(-.30,0,.03*math.sin(t*1.9));b=br(t)
    if s==0:
        k=OUTC((t+.10)/.95);base(1,1,-1.0-.85*k-.03*boing(t-.8,5,16)*(t>.8));clive(1);inbox(BX_,breath=b,nod=.02+.03*b)
        q=sm((t+.12)/1.25);look(L_((.14,-1.20,.24),(.02,-.52,.145),q),L_((.02,.10,.05),(.008,.05,.072),q),38,fs=8)
    elif s==1:
        base();clive(1);inbox(BX_,breath=b,nod=.02+.03*b);x=-.165+.165*sm((t-1.62)/.62)+.185*sm((t-2.34)/.42)
        look((x*.96,-.43,.135),(x,.05,.062),44,fs=9)
    elif s==2:
        base();clive(1);inbox(BX_,breath=b,nod=.02+.03*b);look(L_((-.055,-.40,.085),(-.045,-.32,.078),e),L_((-.040,.02,.058),(-.036,.02,.060),e),46,fs=11)
    elif s==3:
        base();clive(1);inbox(BX_,breath=b,nod=.02+.05*b,lift=.0012*b);look(L_((.085,-.235,.140),(.050,-.200,.128),e),L_((.010,.02,.104),(.008,.02,.102),e),50,fs=14)
    elif s==4:
        base(0,.62,0);clive(0);boxat(BX_,on=False);world('#7f95d8',.26);fill(FL,(-1.3,-1.6,1.1),(0,0,.1),11,.7,'#bcd0ff');fill(F2,(1.3,-1.4,.5),(0,0,0),6,.5,'#ffc890');DR.rotation_euler=(0,0,-.004*max(0,b));look(L_((.25,-2.05,.16),(.20,-1.85,.14),e),L_((.0,0,.02),(.0,0,.04),e),38,fs=8)
    elif s==5:
        use('W');clive(0);day(0,'#ffffff',(40,0,0),0,0);CL.pose((0,0,-50),0,**WPOSE);boxat((0,0,-50));world('#b8b4e8',.30);FLI.hide_render=FLV.hide_render=F4.hide_render=True;fill(FL,(39.0,-2.2,1.6),(40,0,.2),30,1.0,'#ffe2c0');fill(F2,(41.3,-1.6,.2),(40,0,0),5,.6,'#aebfff')
        q=sm((r-.25)/1.35);look(L_((39.772,-.50,.525),(40.0,-1.72,.19),q),L_((39.772,.05,.475),(40.0,.05,.165),q),38,fs=10)
    elif s==6:
        base();clive(1);inbox(BX_,breath=b);NDL.rotation_euler=(0,-math.radians(60+1.5*math.sin(t*9)),0);look(L_((.03,.10,.235),(.012,.16,.215),e),(0,.446,.200),46,fs=10)
    elif s==7:
        on=1 if t<10.86 or 11.24<t<12.14 else 0;base(on,.9 if on else .10);clive(1);h=sm((t-11.26)/.26);l_=sm((t-11.56)/.50);o=sm((t-11.46)/.14)*(1-sm((t-11.92)/.16));x=.30*(1-h)+.42*l_
        inbox(BX_,breath=b,lid=(1-.02*o,1-.52*o),look=(.75*o,0),nod=.02,lidb=0);p=V((BEA0.x+x,BEA0.y-.30*(1-h)-.10*l_,.056+.05*math.sin(pi*min(1,l_))+.03*l_));tree(HGR,11.25<t<12.14);HGR.location=p
        if l_>0:BEA.location=p-V((0,0,.056))
        if not on:fill(FL,(-.5,-1.0,.7),(0,0,.05),2.6,.5,'#9db4ff')
        look((.075,-.50,.155),(.065,.05,.075),42,fs=9)
    elif s==8:
        k=1-sm((t-14.18)/.10);base(k,.15+.85*k);clive(1);inbox(BX_,breath=b,nod=.02+.03*b)
        if k<.5:fill(FL,(-.5,-1.0,.7),(0,0,.05),2.6,.5,'#9db4ff')
        q=sm(r/1.1);look(L_((.035,-.42,.120),(.072,-.235,.058),q),L_((.030,.02,.068),(.074,.02,.050),q),46,fs=13)
    elif s in(9,10):
        base();clive(0);boxat(BX_)
        if s==9:q=sm(r/1.5);look(L_((-.10,-.60,-.10),(-.035,-.335,-.155),q),L_((.0,.10,-.20),(.0,.07,-.200),q),42,fs=9)
        else:
            for H_,t0,t1,sg in((HME,16.92,17.52,1),(HIM,17.92,18.34,-1)):
                i_=OUTC((t-t0)/.24);j_=.016*math.exp(-((t-t1)/.07)**2)+.013*math.exp(-((t-t1-.24)/.07)**2);tree(H_,t>t0);H_.location=(sg*(.050+.34*(1-i_)-j_)+.012,-.112,-.175+.02*(1-i_));H_.rotation_euler=(0,sg*.16,sg*.18)
            look(L_((.0,-.72,-.165),(.0,-.66,-.170),e),(0,.06,-.240),40,fs=9)
    elif s==11:
        base(butter=1);clive(0);boxat(BX_);tree(BOX,True);q=sm((r-.1)/1.9);fill(F4,(-.40,.10,.125),(-.205,.085,.05),1.1,.04,'#fff2dc');look(L_((-.290,-.075,.225),(-.165,-.115,.215),q),L_((-.245,.070,.055),(-.150,.050,.065),q),44,fs=14)
    elif s==12:
        base(moved=1,butter=1,cuke=1);boxat(BX_);top(t);q=sm((t-21.10)/1.15);z=.10+.335*q;FLI.data.energy=6-3*q;look((-.13+.10*q,-.50-.04*q,z+.025),(-.145+.115*q,.03,z-.02+.0*q),40,fs=9)
    elif s==13:
        base(moved=1,butter=1,cuke=1);boxat(BX_);q=sm((t-23.30)/.55);l_=sm((t-23.95)/.35);top(t,1-sm((t-23.10)/.12)+.55*(t>24.62)*(1-sm((t-25.0)/.1)),-.80*q,.12-.10*q,.10+.36*l_,(-.15*q,0),.80);look(L_((-.03,-.37,.395),(-.012,-.290,.388),e),L_((-.020,.03,.372),(.000,.03,.368),e),48,fs=13)
    elif s==14:
        base(moved=1,butter=1);clive(0);boxat(BX_);NOT.rotation_euler=(0,.07+.02*math.sin(t*3),0);q=sm((r-.25)/1.5);look(L_((.074,-.250,.066),(.02,-.56,.150),q),L_((.076,.02,.052),(.005,.06,.085),q),46,fs=12)
    elif s==15:
        k=1-sm((t-28.42)/.09);base(k,.10+.9*k,moved=1,butter=1,cuke=1);boxat(BX_);top(t,0,-.66,.02,.34 if not 29.3<t<29.42 else 1,(0,0),.70)
        if k<.5:fill(FL,(-.6,-.9,.75),(0,.1,.3),6.5,.4,'#90a8ff')
        look(L_((.0,-1.02,.22),(.0,-.96,.24),u),L_((.0,.06,.17),(.0,.06,.20),u),40,fs=9)
    elif s in(16,17):
        use('P');FLI.hide_render=FLV.hide_render=F4.hide_render=True;world('#e6ecff',.42);day(3.0,'#ffe9c4',(60,0,0),215,38,t,.75);fill(FL,(59.5,-.35,.8),(60,0,.05),5,.35,WARM);fill(F2,(60.5,.3,.6),(60,0,0),1.6,.3,'#ffffff');bz=False;tree(PG,s==17);[setattr(o,'hide_render',True) for q in PS for o in q.children_recursive] if s==16 else [tree(q,True) for q in PS]
        PH.rotation_euler=(0,0,0)
        if s==16:
            clive(1);inbox((60.004,.215,.002),0,breath=b,nod=.05+.04*b);PH.location=(0,0,.002);k=[q for a,q in TYP if t>=a-1e-6][-1];show(SC,'st' if t<31.55 else 'c2' if t>=T_R1 else 'c1' if t>=T_R0 else 'k%d'%k);bz=0<=t-T_R1<.12;z=sm((t-31.10)/.62)
            co.location=L_((60.0,.095,.560),(60,.031,.262-.014*sm((t-32.5)/2.6)),z);co.rotation_euler=(0,0,0)
        else:
            clive(0);boxat((0,0,-50));on=t>=T_PING;PH.location=(-.018,-.048,.010);PG.location=(.030,.072,.0);PH.rotation_euler=(0,0,.06);PG.rotation_euler=(0,0,-.05);show(SC,'l1' if on else 'l0');show(SG,'g1' if on else 'g0');bz=0<=t-T_PING<.36;co.location=(60.007,.022,.462-.03*OUTC((t-T_PING)/.2));co.rotation_euler=(0,0,0);PG.rotation_euler=(0,0,-.05+math.sin(t*113)*.010*bz)
        cam.lens=50;cam.dof.focus_distance=co.location.z-.010;cam.dof.aperture_fstop=9;PH.location.x+=math.sin(t*138)*.0012*bz;PH.rotation_euler[2]+=math.sin(t*120)*.008*bz
    elif s==18:
        use('H');FLI.hide_render=FLV.hide_render=True;boxat((0,0,-50));clive(1,cap=False);world('#dfeaff',.46);day(4.2,'#ffe6bc',(80,0,.03),238,34,t,.9);fill(FL,(79.0,-1.2,1.0),(80,0,.05),7,.6,WARM);fill(F2,(80.9,-.7,.5),(80,0,.05),3.5,.4,'#eaf2ff');F4.hide_render=True;water(t)
        q=sm((t-37.20)/.50);bt=sm((t-37.84)/.08);ch=(t>37.92);CL.pose((80.01,.050,.008),.12,ext=.45+.65*q,lift=.010*q,nod=.02-.16*q,lid=.08+.9*(ch and .0<(t*1.1)%1<.12),jaw=.9*sm((t-37.35)/.25)*(1-bt)+ch*.40*(.5+.5*math.sin(t*14)),look=(.1,.2))
        h=OUTC((t-36.84)/.55);GHA.location=(.048+.20*(1-h)-.014*q,-.122-.05*(1-h)+.006*q,.092+.04*(1-h)-.004*bt);GHA.rotation_euler=(0,-.20,-.50);tree(GSB,t<37.88);GRH.rotation_euler=(.10,.04*math.sin(t*2),-.30+.25*sm((t-38.1)/.5));w=t>=37.95
        for o in GRP.children_recursive:o.hide_render=not w
        GSH.hide_render=not w
        if w:tree(GHA,False)
        else:tree(GHA,True);tree(GSB,t<37.88)
        if w:look(L_((80.06,-1.62,.66),(80.06,-1.52,.62),(t-37.95)),(79.955,-.10,.095),62,1.62,fs=5.6)
        else:look(L_((80.060,-.52,.330),(80.045,-.43,.285),sm((t-36.84)/1.1)),L_((80.014,-.015,.050),(80.018,-.025,.050),sm((t-36.84)/1.1)),46,fs=9)
    elif s==19:
        FL.visible_glossy=False;F2.visible_glossy=False
        k=sm((t-41.28)/.44);on=k<.97;base(1 if on else 0,1,-1.85*(1-k)-.02*boing(t-41.74,8,40)*(t>41.74));clive(1);inbox(BX_,breath=b,nod=.02+.03*b);q=sm((r-.15)/2.3);look(L_((.01,-.56,.14),(.06,-1.62,.17),q),L_((.005,.06,.070),(.0,.06,.03),q),36,fs=7)
    else:
        base(0,.10);clive(1);o=back((t-42.35)/.28)*(t>42.35);sh=sm((t-46.75)/.3);lk=.8*math.sin(max(0,t-43.1)*2.2)*(43.1<t<44.6);inbox(BX_,breath=b,nod=.02-.06*o*(1-sh),lid=(1-.80*o*(1-sh),1-(.80*sm((t-42.70)/.15))*(1-sh)),look=(lk,0));fill(FL,(-.35,-.85,.55),(0,.02,.08),3.2,.35,'#a8bcff');fill(F2,(.55,-.35,.35),(0,.02,.08),1.6,.25,'#ffb58a');world('#6a78c8',.10)
        look(L_((.02,-.40,.118),(.02,-.43,.112),e),L_((.004,.02,.082),(.004,.02,.060),e),42,fs=11)
    return s
def fast(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);return s in(0,1,10,12,18,19) or s==5 and 7.75<t<9.25 or s==7 and 11.2<t<12.2 or s==13 and 23.0<t<24.4 or s==16 and(31.05<t<31.80 or T_R1-.05<t<T_R1+.2) or s==17 and t>T_PING-.05 or s==20 and 42.3<t<43.0 or s==8 and t<13.5 or s==11
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=648,1152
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
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]+SUB+[a for a,_ in TYP]+[T_R0,T_R1,T_PING,10.86,11.24,12.14]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
