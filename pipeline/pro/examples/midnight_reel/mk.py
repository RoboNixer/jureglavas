import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.25);c=D('h3',.25);d=D('m1',.3);e=D('m2',.3);f=D('r1',.3);g=D('cta',.3)
A=dict(kind="midlunch",cut=0,capY=1470,cy=960,ang=[-5,2,4,0],hour=23.97,burn=.3,yin=.05,k="IF YOU FORGET",time="FRI 25 DEC · 23:58",stampOut=2.3,
 mood=dict(g=[[0,'sleep']],p=[[0,'sleep'],[2.4,'groggy']],k=[[0,'sleep']],y=[[0,'proud']]),
 say=[dict(t="Is it Boxing Day? 😴",at=2.7,x=150,y=500,tail="l",fs=50)],
 focus=[[0,600,900,1.55],[1.3,560,980,1.15],[2.6,540,1000,.98],[b,540,1000,1.0]])
X(t0=0,**A)
X(t0=b,kind="midlunch",capY=1470,cy=960,ang=[4,0,-3,0],you=0,tl=[14,23.95,c-b-.3],k="CHRISTMAS DAY",time="14:00",
 leaves=[[0,'14:00'],[.8,'16:00','CHRISTMAS DAY'],[1.6,'19:00','TURKEY IN AT LAST'],[2.4,'21:00','STILL COOKING'],[3.1,'23:58','STILL COOKING']],
 mood=dict(g=[[0,'wake'],[1.7,'sleep']],p=[[0,'wake'],[2.6,'sleep']],k=[[0,'wake'],[1.0,'sleep']]),
 focus=[[0,540,820,1.05],[c-b,540,900,1.12]])
X(t0=c,kind="lock",date="Thursday, 24 December",time="22:00",gap=1.0,capY=1462,items=[["👩","#e8396f","Mum","Turkey in by 9 tomorrow! 🦃","Tue"],["📝","#f2c14e","Notes","TURKEY 9AM!!","Wed"]],
 tag="A NOTE DOESN'T PING",tagAt=1.6,tagCol="#c81d38",tagY=1345,tagX=250)
X(t0=d,kind="chat",cap=0,clock="22:00",day="TONIGHT · CHRISTMAS EVE",ang=[-14,8,-5,5],head=dict(k="LIKE TEXTING A FRIEND",h="Just say when.",s="Memopai = your reminder in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 9, remind me: turkey in the oven 🦃",at=.5,tm="22:00"),dict(me=0,text="Got it! ✅ Fri 25 Dec · 09:00<br>🦃 Turkey in the oven",at=2.1,tm="22:00")])
X(t0=e,kind="lock",date="Friday, 25 December",time="09:10",gap=1.4,capY=1462,items=[["🦃","#25d366","WhatsApp · Memopai","Turkey in the oven 🦃","09:00"],["😴","#7a2a5a","You","snooze","09:00"],["🦃","#25d366","WhatsApp · Memopai","Turkey in the oven 🦃 (again)","09:10"]],
 tag="TURKEY IN ✓ 09:10",tagAt=3.9,tagCol="#1f6b43",tagY=1345,tagX=250)
X(t0=f,kind="midlunch",capY=1470,cy=960,ang=[4,1,-4,0],hour=14.0,burn=1,bird=1,food=1,k="WITH Memopai",time="FRI 25 DEC · 14:00 ✓",stampOut=1.6,
 mood=dict(g=[[0,'cheer']],p=[[0,'cheer']],k=[[0,'cheer']],y=[[0,'cheese']]),
 say=[dict(t="Lunch at lunchtime! 🦃",at=1.1,x=150,y=500,tail="l",fs=50)],focus=[[0,540,1150,1.4],[g-f,540,990,1.0]])
X(t0=g,kind="end",leak=1,ps="P.S. Grandma napped at 3. 😴",psAt=1.3)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'] if i+1<len(sc) else TL['total'],3)
X(**dict(A,t0=2000,t1=2010,k=None,time=None,yin=None,say=[],mood=dict(g=[[0,'sleep']],p=[[0,'sleep']],k=[[0,'sleep']],y=[[0,'proud']]),focus=[[0,540,800,1.0]]))
json.dump(dict(theme="crown",cover=dict(k="FORGOT TO PUT THE TURKEY IN",h="So Christmas lunch<br><em>is at midnight.</em>",size=92,y=260,t=2000.6),
 caps={'h1':"Forget the turkey tomorrow...\nlunch is *at midnight.*",'h2':"Presents. Paper. Chaos.\nTurkey in at *seven.*",'h3':"“I'll put it in *first thing.*”",'m2':"9:00 *ping.* Busy? *Snooze.*\n9:10: it's back.",'r1':"Lunch at two.\n*Everyone awake.*",'cta':"Turkey tomorrow?\n*Text Memopai tonight.*"},
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0']) for s in sc])
