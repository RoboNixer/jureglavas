import time;T0=time.time()
exec(open('settest.py').read())
S.view_settings.exposure=.55
print('built',time.time()-T0)
box('fl',(6,4,.02),(0,0,-.01),mat('fl','#c9a06a',.5),A,0);box('w',(6,.02,3),(0,.8,1.5),mat('wl','#1d5a48' if 'port' in sys.argv[1] else '#4aa79a',.8),A,0)
world('#c8d4f0',.5);fill(FL,(-1.2,-2.4,1.8),(0,0,.2),45,.8,'#fff0dc');fill(F2,(1.5,-1.2,1.2),(0,0,.2),15,.5,'#dfe8ff');fill(F3,(0,0,1),(0,0,0),0,1,'#ffffff');day(0,'#ffffff',(0,0,0),0,40)
V_={'end':(dict(y=0,nyaw=-.42,hyaw=-.78,head=.02,roll=.36,fat=.5,ear=.16,tong=.8,look=(-.05,0),lid=.1),(.20,-2.2,.42),(.18,0,.27)),'perk':(dict(y=0,nyaw=-.30,hyaw=-.55,head=-.06,fat=1,ear=.5,lid=.05),(.30,-2.2,.42),(.18,0,.27)),'trot':(dict(y=0,gait=.3,ear=.3,earsw=-.35,tong=.6),(.05,-2.2,.40),(.1,0,.22)),'port':(dict(y=0,nyaw=-.35,hyaw=-.55,head=-.12,fat=0,lid=.30,ear=.35,look=(.1,.15)),(.50,-1.35,.38),(.315,0,.335)),'walk':(dict(y=0,gait=.13,ear=.1),(0,-2.2,.40),(.05,0,.22)),'walk2':(dict(y=0,gait=.38,fat=1),(0,-2.2,.40),(.05,0,.22)),'eat':(dict(y=0,neck=1.15,head=.35,fat=.5),(.3,-2.0,.5),(.05,0,.2)),'sit':(dict(y=0,sit=1,head=-.2),(-.3,-2.0,.5),(.05,0,.25)),'face':(dict(y=0,nyaw=-.55,hyaw=-.75,head=.0,fat=1,lid=.25),(.45,-1.15,.42),(.28,0,.32)),'away':(dict(y=0,nyaw=.3,hyaw=.5,look=(-.6,0),lid=.3),(.45,-1.15,.42),(.28,0,.32))}
for k in sys.argv[1].split(','):
    kw,c,t=V_[k];norman(**kw);look(c,t,50,None,8);T1=time.time();cam.lens=(95 if k=='port' else 50);shoot(f'd_{k}.jpg',*((440,600) if k=='port' else (540,540)),8);print(k,time.time()-T1)
