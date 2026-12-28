exec(open('set2.py').read())
FPS=24;END=35.0
#      0 cake70  1 plates  2 anna  3 day   4 phone  5 midnight 6 dark  7 chat  8 phones 9 bell/71 10 wide 11 drawing
CUT=[0,2.7,5.2,6.7,10.9,14.6,16.9,19.7,23.6,25.9,28.1,31.6]
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def K(t,*ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:return x+(y-x)*sm((t-a)/(b-a))
    return ks[-1][1]
def mix(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))
def B_(m,k):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs[k]
B_(lf,'Base Color').default_value=lin('#d97a22');BB=B_(MC['bulb'],'Emission Strength')
for o in LO:o.hide_render=False
for q in(gr,MC['hill']):
    for l in list(q.node_tree.links):
        if l.to_socket.name=='Base Color':q.node_tree.links.remove(l)
B_(gr,'Base Color').default_value=lin('#8a7a42');B_(MC['hill'],'Base Color').default_value=lin('#7d7048')
for o in SN+[snowsill]:o.hide_render=True
KY=area('key',(-1.0,-1.5,2.0),(0,0,.85),0,.10,'#ffc07a')
rp.color_ramp.elements[0].position=.30;rp.color_ramp.elements[1].position=.62
# hour of the day -> (sky top, sky bottom, sky strength, window colour, window energy, sun energy, sun azimuth, sun colour)
HR=[(9,'#8fb6e0','#ffe9c4',1.6,'#ffe8c8',26,6,.42,'#ffd9a0'),(12,'#7ea6cf','#e8f1ff',1.5,'#fff1dc',26,6,.18,'#ffe6c0'),(15,'#7ea6cf','#ffe6c0',1.4,'#ffe2bc',24,6,-.10,'#ffcf8a'),(17,'#8d86b8','#ff9a5a',1.1,'#ffb27a',17,4,-.34,'#ff9a4a'),(18.5,'#33406e','#a05a6a',.45,'#7f86c0',6,0,-.42,'#ff8a4a'),(20,'#0f1a3a','#22305a',.22,'#5a74b8',2.6,0,-.45,'#ff8a4a'),(24,'#0a1330','#16234a',.18,'#4a68b0',2.2,0,-.45,'#ff8a4a')]
def hour(h):
    i=0
    while i<len(HR)-2 and h>HR[i+1][0]:i+=1
    a,b=HR[i],HR[i+1];u=min(1,max(0,(h-a[0])/(b[0]-a[0])));f=lambda k:a[k]+(b[k]-a[k])*u
    rp.color_ramp.elements[1].color=mix(a[1],b[1],u);rp.color_ramp.elements[0].color=mix(a[2],b[2],u);em.inputs['Strength'].default_value=f(3);WL.data.color=mix(a[4],b[4],u)[:3];WL.data.energy=f(5);su.energy=f(6);su.color=mix(a[8],b[8],u)[:3];SU.rotation_euler=V((f(7),-1.25,-.80)).to_track_quat('-Z','Y').to_euler()
def lamp(k):bl.energy=26*k;BB.default_value=.02+14*k
def vis(l,v):
    for o in l:o.hide_render=not v
def tree(e,v):
    for o in e.children_recursive:o.hide_render=not v
