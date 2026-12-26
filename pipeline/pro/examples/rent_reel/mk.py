import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Mr Novak (landlord) 🏠",sub="online",av="🏠")
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="landlord",mode="in",cut=0,capY=1462,cy=960,ang=[-6,2,5,0],k="IF YOU FORGET",time="SAT 2 JAN · 08:15",
 mood=dict(l=[[0,'dead'],[2.2,'sideL']],y=[[0,'nerv']]),
 say=[dict(t="Morning, flatmate. 🙂",at=1.0,x=470,y=560,tail="r",fs=42)],
 focus=[[0,640,980,1.45],[1.6,600,1000,1.3],[2.8,420,1020,1.15],[3.8,540,980,1.02],[b,540,980,1.04]])
X(t0=0,**A)
m0=[dict(date="Today · Sat 26 Dec",at=-1),dict(text="Merry Christmas! Rent's due on the 1st, as always 🙂",at=-1,tm="10:12"),
 dict(me=1,text="Of course! Sending it on the day 👍",at=.5,typ=0,tm="10:15"),
 dict(date="Sat 2 Jan",at=2.0),dict(text="Rent? 🙂",at=2.6,typ=0,tm="08:02")]
X(t0=b,kind="thread",cap=0,atm="frost",group=G,k="BOXING DAY",time='You: <em>“on the day.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(text="I'm downstairs.",at=.3,typ=0,tm="08:10"),
 dict(img=dict(kind='lksuit'),text="Let me in 🙂",at=1.2,typ=0,tm="08:11"),
 dict(text="I'll stay till it's paid 🙂",at=2.6,typ=0,tm="08:14",rx="😳 1",rxAt=3.1)]
X(t0=c,kind="thread",cut=0,cap=0,atm="frost",group=G,k="SAT 2 JAN",time='He’s <em>at your door.</em>',ang=[3,2,-4,1],zoomAt=2.2,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,clock="16:05",day="⏪ BACK TO TODAY · SAT 26 DEC",ang=[-18,10,-6,6],head=dict(k="⏪ BACK TO TODAY",h="Say it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="Every month on the 1st at 9am, remind me: pay the rent 🏠",at=.6,tm="16:05"),dict(me=0,text="Got it! ✅<br>Every month · 1st · 09:00 🔁<br>🏠 Pay the rent<br>First one: Fri 1 Jan",at=3.0,tm="16:05")])
X(t0=e,kind="lock",date="Friday, 1 January",time="09:00",gap=1.5,capY=1462,items=[["🏠","#25d366","WhatsApp · Memopai","Pay the rent 🏠","09:00"]],
 tag="09:02 · YOU PAY IT ✓",tagAt=1.9,tagCol="#0f8f80",tagY=1345,tagX=200)
P=dict(kind="landlord",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="SAT 2 JAN · 08:15 ✓",stampOut=1.8,
 mood=dict(y=[[0,'cheese']]),say=[dict(t="Mr Novak: Got it, thanks! Happy New Year 🙂",at=1.2,x=300,y=600,tail="l",fs=36)],
 focus=[[0,560,1000,1.25],[g-f,540,980,1.02]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. He kept your bunny slippers. 🐰",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,focus=[[0,560,1010,1.12]]))
json.dump(dict(theme="call",cover=dict(k="IF YOU FORGET THE RENT",h="By the 2nd, your landlord<br><em>lives here.</em>",size=88,y=250,t=2000.6),
 caps={'h1':"Forget the rent on the 1st...\n*He moves in.*",'m2':"The 1st, 09:00. *Ping.*\nYou pay the rent.",'r1':"Saturday. Same kitchen.\n*Just you.*",'cta':"Rent day every month?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
