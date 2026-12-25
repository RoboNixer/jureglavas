import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','m1','m2','r1','cta']}
sc=[];X=lambda **k:sc.append(k)
LEFT=dict(nophone=1,items=[],art="VRROOM(u,{ok:0,say:'Should we... come back? 🙂',clock:'16:00'})",anim="VRANIM",artF=[540,1000],artS=.72,artPush=.08,af='brightness(.8) saturate(.5)',tint='rgba(60,85,170,.42)',vig=.3,labY=300,lab='WITHOUT 😩',labFs=34)
RIGHT=dict(nophone=1,items=[],art="VRROOM(u,{ok:1,clock:'16:00'})",anim="VRANIM",artF=[545,1060],artS=.66,artPush=.08,af='brightness(1.04) saturate(1.1)',vig=.25,labY=300,lab='WITH Memopai 😌',labFs=34,labX=235)
X(t0=0,kind="split",lr=1,capY=1440,cut=0,div0=1080,div1=540,divAt=3.0,divDur=.8,left_=1,top=dict(LEFT,artF=[540,980],artS=.82),bot=dict(RIGHT,labAt=3.4))
X(t0=st['h2'],kind="split",lr=1,capY=1440,div0=540,div1=760,divAt=.1,top=dict(LEFT,artF=[540,900],artS=.95,artPush=.12,tag="DOORBELL: ×4 🔔",tagAt=1.2,tagY=1180,tagX=170),bot=dict(RIGHT,labAt=99))
MS=[dict(me=1,text="Christmas Day at 3, remind me: neighbours at 4 🍷",at=1.3,tm="18:12"),dict(me=0,text="Got it! ✅<br>🍷 Fri 25 Dec · 15:00",at=3.0,tm="18:12")]
X(t0=st['m1'],kind="chat",cap=0,leak=1,knit=1,clock="18:12",ang=[16,10,6,6],head=dict(k="⏪ THIS TIME · MON 21 DEC",h="Just text it.",s="Memopai = a reminder friend in WhatsApp",at=.1),msgs=MS)
X(t0=st['m2'],kind="chat",cap=0,cut=0,knit=1,clock="15:00",ang=[10,8,5,5],roll=[4,2],zoom=[1.18,1.26],dx=40,dy=120,z=0,head=dict(k="CHRISTMAS DAY · 15:00",h="Ping. VR off.",s="kettle on",at=.05),notifAt=.5,notifY=545,notif=["15:00","🍷 Neighbours at 4"],
  msgs=[dict(x,at=-1) for x in MS],tag="HEADSET: OFF ✓",tagAt=2.0,tagCol="#12894a",tagY=1520,tagX=330)
X(t0=st['r1'],kind="split",lr=1,capY=1440,greyAt=.1,div0=540,div1=0,divAt=.5,divDur=.9,top=dict(LEFT),bot=dict(RIGHT,artF=[545,1040],artS=.78,tag="GUESTS: INSIDE ✓",tagCol="#16a34a",tagAt=1.9,tagY=420,tagX=200,labX=540))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. Gran's in the headset now. 🥽",psAt=1.8)
for s in sc: s['t0']=round(max(0,s['t0']),3); s.pop('left_',None)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="neon",cover=dict(k="CHRISTMAS DAY · 16:00",h="The neighbours are here.<br><em>You're still in VR.</em>",size=74,y=780,t=0.3),
 caps=dict(h1="It's four... and you're\nstill in the *VR headset.*",h2="“Come round\nat *four!*”",r1="Same room.\n*They’re inside.* 🍷",cta=""),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
