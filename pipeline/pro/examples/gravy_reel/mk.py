import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Christmas dinner 🎄",sub="Mum, Gran, Grandad, you",av="🦃")
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="gravy",mode="ket",cut=0,capY=1462,cy=960,ang=[-5,2,4,0],k="IF YOU FORGET",time="FRI 25 DEC · 14:00",tilt=[1.0,6],
 mood=dict(g=[[0,'sideR'],[1.6,'dead']],y=[[0,'cheese'],[2.0,'nerv']]),say=[dict(t="It's... ketchup, love. 😐",at=2.2,x=150,y=560,tail="l",fs=50)],
 focus=[[0,330,1060,1.34],[1.4,360,1060,1.28],[2.6,540,1040,1.0],[b,540,1030,1.04]])
X(t0=0,**A)
m0=[dict(date="Monday 21 Dec",at=-1),dict(text="Mum: Who's on gravy? 🦃",at=-1,tm="18:02"),
 dict(me=1,text="Me! I'll grab it tomorrow 👍",at=.35,typ=0,tm="18:03"),dict(text="Gran: Lovely ❤️",at=.95,typ=0,tm="18:04"),
 dict(date="Christmas Day",at=1.6),dict(text="Mum: Where's the gravy? 😬",at=2.1,typ=0,tm="13:58")]
X(t0=b,kind="thread",cap=0,atm="hearth",group=G,k="FAMILY CHAT",time='Monday: <em>“tomorrow.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(me=1,text="It's cranberry gravy 🙃",at=.2,typ=0,tm="13:59"),
 dict(img=dict(kind='gravy'),text="Gran: That's ketchup, love.",at=.85,typ=0,tm="14:00"),
 dict(text="Grandad: I like it 🍅",at=1.9,typ=0,tm="14:00",rx="😂 3",rxAt=2.4)]
X(t0=c,kind="thread",cut=0,cap=0,atm="hearth",group=G,k="14:00",time='The turkey <em>is red.</em>',ang=[3,2,-4,1],zoomAt=1.9,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,clock="16:05",day="⏪ TODAY · WED 23 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 10, remind me: buy the gravy 🦃",at=.6,tm="16:05"),dict(me=0,text="Got it! ✅<br>Thu 24 Dec · 10:00<br>🦃 Buy the gravy",at=2.6,tm="16:05")])
X(t0=e,kind="lock",date="Thursday, 24 December",time="10:00",gap=1.5,capY=1462,items=[["🦃","#25d366","WhatsApp · Memopai","Buy the gravy 🦃","10:00"]],
 tag="YOU BOUGHT IT ✓",tagAt=2.0,tagCol="#0f8f80",tagY=1345,tagX=230)
P=dict(kind="gravy",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="FRI 25 DEC · 14:00 ✓",stampOut=1.6,tilt=[.4,8],
 mood=dict(g=[[0,'cheese']],y=[[0,'cheese'],[1.4,'sideL']]),say=[dict(t="Now THAT'S gravy. 😌",at=1.5,x=150,y=560,tail="l",fs=50)],
 focus=[[0,420,1060,1.2],[g-f,540,1030,1.0]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. Grandad still asked for ketchup. 🍅",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,mood=dict(g=[[0,'dead']],y=[[0,'nerv']]),focus=[[0,540,1060,1.1]]))
json.dump(dict(theme="menu",cover=dict(k="YOU FORGOT THE GRAVY",h="So you told Gran:<br><em>“It's cranberry gravy.”</em>",size=84,y=250,t=2000.6),
 caps={'h1':"You forgot the gravy.\n*“It's cranberry gravy.”*",'m2':"Thursday 10:00. *Ping.*\nYou buy the gravy.",'r1':"Same table. Same Gran.\n*Real gravy.*",'cta':"Got one job this Christmas?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
