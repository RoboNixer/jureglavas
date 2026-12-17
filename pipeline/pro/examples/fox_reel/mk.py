import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
X(t0=0,kind="foxcar",cut=0,capY=1462,cy=985,k="YOUR CAR",time="07:45",ang=[-4,1,5,0],win=[1,1,0,1],dad=-1,cubs=[-1,-1],you="mug",mood=dict(y=[[0,'dead'],[1.3,'sideR'],[2.4,'dead']],d=[[0,'cool']]),
 say=[dict(t="Are we there yet?",at=1.75,x=150,y=520,tail="l",fs=52)],focus=[[0,590,985,1.12],[1.3,560,985,1.0],[1.7,540,985,1.0],[3.2,450,960,1.1]])
a=D('h2',.3)
X(t0=a,kind="foxcar",night=1,capY=1462,cy=985,k="LAST NIGHT",time="22:10",ang=[5,1,-4,0],win=[1,1,0,1],chips=1,dad=2.75,cubs=[3.35,3.6],you="walk",mood=dict(y=[[0,'cheese']],d=[[0,'open'],[3.9,'happy']]),
 say=[dict(t="Just to air it 👍",at=.5,out=2.3,x=330,y=470,tail="r",fs=50)],focus=[[0,540,985,1.0],[2.0,560,985,1.0],[2.8,600,985,1.14],[3.4,540,985,1.06],[4.6,540,985,1.08]])
b=D('h3',.2);bd=D('s1',.25)-b
X(t0=b,kind="subhatch",capY=1462,cy=985,k="ON A SUBMARINE",time="2017",ang=[-5,2,5,0],water=[1180,1075],cubAt=2.55,mood=dict(c=[[0,'dead']],s=[[0,'nerv'],[2.6,'wow']]),src="Reported by The Hindu, 2018",srcAt=.4,srcY=1352,
 say=[dict(t="Are we there yet?",at=2.8,x=470,y=440,tail="l",fs=48)],focus=[[0,540,900,1.12],[1.2,540,985,1.0],[2.4,540,985,1.0],[3.2,540,930,1.08]])
MS=dict(me=1,text="Every night at 10, remind me: car windows 🚗",at=.35,tm="08:02")
c=D('s1',.25);X(t0=c,kind="chat",foxs=1,cap=0,leak=1,clock="08:02",day="TODAY",ang=[18,10,6,6],head=dict(k="TEXT MEMOPAI",h="Say it once.",s="it’s just a WhatsApp chat, no new app",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="08:02")])
c2=round(c+2.75,3);X(t0=c2,kind="chat",foxs=1,cap=0,clock="08:02",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="EVERY NIGHT, NOT JUST TODAY",h="Got it! ✅",s="it pings you at 10 until you say stop",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Every day · 22:00<br>🚗 Car windows",at=.2,tm="08:02")])
d=D('s2',.3)
X(t0=d,kind="foxcar",night=1,capY=1462,cy=985,k="TONIGHT",time="22:00",ang=[-5,1,4,0],win=[1,0,1.7,.75],you="key",outAt=1.55,mood=dict(y=[[0,'sideL'],[.5,'wow'],[1.5,'cheese']]),
 pings=[dict(time="22:00",t="🚗 Car windows",at=.35,out=1.6,y=470)],say=[dict(t="But we booked!",at=2.5,x=150,y=560,tail="l",fs=54)],focus=[[0,600,985,1.06],[1.5,600,985,1.06],[2.2,540,985,1.0],[3.6,500,985,1.05]])
f=D('s3',.3);e=D('cta',.35)-f;q=round(L['s3']['t0']+1.75-f,2)
X(t0=f,kind="foxcar",leak=1,src="It happens: a fox on a city bus, Ottawa, 2014",srcAt=round(q+1.5,2),srcY=1352,clean=1,capY=1462,cy=985,k="NEXT MORNING",time="07:45",ang=[4,1,-4,0],win=[0,0,0,1],you="drive",stampOut=round(q+.25,2),bus=[[0,-1300],[q-.1,-1300],[q+.95,-70],[e-.5,30],[e+.1,700]],mood=dict(y=[[0,'cheese'],[q+.7,'sideL'],[q+1.4,'wow'],[q+2.2,'cheese']]),
 say=[dict(t="Are we there yet?",at=round(q+1.15,2),x=250,y=330,tail="l",fs=56)],focus=[[0,600,1000,1.14],[1.4,560,985,1.02],[q+.6,540,900,1.0],[q+1.8,480,870,1.07]])
X(t0=D('cta',.35),kind="end",leak=1,ps="Fox review: 1 star. “No snacks.”",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="foxcar",cy=1010,ang=[0,0,0,0],win=[1,1,0,1],dad=-1,cubs=[-1,-1],you="mug",mood=dict(y=[[0,'dead']],d=[[0,'cool']]),focus=[[0,540,900,1.0]])
json.dump(dict(theme="regplate",cover=dict(k="LEFT THE WINDOW OPEN?",h="There’s a fox<br><em>in your car.</em>",size=100,y=290,t=2000.9),caps=dict(h1="There’s a fox in your car.\n*He’s brought the kids.*",h2="You had chips in there.\n*Window open. Just a bit.*",h3="To be fair… someone left\n*a submarine’s hatch open.*",s2="Ten o’clock, it pings.\n*Window up. Sorry, lads.*",s3="The car’s all yours.\n*The foxes got the bus.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'q',q,'e',e)
