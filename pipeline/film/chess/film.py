exec(open('set4.py').read())
FPS=24;END=36.0
#    0 hook 1 quiet phone 2 Mia calls 3 my piece 4 Monday 5 lapse 6 snow 7 chat 8 ping 9 his ping 10 split 11 mate 12 sign 13 end
CUT=[0,3.30,5.30,7.0,8.85,11.75,15.05,17.65,20.55,21.75,23.0,27.0,29.4,31.15]
def L_(a,b,u):return V(a).lerp(V(b),u)
HH={'a':560,'b':720,None:1280};EDGE=(5,6,7,8,9,10,11,15,16,17);LAN=(-.150,.235,0)
def base():
    MO.location=(60,0,0);put(GP,None);put(MG,None);put(BK,None);lantern(None,0);flakes(0,0);leaves(0);pile(0);sign(0)
def old(u,t,lit=.35):   # last year: nobody moves anything
    season(u);game(1);s=sm((u-.74)/.26);pile(s);sign(0,s);leaves(min(1,max(0,(u-.16)/.62)),0,None,s);lantern(LAN,lit if u>.62 else 0,t);flakes(t,0 if u<.76 else (u-.76)/.24)
def new(u,t,q,fall=0):  # this year: one move every Sunday
    season(u);game(q,fall);s=sm((u-.74)/.26)*.8;pile(s,1);sign(1 if fall>=1 else 2,s);leaves(min(1,max(0,(u-.16)/.62)),0,EDGE,s);lantern(LAN,1 if u>.55 else 0,t);flakes(t,0 if u<.76 else (u-.76)/.24*.7);put(MG,(.238,-.135,0),-.5);put(BK,(.250,-.02,0) if False else None)
