import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
PL0=[['fern',190,1150,.72,0],['mon',610,1110,.9,1,None,140],['snake',660,1395,.62,0],['pothos',250,955,.5,0]]
MA=dict(y=[[0,'nerv'],[1.95,'sideR'],[2.7,'dead']],p=[[0,'wow'],[2.5,'dead']])
A=dict(kind="plantflat",cut=0,capY=1462,cy=960,ang=[-5,1,4,0],plants=PL0,life=[0,0,0,1],door=[1,1,0,1],sis=dict(x=795,y=700,at=-1),yx=300,yy=700,hold='spray',hx=410,hy=1000,mistAt=[0,1.85],mood=MA,
 say=[dict(t="Why are my plants… sticky? 🤨",at=1.95,x=150,y=330,tail="r",fs=50)],focus=[[0,540,980,1.0],[1.8,540,960,1.06],[3.9,560,940,1.14]])
X(t0=0,**A)
a=L['h2']['t0']-.3
X(t0=a,kind="thread",cap=0,atm="sunday",group=dict(name="Mia 🌴",sub="online",av="🌴"),k="YOUR CHAT WITH MIA",time='Same photo. <em>Five times.</em>',ang=[-8,6,3,2],zoomAt=2.1,zoomK=.035,
 msgs=[dict(date="Monday",at=-1),dict(text="How are my babies? 🥺🌿",at=-1,tm="09:12"),dict(me=1,img=dict(kind='plants'),text="Thriving! 💚",at=-1,tm="21:40"),dict(date="Friday",at=.45),dict(me=1,img=dict(kind='plants'),text="Thriving! 💚",at=.75,tm="21:52"),dict(text="Same photo. The cat hasn’t moved in five days 🤨",at=1.95,tm="21:53",rx="😂 1",rxAt=2.8),dict(me=1,text="Watering them after work 👍",at=3.0,typ=0,tm="21:53")])
c=L['s1']['t0']-.3
X(t0=c,kind="chat",cap=0,clock="10:15",day="MIA'S PHONE",ang=[18,10,6,6],head=dict(k="NEXT HOLIDAY · MIA’S PHONE",h="She asks Memopai.",s="a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every day at 6, remind Alex: water my plants 🌿",at=.5,tm="10:15"),dict(me=0,text="Got it! ✅ I’ll ask Alex to accept.<br>Every day · 18:00 🌿",at=3.4,tm="10:15")])
d=L['s2']['t0']-.2
X(t0=d,kind="thread",cap=0,dk=1,atm="sunday",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="YOUR PHONE",time='Tap <em>Accept.</em> Once.',ang=[7,6,-2,2],roll=[1.5,0],
 msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Alex 👋 Mia asked me to remind you:",rem="🌿 Water Mia’s plants · every day · 18:00",tapAt=1.7),at=.25,tm="10:16",typ=0)])
e=round(L['s2']['t0']+2.9,3);f=L['s3']['t0']-.3;D=f-e
PL1=[['fern',190,1150,.72,0],['mon',610,1110,.9,0,None,140],['snake',660,1395,.62,0],['pothos',250,955,.5,0]]
X(t0=e,kind="plantflat",capY=1462,cy=960,ang=[4,1,-3,0],plants=PL1,life=[.12,1,0,D],door=[0,0,0,1],yx=300,yy=700,hold='water',hx=430,hy=1060,mood=dict(y=[[0,'cheese']]),
 k="EVERY DAY",time="MON 18:00",leaves=[[0,'MON 18:00'],[.45,'TUE 18:00'],[.9,'WED 18:00'],[1.35,'THU 18:00'],[1.8,'FRI 18:00']],
 pings=[dict(time="18:00",t="🌿 Water Mia’s plants",at=.05,out=1.1,y=560)],focus=[[0,560,980,1.08],[D,560,960,1.0]])
PL2=[['fern',170,1150,1.0,0],['mon',610,1110,1.05,0,None,120],['snake',680,1395,.9,0],['pothos',250,955,.75,0],['mon',90,1420,1.1,0]]
g=L['cta']['t0']-.3;G=g-f
X(t0=f,kind="plantflat",capY=1462,cy=960,ang=[-4,1,3,0],plants=PL2,life=[1.75,1.75,0,1],door=[0,1,.15,.6],sis=dict(x=795,y=700,at=.35,x0=1000),yx=330,yy=700,hold='water',hx=470,hy=1060,
 hide=dict(x=320,y=1500,s=.95,at=2.9),cat=dict(x=610,y=1105,at=3.7,s=.5),mood=dict(y=[[0,'cheese'],[3.0,'cheese']],p=[[0,'sideL'],[1.6,'sideR'],[3.2,'wow'],[4.2,'cheese']]),
 k="WITH Memopai",time="ONE WEEK LATER",stampOut=1.2,
 say=[dict(t="Alex? 👀",at=1.1,out=2.95,x=520,y=330,tail="r",fs=56),dict(t="In here! 🌿",at=3.25,x=170,y=330,tail="l",fs=60)],
 focus=[[0,560,960,1.0],[2.6,600,960,1.06],[3.1,460,980,1.12],[G,470,980,1.16]])
X(t0=g,kind="end",leak=1,ps="P.S. The cat lives in there now. 🐈",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(A);cv.update(t0=2000,t1=2010,say=[],mistAt=[0,99],focus=[[0,545,880,1.0]])
X(**cv)
json.dump(dict(cover=dict(k="YOUR SISTER’S BACK FROM HOLIDAY",h="You’re painting<br>her plants <em>green.</em>",size=92,y=290,t=2000.9),
 caps=dict(h1="Your sister’s back from holiday.\n*You’re painting her plants.*",h2="All week: the same photo.\n*“After work.”*",s3="Same door. One week later.\n*She can’t find you.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
