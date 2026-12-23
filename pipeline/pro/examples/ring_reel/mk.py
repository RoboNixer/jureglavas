import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="ringmkt",mode="onion",cut=0,capY=1470,cy=960,ang=[-5,2,4,0],k="IF YOU FORGET THE RING",time="THU 24 DEC · 20:00",stampOut=1.4,extAt=.1,
 mood=dict(p=[[0,'wow'],[3.0,'dead']],y=[[0,'nerv'],[3.6,'sideL'],[4.4,'nerv']]),
 say=[dict(t="Is that... an onion ring? 🧅",at=2.6,x=150,y=430,tail="l",fs=46)],
 focus=[[0,470,880,1.55],[1.5,500,900,1.3],[3.2,560,960,1.04],[b,560,980,1.08]])
X(t0=0,**A)
X(t0=b,kind="lock",date="Monday, 21 December",time="11:20",gap=1.2,capY=1462,items=[["💍","#c9a24a","Jeweller","Your ring is ready to collect 💍","11:20"],["📝","#f2c14e","Notes","pick up ring tmrw","11:21"]],
 tag="STILL AT THE JEWELLER'S",tagAt=2.2,tagCol="#c81d38",tagY=1345,tagX=200)
X(t0=c,kind="ringmkt",mode="onion",capY=1470,cy=960,ang=[4,0,-3,0],extAt=-5,mood=dict(p=[[0,'dead']],y=[[0,'nerv']]),
 focus=[[0,340,880,1.7],[d-c,360,900,1.55]])
X(t0=d,kind="chat",cap=0,clock="21:40",day="⏪ REWIND · TONIGHT · WED 23 DEC",ang=[-14,8,-5,5],head=dict(k="NO ALARM MENUS",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="“Tomorrow at 9, remind me: pick up the ring 💍”",at=.5,tm="21:40"),dict(me=0,text="Got it! ✅<br>Thu 24 Dec · 09:00<br>💍 Pick up the ring",at=2.6,tm="21:40")])
X(t0=e,kind="lock",date="Thursday, 24 December",time="09:00",gap=1.2,capY=1462,items=[["💍","#25d366","WhatsApp · Memopai","Pick up the ring 💍","09:00"]],
 tag="YOU PICKED IT UP ✓",tagAt=1.5,tagCol="#1f6b43",tagY=1345,tagX=230)
X(t0=f,kind="ringmkt",mode="ok",capY=1470,cy=960,ang=[4,1,-4,0],extAt=.1,k="WITH Memopai",time="THU 24 DEC ✓",stampOut=1.4,mood=dict(p=[[0,'wow'],[.9,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="YES! 😭",at=1.0,x=170,y=470,tail="l",fs=56)],focus=[[0,560,860,1.35],[g-f,540,960,1.02]])
X(t0=g,kind="end",leak=1,ps="P.S. She still ate the onion ring. 🧅",psAt=1.3)
X(**dict(A,t0=2000,k=None,time=None,extAt=-5,say=[],focus=[[0,540,960,1.08]]))
json.dump(dict(theme="party",cover=dict(k="FORGOT THE RING",h="So you proposed with<br><em>an onion ring.</em>",size=92,y=250,t=2000.6),
 caps={'h1':"You propose...\nwith *an onion ring.*",'h2':"The jeweller texted *Monday.*\n“I'll pick it up *tomorrow.*”",'h3':"She hasn't *blinked.*",'m2':"9 o'clock. *Ping.*\nYou pick up the ring.",'r1':"Same knee.\n*Real ring.*",'cta':"Don't propose with a snack.\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
