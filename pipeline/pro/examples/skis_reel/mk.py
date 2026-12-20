import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Ski trip 🎿⛷️",sub="Dad, Gran, Ana, You +28",av="🏔️")
DAD="#1d4fb8";GRAN="#b03ad8";ANA="#13a36b"
a=L['h2']['t0']-.3;A_D=a
A=dict(kind="skislope",mode="iron",cut=0,capY=1462,cy=960,ang=[-4,2,4,0],k="FAMILY SKI TRIP",time="SAT · 10:40",yy=1000,
 crew=[['gran',1,.30,.30],['dad',-1,.05,.26],['sis',1,.62,.24],['kid',-1,.55,.3]],
 mood=dict(y=[[0,'nerv'],[2.4,'dead']]),
 say=[dict(t="Nice skis! 😂",at=2.5,x=560,y=600,tail="r",fs=50)],
 focus=[[0,540,930,1.7],[1.6,540,960,1.3],[3.4,540,980,1.02],[A_D,540,980,1.0]])
X(t0=0,**A)
m0=[dict(date="Monday",at=-1),dict(who="Dad",col=DAD,text="Ski hire sells out at Christmas! Book yours by Friday 🎿",at=-1,tm="19:02"),dict(me=1,text="Tonight 👍",at=.5,typ=0,tm="19:05"),
 dict(date="Wednesday",at=1.3),dict(who="Dad",col=DAD,text='<span class="mn">@You</span> booked? 👀',at=1.6,tm="18:11"),dict(me=1,text="Tonight!! 👍",at=2.4,typ=0,tm="23:58"),
 dict(date="Friday",at=2.9),dict(who="Dad",col=DAD,img=dict(kind='skisold'),text="Sold out. 🙃",at=3.1,tm="17:30")]
X(t0=a,kind="thread",cap=0,atm="snowdawn",snow=1,group=G,k="THE FAMILY CHAT",time='You: <em>“tonight.”</em>',ang=[-8,6,3,2],msgs=m0)
c=L['h3']['t0']-.3
m1=[dict(m,at=-1) for m in m0]+[dict(date="Saturday",at=.1),dict(who="Gran",col=GRAN,img=dict(kind='skiphoto'),text="Our Olympic champion 🏅",at=.4,tm="10:41",rx="😂 31",rxAt=1.3),
 dict(who="Ana",col=ANA,text="Is that the chalet's ironing board?? 😭",at=1.7,tm="10:42")]
X(t0=c,kind="thread",cut=0,cap=0,atm="snowdawn",snow=1,group=G,k="SATURDAY",time='Gran posted <em>the photo.</em>',ang=[3,2,-4,1],zoomAt=2.0,zoomK=.035,msgs=m1)
d=L['m1']['t0']-.3
X(t0=d,kind="chat",cap=0,gear=1,clock="19:02",day="THIS TIME · MONDAY, AT HOME",ang=[18,10,6,6],head=dict(k="ALREADY IN WHATSAPP?",h="Type it to Memopai.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tonight at 8, remind me: book my ski hire 🎿",at=.6,tm="19:02"),dict(me=0,text="Got it! ✅ Today · 20:00<br>🎿 Book your ski hire",at=3.0,tm="19:02")])
e=L['m2']['t0']-.3
X(t0=e,kind="lock",date="Monday, 14 December",time="20:00",gap=1.5,capY=1530,items=[["🎿","#25d366","Memopai","Book your ski hire 🎿","20:00"],["😳",DAD,"Ski trip 🎿 · Dad","Wait. Who booked?? 😳","20:04"]],
 tag="SKIS: BOOKED ✓",tagAt=1.2,tagCol="#1f8a5b",tagY=1400,tagX=290)
f=L['r1']['t0']-.3;g=L['cta']['t0']-.3;F=g-f
X(t0=f,kind="skislope",mode="ok",capY=1462,cy=960,ang=[4,1,-3,0],yy=1000,k="WITH Memopai",time="SAT · 10:40 ✓",stampOut=1.6,
 crew=[['dad',-1,.55],['gran',1,.7],['sis',1,.2],['kid',-1,.15]],mood=dict(y=[[0,'cheese']]),
 say=[dict(t="Race you! ⛷️",at=.7,out=2.6,x=480,y=560,tail="r",fs=50)],focus=[[0,540,980,1.15],[F,540,960,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. Dad's still in shock. 😳",psAt=1.8)
X(**dict(A,t0=2000,say=[],focus=[[0,540,1000,1.08]],k=None,time=None))
json.dump(dict(theme="liftpass",cover=dict(k="FAMILY SKI TRIP · SAT 10:40",h="Everyone hired skis.<br>You're on <em>two ironing boards.</em>",size=80,y=290,t=2000.9),
 caps={'h1':"Everyone hired skis.\nYou: *two ironing boards.*",'m2':"20:00. *Ping.*\nYou book. Dad's in shock.",'r1':"Same slope.\n*Real skis.*",'cta':"Say it once.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
