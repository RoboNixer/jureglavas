exec(open('set7.py').read())
FPS=24;END=38.2
#   0 window hook 1 sequins 2 gift box 3 strap 4 window 2023-24 5 SHUT 6 the date 7 Gran asks 8 chat 9 ping 10 gone dancing 11 hems 12 shadows 13 Tom 14 morning + logo
CUT=[0,4.10,5.95,7.35,9.30,12.60,14.45,18.05,21.05,24.50,25.80,27.20,28.75,30.20,34.20]
Y0=2.32;Y24=10.60   # the jump from 2023 to 2024 inside shot 4
def L_(a,b,u):return V(a).lerp(V(b),u)
OB,OC=V((20,0,0)),V((40,0,0))
def T_(e,v):tree(e,v)
def window(day=0,dress=1,h1=0,h2=0,fl=0,st=0,him=0,arm=1,sign=1,shut=0,gone=0,tom=0,her=1,flash=0,fc='#ffffff'):
    use('A');T_(HER,her);T_(G1,dress and her);T_(HAT,h1 and her);T_(HIM,him);T_(HAT2,h2 and him);T_(ARM,him and arm);T_(ARM2,him and not arm);T_(TB,fl>0);T_(FL2,fl>1);T_(STR,st);T_(HB,sign);T_(SH,shut);T_(GONE,gone and her);T_(TOM,tom and him)
    k=1-.45*day;A1.data.energy=26*k;A2.data.energy=20*k;A3.data.energy=9*k;A4.data.energy=7*k;A5.data.energy=62*day;A6.data.energy=16+30*flash;A6.data.color=lin(fc if flash else '#ffd9b8')[:3];world('#cfe0ff' if day else '#4a2a60',.36*day+.16);B_(MC['bulbm'],'Emission Strength').default_value=9 if not day else 5
def blights(x):
    for o,q in((B1,-.5),(B2,.5),(B3,.6)):o.location.x=20+x+q
def table(x=0):use('B');blights(x);world('#d8c8e0',.40);B1.data.energy=13;B1.data.color=lin('#ffdcae')[:3];B2.data.energy=5;B3.data.energy=4
def desk(scr,day):
    use('B');blights(2);show(SC,scr);B1.data.energy=5 if day else 3.5;B1.data.color=lin('#fff0dc' if day else '#8fa0ff')[:3];B2.data.energy=2.5 if day else .5;B3.data.energy=2.2 if day else 2.0;world('#ffe9d8' if day else '#4a4a90',.35 if day else .30)
