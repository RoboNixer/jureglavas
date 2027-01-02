import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.35;S.cycles.transparent_max_bounces=24;S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2;S.cycles.transmission_bounces=2;cam.clip_end=6000;cam.clip_start=.02
for n_ in('dawn','apartment','sunset'):bpy.data.images.load(I(n_+'.exr'))
_nt=S.world.node_tree;ENV=_nt.nodes.new('ShaderNodeTexEnvironment');ENVM=_nt.nodes.new('ShaderNodeMapping');ENVC=_nt.nodes.new('ShaderNodeTexCoord');_nt.links.new(ENVC.outputs['Generated'],ENVM.inputs[0]);_nt.links.new(ENVM.outputs[0],ENV.inputs[0]);HSV=_nt.nodes.new('ShaderNodeHueSaturation');_nt.links.new(ENV.outputs[0],HSV.inputs['Color']);_nt.links.new(HSV.outputs[0],bg.inputs[0])
def hdri(n,k,rz=0,sat=1):ENV.image=bpy.data.images[n+'.exr'];bg.inputs[1].default_value=k;ENVM.inputs['Rotation'].default_value=(0,0,rz);HSV.inputs['Saturation'].default_value=sat
FPS=24;LEN=17.0
T_TURN=2.55;T_PH=4.42;T_HALL=9.05;T_PING=10.06;T_GRAB=10.58;T_SAT=11.05;T_END=12.98
T_K=[5.25+.105*i for i in range(len(KT))];T_C1=T_K[-1]+.22;T_C3=T_C1+.40;T_C2=T_C1+.95
CUT=[0,T_PH,T_HALL,T_SAT]
def L_(a,b,u):return V(a).lerp(V(b),u)
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def mood(k,t):
    use('N');[fill(L,(0,0,1),(0,0,0),0,1,'#ffffff') for L in(FL,F2,F3)];r=k=='rain';SKY['rain'].hide_render=not r;SKY['sun'].hide_render=r
    nA.inputs['W'].default_value=t*.55;WB.inputs['Strength'].default_value=.55 if r else .22;PHA_.inputs[1].default_value=t*1.5;RB_.inputs['Strength'].default_value=.9 if r else 0
    hz=lin('#8d9ba6' if r else '#dfa3b4')
    for e in HZ:e.inputs[0].default_value=hz;e.inputs[1].default_value=.62 if r else .85
    for e in MEM:e.inputs[0].default_value=lin('#a8b4bd' if r else '#ffcfc4');e.inputs[1].default_value=.6 if r else 1.0
    for i,(no,kk) in enumerate(MI):no.inputs['W'].default_value=t*.06+i*4;kk.inputs[1].default_value=.55 if r else .50
    if r:day(.5,'#c8d8ea',(0,0,0),-70,48,t,1,win=False);hdri('dawn',.78,2.2,.35)
    else:day(4.2,'#ff9a58',(0,0,0),58,15,t,1,win=False);hdri('dawn',.55,2.2,1.15)
    tree(TNT,not r);TL_.energy=0 if r else 105;fire(t,0 if r else 1);TLo.hide_render=r;FLo.hide_render=r;FL_.energy*=1.25;[setattr(o,'hide_render',True) for o,_ in FLA]
    for o in LOGS:o.hide_render=r
    for e in MGS:tree(e,False)
    tree(BAGS,r);tree(PHN,False)
    for h in RA.values():tree(h.root,r)
    for h in SU.values():tree(h.root,not r)
