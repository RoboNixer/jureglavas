import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25)
X(t0=0,kind="bikeroad",mode="wrong",cut=0,capY=1462,cy=960,k="IF YOU LEAVE IT · 25 DEC",time="07:15",apDur=b,ks0=.62,ks1=.86,ky0=1440,ky1=1600,
 mood=dict(k=[[0,'cheese']],y=[[0,'nerv']]),ang=[-5,1,4,0],
 say=[dict(t="Look, no feet! 🚲",at=1.0,out=b-.1,x=560,y=600,fs=50)],
 focus=[[0,540,1180,1.5],[1.6,540,1100,1.25],[3.2,540,980,1.0],[b,540,960,1.04]])
c=D('s1',.3);d=c-b
X(t0=b,kind="bikeroom",mode="nights",capY=1462,cy=960,k="TUE 22 DEC",time="21:30",messAt=2.3,clock=[0,720,2.3],
 leaves=[[0,"21:30","TUE 22 DEC"],[.8,"21:40","WED 23 DEC"],[1.55,"23:58","THU 24 DEC"],[2.3,"03:00","CHRISTMAS EVE"]],
 mood=dict(y=[[0,'cheese']],s=[[0,'nerv']]),
 say=[dict(t="Tomorrow! 👋",at=.1,out=.7,x=170,y=560,fs=48),dict(t="Tomorrow! 👋",at=.85,out=1.45,x=210,y=560,fs=48),dict(t="Tomorrow!! 👋",at=1.6,out=2.2,x=250,y=560,fs=48)],
 ang=[4,1,-3,0],focus=[[0,520,1000,1.12],[2.2,520,1040,1.06],[d,540,1330,1.16]])
e=D('s2',.35);m=e-c
MSG="Tonight at 8, remind me: build Leo's bike 🚲"
X(t0=c,kind="chat",bike=1,cap=0,leak=1,clock="08:02",day="TODAY",ang=[16,9,4,4],
 head=dict(k="NOW · TUE 22 DEC",h="Tell Memopai.",s="A note waits. This texts you.",at=.1),
 msgs=[dict(me=1,text=MSG,at=.4,tm="08:02"),dict(me=0,text="Got it! ✅<br>Today · 20:00<br>🚲 Build Leo's bike",at=1.8,tm="08:02")])
f=D('s3',.3)
X(t0=e,kind="bikeroom",mode="built",capY=1462,cy=960,buildAt=1.75,clock=[0,30,3],
 mood=dict(s=[[0,'sideR']],y=[[0,'cheese']]),
 pings=[dict(time="20:00",t="🚲 Build Leo's bike",at=.1,out=1.6,y=300)],
 ang=[-4,1,3,0],focus=[[0,500,1260,1.25],[1.6,520,1200,1.12],[f-e,560,1150,1.04]])
g=D('cta',.35)
X(t0=f,kind="bikeroad",mode="right",capY=1462,cy=960,k="CHRISTMAS MORNING",time="07:15",stampOut=2.6,apDur=g-f,ks0=.6,ks1=.84,ky0=1440,ky1=1600,yx=255,yy=1210,ys=.5,
 mood=dict(k=[[0,'cheese']],y=[[0,'cheese']]),
 ang=[5,1,-4,0],focus=[[0,540,980,1.0],[2.0,540,1000,1.05],[g-f,540,1120,1.25]])
X(t0=g,kind="end",leak=1,ps="P.S. Leo still tries it with no feet. 🚲",psAt=1.6)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="bikeroad",mode="wrong",cy=960,ang=[0,0,0,0],ks0=.84,ks1=.84,ky0=1600,ky1=1600,apDur=1,focus=[[0,540,1000,1.06]],mood=dict(k=[[0,'cheese']],y=[[0,'nerv']]))
json.dump(dict(theme="bolt",cover=dict(k="IF YOU LEAVE IT · CHRISTMAS",h="You built it at 3 AM.<br><em>Pedals: handlebars.</em>",size=74,y=290,t=2000.9),
 caps=dict(h1="You built the bike at 3 AM.\n*Pedals: on the handlebars.*",h2="“I’ll build it tomorrow.”\n*Every single night.*",s1="Tell Memopai in WhatsApp:\n*tonight at 8.*",s2="20:00. Ping.\n*Built, with the instructions.*",s3="Feet on the pedals.\n*Spare bolts: none.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
