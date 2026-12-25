import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="guitar",capY=1462,cy=960,k="YOUR CHRISTMAS GUITAR",time="February: coat rack 🧥",
  ang=[-8,6,6,2],focus=[[0,540,820,1.25],[1.8,540,900,1.08],[b,540,960,1.0]],seal=dict(t="DAY 9 · GAVE UP",at=2.6,y=1240,fs=86,col="#ff4a5e"))
c=D('h3',.25)
X(t0=b,kind="habit66",capY=1462,cy=960,by=1070,src="UCL · Lally et al. · 2010",srcAt=.4,srcY=572,
  count=[0,66," DAYS"],k2="TO A NEW HABIT · ON AVERAGE",cY=318,markAt=1.1,gap=.045,myth=20,mythAt=3.7,mythY=652,mythT="21 DAYS? MYTH. ✗",
  ang=[6,6,-4,2],focus=[[0,540,1000,1.12],[c-b,540,1000,1.0]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Saturday, 9 January",time="21:40",gap=1.0,capY=1462,
  items=[["🎸","#e94e3c","Mum","How's the guitar going? 🎸🙂","21:38"],["📝","#f2c14e","Notes","practise guitar!! (day 9?)","Sat"]],
  tag="DAY 9 · FORGOTTEN",tagAt=2.4,tagCol="#e8304a",tagY=330,tagX=300)
f=D('s2',.3)
X(t0=d,kind="chat",party=1,cap=0,leak=1,knit=1,clock="18:02",day="TONIGHT · FRI 25 DEC",ang=[-14,8,-4,4],
  head=dict(k="TONIGHT · CHRISTMAS DAY",h="Say it <em>once.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
  msgs=[dict(me=1,text="From 1 Jan, every day at 7pm, remind me: 10 minutes of guitar 🎸",at=.4,tm="18:02"),
        dict(me=0,text="Got it! ✅<br>Every day · 19:00<br>From Fri 1 Jan · until you say stop",at=1.6,tm="18:02")])
g=D('s3',.3)
X(t0=f,kind="habit66",capY=1462,cy=960,by=1070,count=[0,40," DAYS"],k2="EVERY DAY · 19:00 · YOU PLAY",cY=318,markAt=1.6,gap=.04,upto=40,
  pings=[dict(t="🎸 10 minutes of guitar",time="19:00",at=.15,y=330,out=1.4)],ang=[-6,4,4,2],focus=[[0,540,1060,1.1],[g-f,540,1040,1.0]])
hh=D('cta',.35)
X(t0=g,kind="guitar",mode="ok",capY=1462,cy=960,k="SUNDAY 7 MARCH",time="Day 66 ✓",ang=[6,6,-6,2],focus=[[0,540,900,1.18],[hh-g,540,960,1.0]],
  seal=dict(t="HABIT ✓",at=1.0,y=1250,fs=110,col="#2fd67b"))
X(t0=hh,kind="end",leak=1,ps="P.S. The coat found a hook. 🧥",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="guitar",cy=960,ang=[0,4,0,4],focus=[[0,540,960,1.0]])
out=dict(theme="fret",cover=dict(k="YOUR CHRISTMAS GUITAR",h="By February:<br><em>a coat rack.</em>",size=108,y=290,t=2000.55),
 caps={"h1":"A guitar for Christmas.\n*By February: a coat rack.*","h2":"A new habit: *66 days.*\nNot 21.","h3":"Until then, you have to remember.\n*Day 9: you didn’t.*",
 "s1":"Text it tonight,\n*like you’d text a friend.*","s2":"Every day, 19:00: ping.\n*You play 10 minutes.*","s3":"Day 66.\n*A guitar again.*"},scenes=sc)
json.dump(out,open('scenes.json','w'),ensure_ascii=False,indent=1)
