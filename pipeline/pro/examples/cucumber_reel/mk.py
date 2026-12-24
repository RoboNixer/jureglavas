import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="deerhearth",mode="cuc",capY=1462,cy=1060,k="TONIGHT · IF YOU FORGET",time="21:40",raiseAt=.5,kx=350,px=600,ps=.85,
 mood=dict(k=[[0,'dead']],y=[[0,'nerv']]),
 say=[dict(t="That's a cucumber, Dad. 😐",at=1.9,out=b-.12,x=170,y=560,tail="l",fs=46)],
 ang=[-5,1,4,0],focus=[[0,300,1150,1.7],[1.2,320,1160,1.5],[2.6,540,1180,1.0],[b,545,1185,1.03]])
c=D('h3',.25)
X(t0=b,kind="deereye",capY=1462,cy=960,k="ARCTIC REINDEER",time="GOLD → BLUE",src="National Geographic · UCL · Science News",srcAt=.5,
 shiftAt=1.4,shiftDur=1.8,chipY=1250,ang=[0,0,0,0],focus=[[0,540,980,1.35],[c-b,540,990,1.12]])
d=D('h4',.25)
X(t0=c,kind="deerhearth",mode="cuc",capY=1462,cy=1000,raiseAt=-5,kx=350,px=600,ps=.85,
 mood=dict(k=[[0,'dead']],y=[[0,'nerv']]),
 ang=[4,2,-3,0],focus=[[0,260,1130,1.95],[d-c,300,1150,1.75]])
f=D('s1',.3)
X(t0=d,kind="lock",date="Thursday, 24 December",time="13:40",gap=.5,capY=1462,
 items=[["💬","#d81b72","Lena","Passing the shop at 2, need anything? 🛒","1h"],["🏪","#e07a1e","Corner shop","Christmas Eve: open till 3 🎄","9:00"],["📝","#64748b","Your notes","carrots for reindeer!!","Mon"]],
 tag="STILL NO CARROTS",tagAt=1.3,tagCol="#e8304a",tagY=330,tagX=300)
g=D('s2',.35)
X(t0=f,kind="chat",snowmit=1,cap=0,leak=1,clock="13:41",day="TODAY",ang=[14,8,4,4],
 head=dict(k="NOW · THU 24 DEC",h="It pings <em>her</em> phone.",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Remind Lena at 2: buy carrots for the reindeer 🥕",at=.45,tm="13:41"),dict(me=0,text="Got it! ✅<br>I’ll remind Lena<br>Today · 14:00 🥕",at=2.0,tm="13:41")])
e2=L['s2']['t0']+1.55
X(t0=g,kind="thread",cap=0,dk=1,atm="snowdawn",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="LENA’S PHONE · 13:42",time="She taps <em>Accept.</em> Once.",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request · no app needed",text="Hi Lena 👋 Your partner asked me to remind you:",rem="🥕 Buy carrots for the reindeer · 14:00",tapAt=.95),at=.15,tm="13:42",typ=0)])
hh=D('s3',.3)
X(t0=e2,kind="lock",date="Thursday, 24 December",time="14:00",gap=1.2,capY=1462,items=[["🥕","#25d366","Memopai","Buy carrots for the reindeer 🥕","now"]],tag="14:10 · LENA BOUGHT THEM ✓",tagAt=1.3,tagCol="#1f8f5b",tagY=1240,tagX=170)
ii=D('cta',.35)
X(t0=hh,kind="deerhearth",mode="ok",capY=1462,cy=1000,px=600,ps=.85,k="TONIGHT · SORTED ✓",time="21:40",stampOut=2.4,kx=350,
 mood=dict(k=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Real carrots! 🥕",at=1.3,out=3.3,x=200,y=560,tail="l",fs=48)],
 ang=[5,1,-4,0],focus=[[0,560,1310,1.8],[1.2,520,1250,1.4],[2.6,540,1180,1.0],[ii-hh,545,1185,1.04]])
X(t0=ii,kind="end",leak=1,ps="P.S. Their eyes: still blue. 🦌",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="deerhearth",mode="cuc",cy=1080,raiseAt=.5,kx=350,px=600,ps=.85,ang=[0,0,0,0],focus=[[0,520,1180,1.08]],mood=dict(k=[[0,'dead']],y=[[0,'nerv']]))
json.dump(dict(theme="gifttag",cover=dict(k="REINDEER CARROTS: FORGOTTEN",h="So they’re getting<br>a <em>cucumber.</em>",size=88,y=290,t=2000.55),
 caps=dict(h1="Forget the reindeer carrots...\n*“They love cucumber.”*",h2="Reindeer change in winter.\n*Eyes: gold... to blue.*",h3="Their eyes change.\n*Their dinner doesn’t.*",h4="And all day you said:\n*“later.”*",s1="Remind Lena at 2.\n*She’s passing the shop.*",s2="Lena taps *Accept.*\n14:00: *carrots bought.*",s3="Real carrots.\n*The cucumber? Your snack.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
