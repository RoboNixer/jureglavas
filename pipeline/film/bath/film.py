exec(open('set7.py').read());exec(open('set7b.py').read());SETS=dict(A=CA,B=CB,C=CC);exec(open('tail.py').read())
FPS=24;END=38.5
# 0 hook | 1 duck, slipper | 2 cat? | 3 fireworks: sinks | 4 it gets dark | 5 last year, on the lead | 6 no dog | 7 the collar | 8 bench | 9 wet paws to the bath | 10 chat | 11 ping | 12 golden walk | 13 midnight over the park | 14 in the bath together + logo
CUT=[0,2.80,5.62,8.30,10.85,13.45,16.25,18.15,19.75,22.45,24.35,27.35,28.50,30.15,31.75]
O=V((40,0,0));bg.inputs[1].default_value=.3;HD=(.17,-1.30,.93)
CP=empty('cp',(0,-.112,-.012),DGB.col)
def collar():bpy.context.view_layer.update();return CP.matrix_world.translation-O
def bang(t,ts):   # [(t0,u,v,c,size)] -> window bursts
    return [(u,v,c,t-t0,z) for t0,u,v,c,z in ts if 0<=t-t0<1.5]
PK,GD,BL_,GN,WHT='#ff4fa0','#ffb52e','#4fc3ff','#86ff6a','#ffe2a0'
W1=[(-.35,.30,.34,PK,1.0),(.45,.72,.50,GD,.85),(1.35,.45,.24,BL_,1.0),(2.2,.25,.55,GD,.8),(2.9,.66,.30,PK,1.0),(3.7,.35,.45,GN,.8),(4.6,.6,.35,GD,1.0),(5.3,.3,.3,BL_,.9),(6.2,.65,.45,PK,.7),(7.1,.35,.35,GD,.7),(9.30,.48,.36,PK,1.7),(9.52,.25,.55,WHT,1.2),(9.85,.75,.30,GD,1.5),(10.35,.4,.3,BL_,1.4)]
def bath(t,b,good=False,wet=False,k=1.0,amb=1.0):
    use('A');world('#5a6a8a',.25);tree(CUR,good);tree(ME,good);tree(WPR,wet);tree(DGW.root,wet);tree(DGA.root,not wet);tree(BLH,not good);window(b,k,amb);FY.location=(0,-.20,-.62) if good else (0,0,0);tree(DGW.hat,False)
def walk(u):use('B');park(u);dl.energy=0;tree(BN,False);tree(DGB.hat,False)
def path(gone):
    tree(DGB.root,not gone);tree(DGB.hat,False);tree(GRP,gone);tree(GRD,not gone);tree(CLR,gone)
