exec(open('room.py').read())
import sys,json,wave
FPS=12
def dur(t):
    w=wave.open(f'l_{t}.wav');return w.getnframes()/w.getframerate()
T={};t=.15
for k,gap in(('b',.35),('c',.45),('d',.35),('e',.55),('f',.3),('g',1.5),('h',.3),('n',.8)):
    T[k]=(t,t+dur(k));t+=dur(k)+gap
END=t
env={}
for k in T:
    w=wave.open(f'l_{k}.wav');x=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32768;sr=w.getframerate();h=sr//FPS;env[k]=[float(np.sqrt((x[i:i+h]**2).mean())) for i in range(0,len(x),h)]
def mouth(who,t):
    for k,w in(('b',RO),('e',RO),('h',RO),('c',FR),('f',FR),('g',FR)):
        if w is who and T[k][0]<=t<T[k][1]+.05:
            i=int((t-T[k][0])*FPS);v=env[k][i] if i<len(env[k]) else 0;random.seed(i*7+ord(k));return min(1,v*5.2)*(.75+.35*random.random()),.72+.4*random.random()
    return 0,1
def K(t,*ks):   # eased keys (time,value)
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:u=(t-a)/(b-a);u=u*u*(3-2*u);return x+(y-x)*u
    return ks[-1][1]
def blink(t,off):
    q=(t+off)%2.9;return 1 if q<.10 else(.5 if q<.18 else 0)
