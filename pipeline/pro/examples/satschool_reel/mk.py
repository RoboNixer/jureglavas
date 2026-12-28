import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('p1',.25)
X(t0=0,cut=0,kind="carfront",capY=1476,cy=985,k="SAT 9 JAN · 08:25",time="SCHOOL: CLOSED",stampOut=b-.9,
 say=[dict(t="It's Saturday, Dad. 🙂",at=.45,out=b-.1,x=385,y=470,tail="l",fs=50)],
 mood=dict(d=[[0,'cheese'],[1.5,'sideL'],[2.7,'nerv']],j=[[0,'dead'],[2.7,'sideR']],k=[[0,'dead']],m=[[0,'cheese']]),
 ang=[-4,2,3,0],focus=[[0,540,962,1.62],[1.3,540,962,1.5],[2.5,540,930,1.06],[b-.6,540,930,1.03],[b,560,950,1.12]])
c=D('m1',.3)
X(t0=b,kind="daystrip",mode="alarm",capY=1476,cy=960,k="YOUR ALARM · 07:00",time="Every. Single. Day.",stampOut=1.65,y0=486,pitch=134,rowAt=.05,gap=.13,bad=[5,6],badAt=1.75,ang=[-9,3,6,-1],focus=[[0,540,960,1.0],[1.6,540,960,1.0],[2.1,540,1060,1.1],[c-b,540,1080,1.13]])
d=D('m2',.35)
X(t0=c,kind="chat",cap=0,blazer=1,clock="20:00",day="TODAY",ang=[-15,8,-5,5],
 head=dict(k="⏪ REWIND · SUNDAY 3 JAN",h="Just say <em>which days.</em>",s="Memopai = reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every weekday at 7am, remind me: school run 🎒",at=.7,tm="20:00"),dict(me=0,text="Got it! ✅ Mon–Fri · 07:00",at=2.7,tm="20:00"),
  dict(me=1,text="Remind Jo every Tuesday at 7am: PE kit 👟",at=3.9,tm="20:01"),dict(me=0,text="Got it! ✅ I'll ask Jo to accept.",at=5.7,tm="20:01")])
f=D('r1',.3)
X(t0=d,kind="daystrip",mode="memo",capY=1476,cy=960,k="MEMOPAI · 07:00",time="Mon–Fri. Not Sat.",stampOut=1.6,y0=486,pitch=134,rowAt=.1,gap=.16,exAt=1.95,zAt=3.3,rows=[["School run 🎒"],["School run","Jo: PE kit 👟"],["School run 🎒"],["School run 🎒"],["School run 🎒"],0,0],
 ang=[8,2,-6,0],focus=[[0,540,900,1.05],[1.7,540,900,1.05],[2.1,560,760,1.18],[2.9,560,780,1.18],[3.3,560,1000,1.0],[f-d,585,1040,1.04]])
g=D('cta',.3)
X(t0=f,kind="bigbed",capY=1462,cy=960,k="SAT 9 JAN · 08:25",time="Not a word. 😴",stampOut=2.3,dogAt=2.75,
 say=[dict(t="It's Saturday, Rocket. 🙂",at=3.45,out=g-f-.05,x=130,y=500,tail="r",fs=52)],
 mood=dict(k=[[0,'sleep'],[3.35,'dead']]),ang=[4,1,-3,0],focus=[[0,540,1010,1.12],[2.4,540,980,1.0],[3.1,540,1040,1.05],[g-f,540,1060,1.14]])
X(t0=g,kind="end",leak=1,ps="P.S. Rocket did his homework. 🐶",psAt=1.6)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="carfront",cy=1200,ang=[0,0,0,0],focus=[[0,540,1040,1.12]],mood=dict(d=[[0,'nerv']],j=[[0,'dead']],k=[[0,'dead']],m=[[0,'cheese']]))
json.dump(dict(theme="exbook",cover=dict(k="8:25 AT THE SCHOOL GATES",h="Everyone up. Dressed.<br><em>It's Saturday.</em>",size=68,y=290,t=2000.6),
 caps=dict(h1="Up. Dressed. In the car.\nOn a *Saturday.*",p1="One alarm, for every day.\nYou *obeyed it.*",m2="You Mon–Fri. Jo Tuesdays.\nSaturday? *Not a word.*",r1="Everyone's still in bed.\nNobody *told the dog.*",cta="School mornings a mess?\n*Text Memopai.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
