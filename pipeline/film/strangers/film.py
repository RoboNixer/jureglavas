exec(open('set10.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.72
FPS=24;END=39.2;XC=[2.12]
#  0 frame | 1 shop label | 2 thread June..Aug, dive | 3 August | 4 thread | 5 October | 6 thread | 7 December | 8 mine is tiny | 9 ask Mum | 10 evening, the plaque | 11 Memopai chat | 12 ping | 13 the photo | 14 the loo | 15 end
CUT=[0,3.88,5.22,9.62,12.06,12.62,14.36,14.92,16.72,17.86,20.30,23.56,28.70,29.96,33.10,35.12]
OB,OC=V((20,0,0)),V((40,0,0))
def L_(a,b,u):return V(a).lerp(V(b),u)
RM=((0,-2.52,1.485),(0,0,1.485),62)     # the view of Mum's August and October pictures
RD=((0,-2.82,1.350),(0,0,1.350),62)   # December: wide enough for the stockings
PX=.071/720;FW,FL=.153*46/36,46
def ph(t,k,o=(0,0,0),rz=0,buzz=0):use('C');screen(k);j=math.sin(t*140)*.0013*buzz;PC.location=(j,0,0);PC.rotation_euler=(0,0,rz+j*2);world('#fff2dc',.28)
def picpos(i,y):   # centre of picture i on the glass when the thread is scrolled to y
    a,b,c,d=TJ['pics'][i];return((a+c/2-360)*PX,(1551/2-(b+d/2-y))*PX)
def py(i):a,b,c,d=TJ['pics'][i];return b-300   # scroll position that shows picture i nicely
def dive(y,i,k):   # k 0 = the whole phone, 1 = picture i fills the screen
    use('C');PC.location=(0,0,0);PC.rotation_euler=(0,0,0);thread(y);world('#fff2dc',.28);x,z=picpos(i,y);hf=816*PX*46/36*.995;h=math.exp((1-k)*math.log(.245)+k*math.log(hf));X,Y=x*k,z*k+(1-k)*.004
    tl=(1-k)*.22;look(OC+V((X,Y-h*math.sin(tl)-1e-5,h*math.cos(tl)+.0087)),OC+V((X,Y,.0087)),46,fs=8+40*k);co.rotation_euler=(tl,0,0)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);use('A');slide(0)
    if s==0 and t>=XC[0]:day(5.4,t=t);deco('june',False,who=True);q=(t-XC[0])/(CUT[1]-XC[0]);look(L_((-.30,-.80,1.33),(-.16,-.86,1.35),sm(q)),L_((.0,0,1.455),(0,0,1.460),q),50,f=.84,fs=3.5)
    elif s==0:day(5.4,t=t);deco('june',False,who=True);q=sm(r/2.6+.12);look(L_((.03,-2.16,1.55),(-.0,-1.66,1.565),q),L_((.0,0,1.495),(0,0,1.515),q),57,fs=6)
    elif s==1:day(5.4,t=t);deco('june',False,who=True);look(L_((.02,-.60,1.54),(.092,-.49,1.415),sm(r/.6)),L_((.0,0,1.58),(.104,0,1.402),sm(r/.6)),50,fs=6)
    elif s==2:
        y0=py(0)+330;ya=TJ['me'][1]-880;yb=TJ['me'][3]-930;yc=py(1)
        if r<1.55:y=y0+30*r
        elif r<2.3:y=y0+46+(ya-y0-46)*sm((r-1.55)/.6)
        elif r<3.25:y=ya+(yb-ya)*sm((r-2.3)/.95)
        else:y=yb+(yc-yb)*sm((r-3.25)/.55)
        dive(y,1 if r>2.5 else 0,.0 if r<3.72 else sm((r-3.72)/.68)**1.0)
    elif s==3:day(5.8,'#ffe6b4',.02,.04,t);deco('aug');look(V(RM[0])+V((0,.10*e,.0)),RM[1],RM[2],fs=6)
    elif s==4:k=abs(1-2*u);q=sm((u-.12)/.76);dive(py(1)+(py(2)-py(1))*q,1 if u<.5 else 2,1-.80*(1-k)**.8 if 0 else 1-.78*sm(1-k))
    elif s==5:
        day(5.0,'#ffcf8a',.03,-.04,t);deco('oct')
        for i,c_ in enumerate(CND):c_.scale=(1,1,1+.25*math.sin(t*23+i*2))
        for i,f in enumerate(FLG):f.rotation_euler=(0,.07*math.sin(t*2.2+i*.8),0)
        look(V(RM[0])+V((0,.10*e,.0)),RM[1],RM[2],fs=6)
    elif s==6:k=abs(1-2*u);q=sm((u-.12)/.76);dive(py(2)+(py(3)-py(2))*q,2 if u<.5 else 3,1-.78*sm(1-k))
    elif s==7:day(4.2,'#fff0dc',.0,.02,t,1,.8);deco('dec');swing(t);look(V(RD[0])+V((0,.16*e,-.02*e)),V(RD[1])+V((0,0,-.02*e)),RD[2],fs=7)
    elif s==8:day(4.2,'#fff0dc',.0,.02,t,1,.8);deco('dec');swing(t);q=sm(r/.8);look(L_((.10,-1.62,1.03),(.172,-1.38,1.030),q),L_((.10,-.2,1.00),(.172,-.2,1.020),q),50,fs=6)
    elif s==9:ph(t,'ask1' if t<19.55 else 'ask2',rz=-.03);look(OC+L_((.02,-.125,.215),(.005,-.085,.190),e),OC+V((0,.026,0)),46,fs=7)
    elif s==10:night(t);deco('dec');look(L_((.05,-1.70,1.50),(.0,-.92,1.42),sm(r/2.8)),L_((0,0,1.49),(0,0,1.44),sm(r/2.8)),54,fs=4)
    elif s==11:ph(t,'chat0' if t<24.0 else 'chat1' if t<26.6 else 'chat2',buzz=.4*(26.6<t<26.75));look(OC+L_((-.03,-.150,.245),(-.005,-.095,.222),e),OC+V((0,.012,.004)),46,fs=8)
    elif s==12:ph(t,'lock' if t>=29.22 else 'lock0',rz=.05,buzz=1 if 29.22<=t<29.7 else 0);look(OC+L_((-.05,-.17,.215),(-.03,-.14,.200),e),OC+V((0,.006,.0)),46,fs=6)
    elif s==13:day(5.4,'#ffedc8',.01*u,.02,t,1,.5);deco('dec',False);slide(min(1,max(0,(r-.12)/.62))**1.6 if r<.74 else 1);q=sm((r-.7)/2.0);look(L_((.0,-1.45,1.50),(.0,-1.20,1.51),q),L_((0,0,1.485),(0,0,1.50),q),54,fs=6)
    elif s==14:use('B');loolight(t);TP.rotation_euler=(0,0,.05*math.sin(t*3));q=sm(r/1.7);look(OB+L_((.05,-1.85,1.16),(.0,-1.66,1.165),q),OB+L_((0,0,1.125),(0,0,1.130),q),54,fs=5)
    else:day(5.0,'#ffe6c0',.02*u,.0,t,1.05,.7);deco('dec',False,us=True);slide(1);q=sm(r/2.6);look(L_((-.05,-1.95,1.45),(.0,-2.12,1.42),q),L_((0,0,1.395),(0,0,1.375),q),54,fs=6)
    if s in(2,4,6):pass
    return s
def swing(t):
    for i,s in enumerate(STK):s.rotation_euler=(0,.035*math.sin(t*2.6+i*1.3),0)
def fast(t):return 8.9<=t<9.62 or 12.06<=t<12.62 or 14.36<=t<14.92 or 6.7<=t<9.1 or 29.2<=t<29.75 or 29.96<=t<30.8 or 3.88<=t<4.9
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(864*sc),int(1536*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='pics':   # the picture messages in the thread
        for n,q in(('aug',CUT[3]),('oct',CUT[5]),('dec',CUT[7])):pose(q);shoot(f'm_{n}.jpg',1152,1536,12)
        day(5.4);deco('june',False);look((.06,-1.75,1.53),(0,0,1.53),62,fs=6);shoot('m_jun.jpg',1152,1536,12)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(END*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]+XC) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,864,1536,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
