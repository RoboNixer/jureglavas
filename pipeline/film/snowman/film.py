exec(open('set6.py').read())
FPS=24;END=38.67
#    0 him 1 the freezer 2 drawing 3 last lump 4 saved+dressed 5 easter 6 july 7 halloween 8 december, peas 9 weather 10 chat 11 ping 12 garden 13 sign 14 freezer again 15 dusk+logo
CUT=[0,2.35,4.93,8.60,11.48,13.92,14.72,15.40,17.38,20.70,22.65,26.68,28.82,30.14,31.62,34.32]
OPEN={5:13.92,6:14.72,7:15.40,8:17.38,14:32.41}   # the light comes on when the door opens
PEAS=18.25;MAG=8.02
def L_(a,b,u):return V(a).lerp(V(b),u)
OC,OD=V((40,0,0)),V((60,0,0))
def put(e,p,rz=0,rx=0):
    tree(e,p is not None)
    if p is not None:e.location=p;e.rotation_euler=(rx,0,rz)
def stock(k,peas=(0,0,0)):   # what's in the freezer this month
    P=dict(now=((-.122,-.030,.004),(.116,.012,.004),None,(.215,.13,.004),(-.03,.135,.008),None),jan=((-.122,-.030,.004),(.116,.012,.004),None,(.215,.13,.004),(-.03,.135,.008),None),
        dec=((-.142,-.030,.004),(.150,.030,.004),None,(.235,.13,.004),(-.03,.135,.008),None),easter=((-.150,.010,.004),None,None,(.150,.07,.004),(-.05,.12,.008),(.02,.05,.004)),july=(None,None,(-.120,.035,.004),(.165,.09,.004),(.0,.125,.008),None),witch=(None,(-.135,.03,.004),None,(.150,.07,.004),(.0,.13,.008),None),igloo=(None,(.150,.03,.004),None,None,(.02,.135,.008),None))[k]
    for e,p,rz in zip((PEA,FSH,LOL,BRY,TUB,TRY),P,(.10,-.16,.12,-.25,.1,0)):
        if e is PEA and p:p=V(p)+V(peas)
        put(e,p,rz,(-.07 if e in(PEA,BRY) else 0))
def him(on=1,stage=9,dx=0,cos=None,ball=0):
    SA.location=(dx,-.050,.004);tree(SA,on)
    if on:HIM.show(1,stage>0,stage>1,stage>2,stage>3,stage>0)
    if ball:
        for k in HIM.parts:[setattr(o,'hide_render',True) for o in HIM.parts[k]]
    HB.hide_render=not ball;costume(cos)
def fr(k=1,room=0,day=0,open_=1.95,wc=None):use('A');freezer(k,room,day);door(open_);world(*(wc or ('#5f86c8',.10+.16*k)));LMP.children and tree(LMP,room>0)
def signs(k):put(SG1,(-.128,.030,.026) if k==1 else None,.10,-.06);put(SG3,(-.030,.030,.018) if k==3 else None,-.03,-.06);MND[0].hide_render=k!=1;MND[0].location=(-.128,.028,.004);MND[1].hide_render=k!=3;MND[1].location=(-.030,.030,.004)
def flick(t,t0):   # a fridge light: two quick stutters, then on
    r=t-t0;return 0 if r<.04 else .55 if r<.085 else .25 if r<.125 else 1