def pov(dz=0,dx=0,ty=0):look(O+V((.02+dx,-1.52+dz,1.36)),O+V((.04+dx,.6,.90+ty)),25,f=1.9,fs=4)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u);br=.008*math.sin(t*4.2)
    if s==0:
        bath(t,bang(t,W1));j=max([0]+[math.exp(-(t-q[0])*5) for q in W1 if t>=q[0]]);DGA.root.location=(0,-.30,.265)
        DGA.pose(turn=.22*math.sin(t*1.5+.5),nod=-.05,tilt=.05*math.sin(t*1.1),ear=.35*j,breath=br,wag=.1);look((.03,-1.98+.17*e,1.52-.03*e),(0,.1,.865),39,fs=3)
    elif s==1:
        bath(t,bang(t,W1));j=max([0]+[math.exp(-(t-q[0])*5) for q in W1 if t>=q[0]]);DGA.pose(turn=-.35-.2*sm(r/1.2),ear=.3*j,breath=br);k=sm((r-1.25)/1.0)
        a,b=V((.50,-1.32,.95)),V((-.42,-1.34,.97));p,q=V((.225,-.62,.725)),V((-.240,-.64,.725));look(a.lerp(b,k),p.lerp(q,k),52,fs=2.2)
    elif s==2:
        bath(t,bang(t,W1));T=[(0,.0),(.10,.30),(.80,-.32),(1.45,.55),(2.3,.10)];v=T[0][1]
        for (a,x),(b,y) in zip(T,T[1:]):v=y if r>=b else x+(y-x)*sm(1-(b-r)/.28) if r>=a else v
        fl=max(math.exp(-(r-q)*7)*math.sin((r-q)*26) if r>q else 0 for q in(.35,1.05,1.75));DGA.pose(turn=v,tilt=-.25*v,flick=.35*fl,breath=br);look((.0,-1.24+.05*e,1.17),(0,-.12,.815),40,fs=2.8)
    elif s==3:
        bath(t,bang(t,W1));k=sm((r-1.05)/.55);k2=k-.0;tr=.012*math.sin(t*75)*k*max(0,1-(r-1.6)/1.2);DGA.pose(turn=.10*(1-k)+tr,nod=.12*k,ear=.9*math.exp(-abs(r-1.05)*6)*(r>1.0)-.25*k,sink=.3*k,breath=br);DGA.root.location=(0,-.30,.265-.31*k);look((.0,-1.55+.05*e,.93),(0,-.02,.85),42,fs=2.8)
    elif s==4:
        walk(.55+1.45*sm(r/1.7));path(False);tree(DGB.root,False);LEAD.hide_render=HND.hide_render=True;tree(CLP,False);fire({4:t-12.60});look(O+V((-.35+.10*u,-1.4+.15*e,1.35)),O+V((.15,3.2,1.75)),27,fs=5)
        LB.data.energy*=1 if r>1.15 and not 1.22<r<1.30 else .02;B_(LGB,'Emission Strength').default_value=8 if r>1.15 and not 1.22<r<1.30 else .3
    elif s in(5,6,7,12):
        LEAD.hide_render=HND.hide_render=False;tree(CLP,True)
        if s==5:
            walk(2);path(False);dl.energy=DE;fire({0:t-15.52});b=t-15.62
            if b>0:q=min(1,b/.20);DGB.root.location=(.05+1.35*q**1.5,.35+1.7*q,.02+.16*math.sin(pi*min(1,q*1.4)));DGB.root.rotation_euler=(0,0,-.75*sm(q*2.5));tree(DGB.root,q<1);tree(DGB.hat,False)
            else:DGB.root.location=(.05,.35,.02);DGB.root.rotation_euler=(0,0,0)
            DGB.pose(turn=.30*math.sin(t*1.7) if b<-.7 else -.15*sm((b+.7)/.3),nod=.18*sm((t-14.85)/.25),ear=.15+.8*sm((t-14.85)/.15)*(b<0)+.9*(b>0),wag=.55*math.sin(t*13)*(1-sm((t-14.8)/.2)),tuck=sm((t-14.9)/.3),breath=br)
            if b<=.10:p=collar();lead(p,HD,.10-.07*max(0,min(1,b/.1)))
            else:k=min(1,(b-.10)/.32);lead(collar_end(k),HD,.05+.28*k)
            pov(.06*e,.010*math.sin(t*2)+(.02*math.sin(t*50)*math.exp(-b*9) if b>0 else 0),.05*sm((t-14.85)/.4))
            if b>.10:tree(CLR,True);tree(DGB.root,False);k=min(1,(b-.10)/.32);CLR.location=V((.08,.12+.9*0,CZ+.30*(1-k*k)));CLR.rotation_euler=(1.2*(1-k),.6*(1-k),0)
            else:CLR.rotation_euler=(0,0,0)
        elif s==6:
            walk(2);path(True);CLR.location=(.08,.12,CZ);CLR.rotation_euler=(0,0,0);fire({0:t-15.52,1:t-16.55});lead((.10,.02,CZ+.018),HD,.33);pov(.10+.10*u,0,-.40-.10*e)
        elif s==7:
            walk(2);path(True);CLR.location=(.08,.12,CZ);fire({5:t-18.55});lead((.10,.02,CZ+.018),HD,.33);look(O+V((.13,-.46+.05*e,.36-.03*e)),O+V((.09,.10,.045)),44,fs=2.2)
        else:
            walk(.0);path(False);fire({});DGB.root.location=(.05,.35,.02);DGB.root.rotation_euler=(0,0,0);DGB.pose(turn=.35*math.sin(t*2.1),tilt=.10*math.sin(t*2.1),ear=.15,wag=.6*math.sin(t*15),breath=br);lead(collar(),HD,.10);pov(.05*e,.008*math.sin(t*2))
    elif s==8:
        walk(2);path(True);tree(BN,True);fire({});on=t>=21.28;j=.0010*math.sin(t*140)*(on and t<21.7);P2.location=(j,.17,.474);SC2['ben'].hide_render=not on;look((46.015+.01*u,.905+.04*e,.79-.04*e),(46.0,1.172,.487),44,fs=5);BLt.data.energy=14
    elif s==9:
        bath(t,bang(t,[(22.5,.4,.4,BL_,.8),(23.5,.6,.35,GD,.7)]),wet=True);k=sm((r-.15)/1.25);DGW.root.location=(0,-.30,.265);DGW.pose(turn=-.25+.55*sm((r-1.1)/.4),nod=.05,tilt=.08*math.sin(t*3),breath=br);look(V((.18,-2.75,.40)).lerp(V((.05,-1.75,1.36)),k),V((.10,-1.7,.05)).lerp(V((0,.0,.80)),k),36,fs=3.2)
    elif s==10:use('C');world('#cfd8ee',.35);on=t>=25.75;show(SC3,'chat2' if on else 'chat1');j=.0006*math.sin(t*140)*(on and t<25.95);P3.location=(j,0,.002);P3.rotation_euler=(0,0,0);look((60.004,-.075+.01*e,.262-.012*e),(60.0,.004,0),46,fs=8)
    elif s==11:use('C');world('#cfd8ee',.35);show(SC3,'lock');j=.0013*math.sin(t*140)*(r<.5);P3.location=(j,0,.002);P3.rotation_euler=(0,0,.05+j*2);look((59.985,-.10+.012*u,.235-.01*u),(60.0,.012,0),46,fs=6)
    elif s==13:
        walk(2);path(False);tree(DGB.root,False);LEAD.hide_render=HND.hide_render=True;tree(CLP,False);fire({0:t-29.95,1:t-30.35,2:t-30.62,3:t-30.95,5:t-31.15,4:t-31.35});look(O+V((0,-1.2-.2*u,1.45)),O+V((.1,8,4.0+.2*e)),30,fs=6)
    else:
        G=[(31.9+.62*i,(.3,.7,.5,.25,.65)[i%5],(.4,.3,.5,.35,.45)[i%5],(PK,GD,BL_,GN)[i%4],.9) for i in range(12)];bath(t,bang(t,G),good=True,k=.30);cg=sum(max(0,1-(t-q[0])/1.2) for q in G if 0<=t-q[0]<1.2);cue_=B_(cum,'Emission Strength');cue_.default_value=.05+.09*cg
        tree(DGA.tail,False);DGA.root.location=(0,.07,.275);ln_=sm((r-1.7)/.7);DGA.root.rotation_euler=(-.05*ln_,.0,0);DGA.pose(turn=.20*math.sin(t*1.3)*(1-ln_)+.12*ln_,tilt=.02-.24*ln_,nod=-.06*ln_,ear=.0,breath=br*1.2,wag=.4*math.sin(t*9)*(r>2.4))
        for q in ME.children:
            if q.name.startswith('ft'):k=1 if q.location.x>0 else -1;q.rotation_euler=(-.10,k*.22+(.10*math.sin(t*5.0)*(1 if k>0 else .5)*(r>.5)),0)
        look((.02,-.78-.04*e,.985+.02*e),(0,.42,.745),28,f=.84,fs=4)
    return s
DE=65
CZ=h_s(.08,.12,True)+.004
def collar_end(k):return V((.10,.35-.33*k,.42*(1-k*k)+CZ+.018))
def fast(t):return .0<=t<.0 or 4.0<t<5.1 or 9.25<t<10.1 or 15.5<=t<16.25 or 21.25<t<21.7 or 22.6<t<23.95 or 25.7<t<26.0 or 27.35<=t<27.9 or 30.15<=t<31.75
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        k=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(720*k),int(1280*k),6);print(q,round(time.time()-T,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(END*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,648,1152,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
