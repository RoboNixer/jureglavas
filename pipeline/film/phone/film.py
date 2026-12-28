exec(open('set.py').read())
FPS=24;END=25.2;CUT=[0,3.0,6.0,7.6,12.6,13.7,16.25,18.75,20.1]
def sm(u):u=min(1,max(0,u));return u*u*(3-2*u)
def K(t,*ks):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<b:return x+(y-x)*sm((t-a)/(b-a))
    return ks[-1][1]
def mix(a,b,u):a,b=lin(a),lin(b);return tuple(x+(y-x)*u for x,y in zip(a,b))
LFB=next(n for n in lf.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'];BB=next(n for n in MC['bulb'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
nt=gr.node_tree;GRB=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color'];HLB=next(n for n in MC['hill'].node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Base Color']
# seasons: (leaf, leaf batches, skytop, skybot, ground, snow, window light, sun col)
SE=[('#d97a22',3,'#7ea6cf','#ffdcae','#8a7a42',0,'#ffe2bc','#ffc27a'),('#8a4a1c',0,'#8c9bb8','#e4ebf5','#eef3fb',1,'#d6e4ff','#fff0dc'),('#f0a9bd',3,'#86bdea','#eaf4ff','#7fae4a',0,'#f4f8ff','#fff3dc'),('#4f9a35',3,'#4f9fe6','#d6eeff','#5f9a3c',0,'#fff6e2','#ffe9b8'),('#d97a22',3,'#7ea6cf','#ffdcae','#8a7a42',0,'#ffe2bc','#ffc27a'),('#8a4a1c',0,'#6f7fa3','#cfd9ea','#e6ecf7',1,'#c8d8ff','#ffe6c4')]
def season(s,t,sun,az,dim=1):
    i=min(4,int(s));u=sm((s-i-.55)/.45) if i<5 else 0;a,b=SE[i],SE[min(5,i+1)]
    LFB.default_value=mix(a[0],b[0],u);n=a[1]+(b[1]-a[1])*u
    for k,o in enumerate(LO):o.hide_render=not n>k+.35
    for e,j in((rp.color_ramp.elements[1],2),(rp.color_ramp.elements[0],3)):e.color=mix(a[j],b[j],u)
    rp.color_ramp.elements[0].position=.30;rp.color_ramp.elements[1].position=.62;em.inputs['Strength'].default_value=1.5*dim
    GRB.default_value=mix(a[4],b[4],u);HLB.default_value=mix(a[4],b[4],u);sn=a[5]+(b[5]-a[5])*u;snowsill.hide_render=sn<.3;snowsill.scale=(1,1,max(.1,sn))
    for o,(x,y,p,v) in zip(SN,SP):
        o.hide_render=sn<.25;o.location=(x+.10*math.sin(t*1.7*v+p*9),y,2.9-((p*3+t*.55*v)%2.7))
    WL.data.color=mix(a[6],b[6],u)[:3];WL.data.energy=26*dim;su.energy=sun;su.color=mix(a[7],b[7],u)[:3];SU.rotation_euler=V((az,-1.25,-.80)).to_track_quat('-Z','Y').to_euler()
for q in(gr,MC['hill']):
    for l in list(q.node_tree.links):
        if l.to_socket.name=='Base Color':q.node_tree.links.remove(l)
# mother's shadow: light blocker near the warm key, never seen by the camera
SH=[ball('h',(.11,.12,.14),(0,0,.17),blk,None,24),ball('bn',.06,(0,.02,.33),blk,None,16),ball('to',(.20,.12,.25),(0,0,-.18),blk,None,24),ball('hn',(.035,.035,.13),(.13,0,.13),blk,None,16)];SHE=empty('SHE')
for o in SH:o.parent=SHE;o.visible_camera=False;o.visible_glossy=False
KY=area('key',(-1.0,-1.5,2.0),(0,0,.85),0,.10,'#ffc07a')
def vis(l,v):
    for o in l:o.hide_render=not v
