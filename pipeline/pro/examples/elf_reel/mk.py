import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="elfshelf",cut=0,capY=1462,cy=985,k="THIS MORNING",time="7:02",top='you',kid=1,elf='shelf',dust=[.7,.7,0,1],webAt=-1,ang=[-4,1,4,0],
 mood=dict(y=[[0,'nerv'],[3.0,'dead']],k=[[0,'wow'],[2.2,'sideR']]),
 say=[dict(t="Why is the elf…<br>so big?",at=3.0,out=b-.1,x=150,y=1010,tail="l",fs=52)],
 focus=[[0,540,560,1.4],[1.1,540,600,1.3],[2.4,540,960,.93],[3.3,520,980,.95],[b,520,990,.98]])
c=D('s1',.25);n=c-b;h3=L['h3']['t0']-b
dd=[0,.75,1.5,2.25,3.0];days=[[0,'SUNDAY','22:00'],[.75,'MONDAY','22:00'],[1.5,'TUESDAY','22:00'],[2.25,'WEDNESDAY','22:00'],[3.0,'THURSDAY','22:00']]
X(t0=b,kind="elfshelf",capY=1462,cy=985,k="SUNDAY",time="22:00",night=1,top='',elf='shelf',dust=[0,1,.2,3.6],webAt=2.4,days=days,ang=[4,1,-3,0],
 note=dict(t="ARE YOU OK?",at=round(h3+.1,2),x=470,y=1200),
 say=[dict(t="Later 👍",at=d+.25,out=d+.68,x=400,y=560,tail="r",fs=56) for d in dd],
 focus=[[0,612,1040,1.55],[3.2,600,1060,1.4],[n,560,1100,1.3]])
T1="Every night at 10, remind me: move the elf 🧝"
MS=dict(me=1,text=T1,at=.5,tm="07:10")
X(t0=c,kind="chat",elf=1,cap=0,leak=1,clock="07:10",day="TODAY",ang=[18,10,6,6],head=dict(k="THIS MORNING, 7:10",h="Text Memopai.",s="it’s a WhatsApp chat that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="07:10")])
d2=round(c+2.5,3);X(t0=d2,kind="chat",elf=1,cap=0,clock="07:10",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="EVERY NIGHT",h="Got it! ✅",s="now you can forget it",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Every day · 22:00<br>🧝 Move the elf",at=.2,tm="07:10")])
f=D('s2',.3);g=D('s3',.35);mvt=round(L['s2']['t0']-f+.9,2)
X(t0=f,kind="elfshelf",capY=1462,cy=985,k="TONIGHT",time="22:00",night=1,top='',elf='shelf',box=1,moveAt=mvt,ang=[-3,1,3,0],
 pings=[dict(time="22:00",t="🧝 Move the elf",at=.25,out=mvt+.1,y=470)],
 focus=[[0,640,1100,1.3],[mvt,660,1120,1.2],[g-f,700,1140,1.22]])
e=D('cta',.4);rv=round(L['s3']['t0']+2.0-g,2)
X(t0=g,kind="elfshelf",capY=1462,cy=985,top='part',kid=1,joyAt=.3,elf='box',ang=[4,1,-4,0],
 mood=dict(p=[[0,'nerv']],k=[[0,'cheese'],[rv+.6,'wow']]),
 say=[dict(t="He’s in the cereal!",at=.5,out=rv-.2,x=150,y=700,tail="l",fs=54),dict(t="My turn, right?",at=round(rv+.9,2),out=round(rv+2.5,2),x=470,y=430,tail="l",fs=52),dict(t="TWO elves!!",at=round(rv+2.7,2),x=150,y=980,tail="l",fs=60)],
 focus=[[0,560,1250,1.18],[rv-.3,560,1240,1.12],[rv+.5,540,640,1.15],[rv+2.4,540,960,.93],[e-g,540,970,.95]])
X(t0=e,kind="end",leak=1,ps="P.S. Next year, remind them too. 🧝",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="elfshelf",cy=985,ang=[0,0,0,0],top='you',kid=1,elf='shelf',dust=[.7,.7,0,1],mood=dict(y=[[0,'nerv']],k=[[0,'wow']]),focus=[[0,540,720,.86]])
json.dump(dict(theme="felt",cover=dict(k="THIS MORNING, 7:02",h="You forgot the elf.<br><em>So you’re the elf.</em>",size=100,y=262,t=2000.9),caps=dict(h1="You forgot to move the elf.\n*So you are the elf.*",h2="5 nights, he didn’t move.\n*“Later.” Every night.*",h3="Now your kid’s\n*worried about him.*",s2="10 o’clock, it pings.\n*You move him.*",s3="He’s in the cereal.\n*And your partner…*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'rv',rv,'mvt',mvt)
