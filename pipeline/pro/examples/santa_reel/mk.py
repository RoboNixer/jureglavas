import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
T=lambda t:L[t]['t0']
sc=[];X=lambda **k:sc.append(k)
b=T('h2')-.3
X(t0=0,kind="secretsanta",mode="you",cut=0,capY=1462,cy=985,k="CHRISTMAS EVE",time="18:00",poke=[2.5,4.3],
  mood=dict(y=[[0,'nerv']],g=[[0,'wow']],d=[[0,'sideR']],p=[[0,'dead']],k=[[0,'sideL'],[4.4,'wow']]),
  say=[dict(t="Wait… YOU’RE the present?",at=3.0,out=b-.1,x=250,y=430,tail="r",fs=52)],
  focus=[[0,560,860,1.65],[1.8,555,900,1.35],[2.9,540,960,.97],[b,540,975,1.0]])
X(t0=b,kind="thread",cap=0,group=dict(name="Family 🎄",sub="Gran, Grandad, Sam, Mia, Leo, You",av="🎅"),
  k="THE FAMILY GROUP",time="“Details <em>later</em> 👍”",ang=[-8,7,3,2],tag="DETAILS SENT: 0",tagAt=3.3,tagY=1440,tagX=170,
  msgs=[dict(date="Sunday 1 November",at=-1),dict(me=1,text="Secret Santa this year! 🎅 €20 each. Details later 👍",at=-1,tm="19:02",rx="❤️ 5",rxAt=-1),
        dict(date="Thursday 24 December",at=.4),dict(who="Gran",col="#c2185b",text="Are we doing presents?? 🎁",at=.8,tm="17:40"),
        dict(who="Grandad",col="#e65100",text="What Secret Santa? 😅",at=1.8,tm="17:41"),dict(who="Leo",col="#1565c0",text="details later = never 💀",at=2.7,tm="17:41",rx="😂 4",rxAt=3.1)])
c=T('s1')-.3
HI=dict(me=0,text="Hi! 👋 What should I remember?",at=-1,tm="19:30")
M1="On 1 Dec at 6pm, remind Gran, Grandad, Sam, Mia and Leo: Secret Santa! 🎅 €20 each, bring it on the 24th 🎁"
R1="Got it! ✅<br>Wed 1 Dec · 18:00 · 5 people<br>Each gets a request to Accept"
X(t0=c,kind="chat",gift=1,cap=0,leak=1,clock="19:30",day="TONIGHT",ang=[-16,10,-4,5],scroll=860,
  head=dict(k="CAN IT REMIND THEM ALL?",h="Yes. Up to 10.",s="Memopai, a reminder friend in WhatsApp",at=.1),
  msgs=[HI,dict(me=1,text=M1,at=.4,tm="19:31"),dict(me=0,text=R1,at=2.3,tm="19:31")])
d=T('s2')-.25
X(t0=d,kind="thread",cap=0,dk=1,atm="hearth",group=dict(name="Memopai",sub="reminder friend",av="🔔"),
  k="GRAN’S PHONE",time="She taps <em>Accept.</em> Once.",ang=[7,6,-2,2],roll=[1.5,0],
  msgs=[dict(date="Today",at=-1),dict(acc=dict(title="Memopai",sub="Reminder request",text="Hi Gran 👋 Your grandchild asked me to remind you:",rem="🎁 Secret Santa · 1 Dec · 18:00",tapAt=1.05),at=.15,tm="19:32",typ=0)])
e=T('s2')+1.75
X(t0=e,kind="lock",cap=0,date="Wednesday, 1 December",time="18:00",gap=.3,
  items=[["🎅","#25d366","Memopai → Gran","Secret Santa! €20, bring it on the 24th","now"],["🎅","#25d366","Memopai → Grandad","Secret Santa! €20, bring it on the 24th","now"],
         ["🎅","#25d366","Memopai → Sam","Secret Santa! €20, bring it on the 24th","now"],["🎅","#25d366","Memopai → Mia","Secret Santa! €20, bring it on the 24th","now"],["🎅","#25d366","Memopai → Leo","Secret Santa! €20, bring it on the 24th","now"]])
f=T('s3')-.35;da=round(T('s3')+2.75-f,2)
X(t0=f,kind="secretsanta",mode="ok",capY=1462,cy=985,k="NEXT CHRISTMAS EVE",time="18:00",stampOut=da-.5,dogAt=da,
  say=[dict(t="Best Secret Santa ever! 🎁",at=.5,out=da-.4,x=300,y=430,tail="r",fs=52)],
  focus=[[0,560,900,1.3],[1.4,560,960,.97],[da-.3,520,1040,1.0],[da+.5,330,1250,1.5],[T('cta')-.4-f,325,1260,1.6]])
X(t0=T('cta')-.4,kind="end",leak=1,ps="P.S. The dog says thanks. 🎀",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'] if i+1<len(sc) else TL['total'],3)
X(t0=2000,t1=2010,kind="secretsanta",mode="you",cy=985,mood=dict(y=[[0,'nerv']],g=[[0,'wow']],d=[[0,'sideR']],p=[[0,'dead']],k=[[0,'wow']]),ang=[0,0,0,0],focus=[[0,548,1000,1.12]])
json.dump(dict(theme="felt",cover=dict(k="CHRISTMAS EVE",h="No Secret Santa?<br><em>You’re the present.</em>",size=100,y=262,t=2000.9),
 caps=dict(h1="You forgot Secret Santa.\n*So you’re the present.*",s3="Real presents this year.\n*The dog kept your bow.*",cta="One message.\n*The whole family.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