def place(h,x,y,rz,seat=False):h.root.location=(x,y,h.dy*.1 if seat else 0);h.root.rotation_euler=(0,0,rz)
def p_point(h,t,ph,k,yaw,ex=None):
    h.R={};h.fk();h.spine(-.02+breathe(t,ph));h.legs();H0=h.H[BI['upperleg01.L']][1]
    h.arm('L',(2.30,H0+1.35,.35),(7,H0+2.5,-2.2),((-.62,-.55,.55),(-.75,0,-.55)),(.55,.5,.3),(.1,.2,.1))
    a=np.array((-2.30,H0+1.35,.35));b=np.array((-3.3,H0+3.6+.22*math.sin(t*9)*(k>.9),2.9));w=a*(1-k)+b*k+np.array((0,0,1.2*math.sin(pi*k)));d=np.array((.62,-.55,.55))*(1-k)+np.array((-.70,.15,.65))*k;pl=np.array((.75,0,-.55))*(1-k)+np.array((.1,1,-.1))*k
    h.arm('R',w,(-6.5,H0+2.0,-1.5),(d,pl),(.55-.4*k,.5-.3*k,.3-.15*k),(.1,.15,.1));h.look_(yaw,.05);h.ex=ex or {};h.put()
def breathe(t,ph):return .018*math.sin(t*1.9+ph)
# ---- acting, body space in decimetres: x = their own left
def p_hips(h,t,ph,yaw,pitch=.05,side=0,ex=None):
    h.R={};h.fk();h.spine(-.04+breathe(t,ph),0,side);h.legs();H0=h.H[BI['upperleg01.L']][1]
    for s_,q in(('L',1),('R',-1)):h.arm(s_,(q*2.30,H0+1.35,.35),(q*7,H0+2.5,-2.2),((-q*.62,-.55,.55),(-q*.75,0,-.55)),(.55,.5,.3),(.1,.2,.1))
    h.look_(yaw,pitch,0);h.ex=ex or {};h.put()
def p_palm(h,t,ph,k,yaw=0,ex=None):   # k 0..1: hand to the forehead
    h.R={};h.fk();h.spine(.03+breathe(t,ph));h.legs();E=h.H[BI['head']];H0=h.H[BI['upperleg01.L']][1]
    a=np.array((-2.35,H0+1.0,.5));b=np.array((-.95,E[1]+.05,2.55));m=(a+b)/2+np.array((-.6,0,1.6));tg=a*(1-k)**2+2*m*k*(1-k)+b*k*k;d=np.array((.15,-1,.25))*(1-k)+np.array((.42,.9,-.10))*k;pl=np.array((.9,0,-.2))*(1-k)+np.array((.1,-.05,-1))*k
    h.arm('R',tg,(-6,H0+2,1.5),(d,pl),(.22,.25,.2));h.arm('L',(2.30,H0+1.35,.35),(7,H0+2.5,-2.2),((-.62,-.55,.55),(-.75,0,-.55)),(.55,.5,.3),(.1,.2,.1));h.look_(yaw*(1-k),.05+.30*k);h.ex=ex or {};h.put()
def p_arms(h,t,ph,yaw,ex=None):   # arms hang
    h.R={};h.fk();h.spine(.02+breathe(t,ph));h.legs();H0=h.H[BI['upperleg01.L']][1]
    for s_,q in(('L',1),('R',-1)):h.arm(s_,(q*2.35,H0+.6,.6),(q*3.6,H0+4,-4),((-q*.05,-1,.25),(-q,0,-.1)),(.35,.4,.3),(.1,.15,.1))
    h.look_(yaw,.06);h.ex=ex or {};h.put()
