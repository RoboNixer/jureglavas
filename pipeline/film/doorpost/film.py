exec(open('set5.py').read())
FPS=24;END=37.4
#    0 climb 1 the gap 2 pencil 3 years run past 4 bare wood 5 chat 6 ping 7 january 8 months 9 passes mum 10 tiptoe 11 hi down there 12 end
CUT=[0,4.25,6.35,8.15,12.10,15.75,18.95,21.45,23.25,25.05,27.75,30.55,32.4]
def L_(a,b,u):return V(a).lerp(V(b),u)
def base():
    nobody();MO.location=(60,0,0);light();pencil();tree(WEB,False);tree(KID,False);tree(TEEN,True);shoes('t')
    for o in AG.values():reveal(o,1)
    reveal(MUM,1);reveal(ELL,1);reveal(HI,0);[reveal(o,0) for o in KM]
def wide(x,z,h,fs=2.2,tz=None):d=h*46/36;look((x,-d,z),(x,0,tz if tz else z),46,f=d,fs=fs)
YR=[(4,'a'),(5,'a'),(6,'b'),(7,'b'),(8,'c'),(9,'c'),(10,'t'),(11,'t')]
def month(i,r,d):   # i = 0..11, r seconds into it: shadow stands, line is drawn
    for k in range(i):reveal(KM[k],1)
    a=-.26+.10*math.sin(i*1.7);light(5.2,a,-.38+.05*math.cos(i*1.1),'#ffdfae',9)
    person(f'k{i}',-.066);q=min(1,max(0,(r-.18*d)/(.55*d)));reveal(KM[i],q)
    x=-.049+.057*q;pencil(V((x,-.0245,ZK[i]+.001)),-.75,yaw=.2)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;base();e=sm(u)
    if s==0:
        k=sm((r-1.95)/1.70);z=.84+(1.50-.84)*k;H=.95+.545*k;light(t=t);n,h0=('s3',.95) if H<1.22 else ('s12',1.495)
        person(n,-.066);SI[n].scale=(.55+.45*H/h0 if n=='s3' else H/h0,1,H/h0);SI[n].location.x=-.066-SU_d.x*(-YS/SU_d.y)
        if 1.15<=r<1.95:swing((.061,-.0245,ZM['3']+.02),(r-1.15)/.45,r-1.6)
        tree(KID,H<1.22);tree(TEEN,H>=1.22);wide(-.085-.012*k,z,.70+.03*k-.03*min(1,r/1.95)*(1-k),3.2)
        if r<1.15:reveal(AG['3'],(r+.10)/.95);pencil(V((-.064+.125*min(1,(r+.10)/.95),-.0245,ZM['3']+(.0 if r<.45 else .02+.015*math.sin(r*30)*(r<.85)))),-.75,yaw=.2)
    elif s==1:light(t=t);person('s12',-.066);shoes('w','t');SH['w'].location=(-.44,-.13,0);wide(-.13,.90,2.04-.10*e,1.8);
    elif s==2:light(t=t);x=-.75+1.55*min(1,max(0,(r-.45)/.75));(person(f'r4{int(r*7)%2}',x,-1) if .3<r<1.35 else None);tree(KID,True);tree(TEEN,False);sw_=.03*math.exp(-max(0,r-.9)*1.6)*math.sin((r-.9)*8) if r>.9 else 0;pencil(None,0,sw_);wide(-.05,1.02,.60-.04*e,2.8);AG['12'].hide_render=True
    elif s==3:
        n=min(7,int(u*8));a,sh_=YR[n];q=u*8-n;light(5.2,-.24+.09*math.sin(n*2.1),-.40+.05*math.cos(n*1.7),('#ffdfae','#fff0d8','#ffd39a')[n%3],9,t=t);shoes(sh_);tree(KID,a<8);tree(TEEN,a>=8);AG['12'].hide_render=True;person(f'r{a}{int(q*2.0)%2}',-.76+.98*q,-1);pencil(None,0,.012*math.sin(t*9));wide(-.13,.84,1.80-.06*e,1.8)
    elif s==4:
        c_=sm((r-1.45)/1.35);light(5.0*(1-c_),fill=9+3*c_,cool=c_*.8,t=t,c='#ffd9a0');person('s7',-.066);AG['12'].hide_render=True;wide(-.085,1.10+.03*u,.70-.05*u,3.0)
    elif s==5:show(1 if r>=1.75 else 0);j=math.sin(t*140)*.0006*(1 if 1.75<r<1.95 else 0);MO.location=OA+V((j,0,0));look(OA+L_((.004,-.082,.268),(.0,-.062,.245),e),OA+V((.0,.012,0)),48,fs=8)
    elif s==6:show(2);j=math.sin(t*140)*.0013*(1 if r<.5 else 0);MO.location=OA+V((j,0,0));MO.rotation_euler=(0,0,.05+j*2);look(OA+L_((-.03,-.12,.240),(-.02,-.09,.218),u),OA+V((0,.022,0)),50,fs=5)
    elif s==7:month(0,r,d);wide(-.115,1.30,.94-.05*e,2.6)
    elif s==8:n=min(9,int(u*10));month(n+1,(u*10-n)*d/10,d/10);wide(.0,1.548+.012*u,.43-.035*e,3.4)
    elif s==9:
        month(11,max(0,min(1.0,(r-.55))),.9);(swing((.008,-.0245,ZK[11]+.001),(r-1.30)/.40,r-1.70) if r>1.30 else None);wide(.0,1.574,.345-.030*e,4)
    elif s==10:
        for o in KM:reveal(o,1)
        light(t=t,az=-.18);person('e',-.36,1);tp=[0,1,2,3,4][min(4,int(max(0,(r-.75))/.09))] if r<2.0 else max(0,4-int((r-2.0)/.06)) if r<2.25 else min(4,int((r-2.35)/.06)) if r>2.35 else 0
        person(f'mum{tp}',-.235,-1);shoes();wide(-.17,.905,2.06-.08*e,1.8)
    elif s==11:
        for o in KM:reveal(o,1)
        light(t=t);reveal(HI,(r-.0)/.9);pencil(V((-.055+.125*min(1,r/.9),-.0245,ZMUM+.060+.008*math.sin(r*40)*(r<.9))),-.75,yaw=.2) if r<.98 else swing((.070,-.0245,ZMUM+.060),(r-.98)/.42,r-1.40);wide(.0,1.606,.335-.018*e,4)
    else:
        for o in KM:reveal(o,1)
        light(t=t);reveal(HI,1);k=sm(r/3.4);wide(-.02,1.60-.30*k,.40+.95*k,2.4)
        z=1.60-.30*k;h=.40+.95*k
    return s
def fast(t):return t<3.7 or 1.95<t<3.7 or 6.75<t<7.6 or 8.15<=t<12.1 or 21.8<t<22.9 or 23.25<=t<25.05 or 25.6<t<27.0 or 28.4<t<30.5 or 30.55<=t<32.2
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        import time
        for q in sys.argv[2].split(','):T=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",720,1280,6);print(q,round(time.time()-T,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);import time;T0=time.time();n=0
        for i in range(int(END*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
