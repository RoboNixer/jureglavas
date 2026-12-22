import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.3;c=L['h4']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="feb30",mode="call",cut=0,capY=1462,cy=960,ang=[-4,2,4,0],k="IF YOU FORGET",time="MON 1 MARCH",cake="30 FEB",cal=["MARCH","1"],note="30 FEB",noteAt=1.25,stampOut=1.05,
 mood=dict(y=[[0,'nerv'],[2.5,'sideL'],[3.3,'nerv']],m=[[0,'dead']]),say=[dict(t="February... thirtieth? 🤨",at=2.5,x=150,y=790,tail="l",fs=46)],
 focus=[[0,700,960,1.45],[1.1,640,980,1.28],[2.3,540,960,1.0],[b,540,960,1.04]])
X(t0=0,**A)
X(t0=b,kind="feb30",mode="alm",capY=1470,cy=960,ang=[5,1,-5,1],c29At=1.0,c30At=1.45,cirAt=1.9,chips=[4.85,5.35,5.85,6.4],src="🗓️ timeanddate.com · Snopes",srcAt=1.2,
 focus=[[0,540,930,1.1],[3.0,540,950,1.02],[c-b,540,960,.96]])
X(t0=c,kind="feb30",mode="call",capY=1462,cy=960,ang=[3,0,-3,0],cake="30 FEB",cal=["MARCH","1"],note="30 FEB",noteAt=-1,leanAt=.05,
 mood=dict(y=[[0,'nerv']],m=[[0,'dead']]),say=[dict(t="I'm not Swedish, love. 😐",at=.25,x=170,y=520,tail="l",fs=50)],focus=[[0,470,1040,1.25],[d-c,460,1050,1.36]])
X(t0=d,kind="chat",cap=0,clock="19:05",day="THIS YEAR · TODAY · TUE 22 DEC",ang=[-14,8,-5,5],head=dict(k="NO NEW APP",h="Give it the real date.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="On 28 February at 9, remind me: call Mum, it's her birthday 🎂",at=.45,tm="19:05"),dict(me=0,text="Got it! ✅<br>Sun 28 Feb · 09:00<br>🎂 Call Mum, it's her birthday",at=2.1,tm="19:05")])
X(t0=e,kind="lock",date="Sunday, 28 February",time="09:00",gap=1.3,capY=1462,items=[["🎂","#25d366","WhatsApp · Memopai","Call Mum, it's her birthday 🎂","09:00"],["📞","#3a7bd5","Mum 💜","Video call ended · 14 min ❤️","09:16"]],
 tag="YOU CALLED ✓",tagAt=1.9,tagCol="#0f8f80",tagY=1345,tagX=230)
X(t0=f,kind="feb30",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="SUN 28 FEB ✓",stampOut=1.5,cake="28 FEB ✓",cal=["FEBRUARY","28","MUM 🎂"],
 mood=dict(y=[[0,'cheese']],m=[[0,'cheese']]),say=[dict(t="On the day! 🥹",at=.9,x=150,y=790,tail="l",fs=50)],focus=[[0,560,1000,1.2],[g-f,540,960,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. Sweden only did it once.",psAt=1.4)
X(**dict(A,t0=2000,say=[],k=None,time=None,noteAt=-1,focus=[[0,560,1010,1.06]]))
json.dump(dict(theme="game",cover=dict(k="YOU MISSED MUM'S BIRTHDAY",h="So you told her:<br><em>it's 30 February.</em>",size=88,y=250,t=2000.6),
 caps={'h1':"You missed *Mum's birthday.*\nSo... it's *30 February?*",'h2':"*30 February* happened once.\nSweden, *1712.*",'h3':"They lost track of *leap years.*\nSo they *added a day.*",'h4':"Mum isn't *buying it.*",'m2':"28 February. *Ping.*\nYou call.",'r1':"Same cake.\n*Right day.*",'cta':"No more fake dates.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
