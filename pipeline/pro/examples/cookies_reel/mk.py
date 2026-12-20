import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
KP=[[0,118,742,.5],[2.6,160,830,.5],[5.0,205,918,.5],[7.6,250,1006,.5]]
b=D('h3',.3)
X(t0=0,kind="santaplate",cut=0,capY=1462,cy=960,md="dawn",k="CHRISTMAS MORNING",time="06:58",clock=[[0,'06:58'],[5,'06:59']],
 you=dict(x=640,y=1290,s=.62,pose='eat'),kid=dict(path=KP),eat=[1.2,3.6,6.3],milk=[1,0,4.4,2.2],left=1,leftY=470,
 say=[dict(t="Did Santa come?! 🎅",at=4.4,out=b-.2,x=190,y=560,tail="l",fs=46)],
 mood=dict(y=[[0,'nerv'],[4.4,'sideL']],k=[[0,'wow']]),ang=[-4,1,3,0],
 focus=[[0,640,930,1.75],[1.6,620,930,1.5],[3.4,470,900,1.08],[b,470,930,1.14]])
c=D('s1',.3);m=c-b
X(t0=b,kind="santaplate",capY=1462,cy=960,md="night",k="LAST NIGHT · XMAS EVE",time="23:47",leaves=[[0,"23:47","LAST NIGHT · XMAS EVE"],[2.0,"01:30","STILL ASLEEP"]],
 clock=[[0,'23:47'],[2.0,'01:30']],sofa=1,zzz=1,you=dict(x=560,y=1250,s=.6,pose='sleep'),sam=dict(x=340,y=1250,s=.6,pose='sleep'),
 ang=[5,2,-3,0],focus=[[0,820,1040,1.5],[1.4,640,980,1.18],[m,560,980,1.1]])
T1="Christmas Eve at 23:30, remind me and Sam: eat Santa's cookies 🍪🥕"
MS=dict(me=1,text=T1,at=.4,tm="20:14")
d2=round(c+2.5,3)
X(t0=c,kind="chat",knit=1,cap=0,leak=1,clock="20:14",day="THIS YEAR · SUN 20 DEC",ang=[18,10,6,6],head=dict(k="ONE TEXT · TWO PHONES",h="Tell Memopai.",s="type it like you'd text a friend",at=.1),
 msgs=[MS,dict(me=0,text="Got it! ✅<br>Thu 24 Dec · 23:30<br>👤 You + Sam 🍪🥕",at=1.7,tm="20:14")])
f=D('s2',.3)
X(t0=d2,kind="thread",cap=0,dk=1,atm="hearth",group=dict(name="Memopai",sub="reminder friend",av="🔔"),
  k="SAM’S PHONE",time="Sam taps <em>Accept.</em> Once.",ang=[7,6,-2,2],roll=[1.5,0],
  msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Sam 👋 Your partner asked me to remind you:",rem="🍪 Santa's cookies · 24 Dec · 23:30",tapAt=1.0),at=.15,tm="20:14",typ=0)])
g=D('s3',.3);q=g-f
X(t0=f,kind="santaplate",capY=1462,cy=960,md="night",k="CHRISTMAS EVE",time="23:30",stampOut=.2,clock=[[0,'23:30']],
 you=dict(x=650,y=1290,s=.62,pose='eat'),sam=dict(x=420,y=1290,s=.62,pose='carrot'),eat=[1.6,2.4,3.1],milk=[1,0,1.8,1.6],biteAt=3.4,
 pings=[dict(time="23:30",t="🍪 Santa's cookies! · you + Sam",at=.15,out=1.9,y=300)],
 mood=dict(y=[[0,'wow'],[1.5,'cheese']],p=[[0,'wow'],[1.5,'cheese']]),ang=[-3,1,3,0],focus=[[0,560,900,1.28],[q,580,960,1.14]])
e=D('cta',.4)
X(t0=g,kind="santaplate",capY=1462,cy=960,md="warm",k="CHRISTMAS MORNING",time="06:58",clock=[[0,'06:58']],empty=1,px=3000,
 kid=dict(x=560,y=1330,s=.6,pose='plate',hop=[.2,9]),you=dict(x=300,y=1094,s=.56,pose='mug'),
 say=[dict(t="He ate them ALL! 🎅",at=.5,out=e-g,x=430,y=520,tail="l",fs=50)],
 mood=dict(y=[[0,'cheese']],k=[[0,'cheese']]),ang=[4,1,-4,0],focus=[[0,560,880,1.35],[1.3,480,940,1.1]])
X(t0=e,kind="end",leak=1,ps="P.S. The carrot was Sam. 🥕",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="santaplate",cy=960,md="dawn",clock=[[0,'06:58']],you=dict(x=640,y=1290,s=.62,pose='eat'),kid=dict(x=300,y=1094,s=.5),eat=[2000.2],mood=dict(y=[[0,'nerv']],k=[[0,'wow']]),ang=[0,0,0,0],focus=[[0,480,940,1.02]])
json.dump(dict(theme="felt",cover=dict(k="CHRISTMAS MORNING · 06:58",h="You forgot<br>Santa’s cookies.<br><em>Your kid’s on the stairs.</em>",size=92,y=262,t=2000.9),
 caps=dict(h1="You forgot Santa’s cookies.\n*Your kid’s on the stairs.*",h2="3 cookies + a carrot.\n*9 seconds.*",h3="“Before bed,” you said.\n*Then: the sofa.*",s2="23:30: it pings you both.\n*Sam takes the carrot.*",s3="Crumbs. A bitten carrot.\n*One very happy kid.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
