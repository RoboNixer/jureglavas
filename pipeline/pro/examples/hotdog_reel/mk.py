import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="jobint",cut=0,capY=1462,cy=985,k="JOB INTERVIEW",time="TODAY, 9:00",you='dog',boss='suit',sweat=1,flip=.5,ang=[-4,1,4,0],mood=dict(y=[[0,'nerv'],[3.9,'cheese']],b=[[0,'sideR'],[1.0,'dead'],[4.4,'sideR']]),stampOut=1.85,
 say=[dict(t="Do you work well<br>under pressure?",w='b',d=1.3,at=2.15,out=3.8,x=150,y=470,tail="l",fs=50),dict(t="With mustard.",w='y',d=.9,at=3.85,x=470,y=396,tail="r",fs=56)],focus=[[0,610,950,1.13],[1.1,540,985,1.0],[2.1,540,985,1.0],[3.7,500,960,1.05],[b,560,950,1.07]])
c=D('h3',.25);n=c-b
a1,a2=1.5,2.75
X(t0=b,kind="washer",mode='later',capY=1462,cy=985,k="THE NIGHT BEFORE",time="21:00",ang=[4,1,-4,0],days=[[0,'21:00','THE NIGHT BEFORE'],[a1,'22:30','THE NIGHT BEFORE'],[a2,'23:45','THE NIGHT BEFORE']],knock=[.2,a1+.1,a2+.1],offAt=round(n-.65,2),
 mood=dict(y=[[0,'sideL'],[.5,'cheese'],[a1,'sideL'],[a1+.35,'cheese'],[a2,'dead']],s=[[0,0]]),say=[dict(t="Later 👍",at=.5,out=a1-.1,x=440,y=560,tail="r",fs=54),dict(t="Later 👍",at=a1+.35,out=a2-.1,x=440,y=560,tail="r",fs=54),dict(t="Later 👍",at=a2+.3,out=round(n-.7,2),x=440,y=560,tail="r",fs=54)],
 focus=[[0,480,1000,1.08],[.9,540,985,1.0],[a2,540,985,1.0],[n-.7,540,985,1.02],[n,420,1040,1.18]])
d=D('s1',.25)
X(t0=c,kind="closet",capY=1462,cy=985,k="THIS MORNING",time="7:30",ang=[-4,1,4,0],openAt=round(L['h3']['t0']+.95-c,2),mood=dict(y=[[0,'dead'],[1.3,'sideR'],[1.9,'wow']]),focus=[[0,340,960,1.12],[1.0,540,985,1.0],[1.6,540,985,1.0],[d-c,525,960,1.05]])
T1="In an hour, remind me: hang up my shirt 👔"
MS=dict(me=1,text=T1,at=.5,tm="21:00")
X(t0=d,kind="chat",wash=1,cap=0,leak=1,clock="21:00",day="LAST NIGHT",ang=[18,10,6,6],head=dict(k="REWIND · LAST NIGHT, 21:00",h="Text Memopai.",s="it’s a WhatsApp chat that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="21:00")])
d2=round(d+2.3,3);X(t0=d2,kind="chat",wash=1,cap=0,clock="21:00",day="LAST NIGHT",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="ONE TEXT",h="Got it! ✅",s="now you can forget it",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Today · 22:00<br>👔 Hang up my shirt",at=.2,tm="21:00")])
f=D('s2',.3);g=D('s3',.35);o=round(L['s2']['t0']-f+1.15,2)
X(t0=f,kind="washer",mode='hang',capY=1462,cy=985,k="AN HOUR LATER",time="22:00",ang=[-4,1,4,0],days=[[0,'22:00','AN HOUR LATER']],openAt=o,knock=[.2],mood=dict(y=[[0,'sideL'],[.4,'wow'],[1.0,'cheese']],s=[[0,0],[.5,1]]),pings=[dict(time="22:00",t="👔 Hang up my shirt",at=.25,out=o+.15,y=470)],focus=[[0,540,985,1.04],[o,540,985,1.0],[o+.9,540,960,1.0],[g-f,470,930,1.08]])
e=D('cta',.4);kt=round(L['s3']['t0']+2.5-g,2);k1=round(L['s3']['t1']+.1-g,2)
X(t0=g,kind="jobint",capY=1462,cy=985,k="WITH Memopai",time="TODAY, 9:00",you='shirt',boss='ket',yx=762,flip=.6,cvx=566,hrAt=round(k1+1.2,2),kjAt=kt,ang=[4,1,-4,0],mood=dict(y=[[0,'cheese'],[kt+.2,'sideL'],[kt+1.0,'wow'],[k1+.6,'cheese'],[k1+1.5,'sideL']],b=[[0,'sideR'],[kt,'dead'],[k1+1.6,'sideR']],h=[[0,'cheese']]),stampOut=round(k1-.3,2),
 say=[dict(t="My shirt’s still wet.",w='b',d=1.0,at=k1,out=k1+1.25,x=150,y=400,tail="l",fs=56),dict(t="Same.",w='h',d=.5,at=round(k1+1.55,2),x=440,y=440,tail="l",fs=64)],focus=[[0,822,900,1.5],[kt-.35,815,910,1.46],[kt+.25,500,985,1.0],[k1,540,985,1.0],[k1+.9,420,950,1.12],[k1+1.5,540,985,1.0],[e-g,540,970,1.04]])
X(t0=e,kind="end",leak=1,ps="P.S. You got the job. 🌭",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="jobint",cy=1130,ang=[0,0,0,0],you='dog',boss='suit',sweat=1,mood=dict(y=[[0,'nerv']],b=[[0,'sideR']]),focus=[[0,540,960,1]])
json.dump(dict(theme="visitor",cover=dict(k="JOB INTERVIEW",h="And you’re<br><em>a hot dog.</em>",size=108,y=262,t=2000.9),caps=dict(h1="It’s your job interview.\n*And you’re a hot dog.*",h2="Only shirt? In the wash.\n*“Later.” Three times.*",h3="By morning…\n*one thing was dry.*",s2="An hour later, it pings.\n*You hang it up.*",s3="Same interview. Dry shirt.\n*But your new boss…*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'kt',kt,'k1',k1,'o',o)
