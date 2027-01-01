import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set18.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.55;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=47.25
# 0 beep! | 1 my phone is silent | 2 through the wall | 3 the note | 4 I'll do his breakfast | 5 I set an alarm | 6 nine alarms | 7 what was that one? | 8 the empty bowl | 9 the building | 10 It was Trevor | 11 reminding me | 12 Memopai | 13 ping | 14 full bowl | 15 three alarms | 16 the end
CUT=[0,.92,2.42,4.62,6.88,8.45,11.75,15.12,18.15,21.55,24.98,26.70,29.65,35.10,36.42,37.68,42.60]
T_SAVE=10.62;T_HL=13.75;T_OFF=16.72;T_LOOK=20.55;MT=[21.75,22.25,22.75,23.30,23.85];T_LIFT=28.32;T_C1,T_C2=33.55,34.45;T_PING=35.27;AL3=[38.75,39.25,39.75];T_GOT=45.80
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def drop(a,h=.5,d=.2):return h*max(0,1-a/d)**2*(a<d)+.010*abs(damp(a-d,9,24))*(a>=d) if a>=0 else 9
PER_=.62
def bp_(a):   # how far the beak is open while he beeps: three quick ones, a rest
    if a<0:return 0
    p=a%PER_;return max([math.sin(pi*min(1,max(0,(p-q)/.105)))**.6 if q<=p<q+.105 else 0 for q in(0,.155,.31)])
def lights(m,t=0,cut=False):
    lamp=dict(ny=1,oct=0,cold=0,noon=0,dec=.8)[m];B_(shm,'Emission Color').default_value=lin('#ffb27a');B_(shm,'Emission Strength').default_value=1.1*lamp;point(P1o,(.47,.10,.17),2.6*lamp if lamp else 0,'#ffb070',.09);point(P2o)
    tree(NYD,m=='ny');tree(NHT,m=='ny');fill(F3,(0,0,1),(0,0,0),0,.5,'#ffffff')
    if m=='ny':day(1.5,'#ff9a7a',(.12,.5,.35),-62,16,t,.62);world('#5a68c8',.42);fill(FL,(-.75,-1.25,.75),(0,0,.2),17,.45,'#ffd9b0');fill(F2,(.75,.15,.75),(0,0,.25),7,.3,'#8fb4ff')
    if m=='oct':day(5.2,'#ffd9a0',(.10,.5,.32),-58,24,t,.62);world('#dfe9ff',.50);fill(FL,(-.75,-1.25,.8),(0,0,.2),10,.5,'#fff0dc');fill(F2,(.7,.2,.8),(0,0,.25),6,.3,'#ffe2b0')
    if m=='noon':day(3.9,'#fff0d0',(.05,.5,.30),-70,34,t,.62);world('#e6f0ff',.42);fill(FL,(-.7,-1.25,.8),(0,0,.2),8,.5,'#fff4e6');fill(F2,(.7,.2,.8),(0,0,.25),7,.3,'#ffffff')
    if m=='dec':day(2.2,'#ffc08a',(.12,.5,.35),-60,18,t,.62);world('#aab8ff',.46);fill(FL,(-.75,-1.25,.75),(0,0,.2),12,.45,'#ffe3c4');fill(F2,(.75,.15,.75),(0,0,.25),7,.3,'#9fc0ff')
    if m=='cold':day(0,'#ffffff',(0,0,0),0,40);world('#9db4dc',.50);fill(FL,(-.7,-1.1,.9),(.1,0,.1),7,.6,'#dfe8ff');fill(F2,(.8,.1,.6),(.1,0,.1),5,.4,'#8fb0ff')
def roomA(m,t,cut=False):
    use('A');lights(m,t,cut);tree(BRK,cut);tree(BWL,True);seeds(9);tree(BH,False);tree(SP1,False);tree(SP2,False);BWL.location=(.212,-.062,-.010);BWL.rotation_euler=(0,0,-.16);MP.location=(0,.016,.092)
    for b_,x,y,ph,v,s_ in CF:b_.hide_render=m!='ny'
    if m=='ny':
        for b_,x,y,ph,v,s_ in CF:z=.62-((t*v*.6+ph)%1)*1.3;b_.location=(x+.02*math.sin(t*2+s_),y,z);b_.rotation_euler=(t*3+s_,t*2.3+s_,s_)
