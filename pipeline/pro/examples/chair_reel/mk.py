import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','h3','s1','s2','s3','cta']}
sc=[];X=lambda **k:sc.append(k)
LF=dict(cy=980,ang=[-4,1,4,0],wob=[],mood=dict(g=[[0,'cheese']],b=[[0,'nerv']],y=[[0,'dead']],d=[[0,'wow']]))
RT=dict(cy=980,ang=[4,1,-4,0],mood=dict(g=[[0,'cheese']],b=[[0,'cheese']]))
X(t0=0,kind="chairsplit",cut=0,capY=1458,div0=545,labAt=-1,left=dict(LF,focus=[[0,560,1210,1.3],[4.8,550,1190,1.4]]),right=dict(RT,focus=[[0,480,1190,1.2],[4.8,480,1180,1.3]]))
X(t0=st['h2'],kind="chairroom",ok=0,capY=1458,cy=1000,ang=[-6,2,5,0],wob=[1.4],
  mood=dict(g=[[0,'cheese'],[1.5,'wow']],b=[[0,'nerv'],[1.5,'dead']],y=[[0,'dead']],d=[[0,'sideR']]),
  focus=[[0,470,1240,2.0],[1.2,510,1200,1.6],[2.8,540,1150,1.25]],say=[dict(t="Very comfy, dear. 😊",at=.6,x=560,y=560,tail="l",fs=46,out=2.2)])
X(t0=st['h3'],kind="thread",cap=0,atm="sunday",group=dict(name="Marko 🎅",sub="online",av="🧔"),k="YOUR BROTHER · 3 REMINDERS",time="He said: <em>yeah yeah.</em>",ang=[-6,5,3,2],
  msgs=[dict(date="20 November",at=-1),dict(me=1,text="Don't forget the 4 folding chairs for Christmas 🪑",at=-1,tm="18:02"),dict(date="10 December",at=.3),dict(me=1,text="CHAIRS 🪑🪑🪑🪑",at=.5,tm="09:15"),dict(date="23 December",at=1.1),dict(me=1,text="chairs??",at=1.3,tm="22:40"),dict(text="yeah yeah 👍",at=2.1,tm="23:58",typ=0)])
X(t0=st['s1'],kind="chat",fold=1,cap=0,leak=1,clock="19:20",day="SAT",ang=[-16,10,-5,6],head=dict(k="TODAY · SAT 19 DEC",h="Tell Memopai.",s="Memopai = a reminder friend in WhatsApp",at=.1),
  msgs=[dict(me=1,text="On 24 Dec at 10:00, remind Marko: bring the 4 folding chairs 🪑",at=1.2,tm="19:20"),dict(me=0,text="Got it! ✅ I'll ask Marko to accept.<br>Thu 24 Dec · 10:00 · 🪑",at=3.2,tm="19:20")])
X(t0=st['s2'],kind="thread",dk=1,cap=0,atm="ledroom",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="MARKO'S PHONE",time="He taps <em>Accept.</em> Once.",ang=[7,6,-2,2],
  msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Marko 👋 Your sister asked me to remind you:",rem="🪑 Bring the 4 folding chairs · Thu 24 Dec · 10:00",tapAt=1.0),at=.2,tm="19:21",typ=0),
        dict(date="Thursday 24 December",at=2.1),dict(text="⏰ 10:00 · Bring the 4 folding chairs 🪑",at=2.4,tm="10:00",typ=0)])
X(t0=st['s3'],kind="chairsplit",capY=1390,leak=1,div0=545,div1=0,divAt=.3,divDur=.7,left=dict(LF,focus=[[0,550,1190,1.4]]),
  right=dict(RT,bring=1,bringAt=.5,plopAt=2.1,mood=dict(g=[[0,'wow'],[2.3,'cheese'],[3.2,'dead']],b=[[0,'cheese']],y=[[0,'cheese']],d=[[0,'cheese']]),focus=[[0,500,1180,1.3],[1.0,560,1150,1.15],[3.0,500,1170,1.35]]))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. Gran still asks for him. 🪑",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="chairsplit",labAt=99,div0=545,left=dict(LF,cy=1260,focus=[[0,560,1210,1.25]]),right=dict(RT,cy=1260,focus=[[0,480,1190,1.15]]))
json.dump(dict(theme="fold",cover=dict(k="CHRISTMAS LUNCH",h="He forgot the chairs.<br><em>So he's the chair.</em>",size=92,y=520,t=2000.9),
 caps=dict(h1="Your brother promised to bring the chairs.\n*So this year… he's the chair.*",h2="Gran says he's comfy.\nBit *wobbly* on the left.",s3="Same lunch. *Real chairs.*\nGran's a little disappointed."),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
