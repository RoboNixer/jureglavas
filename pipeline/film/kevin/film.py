exec(open('set9.py').read())
FPS=24;END=40.4
# 0 house, climb | 1 Kevin | 2 months | 3 3 am | 4 basket, no battery | 5 night hall | 6 Kevin alone | 7 chat | 8 basket + ping | 9 quiet | 10 lock 1 Jan | 11 split | 12 Friday + antennae | 13 cricket, logo
_=0;CUT=[0,4.52,6.38,9.30,11.98,13.62,16.62,19.75,23.15,25.10,26.42,28.55,31.95,35.25]
def L_(a,b,u):return V(a).lerp(V(b),u)
HH={'a':560,'b':720,None:1280}
def env(r,t0,d=.16):return max(0,1-abs(r-t0)/d) if t0-.02<=r else 0   # a flash
CHIRPS=[.10,4.60,6.45,13.0,14.3,18.15,19.0]
def ch(t):
    for c in CHIRPS:
        if 0<=t-c<.17:return 1
    return 0
def pose(t,half=None):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);c_=ch(t)
    cricket(False)
    if s in(0,1,2,5,6,9,11,12,13):use('A');person(None,0);hand(-1);stars(0)
    if s==0:
        hall('day',t);stage();kevin(t,c_,0,c_);water(t);k=sm((t-1.75)/2.55);q=min(1,t/1.9)
        look(L_(L_((-.05,-1.50,.50),(-.02,-1.36,.45),q),(0,-.76,Z0-.02),k),L_(L_((0,-.20,.215),(0,-.20,.200),q),(0,0,Z0-.02),k),44,f=1.05-.30*k,fs=5)
    elif s==1:hall('day',t);stage();kevin(t,c_,0,c_);look(L_((.05,-.80,Z0-.06),(.02,-.71,Z0-.03),e),L_((0,0,Z0-.012),(0,0,Z0-.012),e),42,fs=5)
    elif s==2:
        m=0 if r<.95 else 1 if r<1.72 else 2 if r<2.25 else 3;q=(r,r-.95,r-1.72,r-2.25)[m];hall('day',t,(0,.16,-.12,.26)[m],(0,.06,-.10,.12)[m],('#ffe8c4','#fff4dc','#fff0d0','#ffc98e')[m],(1,1.05,1.1,.9)[m]);stage(1,m>0,m>1,1 if m==3 else 0)
        if m==3:ladder(min(1,q/.42))
        water(t);kevin(t);z=max(0,1-q/.13);person('leaf',(.36,.36)[m]+.02*math.sin(t*2),1) if m in(0,1) else None
        if m==0:SA.location=(-.118+.10*sm(1-r/.35),-.462,0)
        if m==1:HS.location=(0,-.055,.10*z*z)
        if m==2:PO.location=(.150,-.455,.12*z*z)
        (look((.05,-2.42,.62-.02*e),(.05,-.05,.36),44,fs=5) if m==0 else look(L_((-.02,-1.58,.46),(.0,-1.46,.43),e),(.015,-.1,.125),44,fs=5))
        if m==3:look(L_((0,-1.46,.43),(0,-2.10,.70),sm(q/.55)),L_((0.015,-.1,.125),(0,-.05,.33),sm(q/.55)),44,fs=5)
    elif s==3:use('C');bedside(False);look(OC+L_((-.02,-.42,.36),(-.01,-.34,.31),e),OC+L_((.0,-.012,.018),(0,-.010,.020),e),44,fs=5)
    elif s==4:use('B');basket(False);look(OB+L_((.0,-.14,.96),(.0,-.11,.90),e),OB+V((0,-.004,.02)),44,fs=6)
    elif s==5:hall('night',t);stage();kevin(t,c_,0,c_);water(t);look(L_((.0,-3.36,1.06),(0,-3.16,1.12),e),L_((0,0,1.06),(0,0,1.12),e),42,fs=5)
    elif s==6:hall('night',t);stage();kevin(t,c_,0,c_);look(L_((-.06,-.80,Z0-.07),(-.02,-.70,Z0-.03),e),(0,0,Z0-.008),42,fs=4.5)
    elif s==7:use('C');bedside(True);show(RC,'chat1' if t<21.90 else 'chat2');j=math.sin(t*140)*.0006*(1 if 21.9<t<22.05 else 0);PC.location=OC+V((j,-.055,0));look(OC+V((0,-.055,0))+L_((-.022,-.10,.205),(-.003,-.045,.186),e),OC+V((0,-.055,0))+L_((0,.036,.004),(0,.022,.004),e),46,fs=8)
    elif s==8:use('B');basket(True);show(RB,'lockA');j=math.sin(t*140)*.0013*(1 if r<.45 else 0);PB.location=(-.004+j,-.030,.050);PB.rotation_euler=(.06,-.05,.08+j*2);k=sm(r/1.3);look(OB+L_((.0,-.22,.62),(.002,-.130,.330),k),OB+L_((.0,-.030,.05),(.0,-.066,.05),k),44,fs=6)
    elif s==9:hall('day',t);stage();kevin(t,0,.25);look(L_((.10,-.76,Z0-.05),(.06,-.70,Z0-.03),e),(0,0,Z0-.010),42,fs=5)
    elif s==10:use('D');show(RD,'lockB');j=math.sin(t*140)*.0013*(1 if r<.45 else 0);PD.location=OD+V((j,0,0));PD.rotation_euler=(0,0,.05+j*2);look(OD+L_((-.016,-.11,.240),(-.004,-.07,.212),e),OD+L_((0,.016,0),(0,.020,0),e),48,fs=6)
    elif s==11:
        n=min(11,int(u*12));q=u*12-n;m=6*min(.9999,u)*2;y=int(m)
        if half=='a':
            nt=int(r*1.8)%2;hall('night' if nt else 'day',t,.12*math.sin(y*2.1),.05*math.cos(y*1.7));stage();c2=1 if (r*2.0)%1<.30 else 0;kevin(t,c2,0,c2);look((.0,-.54,Z0+.0),(0,0,Z0+.070),43*560/560,fs=5)
            cam.sensor_fit='VERTICAL'
        else:
            hall('day',t,.12*math.sin(n*2.1),.05*math.cos(n*1.7),('#ffe8c4','#fff4dc','#ffd9a8')[n%3]);stage();p=sm(q/.28) if q<.45 else 1-.55*sm((q-.45)/.55);on=.24<q<.62;hand(.45+.55*p if n or q>.2 else p);kevin(t,0,1 if on else .1,.55 if on else 0,1 if on else 0);stars(n+(1 if q>.30 else 0),min(1,(q-.30)/.18)+.35*max(0,1-abs(q-.52)/.12) if q<.7 else 1);look((.0,-.60,Z0-.075),(0,0,Z0-.024),43,fs=5)
    elif s==12:
        hall('day',t,.05);stage(1,1,0,1,1,1);kevin(t);water(t);stars(12);k=sm((r-1.50)/1.05);look(L_((-.02,-1.42,.40),(-.065,-.80,.125),k),L_((.0,-.30,.185),(-.050,-.42,.052),k),44,f=.41+.66*(1-k),fs=5)
        if r>1.5:w=sm((r-2.05)/1.45);cricket(True,L_((.018,-.165,.004),(-.040,-.385,.0),w)+V((0,0,.0008*abs(math.sin(r*22))*(0<w<1))),-1.95,t,0,1.5)
    else:
        hall('day',t,.05);stage(1,1,0,1,1,1);kevin(t);water(t);stars(12);x=sm(r/.5);cricket(True,L_((-.050,-.400,.004),(-.066,-.428,.0165),x),-2.1,t,max(0,math.sin(t*15))*(r>.5),1.5);k=sm(r/4.5);look(L_((-.010,-.665,.085),(-.02,-.70,.10),k),L_((-.060,-.42,.012),(-.062,-.42,.006),k),50,fs=5)
    return s
