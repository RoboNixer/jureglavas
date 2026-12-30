exec(open('set12.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.70
S.cycles.transparent_max_bounces=14
FPS=24;END=31.5;LEN=32.0
# the chat with Dad gets half a second more: film time -> story time (every time in this file is story time)
def wt(t):return t if t<9.22 else 9.22+(t-9.22)*1.53/2.03 if t<11.25 else t-.5
def iw(t):return t if t<9.22 else 9.22+(t-9.22)*2.03/1.53 if t<10.75 else t+.5
#  0 pieces fly | 1 the hole | 2 coat pocket | 3 hoover | 4 sofa | 5 X-ray | 6 Dad's message | 7 October | 8 March 9 July 10 December | 11 chat | 12 ping | 13 seat belt | 14 click | 15 midnight | 16 the next one
CUT=[0,1.75,3.15,4.62,5.92,7.52,9.22,10.75,13.30,14.62,15.60,17.35,21.05,22.75,23.60,25.35,27.10]
T_D1,T_M1,T_REPLY,T_ME,T_CLICK=9.90,17.62,18.95,21.95,24.12
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def top(at,h,yaw=0,tilt=0,fs=8,o=V((0,0,0))):   # camera straight above a point, a little tilt towards the viewer
    at=V(at)+o;d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,0)).to_quaternion();co.rotation_euler=(q@Euler((0,0,yaw if tilt<=.02 else 0)).to_quaternion()).to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
