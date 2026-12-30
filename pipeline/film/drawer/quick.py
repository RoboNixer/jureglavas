exec(open('set10.py').read())
S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.75
import time
def go(n,f,w=360,h=640,s=5):T=time.time();f();shoot(n,w,h,s);print(n,round(time.time()-T,1),flush=True)
def a(g,cam_):
    def f():use('A');dayA(0);DA.location=(0,yF-.27,DA.location.z);palm(g);look(*cam_)
    return f
def b(l,mode,op=1,bg_='shut',ph=None,c_=((20,-.98,1.90),(20,-.235,.80),38)):
    def f():use('B');kitchen(mode);items(l,bg_,ph);DK.location=(0,-.44*op,ZD);look(*c_,fs=8)
    return f
def c(k,m,g,c_):
    def f():
        use('C');garden(m);props(k)
        if k!='boots':bloom(g)
        look(*c_,fs=5)
    return f
W=((40,-2.6,.95),(40,-.35,.62),62)
J=dict(a0=a(0,((0,-1.75,1.55),(0,-.60,.98),50)),a1=a(1,((0,-3.0,1.55),(0,-.45,1.45),50)),b1=b(1,'day'),b4=b(4,'night'),b0=b(3,'night',0),bo=b(1,'night',1,'open',None,((20,-.62,1.28),(20,-.30,.80),45)),c1=c('soil',0,0,W),c2=c('grow',1,1,W),c3=c('boots',0,0,((40.02,-1.6,.42),(40.02,-.35,.17),50)),c4=c('gran',1,1,((40.42,-1.75,.86),(40.42,-1.0,.60),50)),c5=c('end',1,1,((40,-1.6,.75),(40,-.45,.55),50)))
if __name__=='__main__':
    for k in(sys.argv[1].split(',') if len(sys.argv)>1 else J):go('q_'+k+'.jpg',J[k])
