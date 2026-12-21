import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.2;d=L['m1']['t0']-.25;e=L['m2']['t0']-.35;f=L['r1']['t0']-.25;g=L['cta']['t0']-.35
A=dict(kind="windowhouse",cut=0,capY=1474,cy=925,ang=[-4,2,4,0],k="WITHOUT Memopai",time="SUN · 20 DEC",vis=[['gran',-1,None]],seasons=[[0,3]],bootAt=1.05,
 you=[[0,572,1020,.8]],pose=[[-1,'push'],[2.75,'shrug']],mood=dict(y=[[0,'nerv'],[2.75,'dead']]),say=[dict(t="Push, love! 😅",at=.35,out=2.3,x=160,y=560,tail="l",fs=52)],
 focus=[[0,420,1030,1.62],[1.5,430,1020,1.55],[2.6,540,985,1.02],[b,540,985,1.07]])
X(t0=0,**A)
p1,p2,p3=6.87-b,7.74-b,8.77-b
X(t0=b,kind="windowhouse",capY=1474,cy=925,ang=[4,0,-4,1],k="“I’ll call someone tomorrow.”",time="MARCH",leaves=[[0,"MARCH","“I’ll call someone tomorrow.”"],[p2-.12,"JULY"],[p3-.12,"OCTOBER"]],seasons=[[0,0],[p2-.12,1],[p3-.12,2]],
 vis=[['post',p1-.3,p2-.4],['pizza',p2-.1,p3-.4],['dog',p3-.1,None]],you=[[0,572,1020,.8]],yankAt=.55,noteOn=1.25,pose=[[-1,'grab'],[.62,'shrug'],[1.35,'phone'],[p1-.3,'shrug'],[p2,'point'],[p3,'shrug']],mood=dict(y=[[0,'sideR'],[.6,'wow'],[1.35,'cheese'],[p1-.2,'sideL'],[p2,'nerv'],[p3,'dead']]),
 focus=[[0,640,985,1.22],[p1-.4,500,1000,1.12],[p3,470,1010,1.2],[d-b,450,1020,1.32]])
X(t0=d,kind="chat",cap=0,cobalt=1,clock="18:55",day="TODAY · MONDAY 21 DECEMBER",ang=[14,8,5,5],head=dict(k="A NOTE WAITS. THIS TEXTS YOU.",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 9, remind me: call the locksmith 🚪",at=.35,tm="18:55"),dict(me=0,text="Got it! ✅<br>Tue 22 Dec · 09:00<br>🚪 Call the locksmith",at=1.6,tm="18:55")])
D=f-e
X(t0=e,kind="windowhouse",capY=1474,cy=925,ang=[-4,1,4,0],k="TUESDAY 22 DEC",time="09:00",leaves=[[0,"09:00","TUESDAY 22 DEC"],[2.15,"11:40"]],seasons=[[0,3]],
 you=[[0,470,1020,.82],[1.9,470,1020,.82],[2.3,330,1020,.82]],pose=[[-1,'hold'],[1.15,'phone'],[2.3,'tada']],mood=dict(y=[[0,'sideR'],[1.15,'cheese']],l=[[0,'sideR'],[3.2,"cheese"]]),
 smith=[[0,1500,1020,.82],[1.75,1500,1020,.82],[2.2,560,1020,.82]],drill=[2.2,3.2],fixAt=3.25,noteOff=2.15,
 pings=[dict(t="Call the locksmith 🚪",time="09:00",at=.1,y=500,out=1.9)],tag="DOOR: FIXED ✓",tagAt=3.35,tagCol="#1f8a5b",tagY=505,tagX=170,
 focus=[[0,470,1000,1.24],[1.6,480,1000,1.2],[2.3,560,1010,1.08],[3.0,570,1020,1.12],[D,575,1020,1.18]])
G=g-f
X(t0=f,kind="windowhouse",capY=1474,cy=925,ang=[4,1,-4,0],k="WITH Memopai",time="SUN · 27 DEC ✓",seasons=[[0,3]],fixed=1,openAt=.45,vis=[['gran',2.15,None]],vs=1.0,
 you=[[0,775,1010,.7],[.6,775,1010,.7],[1.2,740,1024,.8]],pose=[[-1,'hip'],[1.0,'tada'],[2.75,'shrug']],mood=dict(y=[[0,'cheese'],[2.5,'sideL'],[3.3,'dead']]),
 say=[dict(t="Ta-da!",at=1.1,out=2.1,x=560,y=545,tail="r",fs=56),dict(t="I like the window! 😄",at=2.75,x=160,y=560,tail="l",fs=50)],
 focus=[[0,740,1000,1.3],[1.0,720,1000,1.2],[2.1,540,985,1.02],[G,500,995,1.12]])
X(t0=g,kind="end",leak=1,ps="P.S. Gran wants a bigger window.",psAt=1.4)
X(**dict(A,t0=2000,say=[],k=None,time=None,bootAt=None,mood=dict(y=[[0,'nerv']]),pose=[[-1,'push']],focus=[[0,560,900,1.04]]))
json.dump(dict(theme="doorplate",cover=dict(k="FRONT DOOR: BROKEN SINCE MARCH",h="Gran comes in<br><em>through the window.</em>",size=82,y=270,t=2000.42),
 caps={'h1':"Gran comes in *by window.*\nDoor broke in *March.*",'h2':"*“I'll call someone tomorrow.”*\nEvery week.",'m2':"It pings. *You call.*\nBy lunch: *a door handle!*",'r1':"The door opens!\nGran... *takes the window.*",'cta':"Still saying *tomorrow?*\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
