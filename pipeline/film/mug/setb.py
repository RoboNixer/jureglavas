# ================================================================== B: the breakfast table
CB=setcol('B');B=empty('B_',(20,0,0));WY=.62
def clothtop(p,x0,x1,y0,y1):o=box('ct',(x1-x0,y1-y0,.012),((x0+x1)/2,(y0+y1)/2,-.006),GING,p,.005);return o
clothtop(B,-.9,.9,-.62,.42)
def skirt(u,v):x=-.9+1.8*u;return(x,-.62-.012*math.sin(x*34)-.02*v,-.008-.45*v)
grid('sk',skirt,120,8,GING,B)
wp=boxm('wp','wallp.png',None,.42,.42,.95);q=box('wall',(5,.02,3.4),(0,WY+.01,.55),wp,B,0);box('flr',(5,4,.02),(0,-1,-.77),wood_('flo','#c98f58',1.2,.5,.2),B,0)
box('rail',(5,.022,.07),(0,WY-.012,.005),TEALM,B,.005);box('pan',(5,.014,.78),(0,WY-.007,-.40),TEALM,B,0)
# shelf above with the family of plates, jars
box('sh',(1.5,.16,.022),(0,WY-.08,.66),TEALM,B,.004)
for s in(-1,1):box('br',(.02,.12,.10),(s*.42,WY-.06,.605),TEALM,B,.004)
def jar(p,x,y,z,r,h,c,lid='#e0182d'):
    lathe('jc',[(0,.004),(r*.93,.004),(r*.93,h*.78),(0,h*.80)],mat('jc'+c,c,.9,bump=.5,scale=120),(x,y,z),p,32);lathe('jg',spl([(0,0),(r,0),(r,h*.9),(r*.86,h)],3),GLS,(x,y,z),p,40);lathe('jl',spl([(0,h*1.10),(r*.9,h*1.10),(r*.93,h*1.07),(r*.93,h*.95)],3),mat('jl'+lid,lid,.25,coat=.8),(x,y,z),p,40)
GLS=glassm('gls','#f4fcfa',.9,.03)
jar(B,-.33,WY-.08,.671,.045,.13,'#f6e2b0');jar(B,-.21,WY-.085,.671,.045,.13,'#8a4a22');jar(B,.30,WY-.08,.671,.05,.15,'#f0b030')
for i in range(3):
    o=lathe('pt',spl([(0,0),(.05,.002),(.085,.012),(.09,.016),(.082,.014),(.05,.007),(0,.006)],3),(CREAM,RED,CREAM)[i],(-.02+i*.085,WY-.045+.01*i,.765),B,48);o.rotation_euler=(1.42,0,0)
# a chair back on his side
for z in(.05,.16,.27):box('cb',(.03,.36,.05),(.62,.06,z-.02),RED if 0 else TEALM,B,.01)
for y in(-.12,.24):box('cp',(.035,.035,1.0),(.62,y,-.15),TEALM,B,.008)
# --- seasons at the back of the table
DR={k:empty('dr_'+k,(20+.0,0,0)) for k in('jan','apr','jul','oct','dec')}
def tul(e,x,y,h,c,sd):
    global B;k=B;B=e
    try:tulip(x,y,h,c,sd)
    finally:B=k