def pose(t,half=None):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;base();e=sm(u)
    if s==0:old(1,t,1);look(L_((.14,-.76,.44),(.09,-.64,.36),e),L_((.012,.03,.062),(.02,.05,.075),e),46,f=.80-.12*e,fs=5)
    elif s==1:old(1,t,1);put(GP,(.075,-.242,.006),.22);show(SGp,'quiet');look(L_((.10,-.62,.27),(.085,-.56,.235),e),L_((.055,-.18,.02),(.055,-.17,.025),e),46,f=.42,fs=4)
    elif s==2:
        season(.02);game(11);put(GP,(.075+.0009*math.sin(t*150)*(1 if (r%1)<.6 else 0),-.255,0),.12);show(SGp,'call');SGe(0);look(L_((.085,-.60,.30),(.08,-.54,.27),e),L_((.060,-.20,.0),(.060,-.18,.01),e),46,f=.42,fs=4)
    elif s==3:season(.03);game(11+min(1,max(0,(r-.35)/.75)),0,.045);SGe(0);look(L_((.27,-.21,.17),(.23,-.17,.14),e),(.045,.085,.032),50,fs=3.2)
    elif s==4:
        mon=t>=10.72;season(.0 if not mon else .06);game(min(1,max(0,(r-.15)/.6)));sign(0);SGe(min(1,max(0,(r-.75)/.35)));put(GP,(.095,-.248,0),.12);show(SGp,None);look(L_((.13,-.86,.44),(.11,-.80,.42),e),(.0,.03,.065),46,f=.82,fs=5)
        if mon:SU.rotation_euler=V((-.8,-.55,-.62)).to_track_quat('-Z','Y').to_euler();su.color=lin('#e8f0ff')[:3];su.energy=5
    elif s==5:old(.05+.68*(u**.9),t*1.0);look(L_((.11,-.82,.42),(.02,-.70,.34),e),L_((.0,.03,.065),(.0,.04,.075),e),46,f=.80-.1*e,fs=4.5)
    elif s==6:
        k=min(1,max(0,(r-.75)/.95));old(.74+.26*k,t,.35+.65*k);look(L_((-.15,-.38,.170),(-.10,-.42,.205),e),L_((.0,.06,.055),(.01,.09,.070),e),46,f=.36+.09*e,fs=3.6)
    elif s==7:
        show(SM,'chat2' if r>=1.6 else 'chat1');j=math.sin(t*140)*.0006*(1 if 1.6<r<1.8 else 0);MO.location=OA+V((j,0,0));look(OA+L_((.004,-.082,.262),(.0,-.062,.240),e),OA+V((.0,.014,0)),48,fs=8)
    elif s==8:show(SM,'lockm');j=math.sin(t*140)*.0013*(1 if r<.5 else 0);MO.location=OA+V((j,0,0));MO.rotation_euler=(0,0,.05+j*2);look(OA+L_((-.03,-.12,.235),(-.02,-.09,.212),u),OA+V((0,.024,0)),50,fs=5)
    elif s==9:
        season(0);game(0);SGe(0);put(MG,(-.075,-.238,0),2.6);j=math.sin(t*140)*.0013*(1 if r<.5 else 0);put(GP,(.045+j,-.250,0),-.10+j*2);show(SGp,'lockg');look(L_((.03,-.56,.27),(.03,-.51,.25),e),L_((.02,-.215,.01),(.02,-.205,.01),e),46,f=.38,fs=5)
    elif s==10:
        if half=='a':old(u,t)
        else:new(u,t,32*min(1,u/.97))
        if half=='a':look(L_((.09,-.68,.35),(.04,-.63,.33),e),(.0,.10,.207),46,f=.74,fs=6)
        else:look(L_((.09,-.68,.35),(.04,-.63,.33),e),(.0,-.01,.047),46,f=.74,fs=6)
    elif s==11:new(1,t,32+min(1,max(0,(r-.25)/.5)),max(0,(r-.85)/.45));tree(SG,False);k=e;look(L_((-.25,-.30,.25),(-.20,-.24,.20),k),L_((-.005,.09,.012),(-.0,.10,.012),k),46,fs=3.4)
    elif s==12:new(1,t,33,1);look(L_((.07,-.42,.17),(.045,-.36,.165),e),L_((.02,.2,.085),(.025,.24,.105),e),46,f=.60,fs=3.4)
    else:
        q=min(1,max(0,(r-.25)/.5))+min(1,max(0,(r-1.05)/.5));new(1,t,q);SGI[2].hide_render=True;SGI[1].hide_render=False;put(BK,(-.062,-.247,.004));put(GP,(.075,-.250,.006),.12);show(SGp,'call');k=sm(r/3.2);look(L_((.13,-.74,.45),(.10,-.96,.49),k),L_((.005,.03,.045),(.0,.03,-.035),k),46,f=.84+.2*k,fs=6)
    return s
def SGe(v):   # the sign drops into place
    tree(SG,v>.02);SG.location.z=.12*(1-sm(v)) if v<1 else 0
    if v>.02:SGI[1].hide_render=SGI[2].hide_render=SGS.hide_render=True
def fast(t):return t<3.3 or 11.75<=t<17.65 or 7.3<=t<8.2 or 8.95<=t<10.0 or 23.0<=t<27.0 or 27.0<=t<31.15 or 31.35<=t<32.8
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        for q in sys.argv[2].split(','):
            h=q[-1] if q[-1] in'ab' else None;t=float(q.rstrip('ab'));SG.location.z=0;pose(t,h);shoot(f"p_{t:05.2f}{h or ''}.jpg",720,HH[h],6)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);import time;T0=time.time();n=0
        order=[int(x) for x in range(int(END*FPS))]
        for i in order:
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            for h in(('a','b') if s==10 else (None,)):
                if h=='a' and i%2:continue
                p=f"fr/{i:04d}{h or ''}.jpg"
                if not os.path.exists(p):SG.location.z=0;pose(t,h);shoot(p,720,HH[h],6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
