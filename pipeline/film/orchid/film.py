exec(open('set3.py').read())
FPS=24;END=36.6
#    0 hook 1 tag 2 note 3 macro 4 lapse 5 dead  6 swap 7 love 8 friend 9 bud 10 chat 11 ping 12 lapse2 13 pink 14 chart 15 end
CUT=[0,3.2,4.5,6.58,8.5,12.67,15.65,17.75,18.75,20.88,22.05,25.05,26.55,28.4,30.1,33.12]
def K(t,*ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:return x+(y-x)*sm((t-a)/(b-a))
    return ks[-1][1]
def L_(a,b,u):return V(a).lerp(V(b),u)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d
    old=s in(2,3,4,5);W=W1 if old else W2;two=s>=8 and s not in(10,11);phone=s in(10,11)
    W1.vis(old);W2.vis(not old and not phone);PK.vis(two)
    for e in(NT1,NT2,NT3,TG,KEY,BAG,TPE,*FB_):tree(e,False)
    can(None);PUD.hide_render=True;snow(t);W.e.location=(0,0,0);W.set(1,0,1,t);PK.e.location=(.185,.0,0)
    def tag(x=-.022,y=-.077,z=.108,rz=.10,ph=0):tree(TG,True);TG.location=(x,y,z);TG.rotation_euler=(-.10+.02*math.sin(t*2+ph),.06*math.sin(t*2.3+ph),rz)
    def note1():tree(NT1,True);NT1.location=(-.052,-.125,.0);NT1.rotation_euler=(-.30,0,-.06);tree(KEY,True);KEY.location=(.040,-.135,.004);KEY.rotation_euler=(0,0,-.35)
    if s==0:
        hour(9.4);tag();PUD.hide_render=False;PUD.location=(.02,-.05,.0004);q=.055+.05*sm(u);PUD.scale=(q*1.25,q*1.25,1);can(V((.050,-.040,.190)),.42,1,.112,t);k=sm(u);look(L_((.05,-.82,.29),(.03,-.70,.245),k),L_((.045,0,.245),(.030,0,.212),k),46,fs=3.2)
    elif s==1:
        hour(9.4);tag();PUD.hide_render=False;PUD.location=(.02,-.05,.0004);PUD.scale=(.13,.13,1);can(V((.050,-.040,.190)),.42,1,.112,t);look(L_((-.01,-.36,.105),(-.018,-.325,.098),u),(-.022,-.077,.080),50,f=.27-.03*u,fs=4)
        for i,d_ in enumerate(DR2):d_.hide_render=False;a=(r*1.3+i*.37)%1;h_=min(1,a/.45);d_.location=(-.022+.012*(i-1),-.0795,.034 if a<.45 else .034-.034*((a-.45)/.55)**2);d_.scale=(h_,h_,h_*(1 if a<.45 else 1.25))
    elif s==2:
        hour(9);note1();look(L_((-.03,-.70,.20),(-.040,-.53,.135),sm(u)),L_((-.01,-.06,.13),(-.034,-.11,.060),sm(u)),46,f=.58-.16*sm(u),fs=4)
    elif s==3:
        hour(9.3);look(L_((.02,-.40,.42),(.13,-.36,.39),u),L_((.05,-.02,.395),(.095,-.03,.375),u),52,fs=2.6)
    elif s==4:
        note1();g=max(0,(r-1.75)/(d-1.75));g=g*g*(3-2*g)*.6+g*.4;hour(10+g*96 if g<1 else 9.6);W.set(1,1.0*g,1,t);snow(t+g*26);look(L_((.03,-1.02,.33),(.03,-.94,.30),sm(u)),(.03,0,.225),46,fs=4.5)
    elif s==5:
        hour(7.9);note1();W.set(1,1,0,t);k=sm(u);look(L_((-.01,-.66,.23),(-.0,-.76,.24),k),L_((.0,-.05,.13),(.008,-.02,.16),k),46,f=.60+.09*k,fs=4)
    elif s==6:
        hour(12);q=min(1,r/.30);z=.10*(1-q*q)+(.010*math.sin(min(1,(r-.30)/.16)*pi) if .30<r<.46 else 0);W.e.location=(0,0,z);tag(z=.108+z);TG.rotation_euler=(-.10,(.55*math.exp(-r*2.6)*math.cos(r*11)),.10);tree(BAG,True);look(L_((.0,-.98,.30),(-.0,-.80,.26),sm(u)),L_((-.03,0,.215),(.0,0,.20),sm(u)),46,fs=4)
    elif s==7:
        hour(12);tag();tree(NT3,True);NT3.location=(.052,-.088,.0);NT3.rotation_euler=(-.25,0,.10);look(L_((.025,-.56,.13),(.025,-.50,.11),u),(.020,-.08,.040),46,fs=4.5)
    elif s==8:
        hour(12);tag();q=sm(min(1,r/.55));PK.e.location=(.185+.36*(1-q),.0,0);PK.set([.85,.35,.2,.12,0,0,0],0,1,t);k=sm(u);look(L_((.04,-1.10,.30),(.145,-1.30,.32),k),L_((.05,0,.215),(.145,0,.195),k),46,fs=4.5)
    elif s==9:
        hour(12);PK.set([.85,.35,.2,.12,0,0,0],0,1,t);look(L_((.215,-.42,.39),(.25,-.37,.375),u),(.24,-.02,.355),52,fs=2.8)
    elif s==10:
        on2=r>=1.55
        for i,o in enumerate(SC):o.hide_render=i!=(1 if on2 else 0)
        j=math.sin(t*140)*.0006*(1 if 1.55<r<1.75 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,0);look(OA+L_((.004,-.082,.262),(.0,-.062,.240),sm(u)),OA+V((.0,.014,0)),48,fs=8)
    elif s==11:
        for i,o in enumerate(SC):o.hide_render=i!=2
        j=math.sin(t*140)*.0013*(1 if r<.5 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,.05+j*2);look(OA+L_((-.03,-.12,.235),(-.02,-.09,.212),u),OA+V((0,.024,0)),50,fs=5)
    elif s==12:
        g=u;hour(9.7+g*24*4 if g<.985 else 9.7);tag();op=[min(1,max(0,b0+(g*1.35-.13*i)*1.25)) for i,b0 in enumerate((.85,.35,.2,.12,0,0,0))];PK.set(op,0,1,t);snow(t+g*20);ph=(g*4)%1;q=max(0,math.sin(pi*min(1,ph/.55)))
        can(V((.240+.12*(1-q),-.040,.185+.05*(1-q))),.10+.36*q,1 if q>.6 else 0,.112,t);look(L_((.145,-1.30,.32),(.15,-1.22,.31),sm(u)),L_((.145,0,.195),(.15,0,.20),sm(u)),46,fs=5)
    elif s==13:
        hour(14.6);PK.set(1,0,1,t);look(L_((.18,-.44,.41),(.28,-.40,.36),u),L_((.235,-.02,.375),(.275,-.03,.35),u),50,fs=2.6)
    elif s==14:
        hour(14.8);PK.set(1,0,1,t);tag(x=.034,y=-.070,rz=.42);[tree(e,True) for e in FB_];tree(TPE,True);tree(NT2,True);NT2.location=(.018,-.135,.0);NT2.rotation_euler=(-.22,0,.06);k=sm(u*1.25);look(L_((-.02,-.92,.33),(-.0,-.68,.13),k),L_((-.022,0,.25),(-.016,-.1,.058),k),46,f=(.84-.27*k),fs=4.5)
    else:
        hour(15);PK.set(1,0,1,t);PUD.hide_render=False;PUD.location=(-.02,-.06,.0004);PUD.scale=(.09+.03*u,)*2+(1,);tag();q=sm((r-.1)/.6);can(V((-.034-.12*(1-q),-.040,.195+.05*(1-q))),.10+.34*q,1 if r>.55 else 0,.112,t);CAN.rotation_euler=(0,-(.10+.34*q),pi);k=sm(u);look(L_((.145,-1.22,.24),(.145,-1.36,.21),k),L_((.14,0,.20),(.14,0,.145),k),46,fs=5)
    return s
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        for q in map(float,sys.argv[2].split(',')):pose(q);shoot(f"p_{q:05.2f}.jpg",720,1280,6)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True)
        for i in range(int(END*FPS)):
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            if s!=11 and i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not(15.65<=t<16.25 or 18.75<=t<19.4):continue
            p=f'fr/{i:04d}.jpg'
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6)