e=DR['apr'];vz=lathe('vz',spl([(0,0),(.034,0),(.042,.02),(.044,.06),(.034,.10),(.030,.115),(.034,.125),(.030,.123),(.027,.11),(.03,.05),(0,.01)],4),mat('vzm','#2f86e0',.2,coat=.8),(.24,.22,0),e,48)
for i,(a,h_,c) in enumerate(((0,.25,'#ffcf1e'),(1.1,.22,'#ff7fb0'),(2.3,.27,'#ffcf1e'),(3.5,.21,'#ff6a3a'),(4.7,.24,'#ff7fb0'),(5.5,.28,'#ffcf1e'))):tul(e,.24+.018*math.cos(a),.22+.018*math.sin(a),h_,c,i+2)
e=DR['jul'];lathe('bw',spl([(0,0),(.04,0),(.045,.008),(.085,.05),(.105,.075),(.100,.076),(.045,.014),(0,.012)],4),mat('bwm','#2f86e0',.2,coat=.8),(.24,.20,0),e,48);LEM=mat('lem','#ffd81a',.35,coat=.2,bump=.25,scale=260)
def lemon(p,loc,rot,k=1):o=ball('le',1,loc,LEM,p,32,lambda d:(d[0]*.029*k,d[1]*.029*k,(d[2]*.033+.011*math.copysign(abs(d[2])**9,d[2]))*k));o.rotation_euler=rot;return o
for loc,rot in(((.215,.18,.060),(1.3,.2,.4)),((.27,.19,.062),(1.4,.0,1.9)),((.24,.235,.064),(1.2,.5,3)),((.24,.19,.100),(1.4,.3,.9)),((.115,.14,.029),(1.5,0,.7))):lemon(e,loc,rot)
e=DR['oct'];PUO=mat('puo','#ff7a14',.4,coat=.3,sss=.05)
def pumpk(p,loc,s,m):
    o=grid('pu',lambda u,v:(lambda a,b,g:(math.sin(b)**.8*(.8+.2*g)*math.cos(a),math.sin(b)**.8*(.8+.2*g)*math.sin(a),.62*math.cos(b)-.16*math.exp(-(math.sin(b)/.33)**2)*(1 if v<.5 else -1)))(2*pi*u,pi*v,abs(math.cos(5*2*pi*u))**.5),120,32,m,p);o.location=V(loc)+V((0,0,.56*s));o.scale=(s,)*3;tube('ps',[(0,0,.40),(.03,0,.62),(.14,.02,.80)],.085,mat('pst','#6a7a3a',.8),o,rad=[1.3,.9,1.0])
pumpk(e,(.25,.20,0),.105,PUO);pumpk(e,(.10,.26,0),.055,mat('puy','#ffc23a',.4,coat=.3))
for i,(x,y,a) in enumerate(((-.17,.10,.4),(.15,.06,2.2),(-.25,.24,4),(.33,.02,1))):
    p_=[(.045*q*math.cos(b),.045*q*math.sin(b),.004+.010*abs(math.cos(b*2.5))) for b,q in((j*2*pi/14,(1,.55)[j%2]*(1 if j<8 else .85)) for j in range(14))];o=mesh('lf',p_,[tuple(range(14))],mat('olf%d'%(i%3),('#e0481c','#f0a020','#b8501c')[i%3],.7),e,False);o.location=(x,y,0);o.rotation_euler=(0,0,a)
def twig(p,loc,rz,L_=.26,n=900,seed=1):
    g_=np.random.default_rng(seed);e=empty('tw',loc,p);e.rotation_euler=(0,0,rz);tube('tb',[(0,0,.012),(L_*.5,.01,.018),(L_,0,.014)],.0035,mat('twb','#6a4a2c',.9),e);X=[]
    for br in((0,0,L_,0),(L_*.25,0,L_*.55,.7),(L_*.35,0,L_*.5,-.7),(L_*.55,0,L_*.38,.6),(L_*.6,0,L_*.32,-.6)):
        x0,y0,l,a=br;m=int(n*l/L_/2);u=g_.random(m)*l;s=g_.choice((-1,1),m);q=.9+g_.normal(size=m)*.12;ln=g_.uniform(.020,.030,m);bx,by=x0+u*math.cos(a),y0+u*math.sin(a);da=a+s*q;z=.016+g_.uniform(-.006,.010,m);X.append(np.stack([np.stack([bx,by,z],1),np.stack([bx+ln*.5*np.cos(da),by+ln*.5*np.sin(da),z+.003],1),np.stack([bx+ln*np.cos(da),by+ln*np.sin(da),z+g_.uniform(-.004,.008,m)],1)],1))
    strandsob(np.concatenate(X),[.0009,.0008,.0003],mat('ned','#2f7a3a',.5,coat=.2),e);return e