def pose(t):
    s=max(i for i,q in enumerate(CUT) if t>=q-1e-6);r=t-CUT[s]
    vis(SL+CUTC,s==8);vis(FULL,s!=8);vis([o for a,o in CH],True)
    if s==8:
        for a,o in CH:o.hide_render=not(.1<a%6.283<4.1)
    vis(NP,s!=8);PH.location=(0,-.06,.7535) if s!=8 else(-.03,.30,.7535);CK.location=(.02,.30,.751) if s!=8 else(.0,-.03,.751);vis(SH,s==7);HS.location=(0,.02,.150);HS.rotation_euler=BD.rotation_euler=(0,0,0);HS.hide_render=False
    for o in HS.children:o.hide_render=(s==7)
    setpts(CO,coil((-.105,.02,.145),(-.20,.03,-.02),(-.09,.09,.02)) if s!=7 else coil((-.17,-.02+.012*math.sin(r*7)*math.exp(-r*1.2),.42),(-.24+.02*math.sin(r*6)*math.exp(-r),.03,.02),(-.09,.09,.02)))
    KY.data.energy=0;bl.energy=0;BB.default_value=.02;FL.data.energy=13;FL.data.color=lin('#c8d4ff')[:3];DK.data.energy=0;su.energy=0;SB.inputs['Emission Strength'].default_value=0;bg.inputs[1].default_value=.16;FW.rotation_euler=(0,0,0)
    if s==0:
        season(5,t,0,0,.55);FL.data.energy=11;u=r/3;look((.235-.05*u,-.60+.05*u,.975),(.0,-.04,.850),52,fs=2.4)
    elif s==1:
        season(0,t,5,.10-.05*r);u=sm(r/3);look((.62-.20*u,-.62,1.10-.02*u),(.33-.05*u,.02,.80),44,f=.70,fs=2.0)
    elif s==2:
        season(0,t,0,0);FL.data.energy=30;FL.data.color=lin('#ffe6c4')[:3];look((-.86+.03*r,-.28+.05*r,1.55),(-1.0,1.16,1.61),62,fs=3)
    elif s==3:
        v=r/5.0;q=5*(v*.75+.25*v*v);d=(q*1.0)%1;season(min(4.999,q),t*3,6.5*math.sin(pi*d)**1.3,.42-.84*d,.35+.65*math.sin(pi*d)**.6);u=v*v*.6+v*.4
        look((0,-1.92+.60*u,1.38-.06*u),(0,.25,1.03-.02*u),40,f=2.05-.62*u,fs=4)
    elif s==4:
        season(5,t,0,0,.05);FL.data.energy=2.2;bg.inputs[1].default_value=.05;look((0,-1.32,1.32),(0,.25,1.01),40,f=1.40,fs=4)
    elif s==5:
        on=K(r,(.42,0),(.52,1));SB.inputs['Emission Strength'].default_value=1.25*on;DK.data.energy=2.0;bg.inputs[1].default_value=.03;j=math.sin(t*140)*.0011*(1 if .45<r<.85 or 1.0<r<1.4 else 0);MB.location=OX+V((j,0,.004));MB.rotation_euler=(0,0,j*2)
        u=r/2.55;look(OX+V((.03-.03*u,-.20+.04*u,.285-.05*u)),OX+V((0,.014,0)),60,fs=5);FL.data.energy=0
    elif s==6:
        ring=(.30<r<1.25) or (1.70<r<2.6);k=K(r,(.28,0),(.9,1));season(5,t,0,0,.22);bg.inputs[1].default_value=.05+.10*k;FL.data.energy=2+4*k;bl.energy=26*k;BB.default_value=.02+14*k;KY.data.energy=9*k
        j=(math.sin(t*151) if ring else 0);HS.location=(.0012*j,.02,.150+.0016*abs(j));HS.rotation_euler=(0,.012*j,0);BD.rotation_euler=(0,.004*j,.003*j)
        u=sm(r/2.5);look((-.20+.12*u,-.66+.10*u,.965),(0,-.03,.845),50,fs=2.8)
    elif s==7:
        season(5,t,0,0,.25);bl.energy=26;BB.default_value=14;KY.data.energy=16;FL.data.energy=5;SHE.location=(-.42+.03*math.sin(r*2),-.72,1.42+.008*math.sin(r*5));SHE.rotation_euler=(0,.05*math.sin(r*2.4),.5)
        look((.24-.03*r,-.72,1.10),(-.01,.0,.83),42,fs=3.2)
    else:
        season(5,t,6.5,.24-.02*r,1.15);WL.data.color=lin('#ffe8c8')[:3];rp.color_ramp.elements[0].color=lin('#ffe9c4');rp.color_ramp.elements[1].color=lin('#8fb6e0');FL.data.energy=16;FL.data.color=lin('#ffdcb0')[:3];bl.energy=14;BB.default_value=9;u=sm(r/5);look((.0,-1.12-.62*u,1.30+.03*u),(0,.20,.97+.05*u),40,f=1.15+.62*u,fs=5)
    return s
if sys.argv[1]=='test':
    for q in map(float,sys.argv[2].split(',')):pose(q);shoot(f'p_{q:05.2f}.jpg',300,534,8)
elif sys.argv[1]=='render':
    a,b=map(int,sys.argv[2:4]);os.makedirs('fr',exist_ok=True)
    for i in range(a,min(b,int(END*FPS))):
        p=f'fr/{i:04d}.jpg'
        if not os.path.exists(p):pose(i/FPS);shoot(p,600,1068,5)
