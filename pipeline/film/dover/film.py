exec(open('set8.py').read())
FPS=24;END=37.9
#   0 seaside -> garage | 1 map | 2 laundry | 3 night | 4 postcards | 5 two chairs | 6 chat | 7 my ping | 8 Dad's ping | 9 laundry goes | 10 map to Paris | 11 Paris | 12 Rome + logo
CUT=[0,4.80,6.42,9.30,11.50,14.50,19.10,23.90,24.70,25.36,26.56,28.02,30.60]
def L_(a,b,u):return V(a).lerp(V(b),u)
OB,OC=V((20,0,0)),V((40,0,0));T_=tree
def garage(k,mode='day'):
    use('A')
    for q,o in SHT.items():o.hide_render=q!=k
    T_(DV,k=='dover');T_(PR,k=='paris');T_(RM,k=='rome');T_(BKM[0],k!='dover');T_(BKD[0],k!='rome');T_(BKM[0],k=='paris');T_(BE,k=='paris');T_(CR_,k=='dover');T_(LD,True)
    if k!='rome':[setattr(q,'hide_render',i!=2) for i,q in BKD[2].items()]
    if k=='paris':[setattr(q,'hide_render',i!=2) for i,q in BKM[2].items()]
    d=mode=='day';AK.data.energy=dict(day=62,eve=34,dusk=40)[mode];AF.data.energy=dict(day=60,eve=16,dusk=26)[mode];AT.data.energy=dict(day=34,eve=0,dusk=0)[mode];AP.data.energy=0 if mode!='dusk' else 7;AR.data.energy=0 if d else 9 if mode=='eve' else 26
    AK.data.color=lin('#fff1dc' if d else '#ffd2a0' if mode=='eve' else '#ffe6d0')[:3];AF.data.color=lin('#e8f0ff' if d else '#8a9cff')[:3];B_(MC['tube'],'Emission Strength').default_value=5 if d else .05
    world('#dfe6f0' if d else '#3a3f78',.34 if d else .34)
    T_(FLR,k=='dover')
    if k=='dover':BKD[0].location=(.52,-2.0,0)
    else:BKD[0].location=(.45,-1.75,0);BKM[0].location=(-.39,-1.85,0)
def bed(mode,n=12,km=0):
    use('B');d=mode!='night'
    for i,o in enumerate(GAR):o.hide_render=i>=n and i not in()
    [setattr(q,'hide_render',i!=km) for i,q in RB[2].items()];T_(BED,mode=='night');T_(LEG,False)
    SUN.data.energy=dict(day=5.5,eve=1.6,night=2.4)[mode];SUN.data.color=lin(dict(day='#ffe6bd',eve='#ff9a4a',night='#7f9cff')[mode])[:3];BA.data.energy=dict(day=30,eve=26,night=4.5)[mode];BA.data.color=lin('#fff0d6' if d else '#6f86ff')[:3];BB.data.energy=dict(day=14,eve=10,night=4.0)[mode];BC.data.energy=0 if d else .5;world('#fff2dc' if d else '#33408a',.38 if d else .16)
