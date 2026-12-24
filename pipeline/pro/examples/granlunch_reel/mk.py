import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
b=L['h2']['t0']-.3;c=L['h3']['t0']-.25;d=L['m1']['t0']-.35;e=L['m2']['t0']-.3;f=L['m2']['t0']+1.9;g=L['r1']['t0']-.3;h=L['cta']['t0']-.3
A=dict(kind="early",mode="mask",cut=0,capY=1462,cy=960,ang=[-5,2,4,0],k="CHRISTMAS DAY",time="FRI 25 DEC · 09:00",gIn=[.25,.9],
 mood=dict(g=[[0,'cheese'],[1.9,'dead']],y=[[0,'wow'],[1.6,'nerv']]),say=[dict(t="I'm not early, am I? 🙂",at=2.2,x=330,y=560,tail="r",fs=50)],
 focus=[[0,470,930,1.5],[1.3,560,1000,1.15],[2.6,580,1080,.98],[b,580,1080,1.02]])
X(t0=0,**A)
G=dict(name="Family 🎄",sub="Mum, Dad, you",av="🎄")
m0=[dict(date="Monday 21 Dec",at=-1),dict(text="Mum: Lunch moved to 2pm! 🎄 Gran's not in here. Can you tell her and Uncle Ivo? 🙏",at=-1,tm="18:02"),
 dict(me=1,text="On it 👍",at=.4,typ=0,tm="18:03"),dict(text="Mum: Thank you love ❤️",at=1.0,typ=0,tm="18:03")]
X(t0=b,kind="thread",cap=0,atm="snowdawn",snow=1,group=G,k="FAMILY CHAT",time='Monday: <em>“On it.”</em>',ang=[-8,6,3,2],msgs=m0)
m1=[dict(x,at=-1) for x in m0]+[dict(date="Christmas Day",at=.1),dict(me=1,img=dict(kind='early'),text="Gran's here 😬",at=.3,typ=0,tm="09:01"),
 dict(text="Mum: It's 9 AM. 😐",at=1.3,typ=0,tm="09:01"),dict(text="Dad: I'll put the kettle on ☕",at=2.1,typ=0,tm="09:02",rx="😂 3",rxAt=2.6)]
X(t0=c,kind="thread",cut=0,cap=0,atm="snowdawn",snow=1,group=G,k="09:01",time='Gran is <em>early.</em>',ang=[3,2,-4,1],zoomAt=2.0,zoomK=.03,msgs=m1)
X(t0=d,kind="chat",cap=0,clock="18:03",day="⏪ REWIND · MON 21 DEC",ang=[-18,10,-6,6],head=dict(k="REMIND OTHER PEOPLE",h="Pass it on once.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Christmas Eve at 6pm, remind Gran and Uncle Ivo: lunch is at 2 tomorrow, at ours 🎄",at=.5,tm="18:03"),dict(me=0,text="Got it! ✅<br>Thu 24 Dec · 18:00<br>👵 Gran + Uncle Ivo",at=2.8,tm="18:03")])
X(t0=e,kind="thread",cap=0,dk=1,atm="snowdawn",group=dict(name="Memopai",sub="Gran's phone",av="🤖"),k="GRAN'S PHONE",time='One tap. <em>No app.</em>',ang=[6,4,-3,2],
 msgs=[dict(at=-1,acc=dict(title="Memopai",sub="reminder request from you",text="You'll get a reminder on Christmas Eve at 18:00:",rem="Lunch is at 2 tomorrow, at ours 🎄",btn="Accept",done="✓ Accepted",tapAt=1.0),tm="18:05")])
X(t0=f,kind="lock",date="Thursday, 24 December",time="18:00",gap=1.5,capY=1462,items=[["🎄","#25d366","WhatsApp · Memopai","Lunch is at 2 tomorrow 🎄","18:00"]],
 tag="GRAN + IVO ✓",tagAt=1.0,tagCol="#0f8f80",tagY=1345,tagX=230)
P=dict(kind="early",mode="ok",capY=1462,cy=960,ang=[4,1,-4,0],k="WITH Memopai",time="FRI 25 DEC · 14:00 ✓",stampOut=1.8,gIn=[.1,.8],
 mood=dict(g=[[0,'cheese']],y=[[0,'cheese'],[1.6,'sideR']]),say=[dict(t="Right on time, love. 😌",at=1.4,x=330,y=560,tail="r",fs=50)],
 focus=[[0,560,1040,1.18],[h-g,580,1080,1.0]])
X(t0=g,**P)
X(t0=h,kind="end",leak=1,ps="P.S. Uncle Ivo still came at one. 🙃",psAt=1.6)
X(**dict(A,t0=2000,say=[],k=None,time=None,gIn=[-9,.1],mood=dict(g=[[0,'dead']],y=[[0,'nerv']]),focus=[[0,580,1080,1.05]]))
json.dump(dict(theme="inbox",cover=dict(k="CHRISTMAS DAY · 09:00",h="Lunch moved to 2.<br>You forgot to <em>tell Gran.</em>",size=84,y=250,t=2000.6),
 caps={'h1':"Lunch moved to 2.\n*Gran's here at 9.*",'m2':"They tap Accept *once.*\nChristmas Eve 18:00: *ping.*",'r1':"Same door. Same Gran.\n*Trousers on.*",'cta':"Got a message to pass on?\n*Text Memopai on WhatsApp.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([round(s['t0'],2) for s in sc])
