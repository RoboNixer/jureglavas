import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
K1=dict(c='#3a7be0',h='#ff8a3d',sk='#a56a42',hr='#20110c',p='#5a2c82',scarf='#ffd43b');K2=dict(c='#ff7da6',h='#7d4be0',sk='#f6d2b6',hr='#c98a3a',p='#12867c',scarf='#3ddbc4')
K3=dict(c='#2fae7a',h='#fff',sk='#7a4a2c',hr='#20110c',p='#22305e',scarf='#ff8a3d');K4=dict(c='#ffb23f',h='#2b7fd6',sk='#e8b48f',hr='#4a2416',p='#7a1f5c',scarf='#b46bff')
b=D('h2',.3)
A=dict(kind="rink",mode="peng",capY=1462,cy=960,k="SATURDAY · THE ICE RINK",time="15:10",gx=590,gy=1350,gs=1.0,v=430,
 pass_=[dict(K1,y=1205,s=.62,v=170,ph=.28),dict(K2,y=1190,s=.58,v=-150,ph=.62),dict(K3,y=1215,s=.64,v=240,ph=.02),dict(K4,y=1440,s=1.0,v=1050,at=1.25,front=1)],
 mood=dict(y=[[0,'nerv'],[2.6,'dead'],[4.1,'nerv']],k=[[0,'cheese']]),say=[dict(t="Go, penguin! 🐧",at=2.5,out=b-.15,x=170,y=600,tail="l",fs=52)],
 ang=[-5,1,4,0],focus=[[0,640,960,1.55],[1.5,600,980,1.3],[3.2,540,1000,1.02],[b,540,990,1.06]])
def P(d): d=dict(d);d['pass']=d.pop('pass_');return d
X(t0=0,cut=0,**P(A))
c=D('m1',.3);q=.5
go=[[.35,4],[.85,1],[1.35,3],[1.85,0],[2.55,2]]
X(t0=b,kind="penghut",capY=1462,cy=960,k="PENGUINS LEFT: 5",time="MON",leaves=[[0,"MON","PENGUINS LEFT: 5"],[.45,"TUE","PENGUINS LEFT: 4"],[.95,"WED","PENGUINS LEFT: 3"],[1.45,"THU","PENGUINS LEFT: 2"],[1.95,"FRI","PENGUINS LEFT: 1"],[2.75,"FRI","PENGUINS LEFT: 0"]],
 go=go,soldAt=2.75,say=[dict(t="“Tomorrow!” 👍",at=.3,out=2.7,x=580,y=330,tail="r",fs=46)],mood=dict(g=[[0,'cheese'],[1.4,'sideL'],[2.7,'dead']]),
 ang=[5,1,-4,0],focus=[[0,540,915,1.2],[1.6,540,945,1.04],[c-b,540,930,1.14]])
d=D('m2',.3)
X(t0=c,kind="chat",cap=0,rink=1,clock="10:02",day="THIS TIME · MON 21 DEC",ang=[18,10,6,6],head=dict(k="NO NEW APP",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tonight at 7, remind me: book Leo's skating penguin 🐧",at=.4,tm="10:02"),dict(me=0,text="Got it! ✅ Today · 19:00<br>🐧 Book Leo's skating penguin",at=1.9,tm="10:02")])
e=D('r1',.3)
X(t0=d,kind="penghut",capY=1462,cy=960,k=None,time=None,pings=[dict(time="19:00",t="🐧 Book Leo's penguin",at=.1,out=1.45,y=300)],resAt=1.75,resT="LEO ✓",mood=dict(g=[[0,'cheese']]),
 ang=[-4,1,4,0],focus=[[0,540,930,1.05],[1.3,540,945,1.1],[e-d,540,1030,1.4]])
f=D('cta',.3)
X(t0=e,kind="rink",mode="ok",capY=1462,cy=960,k="NEXT SATURDAY",time="15:10 ✓",stampOut=1.3,gx=500,gy=1360,gs=.92,v=460,overAt=2.6,inAt=.95,**{'pass':[dict(K1,y=1205,s=.62,v=150,ph=.7),dict(K2,y=1190,s=.58,v=-170,ph=.35),dict(K4,y=1210,s=.62,v=210,ph=.1)]},
 mood=dict(y=[[0,'cheese'],[3.6,'dead']],k=[[0,'cheese'],[2.7,'sideL']]),say=[dict(t="You were faster. 😌",at=3.05,out=f-e-.05,x=490,y=590,tail="l",fs=54)],
 ang=[4,1,-4,0],focus=[[0,680,1170,1.6],[.8,670,1165,1.5],[2.0,540,1000,1.04],[f-e,560,1010,1.1]])
X(t0=f,kind="end",leak=1,ps="P.S. You kept the beak. 🐧",psAt=1.4)
for i,s in enumerate(sc): s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=P(A);cv.update(t0=2000,t1=2010,say=[],k=None,time=None,mood=dict(y=[[0,'nerv']],k=[[0,'cheese']]),focus=[[0,540,900,1.1]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="rink",cover=dict(k="EVERY KID GETS A SKATING PENGUIN",h="You forgot to book one.<br><em>You’re the penguin.</em>",size=74,y=280,t=2000.9),
 caps=dict(h1="You forgot the penguin.\n*So you’re the penguin.*",h2="“I’ll book it tomorrow.”\n*Friday: sold out.*",m2="19:00. *Ping.*\nYou book it.",r1="Same rink. *Real penguin.*\nYour kid’s verdict?",cta="Something to book?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