HOME=[(e,tuple(e.location),tuple(e.rotation_euler)) for e in HT]
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s];Y2=s>=9;late=s>=10
    vis(SL,late);vis(PARTY,Y2 and not(s==9 and r<.8));vis(DRO,Y2 and s>9);vis(FULL,not late);vis(CUTC,late)
    for a,o in CH:o.hide_render=late and not(.1<a%6.283<4.1)
    for e in CARDS:tree(e,not late)
    for i,(e,l,ro) in enumerate(HOME):
        e.location=l;e.rotation_euler=ro
        if late:   # hats worn and left, one still standing
            q=PL[i];e.location=(q[0]+(.165 if q[0]>0 else -.165),q[1]+(.09 if q[1]<0 else .02),.753+.034);e.rotation_euler=(pi/2-.38,.0,(.9,-.7,2.2,-2.0)[i]) 
    for e,x,z,i in BAL:e.location.x=x+.018*math.sin(t*1.1+i*1.7);e.location.z=z+.012*math.sin(t*1.5+i)
    setpts(CO,coil((-.105,.02,.145),(-.20,.03,-.02),(-.09,.09,.02)))
    if late:GL.location=(.150,.120,.756);GL.rotation_euler=(0,0,.35)
    else:GL.location=(.225,.115,.756);GL.rotation_euler=(0,0,.5)
    KY.data.energy=0;lamp(0);FL.data.energy=11;FL.data.color=lin('#d8dcff')[:3];bg.inputs[1].default_value=.14;hour(12);candles(None,1,0,t)
    for d in DKS:d.data.energy=0
    if s==0:
        hour(11.5);FL.data.energy=12;KY.data.energy=5;candles('n70',1,1,t);u=r/2.7;look((.13-.05*u,-.62+.10*u,1.03-.02*u),(0,0,.885),50,fs=2.2)
    elif s==1:
        hour(12);FL.data.energy=13;candles('n70',1,1,t);u=sm(r/2.5);x=-.42+.17*u;look((x+.05,-.66+.36*u,1.05+.02*u),(-.375+.085*u,-.16+.42*u,.80),40,fs=2.6)
    elif s==2:
        hour(12.2);FL.data.energy=13;candles('n70',.98,1,t);u=r/1.5;look((.33+.02*u,-.60+.05*u,.93-.01*u),(.375,-.17,.805),54,fs=2.2)
    elif s==3:
        v=r/4.2;h=12+11.98*v;hour(h);lamp(.95*K(h,(17.6,0),(18.6,1)));FL.data.energy=K(h,(12,13),(17,9),(19,4));m=1-.72*v;candles('n70',m,1 if v<.93 else max(0,1-(v-.93)*16),t);u=sm(v)*.5+v*.5;look((0,-2.02+.42*u,1.46-.05*u),(0,.20,.98-.03*u),40,f=2.05-.42*u,fs=5)
    elif s==4:
        hour(21);lamp(.9);FL.data.energy=3.5;candles('n70',.30,0,t);u=r/3.7;look((.03+.03*u,.42+.05*u,1.13-.01*u),(.225,1.05,1.045),42,fs=2.8)
    elif s==5:
        hour(24);lamp(1);FL.data.energy=4;candles('n70',.28,0,t);u=r/2.3;look((0,-1.42+.10*u,1.36),(0,.16,.95),40,f=1.45-.1*u,fs=4.5)
    elif s==6:
        hour(24);lamp(max(0,1-r/.05) if r<.05 else 0);FL.data.energy=1.5;bg.inputs[1].default_value=.08;WL.data.energy=17;candles('n70',.28,0,t);u=r/2.8;look((0,-1.32+.10*u,1.36),(0,.16,.95),40,f=1.35-.1*u,fs=4.5)
    elif s==7:
        DKS[0].data.energy=1.1;on2=r>=2.15;vis(SA,False);SA[1 if on2 else 0].hide_render=False;j=math.sin(t*140)*.0006*(1 if 2.15<r<2.35 else 0);MA.location=OA+V((j,0,.004));MA.rotation_euler=(0,0,.0);u=r/3.9;look(OA+V((.006-.004*u,-.075+.015*u,.262-.016*u)),OA+V((.0015,.016,0)),50,fs=8)
    elif s==8:
        k=min(2,int(r/.767));q=r-k*.767;O=(OB,OA,OC)[k];M=(MO,MA,MI)[k];j=math.sin(t*140)*.0013*(1 if q<.45 else 0);M.location=O+V((j,0,.004));M.rotation_euler=(0,0,(.10,-.06,.05)[k]+j*2);DKS[(1,0,2)[k]].data.energy=1.8
        vis(SA,False);SA[2].hide_render=False;look(O+V(((.05,-.05,.03)[k],-.12+.03*q,.235-.02*q)),O+V((0,.026,0)),50,fs=5)
    elif s==9:
        dk=r<.8;k=K(r,(.80,0),(.88,1));hour(18.2);FL.data.energy=2+9*k;bg.inputs[1].default_value=.05+.08*k;lamp(k);KY.data.energy=5*k;L_=K(r,(.95,0),(1.9,1));candles('n71',1,L_,t);u=sm(r/2.2);look((-.17+.08*u,-.70+.10*u,1.05-.01*u),(0,.0,.885),48,fs=2.4)
    elif s==10:
        hour(17.4);WL.data.energy=16;su.energy=3;lamp(.85);FL.data.energy=17;FL.data.color=lin('#ffdcb0')[:3];u=sm(r/3.5)*.6+r/3.5*.4;look((0,-1.25-.75*u,1.30+.20*u),(0,.22,.95+.10*u),40,f=1.3+.75*u,fs=6)
    else:
        hour(17.4);WL.data.energy=14;su.energy=0;lamp(.9);FL.data.energy=15;FL.data.color=lin('#ffdcb0')[:3];KY.data.energy=4;u=r/3.4;look((.17-.03*u,-.20+.03*u,1.10),(.065,.19,.812),42,fs=3.6)
    return s
if sys.argv[1]=='test':
    for q in map(float,sys.argv[2].split(',')):pose(q);shoot(f'p_{q:05.2f}.jpg',300,534,8)
elif sys.argv[1]=='render':
    os.makedirs('fr',exist_ok=True)
    for i in range(int(END*FPS)):
        t=i/FPS;s=max(k for k,q in enumerate(CUT) if t>=q-1e-6)
        if s not in(3,8) and i%2 and not any(abs(t-c)<.06 for c in (*CUT[1:],CUT[9]+.85)):continue
        p=f'fr/{i:04d}.jpg'
        if not os.path.exists(p):pose(t);shoot(p,600,1068,5)
