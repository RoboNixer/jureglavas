exec(open('set5.py').read())
FPS=24;END=38.0
#    0 station bulb 1 porch bulb, pull out 2 leftovers 3 keys, dark 4 dad 22:10 5 porch rain 6 dad ->03:00 7 chat 8 ping 9 list 10 home safe 11 light out 12 dad asleep 13 station 14 end
CUT=[0,3.95,6.72,10.95,12.40,14.85,16.15,19.10,21.30,23.62,25.30,26.95,29.40,31.10,33.45]
OFF=28.70   # the click
def L_(a,b,u):return V(a).lerp(V(b),u)
OB,OC,OD=V((20,0,0)),V((40,0,0)),V((60,0,0))
MAC=(V((.045,-.345,-.055)),V((.004,0,.006)),50)   # the framing both bulbs share
def station(t,W=5):
    use('A');BA.lit(1,W,t);world('#8a7466',.30)
def porch(t,k=1,moon=.0,win=1,W=15):
    use('B');BB.lit(k,W,t);world('#4a6cb0',.10+.14*moon);B1.data.energy=34+16*moon;B2.data.energy=34*moon
    B_(MC['wlit'],'Emission Strength').default_value=1.6*win;B_(MC['curt'],'Emission Strength').default_value=.6*win
def kitchen(day,box_=True,st=1,keys=None,ph=None,scr=None,mug=None,under=1):
    use('C');C1.data.energy=21 if day else 2.6;C1.data.color=lin('#fff2dc' if day else '#6f8fe0')[:3];C2.data.energy=0 if day else 7.5*under;world('#c8d4e8' if day else '#33456f',.36 if day else .10+.12*(1-under))
    tree(FB,box_);ST1.hide_render=not(box_ and st==1);ST2.hide_render=not(box_ and st==2);tree(KY,bool(keys));tree(MU,bool(mug));tree(PC,ph is not None)
    if box_:FB.location=(0,0,0);FB.rotation_euler=(0,0,0)
    if keys:KY.location=keys[0];KY.rotation_euler=(0,0,keys[1])
    if mug:MU.location=mug
    if ph is not None:PC.location=ph[0];PC.rotation_euler=(0,0,ph[1]);show(SC,scr)
def dad(h,m,mode,scr='none',warm=1):   # mode up: lamp on, porch glow behind; asleep: moonlight, glasses folded away
    use('D');clockset(h,m);up=mode=='up';D1.data.energy=13*warm if up else 0;D2.data.energy=2.4 if up else 1.2;D3.data.energy=0 if up else 9
    B_(MC['lsh'],'Emission Strength').default_value=.9*warm if up else 0;PG.hide_render=not up;B_(MC['nsky'],'Emission Strength').default_value=.9 if up else 2.2;world('#4a5a88',.20 if up else .22)
    PD_.location=(.088,-.075,0);PD_.rotation_euler=(0,0,-.22);show(SD,scr)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);M0,M1,ML=MAC
    if s==0:station(t);k=sm(u*1.02);look(L_((.13,-.80,-.09),M0,k),L_((.0,.0,-.065),M1,k),ML,f=.81*(1-k)+.345*k,fs=3.2)
    elif s==1:k=sm(max(0,(r-.35)/(d-.35)));porch(t,W=6+58*k**1.3);look(OB+L_(M0,(.10,-4.3,-.52),k**1.15),OB+L_(M1,(.10,.1,-.93),k),ML-8*k,f=.345+4.0*k**1.15,fs=3.2)
    elif s==2:kitchen(False);look(OC+L_((-.20,-.50,.20),(-.05,-.33,.38),sm(u*1.15)),OC+L_((-.01,.0,.055),(.0,.005,.07),e),46,fs=4)
    elif s==3:
        k=1-(1-min(1,r/.42))**3;off=r>.98;kitchen(False,keys=((.095-.0+.16*(1-k),-.150-.10*(1-k),0),-.9+1.6*(1-k)),ph=((-.085,-.150,0),.16),scr=None,under=0 if off else 1);look(OC+L_((.02,-.68,.70),(.01,-.62,.65),e),OC+V((.0,-.055,.02)),46,fs=5)
    elif s==4:dad(10,10,'up');look(OD+L_((.02,-.74,.40),(.02,-.66,.37),e),OD+V((-.0,.02,.075)),42,fs=4.5)
    elif s==5:porch(t);look(OB+L_((.34,-.95,-.44),(.26,-.80,-.38),u),OB+V((.03,.05,.0)),46,f=.92-.14*u,fs=2.8)
    elif s==6:
        q=11+4*sm(r/1.05);dad(int(q),(q%1)*60,'up','three' if r>1.1 else None,warm=.8);look(OD+L_((.02,-.66,.37),(.03,-.56,.29),sm(r/2.9)),OD+L_((.0,.02,.075),(.032,.035,.062),sm(r/2.9)),42+4*e,fs=4.0)
    elif s==7:kitchen(True,box_=False,ph=((0,-.02,0),0),scr='chat2' if r>=1.45 else 'chat1',mug=(.115,.075,0));j=math.sin(t*140)*.0006*(1 if 1.45<r<1.65 else 0);PC.location.x=j;look(OC+L_((-.02,-.135,.262),(-.006,-.105,.240),e),OC+L_((.0,-.005,0),(0,-.004,0),e),46,fs=8)
    elif s==8:j=math.sin(t*140)*.0013*(1 if r<.5 else 0);kitchen(False,ph=((j,-.135,0),.05+j*2),scr='lock');FB.location=(.03,.075,0);look(OC+L_((-.05,-.36,.215),(-.03,-.31,.190),e),OC+L_((.0,-.095,.012),(.0,-.105,.010),e),46,f=.313-.056*e,fs=6)
    elif s==9:kitchen(False,ph=((0,-.135,0),.05),scr='list');FB.location=(.03,.075,0);look(OC+L_((-.01,-.262,.228),(.0,-.236,.196),e),OC+L_((-.004,-.108,0),(-.004,-.100,0),e),48,fs=7)
    elif s==10:kitchen(False,ph=((0,-.135,0),.05),scr='dad2' if r>=.95 else 'dad1');FB.location=(.03,.075,0);look(OC+L_((.0,-.225,.190),(.0,-.215,.178),e),OC+V((.0,-.108,0)),48,fs=7)
    elif s==11:
        g=t-OFF;k=1 if g<0 else math.exp(-g*7.5);m=sm((g-.1)/.7);porch(t,k,m,1 if g<.34 else 0);look(OB+L_((.30,-1.02,-.36),(.20,-.92,-.33),u),OB+L_((.035,.05,-.06),(.03,.05,-.05),u),46,f=1.05-.1*u,fs=3.0)
    elif s==12:dad(10,5,'asleep','got');look(OD+L_((.045,-.56,.30),(.03,-.60,.32),e),OD+V((.025,.02,.055)),42,fs=4.0)
    elif s==13:station(t);look(L_(M0,(.10,-.62,-.08),e),L_(M1,(.01,0,-.035),e),ML,f=.345+.28*e,fs=3.2)
    else:kitchen(True,st=2,mug=(-.17,.10,0));k=sm(r/3.0);look(OC+L_((.05,-.30,.36),(.03,-.40,.44),k),OC+L_((.0,.0,.075),(.0,-.050,.03),k),46,fs=5)
    return s
def fast(t):return 19.1<=t<26.95 or 1.6<=t<3.95 or 4.3<=t<6.72 or 10.95<=t<11.45 or 16.15<=t<17.25 or 28.66<=t<29.25 or 21.3<=t<21.82
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        import time
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",720,1280,6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);import time;T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
