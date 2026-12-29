exec(open('set4.py').read())
FPS=24;END=33.7
#    0 board 1 tally 2 thread 3 door 4 web  5 chat 6 ping  7 hang 8 drawer 9 three 10 tea  11 hammer 12 rec 13 end
CUT=[0,2.78,5.12,8.25,9.70,11.68,14.00,15.98,17.72,18.92,21.36,23.72,25.80,28.10]
def L_(a,b,u):return V(a).lerp(V(b),u)
def lights(where):
    a=where=='shop';su.energy=4.4 if a else 0;su.color=lin('#ffd9a0')[:3];FL.data.energy=14 if a else 0;RM.data.energy=5 if a else 0;DK.data.energy=3.4 if where=='phone' else 0;HK.data.energy=17 if where=='hall' else 0;HF.data.energy=7 if where=='hall' else 0;DL.data.energy=0;TK.data.energy=0
    bg.inputs[1].default_value=.22 if a else .20
def bounce(r,t0=.0,k=11,f=30):return math.exp(-(r-t0)*k)*math.sin((r-t0)*f) if r>t0 else 0
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d
    shop=s in(0,1,7,8,9,10,13);lights('shop' if shop else 'hall' if s in(3,4) else 'phone')
    dust(t);D=T['drill'];tree(D,s in(7,8,9,10,13));D.location=TL['drill'];D.rotation_euler=(0,0,0);tree(T['hammer'],s!=13);tree(TAG,s==13);tree(TEA,s==10);DR.location=(0,FY,0);tree(HM2,s==11);T['sd1'].rotation_euler=(0,.025*math.sin(t*2.1),0)
    GL.location=(-.215,-.36,0)
    if s==0:
        k=sm(u);look(L_((.03,-1.56,.69),(.03,-1.20,.67),k),L_((.0,0,.70),(.025,0,.665),k),50,fs=5)
    elif s==1:
        k=sm(u);look(L_((-.10,-.40,.60),(.14,-.36,.655),k),L_((-.02,0,.672),(.085,0,.655),k),52,fs=3.2,roll=.10-.05*k)
    elif s==2:
        # first message readable, then two years fly past, stop on the last one
        p=0 if r<.62 else sm((r-.62)/1.05)**1.0;scroll(p,r>=1.80);j=math.sin(t*140)*.0005*(1 if 1.80<r<1.95 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,0);look(OA+L_((.004,-.070,.262),(0,-.050,.240),sm(u)),OA+V((0,.004,0)),48,fs=8)
    elif s==3:
        SPI.location=(-.040,-.018,.10);look(HX+L_((.03,-.98,.30),(.045,-.78,.25),sm(u)),HX+L_((.02,0,.185),(.045,0,.165),sm(u)),46,fs=4)
    elif s==4:
        z=.118-.034*sm(u*1.1);x=-.040+.004*math.sin(t*3);SPI.location=(x,-.018,z);setpts(STH,[(-.040,-.014,.150),((x-.040)/2,-.016,(.15+z)/2),(x,-.018,z+.006)]);look(HX+L_((.05,-.44,.27),(.09,-.40,.225),sm(u)),HX+L_((.062,-.03,.200),(.088,-.03,.190),sm(u)),50,f=None,fs=3.4)
    elif s==5:
        on=r>=1.32;screen('chat2' if on else 'chat1');j=math.sin(t*140)*.0006*(1 if 1.32<r<1.5 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,0);look(OA+L_((.004,-.082,.262),(.0,-.062,.240),sm(u)),OA+V((.0,.012,0)),48,fs=8)
    elif s==6:
        screen('lock');j=math.sin(t*140)*.0013*(1 if r<.5 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,.05+j*2);look(OA+L_((-.03,-.12,.235),(-.02,-.09,.212),u),OA+V((0,.018,0)),50,fs=5)
    elif s==7:
        q=sm(min(1,r/.92));e=1-q;b=bounce(r,.92);x,y,z=TL['drill'];D.location=(x+.16*e,y-.62*e,z-.20*e+.05*math.sin(q*pi)+.004*b);D.rotation_euler=(.30*e+.035*b,.42*e+.06*b,-.7*e);look(L_((.05,-1.30,.62),(.045,-1.02,.655),sm(u)),L_((.03,0,.64),(.035,0,.645),sm(u)),50,f=L_((1.0,0,0),(1.0,0,0),0).x*(1.30-.28*sm(u)-.55*e),fs=5)
    elif s==8:
        q=sm((r-.18)/.95);DR.location=(0,FY-.30*q,0);DL.data.energy=3.5;look(L_((.10,-1.62,.30),(.06,-1.56,.42),sm(u)),L_((0,-.62,-.10),(0,-.72,-.13),sm(u)),54,fs=4)
    elif s==9:
        q=sm(min(1,(r+.25)/.65));DR.location=(0,FY-.30-.258*q,0);DL.data.energy=7;k=sm(u);look(L_((.0,-1.02,.84),(.0,-.93,.70),k),L_((0,-.885,-.15),(0,-.875,-.15),k),46,fs=6)
    elif s==10:
        steam(t);TK.data.energy=5;GL.location=(-.215,-.36,0);k=sm(u);look(L_((.0,-1.02,.34),(.0,-.90,.285),k),L_((0,-.30,.045),(0,-.31,.055),k),48,fs=5)
    elif s==11:
        screen('gran1' if r<1.05 else 'gran2');j=math.sin(t*140)*.0009*(1 if r<.25 or 1.05<r<1.2 else 0);MO.location=OA+V((-.006+j,.024,.004));MO.rotation_euler=(0,0,.04);k=sm(u);look(OA+L_((.006,-.10,.345),(.004,-.08,.312),k),OA+V((.004,.006,0)),46,fs=8)
    elif s==12:
        on=r>=1.05;screen('rec2' if on else 'rec1');j=math.sin(t*140)*.0006*(1 if 1.05<r<1.22 else 0);MO.location=OA+V((j,0,.004));MO.rotation_euler=(0,0,0);look(OA+L_((.004,-.082,.262),(.0,-.062,.240),sm(u)),OA+V((.0,.012,0)),48,fs=8)
    else:
        a=.10*math.exp(-r*.9)*math.cos(r*4.2);TAG.rotation_euler=(-.05,a,0);k=sm(min(1,u*1.25));look(L_((.17,-1.02,.66),(.125,-1.46,.56),k),L_((.175,0,.640),(.125,0,.565),k),50,fs=5)
    return s
FAST=((5.7,7.05),(15.98,17.2),(17.85,19.4))
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        for q in map(float,sys.argv[2].split(',')):pose(q);shoot(f"p_{q:05.2f}.jpg",*((720,1280,6) if len(sys.argv)<4 else (450,800,4)))
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True)
        for i in range(int(END*FPS)):
            t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
            if i%2 and s!=6 and not any(abs(t-c_)<.06 for c_ in CUT[1:]) and not any(a<=t<b for a,b in FAST):continue
            p=f'fr/{i:04d}.jpg'
            if not os.path.exists(p):pose(t);shoot(p)
