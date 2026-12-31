exec(open('set16.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.70;S.cycles.transparent_max_bounces=16
FPS=24;LEN=46.5
#  numbers below = index after the first six cuts: 0 pour | 1 neck | 2a put down | 2b cupboard | 2c rubber band | 2 AVALANCHE | 3 January | 4 every Sunday | 5 her note | 6 I forget | 7 jar | 8 teapot | 9 vase | 10 goldfish bowl | 11 the fish is fine | 12 her cupboard | 13 one egg cup | 14 Memopai | 15 ping | 16 tower | 17 fridge | 18 now bring them back
CUT=[0,1.80,3.46,5.04,6.06,6.92,8.10,9.95,12.93,14.55,15.95,17.90,19.35,21.38,23.46,25.25,28.10,30.45,35.75,37.20,39.60,42.20]
T_SN,T_M1,T_M2,T_PING,T_OP=6.92,30.80,33.90,36.55,40.98
FALL=np.load('fall.npy')
def L_(a,b,u):return V(a).lerp(V(b),u)
OUTC=lambda u:1-(1-min(1,max(0,u)))**3
def boing(a,k=9,w=34):return math.exp(-a*k)*math.cos(a*w) if a>=0 else 0
def top(at,h,yaw=0,tilt=0,fs=8,o=V((0,0,0))):
    at=V(at)+o;d=V((h*math.sin(tilt)*math.sin(yaw),-h*math.sin(tilt)*math.cos(yaw),h*math.cos(tilt)));co.location=at+d;q=(-d).to_track_quat('-Z','Y') if tilt>.02 else Euler((0,0,0)).to_quaternion();co.rotation_euler=(q@Euler((0,0,yaw if tilt<=.02 else 0)).to_quaternion()).to_euler();cam.lens=50;cam.dof.focus_distance=h;cam.dof.aperture_fstop=fs
def lit(m,t,at=(0,-.05,.22),k=.60):
    if m=='dec':day(3.4,'#ffd9a8',at,232,30,t,k);fill(FL,(.6,-1.4,1.1),(0,0,.3),30,1.4,'#ffeede');fill(F2,(-.5,-.55,.42),(0,.1,.2),3.0,.3,'#ffb878');world('#c9d4ff',.50)
    if m=='jan':day(4.0,'#fff2dc',at,234,38,t,k);fill(FL,(.6,-1.4,1.1),(0,0,.3),26,1.4,'#eaf0ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#dfe8ff',.52)
    if m=='mar':day(4.0,'#fff2dc',at,234,38,t,k);fill(FL,(.6,-1.4,1.1),(0,0,.3),26,1.4,'#eaf0ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#dfe8ff',.52)
    if m=='jun':day(6.0,'#fff0c8',at,238,46,t,k);fill(FL,(.6,-1.4,1.1),(0,0,.3),22,1.4,'#eaf4ff');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#e4f0ff',.50)
    if m=='sep':day(5.0,'#ffc27a',at,226,24,t,k);fill(FL,(.6,-1.4,1.1),(0,0,.3),22,1.4,'#ffe4c8');fill(F2,(0,0,1),(0,0,0),0,1,'#ffffff');world('#ffd9b0',.46)
    if m=='nov':day(0,'#ffffff',at,236,36);fill(FL,(-.8,-1.2,1.1),(0,0,.2),28,1.0,'#a9c3f0');fill(F2,(.55,-.50,.50),(0,-.05,.1),5.0,.2,'#ffb060');world('#8fa8dc',.60)
def land(t,t0,h=.17):   # height and squash of something that is put down hard
    a=t-t0
    if a<0:return h,0
    if a<.13:return h*(1-(a/.13)**2),-.06
    b=a-.13;return abs(.010*boing(b,11,26))*(b>.02),.09*boing(b,12,36)
def soft(t,t0):z,s=land(t,t0);return z,s
def shelf_stuff(*k):   # what has collected on the worktop so far
    P_={'j':(JAR,(-.165,.13,0),.2),'t':(TPO,(.178,.13,0),.12),'w':(VAS,(.150,.16,0),0)}
    for q in k:e,p,r=P_[q];put_(e,p,r)
def put_(e,p,rz=0,sq=0):
    b_=1.25 if e is TPO else 1;e.location=p;e.rotation_euler=(0,0,rz);e.scale=(b_*(1+sq*.5),b_*(1+sq*.5),b_*(1-sq))
def note_at(n,p,rz=0,lean=-.16):e=NTE[n];e.location=p;e.rotation_euler=(lean,0,rz)
def jt(n):   # the first n tubs of the pile on show, None = hide
    for i,T_ in enumerate(JT):
        on=i in n;T_.o.hide_render=not on
        if T_.lab:T_.lab.hide_render=not on
def mouth(t,wob=.004):return V((.012+wob*math.sin(t*2.1),-.160,.175+wob*math.sin(t*1.7)))
def bottle(t,lv):
    ti=2.52+.03*math.sin(t*2.3);pour(t,mouth(t),ti,lv)
    d=V((-math.sin(ti),0,math.cos(ti)));b=BOT.location;TAG.location=b+d*.262+V((.0,-.032,.0))
    p0=b+d*.272+V((0,-.022,.004));sw=.10*math.sin(t*2.4);TGQ.rotation_euler=(0,sw,0);TGQ.location=(0,0,-.128);a=TAG.location;setpts(TGS,[p0,p0+V((0,-.004,-.012)),a+V((.0,-.002,-.030)),a+V((-.03*sw,-.004,-.044))])
    g=b+d*.085+V((0,.012,.052));glove(g,(0,0,0));return b,d
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[LEN])[s+1]-CUT[s];u=r/d;e=sm(u);s={0:0,1:1,2:'put',3:'cup',4:'band'}.get(s,s-3)
    SLIP.hide_render=s not in('cup','band')
    if s in('put','cup','band') or s<=10:
        use('A');jt([]);doors(0);band(False);tubs_off();FLYB.hide_render=True
    if s in(0,1):
        lv=.22+.70*t/5.04;BOT.scale=(1,1,1);BWL.location=(-.012,-.150,0);only('BOT','TAG','BWL','GMT');tree(STP,False);b,dd=bottle(t,lv);lit('dec',t);tree(TAG,True);tree(GMT,True)
        GMT.scale=(1.35,)*3;GMT.location=b+dd*.045+V((0.0,-.032,.006));MA_.rotation_euler=(.25,-2.15,0)
        if s==0:look(L_((.04,-1.12,.40),(.040,-1.19,.40),e),L_((.050,-.12,.200),(.050,-.12,.206),e),50,fs=9)
        else:look(L_((.02,-.74,.29),(.015,-.66,.275),e),L_((.036,-.15,.140),(.036,-.15,.142),e),50,fs=9)
    elif s=='put':   # she can see it now: a hot-water bottle, stood next to the full bowl
        only('BOT','TAG','BWL');lit('dec',t);soup(1.0,t,pour=0);STR.hide_render=True;[setattr(o,'hide_render',True) for o in DRP];a=t-CUT[2];z=.10*(1-min(1,a/.12)**2) if a<.12 else .008*abs(boing(a-.12,9,24));sq=.05*boing(a-.12,9,30) if a>.12 else -.03
        BWL.location=(-.095,-.185,0);BOT.location=(.062,-.115,z);BOT.rotation_euler=(0,.05*boing(a-.12,5,14)*(a>.12),0);BOT.scale=(1+sq,1+sq,1-sq);sw=.55*boing(a-.10,2.6,9)*(a>.1);p0=V((.062,-.134,.272+z));TAG.location=(.070,-.158,.216+z);TGQ.location=(0,0,-.098);TGQ.rotation_euler=(-.03,sw,0);a_=TAG.location;setpts(TGS,[p0,p0+V((.004,-.004,-.012)),a_+V((0,-.002,.006)),a_+V((0,-.004,-.012))])
        look(L_((.05,-1.08,.30),(.025,-.99,.28),e),L_((.012,-.12,.150),(.012,-.12,.150),e),50,fs=9)
    elif s in('cup','band'):
        only();lit('dec',t,(0,-.05,.65),.7);tubs_home();q=max(0,(t-5.10)/1.8);push=.045+.12*sm(q)+.014*math.sin(t*44)*sm((t-5.9)/.6)+.05*boing(t-5.45,7,30)*(t>5.45)+.05*boing(t-6.35,7,30)*(t>6.35);push=max(.02,push);doors(push);band(True,push);SLIP.location.y=-.060-.25*(push-.045)
        if s=='cup':look(L_((.05,-1.46,.60),(.02,-1.30,.61),e),L_((0,0,.60),(0,0,.62),e),50,fs=10)
        else:k_=.0016*math.sin(t*70)*u;look(L_((.10,-.62,.60),(.05,-.47,.58),e)+V((k_,0,k_)),L_((.0,-.09,.585),(.0,-.09,.565),e),50,fs=7)
    elif s==2:
        only();lit('dec',t,(0,-.05,.65),.7);a=t-T_SN
        if 1:
            op=1.86*OUTC(a/.17)+.10*boing(a-.17,7,24)*(a>.17);doors(op);band(False);f=a*24;f0=min(63,int(f));f1=min(64,f0+1);w=min(1,f-f0)
            for i in range(NT+9):
                o=TA[i].o if i<NT else LIDS[i-NT]
                if i<NT and i not in _L:o.hide_render=True;continue
                p=FALL[f0,i]*(1-w)+FALL[f1,i]*w if np.dot(FALL[f0,i,3:],FALL[f1,i,3:])>0 else FALL[f1,i];o.rotation_mode='QUATERNION';o.location=p[:3];o.rotation_quaternion=Quaternion(p[3:]).normalized();o.hide_render=False
            c_=t-7.60   # the last one waits, looks over the edge, and then goes too
            if c_>0:o=TA[LAST].o;x,y,z=FALL[64,LAST,:3];q=OUTC(c_/.16);g=max(0,c_-.17);o.location=(x,y-(y+.075)*q-.5*g,z-4.9*g*g);o.rotation_mode='XYZ';o.rotation_euler=(.35*sm((c_-.05)/.14)+7*g,0,0)
            FLYB.hide_render=a>.5;FLYB.location=(.05+a*.6,-.40-a*1.4,.56+a*1.2-4.9*a*a);FLYB.rotation_euler=(a*9,a*7,0)
            sh=.012*math.exp(-a*3)*math.sin(a*70);look(V((0,-1.42,.62)).lerp(V((0,-1.70,.50)),OUTC(a/.6))+V((sh,0,sh*.7)),V((0,0,.60)).lerp(V((0,0,.44)),OUTC(a/.6))+V((sh*.6,0,0)),50,fs=11)
    elif s in(3,4,5):
        lit('jan',t);T_LAND=8.14
        cam_=(L_((.10,-1.06,.36),(.05,-1.20,.40),sm((t-8.1)/4.8)),L_((.0,-.08,.12),(.0,-.02,.205),sm((t-8.1)/4.8)))
        SEQ=[(8.14,(0,-.10,0),0),(10.10,(-.150,-.02,0),.10),(10.62,(.150,-.01,0),-.08),(11.02,(-.148,-.02,1),-.04),(11.40,(.012,-.095,1),.10),(11.78,(.150,-.01,1),.06),(12.14,(.008,-.10,2),-.08),(12.46,(-.02,.10,0),0)]
        if s==5:
            only('n_jan3' if t>=14.0 else 'n_jan2' if t>=13.62 else 'n_jan');n='n_jan3' if t>=14.0 else 'n_jan2' if t>=13.62 else 'n_jan';kk=(14.0 if t>=14.0 else 13.62 if t>=13.62 else 12.93)
        else:only('n_jan');n='n_jan'
        ok=[i for i,(t0,p,rz) in enumerate(SEQ) if t>=t0];jt(ok);HB={}
        for i,(t0,p,rz) in enumerate(SEQ):
            z0=0
            for j in range(i):
                if abs(SEQ[j][1][0]-p[0])<.03 and abs(SEQ[j][1][1]-p[1])<.03 and SEQ[j][1][2]<p[2]:z0+=JT[j].h
            if i in ok:z,sq=land(t,t0);o=JT[i].o;o.location=(p[0],p[1],z0+z);o.rotation_euler=(0,0,rz);o.scale=(1+sq*.5,1+sq*.5,1-sq)
        a_=t-(12.93 if n=='n_jan' and s==5 else 8.62 if n=='n_jan' else kk);hop=.02*boing(a_,9,26) if a_>0 else 0
        note_at(n,(.0,-.215,0),-.04,-.20)
        if s==3:note_at(n,(.0,-.10,JT[0].h+.16*(1-OUTC((t-8.55)/.20))),-.04,-.10)
        tree(NTE[n],t>=8.55 and s!=4);NTE[n].scale=(1,1,1)
        if s==5:k_=1+.10*boing(t-kk,10,30);NTE[n].scale=(k_,k_,k_);look(L_((.05,-.80,.20),(.03,-.74,.19),e),(.0,-.20,.072),50,fs=8)
        elif s==3:look(L_((.09,-.98,.32),(.06,-.92,.29),e),L_((0,-.10,.112),(0,-.10,.108),e),50,fs=9)
        else:look(L_((.10,-1.14,.42),(.04,-1.26,.44),e),L_((0,-.06,.125),(0,-.02,.155),e),50,fs=9)
    elif s==6:
        only();lit('jan',t,(0,-.05,.65),.7);tubs_home();a=1.75*(1-sm((r-.38)/.34))+.10*abs(boing(r-.72,8,30))*(r>.72);hold=.10*sm((r-.78)/.15)*(r<1.0);a=a+hold if r<1.0 else max(.055,.10*(1-OUTC((r-1.0)/.06)))+.02*boing(r-1.06,9,40)*(r>1.06);doors(a);band(r>=1.0,a);look(L_((.04,-1.46,.60),(.0,-1.34,.61),e),L_((0,0,.60),(0,0,.585),e),50,fs=10)
    elif s in(7,8,9,10):
        nm=('BWL',)
        E_={7:JAR,8:TPO,9:VAS,10:GBW}[s];K_={7:('JAR',),8:('TPO','JAR'),9:('VAS','JAR','TPO'),10:('GBW','JAR','VAS','n_fish')}[s];only(*K_);shelf_stuff(*{7:'',8:'j',9:'jt',10:'jw'}[s]);lit({7:'mar',8:'jun',9:'sep',10:'nov'}[s],t)
        b=.045+.010*max(0,boing(r-.13,8,30))*(r>.13);tubs_home();doors(b);band(True,b)
        z,sq=land(t,CUT[s+3]+.02);put_(E_,(0,-.11,z),{7:.0,8:-.25,9:.1,10:0}[s],sq);H_=.0
        if s==8:TLID.location.z=.012*abs(math.sin(t*15))*sm((r-.35)/.2)
        if s!=8:TLID.location.z=0
        if s==10:kk=OUTC((r-1.05)/.22);note_at('n_fish',(.056,-.235,.14*(1-kk)),.0,-.20);tree(NTE['n_fish'],r>=1.05);NTE['n_fish'].scale=(.86,)*3
        h_={7:.100,8:.115,9:.180,10:.098}[s];dz_={7:.74,8:.88,9:1.16,10:.92}[s];look(L_((.14,-dz_-.10,.30),(.02,-dz_-.04,.28),e),L_((0,-.06,h_+.035),(0,-.06,h_+.025),e),50,fs=8)
    elif s==11:
        use('C');day(3.6,'#fff0d2',OC+V((0,0,.4)),240,52,t,1.0);fill(FL,OC+V((.9,-.6,1.9)),OC,26,1.6,'#e8f2ff');fill(F2,(0,0,1),OC,0,1,'#ffffff');world('#dfeaff',.55);wv.inputs['W'].default_value=t*.55
        a=-2.5+2.1*r+.12*math.sin(r*3);p=se_(a+.0,.27,.130,2.2);p2=se_(a+.03,.27,.130,2.2);FSH.location=(p[0],p[1]-.06,.425);an=math.atan2(p2[1]-p[1],p2[0]-p[0]);FSH.rotation_euler=(0,.18*math.sin(r*9),an-pi/2+.20*math.sin(r*13));TAIL.rotation_euler=(0,0,.65*math.sin(r*13-1.2));DUCK.location=(-.07+.02*math.sin(r*1.4),.43+.015*math.sin(r*1.9),.425+.004*math.sin(r*5));DUCK.rotation_euler=(.03*math.sin(r*4),.04*math.sin(r*3.3),2.5+.25*r);z=OUTC(r/1.8);top(L_((0,-.06,.4),(0,.0,.4),z),1.62+.62*z,0,0,16,OC)
    elif s in(12,13):
        use('B');sh=.5;day(5.0,'#ffcf96',OB+V((0,.1,.25)),247,27,t*.6,.62);fill(FL,OB+V((.5,-1.3,.9)),OB+V((0,.1,.2)),9,1.2,'#cfe0f2');fill(F2,(0,0,1),OB,0,1,'#ffffff');world('#c4d2ea',.42)
        k=sm((r-.10)/1.15) if s==12 else 1;GDR.rotation_euler=(0,0,-1.95*k)
        if s==12:look(OB+L_((.06,-1.50,.44),(.02,-1.30,.42),e),OB+L_((.0,.05,.33),(.0,.08,.31),e),50,fs=9)
        else:look(OB+L_((.045,-.62,.175),(.055,-.44,.125),sm(r/2.4)),OB+L_((.035,.09,.060),(.058,.07,.018),sm(r/2.4)),50,fs=6)
    elif s in(14,15):
        use('D');PH.rotation_euler=(0,0,0)
        if s==14:
            day(0,'#ffffff',(0,0,0),0,45);fill(FL,OD+V((-.45,.35,.75)),OD,9,.35,'#ffc88e');fill(F2,OD+V((.6,-.6,.7)),OD,3.5,.5,'#a9b8ff');world('#8c97d8',.60);show(SC,'c2' if t>=T_M2 else 'c1' if t>=T_M1 else 'c0');q=OUTC((t-T_M2)/.3);PH.location.x=math.sin(t*130)*.0005*(0<=t-T_M2<.14);top(L_((0,.018,0),(0,.004,0),q),.268-.014*sm(r/4.5),0,.05,9,OD)
        else:
            bz_=0<=t-T_PING<.42;day(4.4,'#ffedc8',OD,232,48,t,.55);fill(FL,OD+V((-.4,.3,.8)),OD,8,.6,'#e8efff');fill(F2,(0,0,1),OD,0,1,'#ffffff');world('#dfe8ff',.50);show(SC,'r1' if t>=T_PING else 'r0');PH.location.x=math.sin(t*140)*.0011*bz_;PH.rotation_euler=(0,0,math.sin(t*120)*.006*bz_)
            for j,o in enumerate(LDD):o.location.z=0
            top((0,.004,0),.290-.012*u-.018*OUTC((t-T_PING)/.2),0,.04,9,OD)
    elif s==16:
        use('E');day(3.0,'#fff0d8',OE+V((0,.2,1)),70,34,t,1,False);fill(FL,OE+V((.7,-2.6,2.2)),OE+V((0,0,1.1)),95,1.3,'#ffe2bc');fill(F2,OE+V((-1.0,-1.6,1.2)),OE+V((0,.2,1.1)),16,.6,'#fff0dc');world('#cfe2ff',.62)
        HDR.rotation_euler=(0,0,-1.95*OUTC((r+.02)/.42));w=max(0,r-.18);st_=w/.37;y=.95-.95*sm(w/1.75);amp=1-sm((w-1.45)/.35);b=abs(math.sin(st_*pi))*.030*amp
        ME.location=(.0+.018*math.sin(st_*pi)*amp,y,0)
        for i,L__ in enumerate(LEG):p=max(0,math.sin(st_*pi+i*pi))*amp;L__.location=((-1 if i==0 else 1)*.105,.20-.14*math.cos(st_*pi+i*pi)*amp*.6,.13*p)
        TW.location=(0,0,.82+b);th=.055*math.sin(st_*pi+.5)*amp+.09*boing(w-1.62,3.2,8.5)*(w>1.62);TW.rotation_euler=(0,.0,0)
        for T_ in TS:zz=T_.z;q=(zz/TWH)**1.6;T_.o.location=(T_.x+T_.j*.5+th*q*1.5+.006*math.sin(zz*31+st_*3)*amp,T_.y,zz+.010*max(0,-math.cos(st_*2*pi))*q*amp);T_.o.rotation_euler=(0,th*q*.8,T_.r+T_.j*4)
        HTE.location=(th*1.2,.235,TWH+.005+.02*max(0,boing(w-1.55,5,18))*(w>1.55));HTE.rotation_euler=(-.10,th*1.2,0)
        look(OE+L_((.10,-2.95,1.30),(.05,-2.72,1.34),e),OE+L_((0,.4,1.12),(0,0,1.23),e),44,fs=11)
    else:
        use('F');day(0,'#ffffff',(0,0,0),0,45);op=sm((t-T_OP)/.42)*1.92+.05*boing(t-T_OP-.42,6,18)*(t>T_OP+.42);j_=.02*math.sin(t*60)*(T_OP-.16<t<T_OP);FDR.rotation_euler=(0,0,-max(0,op+j_));k=sm((t-T_OP)/.25);fill(FL,OF+V((-.9,-1.6,1.5)),OF+V((0,.1,.6)),20,1.0,'#ffc48a');fill(F2,OF+V((.9,-1.2,.5)),OF+V((0,.1,.6)),7,.6,'#8fa8ff');world('#7f8fd8',.50);FLO.hide_render=FLO3.hide_render=k<=.01;FLI.energy=3.0*k;FL3.energy=1.7*k
        rk=t-(T_OP+.50)   # one tub in the middle thinks about falling out
        for T_ in FTB:x,y,z,rz=T_.p;T_.o.location=(x,y,z);T_.o.rotation_euler=(0,0,rz)
        T_=FTB[HERO];x,y,z,rz=T_.p
        if 0<rk<1.0:q=math.sin(min(1,rk/.62)*pi) if rk<.62 else -.06*math.sin((rk-.62)/.2*pi)*math.exp(-(rk-.62)*9);T_.o.location=(x,y-.085*max(0,q),z+.004*max(0,q));T_.o.rotation_euler=(.46*max(0,q),0,rz)
        n=t-42.24;ph=OUTC(n/.16) if n>0 else 0;tree(FNO,n>0);FNO.location=(0,.085-.0+.02*(1-ph),.475+.10*(1-ph));FNO.rotation_euler=(-.06,.05+.10*boing(n-.1,5,18)*(n>.1),0);FNO.scale=(1,)*3
        if s==17:look(OF+L_((.03,-2.02,.66),(.0,-1.80,.63),sm(r/2.4)),OF+L_((0,.2,.56),(0,.2,.58),sm(r/2.4)),50,fs=11)
        else:z=sm(r/1.5);look(OF+L_((.0,-1.80,.63),(.0,-1.34,.44),z)+V((0,.03*sm((r-1.2)/3),0)),OF+L_((0,.2,.58),(0,.12,.400),z),50,fs=11)
    return s
LAST=int(np.argmax([FALL[64,i,2] if i in _L else -9 for i in range(NT)]))
HERO=next((j for j,T_ in enumerate(FTB) if .60<T_.p[2]<.95 and T_.p[1]<.3 and abs(T_.p[0])<.12),0)
_z=max(T_.p[2] for T_ in FTB if abs(T_.p[0]-FTB[HERO].p[0])<.02 and T_.p[2]<FTB[HERO].p[2]+.17 and T_.p[1]<.3);LAST=int(np.argmax([FALL[64,i,2] if i in _L else -9 for i in range(NT)]))
HERO=next(j for j,T_ in enumerate(FTB) if T_.p[2]==_z and abs(T_.p[0]-FTB[HERO].p[0])<.02)
def fast(t):return t<5.04 or T_SN-.05<=t<8.10 or 5.04<=t<5.7 or 6.0<=t<6.95 or 8.10<=t<8.9 or any(q-.02<=t<q+.36 for q in(10.10,10.62,11.02,11.40,11.78,12.14,12.46,12.93,13.62,14.0,15.95,17.90,19.35,21.38,22.43)) or 14.55<=t<15.6 or 23.46<=t<25.25 or 25.3<=t<26.5 or any(c-.05<=t<c+.18 for c in(T_M1,T_M2)) or T_PING-.05<=t<37.0 or 37.2<=t<39.6 or 40.8<=t<42.9
if __name__=='__main__' and len(sys.argv)>1:
    import time
    W_,H_=720,1280
    if sys.argv[1]=='test':
        sc=float(sys.argv[3]) if len(sys.argv)>3 else 1
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",int(W_*sc)//2*2,int(H_*sc),6);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='anim':
        os.makedirs('an',exist_ok=True)
        for i in range(0,int(LEN*FPS),6):pose(i/FPS);shoot(f'an/{i:04d}.jpg',360,640,4)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0
        T9=float(os.environ.get('FROM','0'))
        for i in range(int(T9*FPS),int(LEN*FPS)):
            t=i/FPS
            if i%2 and 'all' not in sys.argv and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,W_,H_,5);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
        print('RENDERDONE',flush=True)