def hold(h,Pc,n_,u_,t,tap=None,kk=1):   # both hands round a phone: Pc centre, n_ where the screen looks, u_ its top (body space)
    Pc,n_,u_=map(lambda a:np.array(a,'f8'),(Pc,n_,u_));x_=np.array((1.,0,0))
    for s_,q in(('L',1),('R',-1)):
        W=Pc+x_*q*.86-u_*1.62-n_*.48;d=u_*.84-x_*q*.30-n_*.22;pl=n_*.80-x_*q*.55
        th=(.30,.05,.05) if tap is None else (.30+.10*tap[q>0],.05+.16*tap[q>0],.05+.14*tap[q>0])
        h.arm(s_,W,(q*6.5,Pc[1]-5,.5),(d,pl),(.34,.62,.50),(0,0,0));tp=0 if tap is None else tap[q>0]
        T=Pc+x_*q*(.40-.16*tp)-u_*(.42-.10*tp)+n_*(.34-.18*tp)   # where this thumb goes: over the keyboard
        for j,mx_ in((1,.55),(2,.85),(3,1.0)):
            b=f'finger1-{j}.{s_}';h.R.pop(b,None);h.fk();i=BI[b];hp=h.jp(b)[:3];r0=h.Gt[i][:3,:3]@(h.Tl[i]-h.H[i]);r0/=np.linalg.norm(r0);g_=T-hp;g_/=np.linalg.norm(g_);v_=r0*(1-mx_)+g_*mx_;h.R[b]=h.Gt[BP[i]][:3,:3].T@align(r0,v_)@h.Gt[BP[i]][:3,:3]
        h.fk()
def p_phone(h,t,ph,k,ex=None):   # k 0..1: shrug -> takes the phone out and looks at it
    h.R={};h.fk();h.R['clavicle.L']=rot((0,0,1),.16*(1-k));h.R['clavicle.R']=rot((0,0,1),-.16*(1-k));h.spine(.05*k+breathe(t,ph));h.legs();S0=h.H[BI['spine02']][1]
    n_=np.array((0,.69,-.72));u_=np.array((0,.72,.69));Pc=np.array((0,S0+.3,3.9))
    if k<.999:
        for s_,q in(('L',1),('R',-1)):
            a=np.array((q*3.3,S0-.55,2.5));b=Pc+np.array((q*.86,0,0))-u_*1.62-n_*.48;w=a*(1-k)+b*k+np.array((0,-.6*math.sin(pi*k),0));d=np.array((q*.72,.30,.62))*(1-k)+(u_*.84-np.array((q*.30,0,0))-n_*.22)*k;pl=np.array((0,1,.1))*(1-k)+(n_*.80-np.array((q*.55,0,0)))*k;h.arm(s_,w,(q*5.5,S0-5,-.5),(d,pl),(.15+.3*k,.22+.3*k,.15+.3*k),(.2,.1,.1))
    else:hold(h,Pc,n_,u_,t)
    h.look_(.10*math.sin(t*1.1)*(1-k),.10+.34*k,.10*(1-k));h.ex=ex or {};h.put();return Pc,n_,u_
def toworld(h,p,d=False):q=C2@np.array(p,'f8')*(1 if d else h.k);M_=Matrix.Rotation(h.root.rotation_euler[2],3,'Z');q=M_@V(q);return q if d else q+V(h.root.location)
def putphone(h,Pc,n_,u_):
    PHN.location=toworld(h,Pc);z=toworld(h,n_,True).normalized();y=toworld(h,u_,True).normalized();x=y.cross(z);PHN.rotation_euler=Matrix((x,y,z)).transposed().to_euler();PHN.location-=z*.0082
def p_sit(h,t,ph,yaw,mode,ex=None,mug=None):
    h.R={};h.fk();h.spine(.16+breathe(t,ph)*.7,0,.03*math.sin(t*.9+ph));h.sit(3.45,zf=3.4);h.root.location.z=h.dy*.1;S0=h.H[BI['spine04']][1]
    if mode=='mug':
        for s_,q in(('L',1),('R',-1)):h.arm(s_,(q*.85,S0+.55,3.35),(q*5,S0-4,0),((-q*.50,.30,.80),(-q*.85,.1,-.2)),(.55,.6,.45),(.2,.25,.2))
        mug.location=toworld(h,(0,S0+.35,4.15))
    elif mode=='knees':
        for s_,q in(('L',1),('R',-1)):h.arm(s_,(q*1.45,S0-.75,4.0),(q*5,S0,-1),((-q*.25,-.15,.95),(0,-1,.1)),(.25,.3,.2),(.1,.1,.1))
    else:   # hands to the fire
        for s_,q in(('L',1),('R',-1)):h.arm(s_,(q*1.25,S0+.6,4.5),(q*5,S0-3,0),((-q*.10,.25,.95),(0,-.35,1)),(.15,.2,.15),(.05,.05,.05))
    h.look_(yaw,.02+.03*math.sin(t*1.3+ph));h.ex=ex or {};h.put()
