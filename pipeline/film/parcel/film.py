import warnings;warnings.filterwarnings('ignore')
exec(open(__import__('os').environ.get('SET','set.py')).read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.45;S.cycles.transparent_max_bounces=12;S.cycles.max_bounces=4
FPS=24;LEN=46.4
# 0 the parcel in its chair | 1 cap and certificate | 2 scissors | 3 notes on my door | 4 March by the fire | 5 June seaside | 6 October jumper | 7 my order | 8 February | 9 chat | 10 next door, asleep | 11 the answer | 12 ping | 13 knock | 14 from above | 15 Walter's back | 16 the hug | 17 teapot | 18 by the fire, three of us | 19 end
CUT=[0,4.42,6.30,8.00,11.28,13.15,14.98,16.85,19.60,22.15,25.42,26.22,27.35,28.50,29.40,31.95,34.00,36.40,37.85,41.50]
T_K=[22.45+.15*i for i in range(len(KT))];T_C1,T_C2=25.15,26.30;T_PING=27.72;T_N=[8.02,8.72,9.30,9.88,10.46]
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def back(u):u=min(1,max(0,u));return 1+2.2*(u-1)**3+1.2*(u-1)**2
def damp(a,k=7,w=30):return math.exp(-a*k)*math.sin(a*w) if a>=0 else 0
def off(*L):
    for q in L:fill(q,(0,0,1),(0,0,0),0,1,'#ffffff')
def handat(h,loc,rz=0,rx=0,ry=0):h.location=loc;h.rotation_euler=(rx,ry,rz)
def setB(t,e=4.2,c='#ffe3b0',az=-128,el=38,w='#dff0ff',wk=.50):
    use('B');day(e,c,(20,-.1,.8),az,el,t,1.0);world(w,wk);fill(FL,(18.9,-2.2,1.5),(20,0,.75),16,.8,'#fff2e0');fill(F2,(21.1,-1.6,1.0),(20,0,.7),7,.5,'#ffd9b8');off(F3)
def setA(t,day_=True,k=34,wk=.42,c='#dfeaff'):
    use('A');fire(t,k);world(c,wk)
    if day_:day(3.6,'#ffe6bc',(0,.3,.8),-150,36,t,1.1)
    else:day(0,'#ffffff',(0,0,0),0,40)
    fill(FL,(-1.6,-2.2,2.4),(0,0,.9),34 if day_ else 22,1.2,'#fff0dc');fill(F2,(1.6,.9,2.1),(0,1.6,1.4),12,.6,'#ffe2b0');off(F3)
def setT(t,e=4.0,c='#fff0d0',az=-125,el=42,wk=.52,w='#e6f2ff'):
    use('T');day(e,c,(60,0,.9),az,el,t,1.0);world(w,wk);fill(FL,(58.9,-1.8,1.7),(60,0,.9),13,.7,'#fff2e0');fill(F2,(61.2,-1.2,1.4),(60,0,.9),5,.5,'#ffd9b8');off(F3)
def phoneP(z,at=(0,.012),h0=.300,h1=.236,bz=0):
    PH_.location=(bz,0,0);h=h0+(h1-h0)*z;co.location=V((100+at[0],at[1],h));co.rotation_euler=(0,0,0);cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=8
def fires(emma,walt=True,box=True):
    for m_,on in((WA,walt),(EA,emma)):tree(m_.P,on)
    tree(SK,emma);tree(ST,emma);tree(PA.P,box)
def sitW(t,nod=0,yaw=0,lean=.04):
    WA.at(CX0,.06,.50,-.10,nod=nod+.02*math.sin(t*1.9),yaw=yaw,lean=lean);WA.arms(((-.30,-.02,.20),(-.37,.24,.17)),((.30,-.02,.20),(.37,.24,.17)))
CX0=-.56
def sitE(t,nod=0,yaw=0):
    ST.location=(.0,-.50,0);SK.location=(0,-.50,0);EA.at(0,-.47,.29,0,nod=nod,yaw=yaw,lean=.06);EA.arms(((-.27,.06,.16),(-.10,.27,.22+.02*math.sin(t*2))),((.27,.06,.16),(.10,.27,.22+.02*math.sin(t*2))))
def notop(on):   # things on the tea table
    for q,v in on.items():tree(q,v)
def tabl(box=True,cake=False,sci=False,pot=False,cups=False,walt=False,emma=False,hug=False,tis=False,hs=False):
    tree(PT.P,box);tree(CAKE,cake);tree(SCS,sci);tree(TPT,pot);[tree(q,cups) for q in CT2];tree(WT.P,walt);tree(ET.P,emma);tree(CARDI,hug);[tree(q,hug) for q in HG];[setattr(o,'hide_render',not tis) for o,*_ in TIS];tree(HS,hs);CLG.energy=0
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s]
    if s in(0,6,10,19):
        setB(t,*(((4.4,'#ffdca0',-128,34),)*1+((3.8,'#ffb878',-140,26),)+((4.6,'#fff0c8',-122,44),))[0 if s==0 else 1 if s==6 else 2]);tree(HB,s!=6);[tree(h,s==6) for h in(HJ1,HJ2)];tree(BS2,True)
        PB.P.rotation_euler=(0,0,0);PB.P.scale=(1,1,1)
        if s==0:
            k=sm((t-3.08)/.55);blanket(k**.8 if k<1 else 1);PB.state(0,True);a=sm((t-.15)/.55);b=sm((t-1.55)/.55);h=V((.215,-.285,.905)).lerp(V((.60,-.45,.86)),max(1-a*1.0,0)) if t<1.5 else V((.215,-.285,.905)).lerp(V((.62,-.20,.70)),b)
            h.z+=.012*math.sin(max(0,t-.7)*11)*(.7<t<1.5);handat(HB,h,-.55+.25*b,0,-.12);tree(HB,t<2.35)
            PB.P.rotation_euler=(0,.022*damp(t-3.3,4,16)+.03*sm((t-.75)/.3)*(1-sm((t-1.5)/.4)),0);z=OUTC((t-2.95)/.9);z0=sm(t/2.9);p0=L_((20.10,-1.62,1.20),(20.06,-1.50,1.16),z0);q0=L_((20.02,-.05,.800),(20.01,-.05,.805),z0);look(p0.lerp(V((20.10,-2.35,1.16)),z),q0.lerp(V((20.0,-.02,.655)),z),46,None,4.5)
            tree(BS1,True);tree(BS2,t>2.2)
        elif s==10:
            day(1.5,'#7f9cff',(20,-.1,.8),-128,40,t,1.0);world('#5a78d8',.20);fill(FL,(18.9,-2.2,1.5),(20,0,.75),3,.8,'#8fb0ff');fill(F2,(19.2,.1,1.5),(20,-.1,.8),9,.25,'#ffb060');tree(HB,False);blanket(0);PB.state(0,True);b=.5+.5*math.sin((t-25.4)*5.2);PB.P.scale=(1,1,1+.012*b);PB.P.rotation_euler=(0,.05,0);z=sm(r/.8);look(L_((20.10,-1.74,1.22),(20.08,-1.66,1.19),z),(20.02,-.05,.82),46,None,4.5)
        elif s==6:
            blanket(1);j=.33*(1-sm((t-15.20)/.62))+.012*abs(damp(t-15.82,9,24));PB.state(0,True,jz=j);o=sm((t-15.95)/.35)
            for h,q in((HJ1,1),(HJ2,-1)):handat(h,(q*(.186+.25*o),-.175-.10*o,.525+j-.02*o),q*-.85,0,0);tree(h,o<.99)
            PB.P.rotation_euler=(0,.03*math.sin((t-15.2)*22)*(15.2<t<15.82)+.03*damp(t-15.9,5,15),0);z=OUTC(r/1.8);look(L_((20.0,-2.05,1.18),(20.0,-1.80,1.10),z),L_((20,-.04,.80),(20,-.04,.79),z),46,None,4.5)
        else:
            blanket(1);PB.state(.9,True,crown=False);a=sm((t-41.9)/.5);h=V((.62,-.45,.86)).lerp(V((.215,-.285,.905)),a);h.z+=.010*math.sin(max(0,t-42.4)*11)*(42.4<t<43.3);handat(HE_,h,-.55,0,-.12);tree(HB,False)
            PB.P.rotation_euler=(0,.035*sm((t-42.4)/.3)*(1-sm((t-43.4)/.5)),0);z=sm(r/4.9);look(L_((20.05,-2.35,1.10),(20.03,-2.50,1.08),z),(20.0,-.02,.52),46,None,5)
        tree(HE_,s==19)
    elif s==1:
        setA(t,True,20);fires(False,False,False);z=sm((t-5.20)/.50);z2=OUTC(r/1.9);p=L_((.72,.36,1.66),(.0,.16,1.60),z);q=L_((.80,WY-.15,1.645),(0,WY,1.625),z);look(p+V((0,.10*z2,0)),q,50,None,5)
    elif s==2:
        setT(t);tabl(sci=True,hs=True);PT.P.location=(0,.10,TZ);PT.P.rotation_euler=(0,0,.06);PT.state(0,False);a=sm((t-6.48)/.34);b=sm((t-6.92)/.52);c_=V((.0,-.235,TZ+.005));SCS.location=c_+V((.62*b,-.06*b,0));SCS.rotation_euler=(0,0,.9-.5*b);h=c_+V((.045,-.02,.016+.10*(1-a)))+V((.50,-.22,0))*(1-a)+V((.62*b,-.06*b,0));handat(HS,h,-.55+.2*b,-pi/2,0)
        z=OUTC(r/1.7);look(L_((60.0,-1.55,1.50),(60.0,-1.42,1.43),z),L_((60,-.02,.885),(60,0,.895),z),46,None,5)
    elif s==3:
        use('C');i=sum(t>=q for q in T_N)-1;u=(t-T_N[i])/((T_N+[11.28])[i+1]-T_N[i]);day(4.4*max(.05,math.sin(pi*min(1,.18+.80*u))),'#ffe2b0',(39.34,0,1.3),-150+110*u,38,t,.75);world('#ffe9c8',.22+.34*math.sin(pi*min(1,.15+.8*u)));fill(FL,(38.8,-1.9,2.0),(39.34,0,1.25),8,.7,'#fff0dc');off(F2,F3)
        for k,e in enumerate(NT):
            a=t-T_N[k];on=a>=0;tree(e,on);e.scale=((.6+.4*back(a/.20)) if k else 1,)*3;e.rotation_euler=(0,NP[k][2]+.10*damp(a,7,20)*(k>0),0)
        D3.rotation_euler=D4.rotation_euler=(0,0,0);tree(HK,False);z=sm(r/3.2);look(L_((39.44,-1.72,1.30),(39.38,-1.52,1.29),z),(39.345,0,1.255),50,None,6)
    elif s==4:
        setA(t,False,60,.36,'#a8b8ea');fires(False);sitW(t,.0,-.55*sm((t-12.1)/.35)*(1-sm((t-12.85)/.3)));PA.P.location=(.56,.05,.83);PA.P.rotation_euler=(0,0,pi+.10);PA.state(0,False);[tree(q,True) for q in(CU1,CU2,CU3)];[tree(c_,i<2) for i,c_ in enumerate((*TC,TC3))];tree(TPA,False);z=OUTC(r/2.0);look(L_((.03,-2.62,3.02),(.0,-2.44,2.94),z),(0,.30,.86),35,None,5)
    elif s==5:
        use('D');day(5.0,'#fff2d4',(80,0,.6),-120,52,t,1,win=False);world('#cfeaff',.62);fill(FL,(78.6,-2.2,1.2),(80,0,.6),16,.8,'#fff6e6');off(F2,F3);PD.state(0,False,sea=True);a=back((t-13.55)/.4) if t>13.55 else 0;h=V((.66,-.62,.62)).lerp(V((.205,-.33,.735)),a);h.z+=.006*math.sin(t*6);handat(HD_,h,-.5,0,-.05)
        PD.P.rotation_euler=(-.42,.03*sm((t-14.0)/.3),0);FO.location=(0,.05*math.sin(t*1.4),0);z=OUTC(r/1.8);look(L_((80.05,-2.45,1.00),(80.03,-2.22,.95),z),L_((80.02,.1,.60),(80.02,.1,.61),z),44,None,5)
    elif s in(7,9,11):
        use('P');tree(P2e,False)
        if s==7:show(SCR,'o1');day(0,'#ffffff',(0,0,0),0,40);world('#4a68c8',.30);fill(FL,(100.5,.5,.8),(100,0,0),2.6,.35,'#ffb878');off(F2,F3);z=sm(r/2.7);phoneP(z,(0,.014),.350,.325)
        else:
            i=sum(t>=q for q in T_K)-1;k='c2' if t>=T_C2 else 'c1' if t>=T_C1 else 'k%d'%KT[max(0,i)];show(SCR,k);day(0,'#ffffff',(0,0,0),0,40);world('#4a68c8',.34);fill(FL,(100.5,.5,.8),(100,0,0),2.8,.35,'#ffb878');fill(F2,(99.4,-.3,.7),(100,0,0),1.2,.3,'#8fc0ff');off(F3);b=0<=t-T_C2<.12;phoneP(sm((t-22.15)/2.6),(0,.022),.300,.248,.0005*math.sin(t*130)*b)
    elif s==8:
        setT(t,0,'#ffffff',-125,42,.22,'#7f92d0');fill(FL,(58.9,-1.8,2.1),(60,0,.9),5,.9,'#8fb0ff');fill(F2,(61.3,.4,1.6),(60,.1,1.0),3.0,.5,'#9fb8ff');tabl(cake=True,walt=True);PT.P.location=(.02,.17,TZ);PT.P.rotation_euler=(0,0,.04);PT.state(0,False);CAKE.location=(.045,-.20,TZ);bl=sm((t-21.30)/.22);o=t>=21.52
        FLM.hide_render=o;CLG.energy=0 if o else 2.6*(1+.10*math.sin(t*21)+.06*math.sin(t*37));FLM.scale=(1+.08*math.sin(t*23),1,1+.12*math.sin(t*17));FLM.rotation_euler=(0,.10*math.sin(t*9)+.9*bl*.6,0)
        l=.10+.20*sm((t-20.9)/.5)-.14*sm((t-21.65)/.45);WT.at(-.20,-.80,.44,-.22,nod=-.10-.10*bl,lean=l,yaw=0);WT.arms(((-.29,.10,.22),(-.16,.36,.315)),((.29,.10,.22),(.14,.38,.315)));z=sm(r/2.5);look(L_((60.34,-2.30,1.72),(60.30,-2.14,1.66),z),L_((60.0,-.12,.96),(60.0,-.10,.95),z),44,None,4)
    elif s==12:
        use('P');tree(P2e,True);on=t>=T_PING;b=0<=t-T_PING<.38;show(SC2,'l1' if on else 'l0');P2e.location=(.0011*math.sin(t*140)*b,0,0);day(4.4,'#fff0d0',(104,.3,.15),-118,36,t,.7);world('#fff0e4',.50);fill(FL,(103.4,-1.0,.7),(104,0,.1),5,.4,'#fff2e0');off(F2,F3);z=OUTC(r/1.2);look(L_((104.0,-.50,.15),(104,-.40,.115),z),L_((104,.0,.085),(104,0,.083),z),50,None,9)
    elif s==13:
        use('C');day(4.4,'#fff0cc',(40.66,0,1.3),-122,38,t,.8);world('#ffeed4',.52);fill(FL,(40.2,-1.9,2.0),(40.66,0,1.25),9,.7,'#fff0dc');off(F2,F3);[tree(e,False) for e in NT];tree(HK,True);k=max([1-min(1,abs(t-q_)/.075) for q_ in(28.62,28.80)]);k=sm(k) if t<28.84 else 1-.0*t if t<28.86 else max(0,1-.5*sm((t-28.95)/.3));KNK.rotation_euler=(-.55*(1-k),0,0);g=V((40.66-40,0,0))+V((0,-.034+.05,1.40))+Matrix.Rotation(-.55*(1-k),3,'X')@V((.012,-.022,-.128));handat(HK,g,-.95,0,.30);D4.rotation_euler=(0,0,0);z=OUTC(r/.9);look(L_((40.42,-1.35,1.52),(40.46,-1.20,1.48),z),L_((40.68,0,1.41),(40.68,0,1.40),z),48,None,5)
    elif s==14:
        setT(t,4.0,'#fff0d0',-70,58,.50);day(3.3,'#fff0d0',(60,0,.9),-70,62,t,1.2,win=False);tabl(walt=True,emma=True);PT.P.location=(0,-.14,TZ+.145);PT.P.rotation_euler=(-pi/2,0,.05);PT.state(0,True,tag=t>=30.95);tg=sm((t-30.75)/.35);zi=sm((t-30.85)/.45)
        PT.tag.scale=(1.30*back((t-30.95)/.25) if t>30.95 else .01,)*3
        WT.at(0,.63-.05*zi,.86,pi,nod=-.16+.05*math.sin(t*3)*(t>31.3),yaw=.10*math.sin(t*2.1),lean=.12+.14*zi);w=sm((t-31.25)/.3);WT.arms(((-.30,.10,.22),V((-.20,.38,.13)).lerp(V((-.13,.30,.52)),w)),((.30,.10,.22),V((.20,.38,.13)).lerp(V((.13,.30,.52)),w)))
        ET.at(0,-.84,.86,0,nod=-.20,yaw=.08*math.sin(t*2.7+1),lean=.12);g=V((.20,.36,.12)).lerp(V((.06,.64,.26)),tg*(1-sm((t-31.35)/.35)));ET.arms(((-.30,.10,.22),(-.20,.36,.12)),((.30,.10,.22),g));z=sm(r/2.5);look((60.0,-.11+.13*zi,3.86-.16*z-.45*zi),(60.0,-.109+.13*zi,1.0),46,None,8);co.rotation_euler=(0,0,0)
    elif s==15:
        setA(t,False,30,.34,'#e4dcf4');fill(F2,(.3,.4,2.2),(.1,1.7,1.6),16,.5,'#ffe2b0');fires(False,True,False);sitW(t,-.30*sm((t-32.5)/.9),0,.06);WA.P.location.x=CX0;z=sm(r/2.1);look(L_((-.52,-1.62,1.62),(-.50,-1.45,1.60),z),L_((-.42,.6,1.40),(-.42,.6,1.40),z),46,1.75,5);tree(CAPA,True)
    elif s==16:
        setT(t,3.4,'#ffdca8',-120,40,.42);tabl(hug=True);PT.P.location=(0,0,TZ+.005);PT.P.rotation_euler=(-.05,0,0);PT.state(0,True,tag=True);PT.tag.scale=(1,1,1);CARDI.location=(0,.42,.25);CARDI.scale=(2.7,1.5,2.7);a=sm((t-34.25)/1.0);b=.004*math.sin(t*2.4)
        for h,q in zip(HG,(1,-1)):handat(h,(q*(.112+.22*(1-a)),-.170-.05*(1-a),TZ+(.235,.110)[q<0]+.03*(1-a)+b),0,0,q*(-.10,.16)[q<0]-.0)
        z=sm(r/2.4);look(L_((60.0,-1.10,1.06),(60.0,-.98,1.04),z),(60,0,TZ+.265),46,None,5)
    elif s==17:
        setT(t,4.6,'#fff0cc',-122,46,.60);tabl(pot=True,cups=True,tis=True);PT.P.location=(-.03,.24,TZ);PT.P.rotation_euler=(0,0,.10);PT.state(1,True);a=(t-36.50)/.42;a=min(1,max(0,a));p=V((-.03,.24,TZ+.16)).lerp(V((0,-.12,TZ)),sm((a-.38)/.62));p.z=TZ+.16*(1-a)+.62*4*a*(1-a)*.9;TPT.location=p;TPT.rotation_euler=(0,.25*math.sin(a*pi),.18);TPT.hide_render=False;TPT.scale=(1.25*(1+.06*damp(t-36.92,10,34)),)*2+(1.25*(1-.10*damp(t-36.92,10,34)),);TLD.location.z=.134+.02*abs(damp(t-36.92,8,22))
        for k,c_ in enumerate(CT2):b=t-(37.10+.16*k);c_.scale=(max(.01,1.15*back(b/.2)) if b>0 else .01,)*3;c_.location=((-.21,.195)[k],-.27,TZ)
        for o,vx,vy,vz,ph in TIS:b=t-36.50;o.hide_render=b<0;o.location=(-.03+vx*.55*b,.20+vy*.5*b,TZ+.35+vz*b-1.9*b*b);o.rotation_euler=(ph+5*b,ph*2+4*b,ph)
        z=OUTC(r/1.3);look(L_((60.0,-1.86,1.46),(60.0,-1.70,1.38),z),L_((60,0,.98),(60,-.03,.955),z),44,None,5)
    elif s==18:
        setA(t,False,60,.42,'#b0bcec');fires(True);u=sm((t-39.85)/.5);sitW(t,.0,-1.15*sm((t-38.15)/.3)*(1-sm((t-39.35)/.3))-1.0*u);sitE(t,0,.75*sm((t-38.45)/.3)*(1-sm((t-39.35)/.3))-.95*sm((t-40.15)/.35));PA.P.location=(.56,.05,.83);PA.P.rotation_euler=(0,.03*damp(t-40.3,3,12),pi+.10);PA.state(1,True);[tree(q,True) for q in(CU1,CU2,CU3)];[tree(c_,True) for c_ in(*TC,TC3)];tree(TPA,True)
        z=sm(r/1.9);p=L_((-.48,-2.55,1.84),(-.46,-2.42,1.78),z);q=V((-.34,.30,.92));look(p.lerp(V((.0,-3.10,2.00)),u),q.lerp(V((.02,.42,.955)),u),CAML,None,5)
    return s
CAML=40
FAST=[(0,4.42),(5.0,6.0),(6.4,7.6),(8,11.28),(11.28,13.15),(13.4,14.3),(14.98,16.85),(20.8,22.15),(27.6,28.3),(28.5,31.95),(34.2,35.4),(36.4,41.5),(41.8,42.5)]
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc)//2*2,5);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='dry':
        for i in range(int(LEN*FPS)):pose(i/FPS)
        print('DRYOK')
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',288,512,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        for i in range(int(LEN*FPS)):
            t=i/FPS
            if i%2 and not any(a<=t<b for a,b in FAST):continue
            if i%2 and 'all' not in sys.argv:continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
