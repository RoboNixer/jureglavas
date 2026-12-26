import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','s1','s2','s3','cta']}
sc=[];X=lambda **k:sc.append(k)
TOPART="SCSTREET(u,{})+SCCAR(u,{dead:1})+`<g transform='translate(905 1420) scale(.9)'>${SCKID({crossed:1})}</g><g transform='translate(690 1284) scale(.8)'><g data-an='drift,6,.7,0'>${SCRIDER({})}</g></g>`+SCBUB(545,1000,420,\"Dad… that's MY scooter. 😐\",28)"
BOTART="SCSTREET(u,{ok:1})+SCCAR(u,{ok:1,driver:1})+`<g transform='translate(1165 1420) scale(.9)'><g data-an='bob,6,1.2,0'>${SCKID({})}</g></g>`"
TOPI=[["😂","#22c55e","Dave next door","Need a jump start? 😂","now",2.4],["💼","#2563eb","Boss","Meeting at 8:30 sharp 🙂","07:41",1.1]]
BOTI=[["💼","#2563eb","Boss","See you at 8:30 👍","07:41",1.4],["⏰","#16a34a","Memopai","🚗 Sun: drive the car 20 min","Sun",-1]]
TOP=dict(time="07:50",date="Monday 4 January",art=TOPART,artF=[640,1090],artS=1.0,af='blur(.6px) brightness(.78) saturate(.6)',tint='rgba(80,105,160,.35)',vig=.3,labY=262,dx=-330,sc=.56,py=360)
BOT=dict(time="07:50",date="Monday 4 January",art=BOTART,artF=[791,1150],artS=.82,blur=.4,dim=.95,vig=.25,labY=360,py=160,dx=40,sc=.5)
fix=lambda it:[[*x[:5],-1] for x in it]
X(t0=0,kind="split",capY=900,cut=0,top=dict(TOP,items=TOPI,tag="FLAT BATTERY",tagAt=1.7,tagY=610,tagX=560),bot=dict(BOT,items=BOTI))
X(t0=st['h2'],kind="split",capY=1150,div0=960,div1=1260,divAt=.1,top=dict(TOP,ang=[-8,6,4,2],push=200,artS=1.12,artF=[600,1120],items=[["📝","#f59e0b","Notes · 27 Dec","drive the car over the hols!!","",1.4]]+fix(TOPI),tag="14 DAYS PARKED",tagAt=2.4,tagY=700,tagX=560),bot=dict(BOT,items=fix(BOTI),labAt=99))
X(t0=st['s1'],kind="chat",snowbat=1,cap=0,leak=1,clock="18:20",day="SUN",ang=[-18,10,-6,6],head=dict(k="THIS TIME · SUN 27 DEC",h="Tell Memopai.",s="type it like you'd text a mate",at=.1),
  msgs=[dict(me=1,text="Every Sunday at 11, remind me: drive the car 20 min 🚗",at=1.6,tm="18:20"),dict(me=0,text="Got it! ✅ Every Sunday · 11:00 🔁",at=3.6,tm="18:20")])
X(t0=st['s2'],kind="chat",snowbat=1,cap=0,cut=0,clock="11:00",ang=[-10,8,-5,5],roll=[-4,-2],zoom=[1.22,1.3],dx=-40,dy=150,z=0,head=dict(k="SUNDAY 3 JAN",h="11:00. Ping.",s="you go for a drive",at=.05),notifAt=.7,notifY=545,notif=["11:00","🚗 Drive the car 20 min"],
  msgs=[dict(me=1,text="Every Sunday at 11, remind me: drive the car 20 min 🚗",at=-1,tm="18:20"),dict(me=0,text="Got it! ✅ Every Sunday · 11:00 🔁",at=-1,tm="18:20")])
X(t0=st['s3'],kind="split",capY=1450,greyAt=.1,div0=960,div1=0,divAt=.9,divDur=.9,top=dict(TOP,items=fix(TOPI)),
  bot=dict(BOT,py=160,artS=.95,artF=[560,1180],dx=215,sc=.46,labAt=99,tag="STARTS ✓",tagCol="#16a34a",tagAt=2.0,tagY=470,tagX=540,items=[["💬","#22c55e","Mia","Bye Dad! 🛴","now",.6]]+fix(BOTI)))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. Mia's helmet is back on Mia. 🦄",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="led",cover=dict(k="MONDAY 4 JAN · 07:50",h="The car won't start.<br><em>So you're on her scooter.</em>",size=84,y=560,t=1.2,shade=1),
 caps=dict(h1="Car won't start.\nSo... *her scooter.* 🛴",h2="Two weeks in the cold.\nYou said: *I'll drive it tomorrow.*",s3="Same Monday. 07:50.\n*It starts.* 🚗"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