DRZ=0
def drawing(a,mz):DR.rotation_euler=(0,a,0);MG2.location=(.092+.012*min(1,mz*3),-.2685,-.098-mz);tree(MG2,mz<.9)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s in(0,1,2,4,5,6,7,8,14):drawing(0,0)
    if s==0:fr(1);stock('now');him();signs(0);look(L_((.050,-.70,.110),(.012,-.37,.084),1-(1-u)**1.7),L_((.0,-.05,.086),(.0,-.05,.076),e),44,f=.60-.275*(1-(1-u)**1.7),fs=5.5)
    elif s==1:fr(1,1);stock('now');him();signs(0);k=1-(1-u)**2.2;look(L_((.02,-.78,.10),(-.05,-1.52,.10),k),L_((.0,-.05,.09),(.0,-.05,.045),k),40-6*k,f=.75+.72*k,fs=4)
    elif s==2:
        fr(0,0,1,0,('#dfe8f2',.45));stock('now');him(0);signs(0);q=t-MAG;mz=max(0,q)**2*3.2 if q>0 else 0;q2=max(0,q-.05);a=.30*(1-math.exp(-q2*4.5)*math.cos(q2*13)) if q2>0 else 0;drawing(a,mz)
        look(L_((.10,-.98,-.23),(.03,-.90,-.275),e),L_((.0,-.27,-.268),(.0,-.27,-.283),e),44,fs=5)
    elif s==3:garden('thaw');look(OC+L_((.12,-1.62,.62),(.05,-1.42,.50),e),OC+V((.03,-.0,.055)),46,f=1.68-.22*u,fs=2.8)
    elif s==4:
        fr(1);stock('jan');signs(0);k=1-(1-min(1,r/.50))**3;st=0 if t<12.80 else 1 if t<13.05 else 2 if t<13.30 else 3 if t<13.55 else 4;him(1,st,dx=.0);SA.location=(.0+.14*(1-k),-.050-.16*(1-k),.004+.03*(1-k));j=max(0,1-(t-[0,12.80,13.05,13.30,13.55][st])/.12) if st else 0;SA.rotation_euler=(0,0,.05*j*(1 if st%2 else -1));look(L_((-.035,-.50,.125),(-.015,-.43,.105),e),(0,-.045,.068),44,fs=5)
    elif s in(5,6,7):
        k=flick(t,CUT[s]);n=('easter','july','witch')[s-5];fr(k);stock(n);signs(0);him(cos=n);SA.rotation_euler=(0,0,(.0,-.10,.12)[s-5]);tree(LMP,False)
        look(L_(((-.03,-.52,.115),(.04,-.52,.110),(-.02,-.56,.120))[s-5],((-.02,-.47,.110),(.03,-.47,.105),(-.01,-.46,.110))[s-5],sm(u)),(.018,-.045,(.076,.074,.078)[s-5]),43,fs=5)
    elif s==8:
        k=flick(t,CUT[s]);fr(k);SA.rotation_euler=(0,0,.10);q=min(1,max(0,(t-PEAS)/.62));m=q*q*(3-2*q);stock('dec',peas=(-.16*m,-.20*m,.24*m));PEA.rotation_euler=(-.07-.5*m,-.25*m,.10+.5*m);him(dx=.030);signs(1)
        g=sm((t-18.88)/1.72);w_=sm((t-17.38)/1.2);look(L_(L_((-.036,-.735,.112),(-.056,-.715,.108),w_),(-.066,-.630,.094),g),L_((-.058,-.02,.078),(-.067,.01,.074),g),42,f=.685*(1-g)+.62*g,fs=6)
    elif s==9:thu();show(SC1,'wx');P1.location=OD*0+V((0,-.02,0));look(OD+L_((-.03,-.17,.275),(-.01,-.13,.245),e),OD+V((0,-.012,0)),46,fs=8)
    elif s==10:thu();show(SC1,'chat2' if t>=24.45 else 'chat1');P1.location=(math.sin(t*140)*.0006*(1 if 24.45<t<24.67 else 0),-.02,0);look(OD+L_((.015,-.125,.250),(.0,-.100,.232),e),OD+L_((0,-.002,0),(0,-.006,0),e),46,fs=8)
    elif s==11:
        use('D');world('#a9c4e8',.45);D1.data.energy=15;D2.data.energy=3;tree(MUG,False);tree(MIT,True);j=math.sin(t*140)*.0013*(1 if r<.5 else 0);tree(P2,True);P1.location=(-.046+j,-.105,0);P1.rotation_euler=(0,0,.07+j);show(SC1,'lockm');P2.location=(.046-j,-.080,0);P2.rotation_euler=(0,0,-.09-j);show(SC2,'lockt')
        look(OD+L_((-.02,-.36,.405),(.0,-.33,.375),e),OD+L_((.0,-.055,.0),(.0,-.057,0),e),44,fs=7)
    elif s==12:
        garden('morn');h=abs(math.sin((t-28.82)*pi/.55))*.20;ph=int(min(2,h/.07));people({'dad':(.44,-3.2,0),'mum':(-1.17,-2.9,0),f'leo{ph}':(-.42,-2.35,h)});look(OC+L_((.35,-4.45,2.25),(.22,-4.15,2.10),e),OC+V((.0,-.62,.66)),36,fs=8)
    elif s==13:garden('morn');people({});look(OC+L_((.30,-2.45,1.34),(.14,-2.20,1.34),e),OC+V((.0,-.2,1.20)),43,fs=6)
    elif s==14:
        k=flick(t,OPEN[14]);op=sm((t-32.14)/.55);kk=k if t>=OPEN[14] else 0;fr(kk,1,.13,1.95*op,('#5f86c8',.10+.16*kk));stock('igloo');him(ball=1,cos=None);SA.location=(.100,-.070,.004);SA.rotation_euler=(0,0,0);signs(3);g=sm((t-32.39)/1.35);A3.data.energy*=1-.85*g;A4.data.energy*=1-g;look(L_((-.10,-1.52,.12),(.014,-.635,.100),g),L_((.0,-.05,.075),(.018,.0,.078),g),42,fs=6)
    else:garden('dusk');k=sm(r/3.6);look(OC+L_((-.35,-2.75,1.25),(-.30,-3.05,1.25),k),OC+L_((.0,-.1,1.20),(.0,-.1,1.16),k),40,fs=3.2)
    return s
def thu():use('D');world('#5a5f88',.30);D1.data.energy=1.5;D2.data.energy=9;tree(MUG,True);tree(MIT,False);tree(P2,False);P1.rotation_euler=(0,0,0)
def fast(t):return 2.35<=t<4.2 or 7.98<=t<8.60 or 11.48<=t<12.05 or 12.75<=t<13.85 or any(a<=t<a+.2 for a in OPEN.values()) or PEAS-.05<=t<PEAS+.70 or 20.7<=t<20.8 or 24.43<t<24.70 or 26.68<=t<27.3 or 28.82<=t<30.14 or 32.11<=t<33.62
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",*((720,1280,6) if len(sys.argv)<4 else (360,640,6)));print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
    elif sys.argv[1]=='count':print(sum(1 for i in range(int(END*FPS)) if not(i%2 and not any(abs(i/FPS-c)<.06 for c in CUT[1:]) and not fast(i/FPS))))
