import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="radish",mode="wrong",cut=0,capY=1462,cy=1060,k="FRI 25 DEC · IF YOU FORGET",time="09:14",liftAt=.15,yIn=.9,
 mood=dict(g=[[0,'wow'],[2.0,'tear']],y=[[0,'nerv']]),
 say=[dict(t="Is it... me? 🥹",at=1.7,out=b-.12,x=150,y=540,tail="l",fs=48)],
 ang=[-5,1,4,0],focus=[[0,430,960,1.75],[1.0,440,980,1.5],[2.3,540,1000,1.0],[b,545,1005,1.04]])
c=D('h3',.25)
X(t0=b,kind="radish",mode="wrong",capY=1462,cy=1270,k="OAXACA, MEXICO · EVERY 23 DEC",time="SINCE 1897",liftAt=-5,
 src="Smithsonian · NPR · Atlas Obscura",srcAt=.6,
 mood=dict(g=[[0,'tear'],[2.4,'cosy']],y=[[0,'wince']]),
 ang=[4,2,-3,0],focus=[[0,430,1060,1.75],[2.0,430,1065,1.9],[2.9,500,1120,1.15],[c-b,505,1125,1.12]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Wednesday, 23 December",time="09:40",gap=.5,capY=1462,
 items=[["❤️","#d81b72","Gran","Don't spend money on me, love x","now"],["📝","#64748b","Your notes","Gran's present!!!","Mon"],["📝","#64748b","Your notes","get Gran something tmrw","Sun"]],
 tag="NOTHING BOUGHT",tagAt=1.4,tagCol="#e8304a",tagY=330,tagX=300)
f=D('s2',.35)
X(t0=d,kind="chat",radb=1,cap=0,leak=1,clock="09:41",day="TODAY",ang=[14,8,4,4],
 head=dict(k="NOW · WED 23 DEC",h="No alarm menus.",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Today at 1, remind me: buy Gran’s present 🎁",at=.45,tm="09:41"),dict(me=0,text="Got it! ✅<br>Today · 13:00<br>🎁 Buy Gran’s present",at=1.9,tm="09:41")])
g=D('s3',.3)
X(t0=f,kind="lock",date="Wednesday, 23 December",time="13:00",gap=1.5,capY=1462,items=[["🎁","#25d366","Memopai","Buy Gran’s present 🎁","now"]],tag="BOUGHT ✓ SLIPPERS",tagAt=1.5,tagCol="#1f8f5b",tagY=1240,tagX=215)
hh=D('cta',.35)
X(t0=g,kind="radish",mode="ok",capY=1462,cy=960,k="FRI 25 DEC · BOUGHT ✓",time="09:14",stampOut=2.4,
 mood=dict(g=[[0,'joy']],y=[[0,'glad']]),
 say=[dict(t="Warm toes! 🥹",at=1.2,out=3.1,x=160,y=560,tail="l",fs=48)],
 ang=[5,1,-4,0],focus=[[0,410,1400,1.9],[1.3,420,1180,1.35],[2.6,450,960,1.0],[hh-g,450,975,1.05]])
X(t0=hh,kind="end",leak=1,ps="P.S. The radish got a crown. 👑",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="radish",mode="wrong",cy=1100,liftAt=-5,ang=[0,0,0,0],focus=[[0,520,1080,1.08]],mood=dict(g=[[0,'wow']],y=[[0,'nerv']]))
json.dump(dict(theme="market",cover=dict(k="GRAN’S PRESENT: FORGOTTEN",h="So she’s getting<br>a <em>radish.</em>",size=88,y=290,t=2000.55),
 caps=dict(h1="Forget Gran’s present...\n*she gets a radish.*",h2="Mexico carves radishes.\n*Gran wanted slippers.*",h3="“I’ll get it tomorrow.”\n*Tomorrow’s Christmas Eve.*",s2="13:00. Ping.\n*You buy the slippers.*",s3="Warm feet.\n*The radish? A crown.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