def phoneP(k,bed,z,at=(0,.012),bz=0,rot=0,h0=.300,h1=.226):
    use('P');base(bed);show(SCR,k);PH.location=(bz,0,0);at=V((60+at[0],at[1],0));h=h0+(h1-h0)*z;co.location=at+V((0,0,h));co.rotation_euler=(0,0,rot);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
    point(P1o);point(P2o);day(0,'#ffffff',(0,0,0),0,40);world('#e6ecff',.46);fill(FL,(60.45,.5,.8),(60,0,0),5.0,.35,'#ffe6c4');fill(F2,(59.4,-.3,.7),(60,0,0),2.2,.3,'#9fb8ff');fill(F3,(60,0,1),(60,0,0),0,.5,'#ffffff')
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];br=math.sin(t*3.0);bl=lambda *q:1 if any(a<=t<a+.12 for a in q) else 0
    if s==0:
        roomA('ny',t);b=bp_(t);trevor(TV,x=0,yaw=.52,hy=-.22,hp=-.16+.10*b,hr=.05,hup=.010*b,beak=b,flap=.10*b,tail=.03*math.sin(t*20)*b,puff=.4+.5*b,hat=True,pup=1-.35*b);z=OUTC(r/1.2);look(L_((-.05,-.74,.33),(-.03,-.60,.325),z),L_((.0,-.02,.305),(.005,-.03,.310),z),50,None,3.2)
    elif s==1:
        roomA('ny',t);trevor(TV,on=False);show(MPR,'ny');duv(br);point(P1o);world('#4656b8',.55);fill(FL,(-1.05,-.8,.6),(-.62,.1,-.02),5.5,.35,'#a9b8ff');fill(F2,(-.42,.35,.5),(-.62,.1,-.02),2.5,.2,'#ffb48a');day(0,'#fff',(0,0,0),0,40) if False else None;z=OUTC(r/1.6);look(L_((-.540,-.46,.045),(-.550,-.36,.025),z),L_((-.590,.115,-.030),(-.585,.115,-.030),z),50,None,3.5)
    elif s==2:
        roomA('ny',t,True);b=bp_(t-2.44);show(MPR,'ny');duv(br);trevor(TV,x=-.150,yaw=-.62,hy=-.30,hp=-.10+.12*b,hup=.012*b,beak=b,flap=.22*b,puff=.4+.4*b,hat=True,tail=.04*b);fill(F3,(-1.25,-1.5,.9),(-.8,.2,-.1),15,.6,'#8fa2ff');fill(FL,(-.02,-1.9,.75),(-.10,0,.2),26,.35,'#ffdcb4');point(P2o);z=OUTC(r/1.5);look(L_((-.355,-2.40,.14),(-.355,-2.12,.15),z),L_((-.355,0,.06),(-.355,0,.09),z),50,None,9)
    elif s==3:
        use('C');point(P1o);point(P2o);day(4.6,'#ffe0ae',(40.02,.02,0),-64,46,t,.34);world('#dfe9ff',.48);fill(FL,(39.4,-.5,.8),(40,0,0),4.5,.3,'#fff0dc');fill(F2,(40.6,.4,.6),(40,0,0),2.5,.3,'#bcd0ff');fill(F3,(40,0,1),(40,0,0),0,.5,'#ffffff')
        a=t-4.62;NOT.location=(.0,.0,drop(a+.10,.10,.2));NOT.rotation_euler=(0,0,.05+.10*damp(a-.1,6,18));k=t-5.38;tree(KY,k>-.2);KY.location=(-.082,-.122,drop(k+.2,.25,.2));KY.rotation_euler=(0,0,.25+.35*damp(k,6,20));k=t-6.02;tree(TIN,k>-.2);TIN.location=(.072,.122,drop(k+.2,.3,.2));TIN.rotation_euler=(0,.07*damp(k,8,26),.12);tree(CBW,False)
        for i,o in enumerate(CSD):o.hide_render=t<6.04;o.location.z=.003+.03*abs(damp(t-6.02,7,18+i))*(t>6.02)
        z=OUTC(r/2.0);look(L_((40.0,-.47,.60),(40.0,-.40,.52),z),(40.0,.012,.0),50,None,8)
    elif s==4:
        roomA('oct',t);q=t-7.05;seeds(q);k=back((t-7.12)/.28);n_=.5*math.sin(t*9)*(t>7.9);trevor(TV,x=.022,yaw=.55*k,hy=.35*k-.45*sm((t-7.95)/.25),hp=.42*k-.5*sm((t-7.95)/.25),hr=.18*n_,lid=.0,puff=.3,flap=.10*max(0,damp(t-7.95,3,16)),pup=1-.3*k);z=OUTC(r/1.5);look(L_((.10,-1.02,.26),(.10,-.92,.24),z),L_((.118,0,.150),(.118,0,.150),z),48,None,5)
    elif s==5:
        i=int(min(5,max(0,(t-8.72)/.21)));tp=0<=t-T_SAVE<.12;phoneP('w%d'%i,'bed',sm(r/1.0),at=(0,.002),h1=.232);PH.scale=(1-.012*tp,)*2+(1,)
    elif s==6:
        i=int(min(9,max(1,(t-11.80)/.095+1)));phoneP('n10' if t>=T_HL else 'n%d'%i,'bed',sm((t-T_HL+.1)/.7)*.55 if t>T_HL-.1 else 0,at=(0,.004+.010*sm((t-T_HL+.1)/.7)),h0=.258,h1=.212);PH.scale=(1,1,1)
    elif s==7:
        roomA('oct',t,True);on=t<T_OFF;show(MPR,('rgp' if (t%.62)<.40 and int((t%.62)/.07)%2 else 'rg') if on else 'off');duv(br);MP.location=(.0022*math.sin(t*150)*on,.016,.092);k=sm((t-15.25)/.35);w=sm((t-T_OFF-.25)/.30)
        trevor(TV,x=-.180-.030*k,yaw=-1.25,hy=.10-.15*k+.75*w,hp=-.02+.05*math.sin(t*20)*on,hr=.30*k*(1-w),lid=.0+.0*k,puff=.2,roll=-.10*k*(1-w));point(P2o,(-.565,-.05,.0),.9 if on else 0,'#ff7a4a',.05);fill(F3,(-1.2,-1.6,.9),(-.8,.2,-.1),12,.6,'#ffe0c0');fill(FL,(.05,-1.9,.8),(-.12,0,.2),14,.4,'#fff0dc');z=sm(r/3.0);look(L_((-.375,-2.12,.14),(-.375,-1.86,.13),z),L_((-.375,0,.08),(-.375,0,.10),z),50,None,9)
    elif s==8:
        roomA('cold',t);seeds(None);k=OUTC((t-T_LOOK)/.35);h=sm((t-18.35)/.5);trevor(TV,x=.045,yaw=.80,lean=.10*h*(1-.6*k),hy=.05+(-.95)*k,hp=.62*h-.62*k-.05*k,hr=.16*k,hup=-.030*h*(1-k),lid=.12+.80*bl(19.85,21.15),puff=0,tail=0);z=sm(r/3.4);look(L_((.22,-.90,.46),(.185,-.77,.37),z),L_((.128,-.03,.115),(.122,-.03,.140),z),46,None,4.2)
    elif s==9:
        i=sum(t>=q for q in MT);b=any(0<=t-q<.22 for q in MT);PH.scale=(1,1,1);phoneP('m%d'%i,'desk',sm(r/1.2),at=(0,.003),bz=.0009*math.sin(t*140)*b,h1=.232)
    elif s==10:
        roomA('noon',t);seeds(None);b=bp_(t-25.0) if t<26.25 else 0;sh=.004*b;trevor(TV,yaw=.42,hy=.16+.10*math.sin(t*9)*(t<26.2)-.62*sm((t-26.25)/.15),hp=-.40+.10*b+.34*sm((t-26.25)/.15),hup=.014*b,beak=b,flap=.55*b+.15*(t<26.2),puff=.6+.6*b,pup=.55+.45*(t>26.25),tail=.05*b);z=OUTC(r/.5);look(V((sh*math.sin(t*90),0,sh*math.cos(t*70)))+L_((.03,-1.0,.30),(.02,-.66,.31),z),L_((0,0,.25),(0,-.03,.285),z),50,None,4)
    elif s==11:
        roomA('noon',t);tree(BWL,False);k=back((t-T_LIFT)/.30) if t>T_LIFT else 0;q=OUTC((t-26.72)/.22);wg=.05*math.sin(t*7)*(t>28.7);trevor(TV,yaw=.0,hy=-.10+.10*math.sin((t-26.7)*2.2)*(1-k)+wg,hp=.10*(1-k)-.20*k+.15*(1-q),hr=.10*(1-k)+wg,beak=.30,lid=.06+.86*bl(27.45,29.1),puff=.25,flap=.06*k,bowl=True);BH.location=(0,-.118,-.086);BH.rotation_euler=(.30+.06*math.sin(t*6)*math.exp(-r*1.5),0,0);z=OUTC(r/1.6);look(L_((.02,-1.05,.24),(.01,-.86,.26),z),L_((0,-.05,.20),(0,-.07,.235),z),50,None,5)
    elif s==12:
        KS=TXN;i=int(min(12,1+max(0,(t-29.95)/.27)));PH.scale=(1,1,1);b=0<=t-T_C2<.12;phoneP('c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KS[i],'cloth',sm((t-29.8)/2.2),bz=.0006*math.sin(t*130)*b)
    elif s==13:
        roomA('oct',t);trevor(TV,on=False);on=t>=T_PING;b=0<=t-T_PING<.40;show(MPR,'a1' if on else 'a0');MP.location=(.0014*math.sin(t*140)*b,.016,.092);duv(br);point(P1o,(-.565,-.03,.03),(.5+.9*OUTC((t-T_PING)/.1)) if on else .2,'#d8ffe8',.03);fill(FL,(-1.05,-.8,.6),(-.62,.1,-.02),6,.35,'#fff0dc');fill(F2,(-.42,.35,.5),(-.62,.1,-.02),3,.2,'#ffe0b0');z=OUTC(r/1.0);look(L_((-.555,-.33,.030),(-.559,-.215,.005),z),L_((-.575,.115,-.028),(-.567,.115,-.028),z),50,None,4)
    elif s==14:
        roomA('oct',t);seeds((t-36.40)*1.15);k=back((t-36.46)/.22);n_=math.sin(t*17);trevor(TV,x=.022,yaw=.50,hy=.22,hp=.32*k+.10*n_*(t>36.7),hr=.10*n_*(t>36.7),puff=.6,flap=.30*max(0,n_)*(t>36.65),hup=.010*n_,pup=.7);z=OUTC(r/1.0);look(L_((.115,-.94,.32),(.115,-.82,.285),z),L_((.112,0,.135),(.114,0,.138),z),48,None,5)
    elif s==15:
        roomA('dec',t);i=sum(t>=a for a in AL3);a=t-(AL3[i-1] if i else 99);b=max(0,math.sin(pi*min(1,max(0,a)/.12)))**.6 if i and a<.12 else (max(0,math.sin(pi*min(1,(a-.16)/.12)))**.6 if i and .16<=a<.28 else (.8*abs(math.sin(a*26)) if i==3 and a<.42 else 0));dn=OUTC((t-40.15)/.30)
        trevor(TV,yaw=[0,-.35,.35,0][i]*(1-dn),hy=[.75*(1-sm((t-37.95)/.22))+.0,-.25,.25,0][i]*(1-dn)+.10*dn,hp=-.12+.10*b+.25*(1-sm((t-37.95)/.22)),hup=.012*b,hr=[0,.1,-.1,0][i]*(1-dn)+.42*sm((t-40.78)/.6),beak=b,flap=.25*b,puff=.4+.4*b*(1-dn),lid=.05+.87*bl(38.30,40.50,41.85),pup=1-.3*b);z=sm((t-40.2)/1.8);look(L_((.02,-.96,.30),(.01,-.62,.31),z),L_((.03,0,.235),(.0,-.03,.295),z),50,None,4)
    else:
        roomA('ny',t);b=max(0,math.sin(pi*min(1,max(0,(t-T_GOT)/.16))))**.6*(t>=T_GOT)+max(0,math.sin(pi*min(1,max(0,(t-T_GOT-.24)/.30))))**.6*(t>=T_GOT+.24);w=.5*math.sin(t*2.2);trevor(TV,x=.0,yaw=.30+.05*w,hy=-.26-.05*w,hp=-.05+.06*b,hr=.12*math.sin(t*1.7)+.10*b,hup=.010*b,beak=b,lid=.0+.92*bl(43.4,44.75),puff=.3,flap=.12*b,hat=True);z=OUTC(r/2.2);look(L_((.03,-.95,.235),(.070,-1.22,.170),z),L_((.04,0,.215),(.068,0,.112),z),50,None,5)
    return s
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS)
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),8):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(i/FPS);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
