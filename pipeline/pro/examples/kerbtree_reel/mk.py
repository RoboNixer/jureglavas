import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="kerbtree",cut=0,capY=1462,cy=960,k="IF IT'S ON THE TREE · SAT 2 JAN",time="07:40",stampOut=3.0,
 say=[dict(t="Wasn't that your week? 🙂",at=0.5,out=b-.12,x=470,y=600,tail="l",fs=44)],
 ang=[-4,2,3,0],focus=[[0,520,1150,1.55],[1.8,520,1050,1.25],[3.4,540,980,1.12],[b,540,970,1.14]])
c=D('s1',.3)
X(t0=b,kind="kerbtree",capY=1462,cy=900,ang=[5,1,-4,0],mood=dict(y=[[0,'nerv']]),
 focus=[[0,230,1180,2.2],[1.3,420,1150,2.0],[2.6,620,1130,1.9],[c-b,760,1150,1.85]])
d=D('s2',.3)
X(t0=c,kind="chat",cap=0,leak=1,clock="21:58",day="TONIGHT · SUN 27 DEC",ang=[16,9,4,4],scroll=720,
 head=dict(k="⏪ BACK TO TONIGHT · SUNDAY",h="<em>Tell Memopai once.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Mon at 10, remind me: return the jumper 🧶",at=.5,tm="21:58"),
  dict(me=1,text="Tue at 6pm, remind me: call Gran to say thank you 🎁",at=1.15,tm="21:58"),
  dict(me=1,text="Wed at 12, remind Sam: book the New Year's taxi 🚕",at=1.8,tm="21:59"),
  dict(me=1,text="Thu at 5pm, remind me: dog inside before the fireworks 🐶",at=2.45,tm="21:59"),
  dict(me=1,text="Every Sunday at 8pm, remind me: set up my week 🔁",at=3.1,tm="21:59"),
  dict(me=0,text="Got it! ✅ 5 reminders<br>👤 I'll ask Sam to accept,<br>then he gets his on Wed 🚕",at=3.9,tm="21:59")])
g=D('s3',.3)
X(t0=d,kind="lock",cap=0,phY=300,date="Your week · Mon 28 Dec – Sun 3 Jan",time="20:00",gap=.55,capY=1530,
 items=[["🔁","#25d366","Memopai · Sun 20:00","Set up your week 🔁","Sun"],["🐶","#25d366","Memopai · Thu 17:00","Dog inside before the fireworks","Thu"],
  ["🚕","#25d366","Memopai → Sam · Wed 12:00","Book the New Year's taxi · Sam accepted ✓","Wed"],["🎁","#25d366","Memopai · Tue 18:00","Call Gran to say thank you","Tue"],["🧶","#25d366","Memopai · Mon 10:00","Return the jumper","Mon"]])
hh=D('cta',.35)
X(t0=g,kind="kerbtree",mode="clear",capY=1462,cy=960,k="SAT 2 JAN · 07:40",time="TAGS: 0 ✓",stampOut=2.2,
 say=[dict(t="All five? Who are you? 🙂",at=1.2,out=hh-g-.1,x=470,y=600,tail="l",fs=44)],
 ang=[5,1,-4,0],focus=[[0,600,1100,1.6],[1.6,560,1050,1.3],[hh-g,540,980,1.14]])
X(t0=hh,kind="end",leak=1,ps="P.S. The fox is disappointed. 🦊",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="kerbtree",cy=1000,ang=[0,0,0,0],focus=[[0,540,1060,1.2]])
json.dump(dict(theme="gifttag",cover=dict(k="SAT 2 JAN · TREE COLLECTION",h="Your whole week is<br><em>on the Christmas tree.</em>",size=84,y=330,t=2000.6),
 caps=dict(h1="Your *to-do list*... is on the *Christmas tree.*",h2="The jumper. Gran. Sam's taxi.\nOut on the kerb. *Unread.*",s3="Same tree.\n*Nothing on it but tinsel.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
