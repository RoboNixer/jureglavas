import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('m1',.3)
X(t0=0,cut=0,kind="poolwalk",mode="walk",capY=1462,cy=960,k="SUNDAY · 12:40",time="NO LIFT HOME.",stampOut=b-1.0,
 walk=[0,b,300,560],px=830,
 say=[dict(t="It's only 3 km, son. 🙂",at=.5,out=b-.1,x=250,y=470,tail="l",fs=50)],
 mood=[[0,'dead'],[2.4,'sideR'],[3.4,'dead']],pmood=[[0,'wow']],
 ang=[-4,2,3,0],focus=[[0,330,800,1.55],[1.6,400,880,1.3],[3.0,480,960,1.05],[b,540,960,1.0]])
MSG="Every Sunday at quarter to twelve, remind me to get Dad from the pool 🏊"
REP="Got it! ✅ Every Sunday · 11:45<br>Get Dad from the pool 🏊"
c=round(L['m2']['t0']-.3,3)
X(t0=b,kind="chat",cap=0,tile=1,clock="21:10",day="SATURDAY",ang=[-16,9,-5,5],
 head=dict(k="⏪ REWIND · SATURDAY",h="Just say it.",s="your reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text=MSG,at=.5,tm="21:10"),dict(me=0,text=REP,at=round(L['m1']['t1']-b-2.2,2),tm="21:10")])
f=D('cta',.3)
X(t0=c,kind="poolwalk",mode="ok",capY=1462,cy=960,k="NEXT SUNDAY · 11:58",time="ON TIME.",stampOut=2.4,cx=790,
 walk=[2.4,2.6,450,330],waveAt=5.4,mood=[[0,'cheese']],
 pings=[dict(time="11:45",t="🏊 Get Dad from the pool",at=.15,y=320,out=2.2)],
 tag="PICKED UP ✓",tagAt=5.3,tagCol="#12894a",tagY=560,tagX=200,
 ang=[3,1,-3,0],focus=[[0,560,1050,1.25],[2.2,540,1020,1.05],[4.6,520,980,1.0],[f-c-1.6,420,880,1.3],[f-c,400,850,1.42]])
X(t0=f,kind="end",leak=1,ps="P.S. The goggles stay on. That's just Dad. 🥽",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,walk=[0,1,430,430],focus=[[0,500,700,1.1]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="pool",cover=dict(k="SUNDAY · 12:40",h="You forgot Dad.<br>He's walking home <em>in his trunks.</em>",size=72,y=300,t=2000.6,board=1),
 caps=dict(h1="You forgot Dad at the pool...\n*so he's walking home.*",m2="11:45. *Ping.*\nYou're already outside.",r1="He still wears\n*the goggles home.*",cta="Someone counting on you?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
