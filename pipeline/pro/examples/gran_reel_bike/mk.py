import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="granbike",mode="dark",cut=0,capY=1462,cy=1000,k="FRI 25 DEC · IF YOU FORGET",time="17:30",spd=13,
 mood=dict(g=[[0,'cheese'],[1.6,'nerv'],[2.9,'cheese']],y=[[0,'nerv'],[2.8,'dead'],[3.6,'nerv']]),
 say=[dict(t="Is it golden yet?!",at=2.3,out=b-.1,x=515,y=478,tail="l",fs=44)],
 ang=[-6,1,4,0],focus=[[0,440,700,1.68],[1.0,450,730,1.55],[2.3,545,930,1.0],[b,545,940,1.05]])
g1=b+3.55
X(t0=b,kind="pedalhall",capY=1462,cy=960,k="BBC EXPERIMENT · 2009",time="1 cyclist",n0=.35,nd=2.3,
 ang=[5,2,-4,0],focus=[[0,540,1230,2.0],[.5,540,1200,1.8],[2.5,540,930,1.0],[3.6,540,940,1.04]])
c=D('s1',.3)
X(t0=g1,kind="granbike",mode="dark",capY=1462,cy=1060,k="YOU HAVE",time="1 Gran",spd=16,mood=dict(g=[[0,'wow']],y=[[0,'dead']]),
 ang=[4,0,-3,0],focus=[[0,430,900,1.5],[c-g1,400,800,1.18]])
e=D('s2',.35)
MSG="On the 21st of every month at 18:00, remind me: pay the electricity bill 💡"
X(t0=c,kind="chat",cable=1,cap=0,leak=1,clock="10:00",day="TODAY",ang=[-15,8,-4,4],
 head=dict(k="NOW · MON 21 DEC",h="Text it once.",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text=MSG,at=.45,tm="10:00"),dict(me=0,text="Got it! ✅<br>Every month · 21st · 18:00<br>💡 Pay the electricity bill",at=1.9,tm="10:00")])
f=D('s3',.3)
X(t0=e,kind="granbike",mode="pay",capY=1462,cy=980,k="TONIGHT · MON 21 DEC",time="18:00",stampOut=.01,paidAt=1.85,
 mood=dict(y=[[0,'wow'],[.9,'sideL'],[1.85,'cheese']]),
 pings=[dict(time="18:00",t="💡 Pay the electricity bill",at=.1,out=2.5,y=300)],
 ang=[-4,1,3,0],focus=[[0,560,900,1.0],[1.5,620,860,1.35],[f-e,560,920,1.08]])
g=D('cta',.35)
X(t0=f,kind="granbike",mode="day",capY=1462,cy=1000,k="FRI 25 DEC · YOU PAID",time="17:30",spd=9,stampOut=2.3,plugAt=2.6,plugX=520,plugY=1200,
 mood=dict(g=[[0,'cheese']],y=[[0,'cheese'],[2.4,'sideL']]),
 ang=[5,1,-4,0],focus=[[0,800,930,1.9],[1.3,795,930,1.8],[2.4,540,940,1.0],[g-f,430,900,1.12]])
X(t0=g,kind="end",leak=1,ps="P.S. Gran’s done 40 km. 🚴‍♀️",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="granbike",mode="dark",cy=1185,spd=13,ang=[0,0,0,0],focus=[[0,540,900,1.12]],mood=dict(g=[[0,'cheese']],y=[[0,'nerv']]))
json.dump(dict(theme="bill",cover=dict(k="ELECTRICITY BILL: UNPAID",h="Christmas dinner<br>runs on <em>Gran.</em>",size=84,y=290,t=2000.55),
 caps=dict(h1="You forgot the electricity bill.\n*The turkey runs on Gran.*",h2="One house took *80 cyclists.*\nYou’ve got *one Gran.*",s2="18:00. Ping.\n*You pay. Sorted.*",s3="Lights on. Turkey golden.\n*Nobody’s told Gran.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
