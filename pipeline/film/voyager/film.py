exec(open('set7.py').read())
FPS=24;END=39.6
# 0 hook 1 signal leaves earth 2 dish 3 kitchen March 4 phone lifts off 5 moon 6 mars 7 jupiter 8 saturn 9 december 10 writes home 11 kitchen Dec 12 chat 13 ping 14 nina 15 flight home 16 nina answers 17 cafe
CUT=[0,3.72,5.60,7.62,8.86,12.55,13.55,14.50,15.45,16.50,19.42,22.05,23.95,27.0,28.95,31.05,32.62,34.15]
LIFT=11.02
def L_(a,b,u):return V(a).lerp(V(b),u)
def sun_(k,rim=.55,fill=0,fc='#cfe0ff'):SUN.data.energy=5.2*k;RIM.data.energy=rim;PF.data.energy=fill;PF.data.color=lin(fc)[:3]
def vo(at,axis,spin,s):VO.location=at;q=V(axis).to_track_quat('Z','Y');VO.rotation_euler=(q@Quaternion((0,0,1),spin)).to_euler();VO.scale=(s,s,s)
def up(dx=0,dy=0,dz=0):return Euler((pi/2+dx,dy,dz))   # phone upright, screen to the camera
def fillat(p,e,sz=.5,c='#cfe0ff'):PF.location=p;PF.rotation_euler=(V((0,0,0))-V(p)).to_track_quat('-Z','Y').to_euler();PF.data.energy=e;PF.data.size=sz;PF.data.color=lin(c)[:3]
def kitchen(day,spring,scr,at=(0,-.075,0),rot=(0,0,.04),night=False):
    use('K','KN') if night else use('K')
    tree(SPR,spring);tree(WIN_,not spring);sky(0,amb=.38 if day else .10);bg.inputs[0].default_value=lin('#d8dfee' if day else '#33456f')
    K1.data.energy=16 if day else 0;K1.data.color=lin('#fff0d4' if spring else '#e6edff')[:3];K3.data.energy=2.6 if day else 1.5;K4.data.energy=0 if day else 4.6;kpt.energy=0 if day else .10
    B_(MC['kwin'],'Emission Strength').default_value=(2.4 if spring else 1.8) if day else .05;B_(MC['kwin'],'Emission Color').default_value=lin('#fff1d2' if spring else '#dfe9ff') if day else lin('#22386e')
    FLM.hide_render=spring or day;B_(MC['wax'],'Emission Strength').default_value=.02 if day else .5
    PK.location=at;PK.rotation_euler=rot;show(SK,scr)
L42=lambda k:36+6*k
OK_=V((100,0,0));OF=V((140,0,0))
def drift(k,d,t):   # one continuous slow tumble in the same spot of the frame while the planets change
    ph((.004*math.sin(t*1.3),0,.012+.004*math.sin(t*1.1)),up(.13*math.sin(t*.9),.20+.10*math.sin(t*.75),-.30+.55*k));look((0,-d,.022*d/.44),(0,0,.022*d/.44),50,fs=22)
