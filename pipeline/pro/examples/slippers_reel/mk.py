import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,kind="schoolgate",mode="slip",capY=1462,cy=960,k="FIRST DAY BACK",time="TUE 5 JAN · 08:45",stampOut=b-.9,
 say=[dict(t="Everyone's looking at<br>my feet, Mum. 😐",at=.05,out=b-.05,x=170,y=600,tail="r",fs=48)],mood=dict(m=[[0,'dead']]),
 ang=[-5,2,4,0],focus=[[0,540,1120,1.04],[1.6,540,1160,1.08],[b,540,1260,1.2]])
c=D('f1',.3)
X(t0=b,kind="lock",capY=1462,date="Monday, 4 January",time="21:40",gap=.8,
 items=[["📝","#ffc83a","Notes","Mia's school shoes!! (after Xmas)","23 Dec"],["👟","#2c6be8","Shoe shop","Closed now · opens 9:00","21:00"]],
 tag="STILL NOT BOUGHT",tagAt=round(L['h2']['t1']-b-1.5,2),tagCol="#e8304a",tagY=330,tagX=220)
d=D('f2',.3)
X(t0=c,kind="acorns",capY=1462,cy=960,k="FUN FACT · ONE JAY",time="ONE AUTUMN",src="BTO · Univ. of Oxford",srcAt=1.4,cY=560,k2="ACORNS BURIED · ONE JAY",
 count=[0,5000,.3,2.8],markAt=.2,gap=.13,n=22,jayS=1.25,jay=[[0,190],[d-c,880]],ang=[-6,6,4,2],focus=[[0,540,1000,1.06],[d-c,540,980,1.0]])
yb=round(L['f2']['t0']+1.85,3)
X(t0=d,kind="acorns",capY=1462,cy=960,k="THE ONES IT FORGETS",time="→ OAK TREES",cY=470,ctAt=99,n=22,dug=[0,1,3,4,5,6,8,9,10,11,13,14,15,16,18,19,20,21],
 grow=dict(idx=[2,7,12,17],at=.15,dur=yb-d-.3,yrs=[1,80]),jay=[[0,880],[yb-d,700]],jayS=1.1,ang=[4,8,-3,2],focus=[[0,540,1100,1.02],[yb-d,540,900,.96]])
e=D('s1',.3)
X(t0=yb,kind="schoolgate",mode="slip",capY=1462,cy=960,k="YOURS",time="→ SLIPPERS",walk=0,mood=dict(m=[[0,'sideL']]),
 ang=[3,4,-2,0],focus=[[0,540,1300,1.7],[e-yb,540,1260,1.45]])
f=D('s2',.3)
MSG="Saturday at 10, remind Dan: school shoes for Mia 👟";REP="Got it! ✅<br>I'll ask Dan to accept<br>Sat 2 Jan · 10:00 👟"
X(t0=e,kind="chat",cap=0,clock="20:14",day="TONIGHT · SAT 26 DEC",ang=[-16,9,-5,5],
 head=dict(k="⏪ TONIGHT · SAT 26 DEC",h="Remind <em>Dan.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text=MSG,at=.45,tm="20:14"),dict(me=0,text=REP,at=2.3,tm="20:14")])
g1=round(L['s2']['t0']+1.6,3)
X(t0=f,kind="thread",cap=0,dk=1,atm="frost",group=dict(name="Memopai",sub="Dan's phone",av="🔔"),k="DAN'S PHONE",time="TONIGHT",
 msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Dan 👋 Mia's mum asked me to remind you:",rem="👟 School shoes for Mia · Sat 2 Jan 10:00",tapAt=.75),at=.15,tm="20:15",typ=0)])
g=D('s3',.3)
X(t0=g1,kind="lock",capY=1462,date="Saturday, 2 January",time="10:00",gap=.8,items=[["👟","#25d366","Memopai","School shoes for Mia 👟","now"]],
 tag="10:20 · DAN TAKES HER ✓",tagAt=1.4,tagCol="#1f8f5b",tagY=1240,tagX=170)
hh=D('cta',.35)
X(t0=g,kind="schoolgate",mode="ok",capY=1462,cy=960,k="SAME GATE ✓",time="TUE 5 JAN · 08:45",stampOut=2.2,mood=dict(m=[[0,'cheese']]),
 say=[dict(t="New shoes, Mum! 👟",at=.5,out=hh-g-.1,x=190,y=640,tail="r",fs=50)],
 ang=[5,2,-4,0],focus=[[0,540,1300,1.4],[1.6,540,1140,1.05],[hh-g,540,1120,1.0]])
X(t0=hh,kind="end",leak=1,ps="P.S. Dan's wearing the slippers now. 🦌",psAt=1.4)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,focus=[[0,540,1180,1.02]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="satchel",cover=dict(k="FIRST DAY BACK AT SCHOOL",h="...and she's in her <em>reindeer slippers.</em>",size=96,y=290,t=2000.55,shade=1,shadeCol="31,44,90"),
 caps=dict(h1="First day back at school.\n*In reindeer slippers.*",h2="“After Christmas.”\n*Still not bought.*",f1="One jay buries\n*about 5,000 acorns a year.*",f2="Forgotten acorns: oak trees.\n*Yours: slippers.*",s1="Tonight: *remind Dan.*\nSaturday, 10:00.",s2="He taps Accept once.\n*Saturday: ping. He takes her.*",s3="Tuesday: new shoes.\n*The reindeer stay home.*",cta="Remind them, not just you.\n*Text Memopai.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
