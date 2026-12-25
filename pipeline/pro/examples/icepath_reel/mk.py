import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="icepath",mode="slide",capY=1462,cy=960,k="CHRISTMAS DAY",time="12:00",stampOut=2.0,
 g=[0,b+1,540,1100,.40,560,1360,.74],tm=[0,b+1,400,1200,.46,300,1520,.74],cardsAt=1.2,
 say=[dict(t="I'll come in sitting<br>down, love. 🙂",at=2.3,out=b-.05,x=300,y=440,tail="l",fs=46)],
 mood=dict(g=[[0,'wow'],[2.3,'cheese']],t=[[0,'nerv']]),
 ang=[-5,3,4,0],focus=[[0,550,1080,1.55],[2.2,545,1060,1.2],[b,540,1040,1.02]])
c=D('h3',.3)
X(t0=b,kind="icepath",mode="slide",capY=1462,cy=960,
 g=[-1,c-b+1,560,1360,.74,600,1470,.84],tm=[-1,c-b+1,300,1520,.74,250,1640,.84],cardsAt=-2,flip=[[1.0,1,'10'],[1.6,0,'10']],
 mood=dict(g=[[0,'cheese']],t=[[0,'nerv']]),
 ang=[5,-2,-3,1],focus=[[0,470,800,1.45],[1.3,430,960,1.22],[c-b,520,1060,1.08]])
d=D('m1',.3)
X(t0=c,kind="lock",capY=1462,date="Thursday, 24 December",time="21:40",gap=.6,
 items=[["🧔","#2f6b4a","Tom","I'll salt it in the morning 👍","21:40"],["❄️","#2f7ae0","Weather","Tonight −4°C · ice likely","21:30"]],
 tag="MORNING = ICE 🧊",tagAt=round(L['h3']['t1']-c-1.4,2),tagCol="#e8243c",tagY=380,tagX=250)
e=D('m2',.3)
MSG="At 8 tonight, remind Tom: salt the front path 🧂";REP="Got it! ✅ Today · 20:00<br>👍 Tom accepted"
X(t0=d,kind="chat",cap=0,peas=1,clock="19:30",day="CHRISTMAS EVE · THU 24 DEC",ang=[-18,10,-6,6],head=dict(k="⏪ REWIND · CHRISTMAS EVE 19:30",h="No nagging.",s="Tom taps Accept once",at=.1),
 msgs=[dict(me=1,text=MSG,at=.4,tm="19:30"),dict(me=0,text=REP,at=2.0,tm="19:30")])
f=D('r1',.3)
X(t0=e,kind="icepath",mode="salt",capY=1462,cy=960,k="CHRISTMAS EVE",time="20:00",stampOut=1.6,
 tm=[0,f-e,560,1090,.42,500,1520,.78],saltAt=[.6,f-e-.6],
 pings=[dict(time="20:00",t="To Tom · 🧂 Salt the front path",at=.25,y=430,out=1.7)],
 mood=dict(t=[[0,'cheese']]),tag="20:06 · PATH SALTED ✓",tagAt=2.4,tagCol="#12894a",tagY=470,tagX=250,
 ang=[-4,2,4,0],focus=[[0,540,1120,1.3],[f-e,520,1200,1.08]])
g=D('cta',.3)
X(t0=f,kind="icepath",mode="walk",tom=0,capY=1462,cy=960,k="CHRISTMAS DAY ✓",time="12:00",stampOut=1.8,
 g=[0,g-f,540,1060,.40,520,1480,.78],cardsAt=.9,nb=[[230,'0.0'],[390,'0.0'],[790,'0.0']],
 say=[dict(t="Merry Christmas,<br>love! 🎄",at=2.1,out=g-f-.05,x=520,y=440,tail="r",fs=46)],
 mood=dict(g=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,540,1000,1.08],[g-f,530,1060,1.16]])
X(t0=g,kind="end",leak=1,ps="P.S. Gran wants a rematch. 🥌",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],g=[0,1,555,1320,.7,555,1320,.7],tm=[0,1,330,1480,.7,330,1480,.7],cardsAt=-3,mood=dict(g=[[0,'wow']],t=[[0,'nerv']]),focus=[[0,540,1060,1.0]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="scorecard",cover=dict(k="CHRISTMAS DAY · 12:00",h="Nobody salted the path. <em>Gran's a curling stone.</em>",size=84,y=292,t=2000.9),
 caps=dict(h1="Nobody salted the path...\n*Gran's a curling stone.*",h2="Tom sweeps.\nThe neighbours *score it.*",h3="Tom: *'in the morning.'*\nYou didn't want to nag.",m2="*Ping.* Tom grabs\nthe salt.",r1="Gran just *walks in.*\nThe neighbours: *0.0*",cta="Tired of nagging?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
