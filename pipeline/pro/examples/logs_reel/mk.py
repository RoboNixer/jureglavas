import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','m1','m2','r1','cta']}
sc=[];X=lambda **k:sc.append(k)
TOP=dict(nophone=1,items=[],art="LOGROOM(u,{fire:0})",anim="LOGANIM",fire=0,artF=[540,880],artS=.9,artPush=.1,af='brightness(.82) saturate(.75)',tint='rgba(60,95,170,.38)',vig=.35,labY=285)
BOT=dict(nophone=1,items=[],art="LOGROOM(u,{fire:1})",anim="LOGANIM",fire=1,artF=[540,1045],artS=.8,artPush=.1,af='brightness(1.02) saturate(1.1)',vig=.3,labY=390)
X(t0=0,kind="split",capY=905,cut=0,top=dict(TOP),bot=dict(BOT))
X(t0=st['h2'],kind="split",capY=1150,div0=960,div1=1260,divAt=.1,top=dict(TOP,artF=[560,1000],artS=1.1,artPush=.14,tag="SHOPS: SHUT 🔒",tagAt=1.4,tagY=700,tagX=380),bot=dict(BOT,labAt=99))
MS=[dict(me=1,text="Remind Sam today at 1: grab logs on the way home 🪵",at=1.3,tm="10:02"),dict(me=0,text="Got it! ✅ Sam accepted<br>🪵 Sam · Today 13:00",at=3.0,tm="10:02")]
X(t0=st['m1'],kind="chat",cap=0,leak=1,knit=1,clock="10:02",ang=[-18,10,-6,6],head=dict(k="⏪ THIS TIME · THU 24 DEC, 10:00",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),msgs=MS)
X(t0=st['m2'],kind="chat",cap=0,cut=0,knit=1,clock="13:00",ang=[-10,8,-5,5],roll=[-4,-2],zoom=[1.18,1.26],dx=-40,dy=120,z=0,head=dict(k="SAM'S PHONE · 13:00",h="Ping. Sam grabs them.",s="on the way home",at=.05),notifAt=.5,notifY=545,notif=["13:00","🪵 Grab logs on the way home"],
  msgs=[dict(x,at=-1) for x in MS],tag="LOGS: GOT ✓",tagAt=2.3,tagCol="#12894a",tagY=1520,tagX=360)
X(t0=st['r1'],kind="split",capY=1370,greyAt=.1,div0=960,div1=0,divAt=.6,divDur=.9,top=dict(TOP),bot=dict(BOT,artF=[560,1030],artS=1.08,tag="FIRE: REAL ✓",tagCol="#16a34a",tagAt=2.0,tagY=330,tagX=200))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. The dog stopped watching the telly. 🐶",psAt=1.8)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="cardboard",cover=dict(k="CHRISTMAS EVE · 21:30",h="You forgot the logs.<br><em>The fire is buffering.</em>",size=74,y=780,t=0.3),
 caps=dict(h1="You forgot the logs.\nThe fire is *buffering.*",h2="“We’ll grab some\n*tomorrow.*”",r1="Same sofa. Same dog.\n*The fire’s real.* 🔥",cta=""),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
