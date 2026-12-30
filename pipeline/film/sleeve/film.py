exec(open('set11.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.62
FPS=24;END=42.0;XC=[7.39,9.14,22.92,23.36,25.9,28.0,29.90,32.22]
# 0 hook | 1 the snake across the room | 2 blueprint | 3 Grandad's chat | 4 from above | 5 cat flap, garden, bus stop | 6 the cuff on the bench | 7 'you said tonight' | 8 Memopai | 9 ping | 10 tape | 11 61 cm | 12 jumper | 13 gnome, 14 postbox, 15 bus stop | 16 socks
CUT=[0,3.25,4.82,6.84,10.18,13.98,19.90,22.62,25.12,29.00,30.42,31.98,32.78,35.02,35.66,36.30,37.20]
OB,OC,OD=V((40,0,0)),V((60,0,0)),V((80,0,0))
def L_(a,b,u):return V(a).lerp(V(b),u)
def ph(t,k,o=(0,0,0),rz=0,buzz=0):use('C');show(SCR,k);j=math.sin(t*140)*.0013*buzz;PC.location=(j,0,PCZ);PC.rotation_euler=(0,0,rz+j*2);world('#dfeeff',.50)
CM_=[(13.98,-.50),(14.35,-.10),(14.9,.55),(16.0,1.65),(17.1,3.05),(18.0,4.45),(18.7,5.25),(19.25,5.92),(19.90,6.42)]
CPOS=CubicSpline([a for a,_ in CM_],[b for _,b in CM_])
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:use('A');day(4.6,dx=.02*u);room('q',PA.L,t);q=sm(r/3.0);q=sm(r/3.35+.02);look(L_((.0,-5.0,1.00),(.42,-1.95,1.46),q),L_((.0,-2.2,.40),(.10,.2,1.10),sm(r/2.6)),L_((26,0,0),(32,0,0),q)[0],fs=8)
    elif s==1:use('A');day(5.2);room('q',PA.L,t);q=sm(r/1.75);look(L_((1.40,-1.25,1.22),(1.22,-1.75,1.02),q),L_((.40,.10,.74),(.36,-.12,.52),q),32,fs=5)
    elif s==2:use('A');day(5.2,dx=.05);room('q',PA.L,t);q=sm(r/1.5);look(L_((.0,-.90,1.84),(.02,-.52,1.70),q),L_((.0,1.5,1.70),(.0,1.5,1.56),q),40,fs=6)
    elif s==3:ph(t,'gd0' if t<7.39 else 'gd1' if t<9.14 else 'gd2',rz=.03);look(OC+L_((.03,-.135,.265),(.0,-.085,.235),e),OC+V((0,.010 if r<2.3 else .002,PCZ)),44,fs=8)
    elif s==4:
        use('A');k=(r/d);day(5.0,dx=.75*math.sin(k*5*pi),dz=.25*math.cos(k*5*pi),fill=.85+.25*math.sin(k*5*pi+1));room('q',.9+(PA.L-.9)*k**1.25,t*2.2,1.3);look(L_((0,-.45,3.5),(0,-1.02,4.9),sm(k*1.02)),L_((0,-.35,0),(0,-.97,0),sm(k*1.02))+V((0,.02,0)),34,fs=8)
    elif s==5:
        use('B');street(False);out();x=float(CPOS(t));SBL.set(S0+x);y=lambda z:np.array(PB.at(S0+z)[0]);c_=y(x+.10);bk=y(x-1.0-.35*sm((x-1.2)/1.2));m=sm((t-18.1)/1.3);FLP.rotation_euler=(0,-min(1.75,max(0,(x+.18)*6)) if True else 0,0)
        h=.20+.68*sm((x-1.22)/1.1)+.22*m;lo=V((bk[0]-.05,bk[1]*.4,h));tg=V((c_[0]+.55*(1-m),c_[1]*.6+.10*m,.10+.10*sm((x-.8)/1.5)+.32*m));look(OB+lo,OB+tg,27,f=max(.5,(V(c_)-lo).length),fs=5);fg.rotation_euler=(0,0,0);BUS.location=(8.05,-9+(t-14.35)*8.2,0);DR.scale=(1,1,1)
    elif s==6:use('B');street(False,True);out(4.6,'#ffdfae',(-.45,-.50,-.60),1.0);SBL.set(PB.L-.40);BUS.location=(8,300,0);q=sm(r/2.6);look(OB+L_((8.15,.62,1.30),(7.35,.72,1.00),q),OB+L_((5.2,.42,.62),(5.6,.72,.44),q),34,fs=5,f=2.4-.8*q)
    elif s==7:ph(t,'st0' if t<22.92 else 'st1' if t<23.36 else 'st2',rz=-.03);look(*((OC+L_((-.02,-.105,.240),(-.01,-.095,.232),e),OC+V((0,.024,PCZ))) if t<23.36 else (OC+L_((-.01,-.070,.190),(.0,-.060,.170),sm((t-23.36)/1.7)),OC+V((-.002,.014,PCZ)))),44,fs=9)
    elif s==8:ph(t,'chat0' if t<25.9 else 'chat1' if t<28.0 else 'chat2',rz=.02,buzz=.4*(28.0<t<28.14));look(*((OC+L_((.02,-.110,.245),(.0,-.085,.215),sm(r/2.9)),OC+V((0,.020,PCZ))) if t<28.0 else (OC+L_((-.01,-.060,.185),(-.004,-.055,.172),t-28),OC+V((-.004,.010,PCZ)))),44,fs=9)
    elif s in(9,10):
        use('D');world('#6a5c9c',.42)
        tree(JK,s!=9)
        if s==9:tape(3);tree(PD,True);show(SCD,'lock' if t>=29.90 else 'lock0');j=math.sin(t*140)*.0015*(29.90<=t<30.34);p2.location=(-.004+j,-.24,0);p2.rotation_euler=(0,0,.05+j*2);look(OD+L_((-.03,-.37,.25),(-.015,-.335,.225),e),OD+V((.0,-.232,.0)),42,fs=6)
        else:
            q=min(1,max(0,(r-.10)/.62));q=1-(1-q)**2.2;cm=3+58.6*q;tape(cm);z=sm((r-.30)/.62);tree(PD,False);look(OD+L_((-.04,.32,1.42),(-.02,.585,.36),z),OD+L_((-.055,.40,0),(-.034,.655,0),z),36,fs=6)
    elif s==11:use('A');day(4.4,'#ffd49a',dx=.1);room('q' if t<32.22 else '61',PA.L,t);look(L_((.03,-.66,1.62),(.0,-.48,1.60),e),(.0,1.5,1.54),46,fs=5)
    elif s==12:use('A');day(4.6,'#fff0dc',dx=2.5,fill=1.05);room('jumper',PA.L,t);q=sm(r/1.6);look(L_((2.52,-.70,1.44),(2.6,-.38,1.40),q),L_((2.6,1.4,1.44),(2.6,1.4,1.36),q),42,fs=5)
    elif s in(13,14,15):
        use('B');street(True);out(4.6,'#ffe6bd',(.26,.55,-.58) if s==13 else (-.34,-.50,-.58),1.0);BUS.location=(8,300,0)
        if s==13:look(OB+L_((1.98,.14,.36),(2.12,.19,.33),e),OB+V((2.75,.42,.215)),44,fs=4)
        elif s==14:look(OB+L_((6.22,.25,1.22),(6.14,.05,1.16),e),OB+V((5.55,-1.55,.96)),34,fs=5)
        else:fg.rotation_euler=(0,0,-pi/2);look(OB+L_((5.02,3.25,1.40),(5.06,2.95,1.32),e),OB+V((5.60,.20,1.06)),30,fs=6);DOG.pose(turn=.25*math.sin(t*2.6),wag=.55*math.sin(t*16),ear=.4)
    else:use('A');day(5.0,'#ffedcc',dx=.02*u);room('sock',3.2+5*r/4.8,t);q=sm((r-.5)/1.7);look(L_((.42,-3.0,1.62),(.0,-2.05,1.47),q),L_((.10,.2,.98),(.0,.4,1.19),q),33,fs=5)
    return s
def fast(t):return .1<t<6.84 or 10.18<=t<13.98 or 32.0<=t<39.4 or 13.98<=t<19.6 or 30.42<=t<32.0 or 10.18<=t<10.2 or 29.88<=t<30.4 or 3.25<=t<4.82
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(864*sc),int(1536*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(END*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]+XC) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
