import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
LB=[["TUE 22 DEC","FORGOT THE DAY"],["WED 23 DEC","WITH MEMOPAI"]]
F=[[0,540,1020,1.5],[1.9,540,1000,1.12],[2.9,540,985,1.0],[b,540,975,1.05]]
X(t0=0,kind="sprsplit",cut=0,capY=1462,cy=960,ang=[-3,1,3,0],focus=F,div=[[0,540],[2.0,540],[2.75,1080]],labs=LB,
  left=dict(say=[dict(t="Costume day's tomorrow. 😐",at=3.0,out=b-.1,x=150,y=560,tail="l",fs=52)],mood=dict(y=[[0,'nerv'],[3.4,'dead']],a=[[0,'sideR'],[2.9,'dead']],b=[[0,'wow']],c=[[0,'wow']],d=[[0,'sideL']])),right=dict())
c=D('m1',.3)
X(t0=b,kind="sproom",flash=1,capY=1462,cy=960,k="LAST WEEK · THU 17 DEC",time="16:40",ang=[4,1,-4,0],focus=[[0,470,1010,1.18],[1.6,620,1000,1.12],[c-b,650,960,1.1]],
  say=[dict(t="Costume day: Wed 23rd! 🎄",at=.15,out=1.35,x=150,y=560,tail="l",fs=50),dict(t="I'll remember! 😇",at=1.4,out=2.55,x=430,y=580,tail="r",fs=54)],
  reelAt=2.6,reel=[[0,"WED 23"],[3.0,"MON 21?"],[3.15,"WED 32?"],[3.3,"THU 24?"],[3.45,"FRI 23?"],[3.6,"TUE 22 👍",1]],
  mood=dict(a=[[0,'cheese'],[3.6,'dead']],y=[[0,'cheese'],[2.7,'sideL'],[3.6,'cheese']]))
d=D('m2',.3)
X(t0=c,kind="chat",cap=0,sprouts=1,clock="16:41",day="THIS TIME · THU 17 DEC",ang=[-18,10,-6,6],head=dict(k="NO APP, NO ALARM TO SET",h="Just tell it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Wednesday at 7, remind me: it's costume day 🎄",at=.45,tm="16:41"),dict(me=0,text="Got it! ✅ Wed 23 Dec · 07:00<br>🎄 It's costume day",at=2.0,tm="16:41")])
e=D('r1',.35)
X(t0=d,kind="sprhome",capY=1462,cy=960,k=None,time=None,pings=[dict(time="07:00",t="🎄 It's costume day",at=.1,out=1.9,y=300)],dropAt=1.75,mood=dict(p=[[0,'wow'],[.7,'cheese']],y=[[0,'wow'],[2.5,'cheese']]),
 ang=[-4,1,4,0],focus=[[0,540,990,1.3],[1.5,540,960,1.06],[e-d,540,990,1.18]])
f=D('cta',.3)
X(t0=e,kind="sprsplit",capY=1462,cy=960,ang=[4,1,-4,0],focus=[[0,540,985,1.0],[1.5,540,965,1.0],[2.2,560,930,1.14],[f-e,540,960,1.0]],div=[[0,1080],[.15,1080],[1.45,0]],labs=[],
  left=dict(k="TUE 22 DEC",time="09:00"),right=dict(k="WED 23 DEC",time="09:00 ✓",tag="BEST COSTUME",tagAt=2.55,tagY=505,tagX=165,tagCol="#c8102e"))
X(t0=f,kind="end",leak=1,ps="P.S. The boss? Turkey. 🍗",psAt=1.5)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="sprsplit",cy=1150,ang=[0,0,0,0],focus=[[0,540,1020,1.04]],div=[[0,540]],labs=[],left={},right={})
json.dump(dict(theme="sprout",cover=dict(k="COSTUME DAY IS WEDNESDAY",h="It's Tuesday.<br><em>You're a sprout.</em>",size=94,y=290,t=2000.6),
 caps=dict(h1="Costume day is Wednesday.\n*It’s Tuesday. You’re a sprout.*",h2="“I’ll remember,” you said.\n*You did. The wrong day.*",m2="Wednesday, 07:00. *Ping.*\nSprout on.",r1="Same sprout. *Right day.*\nAnd you won. 🏆",cta=""),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
