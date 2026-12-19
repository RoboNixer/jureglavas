import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
A=dict(kind="classpet",mode="night",cut=0,capY=1462,cy=960,ang=[-5,1,4,0],k="CHRISTMAS HOLIDAYS",time="DAY 4 · 21:00",
 mood=dict(y=[[0,'nerv'],[2.6,'dead']],k=[[0,'wow'],[3.2,'sideR']]),look=[[0,0],[1.8,1],[3.4,-1]],waveAt=3.0,
 say=[dict(t="He's got a crown?! 👑",at=3.1,x=330,y=330,tail="r",fs=50)],
 focus=[[0,560,1000,1.55],[1.6,560,980,1.3],[3.6,620,960,1.02],[5.2,620,960,1.0]])
X(t0=0,**A)
b=L['h2']['t0']-.3
X(t0=b,kind="thread",cap=0,atm="frost",snow=1,group=dict(name="Class 2B Parents 🎄",sub="Mrs Novak, Ana, Tom, You +21",av="🍎"),k="THE CLASS CHAT",time='Friday. <em>“On my way!”</em>',ang=[-8,6,3,2],
 msgs=[dict(date="Friday",at=-1),dict(who="Mrs Novak",col="#d6336c",text="Last day! 🎄 Kovač family, please take Nibbles home today 🐹",at=-1,tm="14:30"),dict(me=1,text="On my way! 👍",at=.5,typ=0,tm="15:02"),
  dict(date="Monday",at=1.6),dict(who="Mrs Novak",col="#d6336c",img=dict(kind='nib',v='desk'),text="He's taken my desk. 🐹",at=1.9,tm="08:40")])
c=L['h3']['t0']-.3
X(t0=c,kind="thread",cut=0,cap=0,atm="frost",snow=1,group=dict(name="Class 2B Parents 🎄",sub="Mrs Novak, Ana, Tom, You +21",av="🍎"),k="DAY 4",time='He cancelled <em>homework.</em>',ang=[3,2,-4,1],zoomAt=3.0,zoomK=.035,
 msgs=[dict(date="Friday",at=-1),dict(who="Mrs Novak",col="#d6336c",text="Last day! 🎄 Kovač family, please take Nibbles home today 🐹",at=-1,tm="14:30"),dict(me=1,text="On my way! 👍",at=-1,typ=0,tm="15:02"),
  dict(date="Monday",at=-1),dict(who="Mrs Novak",col="#d6336c",img=dict(kind='nib',v='desk'),text="He's taken my desk. 🐹",at=-1,tm="08:40"),
  dict(date="Tuesday",at=.2),dict(who="Mrs Novak",col="#d6336c",img=dict(kind='nib',v='board'),text="He's cancelled homework. The kids voted for him 🙃",at=.5,tm="09:15",rx="😂 23",rxAt=1.6),
  dict(who="Ana",col="#1c7ed6",text="Honestly? Best teacher this year 😂",at=2.0,tm="09:16"),dict(who="Mrs Novak",col="#d6336c",text='<span class="mn">@You</span> 🙃',at=2.9,tm="09:16")])
d=L['s1']['t0']-.3
X(t0=d,kind="chat",cap=0,school=1,clock="16:20",day="NEXT TIME",ang=[18,10,6,6],head=dict(k="HANDS FULL? NO ALARM TO SET",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Friday at 3, remind me: pick up Nibbles from class 2B 🐹",at=.6,tm="16:20"),dict(me=0,text="Got it! ✅ Fri · 15:00<br>🐹 Pick up Nibbles from class 2B",at=3.4,tm="16:20")])
e=L['s2']['t0']-.3;f=L['s3']['t0']-.3;E=f-e
X(t0=e,kind="classpet",mode="day",capY=1462,cy=960,ang=[4,1,-3,0],k="FRIDAY",time="15:00",walkAt=.6,liftAt=1.7,hopAt=[1.9],stampOut=2.3,
 mood=dict(y=[[0,'cheese']],k=[[0,'wow'],[1.9,'cheese']]),pings=[dict(time="15:00",t="🐹 Pick up Nibbles from class 2B",at=.05,out=1.9,y=560)],
 focus=[[0,540,1000,1.12],[E,480,1000,1.05]])
g=L['cta']['t0']-.3;G=g-f
X(t0=f,kind="classpet",mode="day",capY=1462,cy=960,ang=[-4,1,3,0],board="Happy holidays, 2B!",board2="HOMEWORK: p. 12 ✏️",boardAt=2.2,hop=1,hopFrom=.3,
 mood=dict(y=[[0,'cheese'],[2.4,'sideR']],k=[[0,'cheese']]),k="WITH Memopai",time="PICKED UP ✓",stampOut=1.6,
 say=[dict(t="He's ours till January! 🐹",at=.6,out=2.3,x=330,y=330,tail="r",fs=50)],
 focus=[[0,420,1050,1.25],[G,520,980,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. He kept the crown. 👑",psAt=2.0)
X(**dict(A,t0=2000,say=[],focus=[[0,560,900,1.0]]))
json.dump(dict(cover=dict(k="CHRISTMAS HOLIDAYS · DAY 4",h="You forgot the class hamster.<br>Now he's the <em>teacher.</em>",size=84,y=290,t=2000.9,shade=1,shadeCol='14,18,52'),
 caps={'h1':"You forgot the class hamster.\n*Now he's the teacher.*",'s2':"Friday, 15:00. *Ping.*\nYou go and get him.",'s3':"Same classroom.\n*Homework's back.*",'cta':"Say it once.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
