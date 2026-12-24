import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="fisheve",mode="fing",cut=0,capY=1462,cy=960,k="CHRISTMAS EVE · THE FISH",time="19:30",stampOut=2.4,pop=.25,
 mood=dict(m=[[0,'dead']],y=[[0,'nerv']]),
 say=[dict(t="That’s fish fingers, love. 🐟",at=2.0,out=b-.12,x=150,y=650,tail="l",fs=46)],
 ang=[-4,2,3,0],focus=[[0,540,1230,1.6],[1.4,530,1100,1.12],[2.6,540,1010,.97],[b,540,1015,.99]])
c=D('h3',.25)
X(t0=b,kind="fisheve",mode="fing",capY=1462,cy=900,ang=[4,1,-3,0],
 mood=dict(m=[[0,'dead']],y=[[0,'nerv']]),focus=[[0,560,1230,2.0],[.9,540,1200,1.9],[c-b,330,1000,2.05]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Thursday, 24 December",time="14:05",gap=.5,capY=1462,
 items=[["🐟","#1f6fb8","Fish market","Christmas Eve: closed from 2pm","now"],["📝","#f0b429","Notes","get the fish tmrw!!","Mon"]],
 tag="STILL NO FISH",tagAt=1.6,tagCol="#e8304a",tagY=330,tagX=300)
e=D('s2',.3)
X(t0=d,kind="chat",ice=1,cap=0,leak=1,clock="12:00",day="TODAY",ang=[14,8,4,4],
 head=dict(k="⏪ REWIND · TODAY 12:00",h="<em>Just say it.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="At 1, remind me: pick up the fish for Mum 🐟",at=.5,tm="12:00"),dict(me=0,text="Got it! ✅<br>Today · 13:00 🐟",at=2.6,tm="12:00")])
g=D('s3',.3)
X(t0=e,kind="thread",cap=0,dk=1,atm="frost",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="TODAY · 13:00",time="One word: <em>snooze.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(text="🐟 Pick up the fish for Mum",at=.15,tm="13:00",typ=0),
  dict(me=1,text="snooze",at=1.35,tm="13:00"),
  dict(text="⏰ Snoozed. Back at 13:10.",at=2.1,tm="13:00",typ=0),
  dict(text="🐟 Pick up the fish for Mum",at=3.5,tm="13:10",typ=0)],
 tag="13:40 · FISH BOUGHT ✓",tagAt=4.6,tagCol="#1f8f5b",tagY=1240,tagX=190)
hh=D('cta',.35)
X(t0=g,kind="fisheve",mode="ok",capY=1462,cy=960,k="CHRISTMAS EVE · FISH ✓",time="19:30",stampOut=2.4,
 mood=dict(m=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Now THAT’S a fish! 🐟",at=2.3,out=hh-g-.1,x=150,y=650,tail="l",fs=46)],
 ang=[5,1,-4,0],focus=[[0,540,1240,1.7],[1.4,530,1100,1.12],[2.6,540,1010,.97],[hh-g,540,1015,.99]])
X(t0=hh,kind="end",leak=1,ps="P.S. You’re on fish duty again next year. 🐟",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="fisheve",mode="fing",cy=960,ang=[0,0,0,0],focus=[[0,540,1060,1.04]],mood=dict(m=[[0,'dead']],y=[[0,'nerv']]))
json.dump(dict(theme="placecard",cover=dict(k="ONE JOB: THE FISH",h="Mum got<br><em>fish fingers.</em>",size=104,y=430,t=2000.55),
 caps=dict(h1="One job: the fish.\n*So... it’s fish fingers.*",h2="You even made them\n*look like a fish.*",h3="“I’ll get it *tomorrow.*”\nThe market shut at 2.",s3="A real fish tonight.\n*And Mum’s smiling.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
