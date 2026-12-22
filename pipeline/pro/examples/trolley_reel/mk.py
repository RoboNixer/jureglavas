import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,kind="trsplit",cut=0,capY=1462,ang=[-3,1,3,0],div=[[0,960],[2.7,960],[3.5,1920]],labOut=2.6,
  labs=[["TUE 22 DEC · 15:00","No slot 😩","#c8102e"],["TUE 22 DEC · 15:00","With Memopai 😌","#12894a"]],
  top=dict(mode="push",px0=140,v=16,tkAt=1.55,cyk=[[0,560],[2.7,560],[3.5,960]],focus=[[0,440,1170,.8],[3.5,440,1160,1.02],[b,470,1150,1.12]],
    mood=dict(y=[[0,'nerv'],[1.8,'wow'],[2.6,'dead']],k=[[0,'cheese'],[1.8,'wow'],[3.2,'cheese']]),
    say=[dict(t="Faster, Mum! 🛒",at=3.7,out=b-.1,x=430,y=560,tail="l",fs=56)]),
  bot=dict(mode="van",day=1,kx=235,drv=[0,3.0,700,470],focus=[[0,540,1240,.74],[3.5,520,1230,.82]],mood=dict(y=[[0,'cheese']])))
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Tuesday, 1 December",time="21:40",gap=.75,
  items=[["❌","#e8304a","FreshCo","Christmas slots: FULL","1 Dec"],["⏳","#ff8a1f","FreshCo","Only 12 Christmas slots left","27 Nov"],["🛒","#1f9a55","FreshCo","Christmas delivery slots open!","16 Nov"]],
  tag="FULL",tagAt=2.6,tagCol="#e8304a",tagY=330,tagX=330)
d=D('m2',.3)
X(t0=c,kind="chat",belt=1,cap=0,clock="20:14",day="THIS TIME · SUN 15 NOV",ang=[-18,10,-6,6],
  head=dict(k="NO APP TO DOWNLOAD",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
  msgs=[dict(me=1,text="Monday at 9, remind me: book the Christmas food delivery 🛒",at=.45,tm="20:14"),dict(me=0,text="Got it! ✅ Mon 16 Nov · 09:00<br>🛒 Book the Christmas food delivery",at=2.0,tm="20:14")])
e=D('r1',.35)
X(t0=d,kind="chat",belt=1,cut=0,cap=0,clock="09:00",day="MON 16 NOV",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
  head=dict(k="MON 16 NOV · 09:00",h="Ping. You book.",s="slots open at nine",at=.1),notif=["09:00","🛒 Book the Christmas food delivery"],notifAt=.25,
  msgs=[dict(me=1,text="Monday at 9, remind me: book the Christmas food delivery 🛒",at=-1,tm="20:14"),dict(me=0,text="Got it! ✅ Mon 16 Nov · 09:00<br>🛒 Book the Christmas food delivery",at=-1,tm="20:14")],
  tag="SLOT BOOKED ✓",tagAt=2.3,tagCol="#12894a",tagY=690,tagX=190)
f=D('cta',.3)
X(t0=e,kind="trsplit",capY=1462,ang=[4,1,-4,0],div=[[0,1920],[.35,1920],[1.7,0]],labs=[],
  top=dict(mode="push",px0=300,v=14,cyk=[[0,960],[1.7,480]],focus=[[0,470,1150,1.1],[1.7,470,1150,1.1]],mood=dict(y=[[0,'dead']])),
  bot=dict(mode="van",day=1,kx=235,drv=[.6,3.2,700,470],cyk=[[.35,1440],[1.7,960]],focus=[[0,520,1240,.8],[1.7,500,1240,1.0],[f-e,470,1230,1.12]],mood=dict(y=[[0,'cheese']]),
    say=[dict(t="Christmas delivery! 🎄",at=1.9,out=f-e-.1,x=380,y=560,tail="l",fs=52)],tag="DELIVERED ✓",tagAt=2.8,tagCol="#12894a",tagY=340,tagX=200))
X(t0=f,kind="end",leak=1,ps="P.S. The trolley went back. Eventually. 🛒",psAt=1.5)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="trsplit",ang=[0,0,0,0],div=[[0,1130]],labs=[],top=dict(mode="push",px0=170,v=0,cy=820,focus=[[0,440,1150,.82]]),bot=dict(mode="van",day=1,drv=[0,1,560,560],cy=1530,focus=[[0,540,1240,.74]]))
json.dump(dict(theme="price",cover=dict(k="NO DELIVERY SLOT",h="Pushing the trolley home.<br><em>Uphill.</em>",size=76,y=290,t=2000.6),
 caps=dict(h1="Forgot the food delivery?\n*Push it home. Uphill.*",h2="“I’ll book it tomorrow.”\n*Every slot: FULL.*",m2="Monday, 09:00. *Ping.*\nYou book it. 🛒",r1="Same hill.\n*The van climbs it.* 🚚",cta=""),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