SAD={'eyebrows-left-inner-up':1.2,'eyebrows-right-inner-up':1.2,'mouth-depression':1.0};ANG={'eyebrows-left-down':1.3,'eyebrows-right-down':1.3,'mouth-compression':.9};SMI={'mouth-corner-puller':1.5,'mouth-part-later':.5,'eye-left-slit':.55,'eye-right-slit':.55};LAU={'mouth-corner-puller':1.5,'mouth-open':.45,'eye-left-slit':.8,'eye-right-slit':.8,'eyebrows-left-up':.5,'eyebrows-right-up':.5}
def mix(a,b,u):return {k:a.get(k,0)*(1-u)+b.get(k,0)*u for k in{*a,*b}}
RX=dict(mia=(-.64,.02,.20),ben=(-.20,.40,.05),tom=(.22,-.22,-.03),zoe=(.72,.12,-.22))
def rainy(t):
    u=sm((t-T_TURN)/.34);talk={'mouth-open':.55*abs(math.sin(t*11))*(T_TURN<t<4.3)}
    a=RA['mia'];place(a,*RX['mia']);p_hips(a,t,0,.10+.85*u,.04,0,mix({},dict(ANG,**talk),u))
    a=RA['ben'];place(a,*RX['ben']);p_palm(a,t,1,sm((t-.55)/.55)*(1-sm((t-2.35)/.45)),.95*u,mix({'eye-left-closure':.9,'eye-right-closure':.9,'mouth-compression':.6},talk,sm((t-2.3)/.4)))
    a=RA['zoe'];place(a,*RX['zoe']);p_point(a,t,2,u,-.10-.95*u,mix({},dict(ANG,**talk),u))
    a=RA['tom'];place(a,*RX['tom']);k=sm((t-3.30)/.62);q=p_phone(a,t,3,k,SAD);tree(PHN,k>.80)
    if k>.80:show(SCR,'m0');putphone(a,*q)
def key(t):
    i=sum(t>=q for q in T_K)-1;return 'c2' if t>=T_C2 else 'c3' if t>=T_C3 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)]
