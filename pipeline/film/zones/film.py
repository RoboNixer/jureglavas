import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set20.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.28;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=49.0
# 0 the house | 1 hall clock goes back | 2 the oven | 3 living-room clock, twice | 4 always six | 5 he loves that room | 6 7 8 three dinners | 9 the vet | 10 the wall | 11 chat | 12 worried dog | 13 ping | 14 the oven, an hour | 15 six everywhere | 16 three scoops | 17 the bedroom | 18 your oven
CUT=[0,4.55,6.35,8.75,11.60,13.50,16.06,18.36,20.78,23.30,26.66,30.05,33.42,34.70,36.02,37.50,38.42,41.60,43.55]
T_PING=35.56
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
MO=dict(k=('#ffb070',62,'#3b4fa8'),h=('#e59aff',46,'#5a3a9a'),l=('#ffcf80',36,'#ffb060'),b=('#9fb4ff',50,'#4a5ac8'))
def house(m='zones',cx=0,t=0,sun=0,fr=1.0):
    use('A');tree(TWE,True);tree(NTE,m=='zones');point(P1o);point(P2o);B_(SHM,'Emission Strength').default_value=0;B_(SH2,'Emission Strength').default_value=0
    for k,o in PL.items():
        o.hide_render=abs(XS[k]-cx)>2.3;c,e,_=MO[k]
        if m=='same':c,e='#ffc68a',56
        o.data.energy=e;o.data.color=lin(c)[:3]
    near=min(XS,key=lambda k:abs(XS[k]-cx))
    if m=='zones':
        w=[max(0,1-abs(XS[k]-cx)/2.2) for k in XS];s_=sum(w);amb=sum((np.array(lin(MO[k][2])[:3])*q for k,q in zip(XS,w)),np.zeros(3))/s_;bg.inputs[0].default_value=(*[float(q) for q in amb],1);bg.inputs[1].default_value=.55
        fc=sum((np.array(lin({'k':'#ffd9b8','h':'#e6c8ff','l':'#ffe6b8','b':'#cfd8ff'}[k])[:3])*q for k,q in zip(XS,w)),np.zeros(3))/s_
    else:world('#8a7ab8',.62);fc=np.array(lin('#ffe2c4')[:3])
    fill(FL,(cx-1.2,-4.3,1.7),(cx,-.7,.5),62*fr,1.1,'#ffffff');FL.data.color=[float(q) for q in fc];fill(F2,(cx+1.5,-3.4,.9),(cx,-.8,.4),16*fr,.8,'#ffffff');F2.data.color=[float(q) for q in fc];fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff')
    k=max(0,1-abs(cx-4.4)/1.5)*sun;day(4.4*k,'#ffc468',(4.35,-.30,1.0),-122,22,t,1.25)
    if near=='b' or cx>5:B_(SH2,'Emission Strength').default_value=1.6;point(P1o,(6.385,-.24,.93),10,'#ffb870',.08)
    if m=='same' and near=='l':B_(SHM,'Emission Strength').default_value=1.6
def clocks(k=6,h=6,l=6,t=0,led=None,g=2.6):
    oven(led or ('o18' if k==6 else 'o19'),g);HD_.set(h);LD.set(l);q=(t*2)%1;BD.set(6.0,30+(1.2*math.exp(-q*7)*math.cos(q*28)*4 if q<.9 else 0));PEN.rotation_euler=(0,.16*math.sin(t*pi*2/1.05),0)
def nohands():
    for i in range(3):hand(i)
    glove(0);glove(1);tree(MAN,False)
def cam_(x,y,z,tx,ty,tz,lens,fs=8):look((x,y,z),(tx,ty,tz),lens,None,fs)
def wide(x,dz=0,lens=63,y=-5.4):cam_(x,y,.715+dz,x,-.95,.555+dz,lens,9)
BY=-1.12
def setbowls(sh,t=0):
    bowls(sh)
    for k,(e,K_) in BW_.items():e.location=(XS[k]+.30,BY,0)
