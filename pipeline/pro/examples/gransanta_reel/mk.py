import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={'h2':L['h2']['t0']-.25,'h3':L['h3']['t0']-.3,'s1':L['s1']['t0']-.25,'s2':L['s2']['t0']-.3,'s3':L['s3']['t0']-.3,'cta':L['cta']['t0']-.3}
sc=[];X=lambda **k:sc.append(k)
HF=dict(pk=.65,cy=1000,ang=[-4,1,4,0])
X(t0=0,kind="grosplit",cut=0,capY=1462,div0=545,labAt=-1,
 left=dict(HF,focus=[[0,545,955,.72],[1.6,545,955,.74],[3.7,545,965,.76]],feetAt=1.0,mood=dict(s=[[0,'sideR'],[1.6,'cheese']],k=[[0,'sideL']]),say=[dict(t="Why have you<br>got Gran’s feet?",at=.9,x=128,y=392,tail="r",fs=44)]),
 right=dict(HF,focus=[[0,524,955,.72],[3.7,524,955,.75]],mood=dict(s=[[0,'cheese']])))
d=st['h3']-st['h2']
X(t0=st['h2'],kind="grotto",capY=1462,k="IF YOU FORGET",time="Sun 20 Dec",cy=985,ang=[-6,2,5,0],liftAt=.45,snapAt=1.35,feetAt=1.7,mood=dict(s=[[0,'sideR'],[.6,'nerv'],[1.75,'cheese']],k=[[0,'sideL'],[1.35,'wow'],[1.8,'sideL']]),
 focus=[[0,540,900,1.1],[.5,555,800,1.28],[1.35,560,800,1.32],[1.8,500,1245,1.4],[3.2,500,1250,1.48]])
h3=L['h3'];ld=round(h3['t1']-.75-st['h3'],2);na=round(ld-1.35,2)
X(t0=st['h3'],kind="santabook",capY=1462,k="“TOMORROW 👍”",time="27 NOV",cy=960,ang=[-6,3,6,0],leaves=[[0,"27 NOV"],[.75,"5 DEC"],[1.4,"12 DEC"],[2.0,"18 DEC",'TOO LATE']],fulls=[.75,.82,1.4,1.46,2.0,2.06,2.12,2.18,2.24],
 nextAt=na,landAt=ld,focus=[[0,540,940,1.0],[na,540,940,1.03],[ld,540,960,1.0],[ld+1,540,980,1.06]])
MS=dict(me=1,text="Tonight at 8, remind me: book Santa 🎅",at=.35,tm="14:00")
hd=dict(k="TODAY · 17 DECEMBER",h="Text Memopai.",s="It’s just a WhatsApp chat. No new app.",at=.15)
X(t0=st['s1'],kind="chat",grot=1,cap=0,leak=1,clock="14:00",day="TODAY",ang=[-18,10,-6,6],head=hd,msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="14:00")])
c2=round(st['s1']+2.5,3)
X(t0=c2,kind="chat",grot=1,cap=0,clock="14:00",day="TODAY",ang=[-6,6,4,2],cut=0,roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="ONE TEXT",h="Got it! ✅",s="it will ping you at 8 tonight",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Today · 20:00<br>🎅 Book Santa",at=.2,tm="14:00")])
ta=round(L['s2']['t1']-.75-st['s2'],2)
X(t0=st['s2'],kind="santabook",capY=1462,k="TONIGHT",time="20:00",cy=1005,ang=[5,2,-5,0],fulls=[-1]*7+[99,-1],tap=7,tapAt=ta,tick=["SUN 20 DEC","BOOKED"],pings=[dict(time="20:00",t="🎅 Book Santa",at=.2,out=1.25,y=520)],
 focus=[[0,540,940,1.0],[1.2,540,1000,1.06],[ta,540,1010,1.12],[ta+.6,540,940,1.02]])
D=L['s3']['t1']-L['s3']['t0'];ga=round(.3+D*.62,2)
X(t0=st['s3'],kind="grosplit",capY=1462,leak=1,div0=545,div1=-40,divAt=.75,divDur=.7,
 left=dict(HF,focus=[[0,545,955,.74],[2,545,955,.74]],mood=dict(s=[[0,'wow']],k=[[0,'sideR']])),
 right=dict(HF,cy=945,focus=[[0,524,920,.74],[.75,524,920,.74],[1.45,520,950,.94],[ga-.1,520,950,.95],[ga+.45,446,945,.92],[ga+3,436,945,.96]],granAt=ga,calAt=round(ga+1.75,2),blushAt=ga+.9,mood=dict(s=[[0,'cheese'],[ga+.3,'sideL'],[ga+.95,'nerv']],k=[[0,'cheese'],[ga+.95,'sideL']],g=[[0,'cheese']]),
  say=[dict(t="So… are you single?",at=round(ga+.65,2),x=150,y=330,tail="l",fs=56)]))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. He’s married. 💍",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="grosplit",labAt=99,div0=545,left=dict(HF,cy=1180,focus=[[0,545,955,.72]],mood=dict(s=[[0,'sideR']],k=[[0,'sideL']])),right=dict(HF,cy=1180,focus=[[0,524,955,.72]]))
json.dump(dict(theme="grotto",cover=dict(k="YOU FORGOT TO BOOK",h="This year,<br><em>Santa is Gran.</em>",size=104,y=290,t=2000.9),caps=dict(h1="You forgot to book Santa.\n*So… Santa is Gran.*",h2="Nice beard, Santa.\n*Nice slippers.*",h3="You said “tomorrow”.\n*Next free Santa? July.*",s2="Tonight at eight, it pings.\n*You grab the last slot.*",s3="Same kid. *Real Santa.*\nNow Gran has a question."),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],na,ld,ta,ga)
