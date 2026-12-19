import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.3)
X(t0=0,kind="xcake",mode="saw",cut=0,capY=1462,cy=960,k="CHRISTMAS DAY",time="25 DEC · 14:00",ang=[-4,1,4,0],
 mood=dict(g=[[0,'dead']],y=[[0,'nerv']],k=[[0,'sideL']]),
 focus=[[0,560,920,1.6],[1.2,560,930,1.4],[2.6,540,950,1.0],[b,540,960,.96]])
c=D('s1',.3);n=c-b
SU=[["SUN 25 OCT","FED ✓"],["SUN 8 NOV","LATER"],["SUN 22 NOV","LATER"],["SUN 6 DEC","LATER"],["SUN 13 DEC","LATER"]]
X(t0=b,kind="xcake",mode="tin",capY=1462,cy=960,k="FED ✓",time="SUN 25 OCT",
 leaves=[[i*n/5,q[0],q[1]] for i,q in enumerate(SU)],dry=[[i*n/5,[0,.25,.5,.75,1][i]] for i in range(5)],
 ang=[5,2,-3,0],focus=[[0,560,900,1.25],[n*.5,600,960,1.1],[n,620,1000,1.0]])
d=D('s1',.3)
T1="Tomorrow at 10, remind me: feed Gran’s Christmas cake 🥃"
MS=dict(me=1,text=T1,at=.5,tm="21:58")
X(t0=d,kind="chat",cracker=1,cap=0,leak=1,clock="21:58",day="SAT 19 DEC",ang=[18,10,6,6],head=dict(k="NO ALARM TO SET",h="Tell Memopai.",s="just text it like a friend",at=.1),msgs=[MS,dict(me=0,text="Got it! ✅",at=99,tm="21:58")])
d2=round(d+2.5,3)
X(t0=d2,kind="chat",cracker=1,cap=0,clock="21:58",day="SAT 19 DEC",ang=[6,6,-4,2],cut=0,roll=[3,-1],zoom=[1.1,1.18],dx=-20,dy=60,z=0,head=dict(k="TEXT IT ONCE",h="Got it! ✅",s="a reminder friend in your WhatsApp",at=.1),msgs=[dict(MS,at=-1),dict(me=0,text="Got it! ✅<br>Sun 20 Dec · 10:00<br>🥃 Feed Gran’s cake",at=.2,tm="21:58")])
f=D('s2',.3);g=D('s3',.35);q=g-f
X(t0=f,kind="xcake",mode="tin",dusty=0,dryV=.75,capY=1462,cy=960,k="TOMORROW · SUN 20 DEC",time="10:00",pourAt=1.0,
 pings=[dict(time="10:00",t="🥃 Feed Gran’s cake",at=.2,out=1.6,y=470)],tag="FED ✓",tagAt=q-.8,tagCol="#1f7a4a",tagY=560,
 ang=[-3,1,3,0],focus=[[0,560,980,1.0],[1.4,540,1000,1.2],[q,540,1010,1.25]])
e=D('cta',.4)
X(t0=g,kind="xcake",mode="ok",capY=1462,cy=960,k="CHRISTMAS DAY",time="25 DEC · 14:00",cutAt=.3,stampOut=1.6,
 mood=dict(g=[[0,'cheese']],y=[[0,'cheese']],k=[[0,'wow'],[1.2,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,640,1000,1.5],[1.4,600,980,1.15],[e-g,540,960,.97]])
X(t0=e,kind="end",leak=1,ps="P.S. The saw’s back in the shed. 🪚",psAt=2.0)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="xcake",mode="saw",cy=960,ang=[0,0,0,0],focus=[[0,540,960,.97]])
json.dump(dict(theme="tinlid",cover=dict(k="CHRISTMAS DAY · 25 DEC",h="Gran’s cutting<br>her cake…<br><em>with a saw.</em>",size=96,y=262,t=2000.9),
 caps=dict(h1="Gran’s cutting her cake…\n*with a saw.*",h2="“Feed it every Sunday.”\nYou fed it *once.*",s2="10:00, it pings.\n*Two spoons. Done.*",s3="Christmas Day:\nher knife *glides in.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s.get('mode'),s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
