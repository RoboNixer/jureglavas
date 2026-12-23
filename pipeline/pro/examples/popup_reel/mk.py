import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['r1']['t0']-.3;g=L['cta']['t0']-.3
A=dict(kind="fuel",mode="pump",cut=0,capY=1470,cy=960,ang=[-5,2,4,0],k="IF YOU DON'T BOOK",time="THU 24 DEC · 20:00",stampOut=1.6,taAt=.6,
 mood=dict(p=[[0,'wow'],[2.4,'dead']],y=[[0,'cheese'],[3.2,'nerv']]),
 say=[dict(t="This is a petrol station. ⛽",at=2.5,x=140,y=440,tail="l",fs=46)],
 focus=[[0,545,1150,1.4],[1.4,545,1060,1.22],[3.0,545,980,1.0],[b,545,990,1.05]])
X(t0=0,**A)
X(t0=b,kind="fuel",mode="pump",capY=1470,cy=960,ang=[4,0,-3,0],taAt=-5,mood=dict(p=[[0,'dead']],y=[[0,'nerv'],[1.6,'sideL']]),
 focus=[[0,330,900,1.75],[c-b,360,930,1.5]])
X(t0=c,kind="lock",date="Wednesday, 23 December",time="21:58",gap=1.0,capY=1462,items=[["💃","#e8396f","Ana","Did you book for Christmas Eve? 🍝","Sun"],["📝","#f2c14e","Notes","book dinner tmrw","Mon"]],
 tag="STILL NOT BOOKED",tagAt=1.4,tagCol="#c81d38",tagY=1345,tagX=250)
X(t0=d,kind="chat",cap=0,clock="19:10",day="⏪ REWIND · SUNDAY 20 DEC",ang=[-14,8,-5,5],head=dict(k="NO ALARM MENUS",h="Just say when.",s="Memopai = your reminder in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 9, remind me: book Christmas Eve dinner 🍝",at=.5,tm="19:10"),dict(me=0,text="Got it! ✅ Mon 21 Dec · 09:00<br>🍝 Book Christmas Eve dinner",at=2.2,tm="19:10")])
X(t0=e,kind="lock",date="Monday, 21 December",time="09:00",gap=1.0,capY=1462,items=[["🍝","#25d366","WhatsApp · Memopai","Book Christmas Eve dinner 🍝","09:00"]],
 tag="TABLE FOR 2 · THU 20:00 ✓",tagAt=1.5,tagCol="#1f6b43",tagY=1345,tagX=180)
X(t0=f,kind="fuel",mode="ok",capY=1470,cy=960,ang=[4,1,-4,0],taAt=.3,k="WITH Memopai",time="THU 24 DEC ✓",stampOut=1.5,mood=dict(p=[[0,'wow'],[.9,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Same bow tie? 😂",at=1.8,x=150,y=470,tail="l",fs=50)],focus=[[0,545,1200,1.45],[g-f,545,980,1.02]])
X(t0=g,kind="end",leak=1,ps="P.S. She kept the sausage roll. 🌭",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'] if i+1<len(sc) else TL['total'],3)
X(**dict(A,t0=2000,t1=2010,k=None,time=None,taAt=-5,say=[],mood=dict(p=[[0,'dead']],y=[[0,'cheese']]),focus=[[0,545,1000,1.08]]))
json.dump(dict(theme="inbox",cover=dict(k="FORGOT TO BOOK CHRISTMAS EVE",h="So you told her it's<br><em>a pop-up restaurant.</em>",size=84,y=260,t=2000.6),
 caps={'h1':"Christmas Eve dinner...\n*at a petrol station.*",'h2':"She asked on *Sunday.*\n“I'll book it *tomorrow.*”",'h3':"A note doesn't *ping.*",'m2':"Monday, 9:00. *Ping.*\nTable booked.",'r1':"Real restaurant.\n*Same bow tie.*",'cta':"New Year's Eve not booked?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0']) for s in sc])