def fast(t):return 0<=t<.35 or 1.8<=t<4.9 or 6.38<=t<6.95 or 7.3<=t<7.6 or 8.06<=t<8.35 or 8.6<=t<9.3 or 14.25<t<14.5 or 18.1<t<18.4 or 23.15<=t<24.4 or 28.55<=t<31.95 or 33.4<=t<36.2
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        import time;sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):
            T0=time.time();h=q[-1] if q[-1] in 'ab' else None;t=float(q.rstrip('ab'));pose(t,h);shoot(f"p_{t:05.2f}{h or ''}.jpg",int(720*sc),int(HH[h]*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        K=sorted(set(range(0,int(END*FPS),6))|{int(math.ceil(c*FPS-1e-6)) for c in CUT})
        for i in K:
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            for h in(('a','b') if s==11 else (None,)):
                p=f"an/{i:04d}{h or ''}.jpg"
                if not os.path.exists(p):pose(t,h);shoot(p,360,HH[h]//2,5)
        print('ANIM DONE')
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);import time;T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            for h in(('a','b') if s==11 else (None,)):
                if h=='a' and i%2:continue
                p=f"fr/{i:04d}{h or ''}.jpg"
                if not os.path.exists(p):pose(t,h);shoot(p,648,{'a':504,'b':648,None:1152}[h],5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
