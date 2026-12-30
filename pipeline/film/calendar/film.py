exec(open('set9.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.50
FPS=24;END=43.5
#   0 fan -> FEB | 1 edge of the pages | 2 January | 3 Jan->Feb biscuit | 4 stuck | 5 Easter | 6 birthday | 7 October | 8 November: pages fly | 9 June | 10 Sept | 11 my ticket | 12 seats | 13 calendars don't ping | 14 chat | 15 ping | 16 December | 17 seats again | 18 end
CUT=[0,3.96,6.42,7.90,9.30,11.14,12.76,14.36,14.82,16.44,20.12,24.16,25.42,26.80,28.54,32.48,34.52,37.25,39.16]
OB,OC=V((20,0,0)),V((40,0,0))
def L_(a,b,u):return V(a).lerp(V(b),u)
def ph(t,k,o=(0,0,0),rz=0,buzz=0):use('C');show(SCR,k);j=math.sin(t*140)*.0013*buzz;PC.location=(j,0,0);PC.rotation_euler=(0,0,rz+j*2);world('#fff2dc',.28)
def coats(on,quiet):
    use('B');tree(ME,on)
    if quiet:BK.data.energy=26;BF.data.energy=7;SPT.data.energy=170;world('#3a2030',.22)
    else:BK.data.energy=100;BF.data.energy=34;SPT.data.energy=0;world('#ffc890',.30)
LATE_=LATE.parent;MH=[None]
def PG5HOME():PG[5].a=None;PG[5].set(0);return MON.location
WIDE=((0,-2.20,1.385),(0,0,1.385),63)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);use('A')
    if s==0:
        day(5.6,t=t);shelf('feb');tq=2.15;k=1 if t<tq else max(0,1-(t-tq)/.85);fan(k,t)
        q=sm((t-1.9)/1.2);b=.004*math.exp(-6*max(0,t-3.0))*math.sin((t-3.0)*30)*(t>3.0);look(L_((.22-.09*t,-1.50,2.02),(0,-1.46,1.58),q)+V((0,0,b)),L_((-.01,-.24,1.565),(0,0,1.565),q),50+3*(1-q),f=1.28,fs=5)
    elif s==1:
        day(5.6,t=t);shelf('feb');fan(1,t*.8)
        for i,p in enumerate(PG):
            a=.05+.085*(11-i)+.012*math.sin(t*3+i);p.vis(True);p.set(a,.10*math.sin(t*2.3+i*.7)*.5);[tree(o,False) for o,*_ in p.it];tree(HK[i],True)
        look(L_((-.62,-.92,1.20),(-.34,-1.02,1.22),e),L_((-.06,-.27,1.40),(.02,-.27,1.42),e),50,f=.80,fs=6)
    elif s==2:day(5.6,t=t);shelf('feb');pages(0);look(L_((.03,-1.36,1.50),(.01,-1.24,1.49),e),L_((.0,0,1.49),(0,0,1.48),e),50,fs=5)
    elif s==3:day(5.6,t=t);shelf('feb');k=min(1,r/.55);pages(0,k,.9*math.sin(pi*k)) if k<1 else pages(1);eaten(False) if k<1 else None;tree(CRB,False);look(L_((-.03,-1.36,1.50),(-.01,-1.24,1.49),e),L_((.0,0,1.49),(0,0,1.48),e),50,fs=5)
    elif s==4:day(5.6,t=t);shelf('feb');pages(1);eaten(True);q=sm(r/1.6);look(L_((0,-1.05,1.50),WIDE[0],q),L_((0,0,1.50),WIDE[1],q),50+13*q,fs=6)
    elif s in(5,6,7):
        k={5:'easter',6:'bday',7:'oct'}[s];shelf(k);pages(1);eaten(True);x=(r/d-.5)
        if s==5:day(5.2,'#fff0d2',.10*x-.02,.05,t)
        elif s==6:
            day(5.8,'#ffe2ae',.12*x+.03,.10,t)
            for i,c_ in enumerate(CND):f=1+.25*math.sin(t*23+i*2);c_.scale=(1,1,f)
            for i,b in enumerate(BLN):b.rotation_euler=(0,.05*math.sin(t*1.8+i*2),0)
        else:day(5.0,'#ffcf8a',.04,-.05,t)
        look(*[V(q) for q in WIDE[:2]],WIDE[2],fs=6)
    elif s==8:
        day(4.6,'#ffe0b0',.02,-.04,t);shelf('oct');T=[.10,.50,.80,1.06];i=max([j for j,q in enumerate(T) if r>=q]+[-1])
        if i<0:pages(1);eaten(True)
        else:
            k=min(1,(r-T[i])/(.36 if i<1 else .26));pages(1+i,k,.9*math.sin(pi*k)) if k<1 else pages(2+i)
            if 1+i==1:eaten(True)
        if i<4 or True:tree(HK[0],False)
        look(L_((.06,-1.62,1.56),(.02,-1.42,1.54),e),L_((0,0,1.55),(0,0,1.535),e),50,fs=6)
    elif s==9:
        day(4.6,'#ffe0b0',.02,-.04,t);shelf('oct');pages(5);k=(t-18.92)/.34;0;tree(MON,k<1);k=max(0,min(1,k));MON.location=V(MON.location)+V((.32*k*k,-.05*k-.02*math.sin(pi*k),.10*k*k)) if 0<k<1 else PG5HOME();look(L_((.04,-1.02,1.50),(.0,-.90,1.475),u),L_((0,0,1.49),(0,0,1.465),u),50,fs=5)
    elif s==10:
        day(4.6,'#ffe0b0',.02,-.04,t);shelf('oct')
        k=min(1,r/.45);pages(7,k,.9*math.sin(pi*k)) if k<1 else pages(8);q=sm((r-1.75)/1.0);look(L_((.0,-1.15,1.53),(-.060,-.62,1.44),q),L_((0,0,1.52),(-.060,0,1.425),q),50,fs=5)
    elif s==11:day(4.6,'#ffe0b0',.02,-.04,t);shelf('oct');pages(8);look(L_((-.02,-.62,1.44),(.075,-.56,1.43),sm(r/1.0)),L_((-.02,0,1.425),(.080,0,1.42),sm(r/1.0)),50,fs=5)
    elif s==12:coats(False,True);look(OB+L_((.0,-2.95,1.08),(.0,-2.80,1.06),e),OB+V((.0,.1,.80)),52,fs=2.2)
    elif s==13:day(4.8,'#ffe3b4',.03*u,-.02,t);shelf('oct');pages(10);look(L_((0,-1.75,1.45),(0,-1.66,1.45),u),(0,0,1.45),50,fs=6)
    elif s==14:k='chat1' if t<31.05 else 'chat2';ph(t,k,buzz=.4*(31.05<t<31.2));look(OC+L_((-.02,-.130,.258),(-.004,-.088,.232),e),OC+L_((0,.0,.004),(0,.002,.004),e),46,fs=8)
    elif s==15:ph(t,'lock' if t>=33.86 else 'lock0',rz=.05,buzz=1 if 33.86<=t<34.5 else 0);look(OC+L_((-.05,-.18,.225),(-.02,-.13,.200),e),OC+V((0,.010,.0)),46,fs=6)
    elif s==16:
        day(4.4,'#fff0dc',.0,.02,t);shelf('dec');k=min(1,max(0,(r-.05)/.52));pages(10,k,.9*math.sin(pi*k)) if k<1 else pages(11);q=sm((r-.7)/1.5);look(L_((.05,-1.36,1.50),(.0,-1.14,1.485),q),L_((0,0,1.50),(0,0,1.475),q),50,fs=5)
    elif s==17:coats(True,False);look(OB+L_((-.10,-2.98,1.10),(.04,-2.80,1.06),e),OB+V((.0,.1,.80)),52,fs=2.2)
    else:day(4.6,'#ffe6c0',.02*u,-.30,t,1.1);shelf('dec',True);pages(11);look(L_((.05,-.80,1.16),(.0,-.935,1.10),sm(r/2.2)),L_((.0,-.06,1.13),(0,-.06,1.0835),sm(r/2.2)),50,f=.84,fs=6)
    if not PG[5].o.hide_render:LATE.hide_render=t<19.26
    if s==18:tree(D1,False);tree(D2,False);tree(ND_,False)
    return s
def fast(t):return 1.9<=t<3.15 or 7.9<=t<8.5 or 9.3<=t<10.9 or 14.8<=t<16.44 or 20.12<=t<20.62 or 21.85<=t<22.9 or 24.16<=t<25.2 or 33.84<=t<34.5 or 34.52<=t<35.2 or 18.85<=t<19.4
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
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,864,1536,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