def pose(t):
    cam.clip_start=.02
    if t<T_PH:
        mood('rain',t);rainy(t);u=t/2.5;w=sm((t-2.7)/1.6);p=L_((.03,-3.75,1.58),(.03,-3.35,1.57),min(1,u));tg=L_((.03,.2,1.56),(.03,.2,1.54),min(1,u));p=p.lerp(V((.27,-1.95,1.66)),w);tg=tg.lerp(V((.23,-.2,1.56)),w);look(p,tg,31,(p-V((.2,-.1,1.5))).length,5.6)
        fill(FL,(-2.2,-3.0,3.4),(0,0,1.2),20,2.2,'#dfe9ff');fill(F2,(2.6,2.0,2.8),(0,0,1.4),46,.9,'#c8dcff')
    elif t<T_HALL:
        mood('rain',t);[tree(h.root,n=='tom') for n,h in RA.items()];tree(BAGS,False);a=RA['tom'];a.root.location=(.2,1.2,0);a.root.rotation_euler=(0,0,pi);ty=T_K[0]-.1<t<T_C1;f=(t-T_K[0])/.105 if ty else 0;tap=(max(0,math.sin(f*pi)) if int(f)%2 else 0,max(0,math.sin(f*pi)) if not int(f)%2 else 0) if ty else (0,0)
        a.R={};a.fk();a.spine(.05+breathe(t,3)*.4);a.legs();S0=a.H[BI['spine02']][1];n_=np.array((0,.56,-.83));u_=np.array((0,.83,.56));Pc=np.array((0,S0+1.0+.02*math.sin(t*1.7),4.3));hold(a,Pc,n_,u_,t,tap);a.look_(0,.4);a.ex={};a.put();a.bo.hide_render=False;[setattr(o,'hide_render',n.startswith(('hair','eye'))) for n,o,_,_ in a.pr]
        tree(PHN,True);show(SCR,key(t));putphone(a,Pc,n_,u_);c=PHN.matrix_basis;PW=toworld(a,Pc);N3=toworld(a,n_,True).normalized();U3=toworld(a,u_,True).normalized();z=sm((t-T_PH)/4.6);e=OUTC((t-T_PH)/.55)
        p=PW+N3*(.325-.035*z+.10*(1-e))+U3*.046;tg=PW+U3*.046;cam.clip_start=.15;look(p,tg,50,(p-PW).length,4.0);fill(FL,tuple(PW+N3*.5+V((-.5,0,.35))),tuple(PW),3.2,.5,'#e6eeff');fill(F3,tuple(PW+U3*.9+V((.5,.3,.3))),tuple(PW),4,.5,'#c8dcff')
    elif t<T_SAT:
        use('H');hdri('apartment',.95,-.6);day(2.6,'#ffd09a',(499.6,.6,.8),-128,24,t,1.2,win=True);[fill(L,(0,0,1),(0,0,0),0,1,'#ffffff') for L in(FL,F2,F3)];on=t>=T_PING;show(SCR2,'l1' if on else 'l0');b=0<=t-T_PING<.34;PHH.location=(.0011*math.sin(t*140)*b,.66,.955);PHH.rotation_euler=(pi/2-.20,0,0)
        z=sm((t-T_HALL)/1.4);u=sm((t-T_GRAB+.12)/.62);P=V((500,.66,.955));look(L_(P+V((.022,-.40,.046)),P+V((.020,-.335,.040)),z)+V((.058,-.60,.12))*u,P+V((.022,0,.039))+V((.050,0,.055))*u,44,.37+.55*u,6)
        g=sm((t-T_GRAB+.16)/.22);h=max(0,(t-T_GRAB-.10)/(T_SAT-T_GRAB-.10))**1.7;BGT.location=V((.172,.70,.882)).lerp(V((.085,-.38,.74)),h);BGT.rotation_euler=(-.25*h,.05-.25*h,-.12);top=Matrix.LocRotScale(BGT.location,BGT.rotation_euler,V((.56,)*3))@V((.02,-.03,.86))
        a=TH_;tree(a.root,True);a.root.location=(.60,.24,0);a.root.rotation_euler=(0,0,pi-.25);a.R={};a.fk();a.legs();W3=Matrix.Rotation(-(pi-.25),3,'Z')@((V((top.x,top.y,top.z))+V((.25*(1-g),-.20-.10*(1-g),.12*(1-g)+.02)))-V(a.root.location));W=np.array((W3.x,W3.z,-W3.y))/a.k;a.arm('L',W,(6,8,0),((-.25,-.10,1),(-.35,-1,0)),(.55-.2*(1-g),.7-.4*(1-g),.5),(.2,.3,.2));a.look_(.2,.3);a.put()
    else:
        mood('sun',t);r=t-T_SAT
        for n,h in SU.items():
            x,y,rz=dict(mia=(-.84,-.64,.20),ben=(-.28,-.64,.06),tom=(.29,-.64,-.06),zoe=(.85,-.64,-.20))[n];place(h,x,y,rz)
        lg=.5+.5*math.sin(t*2.3);p_sit(SU['mia'],t,0,.45,'mug',dict(SMI),MGS[0]);tree(MGS[0],True);p_sit(SU['ben'],t,1,.35*math.sin(t*.8)+.25,'fire',LAU);p_sit(SU['tom'],t,2,-.12+.10*math.sin(t*.9),'knees',dict(SMI,**{'eyebrows-left-up':.6,'eyebrows-right-up':.6}));p_sit(SU['zoe'],t,3,-.50,'mug',LAU,MGS[3]);tree(MGS[3],True)
        for n,h in SU.items():h.root.location.z=h.dy*.1
        u=1-(1-min(1,r/1.75))**3.2;z=sm((r-1.4)/4.5);p0,t0=V((.55,-.05,1.45)),V((.75,1.0,1.25));p1,t1=V((0,-4.25,1.36)),V((0,.6,1.16));pm=V((.0,-1.9,2.0));p=p0*(1-u)**2+pm*2*u*(1-u)+p1*u*u;tg=L_(t0,t1,sm(u*1.15));p=p+V((0,-.55,.10))*z;tg=tg+V((0,0,-.62))*sm((t-T_END)/1.1);look(p,tg,31,(p-V((0,-.7,1.2))).length if u>.5 else None,6.5)
        fill(FL,(-2.4,-3.6,2.6),(0,-.6,.9),30,1.6,'#b8c4ff')