# ---- the picture that lights up
LJ=json.load(open('lights.json'));EW,EH=1040,1440;PIC=cv2.imread('village.jpg')[...,::-1].astype('f4')/255;PIC=cv2.resize(PIC,(EW,EH),interpolation=cv2.INTER_AREA)**2.2
_l=[((a+c)/4,(b+d)/4,('w',a/2,b/2,c/2,d/2,None)) for a,b,c,d in LJ['win']]+[(x/2,y/2,('l',x/2,y/2,r/2,0,c)) for x,y,r,c in LJ['lamp']]
WM=np.zeros((EH,EW),'f4')
for a,b,c,d in LJ['win']:cv2.rectangle(WM,(int(a/2),int(b/2)),(int(c/2),int(d/2)),1,-1)
WM*=np.clip((.16-PIC[...,0])/.08,0,1);WM=cv2.GaussianBlur(WM,(0,0),.7)
_rg=np.random.default_rng(3);LON=[.10+math.hypot(x-520,y-600)/900+_rg.uniform(0,.22) for x,y,_ in _l]
BST=[(24.75,250,330,'#ffd23c',150),(25.05,790,250,'#ff5f94',170),(25.45,520,130,'#7fe0ff',190),(25.75,180,560,'#b98cff',130),(25.95,860,520,'#ffb24a',150),(26.25,330,190,'#ff6f6f',180),(26.50,720,330,'#9bff9a',170),(26.8,500,260,'#ffd23c',200),(27.1,200,300,'#7fe0ff',160)]
def lights(t):
    a=t-T_CLICK;I=np.zeros((EH,EW,3),'f4')
    for (x,y,q),T0 in zip(_l,LON):
        k=min(1,max(0,(a-T0)/.10));k*=1+.7*math.exp(-max(0,a-T0)*7)
        if k<=0:continue
        if q[0]=='w':cv2.rectangle(I,(int(q[1]),int(q[2])),(int(q[3]),int(q[4])),(1.9*k,.80*k,.05*k),-1)
        else:c=lin(q[5]);cv2.circle(I,(int(q[1]),int(q[2])),max(3,int(q[3])),tuple(2.2*k*z for z in c[:3]),-1,cv2.LINE_AA)
    ws=np.zeros((EH,EW),'f4')
    for a_,b_,c_,d_ in LJ['win']:cv2.rectangle(ws,(int(a_/2),int(b_/2)),(int(c_/2),int(d_/2)),1,-1)
    I*=(1-ws*(1-WM))[...,None]
    ck=min(1,max(0,a/.12));cm=np.zeros((EH,EW),'f4');cv2.circle(cm,(520,600),49,1,-1,cv2.LINE_AA);I+=PIC*cm[...,None]*np.array([1.25,1.02,.62],'f4')*ck
    for T0,x,y,c,R_ in BST:
        b=t-T0
        if not 0<b<1.6:continue
        c=np.array(lin(c)[:3]);r=np.random.default_rng(int(T0*100));g=R_*(1-math.exp(-b*3.4));f=max(0,1-b/1.5)**1.2
        if b<.10:cv2.circle(I,(x,y),int(13*(1-b*5)),tuple(4*z+1 for z in c),-1,cv2.LINE_AA)
        for k in range(54):
            an=k/54*6.283+r.uniform(-.05,.05);s=(1 if k%3 else .62)*r.uniform(.92,1.04);x1,y1=x+g*s*math.cos(an),y+g*s*math.sin(an)+42*b*b;g0=R_*(1-math.exp(-max(0,b-.13)*3.4));x0,y0=x+g0*s*math.cos(an),y+g0*s*math.sin(an)+42*max(0,b-.13)**2;cv2.line(I,(int(x0),int(y0)),(int(x1),int(y1)),tuple(float(q) for q in c*1.9*f+.04*f),4,cv2.LINE_AA);cv2.circle(I,(int(x1),int(y1)),5,tuple(float(q) for q in c*1.8+1.3*f*f),-1,cv2.LINE_AA)
    s=cv2.resize(I,(EW//4,EH//4),interpolation=cv2.INTER_AREA);gl=cv2.GaussianBlur(s,(0,0),5)*.50+cv2.GaussianBlur(s,(0,0),16)*.55;I=I+cv2.resize(gl,(EW,EH))
    return I
_im=[None]
def setem(t,base):   # emission picture = the painting itself, dimly lit from inside, plus lamps, windows and fireworks
    e=next(n for n in JM.node_tree.nodes if n.name=='EM')
    if t is None:B_(JM,'Emission Strength').default_value=0;return
    I=PIC*base+lights(t);a=np.ones((EH,EW,4),'f4');a[...,:3]=I[::-1];im=bpy.data.images.new('em%d'%int(t*1000),EW,EH,float_buffer=True);im.colorspace_settings.name='Linear Rec.709' if 'Linear Rec.709' in [q.name for q in im.colorspace_settings.bl_rna.properties['name'].enum_items] else 'Non-Color';im.pixels.foreach_set(a.ravel());im.update();e.image=im
    if _im[0]:bpy.data.images.remove(_im[0])
    _im[0]=im;B_(JM,'Emission Strength').default_value=1.0
def lamp(on,loc=(0,0,1),e=10,c='#ffb870'):LO.hide_render=not on;LO.location=loc;LMP.energy=e;LMP.color=lin(c)[:3]
def table(mode,t):   # what lies on the table and how it's lit
    use('A');tree(OCT,mode=='oct');OWN.hide_render=mode!='oct';SH.hide_render=mode!='oct';tree(BX,mode=='box');HP.hide_render=mode not in('drop','night','box');JO.hide_render=False
    for q in(MUG,GLS,PLT):tree(q,True)
    if mode=='day':day(4.6,'#fff0d8',(0,.0,0),128,44,t,.42);fill(FL,(-.6,-.5,1.3),(0,0,0),15,1.4,'#dfe8ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');lamp(False);world('#cfdcff',.45);setem(None,0)
    elif mode=='oct':day(0,'#ffffff',(0,0,0),0,45);fill(FL,(.8,.5,1.2),(0,0,0),5.0,1.2,'#8fa6e8');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');lamp(True,(-.25,-.75,1.0),52,'#ffb870');world('#46528c',.35);setem(None,0)
    elif mode in('drop','night'):
        k=sm((t-T_CLICK-.05)/.8);day(0,'#ffffff',(0,0,0),0,45);fill(FL,(-.6,-.4,1.3),(0,0,0),13-11.8*k,1.3,'#e8ecff' if k<.5 else '#9fb4ff');fill(F2,(.7,.6,.8),(.1,.0,0),6-4.4*k,.6,'#ffb46a');lamp(False);world('#6f86d8',.42-.33*k);setem(t,.02+.10*k)
    elif mode=='box':day(4.2,'#fff0d8',(0,-.76,0),122,46,t,.42);fill(FL,(-.6,-1.2,1.3),(0,-.75,0),15,1.4,'#dfe8ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');lamp(False);world('#cfdcff',.45);setem(None,0)
def fall(k,T0,h,rest,e=.35):   # drop with two small bounces: height above rest at k
    a=k-T0
    if a<0:u=max(0,-a)/T0 if T0>0 else 0;return rest+h*(1-(1-min(1,u))**2) if 0 else rest+h*(min(1,u)*(2-min(1,u)) if 0 else 1-(1-min(1,u))**1)
    d1=.12
    if a<d1:return rest+h*.10*math.sin(pi*a/d1)
    if a<d1*1.6:return rest+h*.025*math.sin(pi*(a-d1)/(d1*.6))
    return rest
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        table('day',t);fly(t+.30);q=sm(r/1.9);top(L_((0,-.015,0),(0,.0,0),q),1.02-.40*q,-.10*(1-q),0,8)
    elif s==1:
        table('day',t);still();top((0,0,0),.42-.10*OUTC(u),.05*u,.34,5)
    elif s==2:
        use('B');day(4.4,'#fff0d8',OB,130,42,t,.34);fill(FL,OB+V((-.5,-.4,1)),OB,9,1,'#dfe8ff');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#cfdcff',.45);tree(PH,False);HB.location=(.004,PT+.003+.013*OUTC(r/.35),.0085);HB.rotation_euler=(.10,-.05,.20+.10*math.exp(-r*4)*math.sin(r*16));top(L_((.030,-.020,0),(.006,.004,0),sm((r-.12)/.55)),.92-.56*sm((r-.12)/.60)-.02*u,-.06+.03*u,.22,5,OB)
    elif s==3:
        use('C');day(4.4,'#fff0d8',OC,120,46,t,.36);fill(FL,OC+V((-.5,-.4,1.2)),OC,13,1.2,'#dfe8ff');fill(F2,(0,0,1),OC,0,1,'#ffffff');world('#cfdcff',.45);MG.location=(-.11+.17*sm(r/1.1),.06-.06*sm(r/1.1),.030);NH.location.z=.0046+.10*(1-OUTC((r-.45)/.14)) if r>.45 else 5;top(L_((0,.052,0),(0,.042,0),e),1.12-.05*e,.04-.03*u,0,8,OC)
    elif s==4:
        use('D');day(3.6,'#fff0d8',OD+V((0,0,.7)),232,34,t,.95);fill(FL,OD+V((.3,-2.6,2.2)),OD+V((0,0,.6)),95,2,'#eaf0ff');fill(F2,(0,0,1),OD,0,1,'#ffffff');world('#cfdcff',.50)
        for k,o in enumerate(CUSH):
            T0=-.25+.20*k;a=r-T0;z0=.36+sum((.160,.160,.150,.140,.130)[:k])+.075-.004*k;fl=0 if a>=0 else (-a/.20)**2*.55;sq=.16*math.exp(-max(0,a)*12)*math.cos(max(0,a)*34)*(a>=0);w=.022*math.sin(r*7+k*.5)*k/4*(1 if r>.6 else 0);o.location=((-.10,.02,-.05,.04,-.02)[k]+w+.06*(fl>0),-.10+.02*k,z0+fl);o.scale=(1+sq*.4,1+sq*.4,1-sq);o.rotation_euler=(0,(.02,-.03,.04,-.05,.06)[k]+w*1.2+fl*.8,(.1,-.25,.3,-.1,.35)[k])
        TOR_.location=(-.335,-.26,.625);TOR_.rotation_euler=(1.42,0,.9);look(OD+L_((.06,-3.62,.90),(.0,-3.36,.86),e),OD+L_((0,0,.58),(0,0,.59),e),50,fs=6)
    elif s==5:
        use('E');day(0,'#ffffff',(0,0,0),0,45);fl=.12 if r<.06 or .12<=r<.17 else 1;B_(XM,'Emission Strength').default_value=2.1*fl;fill(FL,OE+V((-.6,-1.6,1.1)),OE,24,1.2,'#eaf4ff');fill(F2,OE+V((0,-.5,-.1)),OE+V((0,0,-.3)),1.4*fl,.4,'#7fc8ff');world('#cfe6ff',.45);TG.rotation_euler=(pi/2,0,.2*math.sin(t*5));NE.rotation_euler=(0,.07+.10*math.exp(-r*3)*math.sin(r*13),0);z=sm((r-.35)/1.1);look(OE+L_((0,-1.30,-.070),(.0,-1.07,-.062),z),OE+L_((0,0,-.070),(.0,0,-.062),z),50,fs=8)
    elif s==6:
        use('B');day(2.6,'#ffe2b8',OB,140,38,t,.34);fill(FL,OB+V((-.5,-.4,1)),OB,8,1,'#dfe8ff');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#cfdcff',.45);tree(PH,True);show(SC,'d1' if t>=T_D1 else 'd0');PH.location=(-.004+math.sin(t*130)*.0006*(r<.18),-.094,.031);PH.rotation_euler=(.02,0,.015);HB.location=(.004,PT+.016,.0085);HB.rotation_euler=(.10,-.05,.20+.18*math.sin(max(0,t-T_D1)*20)*math.exp(-max(0,t-T_D1)*5));top(L_((0,-.050,.03),(0,-.046,.03),e),.372-.012*e,.0,.05,9,OB)
    elif s==7:
        table('oct',t);still();OWN.location=(.0022,.0012,.0034+.05*(1-OUTC(r/.30)));OWN.rotation_euler=(.035,-.045,.16+.5*(1-OUTC(r/.30)));SH.location=(-.088+.008*math.sin(r*1.3),-.424+.006*r,.30);SH.rotation_euler=(0,0,-.10+.05*math.sin(r*1.4));top(L_((.004,-.004,0),(0,0,0),e),.60-.13*sm(r/2.6),.02,.30,4)
    elif s in(8,9,10):
        use('F');q={8:'mar',9:'jul',10:'dec'}[s]
        for n_,p in SEA.items():tree(p,n_==q)
        tree(PF,False);HF.hide_render=False
        if s==8:day(3.6,'#fff2dc',OF,60,42,t,.5);fill(FL,OF+V((-.5,.4,1.2)),OF,13,1.2,'#dfe8ff');world('#cfdcff',.5)
        elif s==9:day(5.6,'#ffe2a8',OF,120,52,t,.5);fill(FL,OF+V((-.5,-.4,1.2)),OF,11,1.2,'#fff0e0');world('#dfe6ff',.5)
        else:day(0,'#ffffff',(0,0,0),0,45);fill(FL,OF+V((.4,.75,1.0)),OF,17,.28,'#ffbe74');world('#5f78c8',.60)
        fill(F2,(0,0,1),OF,0,1,'#ffffff');j={8:0,9:1,10:2}[s];kz=fall(r,.10,.10,.0);KY.location=((.046,.052,.044)[j],(.055,.040,.060)[j],kz);KY.rotation_euler=(0,0,(.4,2.2,4.1)[j]+.5*max(0,.10-r)*4);T1=.30;a=r-T1;pz=fall(r,T1,.16,.0008) if r>.10 else .22;sp=max(0,-a);HF.location=(-.028+.03*sp*2,(-.030,-.022,-.034)[j]+.10*sp,pz);HF.rotation_euler=(sp*9,sp*5,(.25,-.35,.12)[j]+sp*3);HF.scale=(1.15,1.15,1.15);z=sm((r-.25)/.8);top(L_((0,.040,0),(-.004,.012,0),z),(.80,.80,.80)[j]-.12*z-(.04*sm((r-1.0)/.8) if j==2 else 0),(.03,-.03,.02)[j],0,7,OF)
    elif s==11:
        use('F')
        for n_,p in SEA.items():tree(p,n_=='dec')
        tree(PF,True);show(SF,'chat2' if t>=T_REPLY else 'chat1' if t>=T_M1 else 'chat0');day(0,'#ffffff',(0,0,0),0,45);fill(FL,OF+V((.4,.75,1.0)),OF,13,.28,'#ffbe74');fill(F2,(0,0,1),OF,0,1,'#ffffff');world('#5f78c8',.60);KY.location=(.070,.125,.0);KY.rotation_euler=(0,0,3.0);HF.location=(-.030,.094,.0008);HF.rotation_euler=(0,0,.12);HF.scale=(1.15,1.15,1.15)
        PF.location=(math.sin(t*130)*.0006*(0<=t-T_REPLY<.16),-.020,.030-.0*r);PF.rotation_euler=(.03,0,-.02);z=OUTC(r/.45);q=sm((t-T_M1)/3);top(L_((0,.002,.03),(0,.014,.03),OUTC((t-T_REPLY)/.25)),.56-.205*z-.010*q-.045*OUTC((t-T_REPLY)/.25),.0,.05,9,OF)
    elif s==12:
        use('B');day(4.4,'#fff4e4',OB,130,42,t,.34);fill(FL,OB+V((-.5,-.4,1)),OB,8,1,'#dfe8ff');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#cfdcff',.45);tree(PH,True);show(SC,'me' if t>=T_ME else 'me0');bz_=0<=t-T_ME<.42;PH.location=(-.004+math.sin(t*140)*.0012*bz_,-.094,.031);PH.rotation_euler=(.02,0,.015+math.sin(t*120)*.006*bz_);HB.location=(.004+math.sin(t*150)*.0005*bz_,PT+.016,.0085);HB.rotation_euler=(.10,-.05,.20+math.sin(t*110)*.03*bz_);z=sm((t-T_ME)/.4);top(L_((0,-.050,.03),(0,-.040,.03),e),.40-.035*z,.0,.05,9,OB)
    elif s==13:
        use('G');road(t);day(4.0,'#fff0d8',OG+V((-.25+.9*r,.1,.1)),215,38,t*2,.5);fill(FL,OG+V((.5,-1.4,1.0)),OG+V((0,0,.2)),24,1,'#eaf0ff');fill(F2,(0,0,1),OG,0,1,'#ffffff');world('#cfdcff',.55);b=.006*math.sin(r*23)*math.exp(-r*1.2);HG.location.z=.072+abs(b)*.8;look(OG+L_((.12,-1.62,.80),(.06,-1.18,.64),OUTC(u))+V((0,0,b)),OG+L_((.0,.10,.33),(0,.10,.255),OUTC(u))+V((0,0,b*.6)),50,fs=8)
    elif s==14:
        table('drop',t);a=t-T_CLICK;u_=min(1,max(0,r/(T_CLICK-CUT[14])));HP.location=(0,0,.115*(1-u_**2.2) if a<0 else 0);HP.rotation_euler=(.9*(1-u_)**1.3*(a<0),-.5*(1-u_)*(a<0),1.5*(1-u_)**1.5*(a<0));
        if a>0:wave(a)
        else:still()
        h=.34+.02*u_-(.012*math.exp(-a*9)*math.cos(a*40) if a>0 else 0)+.20*sm((a-.12)/1.2);top((0,.0-.02*sm(a/1.2),0),h,.0,.26*(1-sm(a/1.2)*.6),6)
    elif s==15:
        table('night',t);HP.location=(0,0,0);HP.rotation_euler=(0,0,0);wave(t-T_CLICK);top(L_((0,-.010,0),(0,-.060,0),e),.78+.19*sm(r/1.9),.0,0,9)
    else:
        table('box',t);still();HP.location=(0,0,0);HP.rotation_euler=(0,0,0);q=OUTC(r/.55);BX.location=(-.5*(1-q),-.690,0);BX.rotation_euler=(0,0,.05+.5*(1-q));NT.location.z=.0520+.10*(1-OUTC((r-.36)/.16)) if r>.36 else 5;top(L_((0,-.60,0),(.004,-.812,0),sm(r/.65)),.98-.03*sm(r/3),.0,0,9)
    return s
def fast(t):return t<1.95 or 3.15<=t<3.95 or 4.62<=t<5.3 or 5.92<=t<7.1 or 7.52<=t<7.75 or 10.75<=t<11.1 or any(c<=t<c+.62 for c in(13.30,14.62,15.60)) or 17.35<=t<17.8 or 18.93<=t<19.3 or 21.93<=t<22.42 or 22.75<=t<27.85
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=864,1536
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(wt(float(q)));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc),int(H_*sc),7);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(wt(i/FPS));shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in ([q for q in sys.argv[2:4] if q!='all'] or (0,LEN)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=wt(i/FPS)
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
