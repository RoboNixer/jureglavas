import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="doorstep",cut=0,capY=1462,cy=985,k="ANNIVERSARY",time="20:00",fl='petrol',tagAt=1.6,droop=[0,1,.6,3.2],
 mood=dict(y=[[0,'nerv']],p=[[0,'dead']]),
 say=[dict(t="Pump… 4?",at=3.3,out=b-.1,x=560,y=430,tail="l",fs=56)],
 focus=[[0,560,920,1.55],[1.9,560,930,1.4],[2.9,540,960,.95],[b,540,980,.98]])
c=D('s1',.3);hs=[.3,.8,1.3,1.8,2.3]
X(t0=b,kind="shopdoor",name="PETALS &amp; CO · FLORIST",title="This week",k="THE FLORIST",time="MON–SAT",cap=0,
 hours=[[d,'“tomorrow” 👍',0,a] for d,a in zip(['MON','TUE','WED','THU','FRI'],hs)]+[['TONIGHT','CLOSED 😬',1,2.9]],ang=[14,3,-6,0],push=170)
d=D('s1b',.3)
HI=dict(me=0,text="Hi! 👋 What should I remember?",at=1.6,tm="20:14")
X(t0=c,kind="chat",bloom=1,cap=0,leak=1,clock="20:14",day="TODAY",ang=[-18,10,-6,6],head=dict(k="IS MEMOPAI FREE?",h="No. €3.99 a month.",s="a euro less than pump-4 flowers",at=.15),msgs=[HI])
T1="On 2 March at 10, remind me: order real flowers for Sam’s birthday 💐"
MS=dict(me=1,text=T1,at=.4,tm="20:15")
f=D('s2',.3)
X(t0=d,kind="chat",bloom=1,cap=0,clock="20:15",day="TODAY",ang=[-6,6,4,2],cut=0,roll=[-3,1],zoom=[1.04,1.12],dx=-10,dy=40,z=0,head=dict(k="SAM’S BIRTHDAY IS NEXT",h="Text it now.",s="Memopai, a reminder friend in WhatsApp",at=.1),
 msgs=[dict(HI,at=-1),MS,dict(me=0,text="Got it! ✅<br>Tue 2 Mar · 10:00<br>💐 Order flowers for Sam",at=2.3,tm="20:15")])
g=D('s3',.35)
X(t0=f,kind="chat",bloom=1,cap=0,clock="10:00",day="TUE 2 MARCH",ang=[16,8,6,4],notif=["10:00","💐 Order real flowers for Sam"],notifAt=.35,
 call=dict(at=1.35,a="You’re calling the florist…",doneAt=2.35,b="Flowers ordered ✓",y=1490),
 head=dict(k="2 MARCH · 10:00",h="Ping.",s="you order the flowers",at=.1),msgs=[dict(HI,at=-1),dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Tue 2 Mar · 10:00<br>💐 Order flowers for Sam",at=-1,tm="20:15")])
e=D('cta',.4);va=round(L['s3']['t0']+2.6-g,2)
X(t0=g,kind="doorstep",capY=1462,cy=985,day=1,ok=1,fl='florist',vase=1,vaseAt=va,hx=410,hy=1050,px=540,k="2 MARCH",time="BIRTHDAY",stampOut=va-.4,bs=1.0,
 mood=dict(y=[[0,'cheese']],p=[[0,'cheese']]),
 say=[dict(t="They’re perfect!",at=.5,out=va-.5,x=250,y=480,tail="r",fs=56)],
 focus=[[0,540,900,1.05],[va-.6,540,920,1.0],[va,650,930,1.7],[e-g,655,940,1.8]])
X(t0=e,kind="end",leak=1,ps="P.S. The pump ones are plastic. 🌼",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="doorstep",cy=985,fl='petrol',droop=[.6,.6,0,1],mood=dict(y=[[0,'nerv']],p=[[0,'dead']]),ang=[0,0,0,0],focus=[[0,540,900,.88]])
json.dump(dict(theme="price",cover=dict(k="YOUR ANNIVERSARY",h="Flowers from <em>pump 4.</em><br>Price tag on.",size=104,y=262,t=2000.9),
 caps=dict(h1="Your anniversary flowers\n*still have the price on.*",h2="Real ones? “Tomorrow.”\n*Every day. For a week.*",s3="Sam’s thrilled.\n*The pump ones? Still alive.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'va',va)
