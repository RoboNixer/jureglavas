import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a2=D('h2',.25);c=D('s1',.3)
X(t0=0,kind="xmorn",mode="full",capY=1500,cy=985,k="CHRISTMAS MORNING",time="07:12",ang=[-4,1,3,0],pad=[0,1,.4,3.6],tapAt=2.6,
 mood=dict(g=[[0,'nerv'],[2.0,'sideL']],k=[[0,'cheese']]),
 say=[dict(t="Hold still,<br>Tom!",at=1.6,out=a2-.1,x=690,y=620,tail="r",fs=50)],
 focus=[[0,560,900,1.25],[1.4,700,980,1.3],[2.6,420,1060,1.12],[a2,540,980,1.0]])
X(t0=a2,kind="lock",date="Since March",time="07:12",gap=.55,capY=300,items=[
 ['⚠️','#e11d48','Storage almost full','You tapped: Later','MAR'],
 ['⚠️','#e11d48','Storage almost full','You tapped: Later','JUL'],
 ['⚠️','#e11d48','Storage almost full','You tapped: Later','NOV'],
 ['⛔','#e11d48','Storage FULL','Can’t take photos.','DEC 25']])
T1="At 10, remind me: clear my phone for Christmas 📸"
MS=dict(me=1,text=T1,at=.5,tm="08:02")
X(t0=c,kind="chat",desk=1,cap=0,leak=1,clock="08:02",day="TODAY",ang=[18,10,6,6],head=dict(k="SUN 20 DEC · 5 DAYS TO CHRISTMAS",h="You pick the time.",s="Memopai: a chat in WhatsApp that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="08:02")])
d2=round(c+2.3,3)
X(t0=d2,kind="chat",desk=1,cap=0,clock="08:02",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="NO APP",h="Got it! ✅",s="now you can forget it",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Sun 20 Dec · 10:00<br>📸 Clear your phone for Christmas",at=.2,tm="08:02")])
f=D('s2',.3);g=D('s3',.35);e=D('cta',.4)
X(t0=f,kind="xmorn",mode="clear",capY=1500,cy=985,clr=[1.0,1.8],ang=[-3,1,3,0],
 pings=[dict(time="10:00",t="📸 Clear your phone for Christmas",at=.1,out=1.2,y=300)],

 focus=[[0,560,940,1.0],[1.2,380,1080,1.25],[g-f,360,1060,1.3]])
X(t0=g,kind="xmorn",mode="rec",capY=1500,cy=985,k="CHRISTMAS MORNING",time="07:12",ang=[3,1,-3,0],
 mood=dict(g=[[0,'cheese']]),
 focus=[[0,480,1000,1.0],[2.2,640,960,1.15],[e-g,820,960,1.32]])
X(t0=e,kind="end",leak=1,ps="P.S. His drawing made the fridge. 🖍️",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="xmorn",mode="full",phX=400,cy=1150,ang=[0,0,0,0],pad=[.7,.7,0,1],mood=dict(g=[[0,'nerv']]),focus=[[0,640,900,1.2]])
json.dump(dict(theme="polaroid",cover=dict(k="Christmas morning",h="Your phone’s full.<br><em>Grandad’s the camera.</em>",size=92,y=262,t=2000.9),
 caps=dict(h1="Christmas morning. Phone full.\n*Grandad’s the camera.*",h2="“Storage almost full” since March.\nYou tap: *Later.*",s2="10:00, coffee in hand.\n*Ping. Cleared.*",s3="Christmas morning: every second.\n*Grandad? Tea.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
