import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)+1.4
X(t0=0,kind="ponyroom",mode="ride",capY=1462,cy=960,dx=560,ds=.86,k="SUNDAY · 27 DEC",time="LIVING ROOM · 19:40",stampOut=b-.9,
 say=[dict(t="Trot on, Dad. 😐",at=.05,out=b-.05,x=300,y=470,tail="r",fs=52)],mood=dict(y=[[0,'nerv']],a=[[0,'dead']]),
 ang=[-6,3,4,0],focus=[[0,520,1060,1.08],[2.2,520,1100,1.12],[b,500,1120,1.24]])
c=D('f1',.3)
X(t0=b,kind="lock",capY=1462,date="Sunday, 27 December",time="19:42",gap=.8,
 items=[["📝","#ffc83a","Notes","book Ava's riding lessons!! (after hols)","24 Dec"],["🐴","#e8304a","Ava","Is it Saturday yet? 🐴","19:41"]],
 tag="STILL NOT BOOKED",tagAt=round(L['h2']['t1']-b-1.0,2),tagCol="#e8304a",tagY=330,tagX=220)
d=D('f2',.25)
X(t0=c,kind="paddock",mode="fact",capY=1462,cy=960,k="FUN FACT · HORSES",time="ONE STUDY",src="Hanggi & Ingersoll 2009 · Animal Cognition",srcAt=1.0,
 count=[0,10,.4,2.6],k2="YEARS LATER · NO PRACTICE",cY=560,task=dict(at=1.2,pickAt=2.9,y=840,lab="Pick the BIGGER one",ok="✓ Still knew it"),
 hx=700,hy=1700,hs=.78,ang=[-6,5,4,1],focus=[[0,540,1020,1.0],[d-c,560,1080,1.06]])
e=D('s1',.3)
X(t0=d,kind="ponyroom",mode="ride",capY=1462,cy=960,dx=560,ds=.86,k="YOU",time="DAY 3 · STILL TROTTING",mood=dict(y=[[0,'dead']],a=[[0,'sideL']]),trot=2.6,
 ang=[4,4,-3,0],focus=[[0,370,1060,1.75],[e-d,380,1060,1.55]])
f=D('s2',.3)
MSG="Monday at 9, remind me: book Ava's riding lessons 🐴";REP="Got it! ✅<br>Mon 28 Dec · 09:00 🐴"
X(t0=e,kind="chat",cap=0,clock="19:44",day="TODAY · SUN 27 DEC",ang=[-16,9,-5,5],knit=1,
 head=dict(k="TODAY · 19:44",h="Say it <em>once.</em>",s="Memopai = your reminder in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text=MSG,at=.45,tm="19:44"),dict(me=0,text=REP,at=2.6,tm="19:44")])
g=D('s3',.3)
X(t0=f,kind="lock",capY=1462,date="Monday, 28 December",time="09:00",gap=.8,items=[["🐴","#25d366","Memopai","Book Ava's riding lessons 🐴","now"]],
 tag="09:04 · BOOKED ✓",tagAt=1.3,tagCol="#1f8f5b",tagY=1240,tagX=230)
hh=D('cta',.35)
X(t0=g,kind="paddock",mode="ok",capY=1462,cy=960,k="SATURDAY ✓",time="FIRST LESSON · 10:00",stampOut=2.4,ride=[720,470],you=820,hy=1640,hs=.92,
 say=[dict(t="A real one! 🐴",at=.6,out=hh-g-.1,x=200,y=560,tail="r",fs=52)],
 ang=[5,3,-4,0],focus=[[0,560,1150,1.12],[hh-g,540,1080,1.0]])
X(t0=hh,kind="end",leak=1,ps="P.S. The cushion's back on the sofa. 🛋️",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,k=None,time=None,say=[],stampOut=None,focus=[[0,520,1120,1.06]],ang=[0,0,0,0]);X(**cv)
json.dump(dict(theme="scorecard",cover=dict(k="A HORSE REMEMBERS FOR 10 YEARS",h="You forgot to book one... <em>so you're the horse.</em>",size=92,y=290,t=2000.55,shade=1,shadeCol="20,50,38"),
 caps=dict(h1="Horses: 10-year memory.\n*You forgot to book one.*",h2="Her Christmas present.\n*“After the holidays.”*",f1="10 years, no practice:\n*they still knew it.*",f2="Ten years.\n*You: not past Boxing Day.*",s1="Say it once in WhatsApp:\n*Monday 9:00, book lessons.*",s2="Monday, 9:00: ping.\n*You call. Booked.*",s3="Saturday: a real pony.\n*Your knees get a break.*",cta="Said “after the holidays”?\n*Text Memopai.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