def feed(i,k,r,d,fat,led):   # the same picture three times: clock, scoop, bowl, dog
    x=XS[k];house('zones',x,CUT[6]+r,1);clocks(6,6,6,r,'o18');setbowls({k:0});e,K_=BW_[k];tp=.62;u=sm((r-tp+.18)/.22);out=sm((r-1.72)/.35);inn=1-OUTC(r/.45);loc=V((x+.335,BY+.05,.50))+V((.55,-.05,.48))*(inn+out*1.2);tip=2.05*u*(1-sm((r-1.66)/.25));hand(i,loc,tip,1,u<.55);K_.pour(r-tp,tuple(lip((x+.335,BY+.05,.50))-V((x+.30,BY,0))),.62)
    a=sm((r-1.25)/.28);norman(x-.14,BY,0,0,fat,neck=-.16*(1-a)+1.02*a,head=-.30*(1-a)+.30*a,look=(.1,.35*(1-a)),lid=.10+.25*a,wag=.55*math.sin(r*26),tail=1.0,chew=(r*5 if r>1.5 else 0),ear=.25*(1-a),tong=0,br=math.sin(r*6));z=sm(r/d);wide(x+.05,.02,64+3*z)
def kit(t,t0,g=.045):return 0
def pose(t,half=None):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];nohands();NTE.location.x=.098 if s in(2,14) else .165
    if s==0:
        u=(t-.50)/3.62;u=min(1,max(0,u));e=u*u*(3-2*u)*.35+u*.65;dx=-.14+6.60*e;v=0<u<1;cx=max(.03,min(6.62,dx+.10));house('zones',cx,t,1);clocks(7,6,5,t,'o19');setbowls(dict(k=.62,h=1,l=1,b=1));K=BW_['k'][1];K.full(.62,t if t<.45 else 0)
        y=BY+.34*sm((t-.40)/.35)-.34*sm((t-3.95)/.25);yw=.55*math.sin(pi*sm((t-.36)/.45))*(t<.9)-.5*math.sin(pi*sm((t-3.85)/.40))*(t>3.8);hd=1-sm((t-.34)/.20)+sm((t-4.12)/.20)
        norman(dx,y,yw,0,.5,gait=(dx+.14)/.44 if v else None,neck=1.02*hd-.05*(1-hd),head=.30*hd,lid=.15,ear=.15+.35*abs(math.sin((dx)/.44*2*pi))*(v),earsw=-.35*v,wag=.5*math.sin(t*22),tail=.85,chew=t*6 if (t<.35 or t>4.25) else 0,tong=.6*(v and hd<.3));wide(cx,0)
    elif s==1:
        house('zones',2.2,t,0);a=sm((t-4.85)/1.10);h=7-a;clocks(7,h,6,t);norman(on=False);setbowls({});th=(h%1)*2*pi;th=0 if a in(0,1) else th;p=V((2.2+.150*math.sin(th),-.395,CZ+.150*math.cos(th)));o=sm((t-5.98)/.25);i_=1-OUTC(r/.25);glove(1,p+V((.5,-.25,-.55))*(o+i_)+V((.030,-.02,-.045)),(.42,-.45,-.79),.2);z=OUTC(r/1.8);cam_(2.2+.16*(1-z),-2.35,1.30,2.2,-.34,1.15,62+4*z,6)
    elif s==2:
        house('zones',0,t,0);PR=[6.95,7.38,7.82,8.28];k=sum(t>=q for q in PR);clocks(7,6,6,t,['o19','opz','oeg','ohp','o19'][k]);norman(on=False);setbowls({});pr=max([math.exp(-((t-q)/.055)**2) for q in PR]);i_=1-OUTC(r/.35);glove(0,V((.245,-.735,1.160))+V((.3,-.3,-.45))*i_+V((-.012,.060,.020))*pr,(.38,-.62,-.68),.3);OK_[1].rotation_euler=(0,.6*k,0);z=r/d;cam_(.10-.06*z,-2.15,1.14,.02,-.62,1.07,61+5*z,7)
    elif s==3:
        house('zones',4.4,t,1);a=sm((t-9.00)/.75);b=sm((t-10.45)/.75);h=7-a-b;clocks(7,6,h,t);norman(on=False);setbowls({});th=(h%1)*2*pi
        p=V((4.4+.150*math.sin(th),-.16,1.235+.150*math.cos(th)))
        if t<10.15:o=sm((t-9.80)/.28);i_=1-OUTC(r/.25);glove(1,p+V((-.6,-.25,-.55))*(o+i_)+V((-.030,-.02,-.045)),(-.45,-.45,-.77),-.2)
        else:o=sm((t-11.25)/.28);i_=1-OUTC((t-10.16)/.28);glove(0,p+V((.6,-.25,-.55))*(o+i_)+V((.030,-.02,-.045)),(.45,-.45,-.77),.2)
        z=r/d;cam_(4.4,-2.85+.15*z,1.26,4.4,0,1.10,56,7)
    elif s==4:
        house('zones',6.6,t,0);clocks(7,6,5,t);norman(on=False);setbowls({});z=OUTC(r/2);cam_(6.6+.30-.08*z,-1.95+.15*z,.98,6.59,-.36,.775,55,6)
    elif s==5:
        house('zones',6.6,t,0);clocks(7,6,5,t);setbowls(dict(b=0));BW_['b'][0].location=(6.98,-1.20,0);tl=.10*math.sin(pi*sm((t-14.3)/.9));norman(6.28,-.86,.52,0,.5,sit=1,neck=-.10,head=-.42,hyaw=.25,roll=tl*1.6,look=(.3,.25),lid=.08,ear=.30,wag=.75*math.sin(t*24),tail=.35,br=math.sin(t*6));z=sm(r/d);wide(6.52,.06,66+5*z)
    elif s==6:feed(0,'k',r,d,0,'o18')
    elif s==7:feed(1,'h',r,d,.5,'o18')
    elif s==8:feed(2,'l',r,d,1,'o18')
    elif s in(9,10):
        use('V');norm=dict(x=30,y=0,z=0,fat=1);point(P1o);point(P2o);day(0,'#ffffff',(0,0,0),0,40);[setattr(o,'hide_render',True) for o in PL.values()];world('#dff4f4',.75);fill(FL,(29.0,-2.6,1.9),(30,0,.2),52,.9,'#fffaf0');fill(F2,(31.6,-1.4,1.3),(30,.1,.2),16,.6,'#d8f0ff');fill(F3,(30.3,.1,2.2),(30.2,.9,.9),14,.6,'#ffffff')
        scale_('kg0' if t<23.75 else 'kg1' if t<24.15 else 'kg2')
        if s==9:
            j=.006*damp(t-23.32,5,30);e=sm((t-25.8)/.3);norman(**norm,neck=.02,nyaw=-.25*e,hyaw=-.35*e,head=-.03,look=(-.45*e,.1),lid=.16,ear=.10,wag=.28*math.sin(t*14)*(1-e),tail=.75,br=1.3*math.sin(t*5));NO.location.z=-j;z=sm(r/d);cam_(30.02,-3.35+.12*z,.37,30.03,0,.26,49,8)
        else:
            e=sm((t-28.52)/.12);a=sm((t-28.72)/.62);norman(**norm,nyaw=-.50+.85*a,hyaw=-.72+1.45*a,head=.02-.10*a,look=(-.1+.60*e*(1-.6*a),.02+.10*a),lid=.20+.10*a-.1*math.exp(-((t-27.6)/.08)**2)*0+.75*math.exp(-((t-27.5)/.06)**2),ear=.08,wag=0,tail=.35,br=1.2*math.sin(t*4.5));z=sm(r/3);cam_(30.70-.03*z,-1.42+.10*z,.44,30.30,-.02,.325,50,7)
    elif s==11 and 31.05<=t<31.85:   # he has no idea
        house('zones',0,t,0);clocks(6,6,6,t,'o18');setbowls(dict(k=.8));BW_['k'][1].full(.8,t);norman(-.14,BY,0,0,1,neck=1.0+.03*math.sin(t*19),head=.30,lid=.45,ear=.05,earsw=.10*math.sin(t*19),wag=.75*math.sin(t*27),tail=1,chew=t*6);z=(t-31.05)/.8;cam_(.34,-3.10+.15*z,.50,.18,-1.0,.27,58,7)
    elif s==11 and not 31.05<=t<31.85:
        use('P');norman(on=False);PHO.rotation_euler=(0,0,0);PHO.location=(0,0,0);i=int(min(13,max(0,(t-30.30)/.155)));k='c2' if t>=32.98 else 'c1' if t>=32.55 else 'k%d'%TXN[i];show(SCRP,k);z=sm(r/2.4);h=.272-.040*z;co.location=V((60,.010,h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
        point(P1o);point(P2o);[setattr(o,'hide_render',True) for o in PL.values()];day(0,'#ffffff',(0,0,0),0,40);world('#aeb8f0',.40);fill(FL,(60.45,.5,.8),(60,0,0),5.0,.35,'#ffce9a');fill(F2,(59.4,-.3,.7),(60,0,0),2.2,.3,'#8fa4ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff')
    elif s==12:
        house('zones',0,t,0);clocks(6,6,6,t,'o18');setbowls(dict(k=.7));e=sm((t-33.62)/.16);norman(-.14,BY,0,0,1,neck=1.0-1.12*e,nyaw=-.30*e,hyaw=-.55*e,head=.30-.36*e,look=(-.25*e,.1*e),lid=.3-.28*e,ear=.42*back((t-33.66)/.22)*(t>33.66),wag=.5*math.sin(t*26)*(1-e),tail=1-.3*e,chew=t*5*(1-e));z=sm(r/d);cam_(.34,-3.10+.25*z,.50,.18,-1.0,.27,58,7)
    elif s==13:
        use('P');show(SCRP,'l1' if t>=T_PING else 'l0');b=0<=t-T_PING<.4;PHO.location=(.047+.0012*math.sin(t*150)*b,-.10,.083);PHO.rotation_euler=(pi/2-.20,0,-.10);o=sm((t-T_PING-.05)/.12);norman(59.485,.085,-.06,-.095,1,neck=.95-.05*o,head=.10-.10*o,look=(-.45,.05),lid=.97-.90*o,ear=.55*o,wag=0,tail=.2,br=.8*math.sin(t*3))
        [setattr(q,'hide_render',True) for q in PL.values()];point(P1o);day(0,'#ffffff',(0,0,0),0,40);world('#c8c0f0',.45);fill(FL,(60.4,-.9,.8),(60,0,.05),7.5,.35,'#ffdcb0');fill(F2,(59.5,-.5,.6),(60,0,.05),3.0,.3,'#a8b8ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff');point(P2o,(60.03,-.10,.12),.05 if t<T_PING else .22,'#ffc0a0',.03)
        z=OUTC(r/1.3);cam_(60.024,-.57+.03*z,.155,60.019,0,.066,50,11)
    elif s==14:
        house('zones',0,t,0);k=t>=36.86;clocks(6,6,6,t,['o19','oer','o19','ohp'][int(t*9)%4] if t<36.80 else 'o18',2.6+2.2*math.exp(-max(0,t-36.86)*5)*k);norman(on=False);setbowls({});tree(MAN,True);MAN.location=(-.10,-.735,-.585);tree(TWE,False);pr=abs(math.sin(t*19))*(t<36.8);sl=sm((t-37.02)/.4);glove(0,V((.245,-.735,1.160))+V((-.012,.060,.020))*pr+V((.02,-.03,-.42))*sl,(.38,-.62,-.68),.3);z=OUTC(r/1.2);cam_(.05,-2.30,1.12,-.01,-.62,1.05,58+3*z,7)
    elif s==15:
        sx={'a':0,'b':2.2,'c':4.4}[half or 'a'];house('same',sx,t,0);clocks(6,6,6,t,'o18');norman(on=False);setbowls({});q=1-.05*damp(r,6,24);z=sm(r/d)
        if half in(None,'a'):cam_(0,-2.3,1.290,0,-.62,1.290,110*q,8)
        if half=='b':cam_(2.2,-2.3,1.235,2.2,-.34,1.235,106*q,8)
        if half=='c':cam_(4.4,-2.5,1.235,4.4,0,1.235,92*q,8)
    elif s==16:
        x=2.2;house('same',x,t,0);clocks(6,6,6,t,'o18');setbowls(dict(h=0));e,K_=BW_['h'];e.location=(x+.30,BY,0);A0=[38.52,38.78,39.04];w=[1-OUTC((t-q)/.30) for q in A0];gone=sm((t-40.50)/.40);sh=[.006*damp(t-q-.25,5,26) for q in A0]
        tp=40.86;u=sm((t-tp+.18)/.22);l0=V((x+.335,BY+.05,.50));hand(0,l0+V((.60,-.05,.50))*w[0]+V((0,0,sh[0])),2.05*u,1,u<.55);K_.pour(t-tp,tuple(lip((x+.335,BY+.05,.50))-V((x+.30,BY,0))),.55)
        hand(1,V((x-.33,BY-.02,.62))+V((-.70,-.05,.55))*(w[1]+gone*1.1)+V((0,0,sh[1])),0,-1,True);hand(2,V((x+.16,BY-.05,.84))+V((.62,-.05,.55))*(w[2]+gone*1.1)+V((0,0,sh[2])),0,1,True)
        g=sm((t-38.75)/.18)*1.0;yaw_=[(38.4,.0),(38.72,0.0),(39.0,-.9),(39.35,0.1),(39.75,-.8),(40.15,.15),(40.6,-.1)];yy=np.interp(t,[q[0] for q in yaw_],[q[1] for q in yaw_]);norman(x-.14,BY,0,0,1,neck=-.18,nyaw=yy*.5,hyaw=yy*.6,head=-.34+.1*(t>40.6),look=(.1,.4),lid=.04,ear=.35+.2*math.sin(t*9)*(t<40.5),wag=.75*math.sin(t*(27 if t<40.55 else 10))*(1 if t<40.55 else .5),tail=1.05,tong=.7*(t<40.5),br=2*math.sin(t*16));z=sm(r/d);wide(x+.02,.03,62+3*z)
    elif s==17:
        house('zones',6.6,t,0,.55);clocks(6,6,6,t);PL['b'].data.energy=26;setbowls(dict(b=.10));BW_['b'][0].location=(6.94,-1.10,0);norman(6.56,-1.14,pi/2-.10,0,1,sit=1,neck=-.10,head=-.30,roll=.16*math.sin(pi*sm((t-42.5)/.9)),look=(0,.2),lid=.1,ear=.25,wag=.70*math.sin(t*15),tail=.10,br=math.sin(t*5));z=sm(r/d);wide(6.60,.05,70+7*z)
    else:
        house('zones',0,t,0);tree(NTE,False);bl=(t-43.55)%1.0<.74;oven('o00' if bl else 'off',3.0);HD_.set(6);setbowls(dict(k=0));BW_['k'][0].location=(.50,-1.32,0);a=sm((t-45.05)/.35);ti=sm((t-45.80)/.22)
        norman(-.13,-1.05,-.10,0,.5,neck=-.16*(1-a)-.04*a,nyaw=.55*(1-a)-.42*a,hyaw=.75*(1-a)-.78*a,head=-.52*(1-a)+.02*a,roll=.36*ti,look=(.3*(1-a)-.05*a,.3*(1-a)),lid=.10,ear=.15+.32*ti,wag=.65*math.sin(t*20),tail=.95,tong=.8*ti,br=1.5*math.sin(t*9));k=sm((t-44.95)/.95);z=sm((t-46)/3);point(P2o,(.55,-2.6,.75),8*a+2,'#ffe2c0',.25)
        cam_(.04+.06*k,-4.3+1.15*k+.15*z,1.02-.60*k,.055-.015*k,-.9,.60-.56*k,58,8)
    return s
def out_(t,p,w,h,spp):
    if CUT[15]-1e-6<=t<CUT[16]-1e-6:
        from PIL import Image
        hh=[int(h*.335)//2*2]*2;hh.append(h-sum(hh));im=Image.new('RGB',(w,h));y=0
        for k,q in zip('abc',hh):pose(t,k);shoot(p[:-4]+k+'.tmp.jpg',w,q,spp);im.paste(Image.open(p[:-4]+k+'.tmp.jpg'),(0,y));y+=q;os.remove(p[:-4]+k+'.tmp.jpg')
        im.save(p,quality=95)
    else:pose(t);shoot(p,w,h,spp)
FAST=[(0,4.55),(6.35,8.75),(16.06,17.6),(18.36,19.9),(20.78,22.3),(28.5,29.4),(33.5,34.0),(35.5,35.9),(36.02,37.4),(37.5,37.9),(38.42,39.5),(40.4,41.5),(4.55,6.35),(8.75,11.60),(13.5,16.06),(17.6,18.36),(19.9,20.78),(22.3,23.3),(31.05,31.85),(33.42,34.7),(38.42,47.6)]   # 24 fps here, 12 elsewhere
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();out_(float(q),f"p_{float(q):05.2f}.jpg",int(720*sc)//2*2,int(1280*sc)//2*2,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS,'a')
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):out_(i/FPS,f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):out_(t,p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
