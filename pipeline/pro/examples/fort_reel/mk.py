import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="boxfort",mode="fort",cut=0,capY=1462,cy=960,k="IF YOU FORGET · SAT 2 JAN",time="09:10",stampOut=2.8,
 say=[dict(t="Password? 🏰",at=0.05,out=b-.12,x=560,y=560,tail="l",fs=46)],
 ang=[-4,2,3,0],focus=[[0,540,780,1.65],[1.6,520,840,1.35],[3.0,540,950,1.18],[b,540,960,1.2]])
c=D('h3',.25)
X(t0=b,kind="boxfort",mode="fort",capY=1462,cy=880,ang=[4,1,-3,0],
 focus=[[0,540,1250,1.9],[1.4,560,900,1.55],[2.6,560,720,1.5],[c-b,600,820,1.45]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Saturday, 2 January",time="09:12",gap=.5,capY=1462,
 items=[["📦","#c9925a","Delivery","We couldn't reach your door 📦","09:11"],["📝","#8a8a8a","Notes","flatten the boxes!!","27 Dec"]],
 tag="“LATER” NEVER PINGS.",tagAt=1.7,tagCol="#e8245e",tagY=330,tagX=200)
e=D('s2',.3)
X(t0=d,kind="chat",cap=0,clock="21:58",day="TONIGHT",ang=[14,8,4,4],
 head=dict(k="⏪ BACK TO TONIGHT · SAT 26 DEC",h="<em>Say it once.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="🎤 “Tomorrow at 8pm, remind me and Sam: boxes out for recycling 📦”",at=.5,tm="21:58"),dict(me=0,text="Got it! ✅ Sun 27 Dec · 20:00<br>I'll ask Sam to accept 👍",at=4.0,tm="21:58")])
g=D('s3',.3)
X(t0=e,kind="thread",cap=0,dk=1,atm="night",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="SUNDAY · 20:00",time="Ping. <em>Both phones.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(text="📦 Boxes out for recycling (you + Sam)",at=.2,tm="20:00",typ=0),
  dict(me=1,text="done ✅ all flat",at=1.8,tm="20:21")],
 tag="20:21 · BOXES OUT ✓",tagAt=2.4,tagCol="#1f8f5b",tagY=1240,tagX=170)
hh=D('cta',.35)
X(t0=g,kind="boxfort",mode="clear",capY=1462,cy=960,k="SAT 2 JAN · 09:10",time="FLOOR ✓",stampOut=2.4,
 say=[dict(t="The cat kept one. 🐱",at=2.6,out=hh-g-.1,x=480,y=880,tail="l",fs=44)],
 ang=[5,1,-4,0],focus=[[0,700,1100,1.7],[1.8,560,1150,1.35],[3.2,540,1000,1.18],[hh-g,540,980,1.2]])
X(t0=hh,kind="end",leak=1,ps="P.S. The kid kept the helmet. 📦",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="boxfort",mode="fort",cy=1000,ang=[0,0,0,0],focus=[[0,540,1010,1.22]])
json.dump(dict(theme="kraft",cover=dict(k="SKIPPED THE RECYCLING? · 2 JAN",h="Your hall is now<br><em>a cardboard castle.</em>",size=84,y=330,t=2000.6),
 caps=dict(h1="Skip the *recycling*...\nNew Year: a *cardboard castle.*",h2="Every box:\n“I'll *flatten it later.*”",h3="The postman can't get in.\nYour kid wants a *password.*",s3="Same hall.\n*You can see the floor.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