def close(x,e=1,c='#fff0d8',w=('#fff2dc',.26)):
    use('C');CK_.location.x=40+x-.3;CF_.location.x=40+x+.45;CK_.data.energy=2.8*e;CK_.data.color=lin(c)[:3];CF_.data.energy=1.8*e;world(*w)
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        garage('dover')
        if t<2.5:T_(BKD[0],False);T_(CR_,False);T_(FLR,False)
        k=sm((t-2.55)/1.15);a=L_((-.33,-2.92,1.10),(-.31,-2.76,1.08),min(1,t/2.6));q=max(0,t-3.7)
        look(a.lerp(V((-.02,-5.30,1.42)),k)+V((0,-.10*q,0)),L_((-.33,0,1.16),(-.02,0,1.16),k),50-15*k,f=2.7+2.3*k,fs=4)
        HT.rotation_euler=(1.15+.02*math.sin(t*2),.04*math.sin(t*1.7),.25)
    elif s==1:bed('day');progress(SDOV,.012);look(OB+V((.06,0,0))+L_((-.13,-.66,2.00),(-.12,-.60,2.00),e),OB+V((.06,.54,0))+L_((-.13,0,1.995),(-.12,0,1.995),e),42,fs=5)
    elif s==2:bed('day');progress(SDOV,.012);k=sm((r-.9)/1.7);look(OB+L_((-.10,-2.75,1.05),(-.02,-1.55,.62),k),OB+L_((.02,.1,.86),(-.02,0,.40),k),40,fs=5)
    elif s==3:bed('night');progress(SDOV,.012);look(OB+L_((.10,-2.35,.86),(.16,-2.28,.83),e),OB+L_((.13,0,.80),(.17,0,.78),e),40,f=1.12-.0*e,fs=3.2)
    elif s==4:
        close(4)
        for i,(c_,h,a) in enumerate(CARDS):
            q=min(1,max(0,(t-(11.36,12.12,12.88)[i])/.30));z=1-(1-q)**2 if 0 else q**1.6;c_.hide_viewport=False;T_(c_,q>0);c_.location=h+V((.10*(1-q)*(-1)**i,-.10*(1-q),.34*(1-z)));c_.rotation_euler=(.9*(1-z),.5*(1-z)*(-1)**i,a+.7*(1-q)*(-1)**i)
        look(OC+V((4,0,0))+L_((.0,-.02,.73),(.0,-.012,.69),e),OC+V((4,0,0))+V((0,.040,0)),50,fs=11)
    elif s==5:garage('dover','eve');T_(BKD[0],False);T_(FLR,False);T_(CR_,False);k=sm(r/4.0);look(L_((.10,-3.05,1.16),(.38,-1.92,.92),k),L_((.12,0,.86),(.47,-.5,.735),k),44,fs=3.2)
    elif s==6:
        close(0);k='chat1' if t<22.35 else 'chat2';show(SCR,k);j=math.sin(t*140)*.0006*(1 if 22.35<t<22.5 else 0);PC.location=(j,0,.0);look(OC+L_((-.02,-.130,.258),(-.004,-.090,.232),e),OC+L_((0,.0,.004),(0,.002,.004),e),46,fs=8)
    elif s==7:close(1);j=math.sin(t*140)*.0013*(1 if r<.45 else 0);PC1.location=(j,0,0);PC1.rotation_euler=(0,0,.06+j*2);look(OC+V((1,0,0))+L_((-.045,-.17,.225),(-.03,-.155,.205),e),OC+V((1,0,0))+V((0,.008,.0)),46,fs=6)
    elif s==8:close(2);j=math.sin(t*140)*.0013*(1 if r<.45 else 0);PC2.location=(j,0,0);PC2.rotation_euler=(0,0,-.07+j*2);look(OC+V((2,0,0))+L_((.045,-.17,.235),(.03,-.155,.215),e),OC+V((2,0,0))+V((0,.008,.0)),46,fs=6)
    elif s==9:
        k=min(2,int(r/.19));km=2 if r>=.57 else k;bed('eve',(8,4,1)[k] if r<.57 else 0,km);progress(SDOV,(.03,.1,.18)[k]);RB[1](.6)
        if r>=.57:T_(LEG,True);ride(r*13.5);look(OB+L_((.06,-1.40,.36),(.0,-1.34,.38),(r-.57)/.6),OB+V((-.01,0,.335)),42,fs=4)
        else:look(OB+L_((-.02,-2.72,1.06),(.02,-2.45,1.02),e),OB+L_((.02,.1,.88),(.02,.1,.90),e),40,fs=5)
    elif s==10:
        bed('eve',0,2);q=min(1,r/1.30);v=SDOV*.55+(1-SDOV*.55)*sm(q);progress(max(SDOV,v),v,.10*math.sin(t*30)*(q<1));x,y=rp(v);look(OB+V((.06,0,0))+V((x*.85+.0,-.42,1.80+y)),OB+V((.06,.54,0))+V((x*.85,0,1.80+y+.02)),42,fs=5)
    elif s==11:
        garage('paris','dusk');n_=int(len(TB)*min(1,.62+r/1.1));[setattr(o,'hide_render',i>=n_) for i,o in enumerate(TB)];k=sm(r/1.9);look(L_((-.02,-1.55,1.62),(.02,-5.15,1.35),k),L_((.0,0,1.60),(.02,0,1.10),k),46-9*k,fs=3)
    else:
        garage('rome');z=min(1,r/2.5)*5;front(.21+.27*(int(z)+sm(z%1 if z<5 else 0))/5);k=sm(r/6);look(L_((-.10,-2.75,1.42),(.02,-2.62,1.30),k),L_((-.02,0,1.42),(.04,0,1.18),k),44,fs=3.5)
    return s
def fast(t):return 2.5<=t<3.75 or 11.5<=t<13.25 or 23.90<=t<24.4 or 24.75<=t<25.25 or 25.3<=t<27.95 or 28.0<=t<29.9 or 30.6<=t<33.15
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
