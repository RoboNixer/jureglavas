import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('s1',.3)
X(t0=0,kind="juggle",cut=0,capY=1462,cy=960,k="SUNDAY NIGHT",time="21:58",air=1,airY=470,drop=[[3,6.75]],
 mood=dict(y=[[0,'nerv'],[6.8,'wow']]),ang=[-4,1,3,0],
 focus=[[0,540,1060,1.7],[1.8,540,1000,1.25],[3.6,560,930,1.0],[b,540,940,1.04]])
c=D('s2',.3)
MS=["Mon at 18:00, remind me: wrap the presents 🎁","Tue at 17:30, remind me: collect the turkey 🦃","Wed at 12:00, remind Dad: pick up Gran from the station 🚗","Thu at 10:00, remind me: batteries! 🔋","Thu at 22:00, remind me: fill the stockings 🧦"]
X(t0=b,kind="chat",gift=1,cap=0,leak=1,clock="21:59",day="TONIGHT · SUN 20 DEC",ang=[16,9,4,4],scroll=720,
 head=dict(k="SUNDAY · 5 TEXTS",h="Tell Memopai.",s="type it like you'd text a friend",at=.1),
 msgs=[dict(me=1,text=m,at=.3+i*.45,tm="21:59") for i,m in enumerate(MS)]+[dict(me=0,text="Got it! ✅<br>5 reminders · Mon–Thu<br>👤 Dad taps Accept once,<br>then gets his on Wed 🚗",at=2.9,tm="21:59")])
d=D('s3',.3)
X(t0=c,kind="lock",cap=0,phY=300,date="Christmas week · Mon 21 – Thu 24",time="22:00",gap=.6,capY=1530,
 items=[["🧦","#25d366","Memopai · Thu 22:00","Fill the stockings 🧦","Thu"],["🔋","#25d366","Memopai · Thu 10:00","Batteries! 🔋","Thu"],["🚗","#25d366","Memopai → Dad · Wed 12:00","Pick up Gran 🚗","Wed"],["🦃","#25d366","Memopai · Tue 17:30","Collect the turkey 🦃","Tue"],["🎁","#25d366","Memopai · Mon 18:00","Wrap the presents 🎁","Mon"]])
e=D('cta',.4)
X(t0=d,kind="juggle",ok=1,capY=1462,cy=960,k="THURSDAY NIGHT",time="22:00",air=1,airY=830,ticks=[.2,.55,.9,1.25,1.6],stampOut=2.6,
 ang=[4,1,-3,0],focus=[[0,540,1080,1.4],[1.4,540,1000,1.02]])
X(t0=e,kind="end",leak=1,ps="P.S. The batteries made it. 🔋",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="juggle",cy=960,ang=[0,0,0,0],focus=[[0,540,940,1.0]],mood=dict(y=[[0,'nerv']]))
json.dump(dict(theme="game",cover=dict(k="SUNDAY · SET UP YOUR WEEK",h="Christmas week.<br>Five things.<br><em>Two hands.</em>",size=96,y=262,t=2000.9),
 caps=dict(h1="Christmas week. 5 things.\n*You've got two hands.*",h2="Turkey. Presents. Gran…\n*There go the batteries.*",s2="Each one pings on its day.\n*Dad gets his too.*",s3="Thursday night: 5 ticks.\n*Two free hands.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