DM=bpy.data.materials['m_s_drift.png'];DME=B_(DM,'Emission Strength')
def dim(k):DME.default_value=1.25*k
SPN=float(os.environ.get('SPN','2.6'))
def pose(t):
    for q_ in(SA,JU,MA,MO):q_.scale=(1,1,1)
    dim(1)
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];d=(CUT+[END])[s+1]-CUT[s];u=r/d;e=sm(u)
    if s==0:
        use('PH','VO','LS','LF');sky(.8,(.9,.7,5.05+.02*u),.05);sun_(.72,.7);k=sm((r-.95)/2.35);fillat((.25,-.6,.2),.35)
        vo((.13,.95,.15),(-.42,-.62,.66),1.15+.05*u,.33);ph((-.012*k,0,-.004-.05*k),up(.05-.10*u,-.10+.16*u,.16-.40*u))
        look(L_((.0,-.305,.0),(.10,-.98,-.02),k),L_((0,0,-.008),(.045,.3,.045),k),50,f=(.29+.80*k),fs=14)
    elif s==1:
        use('EA','SG','LS');sky(.8,(.75,.7,5.3+.02*u),.02);sun_(1.15,0);EA.location=(-3.2,15.5,-4.3);EA.rotation_euler=(.55,.05,1.55+.06*u);look((0,0,0),(.0,10,.25),46-2*u,fs=30)
        signal('out',r-.10,(-.95,11.2,-1.3),(.52,.55,.85),.30,.24,9,4.4,1.9,5,.26)
    elif s==2:
        use('VO','SG','LS','LF');sky(.8,(1.0,.55,5.1+.02*u),.05);sun_(.70,.8);fillat((.9,-1.4,-.4),4,1.0);A=V((-.50,-.42,.78));vo((.02,0,-.05),A,.75,.46);LED.data.materials[0].node_tree.nodes;B_(MC['ledm'],'Emission Strength').default_value=30 if .95<r<1.15 or 1.3<r<1.5 else 0
        look(L_((.42,-2.12,.72),(.34,-1.98,.62),u),(-.05,0,.08),46,fs=20)
        if r<1.12:signal('in',r+.62,V((.02,0,-.05)),A,.30,.05,1.9,2.4,1.7,4,.24)
        else:signal('out',r-1.12,V((.02,0,-.05)),A,.30,.05,1.9,2.4,1.9,4,.24)
    elif s==3:
        j=math.sin(t*140)*.0011*(1 if .12<r<.55 else 0);kitchen(True,True,'nina',at=(j,-.075,0),rot=(0,0,.04));look(OK_+L_((-.05,-.60,.33),(-.04,-.52,.30),e),OK_+V((.036,.015,.080)),40,f=.56,fs=5)
    elif s==4:
        g=max(0,t-LIFT);h=.055*g**2+.16*max(0,g-.55)**2.2;a=sm(g/1.25)
        kitchen(True,True,'nina',at=(.012*g,-.075-.02*g,h),rot=(1.02*a,.22*sm(g/1.5),.04+.20*g))
        c=sm((r-1.9)/1.7);p_=sm(r/2.0);look(OK_+L_(L_((-.07,-.36,.34),(-.02,-.275,.258),p_),(-.02,-.45,.225),c),OK_+L_((0,-.070,.004),(.0,-.02,.105),c),46,f=.42-.105*p_+.10*c,fs=6)
    elif 5<=s<=8:
        k=(t-12.55)/3.95;sun_(1.0,.45);dd=.44+.30*k
        if s==5:use('PH','LS','LF','MO');sky(.6,(.9,.8,4.9),.03);MO.location=(-2.2,14.5+.4*u,-3.6);MO.rotation_euler=(.3,.2,-1.55+.05*u)
        if s==6:use('PH','LS','LF','MA');sky(.6,(1.1,.7,5.5),.03);MA.location=(3.1,17.5+.5*u,2.7);MA.rotation_euler=(.35,-.25,2.2+.05*u)
        if s==7:use('PH','LS','LF','JU');sky(.6,(.7,.6,5.0),.03);JU.location=(-1.6,12.8+.5*u,-1.2);JU.rotation_euler=(.10,.28,.35+.06*u)
        if s==8:use('PH','LS','LF','SA');sky(.75,(.9,.6,5.6),.03);SA.location=(1.0,27+.8*u,3.0);SA.rotation_euler=(.40,.34,.3)
        fillat((.2,-.5,.35),.22);drift(k,dd,t)
    elif s==9:
        use('PH','VO','LS','LF');sky(1.0,(.95,.62,5.38+.01*u),.02);sun_(.20,.42);fillat((.25,-1.4,.2),.18);vo((.16,2.2,.22),(.30,-.55,.62),2.1+.04*u,.33)
        ph((-.085,.15,-.10+.012*u),up(.10-.10*u,-.28+.10*u,.38-.18*u),.85);dim(.42);look(L_((.02,-1.05,.02),(.02,-1.38,.03),u),(.02,.5,.02),50,f=1.25+.3*u,fs=14)
    elif s==10:
        use('PH','VO','SG','LS','LF');sky(.85,(.9,.7,5.2),.02);sun_(.5,.45);A=V((-.36,.80,.46));vo((.16,.55,-.06),A,SPN,.34);fillat((.6,-.8,-.3),.9)
        ph((-.135,.10,-.155),up(-.15,.35,.55));dim(.42);look(L_((.10,-1.25,-.10),(.07,-1.18,-.07),u),(.0,.5,.02),50,f=1.5,fs=16)
        if r<1.9:signal('out',r-.30,V((.16,.55,-.06)),A,.30,.05,6,3.6,1.6,4,.30)
        else:SGc.hide_render=True
    elif s==11:kitchen(True,False,'chat1',at=(.0,-.075,0),rot=(0,0,-.05));look(OK_+L_((.10,-.44,.34),(.06,-.38,.33),e),OK_+V((-.005,.012,.02)),40,f=.50,fs=5)
    elif s==12:
        j=math.sin(t*140)*.0006*(1 if 2.0<r<2.2 else 0);kitchen(True,False,'chat2' if r>=2.0 else 'chat1',at=(j,-.075,0),rot=(0,0,0));look(OK_+L_((-.015,-.190,.262),(-.006,-.165,.242),e),OK_+L_((0,-.060,0),(0,-.060,0),e),46,fs=8)
    elif s==13:j=math.sin(t*140)*.0013*(1 if .05<r<.55 else 0);kitchen(False,False,'lock',at=(j,-.075,0),rot=(0,0,.05+j*2),night=True);look(OK_+L_((-.06,-.34,.235),(-.035,-.285,.215),e),OK_+L_((.0,-.035,.012),(.0,-.045,.010),e),46,f=.345-.05*e,fs=6)
    elif s==14:kitchen(False,False,'n1' if r>=.55 else 'n0',rot=(0,0,.02),night=True);look(OK_+L_((.0,-.195,.255),(.0,-.165,.225),e),OK_+V((0,-.066,0)),46,fs=8)
    elif s==15:
        use('PH','LS','LF','SA','JU','MA','MO','EA');sky(.85,(.9,.62,5.5),.03);sun_(1.0,.5);k=.55*sm(u)+.45*(1-(1-u)**1.7);y=-6+302*k   # home: every planet again, backwards, in a second and a half
        for q_ in(SA,JU,MA,MO):q_.scale=(1.7,)*3
        SA.location=(-9.5,40,4.4);JU.location=(9.8,104,-5.0);MA.location=(-9.4,166,5.0);MA.rotation_euler=(.35,-.25,2.2);MO.location=(9.2,222,2.0);MO.rotation_euler=(.3,.2,-1.55);EA.location=(0,309,.6);EA.rotation_euler=(.55,.05,1.9)
        ph((.0,y+.50+.16*u,-.022),up(.22*math.sin(u*9),.35*math.sin(u*6.2),-.35*math.cos(u*5)));PF.location=(.2,y-.1,.35);PF.data.energy=.22;look((0,y,0),(0,y+1,0),34,f=.45,fs=22)
    elif s==16:kitchen(False,False,'n2',rot=(0,0,.02),night=True);look(OK_+L_((.0,-.160,.300),(.0,-.150,.288),e),OK_+V((0,-.061,0)),46,fs=8)
    else:
        use('F');sky(0,amb=.40);bg.inputs[0].default_value=lin('#dfe6ee');k=sm((r-.25)/1.75);look(OF+L_((-.03,-.33,.34),(.0,-.215,.475),k),OF+L_((.02,.110,.055),(.0,-.098,.0),k),L42(k),fs=5+3*k)
    return s
def fast(t):return not(8.45<=t<8.86 or 16.9<=t<19.42 or 22.05<=t<23.95 or t>36.3)
if __name__=='__main__' and len(sys.argv)>1:
    import time
    if sys.argv[1]=='test':
        w_,h_,sp=(360,640,4) if len(sys.argv)>3 else (720,1280,6)
        for q in sys.argv[2].split(','):T0=time.time();pose(float(q));shoot(f"p_{float(q):05.2f}.jpg",w_,h_,sp);print('T',q,round(time.time()-T0,1),flush=True)
    elif sys.argv[1]=='render':
        os.makedirs('fr',exist_ok=True);T0=time.time();n=0;a,b=(float(x) for x in (sys.argv[2:4] or (0,END)))
        for i in range(int(a*FPS),int(b*FPS)):
            t=i/FPS
            if i%2 and not any(abs(t-c)<.06 for c in CUT[1:]) and not fast(t):continue
            p=f"fr/{i:04d}.jpg"
            if not os.path.exists(p):pose(t);shoot(p,720,1280,8);n+=1;print('F',i,n,round(time.time()-T0),flush=True)
