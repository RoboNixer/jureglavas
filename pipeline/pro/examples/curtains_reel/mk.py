import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
def W(t,frac): l=L[t];return l['t0']+(l['t1']-l['t0'])*frac
b=D('h2',.25);c=D('h3',.25);d=D('m1',.25);e=D('m2',.3);f=D('r1',.3);g=D('cta',.3)
LAB=["WITHOUT 😩","WITH Memopai 😌"]
# 1+2: full screen WITHOUT, then the pole slides up and shows WITH
X(t0=0,cut=0,kind="curtsplit",capY=1462,div=[[0,1965],[b,1965],[b+.75,880]],labs=LAB,
 top=dict(k="MONDAY 4 JAN",time="07:50",stampOut=b-.1,cyk=[[0,1110],[b,1110],[b+.75,603]],ang=[-3,1,3,0],
  focus=[[0,540,1110,1.2],[1.5,540,1050,1.06],[b,540,1040,1.0],[b+.75,540,990,.92],[c,540,990,.95]],
  say=[dict(t="Lovely curtains. 🙂",at=.5,out=b-.1,x=300,y=440,tail="r",fs=50)],
  mood=dict(y=[[0,'nerv'],[2.6,'sideR'],[3.6,'nerv']],d=[[0,'nerv'],[2.6,'sideL'],[3.6,'nerv']],c=[[0,'dead']],l=[[0,'cheese']])),
 bot=dict(cy=1228,ang=[3,1,-3,0],focus=[[0,540,1000,.86],[b,540,1000,.86],[c,540,1000,.9]],mood=dict(c=[[0,'sideL']])))
X(t0=c,kind="washday",mode="pile",capY=1490,cy=1090,k="⏪ SATURDAY",time="“After this one.”",stampOut=d-c-.05,pre=8,dropGap=.075,eps=[0,.95,1.75,2.5],still=3.0,
 ang=[-4,2,4,0],focus=[[0,520,1080,1.22],[1.6,540,1000,1.02],[d-c,545,960,1.08]])
X(t0=d,kind="chat",cap=0,poppyb=1,clock="16:20",day="SATURDAY",ang=[-14,9,-5,5],
 head=dict(k="⏪ THIS TIME · ONE TEXT EACH",h="Wash on. <em>Hung up.</em>",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Saturday at 5pm, remind me: wash on 🧺",at=.6,tm="16:20"),dict(me=0,text="Got it! ✅ Sat · 17:00 🔁",at=1.9,tm="16:20"),
  dict(me=1,text="Remind Nina Saturdays at 7pm: hang it up 👕",at=round(W('m1',.62)-d,2),tm="16:21"),dict(me=0,text="Got it! ✅ I'll ask Nina to accept.",at=round(W('m1',.62)-d+1.3,2),tm="16:21")])
s7=round(W('m2',.42)-e,2)
X(t0=e,kind="washday",mode="ok",capY=1490,cy=1080,inAt=s7-.1,hangAt=s7+.9,hgap=.2,
 pings=[dict(time="17:00",t="🧺 Wash on",at=.35,out=s7-.1,y=330),dict(time="19:00 · to Nina",t="👕 Hang it up",at=s7+.15,y=330)],
 mood=dict(y=[[0,'cheese']],n=[[0,'dead']]),ang=[4,1,-4,0],focus=[[0,470,1090,1.16],[s7-.1,500,1070,1.1],[s7+.7,560,1060,1.0],[f-e,575,1050,1.04]])
h=f
X(t0=f,kind="curtsplit",capY=1462,div=[[0,880],[1.0,880],[1.75,-60]],labs=LAB,labOut=.95,
 top=dict(cy=603,ang=[-3,1,3,0],focus=[[0,540,990,.94],[2,540,990,.97]]),
 bot=dict(k="MONDAY 4 JAN · 07:50",time="CLOTHES ✓",cyk=[[0,1228],[1.0,1228],[1.75,1100]],ang=[3,1,-3,0],focus=[[0,540,1000,.88],[1.0,540,1000,.9],[1.75,540,1060,1.02],[2.6,540,1050,1.05],[g-f,540,1030,1.08]],
  say=[dict(t="Shame. They suited you. 🙂",at=2.35,out=g-f-.05,x=215,y=452,tail="r",fs=46)],
  mood=dict(c=[[0,'dead']],n=[[0,'dead']],y=[[0,'cheese'],[2.6,'sideR'],[3.6,'cheese']],d=[[0,'cheese'],[2.6,'sideL'],[3.6,'cheese']])))
X(t0=g,kind="end",leak=1,ps="P.S. The sofa cover was next. 🛋️",psAt=1.4)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="curtroom",ok=0,cy=1265,ang=[0,0,0,0],focus=[[0,540,1140,1.12]],mood=dict(c=[[0,'dead']]))
json.dump(dict(theme="poppy",cover=dict(k="MONDAY MORNING · 07:50",h="Nobody put the wash on.<br><em>We’re wearing the curtains.</em>",size=66,y=300,t=2000.6),
 caps=dict(h1="Nobody put the wash on.\nWe're wearing *the curtains.*",h2="Same family. Same Monday.\n*Actual clothes.*",h3="“After this episode.”\n*Four episodes ago.*",m2="5pm: you. 7pm: Nina.\n*Zero nagging.*",r1="Now only the window's\n*wearing the curtains.*",cta=""),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
