import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
a1=D('h2',.3)
X(t0=0,kind="cabst",k="CHRISTMAS EVE",time="18:40",ang=[-4,1,4,0],cab=dict(path=[[0,.8,570],[a1,.2,540]],win="gifts",drive=1),
  run=dict(path=[[0,330,1960,1.0],[a1,480,1560,.55]]),say=[dict(t="TAXI!!! 🎁",at=1.5,out=4.6,x=560,y=520,tail="l",fs=56)],
  focus=[[0,575,1150,1.22],[1.3,550,1080,1.0],[a1,530,1040,1.06]])
b=D('h3',.2)
X(t0=a1,kind="cabst",home=1,k="20 MINUTES EARLIER",time="18:20",ang=[5,1,-4,0],cab=dict(path=[[0,1.05,790],[3,1.05,790]],win="gifts"),
  you=dict(path=[[0,560,1110,.84],[2.8,330,1110,.84]],walk=1,arms="bags"),mood=dict(y=[[0,'cheese']]),
  say=[dict(t="I’ll remember the boot 👍",at=.45,x=160,y=560,tail="l",fs=50)],focus=[[0,560,1060,1.08],[1.5,520,1000,1.0],[3.2,470,980,1.04]])
c=D('s1',.25)
X(t0=b,kind="cabfile",k="TO BE FAIR…",time="NEW YORK, 1999",ang=[-6,4,5,0],pinAt=.3,pinX=780,pinY=640,cardAt=.8,cardY=660,gap=.45,stampAt=3.6,
  rows=[["ITEM","a cello"],["MADE","Venice, 1733"],["WORTH","millions"],["LEFT IN","a taxi"],["FOUND","same day"]],stamp="FOUND ✓",
  src="Sources: CBS News · Classic FM",srcAt=.6,srcY=1400,focus=[[0,540,900,1.12],[1.2,540,960,1.0],[5,540,960,1.04]])
MS=dict(me=1,vn=1,text="In 20 minutes, remind me: presents in the boot 🎁",at=.35,tm="18:00")
X(t0=c,kind="chat",cab=1,cap=0,leak=1,clock="18:00",day="IN THE TAXI",ang=[18,10,6,6],head=dict(k="HANDS FULL? SAY IT.",h="Just say it.",s="a voice note to Memopai, no app, no typing",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="18:00")])
c2=round(c+3.0,3)
X(t0=c2,kind="chat",cab=1,cap=0,clock="18:00",day="IN THE TAXI",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="IN 20 MINUTES",h="Got it! ✅",s="it pings you when you arrive",at=.1),
  msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Today · 18:20<br>🎁 Presents in the boot",at=.2,tm="18:00")])
d=D('s2',.3)
X(t0=d,kind="cabst",home=1,k="TWENTY MINUTES LATER",time="18:20",ang=[-5,1,4,0],cab=dict(path=[[0,1.05,790],[4,1.05,790]],win="",lid=[0,1,1.75,.45]),
  you=dict(path=[[0,380,1110,.84],[1.2,450,1110,.84]],walk=0,arms="key",armsAt=[[0,'key'],[2.9,'gifts']]),fly=[2.05,.85,790,1470,450,1500],
  mood=dict(y=[[0,'sideR'],[.4,'wow'],[2.9,'cheese']]),pings=[dict(time="18:20",t="🎁 Presents in the boot",at=.3,out=1.6,y=480)],
  focus=[[0,560,1060,1.05],[1.6,640,1100,1.1],[2.6,520,1040,1.02],[3.8,500,1020,1.05]])
f=D('s3',.3);e=D('cta',.35)
X(t0=f,kind="cabst",home=1,k="CHRISTMAS EVE",time="18:40",ang=[4,1,-4,0],cab=dict(path=[[0,.6,600],[e-f,.15,545]],win="",drive=1),
  you=dict(x=300,y=1060,s=.8,arms="gifts"),mood=dict(y=[[0,'cheese']]),tag="SOCKS: DRY ✓",tagAt=2.3,tagCol="#1f8a5b",tagY=640,
  focus=[[0,420,1080,1.12],[1.6,480,1020,1.0],[e-f,500,1000,1.04]])
X(t0=e,kind="end",leak=1,ps="P.S. Next stop: Gran’s. 🎁",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="cabst",ang=[0,0,0,0],cab=dict(path=[[0,.7,560]],win="gifts"),run=dict(path=[[0,380,1800,.85]]),focus=[[0,545,1080,1.08]])
json.dump(dict(theme="cabbie",cover=dict(k="CHRISTMAS EVE · 18:40",h="Your presents are<br><em>in that taxi.</em>",size=90,y=290,t=2000.9),
 caps=dict(h3="One cellist left his cello\n*worth millions in a taxi.*",h1="You left the presents in the taxi.\n*Now you’re chasing it. In socks.*",h2="Hands full. ‘I’ll remember\n*the boot.*’",s2="Twenty minutes later, it pings.\n*Boot open. Presents out.*",s3="Christmas Eve, sorted.\n*Socks: still dry.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