e=DR['dec'];twig(e,(.10,.22,0),-.25,.30,1500,1);twig(e,(.34,.30,0),2.9,.28,1400,2);GLD=mat('gold','#f0b030',.18,metal=1)
for x,y,m_,r in((.20,.17,GLD,.032),(.275,.20,RED,.026),(.33,.14,GLD,.022)):
    ball('ba',r,(x,y,r+.004),m_,e,40);lathe('bc',[(0,r*2+.010),(r*.25,r*2+.010),(r*.25,r*1.9)],GLD,(x,y,0),e,20)
cw=mat('cwax','#fff2dc',.5,sss=.4);lathe('cd',spl([(0,0),(.022,0),(.022,.12),(.019,.124),(.006,.119),(0,.119)],3),cw,(.18,.30,.0),e,32);FLM=ball('fm',1,(.18,.30,.142),emi('flame','#ffb040',16),e,20,lambda d:(d[0]*.0055,d[1]*.0055,d[2]*.016+.006*max(0,d[2])**2))
e=DR['jan'];lathe('bj',spl([(0,0),(.05,0),(.054,.008),(.10,.045),(.115,.060),(.110,.061),(.052,.014),(0,.012)],4),mat('bwj','#fff6e2',.2,coat=.8),(.25,.22,0),e,48);ORA=mat('ora','#ff8a14',.45,bump=.3,scale=300)
for x,y,z in((.22,.20,.045),(.285,.205,.045),(.25,.255,.046),(.25,.215,.088)):ball('man',(.032,.032,.027),(x,y,z),ORA,e,32)
def dress(k):
    for q,e in DR.items():tree(e,q==k)
CUPB={k:Cup(k,B,(0,0,0),.35,tag=True) for k in('mug','tea','esp','egg')};SAU={k:saucer(B,(0,0,0),r) for k,r in(('tea',.072),('esp',.055))};BLB=Cup('mug',B,(0,0,0),.35,out=BLU,word='w_yes.png',drink='cof')
SPL=lathe('spl',spl([(0,0),(.013,0),(.0135,.003),(.0095,.0035),(.0095,.003)],1)+spl([(.0125,.004),(.0135,.012),(.0125,.022)],3)+[(.0095,.0225),(.0135,.0228),(.0135,.026),(0,.026)],mat('spool','#1f6fe8',.6,bump=.8,scale=900),(-.034,-.030,0),B,40);SPT=tube('spt',[(-.030,-.0435,.012),(-.02,-.07,.001),(.0,-.086,.0008),(.02,-.082,.0008),(.03,-.10,.0008)],.0005,mat('thb','#1f6fe8',.7),B)
THB=Cup('thm',B,(0,-.06,0),0);THB.mktag(-.15,.0125,.018);SUG=box('sg',(.016,.016,.016),(.034,-.050,.008),mat('sugar','#fffdf6',.9,sss=.2,bump=.25,scale=900),B,.0016);SUG.rotation_euler=(0,0,.5)
def cups(*on):
    for k,c_ in CUPB.items():c_.show(k in on)
    for k,o in SAU.items():o.hide_render=k not in on
    BLB.show('blue' in on);THB.show('thm' in on);SUG.hide_render='thm' not in on
