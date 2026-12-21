import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.32);ea=round(L['h1']['t1']-.12,2)
hud=lambda n:"RANGE: "+"🥕"*n
A=dict(kind="evroad",mode="donkey",capY=1462,cy=960,k="IF YOU FORGET TO PLUG IN",time="WED 23 DEC",v=.4,eatAt=ea,
 hud=[[0,"RANGE: 4 CARROTS 🥕","#0f5c6b"],[ea,"RANGE: 0 😐","#e0361f"]],
 stampOut=ea-.45,say=[dict(t="Mum. He’s empty. 😐",at=ea+.4,out=b-.1,x=160,y=352,tail="r",fs=54)],
 mood=dict(y=[[0,'nerv'],[2.4,'dead'],[ea,'wow'],[ea+.7,'dead']],k=[[0,'cheese'],[ea,'wow'],[ea+.6,'dead']]),
 ang=[-4,1,4,0],focus=[[0,470,905,1.34],[1.3,475,908,1.28],[2.4,540,960,1.0],[ea-.4,540,960,1.02],[ea+.05,490,960,1.14],[b,500,950,1.18]])
X(t0=0,cut=0,**A)
c=D('m1',.32)
off=round(L['h2']['t1']-b-1.0,2)
X(t0=b,kind="evdrive",mode="later",capY=1462,cy=960,k="TOMORROW NIGHT",time="TUE 22 DEC",offAt=off,mood=dict(y=[[0,'dead'],[1.6,'sideR'],[off-.6,'dead']]),
 say=[dict(t="Later. 🥱",at=1.75,out=off-.05,x=330,y=640,tail="l",fs=60)],ang=[5,1,-4,0],focus=[[0,640,1250,1.6],[.6,630,1240,1.52],[1.5,520,975,1.02],[c-b,480,1000,1.1]])
d=D('m2',.32)
X(t0=c,kind="chat",cap=0,rug=1,clock="22:04",day="TONIGHT",ang=[-18,10,-6,6],head=dict(k="NO NEW APP, JUST A CHAT",h="Text it tonight.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 8 in the evening, remind me: plug in the car 🔌",at=.4,tm="22:04"),dict(me=0,text="Got it! ✅ Tue 22 Dec · 20:00<br>🔌 Plug in the car",at=1.9,tm="22:04")])
e=D('r1',.32)
X(t0=d,kind="evdrive",mode="plug",capY=1462,cy=960,k=None,time=None,pings=[dict(time="20:00",t="🔌 Plug in the car",at=.1,out=2.0,y=300)],takeAt=.5,inAt=1.75,pct=[3,100,1.85,max(.7,e-d-2.1)],
 mood=dict(y=[[0,'sideR'],[1.75,'cheese']]),ang=[-4,1,4,0],focus=[[0,540,985,1.04],[1.2,540,985,1.04],[2.0,420,1130,1.27],[e-d,430,1130,1.3]])
f=D('cta',.32)
X(t0=e,kind="evroad",mode="lift",capY=1462,cy=960,k="SAME ROAD ✓",time="WED 23 DEC",v=.62,d0=3,stampOut=1.7,
 mood=dict(y=[[0,'cheese']],k=[[0,'cheese']]),ang=[4,1,-4,0],focus=[[0,540,1090,1.36],[1.0,540,1080,1.3],[1.9,540,960,1.0],[2.9,540,950,1.03],[f-e,518,955,1.1]])
X(t0=f,kind="end",leak=1,ps="P.S. He still wants paying. 🥕",psAt=1.4)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(A);cv.update(t0=2000,t1=2010,hud=None,k=None,time=None,eatAt=None,mood=dict(y=[[0,'nerv']],k=[[0,'cheese']]),focus=[[0,520,870,1.06]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="evplate",cover=dict(k="FORGOT TO CHARGE THE CAR",h="Range: <em>4 carrots.</em>",size=82,y=292,t=2000.9),
 caps=dict(h1="Forgot to charge the car.\n*Going by donkey.*",h2="“I’ll plug it in\n*later.*”",m2="Tuesday, 20:00. *Ping.*\nPlugged in.",r1="100%.\n*The donkey gets a lift.*",cta="Long drive this week?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'eat',ea)
