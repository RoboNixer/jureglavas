import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','s1','s2','s3','cta']}
sc=[];X=lambda **k:sc.append(k)
# illustrated places behind the two phones (kit SVG, world 1080x1920); u = unique id
TOPART="`<defs>${CKPAT(u+'kq','#e8590c','#fff')}</defs>`+CKROOM(u,{night:0,board:'Happy holidays, 2B! 🎄',plate:'Mrs Novak',chairsUp:1})+`<g transform='translate(830 1010) scale(.6)'>${PJPER('kid',u+'kq')}</g>`"
BOTART="`<defs>${PJPAT(u+'kq','#2f5fd0','#fff')}${PJPAT(u+'gq','#b79ae8','#fff')}${PJPAT(u+'yq','#d8233a','#fff')}</defs>`+XCROOM(u,{ok:1})+`<g transform='translate(190 930) scale(.5)'>${PJBODY(u+'gq',{sk:'#f4c9ac',nk:'#e0a585'})}<g transform='translate(0 -118)'>${GRANH(false)}</g></g><g transform='translate(330 960) scale(.46)'>${PJPER('kid',u+'kq')}</g><g transform='translate(470 930) scale(.5)'>${PJPER('you',u+'yq')}</g>`+XCTABLE(u)"
TOPI=[["💬","#22c55e","Mrs Novak · Class 2B","She's the last one here 🙂","now",2.3],["📞","#e11d48","School office","3 missed calls","13:31",1.3],["📧","#2563eb","Class 2B · Mon","Tue: early finish, 13:00 🎄","Mon",.5]]
BOTI=[["💬","#22c55e","Gran ❤️","Soup's on the table 🍲","13:05",1.6],["⏰","#16a34a","Memopai","🎄 Pick up Mia · 13:00","12:30",.9]]
TOP=dict(time="13:40",date="Tuesday 22 December",art=TOPART,artF=[640,900],artS=1.0,af='blur(1.5px) brightness(.62) saturate(.55)',tint='rgba(70,100,170,.55)',labY=272,dx=-120,sc=.74)
BOT=dict(time="13:40",date="Tuesday 22 December",art=BOTART,artF=[420,880],artS=1.0,blur=1.5,dim=.8,labY=360,py=140,dx=120,sc=.74)
fix=lambda it:[[*x[:5],-1] for x in it]
X(t0=0,kind="split",capY=900,cut=0,top=dict(TOP,items=TOPI),bot=dict(BOT,items=BOTI))
X(t0=st['h2'],kind="split",capY=1150,div0=960,div1=1260,divAt=.1,top=dict(TOP,ang=[-8,6,4,2],push=200,py=330,dx=-60,tag="40 MIN LATE",tagAt=1.6,tagY=985,tagX=330,items=fix(TOPI)),bot=dict(BOT,items=fix(BOTI),labAt=99))
X(t0=st['s1'],kind="chat",school=1,cap=0,leak=1,clock="20:14",day="SUN",ang=[-18,10,-6,6],head=dict(k="THIS TIME · SUN 20 DEC",h="Tell Memopai.",s="type it like you'd text a friend",at=.1),
  msgs=[dict(me=1,text="Tuesday at 12:30, remind me: early finish, pick up Mia at 1 🎄",at=1.4,tm="20:14"),dict(me=0,text="Got it! ✅ Tue 22 Dec · 12:30 🎄",at=3.2,tm="20:14")])
X(t0=st['s2'],kind="chat",school=1,cap=0,cut=0,clock="12:30",ang=[-10,8,-5,5],roll=[-4,-2],zoom=[1.22,1.3],dx=-40,dy=150,z=0,head=dict(k="TUESDAY 22 DEC",h="12:30. Ping.",s="you leave in time",at=.05),notifAt=.7,notifY=545,notif=["12:30","🎄 Early finish! Pick up Mia at 13:00"],
  msgs=[dict(me=1,text="Tuesday at 12:30, remind me: early finish, pick up Mia at 1 🎄",at=-1,tm="20:14"),dict(me=0,text="Got it! ✅ Tue 22 Dec · 12:30 🎄",at=-1,tm="20:14")])
X(t0=st['s3'],kind="split",capY=1370,greyAt=.1,div0=960,div1=0,divAt=.9,divDur=.9,top=dict(TOP,items=fix(TOPI)),
  bot=dict(BOT,py=140,tag="AT THE GATE 13:00 ✓",tagCol="#16a34a",tagAt=2.0,tagY=420,tagX=150,items=[["💬","#22c55e","Gran ❤️","You're both here! 🥰","now",.5]]+fix(BOTI)))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. Mrs Novak says Merry Christmas. 🎄",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
json.dump(dict(theme="inbox",cover=dict(k="LAST DAY OF TERM · 13:40",h="School finished at one.<br><em>She's the last one there.</em>",size=84,y=560,t=4.0),
 caps=dict(h1="School finished at 13:00. It's 13:40.\n*Mia's the last one there.*",h2="The email said early finish.\nYou thought: *I'll remember.*",s3="Same Tuesday. 13:40.\n*Soup at Gran's.* 🍲"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
