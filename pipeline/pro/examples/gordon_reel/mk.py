import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
def W(t,frac): l=L[t];return l['t0']+(l['t1']-l['t0'])*frac
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.25);c=D('h3',.3);d=round(W('m1',.155),3);e=D('m2',.3);f=D('r1',.3);g=D('cta',.35)
dg=W('h1',.62)
X(t0=0,cut=0,kind="roast",mode="dog",capY=1462,cy=958,k="SUNDAY LUNCH · 13:00",time="Dad’s house",stampOut=b-.1,ang=[-4,1,4,0],bites=[.9,2.0,round(dg+.55,2)],
 say=[dict(t="He’s had seconds. 🙂",at=.55,out=round(dg-.1,2),x=150,y=505,tail="l",fs=46)],
 mood=dict(d=[[0,'cheese'],[1.7,'sideR'],[2.5,'cheese']],g=[[0,'smug']]),
 focus=[[0,560,1000,1.2],[1.6,540,985,1.03],[round(dg-.35,2),540,985,1.03],[round(dg+.35,2),690,985,1.4],[b,700,985,1.48]])
G=dict(name="Dad",sub="online",av="👴")
m0=[dict(date="Sun 13 Dec",at=-1),dict(text="Roast's on! You coming? 🙂",at=-1,tm="10:32"),
 dict(me=1,text="Sorry!! Only just saw this 😩 Next Sunday! 👍",at=round(W('h2',.36)-b,2),typ=0,tm="19:12"),
 dict(date="Sun 20 Dec",at=round(W('h2',.6)-b,2)),dict(text="Did extra potatoes 🥔",at=round(W('h2',.6)-b+.15,2),typ=0,tm="10:30"),
 dict(me=1,text="Nooo, sorry Dad 🙈 Next Sunday, promise!",at=round(W('h2',.82)-b,2),typ=0,tm="19:40")]
X(t0=b,kind="thread",cap=0,atm="rsdine",group=G,k="10:32 → 19:12",time='“Only just <em>saw this.</em>”',ang=[-8,6,3,2],msgs=m0)
X(t0=c,kind="thread",cut=0,cap=0,atm="rsdine",group=G,k="YESTERDAY · SUN 27 DEC",time='He <em>didn’t ask.</em>',ang=[3,2,-3,1],zoomAt=1.3,zoomK=.05,
 msgs=[dict(m,at=-1) for m in m0]+[dict(date="Yesterday",at=.1),dict(img=dict(kind='rsdog'),text="Gordon says thanks for the jumper 🙂",at=round(W('h3',.45)-c,2),typ=0,tm="13:06")])
X(t0=d,kind="chat",cap=0,retro=1,clock="09:15",day="MONDAY 28 DEC",ang=[-15,9,-5,5],
 head=dict(k="TODAY · ONE TEXT",h="Just <em>tell it once.</em>",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every Sunday at 11, remind me: lunch at Dad's 🍗",at=round(W('m1',.32)-d,2),tm="09:15"),dict(me=0,text="Got it! ✅<br>Every Sunday · 11:00 🔁",at=round(W('m1',.68)-d,2),tm="09:15")])
X(t0=e,kind="lock",date="Sunday, 3 January",time="11:00",gap=1.5,capY=1462,items=[["🍗","#25d366","WhatsApp · Memopai","Lunch at Dad's 🍗","11:00"]],tag="11:05 · I GRAB MY COAT",tagAt=2.0,tagCol="#a83c10",tagY=1345,tagX=200)
gd=round(W('r1',.58)-f,2)
X(t0=f,kind="roast",mode="ok",capY=1462,cy=958,k="SUN 3 JAN · 13:00",time="Dad’s house ✓",stampOut=gd,ang=[4,1,-4,0],
 say=[dict(t="You came! 🥹",at=.55,out=round(gd-.05,2),x=170,y=500,tail="l",fs=50)],
 mood=dict(d=[[0,'cheese']],y=[[0,'cheese'],[1.5,'sideL'],[2.3,'cheese']],g=[[0,'side'],[gd,'mad']]),
 focus=[[0,640,1000,1.16],[1.3,530,985,1.03],[round(gd-.25,2),530,985,1.03],[round(gd+.45,2),530,930,1.42],[g-f,530,930,1.52]])
X(t0=g,kind="end",leak=1,ps="P.S. Gordon kept the jumper. 🐶",psAt=1.5)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="roast",mode="dog",cy=1240,ang=[0,0,0,0],focus=[[0,555,1040,1.08]],bites=[-1,-1])
json.dump(dict(theme="retro",cover=dict(k="SUNDAY LUNCH AT DAD’S",h="He sets a plate for me.<br><em>The dog eats it.</em>",size=76,y=300,t=2000.6),
 caps=dict(h1="My dad sets a plate for me.\n*The dog eats it.*",m2="Sunday, 11:00. *Ping.*\nCoat, keys... go.",r1="Same table. Same plate.\n*Gordon is furious.*",cta=""),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
