import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="teaparty",mode="toy",cut=0,capY=1462,cy=960,k="CHRISTMAS DAY · LUNCH",time="13:00",stampOut=2.4,pop=.25,
 mood=dict(m=[[0,'dead']],y=[[0,'nerv']]),
 say=[dict(t="Lovely. Is there a bigger cup? 😐",at=2.2,out=b-.12,x=150,y=650,tail="l",fs=44)],
 ang=[-4,2,3,0],focus=[[0,540,1230,1.6],[1.4,530,1100,1.12],[2.6,540,1010,.97],[b,540,1015,.99]])
c=D('h3',.25)
X(t0=b,kind="teaparty",mode="toy",capY=1462,cy=900,ang=[4,1,-3,0],
 mood=dict(m=[[0,'dead']],y=[[0,'nerv']]),focus=[[0,560,1230,1.9],[1.2,450,1050,1.7],[c-b,400,960,2.1]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Wednesday, 23 December",time="23:52",gap=.5,capY=1462,
 items=[["📝","#f0b429","Notes","dishwasher on!! before bed","Mon"],["🎄","#2fae7a","Family","Lunch at ours at 1 tomorrow 🍗","Tue"]],
 tag="EVERY NIGHT: BED WINS",tagAt=1.6,tagCol="#e8245e",tagY=330,tagX=240)
e=D('s2',.3)
X(t0=d,kind="chat",cap=0,leak=1,clock="20:00",day="TONIGHT",ang=[14,8,4,4],
 head=dict(k="⏪ REWIND · TONIGHT 20:00",h="<em>Just say it.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every night at 22:30, remind me: put the dishwasher on 🍽️",at=.5,tm="20:00"),dict(me=0,text="Got it! ✅<br>Every night · 22:30 🍽️",at=3.2,tm="20:00")])
g=D('s3',.3)
X(t0=e,kind="thread",cap=0,dk=1,atm="frost",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="TONIGHT · 22:30",time="Ping. <em>You press start.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(text="🍽️ Put the dishwasher on",at=.2,tm="22:30",typ=0),
  dict(me=1,text="done 👍",at=1.6,tm="22:31")],
 tag="22:31 · DISHWASHER ON ✓",tagAt=2.4,tagCol="#1f8f5b",tagY=1240,tagX=170)
hh=D('cta',.35)
X(t0=g,kind="teaparty",mode="ok",capY=1462,cy=960,k="CHRISTMAS DAY · PLATES ✓",time="13:00",stampOut=2.4,pop=.2,
 mood=dict(m=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Now THAT'S a gravy boat! 🦃",at=2.2,out=hh-g-.1,x=150,y=650,tail="l",fs=44)],
 ang=[5,1,-4,0],focus=[[0,540,1240,1.7],[1.4,530,1100,1.12],[2.6,540,1010,.97],[hh-g,540,1015,.99]])
X(t0=hh,kind="end",leak=1,ps="P.S. Grandad kept the teacup. ☕",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="teaparty",mode="toy",cy=960,ang=[0,0,0,0],focus=[[0,540,800,1.0]],mood=dict(m=[[0,'dead']],y=[[0,'nerv']]))
json.dump(dict(theme="teatime",cover=dict(k="CHRISTMAS LUNCH · 13:00",h="Nobody put the dishwasher on.<br><em>So: the toy tea set.</em>",size=92,y=360,t=2000.55),
 caps=dict(h1="No dishwasher. So lunch is on\n*the toy tea set.*",h2="Grandad’s gravy:\n*a thimble teacup.*",h3="“I’ll put it on *before bed.*”\nThen bed won.",s3="Christmas Day:\n*real plates.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
