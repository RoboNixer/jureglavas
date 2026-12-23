import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.3;c=L['h4']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="gframe",mode="empty",cut=0,capY=1470,cy=960,ang=[-4,2,4,0],k="IF YOU FORGET",time="FRI 25 DEC",stampOut=1.3,liftAt=.15,
 mood=dict(g=[[0,'dead']],y=[[0,'nerv'],[3.2,'sideL'],[3.9,'nerv']]),
 focus=[[0,400,820,1.5],[1.4,430,860,1.28],[2.6,560,960,1.02],[b,560,960,1.06]])
X(t0=0,**A)
X(t0=b,kind="louvre",capY=1470,cy=960,ang=[4,1,-4,1],card=["PARIS · MON 21 AUG 1911","The Mona Lisa vanishes.","Nobody noticed. For a day."],cardAt=.2,
 cnt=[0,26,"BEFORE ANYONE NOTICED"],cntAt=1.6,chips=[[L['h3']['t0']-b+.2,"Then crowds queued to see the empty wall",1290]],
 src="📚 Smithsonian · History.com",srcAt=.9,focus=[[0,540,700,1.25],[2.5,540,820,1.08],[c-b,540,960,1.0]])
X(t0=c,kind="gframe",mode="empty",capY=1470,cy=960,ang=[3,0,-3,0],mood=dict(g=[[0,'dead']],y=[[0,'nerv']]),
 say=[dict(t="I'm not the Louvre, love. 😐",at=.15,x=150,y=470,tail="l",fs=48)],focus=[[0,420,840,1.3],[d-c,410,830,1.42]])
X(t0=d,kind="chat",cap=0,clock="10:12",day="⏪ REWIND · TODAY · WED 23 DEC",ang=[-14,8,-5,5],head=dict(k="NO ALARM MENUS",h="Text it like a friend.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Today at 3, remind me: print Gran's photo 🖼️",at=.45,tm="10:12"),dict(me=0,text="Got it! ✅<br>Today · 15:00<br>🖼️ Print Gran's photo",at=2.0,tm="10:12")])
X(t0=e,kind="lock",date="Wednesday, 23 December",time="15:00",gap=1.2,capY=1462,items=[["🖼️","#25d366","WhatsApp · Memopai","Print Gran's photo 🖼️","15:00"],["📸","#e5432d","Photo shop","Your prints are ready 📸","15:20"]],
 tag="YOU PRINTED IT ✓",tagAt=1.8,tagCol="#1b2c5c",tagY=1345,tagX=230)
X(t0=f,kind="gframe",mode="ok",capY=1470,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="FRI 25 DEC ✓",stampOut=1.4,mood=dict(g=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="There's all of us! 🥹",at=.8,x=150,y=560,tail="l",fs=50)],focus=[[0,470,900,1.22],[g-f,540,960,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. Grandad wanted the empty one.",psAt=1.3)
X(**dict(A,t0=2000,k=None,time=None,liftAt=-5,focus=[[0,540,960,1.08]]))
json.dump(dict(theme="museum",cover=dict(k="YOU FORGOT GRAN'S PHOTO",h="So she unwrapped<br><em>an empty frame.</em>",size=92,y=250,t=2000.6),
 caps={'h1':"You forgot *Gran's photo.*\nSo she unwraps... *an empty frame.*",'h2':"Your excuse? *1911.*\nThe *Mona Lisa* went missing.",'h3':"People queued to stare\nat the *empty wall.*",'h4':"Gran noticed in *one second.*",'m2':"3 o'clock. *Ping.*\nYou print it.",'r1':"Same frame.\n*Everyone's in it.*",'cta':"Fill the frame.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
