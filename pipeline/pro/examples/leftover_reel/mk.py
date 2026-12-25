import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="leftover",mode="wrong",capY=1462,cy=960,k="CHRISTMAS DAY",time="FRI 25 DEC · 21:40",stampOut=b-.9,
 say=[dict(t="Boxing Day<br>sandwiches...? 😐",at=1.6,out=b-.05,x=150,y=470,tail="l",fs=48)],
 mood=dict(y=[[0,'sideR'],[2.2,'dead']]),
 ang=[-5,2,4,0],focus=[[0,470,1040,1.38],[1.4,500,1030,1.24],[2.8,540,1000,1.06],[b,540,990,1.02]])
c=D('m1',.3)
X(t0=b,kind="lock",capY=1462,date="Friday, 25 December",time="15:25",gap=.55,
 items=[["🍿","#e8396f","Family","Film's starting! Sofa NOW 🎬","15:20"],["👵","#3b6fd8","Gran","Who's got the cracker? 🎉","15:05"]],
 tag="TURKEY STILL OUT 🦃",tagAt=round(L['h2']['t1']-b-1.2,2),tagCol="#e8304a",tagY=380,tagX=250)
d=D('m2',.3)
MSG="At 3:30, remind me: leftovers in the fridge 🦃";REP="Got it! ✅ Today · 15:30<br>🦃 Leftovers in the fridge"
X(t0=c,kind="chat",cap=0,clock="14:05",day="TODAY · FRI 25 DEC",ang=[-18,10,-6,6],head=dict(k="⏪ REWIND · 14:05",h="Text it at lunch.",s="Fridge within 2 hours · USDA, FSA",at=.1),
 msgs=[dict(me=1,text=MSG,at=.4,tm="14:05"),dict(me=0,text=REP,at=1.9,tm="14:05")])
e=D('r1',.3)
X(t0=d,kind="chat",cut=0,cap=0,clock="15:30",day="FRI 25 DEC",ang=[-9,7,5,4],roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,
 head=dict(k="FRI 25 DEC · 15:30",h="Ping. Fridge.",s="before the film wins",at=.1),notif=["15:30","🦃 Leftovers in the fridge"],notifAt=.25,
 msgs=[dict(me=1,text=MSG,at=-1,tm="14:05"),dict(me=0,text=REP,at=-1,tm="14:05")],
 tag="IN THE FRIDGE ✓",tagAt=1.2,tagCol="#12894a",tagY=1350,tagX=430)
f=D('cta',.3)
X(t0=e,kind="leftover",mode="right",capY=1462,cy=960,k="BOXING DAY ✓",time="SAT 26 DEC · 12:30",stampOut=2.4,
 mood=dict(y=[[0,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,540,980,1.02],[2.0,520,1000,1.1],[f-e,480,1010,1.18]])
X(t0=f,kind="end",leak=1,ps="P.S. Waffles got the crust. 🐶",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],mood=dict(y=[[0,'dead']]),focus=[[0,520,1030,1.1]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="menu",cover=dict(k="LEFT THE TURKEY OUT",h="So the dog ate <em>Boxing Day.</em>",size=88,y=292,t=2000.9),
 caps=dict(h1="Leave the turkey out...\n*the dog eats Boxing Day.*",h2="In the fridge within *2 hours.*\nBut first... the film.",m2="15:30. *Ping.*\nLeftovers away.",r1="Boxing Day? *Sandwiches.*\nWaffles gets the crust.",cta="Job for today?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
