import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="skatestreet",mode="you",cut=0,capY=1462,cy=960,k="THU 24 DEC · IF YOU DON'T BOOK",time="15:10",v=420,
 sign=["GRAN'S","40 km",1.3,2.6],kids=[[.5,0,'b',2.4],[2.2,1,'f',1.5],[2.9,2,'b',2.2]],
 mood=dict(y=[[0,'nerv'],[2.5,'dead'],[3.4,'nerv']]),
 say=[dict(t="Race you! 😄",at=2.45,out=b-.15,x=520,y=520,tail="l",fs=46)],
 ang=[-5,1,4,0],focus=[[0,575,880,1.72],[1.1,570,900,1.55],[2.4,560,1000,1.0],[b,550,1010,1.05]])
c=D('h3',.25)
X(t0=b,kind="stat",atm="violet",cap=0,k="VENEZUELA · SINCE THE",big="1950s",bigSize=300,sub="people have skated<br>to Christmas Mass 🛼",src="America Magazine · Latin Post",srcAt=.9,y=470)
d=D('s1',.3)
X(t0=c,kind="lock",date="Tuesday, 22 December",time="08:40",gap=.5,capY=1462,
 items=[["🚆","#ff7a1f","RailGo","Thu 24 · 15:10: 3 seats left","now"],["📝","#64748b","Your notes","Book it tonight!!","Mon"],["📝","#64748b","Your notes","Book the train tonight 👍","Sun"]],
 tag="3 SEATS LEFT",tagAt=1.5,tagCol="#e8304a",tagY=330,tagX=330)
f=D('s2',.35)
X(t0=d,kind="chat",skates=1,cap=0,leak=1,clock="10:00",day="TODAY",ang=[14,8,4,4],
 head=dict(k="NOW · TUE 22 DEC",h="Say it like a friend.",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text="“Tonight at 7, remind me: book the train to Gran’s 🚆”",at=.45,tm="10:00"),dict(me=0,text="Got it! ✅<br>Today · 19:00<br>🚆 Book the train to Gran’s",at=2.0,tm="10:00")])
g=D('s3',.3)
X(t0=f,kind="lock",date="Tuesday, 22 December",time="19:00",gap=1.5,capY=1462,items=[["🚆","#25d366","Memopai","Book the train to Gran’s 🚆","now"]],tag="BOOKED ✓ SEAT 42",tagAt=1.6,tagCol="#1f8f5b",tagY=1240,tagX=215)
hh=D('cta',.35)
X(t0=g,kind="skatestreet",mode="ok",capY=1462,cy=960,k="THU 24 DEC · BOOKED ✓",time="15:10",v=520,stampOut=2.2,waveAt=.2,
 kids=[[.6,1,'b',2.2],[2.3,0,'f',1.4],[3.0,2,'b',2.0]],mood=dict(y=[[0,'cheese']]),
 ang=[5,1,-4,0],focus=[[0,495,850,1.85],[1.3,500,860,1.7],[2.5,540,990,1.0],[hh-g,540,1000,1.05]])
X(t0=hh,kind="end",leak=1,ps="P.S. Gran’s already wearing them. 🛼",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="skatestreet",mode="you",cy=1060,v=420,ang=[0,0,0,0],focus=[[0,545,1010,1.1]],mood=dict(y=[[0,'nerv']]))
json.dump(dict(theme="ticket",cover=dict(k="TRAIN TO GRAN’S: NOT BOOKED",h="So you’re skating<br>to <em>Gran’s.</em>",size=84,y=290,t=2000.55),
 caps=dict(h1="You didn’t book the train.\n*So you’re skating there.*",h3="“I’ll book it tonight.”\n*3 seats left.*",s2="19:00. Ping.\n*You book. Seat 42.*",s3="Window seat.\n*The skates? For Gran.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
