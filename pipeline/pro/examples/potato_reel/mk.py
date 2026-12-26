import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
MISS={0:[[0,'nerv']],1:[[0,'dead']],2:[[0,'nerv']]}
b=D('h2',.2)
X(t0=0,kind="bday",mode="miss",cut=0,capY=1462,cy=960,k="TOMORROW · IF YOU FORGET",time="19:30",stampOut=2.4,mood=MISS,
 say=[dict(t="A roast potato. Lovely. 🙂",at=0.02,out=b-.12,x=170,y=520,tail="l",fs=46)],
 ang=[-4,2,3,0],focus=[[0,540,1230,1.5],[1.6,540,1120,1.15],[3.0,540,1000,.97],[b,540,1000,.98]])
c=D('h3',.25)
X(t0=b,kind="bday",mode="miss",capY=1462,cy=900,mood={0:[[0,'nerv'],[1.4,'sideR']],1:[[0,'dead']],2:[[0,'sideL']]},ang=[4,1,-3,0],
 focus=[[0,540,1330,2.3],[1.4,540,1300,2.0],[2.2,290,1090,1.75],[c-b,790,1090,1.75]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Sunday, 27 December",time="19:31",gap=.5,capY=1462,
 items=[["📝","#ffb020","Notes","Ella bday 27th!! (after Xmas)","2 Dec"],["💬","#e8245e","Ella","Thanks for the... potato 🥔🙂","now"]],
 tag="EVERY YEAR.",tagAt=1.6,tagCol="#e8245e",tagY=330,tagX=220)
e=D('s2',.3)
X(t0=d,kind="chat",cap=0,leak=1,party=1,clock="20:00",day="TONIGHT · SAT 26 DEC",ang=[14,8,4,4],
 head=dict(k="TONIGHT · FIX IT",h="<em>One text. Three phones.</em>",s="Memopai = reminders in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Remind me, Mum and Dad tomorrow at 10: it's Ella's birthday 🎂 get the cake!",at=.5,tm="20:00"),
       dict(me=0,text="Got it! ✅ I'll ask Mum and Dad to accept.<br>Sun 27 Dec · 10:00 🎂",at=3.0,tm="20:00")])
e2=e+1.9
X(t0=e,kind="thread",cap=0,dk=1,atm="hearth",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="MUM'S PHONE · 20:01",time="She taps <em>Accept.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi 👋 Your child asked me to remind you:",rem="🎂 Ella's birthday · tomorrow 10:00",tapAt=.8),at=.1,tm="20:01",typ=0)])
g=D('s3',.3)
X(t0=e2,kind="chat",cut=0,cap=0,party=1,clock="10:00",day="SUN 27 DEC",ang=[-8,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="SUNDAY · 10:00",h="Ping. <em>All three.</em>",at=.1),notif=["10:00","🎂 It's Ella's birthday! Get the cake"],notifAt=.25,
 msgs=[dict(me=1,text="Remind me, Mum and Dad tomorrow at 10: it's Ella's birthday 🎂 get the cake!",at=-1,tm="20:00"),
       dict(me=0,text="Got it! ✅ I'll ask Mum and Dad to accept.<br>Sun 27 Dec · 10:00 🎂",at=-1,tm="20:00"),
       dict(me=1,text="on it 🏃🎂",at=1.3,tm="10:01")])
hh=D('cta',.35)
X(t0=g,kind="bday",mode="ok",capY=1462,cy=960,k="SUNDAY · 19:30 · SORTED ✓",time="19:30",stampOut=2.4,
 say=[dict(t="A real cake?! 🎂",at=1.6,out=hh-g-.1,x=200,y=520,tail="l",fs=48)],
 ang=[5,1,-4,0],focus=[[0,540,1260,1.8],[1.4,540,1100,1.2],[2.6,540,1000,.97],[hh-g,540,1000,.99]])
X(t0=hh,kind="end",leak=1,ps="P.S. The potato says happy birthday too. 🥔",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="bday",mode="miss",cy=1040,ang=[0,0,0,0],focus=[[0,540,1080,.92]],mood=MISS)
json.dump(dict(theme="crown",cover=dict(k="TOMORROW · 19:30",h="Her birthday cake:<br><em>a roast potato.</em>",size=96,y=340,t=2000.6),
 caps=dict(h1="Her birthday's *tomorrow.*\nEvery year: remembered at dinner.",h2="One candle...\nin a *cold roast potato.*",h3="“After Christmas,\nI'll sort a *cake.*”",s3="Same table.\n*Real cake.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
