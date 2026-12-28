import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('p1',.2)
X(t0=0,cut=0,kind="sofashop",mode="shop",capY=1462,cy=960,k="IF YOU FORGET · SAT 23 JAN",time="19:00",stampOut=b-.9,off=[[1.7,1],[3.0,2],[4.2,3]],
 say=[dict(t="We closed an hour ago. 🙂",at=.5,out=b-.1,x=270,y=478,tail="l",fs=48)],
 mood=dict(t=[[0,'cheese'],[3.0,'nerv']],y=[[0,'cheese'],[1.7,'nerv']],k=[[0,'cheese']],n=[[0,'dead']]),
 ang=[-4,2,3,0],focus=[[0,540,930,1.34],[1.4,540,960,1.18],[3.2,540,1000,1.04],[b,540,1000,1.0]])
b2=round(b+1.55,3)
X(t0=b,kind="sofashop",mode="empty",capY=1462,cy=960,k="FRIDAY",time="OLD SOFA: GONE",ang=[3,1,-2,0],focus=[[0,540,1050,1.0],[1.6,540,1130,1.14]])
c=D('m1',.3)
X(t0=b2,kind="sofashop",mode="shop",capY=1462,cy=1000,off0=3,off=[[.9,4],[1.6,5]],mood=dict(t=[[0,'dead'],[.35,'sideR']],y=[[0,'dead'],[.5,'sideL']],k=[[0,'wow'],[1.2,'cheese']],n=[[0,'dead'],[1.2,'sideL']]),
 say=[dict(t="Cash or card? 🙂",at=1.0,out=c-b2-.05,x=330,y=345,tail="l",fs=52)],
 ang=[-3,1,3,0],focus=[[0,540,1120,1.32],[.9,540,1100,1.28],[1.3,540,1060,1.1],[c-b2,540,1050,1.13]])
d=D('m2',.3)
X(t0=c,kind="chat",cap=0,tuft=1,clock="12:05",day="TODAY",ang=[-15,8,-5,5],
 head=dict(k="⏪ REWIND · MONDAY 28 DEC",h="One text. <em>Two phones.</em>",s="Memopai = reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Remind me and Tom tonight at 8: order the sofa 🛋️",at=.8,tm="12:05"),dict(me=0,text="Got it! ✅ Today · 20:00<br>I'll ask Tom to accept.",at=3.6,tm="12:05")])
d2=round(d+1.75,3)
X(t0=d,kind="thread",cap=0,dk=1,atm="hearth",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="TOM'S PHONE · 12:06",time="He taps <em>Accept.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi 👋 You've been invited to a reminder:",rem="🛋️ Order the sofa · today 20:00",tapAt=.8),at=.1,tm="12:06",typ=0)])
f=D('r1',.3)
X(t0=d2,kind="twoping",capY=1500,cy=960,k="TODAY · 20:00",time="Both ping.",msg="🛋️ Order the sofa",pt="20:00",buzzAt=.3,cardY=520,mood=dict(y=[[0,'dead'],[.35,'sideL']],t=[[0,'cheese'],[.35,'sideR']]),
 ang=[-3,1,3,0],focus=[[0,540,960,1.0],[f-d2,540,980,1.06]])
g=D('cta',.3)
X(t0=f,kind="sofashop",mode="home",capY=1462,cy=960,k="SAT 23 JAN · 19:00",time="HOME ✓",stampOut=1.7,nigAt=2.0,
 say=[dict(t="Shh. I missed the ending. 🙂",at=2.45,out=g-f-.05,x=240,y=470,tail="r",fs=48)],
 mood=dict(t=[[0,'cheese'],[2.1,'sideR'],[3.2,'cheese']],y=[[0,'cheese'],[2.1,'sideR'],[3.4,'dead']],k=[[0,'cheese']],n=[[0,'wow']]),
 ang=[4,1,-3,0],focus=[[0,470,1050,1.3],[1.8,560,1000,1.05],[2.8,590,1000,1.04],[g-f,610,1000,1.12]])
X(t0=g,kind="end",leak=1,ps="P.S. Nigel's back next week. 🍿",psAt=1.6)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="sofashop",mode="shop",cy=1190,off0=1,ang=[0,0,0,0],focus=[[0,540,1080,1.04]],mood=dict(t=[[0,'nerv']],y=[[0,'nerv']],k=[[0,'cheese']],n=[[0,'dead']]))
json.dump(dict(theme="pricetag",cover=dict(k="THE SOFA SHOP · AFTER CLOSING",h="Nobody ordered the sofa.<br><em>So you live here now.</em>",size=64,y=290,t=2000.6),
 caps=dict(h1="Nobody ordered the sofa.\nFilm night's *in the shop.*",p1="The old one's gone.\n“I thought *YOU* did it.”",m2="*8pm.* You both get it.",r1="Your own sofa...\n*and Nigel.*",cta="Thought they'd do it?\n*It reminds you both.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
json.dump(1,open("/dev/null","w"));print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