def room(mode,t=0):
    use('C');dance=mode!='morning';T_(EL,mode!='wall');T_(GR,mode!='wall');T_(MOR,not dance);GH.hide_render=mode!='hems';[setattr(o,'hide_render',mode!='hems') for o in GR.children if o.name.startswith('cbt')];SK.hide_render=mode!='hems';CDG.hide_render=mode!='hems'
    MB.data.energy=dict(hems=700,wall=1500,morning=0)[mode];MBm.inputs['Rotation'].default_value=(0,.12*math.sin(t*.7),t*.55);C1.data.energy=dict(hems=42,wall=6,morning=6)[mode];C2.data.energy=16 if dance else 0;KL.data.energy=520 if mode=='wall' else 0;SUN.data.energy=0 if dance else 7
    MB.location=(40.0,-1.0,1.95) if mode=='hems' else (40.0,-.9,1.5);world('#3a2a50' if dance else '#cfdcff',.34 if dance else .40);LAB.rotation_euler=(0,0,t*3.4);clockset(12,0);B_(MC['lsh'],'Emission Strength').default_value=2.0 if dance else .3
    if mode=='wall':shadows(t)
    else:noshadows()
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    fw=lambda t0,q=.55:max(0,1-abs(t-t0)/q)**2 if t>=t0 else 0
    if s==0 and t<Y0:window(flash=fw(.35)+.8*fw(1.9),fc='#ffd0a0' if t<1.5 else '#ff9ad0');look(L_((-.22,-3.10,1.16),(-.20,-2.80,1.12),e),L_((-.185,0,.955),(-.185,0,.975),e),56,fs=2.0)
    elif s==0:window(flash=.6*fw(1.9,1.6),fc='#ff9ad0');q=sm((t-Y0)/1.9);look(L_((-.62,-1.42,1.02),(-.50,-1.30,.98),q),L_((-.315,-.10,.70),(-.33,-.10,.69),q),46,f=1.26-.10*q,fs=2.6)
    elif s==1:window();look(L_((.34,-.74,1.42),(-.10,-.80,1.18),e),L_((.03,0,1.27),(-.01,0,1.06),e),46,f=.70,fs=2.6)
    elif s==2:table();look(OB+L_((.05,-.50,.54),(.03,-.40,.46),e),OB+L_((-.01,.0,.06),(-.015,-.01,.08),e),44,fs=5)
    elif s==3:table(1);look(OB+V((1,0,0))+L_((-.10,-.34,.27),(.11,-.36,.34),e),OB+V((1,0,0))+L_((-.03,-.045,.01),(.108,-.080,.0),e),44,fs=4.5)
    elif s==4:
        a=t<Y24;window(h1=1,fl=0 if a else 1,st=0 if a else 1,flash=fw(9.40)+fw(Y24+.08),fc='#ffb8e0' if a else '#ffb0c8');q=(t-(9.30 if a else Y24))/(1.30 if a else 2.0);look(L_((-.20,-2.98,1.22),(-.19,-2.84,1.21),q),V((-.165,0,.97)),56,fs=2.4);HAT.rotation_euler=(.10,.22+.05*math.sin(t*9)*math.exp(-3*(t-9.30 if a else t-Y24)),0)
    elif s==5:
        window(h1=1,fl=1,st=1,shut=1,flash=fw(12.75)+fw(13.7),fc='#ffc890' if t<13 else '#ffd8b0');SH.rotation_euler=(0,.10*math.cos(r*4.4)*math.exp(-r*.9),0);look(L_((-.02,-1.98,1.42),(-.02,-1.80,1.42),e),V((-.04,-.56,1.37)),48,f=L_((1.42,0,0),(1.24,0,0),e)[0],fs=2.2)
    elif s==6:window(h1=1,h2=1,fl=2,st=1,him=1,flash=fw(17.0),fc='#ffd0a0');k=sm(max(0,min(1,(r-1.05)/1.5)));look(L_((-.10,-2.05,1.40),(.34,-2.82,1.34),k),L_((-.03,0,1.32),(.33,0,1.27),k),50+2*k,fs=3.0)
    elif s==7:desk('gran',False);look(OB+V((2,0,0))+L_((.004,-.150,.262),(.002,-.115,.222),e),OB+V((2,0,0))+L_((0,-.004,.01),(0,-.016,.01),e),46,fs=8);PC.location=(0,0,.0055);PC.rotation_euler=(0,0,0)
    elif s==8:
        desk('chat2' if r>=2.6 else 'chat1',True);j=math.sin(t*140)*.0006*(1 if 2.6<r<2.77 else 0);PC.location=(j,0,.0055);PC.rotation_euler=(0,0,0);look(OB+V((2,0,0))+L_((-.02,-.130,.258),(-.006,-.095,.232),e),OB+V((2,0,0))+L_((0,.0,.01),(0,.002,.01),e),46,fs=8)
    elif s==9:desk('lock',True);j=math.sin(t*140)*.0013*(1 if r<.5 else 0);PC.location=(j,0,.0055);PC.rotation_euler=(0,0,.06+j*2);look(OB+V((2,0,0))+L_((-.05,-.20,.235),(-.03,-.17,.205),e),OB+V((2,0,0))+L_((0,.008,.01),(0,.014,.01),e),46,fs=6)
    elif s==10:window(day=1,dress=0,him=1,arm=0,sign=0,gone=1);GONE.rotation_euler=(-.05,.05+.09*math.cos(r*6)*math.exp(-r*1.3),0);look(L_((.20,-2.45,1.36),(.22,-2.15,1.34),e),L_((.235,0,1.20),(.225,0,1.21),e),52,fs=3)
    elif s==11 or(s==12 and False):
        room('hems',t);a=t*2.6;EL.location=(-.24+.05*math.sin(a),.10+.05*math.cos(a),.03);GR.location=(.33+.04*math.sin(a+1),-.05+.05*math.cos(a+1),0);tw=1.0*math.sin(a*1.25);regown(GH,240,60,twist=tw,flare=1.22+.18*abs(math.cos(a*1.25)),t=a);EL.rotation_euler=(0,0,.7*math.sin(a*.9));reskirt(.9*math.sin(a*1.25+1),1.05+.2*abs(math.sin(a)))
        for i,q in enumerate(SE):q.location=(-.07+.14*i,-.30+.05*math.sin(a+i*pi),.02*max(0,math.sin(a+i*pi))-.03);q.rotation_euler=(0,0,(-.18+.36*i))
        for i,q in enumerate(SGR):q.location=(-.075+.15*i,-.265+.045*math.sin(a+i*pi+.6),.025*max(0,math.sin(a+i*pi+.6)));q.rotation_euler=(0,0,.16-.32*i)
        look(OC+L_((.02,-2.0,.36),(.05,-1.75,.32),e),OC+V((.06,0,.27)),38,fs=4)
    elif s==12:room('wall',t);look(OC+L_((-.04,-2.15,1.28),(.04,-2.35,1.30),e),OC+V((0,1.5,1.30)),40,fs=6)
    elif s==13:window(h2=1,fl=1,st=1,him=1,arm=0,sign=0,tom=1,her=1,dress=0,flash=.5*fw(30.4),fc='#c0a0ff');HAT.hide_render=True;TOM.rotation_euler=(-.05,-.03+.05*math.cos(r*4)*math.exp(-r*.8),0);k=sm(r/3.4);look(L_((.42,-2.35,1.40),(.60,-1.98,1.34),k),L_((.42,0,1.22),(.605,0,1.24),k),52,fs=2.6)
    else:
        room('morning',0);EL.location=(-.115,-.02,0);EL.rotation_euler=(0,0,0);GR.location=(.135,.0,0)
        for i,q in enumerate(SE):q.location=(-.055+.112*i,.03-.02*i,0);q.rotation_euler=(0,0,-.08+.30*i)
        for i,q in enumerate(SGR):q.location=(-.062+.118*i,.03,0);q.rotation_euler=(0,0,.12-.22*i)
        NT2.scale=(1.35,1.35,1.35);NT2.location=(.01,.27,0);NT2.rotation_euler=(-.16,0,.03);k=sm(r/3.2);look(OC+L_((.05,-1.10,.67),(.02,-1.28,.77),k),OC+L_((.01,.05,.02),(.01,-.07,-.06),k),44,fs=5)
    return s
def fast(t):return 27.20<=t<30.20 or 21.05<=t<21.6 or 23.6<=t<23.85 or 24.5<=t<25.1 or 15.4<=t<17.1 or 12.6<=t<13.7
if __name__=='__main__' and len(sys.argv)>1:
    if sys.argv[1]=='test':
        import time;sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(720*sc),int(1280*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);import time;T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,6);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