b,c,d,e,f,gg,h,n=[T[k][0] for k in'bcdefghn'];bE,cE,dE,eE,fE,gE,hE,nE=[T[k][1] for k in'bcdefghn']
CUT=[0,cE*0+c-.18,d-.22,dE+.18,f-.25,gE+.12,h-.30,h+1.05-.0,END]   # two | frank | insert | rose | frank | rose tear | insert2 | kiss
PF=phone('pf','ui_f.png');PR=phone('pr','ui_r.png','#c9405f')
gl=bpy.data.lights.new('glow','AREA');gl.energy=5;gl.size=.4;gl.color=(.75,.95,1);go=bpy.data.objects.new('glow',gl);col.objects.link(go)
# mug
prof=[(0,0),(.12,0),(.135,.03),(.135,.27),(.12,.27),(.115,.05),(0,.05)];mv=[(r*math.cos(2*math.pi*j/32),r*math.sin(2*math.pi*j/32),z) for r,z in prof for j in range(32)]
MUG=mesh('mug',mv,[(i*32+j,i*32+(j+1)%32,(i+1)*32+(j+1)%32,(i+1)*32+j) for i in range(6) for j in range(32)],mat('mugm','#3f8fb0',.25,coat=.7),FR.root)
TE=ball('tear',(.022,.018,.030),(0,0,0),mat('tear','#dff3ff',.02,coat=1),RO.hd,16)
hidden=lambda o,v:[setattr(x,'hide_render',v) for x in [o]+list(o.children_recursive)]
def pose(t):
    s=max(i for i,q in enumerate(CUT[:-1]) if t>=q-1e-6);r=t-CUT[s];clock(20,0 if t<gE else 5)
    fo,fw=mouth(FR,t);ro,rw=mouth(RO,t);wob=math.sin(t*2.1)*.012
    hidden(PF,True);hidden(PR,True);TE.hide_render=True;gl.energy=0;hidden(MUG,s!=0);RO.root.rotation_euler=(0,0,0);RO.root.location=(.57,0,1.86);RO.gl.location=(0,0,0);RO.gl.rotation_euler=(0,0,0);FR.root.rotation_euler=(0,0,0);FR.set(squash=0)
    for P in(FR,RO):P.arm(1,(.33,-.50,-1.15),(-1.0,0,.3));P.arm(-1,(-.33,-.50,-1.15),(-1.0,0,-.3))
    if s==0:
        hidden(PF,False);PF.parent=RO.root;PF.location=(-.20,-.66,-.62);PF.rotation_euler=(-.55,0,2.75+wob);RO.arm(-1,(-.28,-.60,-.80),(-.35,0,.5))
        gl.energy=4;go.location=(.36,-.80,1.45);go.rotation_euler=(V((.57,-.3,2.1))-go.location).to_track_quat('-Z','Y').to_euler()
        look1=K(t,(0,0),(.55,0),(.95,1))
        RO.set(rz=-.95*look1*.8+wob,rx=.20*(1-look1),gx=-.45*look1,gz=-.35*(1-look1),lid=.22+.75*blink(t,1.0),low=.45,by=.1,bt=-.45,smile=-.15,open=ro,wide=rw,ry=.05*look1)
        zz=K(t,(0,0),(1.15,0),(1.35,1))
        FR.set(rz=.08+K(t,(1.5,0),(2.1,.35)),rx=.05,gx=.55*zz,gz=-.15*(1-zz),lid=.35*(1-zz)+.9*blink(t,.9)*(1-zz),low=.2*(1-zz),by=.9*zz,bt=.5*zz,smile=-.1*zz,open=.10*zz,wide=.8)
        MUG.location=(.13,-.66,-.60+.02*math.sin(t*22)*zz);MUG.rotation_euler=(.25,0,0);FR.arm(1,(.31,-.60,-.52),(-.2,0,.7))
        u=K(t,(0,0),(.7,.05),(1.7,1));look((.50-.42*u,-3.75-1.85*u,2.42+.05*u),(.42-.40*u,0,2.13-.02*u),34-3*u,f=3.45+1.75*u,fs=2.2)
    elif s in(1,4):
        sad=s==4
        if not sad:FR.set(rz=.28+wob,rx=.06,gx=.25,gz=0,lid=.05+.9*blink(t,.3),low=.1,by=.75,bt=.9,smile=-.25,open=fo,wide=fw,ry=0)
        else:
            q=K(t,(f,0),(f+.5,1));w2=K(t,(gg-.2,0),(gg+.3,1),(gg+1.0,.3))
            FR.set(rz=.30*q+wob,rx=.10*w2,gx=.28*q-.35*w2*0,gz=-.35*w2,lid=.18+.8*blink(t,2.2),low=.35,by=.35,bt=1.0,smile=.15+.45*K(t,(gE-.5,0),(gE,1)),open=fo,wide=fw,ry=.06*w2)
        u=r/2.5 if not sad else r/6;look((-.42,-3.75+.40*u,2.36),(-.56,-.2,2.16),37,fs=1.8)
    elif s==3:
        RO.set(rz=-.30+wob,rx=.03,gx=-.28,gz=K(t,(e,0-.3),(e+.4,0)),lid=.12+.85*blink(t,.35),low=.3,by=.35,bt=1.15,smile=-.5,open=ro,wide=rw*.9,ry=-.06)
        look((.43,-3.70+.14*r,2.26),(.57,-.2,2.09),37,fs=1.8)
    elif s==5:
        q=K(r,(.25,0),(1.0,1));RO.set(rz=-.30,rx=.02,gx=-.25,gz=0,lid=.02+.95*(1 if .62<r<.76 else 0),low=.35+.25*q,by=.55,bt=1.3-.2*q,smile=-.35+1.25*q,open=.0,wide=1+.12*q,ry=-.06-.05*q)
        if r>.28:
            TE.hide_render=False;z=K(r,(.28,-.055),(1.4,-.30));x=.215+.04*(r-.28);TE.location=RO.surfv(x,z,.008)
        look((.45,-3.40+.14*r,2.24),(.57,-.2,2.09),38,fs=1.7)
    elif s in(2,6):
        P,A=((PF,RO) if s==2 else (PR,RO));hidden(P,False);P.parent=None;sh=.012*math.sin(t*75) if(s==6 and r<.45) else 0
        P.location=(.10+sh,-1.9,2.1);P.rotation_euler=(-.10,.05+sh*2,-.10+.05*r);RO.arm(1,(.0,-1.86,-.22),(-.15,0,0),elbow=(.5,-1.0,-.9));RO.root.location.x=.40 if s==2 else .40;
        RO.arms[1][1].location=(-.12,-1.80,-.36+.0);gl.energy=0
        RO.set(lid=.2);look((.10,-3.25+.12*r,2.14),(.10,-1.9,2.10+(.0 if s==6 else -.015*r)),36 if s==2 else 37,fs=4)
    else:
        q=K(r,(.0,0),(.75,1));hh_=K(r,(.75,0),(.95,1))
        RO.root.location=(.57-.235*q,-.10*q,1.86+.20*q);RO.root.rotation_euler=(0,-.13*q,0);RO.gl.location=(0,.17,.36);RO.gl.rotation_euler=(-.45,0,0)
        RO.set(rz=-.55-.62*q,rx=.0,ry=-.10*q,gx=-.35,gz=0,lid=.15+.85*hh_,low=.6*hh_+.3,by=.4,bt=.3,smile=.75*(1-q)+.1*q,open=ro*(1-q)+.12*hh_*(r<1.6),wide=rw*(1-.45*q))
        FR.set(rz=.30-.42*q,ry=.10*q+.02*math.sin(t*3),rx=0,gx=.45*(1-hh_),gz=0,lid=.1+.9*hh_,low=.75*hh_,by=.8,bt=.3,smile=.35+.75*hh_,open=.10+.18*hh_,wide=1.1,squash=.035*hh_*max(0,1-(r-.95)*2))
        look((-.05+.02*r,-4.7-.10*r,2.45),(-.08,0,2.02),31,fs=2.6)
    for P in(FR,RO):P.apply()
    return s
json.dump(dict(T=T,END=END,CUT=CUT),open('time.json','w'))
if __name__=='__main__' and sys.argv[1]=='test':
    for q in map(float,sys.argv[2].split(',')):pose(q);shoot(f'p_{q:05.2f}.jpg',270,480,10)
elif sys.argv[1]=='render':
    for m in bpy.data.materials:
        if m.name in('snow','shade','moon','glint','fl','night') or m.name[:2] in('pf','pr'):m.cycles.emission_sampling='NONE'
    S.cycles.max_bounces=3;S.cycles.diffuse_bounces=1;S.cycles.use_light_tree=False
    a,bb,st=map(int,sys.argv[2:5]);os.makedirs('fr',exist_ok=True)
    for i in range(a,min(bb,int(END*FPS)+1),st):
        p=f'fr/{i:04d}.jpg'
        if os.path.exists(p):continue
        pose(i/FPS);shoot(p,600,1068,6)
