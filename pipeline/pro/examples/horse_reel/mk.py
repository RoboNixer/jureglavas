import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
AUD=[['gran',300,1430],['kid',560,1445],['dog',800,1455]]
b=D('h2',.3)
X(t0=0,kind="panto",cut=0,capY=1462,cy=960,front='you',back='part',prance=1,aud=AUD,ang=[-4,1,4,0],
 tix=[[560,1300,'TICKET',.5]],card=dict(n='2',x=300,y=1250,at=3.3),mood=dict(y=[[0,'nerv'],[2.2,'dead']]),
 say=[dict(t="This isn’t a theatre.",at=2.5,out=b-.1,x=470,y=1120,tail="l",fs=52)],
 focus=[[0,335,975,1.85],[1.1,345,985,1.7],[2.4,520,1020,1.0],[b,525,1030,1.03]])
c=D('h3',.3);n=c-b
X(t0=b,kind="seats",mode="miss",cap=0,k="ON SALE",time="MON 5 OCT",fill=[.3,3.0],soldAt=round(n-.55,2),ang=[6,3,-4,0],
 leaves=[[0,'MON 5 OCT','ON SALE'],[.85,'SAT 17 OCT','THE WEEKEND'],[1.7,'SUN 8 NOV','THE WEEKEND'],[2.5,'TUE 1 DEC','THE WEEKEND']],
 lies=[["The weekend 👍",.9,330,1450],["The weekend 👍",1.75,330,1450],["The weekend 👍",2.55,330,1450]],
 focus=[[0,540,980,.86],[n,540,990,.92]])
d=D('s1',.3);m=d-c
X(t0=c,kind="panto",capY=1462,cy=960,front='you',back='part',aud=AUD,ang=[3,1,-3,0],sulkAt=.7,flickAt=2.0,
 mood=dict(y=[[0,'sideR'],[1.8,'dead']]),say=[dict(t="…",at=1.5,out=m-.1,x=560,y=760,tail="l",fs=80)],
 focus=[[0,520,1080,1.25],[1.2,540,1110,1.32],[m,545,1115,1.35]])
T1="Remind me Monday at 9:55: Christmas show tickets go on sale at 10 🎭"
MS=dict(me=1,vn=1,text=T1,at=.5,tm="08:12")
X(t0=d,kind="chat",velvet=1,cap=0,leak=1,clock="08:12",day="TODAY",ang=[18,10,6,6],head=dict(k="NEXT TIME",h="Tell Memopai.",s="a reminder friend in your WhatsApp",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="08:12")])
d2=round(d+2.4,3);X(t0=d2,kind="chat",velvet=1,cap=0,clock="08:12",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="JUST SAY IT",h="Got it! ✅",s="no app, no typing",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Mon 4 Oct · 09:55<br>🎭 Book the show tickets",at=.2,tm="08:12")])
f=D('s2',.3);g=D('s3',.35);q=f
X(t0=f,kind="seats",mode="book",cap=0,taken=.18,tapAt=1.9,gap=.32,okAt=3.25,ang=[-5,3,4,0],
 pings=[dict(time="09:55",t="🎭 Show tickets on sale at 10",at=.2,out=1.75,y=330)],
 focus=[[0,540,960,.86],[1.6,540,1000,.95],[g-f,540,1010,.97]])
e=D('cta',.4)
X(t0=g,kind="panto",ok=1,capY=1462,cy=960,front='kid',back='kid',hs=.5,hx=360,prance=1,aud=[['you',330,1435],['part',640,1440]],pop=[850,1470],ang=[4,1,-4,0],
 mood=dict(k=[[0,'cheese']]),say=[dict(t="Now YOU clap!",at=1.7,out=e-g-.1,x=420,y=930,tail="l",fs=56)],
 focus=[[0,540,820,1.35],[1.4,420,1010,1.45],[3.2,470,1030,1.12],[e-g,480,1035,1.14]])
X(t0=e,kind="end",leak=1,ps="P.S. The back half still isn’t talking. 🐴",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="panto",cy=960,front='you',back='part',aud=AUD,ang=[0,0,0,0],tix=[[560,1300,'TICKET',-1]],card=dict(n='2',x=300,y=1250,at=-1),mood=dict(y=[[0,'nerv']]),focus=[[0,520,1000,.98]])
json.dump(dict(theme="stub",cover=dict(k="TONIGHT · THE CHRISTMAS SHOW",h="No tickets.<br><em>So you’re the horse.</em>",size=104,y=262,t=2000.9),
 caps=dict(h1="You forgot the tickets.\n*So you’re the horse.*",h3="Back half: your partner.\n*Silent all night.*",s3="They loved the real show.\n*Now THEY’RE the horse.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
