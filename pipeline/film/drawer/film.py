exec(open('set10.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.75
FPS=24;END=43.2
#   0 palm | 1 December drawer | 2 months | 3 Gran's chat | 4 bulbs | 5 Memopai chat | 6 boots, ping | 7 growing | 8 Gran's phone | 9 end
CUT=[0,5.08,7.2,15.6,20.0,22.75,27.35,30.45,35.08,37.45]
OA,OB,OC=V((0,0,0)),V((20,0,0)),V((40,0,0))
def L_(a,b,u):return V(a).lerp(V(b),u)
def slide(t,a,b):return sm((t-a)/(b-a))
T_CHAT2,T_GR2,T_PING,T_GP=25.75,18.42,29.40,35.36
OUTC=lambda u:1+2.2*(min(1,max(0,u))-1)**3+1.2*(min(1,max(0,u))-1)**2
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        use('A');dayA(t);op=.72+.28*sm(t/.4);DA.location=(0,yF-.29*op,DA.location.z);g=.055+.945*min(1,max(0,(t-.25)/3.9))**.85;palm(g,t);q=sm((t-.30)/2.5)
        look(L_((.0,-1.22,1.60),(.07,-2.24,1.60),q)+V((-.12*u,.10*sm((t-2.6)/2.6),0)),L_((0,-.60,.905),(0,-.45,1.335),q),50,fs=5)
    elif s==1:
        use('B');kitchen('night',t);items(4);DK.location=(0,-.44*OUTC(r/.55),ZD);look(OB+L_((.0,-.86,1.62),(.0,-.72,1.42),e),OB+L_((0,-.27,.80),(0,-.262,.82),e),42,fs=8)
    elif s==2:
        use('B');M=((7.2,7.2,10.22,10.52),(10.82,11.12,12.02,12.28),(12.40,12.64,13.36,13.58),(13.70,13.96,99,100));i=max(j for j,m in enumerate(M) if t>=m[0]-.13 or j==0);a,b,c_,d_=M[i];op=1 if i==0 and t<c_ else OUTC((t-a)/(b-a)) if t<c_ else 1-sm((t-c_)/(d_-c_))
        kitchen('day' if i==0 else 'night',t);CRK.location=(0,0,0);items(i+1);DK.location=(0,-.44*max(0,op),ZD)
        k=(t-7.42)/.34;BAG.location=(-.005,.205,0);BAG.rotation_euler=(0,0,.05)
        if t<7.42:tree(IT['bag'],False)
        elif k<1:BAG.location=(-.005,.205-.30*(1-k),.42*(1-k*k));BAG.rotation_euler=(-.5*(1-k),0,.05+.35*(1-k))
        elif t<8.1:BAG.location.z=.012*math.exp(-14*(t-7.76))*abs(math.sin((t-7.76)*26))
        FT.location.y=-.60+(0 if t<13.96 else .0);look(OB+L_((0,-.98,1.90),(0,-.95,1.84),u),OB+V((0,-.235,.80)),38,fs=9)
    elif s==3:
        use('B');kitchen('night',t);DK.location=(0,-.44,ZD);items(4,'shut','gran2' if t>=T_GR2 else 'gran1');CRK.location=(.02,.115,0);IT['phone'].location=(.0,.235,.150);IT['phone'].rotation_euler=(.03,0,.05);q=sm(r/3.4);look(OB+L_((.0,-.36,1.200),(.0,-.310,1.165),q),OB+V((0,-.203,.90)),50,fs=9)
    elif s==4:
        use('B');kitchen('night',t);DK.location=(0,-.44,ZD);items(1,'open');k=sm((t-20.9)/1.5)
        for n,h_ in NS:n.scale=(1,1,h_*(.35+.65*k));n.rotation_euler=(.10*math.sin(t*3+h_*300)*k,.08*math.sin(t*2.6+h_*200)*k,0)
        look(OB+L_((-.015,-.500,1.10),(.0,-.470,1.035),e),OB+L_((0,-.318,.778),(0,-.325,.782),e),42,fs=11)
    elif s==5:
        use('B');kitchen('night',t);DK.location=(0,-.44,ZD);items(1,'open','chat2' if t>=T_CHAT2 else 'chat1');[setattr(n,'scale',(1,1,h_)) for n,h_ in NS];z=math.sin(t*140)*.0010*(T_CHAT2<t<T_CHAT2+.15);IT['phone'].location=(z,.262,.090);IT['phone'].rotation_euler=(.02,0,-.04);q=sm(r/2.6);look(OB+L_((.0,-.37,1.155),(.0,-.325,1.115),q),OB+V((0,-.196,.84)),50,fs=9)
    elif s==6:
        use('C');garden(0,t);props('boots');show(SCR,'lock' if t>=T_PING else 'lock0');z=math.sin(t*140)*.0016*(T_PING<=t<T_PING+.5);PC.location=(.080+z,-.560,.090);PC.rotation_euler=(1.33,z*3,-.06);q=sm(r/1.9);look(OC+L_((-.10,-1.62,.40),(.075,-.96,.165),q),OC+L_((.03,-.36,.20),(.075,-.5,.100),q),50,fs=5)
    elif s==7:
        use('C');k=sm((t-31.9)/2.6);az=.0 if t<31.7 or t>34.9 else .16*math.sin((t-31.7)*2*pi/.8)*min(1,(t-31.7)/.2,(34.9-t)/.3);garden(k,t,az);props('soil' if t<31.75 else 'grow');g=min(1,max(0,(t-31.72)/2.95))**1.3;bloom(g,t)
        if t<31.75:
            for j,(n,x,y) in enumerate(BS):kk=sm((t-30.62-j*.075)/.30);n.parent.location.z=soilz(x,y)-.012-.055*kk
        q=sm(r/4.4);look(OC+L_((.0,-1.65,1.12),(.0,-2.12,.86),q),OC+L_((0,-.36,.42),(0,-.38,.585),q),50,fs=6)
    elif s==8:
        use('C');garden(1,t);props('gran');bloom(1,t);show(SCG,'glock' if t>=T_GP else 'glock0');z=math.sin(t*140)*.0012*(T_GP<=t<T_GP+.4);PG.location=(z,-.005,.630);PG.rotation_euler=(1.30,z*3,.30);look(OC+L_((.74,-1.60,.74),(.68,-1.50,.70),e),OC+L_((.445,-1.0,.655),(.455,-1.0,.645),e),50,fs=6)
    else:
        use('C');garden(1,t);props('end');bloom(1,t);q=sm(r/1.9);look(OC+L_((.10,-1.95,.92),(.0,-1.68,.74),q),OC+L_((0,-.42,.60),(0,-.45,.440),q),50,fs=6)
    return s
def fast(t):return t<3.5 or 5.0<=t<5.7 or 7.35<=t<7.95 or 10.2<=t<10.56 or 10.78<=t<11.16 or 12.0<=t<12.68 or 13.34<=t<14.0 or 27.3<=t<29.3 or 29.5<=t<30.05 or 30.45<=t<35.1 or 35.0<=t<35.9 or 37.4<=t<39.5
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=864,1536
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc),int(H_*sc),7);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(END*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
