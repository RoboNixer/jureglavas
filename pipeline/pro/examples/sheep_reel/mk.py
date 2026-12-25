import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="tagwall",capY=1462,cy=960,k="SHEEP · FACE MEMORY",time="50 FACES",src="Nature · 2001 · Cambridge",srcAt=1.8,srcY=684,by=1090,
 count=[0,50,""],k2="FACES REMEMBERED",cY=452,markAt=.15,gap=.042,seal=dict(t="2 YEARS ✓",at=2.45,y=1235,fs=104),
 ang=[-6,8,4,2],focus=[[0,540,1060,1.12],[1.6,540,1050,1.04],[b,540,1040,1.0]])
c=D('h3',.25)
X(t0=b,kind="stamp",atm="violet",obj="calendar",dayname="SUNDAY",daynum="27",month="DECEMBER",k="IN TWO DAYS",time="Maja’s birthday 🎂",tag="FORGOTTEN",tagAt=1.4,tagY=1120,tagX=330,capY=1462)
d=D('h4',.25)
X(t0=c,kind="stamp",atm="dark",obj="calendar",dayname="XMAS → NEW YEAR",daynum="27",month="THE LOST DAY",k="25 · 26 · 27 · 31",time="It gets lost.",capY=1462)
f=D('s1',.3)
X(t0=d,kind="lock",date="Monday, 28 December",time="10:14",gap=1.0,capY=1462,
 items=[["💬","#25d366","You → Maja","HAPPY BELATED!! 🙈🎂","10:02"],["💬","#d81b72","Maja","haha it's fine 🙂","10:14"]],
 tag="ONE DAY LATE",tagAt=2.3,tagCol="#e8304a",tagY=330,tagX=300)
g=D('s2',.3)
X(t0=f,kind="chat",party=1,cap=0,leak=1,clock="10:05",day="TODAY · FRI 25 DEC",ang=[-14,8,-4,4],
 head=dict(k="⏪ BACK TO TODAY · FRI 25 DEC",h="Text it <em>now.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Sunday at 9, remind me: Maja's birthday, call her 🎂",at=.4,tm="10:05"),dict(me=0,text="Got it! ✅<br>Sun 27 Dec · 09:00<br>Call Maja 🎂",at=1.75,tm="10:05")])
hh=D('s3',.3)
X(t0=g,kind="lock",date="Sunday, 27 December",time="09:00",gap=1.0,capY=1462,items=[["🎂","#25d366","Memopai","Maja's birthday: call her 🎂","now"]],
 tag="09:02 · YOU CALLED FIRST ✓",tagAt=1.5,tagCol="#1f8f5b",tagY=1240,tagX=170)
ii=D('cta',.35)
X(t0=hh,kind="tagwall",md="day",lit=1,capY=1462,cy=960,k="THE SHEEP: 50",time="YOU: 1 ✓",by=1090,hero=dict(t="ON TIME",sub="MAJA · 27 DEC",col="#2fd67b",at=.6),
 ang=[5,6,-4,2],focus=[[0,540,1060,1.1],[ii-hh,540,1050,1.0]])
X(t0=ii,kind="end",leak=1,ps="P.S. The sheep sent a card. 🐑",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="tagwall",lit=1,by=1150,cy=1000,ang=[0,4,0,4],focus=[[0,540,1040,1.0]])
json.dump(dict(theme="eartag",cover=dict(k="A SHEEP: 50 FACES · 2 YEARS",h="You: one birthday.<br><em>Two days.</em>",size=104,y=290,t=2000.55),
 caps=dict(h1="A sheep: 50 faces, 2 years.\n*You: 1 birthday, 2 days.*",h2="Your best friend’s birthday?\n*Gone by Sunday.*",h3="The 27th.\n*Lost in the Christmas gap.*",h4="Monday: “Happy belated!”\n*“haha it’s fine 🙂”*",s1="Text it now,\n*like you’d text a friend.*",s2="Sunday, 9:00. It pings.\n*You call her first.*",s3="50 faces for the sheep.\n*1 birthday for you. On time.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