def shots(t):return max(i for i,q in enumerate(CUT) if t>=q-1e-6)
# ---- a second, tiny pass: where can the camera see the screen? (fingers in front of it stay in front)
MG=emi('mag','#ff00ff',3);KEEP={}
def maskshot(p,t,w=360,h=640):
    R_=SCR if t<T_HALL else SCR2;M_={k:o.data.materials[0] for k,o in R_.items()};[o.data.materials.__setitem__(0,MG) for o in R_.values()];vs=S.view_settings;old=(vs.look,vs.view_transform,bg.inputs[1].default_value,S.cycles.use_denoising);vs.view_transform='Standard';vs.look='None';bg.inputs[1].default_value=0;S.cycles.use_denoising=False
    L=[(o,o.hide_render) for o in bpy.data.objects if o.type=='LIGHT'];[setattr(o,'hide_render',True) for o,_ in L];shoot(p,w,h,3);[setattr(o,'hide_render',q) for o,q in L]
    vs.view_transform=old[1];vs.look=old[0];bg.inputs[1].default_value=old[2];S.cycles.use_denoising=old[3];[o.data.materials.__setitem__(0,M_[k]) for k,o in R_.items()]
def corners(t):   # the four corners of the glass in camera space -> comp.py lays the sharp screen over it
    bpy.context.view_layer.update();E_=PHN if t<T_HALL else PH2.parent;w_,h_=.0716-.0052,.1480-.0052;M_=E_.matrix_world;C_=co.matrix_world.inverted();out=[]
    for x,y in((-1,1),(1,1),(1,-1),(-1,-1)):q=C_@(M_@V((x*w_/2,y*h_/2,.0083)));out.append((.5+q.x/-q.z*cam.lens/36*16/9,.5-q.y/-q.z*cam.lens/36))
    return out
FAST=[(2.4,4.6),(9.9,13.1)]
if __name__=='__main__' and len(sys.argv)>1:
    import time,json
    W_,H_=612,1088
    def one(t,p,sc=1.0,sp_=None):
        pose(t);s_=shots(t);shoot(p,int(W_*sc)//2*2,int(H_*sc)//2*2,sp_ or (6 if s_ in(1,2) else 6))
        if s_ in(1,2):maskshot(p.replace('.jpg','m.jpg'),t)
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();one(float(q),f"p_{float(q):05.2f}.jpg",sc);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        D=[]
        for i in range(int(LEN*FPS)):pose(i/FPS);bpy.context.view_layer.update();D.append([list(r) for r in co.matrix_world]+[cam.lens,corners(i/FPS) if shots(i/FPS) in(1,2) else None,key(i/FPS) if shots(i/FPS)==1 else ('l1' if i/FPS>=T_PING else 'l0')])
        json.dump(D,open('cam.json','w'));print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),int(sys.argv[2])):one(i/FPS,f'an/{i:04d}.jpg',.4,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            if i%2 and not any(a_<=i/FPS<b_ for a_,b_ in FAST):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):one(i/FPS,p);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
