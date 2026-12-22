import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Sam ❤️",sub="online",av="🧔")
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="goatroom",mode="goat",cut=0,capY=1462,cy=960,ang=[-5,2,4,0],k="THE TRIAL ENDED",time="TUE 22 DEC · 07:30",bites=[1.45,3.1],
 mood=dict(y=[[0,'nerv'],[1.45,'wow'],[1.9,'nerv']],p=[[0,'dead']]),say=[dict(t="Morning, Kevin. 😐",at=2.55,x=150,y=930,tail="l",fs=50)],
 focus=[[0,500,1110,1.32],[1.2,505,1100,1.26],[2.6,560,1040,1.0],[b,560,1030,1.04]])
X(t0=0,**A)
m0=[dict(date="Monday 14 Dec",at=-1),dict(me=1,text="Booked a 7-day goat yoga trial 🐐🧘",at=-1,tm="19:02"),
 dict(text="Remember to cancel it 😅",at=.35,typ=0,tm="19:03"),dict(me=1,text="Obviously 🙄",at=.95,typ=0,tm="19:03"),
 dict(date="Today",at=1.6),dict(text="Why is there a goat in the lounge?",at=2.1,typ=0,tm="07:31")]
X(t0=b,kind="thread",cap=0,atm="sunday",group=G,k="YOUR PARTNER",time='Day 1: <em>“Obviously.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(me=1,text="...the trial ended 🙃",at=.2,typ=0,tm="07:32"),
 dict(img=dict(kind='goat'),text="He's eating the tree.",at=.85,typ=0,tm="07:33"),
 dict(text="And he has a name tag. KEVIN.",at=1.9,typ=0,tm="07:33",rx="😂 1",rxAt=2.4)]
X(t0=c,kind="thread",cut=0,cap=0,atm="sunday",group=G,k="07:33",time='The goat <em>has a name.</em>',ang=[3,2,-4,1],zoomAt=1.9,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,hay=1,clock="19:05",day="⏪ REWIND · DAY 1 · MON 14 DEC",ang=[-18,10,-6,6],head=dict(k="NO NEW APP",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Sunday at 8 pm, remind me: cancel the goat yoga trial 🐐",at=.6,tm="19:05"),dict(me=0,text="Got it! ✅<br>Sun 20 Dec · 20:00<br>🐐 Cancel the goat yoga trial",at=2.7,tm="19:05")])
X(t0=e,kind="lock",date="Sunday, 20 December",time="20:00",gap=1.5,capY=1462,items=[["🐐","#25d366","WhatsApp · Memopai","Cancel the goat yoga trial 🐐","20:00"],["🧘","#7a3fd0","Goat Yoga Co.","You cancelled. No goat ✓","20:01"]],
 tag="YOU CANCELLED ✓",tagAt=2.0,tagCol="#0f8f80",tagY=1345,tagX=230)
P=dict(kind="goatroom",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="TUE 22 DEC · 07:30 ✓",stampOut=1.6,
 mood=dict(y=[[0,'cheese']],p=[[0,'cheese'],[1.4,'sideR']]),say=[dict(t="Is that... Kevin? 👀",at=1.7,x=150,y=930,tail="l",fs=50)],
 focus=[[0,560,1040,1.18],[g-f,560,1020,1.0]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. Kevin still visits. 🐐",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,bites=[],eat=1,mood=dict(y=[[0,'nerv']]),focus=[[0,540,1050,1.12]]))
json.dump(dict(theme="float",cover=dict(k="YOU FORGOT TO CANCEL",h="The goat yoga trial.<br><em>The goat stayed.</em>",size=84,y=250,t=2000.6),
 caps={'h1':"You forgot to cancel.\n*The goat lives here now.*",'m2':"Sunday 20:00. *Ping.*\nYou cancel. One minute.",'r1':"Same lounge. Same tree.\n*Just you... and your mat.*",'cta':"Got a trial running?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
