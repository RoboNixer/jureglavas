import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
WM=dict(g=[[0,'dead']],y=[[0,'nerv']])
b=D('h2',.2)
X(t0=0,kind="drip",mode="wet",cut=0,capY=1462,cy=960,k="CHRISTMAS NIGHT",time="20:45",stampOut=2.6,grow=[.7,.9,0,4],yIn=[1.3,.7],mood=WM,
 say=[dict(t="Is it meant to rain indoors, love? ☂️",at=0.02,out=b-.12,x=150,y=470,tail="l",fs=42)],
 ang=[-4,2,3,0],focus=[[0,470,700,1.45],[1.5,520,880,1.08],[2.8,540,990,.97],[b,540,1000,.98]])
c=D('h3',.25)
X(t0=b,kind="drip",mode="wet",capY=1462,cy=900,grow=[.9,1,0,3],mood=WM,ang=[4,1,-3,0],
 focus=[[0,930,760,1.9],[1.8,420,780,1.65],[3.2,440,800,1.6],[c-b,690,880,1.75]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Friday, 25 December",time="20:46",gap=.5,capY=1462,
 items=[["🛁","#3aa8e8","Home insurance","Water damage claim #1 ✓","14 Nov"],["💬","#e8245e","Mum","Did you fix the ceiling? 🙃","20 Nov"]],
 tag="“ONE MINUTE.” AGAIN.",tagAt=1.7,tagCol="#e8245e",tagY=330,tagX=220)
e=D('s2',.3)
X(t0=d,kind="chat",cap=0,leak=1,suds=1,clock="20:00",day="TONIGHT",ang=[14,8,4,4],
 head=dict(k="⏪ REWIND · TONIGHT 20:00",h="<em>Taps on. Text it.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="In 15 minutes, remind me: turn the bath off 🛁",at=.5,tm="20:00"),dict(me=0,text="Got it! ✅<br>Tonight · 20:15 🛁",at=3.4,tm="20:00")])
g=D('s3',.3)
X(t0=e,kind="thread",cap=0,dk=1,atm="hearth",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="TONIGHT · 20:15",time="Ping. <em>Taps off.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(text="🛁 Turn the bath off",at=.2,tm="20:15",typ=0),
  dict(me=1,text="off ✅ perfect 👌",at=1.6,tm="20:16")],
 tag="20:16 · BATH OFF ✓",tagAt=2.3,tagCol="#1f8f5b",tagY=1240,tagX=170)
hh=D('cta',.35)
X(t0=g,kind="drip",mode="dry",capY=1462,cy=960,k="CHRISTMAS NIGHT · DRY ✓",time="20:45",stampOut=2.6,mood=dict(g=[[0,'cheese']],y=[[0,'cheese']]),
 say=[dict(t="Now THIS is a cosy film. 🎄",at=2.0,out=hh-g-.1,x=150,y=560,tail="l",fs=44)],
 ang=[5,1,-4,0],focus=[[0,560,520,1.5],[1.6,530,900,1.06],[2.8,540,990,.97],[hh-g,540,1000,.99]])
X(t0=hh,kind="end",leak=1,ps="P.S. Gran's keeping the umbrella. Just in case. ☂️",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="drip",mode="wet",cy=1080,ang=[0,0,0,0],focus=[[0,540,800,.94]],mood=WM)
json.dump(dict(theme="droplet",cover=dict(k="CHRISTMAS NIGHT · 20:45",h="You ran a bath.<br><em>Then: one minute of the film.</em>",size=90,y=340,t=2000.6),
 caps=dict(h1="You ran a bath... then sat down\nfor *one minute* of the film.",h2="40 minutes later:\n*rain on the tree.*",h3="“One minute of the film.”\nAlways *forty.*",s3="Same sofa.\n*Dry ceiling.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
