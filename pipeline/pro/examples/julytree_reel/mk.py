import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
X(t0=0,kind="yeartree",cut=0,capY=1462,cy=985,k="IF YOU FORGET THE TREE",time="JULY 2027",ang=[-4,1,4,0],months=[[0,'jul']],who='dad',you='sofa',yp='lolly',sweat=1,cat=1,mood=dict(y=[[0,'dead'],[1.6,'sideR'],[2.6,'dead']],d=[[0,'cheese']]),
 say=[dict(t="Factor 50!",at=1.0,x=640,y=430,tail="r",fs=56)],focus=[[0,560,985,1.14],[1.5,540,985,1.0],[2.6,540,985,1.0],[4.2,520,930,1.08]])
a=D('h2',.3);c=D('s1',.25);n=round(c-a,2)
B0=2.15;G=.5;m=[round(B0+G*i,2) for i in range(3)];z=round(B0+G*3,2)
X(t0=a,kind="yeartree",cut=0,capY=1462,cy=985,k="WHY?",time="6 JANUARY",ang=[4,1,-4,0],months=[[0,'jan'],[m[0],'feb'],[m[1],'mar'],[m[2],'oct'],[z,'dec']],leaves=[[0,'6 JANUARY','WHY?'],[m[0],'14 FEBRUARY','STILL UP'],[m[1],'28 MARCH','STILL UP'],[m[2],'31 OCTOBER','STILL UP'],[z,'DECEMBER','STILL. UP.']],who='nb',nbAt=z-.1,you='sofa',yp='thumb',cat=1,
 mood=dict(y=[[0,'cheese'],[m[0],'sideR'],[m[1],'nerv'],[m[2],'dead'],[z,'sideR'],[z+1.5,'nerv']],n=[[0,'cheese'],[z+.4,'wow'],[z+1.1,'cheese']]),say=[dict(t="This weekend 👍",at=.5,out=2.05,x=150,y=730,tail="l",fs=52),dict(t="Your tree’s up early!",at=z+.75,x=372,y=520,tail="r",fs=56)],focus=[[0,500,985,1.06],[2.0,540,985,1.0],[z,540,950,1.03],[z+.7,540,985,1.0],[n,600,950,1.1]])
T1="On 6 January at 6 pm, remind me: take the tree down 🎄"
MS=dict(me=1,text=T1,at=.35,tm="19:00")
X(t0=c,kind="chat",towel=1,cap=0,leak=1,clock="19:00",day="TODAY · 17 DECEMBER",ang=[18,10,6,6],head=dict(k="TEXT MEMOPAI",h="Say it now.",s="it’s a WhatsApp chat that reminds you",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="19:00")])
c2=round(c+2.5,3);X(t0=c2,kind="chat",towel=1,cap=0,clock="19:00",day="TODAY · 17 DECEMBER",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="THREE WEEKS AHEAD",h="Got it! ✅",s="you’ll forget. Memopai won’t.",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Wed 6 Jan · 18:00<br>🎄 Take the tree down",at=.2,tm="19:00")])
d=D('s2',.3);f=D('s3',.35);w=round(L['s2']['t0']-d+1.75,2)
X(t0=d,kind="yeartree",capY=1462,cy=985,k="6 JANUARY",time="18:00",ang=[-4,1,4,0],months=[[0,'night']],winN=1,you='stand',yp="phone",cat=1,cx=318,foldAt=w-.25,mood=dict(y=[[0,'sideL'],[.45,'wow'],[1.1,'cheese'],[w+1.0,'wow'],[w+1.9,'cheese']]),
 pings=[dict(time="18:00",t="🎄 Take the tree down",at=.3,out=1.55,y=480)],say=[dict(t="We have a window?!",at=w+1.25,x=430,y=500,tail="r",fs=54)],focus=[[0,600,985,1.06],[1.2,560,985,1.0],[w+.9,540,985,1.0],[w+2.0,560,900,1.12]])
e=D('cta',.4)
X(t0=f,kind="yeartree",leak=1,capY=1462,cy=985,k="NO TREE",time="JULY 2027",ang=[4,1,-4,0],months=[[0,'jul']],notree=1,beam=1,who='dad',you='sofa',yp='lolly',cat='pouf',mood=dict(y=[[0,'cheese'],[2.0,'sideR']],d=[[0,'cheese']]),
 say=[dict(t="Factor 50!",at=.5,out=2.45,x=640,y=430,tail="r",fs=56),dict(t="Help.",at=2.75,x=330,y=560,tail="r",fs=64)],focus=[[0,540,820,1.14],[1.2,540,985,1.0],[2.4,540,985,1.0],[3.6,545,965,1.09]])
X(t0=e,kind="end",leak=1,ps="P.S. He’s ginger. He needs it. 🧴",psAt=1.9)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="yeartree",cy=1040,ang=[0,0,0,0],months=[[0,'jul']],who='dad',you='sofa',yp='lolly',sweat=1,cat=1,mood=dict(y=[[0,'dead']],d=[[0,'cheese']]),focus=[[0,540,960,.97]])
X(t0=3000,t1=3010,kind="yeartree",cy=960,ang=[0,0,0,0],months=[[0,'jul']],notree=1,beam=1,who='dad',you='sofa',yp='lolly',cat='pouf',mood=dict(y=[[0,'sideR']],d=[[0,'cheese']]),focus=[[0,540,960,1]])
json.dump(dict(theme="lotion",cover=dict(k="IT’S JULY",h="Dad’s sun-creaming<br><em>the Christmas tree.</em>",size=84,y=276,t=2000.9),caps=dict(h1="It’s July. Dad’s putting\n*sun cream on the tree.*",h2="“I’ll do it this weekend.”\n*By December: “Up early!”*",s2="Three weeks later, ping.\n*Look: you’ve got a window!*",s3="July again. No tree.\n*So it’s the cat’s turn.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc],'w',w)
