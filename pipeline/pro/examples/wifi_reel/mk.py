import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
G=dict(name="Family 🏡",sub="Mum, Gran, Luka, You",av="🏡")
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="wifi",mode="up",cut=0,capY=1462,cy=960,ang=[-6,2,5,0],k="IF YOU SAY “NEXT WEEKEND”",time="SAT 2 JAN · 15:40",
 mood=dict(g=[[0,'cheese']],h=[[0,'dead']]),
 say=[dict(t="Can you see me now, love? 🙂",at=0.9,x=170,y=1230,tail="r",fs=40)],
 focus=[[0,560,560,1.5],[1.4,560,680,1.3],[2.8,620,880,1.08],[3.8,560,960,1.0],[b,560,960,1.02]])
X(t0=0,**A)
GR='#c2185b';MU='#1f7a4a'
m0=[dict(date="Today · Sun 27 Dec",at=-1),dict(who="Mum",col=MU,text="Gran's Wi-Fi died again 😩 Who can fix it?",at=-1,tm="14:02"),
 dict(me=1,text="Me! Next weekend 👍",at=.6,typ=0,tm="14:05",rx="❤️ 1",rxAt=1.4),
 dict(who="Gran",col=GR,text="You're a star, love ⭐",at=2.2,tm="14:06")]
X(t0=b,kind="thread",cap=0,atm="snowdawn",snow=1,group=G,k="TODAY · SUN 27 DEC",time='You: <em>“next weekend.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(m,at=-1) for m in m0]+[dict(date="Sat 2 Jan",at=.2),
 dict(who="Gran",col=GR,img=dict(kind='wfgran'),text="Don't worry, sorted it myself 🙂",at=.7,typ=0,tm="15:40"),
 dict(who="Mum",col=MU,text="MUM. GET. DOWN. 😱",at=2.1,typ=0,tm="15:41"),
 dict(who="Gran",col=GR,text="Mr Horvat's password is GetOffMyLadder 🙂",at=3.2,typ=0,tm="15:41",rx="😂 3",rxAt=3.9)]
X(t0=c,kind="thread",cut=0,cap=0,atm="snowdawn",snow=1,group=G,k="SAT 2 JAN",time='Gran <em>sorted it.</em>',ang=[3,2,-4,1],zoomAt=3.4,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,knit=1,clock="14:10",day="⏪ BACK TO TODAY · SUN 27 DEC",ang=[-18,10,-6,6],head=dict(k="⏪ BACK TO TODAY",h="No app. Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Saturday at 10, remind me: fix Gran's Wi-Fi 📶",at=.6,tm="14:10"),dict(me=0,text="Got it! ✅<br>Sat 2 Jan · 10:00<br>📶 Fix Gran's Wi-Fi",at=3.0,tm="14:10")])
X(t0=e,kind="lock",date="Saturday, 2 January",time="10:00",gap=1.5,capY=1462,items=[["📶","#25d366","WhatsApp · Memopai","Fix Gran's Wi-Fi 📶","10:00"]],
 tag="10:40 · YOU FIX IT ✓",tagAt=1.9,tagCol="#0f8f80",tagY=1345,tagX=200)
P=dict(kind="wifi",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="SAT 2 JAN · 15:40 ✓",stampOut=2.2,
 mood=dict(g=[[0,'cheese']],h=[[0,'cheese']]),say=[dict(t="Full bars, love! 📶😊",at=1.0,x=440,y=470,tail="l",fs=40)],
 focus=[[0,330,900,1.3],[g-f,540,960,1.02]])
X(t0=f,**P)
X(t0=g,kind="end",leak=1,ps="P.S. He changed his password. 🔒",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,focus=[[0,560,640,1.1]]))
json.dump(dict(theme="fence",cover=dict(k="IF YOU SAY “NEXT WEEKEND”",h="Gran's on the neighbour's Wi-Fi.<br><em>Up a ladder.</em>",size=84,y=250,t=2000.6),
 caps={'h1':"Say “next weekend”...\n*Gran's up a ladder.*",'m2':"Saturday, 10:00. *Ping.*\nYou fix it.",'r1':"Same garden.\n*Gran's online.*",'cta':"Promised “next weekend”?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print('ok',len(sc))
