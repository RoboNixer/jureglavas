import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
st={k:L[k]['t0']-.3 for k in ['h2','h3','s1','s2','s3','cta']}
sc=[];X=lambda **k:sc.append(k)
TOP=dict(cy=600,ang=[-4,1,4,0],mood=dict(y=[[0,'nerv']],k=[[0,'dead'],[2.2,'sideL']]))
BOT=dict(cy=1215,ang=[4,1,-4,0],hopAt=0,mood=dict(y=[[0,'cheese']],k=[[0,'cheese']]))
X(t0=0,kind="potsplit",cut=0,capY=1458,div0=930,labAt=-1,top=dict(TOP,focus=[[0,520,1000,.8],[4.8,540,1010,.87]]),bot=dict(BOT,focus=[[0,540,1010,.72],[4.8,520,1010,.77]]))
X(t0=st['h2'],kind="potroom",ok=0,capY=1458,k="CHRISTMAS MORNING",time="08:10",cy=1000,ang=[-6,2,5,0],mood=dict(y=[[0,'nerv'],[1.4,'cheese']],k=[[0,'sideL'],[2.3,'dead']]),
 focus=[[0,500,1290,1.9],[1.2,490,1230,1.55],[2.4,560,1060,1.05],[3.9,560,1040,1.1]],say=[dict(t="Does he do<br>tricks? 🥺",at=2.5,x=520,y=520,tail="l",fs=48)])
X(t0=st['h3'],kind="sellout",capY=1458,k="“I’LL ORDER IT ON PAYDAY 👍”",time="28 NOV",cy=960,ang=[-6,3,6,0],leaves=[[0,"28 NOV"],[1.1,"5 DEC"],[1.8,"12 DEC"],[2.5,"18 DEC"]],
 shops=[[.9,'Kiddo Shop'],[1.6,'Toy Box Co'],[2.3,'Jolly Toys'],[2.9,'Wonder Shop']],focus=[[0,540,900,.96],[3.6,540,930,1.05]])
MS=dict(me=1,vn=1,at=1.5,tm="19:42")
X(t0=st['s1'],kind="chat",spud=1,cap=0,leak=1,clock="19:42",day="THU",ang=[-18,10,-6,6],head=dict(k="THE NIGHT SHE ASKS · 12 NOV",h="Just say it.",s="Memopai = a reminder friend in WhatsApp",at=.1),
 msgs=[MS,dict(me=0,text="Got it! ✅<br>Sat 28 Nov · 09:00<br>🐶 Order the robot dog",at=3.0,tm="19:42")])
ta=round(L['s2']['t1']-L['s2']['t0']-.6,2)
X(t0=st['s2'],kind="sellout",buy=1,capY=1458,k="SATURDAY 28 NOV",time="09:00",cy=980,ang=[5,2,-5,0],shops=[[0,'Kiddo Shop']],tapAt=ta,eta="Arrives Thu 3 Dec",
 pings=[dict(time="09:00",t="🐶 Order the robot dog",at=.2,out=1.4,y=330)],focus=[[0,540,920,1.0],[ta,540,980,1.06],[ta+.8,540,960,1.0]])
X(t0=st['s3'],kind="potsplit",capY=1458,leak=1,div0=930,div1=0,divAt=.6,divDur=.7,top=dict(TOP,focus=[[0,540,1010,.87]]),
 bot=dict(BOT,cy1=960,bed=1,bedAt=2.5,sniff=1,mood=dict(y=[[0,'cheese'],[3.2,'sideL']],k=[[0,'cheese']]),focus=[[0,540,1010,.77],[1.3,540,1020,.86],[2.4,430,1100,1.0],[4.5,400,1120,1.08]]))
X(t0=st['cta'],kind="end",leak=1,ps="P.S. He’s still great at stay. 🥔",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="potsplit",labAt=99,div0=930,top=dict(TOP,cy=470,focus=[[0,520,1000,.7]]),bot=dict(BOT,cy=1400,focus=[[0,540,1010,.7]]))
json.dump(dict(theme="spud",cover=dict(k="CHRISTMAS MORNING",h="She asked for a robot dog.<br><em>Santa brought a potato.</em>",size=88,y=740,t=2000.9),
 caps=dict(h1="Your daughter asked for a robot dog.\n*Santa brought… a potato.*",h2="Sit. Stay.\nHe’s *amazing* at stay.",h3="“I’ll order it on payday.”\nThen it *sold out.*",s2="Saturday 9:00, *it pings.*\nYou order it. Done.",s3="Same kid. *Real robot dog.*\nAnd the potato? He stayed."),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
