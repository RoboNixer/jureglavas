# ================================================================== CLIVE: a Hermann's tortoise, 17 cm, looks to -y, stands on z=0
#HELP
#FUR
#KNIT
#SDF
#WMAT
CZ=setcol('Z')   # always on: Clive, his cap, his box travel from set to set
def fine(m,k=.5,sc=900,d=.0004):
    N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=3;L.new(tc.outputs['Object'],t.inputs['Vector']);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=k;b.inputs['Distance'].default_value=d;L.new(t.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
def scaly(name,c,c2,sc,dist=.0008,st=.8,mul=None,rough=.5):   # reptile skin: cells with dark seams
    m=mat(name,c,rough,sss=.05,coat=.15);B_(m,'Subsurface Scale').default_value=.003;N,L=nodes(m);tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=mul or (1,1,1);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc;L.new(tc.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs[0],v.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(c2);r.color_ramp.elements[0].position=.02;r.color_ramp.elements[1].color=lin(c);r.color_ramp.elements[1].position=.16;L.new(v.outputs[0],r.inputs[0])
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=70;L.new(tc.outputs['Object'],n.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.2;L.new(n.outputs[0],mr.inputs[0]);hs=N.new('ShaderNodeHueSaturation');L.new(mr.outputs[0],hs.inputs['Value']);L.new(r.outputs[0],hs.inputs['Color']);L.new(hs.outputs[0],B_(m,'Base Color'))
    rr=N.new('ShaderNodeValToRGB');rr.color_ramp.elements[0].position=0;rr.color_ramp.elements[1].position=.22;L.new(v.outputs[0],rr.inputs[0]);b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist;L.new(rr.outputs[0],b.inputs['Height']);L.new(b.outputs[0],B_(m,'Normal'));return m
SKN=scaly('cskin','#b39a5e','#5d4a28',330);SKL=scaly('cleg','#c9a955','#4a3718',170,.0016,1.0);SKW=scaly('cneck','#a58d58','#6b5732',420,.0006,.7,(1,1,2.4));HRN=fine(mat('horn','#6e5430',.38,coat=.4),.3,400);CLW=mat('claw','#3a2a1a',.35,coat=.5)
SHH=np.load('shell_h.npy');SHM=imgmat('shellm',I('shell.png'),0,.30);B_(SHM,'Coat Weight').default_value=.55;B_(SHM,'Coat Roughness').default_value=.18
_N,_L=nodes(SHM);_h=_N.new('ShaderNodeTexImage');_h.image=bpy.data.images.load(I('shell_h.png'));_h.image.colorspace_settings.name='Non-Color';_b=_N.new('ShaderNodeBump');_b.inputs['Strength'].default_value=.5;_b.inputs['Distance'].default_value=.0016;_L.new(_h.outputs[0],_b.inputs['Height']);_L.new(_b.outputs[0],B_(SHM,'Normal'))
EYD=mat('ceye','#060403',.10,coat=.5);EYI=mat('ciris','#2c180a',.18,coat=.5);SPK=mat('sspk','#ffffff',.2,emit=3);SPK.cycles.emission_sampling='NONE'
def shpt(u,v):
    a=2*pi*u;c,s=math.cos(a),math.sin(a);h=float(SHH[min(511,max(0,int((1-v*s*.995)*256))),min(511,max(0,int((1+v*c*.995)*256)))])
    if v<.845:t=v/.845;q=math.sin(t*pi/2)**.92;z=.029+.053*max(0,math.cos(t*pi/2))**.80
    else:t=(v-.845)/.155;q=1+.085*t;z=.029-.011*t**.8
    sx,sy=.0585,.0770*(1+.03*s);rear=max(0,s)**2;z+=.004*(1-rear)*0-.004*rear*(v>.845)*((v-.845)/.155)
    P=V((q*sx*c,q*sy*s,z));nn_=V((c*q/sx,s*q/sy,.9*(1-v*.55)/.045)).normalized();return tuple(P+nn_*(.0042*h-.001))
class Clive:
    def __init__(s,parent=None):
        s.e=empty('CLV',(0,0,0),parent);e=s.e;b=s.b=empty('cb',(0,0,0),e)
        grid('sh',shpt,220,110,SHM,b,lambda u,v:(.5+.4975*v*math.cos(2*pi*u),.5+.4975*v*math.sin(2*pi*u)))
        ball('bl',(.056,.073,.016),(0,0,.021),mat('plas','#c9a04a',.5,bump=.3,scale=60),b,40)
        for a in(-1,1):   # front legs: elbows out, feet forward; back legs
            sdfmesh('fl',[((a*.036,-.046,.022),(a*.055,-.066,.018),.0135,.0125),((a*.055,-.066,.018),(a*.049,-.092,.0105),.0125,.0100),((a*.049,-.092,.010),(a*.047,-.098,.0085),.0100,.0085)],.004,SKL,b,.0016)
            for k in range(5):q=(k-2)*.0040;tube('cw',[(a*.047+q,-.1040+.0006*abs(k-2)**2,.0068),(a*.047+q*1.12,-.1095+.0008*abs(k-2)**2,.0045),(a*.047+q*1.15,-.1130+.001*abs(k-2)**2,.0016)],.0019,CLW,b,[1.1,.9,.2])
            sdfmesh('bl',[((a*.034,.050,.022),(a*.050,.066,.014),.0140,.0120),((a*.050,.066,.014),(a*.052,.074,.0085),.0120,.0095)],.004,SKL,b,.0018)
        s.nk=grid('nk',lambda u,v:(0,0,0),36,26,SKW,e);s.hd=empty('chd',(0,-.1,.04),e);h=s.hd;h.scale=(1.28,)*3
        S_=[(.016,.0060,.0050,.0030),(.013,.0098,.0085,.0040),(.007,.0120,.0108,.0044),(0,.0131,.0120,.0044),(-.006,.0128,.0114,.0044),(-.011,.0108,.0092,.0044),(-.0155,.0078,.0060,.0042),(-.0185,.0045,.0030,.0036),(-.0193,.0022,.0016,.0024),(-.0196,.00005,.00005,.00005)];T=smoothT(S_,5)   # y, half width, top, bottom
        def up(u,v):y,w,t,b_=T[int(round(v*(len(T)-1)))];a=2*pi*u;c,z=math.cos(a),math.sin(a);x=math.copysign(abs(c)**.86,c)*w;return(x,y,t*abs(z)**.92 if z>0 else -b_*abs(z)**.5)
        g=grid('hu',up,48,len(T)-1,SKN,h);g.data.materials.append(HRN)
        for p in g.data.polygons:
            c=p.center
            if c.y<-.0095 and c.z<.0012+(-.0095-c.y)*.28:p.material_index=1
        s.jw=empty('cjw',(0,.004,-.0030),h);TJ=smoothT([(.008,.0070,.0010,.0058),(.002,.0112,.0010,.0070),(-.006,.0110,.0010,.0068),(-.012,.0088,.0010,.0056),(-.0165,.0052,.0010,.0038),(-.0185,.0005,.0004,.0004)],5)
        def jw(u,v):y,w,t,b_=TJ[int(round(v*(len(TJ)-1)))];a=2*pi*u;c,z=math.cos(a),math.sin(a);x=math.copysign(abs(c)**.86,c)*w*.97;return(x,y-.004,t*abs(z)**.5 if z>0 else -b_*abs(z)**.85)
        j=grid('hj',jw,48,len(TJ)-1,SKN,s.jw);j.data.materials.append(HRN)
        for p in j.data.polygons:
            if p.center.y<-.0135 and p.center.z>-.0030:p.material_index=1
        s.tg=ball('tng',(.0055,.0105,.0016),(0,-.0095,.0010),mat('tongue','#e8707a',.3,sss=.2,coat=.5),s.jw,20)
        for a in(-1,1):ball('no',(.0008,.0008,.0010),(a*.0021,-.0186,.0012),mat('dk1','#17100a',.8),h,10)
        s.ey=[]
        for a in(-1,1):
            p=empty('eb',(a*.0092,-.0096,.0046),h);p.scale=(1.22,)*3;E=V((a*.66,-.74,.08)).normalized();p.rotation_euler=(-E).to_track_quat('Y','Z').to_euler()   # local -y looks out
            g_=empty('gz',(0,0,0),p);ball('ew',.0043,(0,0,0),EYI,g_,26);ball('ep',.0030,(0,-.0016,0),EYD,g_,22);ball('es',.00062,(-a*.0011,-.0041,.0016),SPK,p,8);s.sp=getattr(s,'sp',[])+[next(q for q in p.children if q.name.startswith('es'))]
            lids=[]
            for w_ in(0,1):
                l=empty('ld',(0,0,0),p);r_=.00485-.0001*w_;grid('lm',lambda u,v:(r_*math.cos(pi*u)*1.03,r_*math.sin(pi*u)*math.cos(pi*v),r_*math.sin(pi*u)*math.sin(pi*v)),24,16,SKN,l);tube('lr',[(r_*1.02*math.cos(pi*k/10),-r_*1.0*math.sin(pi*k/10)*1.0,0) for k in range(11)],.00058,mat('lidr','#22160a',.6),l);lids.append(l)
            s.ey.append((g_,lids,a))
        s.pose()
    def pose(s,at=(0,0,0),rz=0,ext=.35,yaw=0,nod=0,roll=0,lid=1,jaw=0,look=(0,0),breath=0,lift=0,sq=0,lidb=None):   # ext 0 in .. 1 neck out; yaw + = to our right, nod + = down; lid 0 open, .5 deadpan, 1 shut
        s.e.location=at;s.e.rotation_euler=(0,0,rz);s.b.scale=(1+.008*breath,1+.005*breath,1+.014*breath)
        base=V((0,-.060,.031));tip=V((math.sin(yaw*.55)*.045*(.3+ext),-.083-.042*ext,.0365+.020*ext+lift));s.hd.location=tip;s.hd.rotation_euler=(nod,roll,yaw);R=s.hd.rotation_euler.to_matrix();back=tip+R@V((0,.0145,-.001));d2=(R@V((0,1,0)));nu,nv=37,27;c=[]
        for j in range(nv):
            v=j/(nv-1);p0,p1,p2,p3=base+V((0,.02,0)),base+V((0,-.016-.01*ext,0)),back+d2*(.012+.012*ext),back+V((0,0,0));q=p0*(1-v)**3+p1*3*(1-v)**2*v+p2*3*(1-v)*v*v+p3*v**3;r_=(.0190*(1-v)**1.2+.0124*(1-(1-v)**1.2))*(1+.035*math.sin(v*pi*11)*(1-abs(2*v-1)**3))
            for i in range(nu):a=2*pi*i/(nu-1);c+=[q.x+r_*math.cos(a)*1.05,q.y,q.z+r_*math.sin(a)*.95]
        s.nk.data.vertices.foreach_set('co',c);s.nk.data.update();s.jw.rotation_euler=(.55*jaw,0,0)
        for i,(g_,L,a) in enumerate(s.ey):
            l=(lid if not isinstance(lid,tuple) else lid[i]);g_.rotation_euler=(-.35*look[1],0,.45*look[0]);e_=math.radians(62-118*l);L[0].rotation_euler=(-e_,0,0);e2=math.radians(-60+6*l) if lidb is None else math.radians(-60+60*lidb);L[1].rotation_euler=(pi-e2,0,0);s.sp[i].scale=(1 if l<.62 else .01,)*3
def capm(parent,c,c2,cp,tag):   # a knitted nightcap with a bobble
    e=empty('cap'+tag,(0,.0078,-.0012),parent);e.rotation_euler=(-.30,0,0);m,mb=knitm('kc'+tag,c=c),knitm('kb'+tag,c=c2);P=[V(p) for p in((0,.004,.0030),(0,.005,.0120),(.001,.0075,.0220),(.006,.0105,.0300),(.0165,.0125,.0330),(.0265,.0125,.0270),(.0315,.0115,.0160))];R_=[.0148,.0143,.0118,.0088,.0062,.0044,.0030]
    CS=CubicSpline(np.linspace(0,1,7),np.array([tuple(p) for p in P]));CR=CubicSpline(np.linspace(0,1,7),R_)
    def f(u,v):
        p=CS(v);t=CS(v,1);t/=np.linalg.norm(t);s_=np.cross(t,(0,1,0.));s_/=np.linalg.norm(s_)+1e-9;n_=np.cross(s_,t);a=2*pi*u;r=float(CR(v));return tuple(p+s_*r*math.cos(a)*1.0+n_*r*math.sin(a)*1.05)
    kuv(grid('cp',f,40,40,m,e),2.5,2.6)
    def br(u,v):a=2*pi*u;b=2*pi*v;return((.0150+.0032*math.cos(b))*math.cos(a),.004+(.0156+.0032*math.cos(b))*math.sin(a),.0038+.0046*math.sin(b)+.0012*math.sin(a))
    kuv(grid('cb',br,64,14,mb,e),3,.6);q=P[-1]+V((.001,-.0005,-.005));ball('pb',.0052,tuple(q),mat('pbm'+tag,cp,.95),e,16);fur('pf',[(tuple(q),(.0062,)*3)],900,.0042,lambda p:tuple((p-np.array(q))/np.linalg.norm(p-np.array(q))),mat('pbm'+tag,cp,.95),e,2,.95,.0003,.15,None,.00022,0);return e
CL=Clive();CAP=capm(CL.hd,'#e8203a','#fff4e0','#ffffff','A')
