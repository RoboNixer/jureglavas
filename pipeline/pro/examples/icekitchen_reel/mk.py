import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','m1','m2','r1','cta']}
sc=[];X=lambda **k:sc.append(k)
LEFT=dict(nophone=1,items=[],art="PPKITCH(u,{ok:0})",anim="PPANIM",artF=[560,1080],artS=.72,artPush=.08,af='brightness(.86) saturate(.7)',tint='rgba(70,120,200,.32)',vig=.3,labY=300,lab='WITHOUT 😩',labFs=34)
RIGHT=dict(nophone=1,items=[],art="PPKITCH(u,{ok:1})",anim="PPANIM",artF=[540,1080],artS=.68,artPush=.08,af='brightness(1.04) saturate(1.1)',vig=.25,labY=300,lab='WITH Memopai 😌',labFs=34,labX=235)
X(t0=0,kind="split",lr=1,capY=1440,cut=0,div0=1080,div1=540,divAt=3.2,divDur=.8,top=dict(LEFT,artF=[600,1080],artS=.9),bot=dict(RIGHT,labAt=3.6))
X(t0=st['h2'],kind="split",lr=1,capY=1440,div0=540,div1=780,divAt=.1,top=dict(LEFT,artF=[640,1080],artS=1.0,artPush=.12),bot=dict(RIGHT,labAt=99))
MS=[dict(me=1,vn=1,text="We leave Wednesday at 8, remind me an hour before: heating on low 🔥",at=1.3,tm="21:10"),dict(me=0,text="Got it! ✅<br>🔥 Wed 30 Dec · 07:00",at=3.4,tm="21:10")]
X(t0=st['m1'],kind="chat",cap=0,leak=1,peas=1,clock="21:10",ang=[16,10,6,6],head=dict(k="⏪ THIS TIME · SUN 27 DEC",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),msgs=MS)
X(t0=st['m2'],kind="chat",cap=0,cut=0,peas=1,clock="07:00",ang=[10,8,5,5],roll=[4,2],zoom=[1.18,1.26],dx=40,dy=120,z=0,head=dict(k="WEDNESDAY 30 DEC · 07:00",h="07:00. Ping.",s="heating on low, then you leave",at=.05),notifAt=.5,notifY=545,notif=["07:00","🔥 Heating on low"],
  msgs=[dict(x,at=-1) for x in MS],tag="HEATING: LOW ✓",tagAt=2.0,tagCol="#12894a",tagY=1520,tagX=330)
X(t0=st['r1'],kind="split",lr=1,capY=1440,greyAt=.1,div0=540,div1=0,divAt=.5,divDur=.9,top=dict(LEFT),bot=dict(RIGHT,artF=[520,1080],artS=.86,labX=540))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. The cat won't get off the radiator. 🐱",psAt=1.8)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="droplet",cover=dict(k="HOME FROM THE NEW YEAR TRIP",h="You left the heating off.<br><em>Now it's an ice rink.</em>",size=74,y=780,t=0.3),
 caps=dict(h1="Home from New Year...\nand it's an *ice rink.* 🧊",h2="“I'll set it to low\n*before we go.*”",r1="Same kitchen.\n*The cat's on the radiator.*",cta=""),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
