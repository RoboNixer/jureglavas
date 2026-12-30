exec(open('set10.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.75
S.cycles.transparent_max_bounces=22
FPS=24;END=45.6
#   0 cupboard | 1 the tag | 2 house | 3 baby | 4 NYE | 5 cat | 6 fridge gap | 7 glasses | 8 Dad's glass goes home | 9 last new year | 10 chat | 11 pings | 12 fridge | 13 pop | 14 pour | 15 cupboard end
CUT=[0,2.12,4.02,7.25,9.35,11.38,13.38,15.95,17.62,20.10,22.22,24.20,28.42,34.55,35.92,36.70,38.32,39.98]
T_TAG=[8.80,10.82,12.83,15.12];T_M1,T_M2,T_REPLY,T_ME,T_DAD,T_POP=30.30,31.95,32.95,34.72,35.08,37.27
OB,OC=V((20,0,0)),V((40,0,0))
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1+2.2*(min(1,max(0,u))-1)**3+1.2*(min(1,max(0,u))-1)**2
FW=[(36.70,'#ff5f94'),(37.28,'#ffd23c'),(37.66,'#4fc3ff'),(38.15,'#ff5f94'),(38.8,'#ffb24a'),(39.4,'#ffd23c')]
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        use('B');cup(True,t);doors(.36+.64*OUTC((t+.02)/.80));q=.62*OUTC(t/1.3)+.38*sm(t/3.0);look(OB+L_((.03,-.92,.20),(-.02,-.47,.17),q),OB+L_((0,.075,.135),(0,.075,.120),q),50,fs=8)
    elif s==1:
        use('B');cup(True,.35+r,9,2.05*(1-min(1,r/1.45))**2.2-.12);doors(1);look(OB+L_((-.10,-.36,.22),(.02,-.33,.17),e),OB+L_((0,.075,.125),(0,.075,.120),e),50,fs=8)
    elif s==2:
        use('B');cup(True,t+3);doors(1);q=sm(r/2.6);look(OB+L_((.03,-.33,.335),(.17,-.255,.165),q),OB+L_((0,.075,.290),(.032,.045,.150),q),50,fs=8)
    elif s==3:
        use('A');light('day',t);k=t-T_TAG[0];scene('house',tags=['t_dad','t_house'] if k>=0 else ['t_dad'],k=k if k>=0 else 9,t=t,front=k>=0);cam_(e,k)
    elif s==4:
        use('A');light('day',t+2);k=t-T_TAG[1];g=['t_dad','t_house'];scene('baby',tags=g+['t_baby'] if k>=0 else g,k=k if k>=0 else 9,t=t,front=k>=0);bal.location.z=.335+.004*math.sin(t*2);bal.rotation_euler=(0,.06*math.sin(t*1.6),0);cam_(e,k)
    elif s==5:
        use('A');light('eve',t);k=t-T_TAG[2];g=['t_dad','t_house','t_baby','t_x1'];clockset(11,55+r);scene('ny',tags=g+['t_ny'] if k>=0 else g,k=k if k>=0 else 9,t=t,cnf=True,front=k>=0);cam_(e,k,(0,-1.0,.25),(.0,0,.182),.35)
    elif s==6:
        use('A');light('day',t+4);k=t-T_TAG[3];g=['t_dad','t_house','t_baby','t_x1','t_ny','t_x6'];scene('cat',tags=g+['t_cat'] if k>=0 else g,k=k if k>=0 else 9,t=t,front=k>=0);cat(t,r,k);cam_(e,k,(0,-.90,.225),(-.012,0,.128))
    elif s==7:
        use('C');fridge(False,t,k=min(1,.15+r*9));look(OC+L_((.02,-1.02,.20),(.0,-.82,.17),e),OC+V((0,.08,.13)),50,fs=8)
    elif s==8:
        use('A');light('eve',t);scene(None,tags=[q for q in ALL if q not in('t_x2','t_ny')],t=t,mine=True);BA.root.location=(.105,.10,0);G2.root.location=(-.122,-.11,0);G3.root.location=(-.050,-.14,0);GD.root.location=(.026,-.11,0);z=.018*math.sin(pi*min(1,max(0,(r-.75)/.55)));a=.16*math.sin(pi*min(1,max(0,(r-.75)/.55)))
        for g,sg in((G2,1),(G3,0),(GD,-1)):g.root.location.z=z;g.root.rotation_euler=(0,a*sg,0)
        look(L_((-.03,-.90,.20),(.0,-.80,.18),e),L_((0,-.12,.125),(0,-.12,.120),e),50,fs=4)
    elif s==9:
        use('A');light('eve',t);scene(None,tags=[q for q in ALL if q!='t_x5'],t=t);look(L_((.13,-.54,.19),(.10,-.47,.17),e),L_((.074,-.02,.108),(.078,-.02,.112),e),50,fs=6)
    elif s==10:
        use('A');light('eve',t);scene('home',t=t);tree(BA.root,False);co_.hide_render=cq.hide_render=True;GD.root.location=(0,-.150,.040);GD.root.rotation_euler=(-pi/2+.03,0,0);look(L_((.05,-.42,.50),(.03,-.36,.44),e),L_((.012,-.055,.02),(.012,-.050,.02),e),50,fs=7)
    elif s==11:
        use('A');light('sad',t);clockset(0,5+r*.3);scene('last',t=t,dad=False,cnf=True,sway=.004,mine=True);tree(CLK,True);BA.root.location=(-.035,.075,0);G2.root.location=(-.052,-.075,0);G3.root.location=(.024,-.055,0);q=sm(r/3.6);look(L_((.03,-.98,.26),(.060,-.62,.235),q),L_((.01,0,.135),(.040,-.03,.080),q),50,fs=6)
    elif s==12:
        use('A');light('eve',t);scene('phone',t=t,sway=.006);show(SC,'chat2' if t>=T_REPLY else 'chat1b' if t>=T_M2 else 'chat1' if t>=T_M1 else 'chat0');z=math.sin(t*140)*.0010*(0<=t-T_REPLY<.15);PH_.location=(z,-.155,.087-.17*(1-OUTC((r+.03)/.55)));PH_.rotation_euler=(1.40,0,.02);q=sm(r/4.2);look(L_((.02,-.50,.130),(.0,-.440,.120),q),L_((0,-.155,.108),(0,-.155,.108),q),50,fs=9)
    elif s==13:
        use('A');light('day',t);scene('two',t=t,sway=.006);show(SM,'me' if t>=T_ME else 'me0');show(SD,'dad' if t>=T_DAD else 'dad0')
        for P_,x,T0,rz in((PM,-.044,T_ME,.05),(PD,.044,T_DAD,-.05)):P_.location=(x+math.sin(t*140)*.0013*(0<=t-T0<.40),-.155,.086);P_.rotation_euler=(1.42,0,rz)
        look(L_((0,-.70,.125),(0,-.655,.118),e),(0,-.155,.100),50,fs=9)
    elif s==14:
        use('C');fridge(True,t,True,.075);look(OC+L_((-.06,-.52,.19),(-.03,-.45,.19),e),OC+V((0,.075,.176)),50,fs=7)
    elif s==15:
        use('A');a=t-T_POP;light('mid',t,[(t-q,c_) for q,c_ in FW]);scene(None,'BO',['t_dad'],t=t,cnf=True,sway=.02+.05*math.exp(-max(0,a)*3)*(a>0));tree(POP,True);pop(a);CK.location.x+=.0009*math.sin(t*170)*(a<0)*min(1,r*4);k=sm(a/.5) if a>0 else 0;look(L_((.02,-.50,.30),(.0,-.72,.345),k),L_((0,0,.268),(0,0,.330),k),50,fs=7)
    elif s==16:
        use('A');light('mid',t,[(t-q,c_) for q,c_ in FW]);scene(None,'BO',['t_dad'],t=t,cnf=True,sway=.03);l=min(1,max(0,(r-.05)/1.42));th=1.86-.10*sm((r-1.44)/.22)*3;g=V((.0,-.05,.0045));GD.root.location=g;GD.fill(l**.75*.92,.018*math.sin(pi*min(1,l*1.02))+.003,t)
        tip=V((g.x-.010,g.y,.262+.05*sm((r-1.46)/.22)));R_=V((math.sin(th)*.297,0,math.cos(th)*.297));BO.root.location=tip-R_;BO.root.rotation_euler=(0,th,0)
        STM.hide_render=not(0<=r<1.50);z1=.0045+.0835+.100*l**.75*.92;h0=min(1,(r+.02)/.08);p0=tip+V((.004,0,-.006));setpts(STM,[tuple(p0+V((.012*(1-(1-w)**2),0,(z1-p0.z)*w*h0))) for w in [j/5 for j in range(6)]])
        look(L_((.03,-.56,.20),(.015,-.46,.175),e),L_((-.006,-.05,.165),(.0,-.05,.150),e),50,fs=7)
    else:
        use('B');cup(False,t,t-40.12);doors(1)
        q=sm(r/2.0);look(OB+L_((.02,-.80,.20),(.005,-.94,.13),q),OB+L_((.005,.07,.150),(.005,.07,.062),q),50,fs=8)
    return s
def cam_(e,k,a=(0,-.95,.235),b=(.0,0,.150),zz=1):
    z=sm(k/.25) if k>0 else 0;look(L_(a,(a[0]-.0,a[1]+.05,a[2]-.005),e)+V((0,.13*z*zz,-.01*z)),V(b)+V((0,0,.020*z)),50,fs=8)
def cat(t,r,k):
    HEAD.rotation_euler=(.10+.10*math.sin(r*2.2),.05*math.sin(t*1.7),-.30+.55*sm((k)/.35) if k>-.05 else -.30);HEAD.location=(0,.004+.010*sm(r/.9),.128)
    for i,e_ in enumerate(EAR):e_.rotation_euler=(-.10-.35*math.exp(-((r-.9-i*.25)/.07)**2),(-1,1)[i]*.34,0)
    FLM.scale=(1,1,1+.14*math.sin(t*19)+.08*math.sin(t*31));FLM.location=(.0008*math.sin(t*13),0,.068)
def fast(t):return t<.95 or 2.05<=t<3.6 or any(T-.05<=t<T+.62 for T in T_TAG) or 18.3<=t<19.0 or 28.4<=t<29.0 or 34.68<=t<35.55 or 36.65<=t<39.95 or 39.9<=t<40.9
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=648,1152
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
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
