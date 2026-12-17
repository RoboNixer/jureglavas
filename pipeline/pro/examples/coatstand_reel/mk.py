import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);R2=lambda v:round(v,2)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.15)
X(t0=0,kind="hughall",gl=0,cut=0,capY=1462,cy=985,k="SATURDAY, 7 PM",time="MEET THE MUM",ang=[-4,1,4,0],sq=[.35,1.5,2.9,4.1],dropAt=3.9,mood=dict(y=[[0,'cheese']],m=[[0,'cheese'],[1.5,'wow'],[3.6,'dead']],p=[[0,'dead']]),stampOut=2.55,
 say=[dict(t="I love your coat!",w='y',d=1.0,at=2.75,out=4.05,x=160,y=420,tail="l",fs=56),dict(t="Over here, dear.",w='m',d=.9,at=4.1,x=440,y=420,tail="r",fs=56)],
 focus=[[0,490,940,1.12],[1.3,540,985,1.0],[2.6,540,985,1.0],[3.9,500,960,1.05],[b,580,950,1.08]])
c=D('s1',.3);n=c-b;w2=R2(L['h2']['t1']-1.25-b);bk=R2(w2+.95)
X(t0=b,kind="optic",capY=1462,cy=985,k="GLASSES READY SINCE",time="MON 14 DEC",ang=[4,1,-4,0],leaves=[[0,'MON 14 DEC','READY SINCE'],[w2-.1,'THU 17 DEC','TODAY']],walks=[[.25,2.9,130,1080],[w2,w2+.95,150,706]],bonkAt=bk,sadAt=1.9,hop=1,
 say=[dict(t="Tomorrow 👍",at=1.0,out=2.5,x=300,y=560,tail="r",fs=54)],focus=[[0,536,1040,1.14],[1.0,540,985,1.0],[w2,540,985,1.0],[bk+.05,600,930,1.09],[n,600,930,1.11]])
f=D('s2',.35)
MS=dict(me=1,vn=1,text="“Tomorrow at 12, remind me: pick up my new glasses!”",at=1.0,tm="22:00")
d2=R2(L['s1']['t0']+2.35)
X(t0=c,kind="chat",lens=1,cap=0,leak=1,clock="22:00",day="TODAY · 17 DECEMBER",clearAt=1.35,ang=[-18,10,-6,6],head=dict(k="CAN’T SEE YOUR PHONE?",h="Just say it.",s="a voice note to Memopai, in WhatsApp",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="22:00")])
X(t0=d2,kind="chat",lens=1,cap=0,clock="22:00",day="TODAY · 17 DECEMBER",ang=[-6,6,4,2],cut=0,roll=[-3,1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="IN YOUR WHATSAPP",h="Got it! ✅",s="no app to download",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Tomorrow · 12:00<br>👓 Pick up my new glasses",at=.2,tm="22:00")])
g=D('s3',.35);on=R2(L['s2']['t0']+1.75-f)
X(t0=f,kind="eyechart",capY=1462,cy=985,k="TOMORROW, FRI 18 DEC",time="12:00",ang=[-4,1,4,0],onAt=on,pings=[dict(time="12:00",t="👓 Pick up my new glasses",at=.3,out=on-.55,y=620)],focus=[[0,540,985,1.02],[on,540,985,1.0],[g-f,540,940,1.07]])
e=D('cta',.35);q=L['s3']['t0']-g;sa=R2(L['s3']['t1']-2.35-g);pk=R2(L['s3']['t1']+.05-g);hg=R2(pk+.75)
X(t0=g,kind="hughall",gl=1,capY=1462,cy=985,k="WITH Memopai",time="MEET THE MUM",ang=[4,1,-4,0],sq=[.5,1.4,hg+.1],sadAt=sa,pokeAt=pk,hugAt=hg,mood=dict(y=[[0,'cheese'],[pk+.15,'sideR'],[hg,'cheese']],m=[[0,'cheese'],[sa+.4,'sideL'],[hg,'cheese']],p=[[0,'cheese']]),stampOut=R2(sa-.1),
 say=[dict(t="Lovely to meet you!",w='y',d=.9,at=.45,out=R2(sa-.1),x=400,y=512,tail="r",fs=46) if 0 else dict(t="Hello, dear!",w='m',d=.8,at=.5,out=R2(sa-.1),x=560,y=476,tail="r",fs=50),dict(t="…no hug?",at=R2(sa+.65),out=R2(hg+.1),x=150,y=404,tail="l",fs=58)],
 focus=[[0,690,900,1.3],[1.1,600,960,1.06],[sa-.1,540,985,1.0],[sa+.5,400,940,1.14],[pk,430,950,1.12],[e-g,540,980,1.0]])
X(t0=e,kind="end",leak=1,ps="P.S. It’s invited for Christmas. 🧥",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="hughall",gl=0,cy=1240,ang=[0,0,0,0],mood=dict(y=[[0,'cheese']],m=[[0,'dead']],p=[[0,'dead']]),focus=[[0,540,985,1]])
json.dump(dict(theme="optic",cover=dict(k="MEETING THE MUM",h="You hugged<br><em>the coat stand.</em>",size=106,y=250,t=2000.9),caps=dict(h1="Meet your partner’s mum.\n*You hug the coat stand.*",h2="New glasses? Ready.\n*You said: tomorrow.*",s2="It pings at twelve.\n*You pick them up.*",s3="Same door. Right mum.\n*But the coat stand…*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'bk',bk,'on',on,'sa',sa,'pk',pk,'hg',hg)
