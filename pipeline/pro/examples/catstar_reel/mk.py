import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="catstar",mode="cat",cut=0,capY=1462,cy=960,k="WED 23 DEC · NO STAR",time="18:40",stampOut=2.3,yIn=1.0,yx=720,
 mood=dict(c=[[0,'wide']],k=[[0,'point']],y=[[0,'shock']]),
 say=[dict(t="Mum... the star’s meowing. 🐈",at=1.9,out=b-.12,x=150,y=860,tail="l",fs=46)],
 ang=[-4,2,3,0],focus=[[0,540,470,1.8],[1.3,540,560,1.45],[2.6,540,1060,.92],[b,540,1070,.95]])
c=D('h3',.25)
X(t0=b,kind="catstar",mode="cat",capY=1462,cy=900,k="UP THERE SINCE",time="MONDAY",sway=5.5,yx=720,
 mood=dict(c=[[0,'flat']],k=[[0,'point']],y=[[0,'shock']]),ang=[4,1,-3,0],focus=[[0,540,520,1.9],[c-b,545,500,2.05]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Wednesday, 23 December",time="18:40",gap=.5,capY=1462,
 items=[["❤️","#d81b72","Dan","Shops shut 😬 tomorrow!","now"],["❤️","#d81b72","Dan","Star on my way home 👍","Mon"]],
 tag="STILL NO STAR",tagAt=1.6,tagCol="#e8304a",tagY=330,tagX=300)
e=D('s2',.3)
X(t0=d,kind="chat",paws=1,cap=0,leak=1,clock="18:41",day="TODAY",ang=[14,8,4,4],
 head=dict(k="NOW · WED 23 DEC",h="It pings <em>his</em> phone.",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Remind Dan tomorrow at 9: buy a star for the tree ⭐",at=.5,tm="18:41"),dict(me=0,text="Got it! ✅<br>I’ll remind Dan<br>Thu 24 Dec · 09:00 ⭐",at=2.4,tm="18:41")])
f=L['s2']['t0']+1.55
X(t0=e,kind="thread",cap=0,dk=1,atm="snowdawn",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="DAN’S PHONE · 18:42",time="He taps <em>Accept.</em> Once.",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request · no app needed",text="Hi Dan 👋 Your partner asked me to remind you:",rem="⭐ Buy a star for the tree · Thu 09:00",tapAt=.95),at=.15,tm="18:42",typ=0)])
g=D('s3',.3)
X(t0=f,kind="lock",date="Thursday, 24 December",time="09:00",gap=1.5,capY=1462,items=[["⭐","#25d366","Memopai","Buy a star for the tree ⭐","now"]],tag="09:20 · DAN BOUGHT IT ✓",tagAt=1.7,tagCol="#1f8f5b",tagY=1240,tagX=190)
hh=D('cta',.35)
X(t0=g,kind="catstar",mode="ok",capY=1462,cy=960,k="CHRISTMAS EVE · STAR ✓",time="17:30",stampOut=2.4,kx=230,bx=480,by=1545,
 mood=dict(c=[[0,'wide']],k=[[0,'cheer']],y=[[0,'glad']]),
 say=[dict(t="It’s not meowing! ⭐",at=3.2,out=hh-g-.1,x=150,y=820,tail="l",fs=46)],
 ang=[5,1,-4,0],focus=[[0,540,470,1.8],[1.5,540,620,1.3],[2.9,510,1080,1.0],[hh-g,510,1090,1.02]])
X(t0=hh,kind="end",leak=1,ps="P.S. The cat kept the box. 📦",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="catstar",mode="cat",cy=700,ang=[0,0,0,0],focus=[[0,540,600,1.25]],mood=dict(c=[[0,'wide']],k=[[0,'point']],y=[[0,'shock']]))
json.dump(dict(theme="glasshouse",cover=dict(k="NO STAR ON THE TREE?",h="So the <em>cat</em><br>went up.",size=100,y=1040,t=2000.55),
 caps=dict(h1="Dan was meant to buy the star.\n*So... the cat’s up there.*",h2="Up there since *Monday.*",h3="“I’ll grab one\n*on the way home.*”",s2="Dan taps *Accept.* 09:00, ping.\n*He buys the star.*",s3="Real star on top.\n*The cat? In the box.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