PHB=empty('phb',(0,0,0),B);_pb,SCB=phone(['l0','l1'],PHB);_pb.rotation_euler=(1.25,0,0);_pb.location=(0,0,.0775);box('pst',(.05,.05,.07),(0,.050,.035),CREAM,PHB,.01)
# my mitten and coat sleeve: I put the mug down. origin = the grip
MIT=empty('mit',(0,0,0),B);MUS=knitm('mus',c='#ffb400')
ms_=empty('ms',(0,0,0),MIT)
def mitten_(e,m,mw):kuv(grid('mf',mf,48,32,m,e),4,2.2);kuv(grid('tf',tf,24,18,m,e),2,1.2);kuv(grid('cf',cf,64,12,mw,e),6,1)
mitten_(ms_,MUS,MUS);ms_.scale=(1.05,)*3;tube('slv',[(0,.0,-.105),(0,.01,-.20),(.0,.04,-.34),(0,.08,-.52)],.060,mat('coat','#d8324a',.95,sheen=.6,bump=.5,scale=160),ms_,rad=[.80,.95,1.05,1.1])
# --- Sam and me as shadows on the wall
SHW=[];SMX=mat('smx','#000000',1)
import cv2 as _cv
from PIL import Image as _PI,ImageDraw as _PD,ImageFilter as _PF
src_=open('/home/claude/mm/pipeline/film/hide/sil.py').read();_ns={};exec(src_,_ns);Cv=_ns['Cv']
BARS=[_g[1],_g[4],_g[5]]+_g[11:]
def sam(k=0.,hope=0.,t=0):   # he sits at the right end of the table and watches my tea. k 0 = leans in, 1 = forehead on the table. facing -x, table z=0
    c=Cv(1.7,1.5);b=.012*math.sin(t*2.1);hx=.235-.02*hope+.02*k;hz=.400+.030*hope+b*(1-k)-.265*k;an=.95*k-.12*hope
    def R_(x,z):return(hx+x*math.cos(an)-z*math.sin(an)*-1*-1,hz+z*math.cos(an)+x*math.sin(an)*-1*-1) if 0 else (hx+x*math.cos(an)-z*math.sin(an),hz+x*math.sin(an)+z*math.cos(an))
    el=lambda x,z,r:c.el(*R_(x,z),r,r)
    for x,z,r in((0,.02,.086),(.012,.045,.086),(-.020,-.030,.062),(-.030,-.060,.045),(.015,-.03,.070)):el(x,z,r)
    c.poly(R_(-.078,.022),R_(-.116,-.022),R_(-.070,-.036));c.poly(R_(-.074,-.050),R_(-.090,-.056),R_(-.072,-.068))
    for i,(x,z,r) in enumerate(((-.050,.105,.030),(-.020,.128,.034),(.020,.135,.036),(.058,.118,.036),(.085,.085,.034),(.095,.045,.030),(-.072,.085,.022),(.092,.005,.026))):el(x,z,r)
    c.limb([R_(.035,-.07),R_(.055,-.13)],[.045,.052]);sx,sz=.33-.03*k,.155-.06*k;nx,nz_=R_(.05,-.12);c.limb([(nx,nz_),(sx,sz),(.40,-.05),(.43,-.30)],[.055,.095,.135,.15])
    ex=.14-.05*k;c.limb([(sx,sz-.01),(ex+.06,.03),(ex,.028)],[.056,.045,.036])
    if k<.5:hxn,hzn=R_(-.030,-.095);c.limb([(ex,.03),(hxn-.005,hzn)],[.034,.026]);c.el(hxn-.012,hzn+.012,.030,.026)
    else:c.limb([(ex,.03),(ex-.10,.028)],[.032,.026])
    return c.out(.004)
def me_(w):return _ns['call_'](w)
def shadows(L,d,c=.36):   # L = [(outlines, dx, dz, scale x, scale)] on the wall; d = where the sunlight goes
    global col
    for o in SHW:bpy.data.objects.remove(o,do_unlink=True)
    SHW.clear();c_=col;col=CB
    if L:
        t=c/d.y;of=d*(-t)
        for P,dx,dz,sx,s in L:
            for q in P:m_=bpy.data.meshes.new('ws');m_.from_pydata([(a*sx*s,0,z*s) for a,z in q],[],[tuple(range(len(q)))]);o=link(bpy.data.objects.new('ws',m_),B,SMX);o.location=V((dx,WY,dz))+of;ghost(o);SHW.append(o)
    col=c_
