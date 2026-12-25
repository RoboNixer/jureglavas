import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Sunday FC ⚽",sub="Coach, Ana, Jamie, you",av="⚽")
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="kitpitch",mode="jump",cut=0,capY=1462,cy=960,ang=[-6,2,5,0],k="IF YOU FORGET",time="TOMORROW · 10:45",cardAt=2.4,
 mood=dict(y=[[0,'nerv']],c=[[0,'dead']],a=[[0,'sideL'],[2.6,'sideR']],r=[[0,'dead']]),
 say=[dict(t="Smile for the team photo. 😐",at=1.2,x=250,y=560,tail="r",fs=42)],
 focus=[[0,430,1000,1.42],[1.5,450,1000,1.3],[2.6,330,980,1.25],[3.6,540,980,1.02],[b,540,980,1.04]])
X(t0=0,**A)
m0=[dict(date="Sunday 20 Dec",at=-1),dict(text="Coach: Kit's yours this week 🧺",at=-1,tm="12:40"),
 dict(me=1,text="Washing it tonight 👍",at=.5,typ=0,tm="12:41"),dict(text="Ana: Legend 🙌",at=1.1,typ=0,tm="12:41"),
 dict(date="Tomorrow · Sat 26 Dec",at=1.8),dict(text="Coach: Where's the kit? 👀",at=2.3,typ=0,tm="10:41")]
X(t0=b,kind="thread",cap=0,atm="frost",group=G,k="TEAM CHAT",time='Sunday: <em>“tonight.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(me=1,text="Small problem 🙃",at=.2,typ=0,tm="10:42"),
 dict(img=dict(kind='boot'),text="Ana: Is that SUNDAY'S MUD? 🤢",at=.8,typ=0,tm="10:43"),
 dict(text="Coach: Jumpers on. 🎄",at=2.0,typ=0,tm="10:44",rx="😂 4",rxAt=2.5)]
X(t0=c,kind="thread",cut=0,cap=0,atm="frost",group=G,k="10:44",time='Still <em>in the boot.</em>',ang=[3,2,-4,1],zoomAt=1.9,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,clock="16:05",day="⏪ BACK TO TODAY · FRI 25 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Friday at 7pm, remind me: wash the team kit ⚽",at=.6,tm="16:05"),dict(me=0,text="Got it! ✅<br>Every Friday · 19:00<br>⚽ Wash the team kit<br>First one: tonight",at=2.6,tm="16:05")])
X(t0=e,kind="lock",date="Friday, 25 December",time="19:00",gap=1.5,capY=1462,items=[["⚽","#25d366","WhatsApp · Memopai","Wash the team kit ⚽","19:00"]],
 tag="19:05 · YOU WASH IT ✓",tagAt=2.0,tagCol="#0f8f80",tagY=1345,tagX=200)
P=dict(kind="kitpitch",mode="kit",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="SAT 26 DEC · 10:45 ✓",stampOut=1.8,
 mood=dict(y=[[0,'cheese']],c=[[0,'cheese']],a=[[0,'cheese']],r=[[0,'sideL']]),say=[dict(t="Now THAT'S a team. 😌",at=1.4,x=250,y=560,tail="r",fs=42)],
 focus=[[0,560,1000,1.25],[g-f,540,980,1.02]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. The ref still brought a Christmas card. 🎄",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,cardAt=-5,focus=[[0,520,1010,1.12]]))
json.dump(dict(theme="ref",cover=dict(k="IF YOU FORGET THE TEAM KIT",h="Tomorrow's match:<br><em>Christmas jumpers.</em>",size=88,y=250,t=2000.6),
 caps={'h1':"Forget the team kit...\n*Christmas jumpers.*",'m2':"Every Friday 19:00. *Ping.*\nYou wash the kit.",'r1':"Tomorrow. Same pitch.\n*Clean shirts.*",'cta':"Kit duty every week?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
