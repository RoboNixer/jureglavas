import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={'h2':L['h2']['t0']-.3,'h3':L['h3']['t0']-.25,'s1':L['s1']['t0']-.25,'s2':L['s2']['t0']-.3,'s3':L['s3']['t0']-.3,'cta':L['cta']['t0']-.3}
sc=[];X=lambda **k:sc.append(k)
BAL=[[150,640,.72],[262,660,.72]]
WA=[["kid",150,892,.86,5],["aunt",718,858,.94,-3],["uncle",914,838,.92,-5],["you",330,806,1.0,3],["mum",540,722,1.14,0]]
X(t0=0,kind="hideout",cut=0,capY=1462,cy=985,ang=[-4,1,4,0],who=WA,bal=BAL,lab=["☝️ Mum",466,1118,2.0],
 mood=dict(mum=[[0,'cheese'],[2.0,'sideR'],[2.75,'sideL'],[3.4,'cheese']],you=[[0,'nerv'],[1.7,'sideR'],[2.4,'wow'],[3.3,'nerv']],kid=[[0,'cheese'],[1.9,'sideR']],aunt=[[0,'sideL'],[2.4,'dead']],uncle=[[0,'wow'],[2.0,'sideL']]),
 say=[dict(t="Who are we waiting for?",at=2.05,x=170,y=330,tail="l",fs=54)],focus=[[0,540,900,1.0],[1.5,540,890,1.04],[2.5,490,850,1.2],[4.6,490,850,1.26]])
G=dict(name="Family ❤️",sub="Mum, Dad, Aunt Jo, Uncle Ed, Lily",av="🏡")
a=st['h2'];ma=round(L['h2']['t0']+1.55-a,2)
X(t0=a,kind="thread",cap=0,atm="prty",group=G,k="THE FAMILY CHAT",time='<span style="font-size:.8em">Spot the <em>mistake.</em></span>',ang=[-8,6,3,2],zoomAt=ma+.35,zoomK=.04,
 msgs=[dict(date="Today",at=-1),dict(me=1,text="Surprise party for Mum! 🤫 Saturday, 7 pm",at=-1,tm="15:58"),dict(who="Aunt Jo",col="#8434bb",text="I’ll do the cake 🎂",at=.35,typ=0,tm="15:59"),dict(who="Mum",col="#d81e68",text="Ooh, whose party? I’m free! 🥳",at=ma,tm="16:00",rx="😂 4",rxAt=ma+.75),dict(who="Mum",col="#d81e68",text="I’ll bring crisps 🥔",at=ma+1.15,typ=0,tm="16:00")])
b=st['h3']
X(t0=b,kind="thread",cap=0,dk=1,atm="prty",group=dict(name="Aunt Jo",sub="online",av="🙄"),k="IF YOU FORGET",time='“Later.” <em>Sure.</em>',ang=[7,6,-2,2],
 msgs=[dict(date="Today",at=-1),dict(text="Make a NEW group! Your mum’s in that one!!",at=-1,tm="16:01"),dict(me=1,text="Later 👍",at=.35,tm="16:01"),dict(date="Friday",at=.95),dict(text="Did you make it??",at=1.15,typ=0,tm="18:20"),dict(me=1,text="Later 👍",at=1.75,tm="18:22")])
MS=dict(me=1,text="Tonight at 8, remind me: new group, no Mum 🤫",at=.35,tm="16:01")
c=st['s1'];X(t0=c,kind="chat",prty=1,cap=0,leak=1,clock="16:01",day="TODAY",ang=[18,10,6,6],head=dict(k="TODAY · 17 DECEMBER",h="Can’t do it now?",s="text Memopai · it’s just a WhatsApp chat",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="16:01")])
c2=round(c+2.6,3)
X(t0=c2,kind="chat",prty=1,cap=0,clock="16:01",day="TODAY",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="ONE TEXT",h="Got it! ✅",s="it will ping you at 8 tonight",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Today · 20:00<br>🤫 New group, no Mum",at=.2,tm="16:01")])
d=st['s2'];D=L['s2']['t1']-d
X(t0=d,kind="newgrp",capY=1462,k="TONIGHT",time="20:00",cy=985,ang=[-6,3,5,0],rows=[["aunt","Aunt Jo"],["kid","Lily"],["uncle","Uncle Ed"],["mum","Mum"],["dad","Dad"]],tick=[1.3,1.6,1.9,99,99],nope=3,nopeAt=round(D-.75,2),typeAt=1.4,name="NOT MUM 🤫",oops=[4,round(D+.12,2),"…Dad? 🤔"],
 pings=[dict(time="20:00",t="🤫 New group, no Mum",at=.2,out=1.2,y=640)],focus=[[0,540,940,.98],[1.2,540,950,1.0],[D-.8,540,960,1.03],[D+.1,540,985,1.04]])
f=st['s3'];la=round(L['s3']['t1']+.55-f,2);da=round(la-.42,2);q=round(L['s3']['t0']+1.35-f,2)
X(t0=f,kind="hideout",capY=1462,k="WITH Memopai",time="SAT 19 DEC",cy=985,ang=[4,1,-4,0],who=[["kid",128,900,.82,5],["uncle",664,930,.76,-5],["aunt",232,836,.84,-3],["you",368,826,.94,3],["dad",520,776,1.06,0]],bal=[[138,640,.6],[232,656,.6]],doorAt=da,liteAt=la,noarm=["uncle"],mx=822,my=650,ms=.98,
 mood=dict(dad=[[0,'sideL'],[q,'sideR'],[q+.7,'sideL'],[q+1.5,'sideR'],[la,'wow'],[la+.8,'cheese']],you=[[0,'cheese'],[q+.4,'sideR'],[q+1.1,'dead'],[la,'cheese']],kid=[[0,'cheese'],[q+.6,'sideR'],[la,'cheese']],aunt=[[0,'cheese'],[q+.6,'sideR'],[la,'cheese']],uncle=[[0,'cheese'],[q+.8,'sideL'],[la,'cheese']],home=[[0,'cheese'],[la+.05,'wow']]),
 say=[dict(t="Who are we waiting for?",at=q,out=round(la-.1,2),x=170,y=330,tail="r",fs=54),dict(t="SURPRISE!!! 🎉",at=la+.05,out=la+1.05,x=170,y=320,tail="l",fs=78),dict(t="MY CRISPS!!! 😱",at=la+1.15,x=330,y=330,tail="r",fs=68)],stampOut=round(q-.15,2),
 focus=[[0,540,900,1.0],[q,540,890,1.04],[q+.9,545,860,1.16],[da-.05,545,860,1.18],[la+.1,540,900,1.0],[la+1,540,900,1.0],[la+1.6,640,860,1.14],[la+3,650,860,1.18]])
X(t0=st['cta'],kind="end",leak=1,ps="P.S. Dad’s still waiting. 🤷",psAt=2.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="hideout",cy=1040,ang=[0,0,0,0],who=WA,bal=BAL,lab=["",-900,0],mood=dict(mum=[[0,'cheese']],you=[[0,'nerv']],kid=[[0,'cheese']],aunt=[[0,'sideL']],uncle=[[0,'wow']]),focus=[[0,540,900,1.04]])
json.dump(dict(theme="party",cover=dict(k="MUM’S SURPRISE PARTY",h="Mum’s hiding<br><em>with you.</em>",size=104,y=290,t=2000.9),caps=dict(h1="It’s Mum’s surprise party.\n*And Mum’s hiding too.*",s2="Tonight at eight, it pings.\n*New group. Without Mum.*",s3="Same sofa. No Mum.\n*But nobody… told Dad.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'D',D,'la',la,'q',q)
