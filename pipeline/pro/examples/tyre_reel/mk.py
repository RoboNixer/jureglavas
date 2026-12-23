import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','m1','m2','r1','cta']}
sc=[];X=lambda **k:sc.append(k)
TOPART="GRPORCH(u,{x:470,gift:'tyre',full:0,my:'nerv',gm:'wow',km:'dead',car:'r'})"
BOTART="GRPORCH(u,{x:470,gift:'presents',full:1,my:'cheese',gm:'cheese',km:'cheese',car:'r'})"
TOPI=[["🎁","#e11d48","Sis","Presents at 6! Don't be late 🎁","16:08",1.4],["🗺️","#2563eb","Maps","Arrived at Gran's · 3 h 05 min","16:10",.5]]
BOTI=[["🗺️","#2563eb","Maps","Arrived at Gran's · 3 h 05 min","16:10",.8],["⏰","#16a34a","Memopai","🎁 Presents in the boot","07:00",-1]]
TOP=dict(time="16:10",date="Thursday 24 December",art=TOPART,artF=[520,1000],artS=.9,af='brightness(.78) saturate(.6)',tint='rgba(70,100,170,.4)',labY=272,dx=200,sc=.6)
BOT=dict(time="16:10",date="Thursday 24 December",art=BOTART,artF=[520,1000],artS=.9,dim=.9,labY=360,py=140,dx=200,sc=.6)
fix=lambda it:[[*x[:5],-1] for x in it]
X(t0=0,kind="split",capY=900,cut=0,top=dict(TOP,items=TOPI),bot=dict(BOT,items=BOTI))
X(t0=st['h2'],kind="split",capY=1150,div0=960,div1=1260,divAt=.1,top=dict(TOP,ang=[-8,6,4,2],push=200,py=330,dx=200,tag="STILL IN THE HALLWAY 🏠",tagAt=1.6,tagY=760,tagX=210,items=fix(TOPI)),bot=dict(BOT,items=fix(BOTI),labAt=99))
X(t0=st['m1'],kind="chat",cap=0,leak=1,clock="21:40",ang=[-18,10,-6,6],head=dict(k="THIS TIME · WED 23 DEC, 21:40",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
  msgs=[dict(me=1,text="Tomorrow at 7, remind me: presents in the boot 🎁",at=1.2,tm="21:40"),dict(me=0,text="Got it! ✅ Thu 24 Dec · 07:00<br>🎁 Presents in the boot",at=2.9,tm="21:40")])
X(t0=st['m2'],kind="chat",cap=0,cut=0,clock="07:00",ang=[-10,8,-5,5],roll=[-4,-2],zoom=[1.18,1.26],dx=-40,dy=120,z=0,head=dict(k="THU 24 DEC · 07:00",h="Ping. You load it.",s="the boot first, then the kids",at=.05),notifAt=.5,notifY=545,notif=["07:00","🎁 Presents in the boot"],
  msgs=[dict(me=1,text="Tomorrow at 7, remind me: presents in the boot 🎁",at=-1,tm="21:40"),dict(me=0,text="Got it! ✅ Thu 24 Dec · 07:00<br>🎁 Presents in the boot",at=-1,tm="21:40")],
  tag="IN THE BOOT ✓",tagAt=2.4,tagCol="#12894a",tagY=1180,tagX=420)
X(t0=st['r1'],kind="split",capY=1370,greyAt=.1,div0=960,div1=0,divAt=.7,divDur=.9,top=dict(TOP,items=fix(TOPI)),
  bot=dict(BOT,py=140,tag="BOOT: FULL ✓",tagCol="#16a34a",tagAt=2.0,tagY=420,tagX=230,items=[["💬","#22c55e","Gran ❤️","Come in, you're freezing! ☕","now",.6]]+fix(BOTI)))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. The tyre stayed in the car. 🛞",psAt=1.8)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="motorway",cover=dict(k="CHRISTMAS EVE · 16:10",h="The presents are at home.<br><em>Gran gets the spare tyre.</em>",size=72,y=780,t=0.3),
 caps=dict(h1="Presents? Still at home.\n*Gran gets the spare tyre.*",h2="“I’ll put them in the car\n*in the morning.*”",m2="07:00. *Ping.*\nYou load the boot. 🎁",r1="Same door. Same Gran.\n*Boot: full.* 🎁",cta=""),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
