import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.22,'h3':.25,'s1':.25,'s2':.9,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
sc=[];X=lambda **k:sc.append(k)
J="JANUARY"
X(t0=0,kind="grancal",cut=0,capY=1462,k="IF YOU FORGET",time="25 Dec",cy=985,ang=[-6,2,5,0],pages=[[0,"thumb",J]],mood=dict(g=[[0,"cheese"]],y=[[0,"sideL"],[1.0,"nerv"]]),
 focus=[[0,540,960,1.0],[1.5,540,975,1.0],[2.4,540,1000,1.07],[3.8,540,1010,1.1]])
X(t0=st['h2'],kind="grancal",capY=1462,k="IF YOU FORGET",time="25 Dec",cy=985,ang=[5,1,-5,0],pages=[[0,"thumb",J],[.12,"park","FEBRUARY"],[2.0,"wifi","MARCH"]],mood=dict(g=[[0,"wow"],[1.2,"cheese"]],y=[[0,"nerv"],[2.1,"dead"],[3.2,"nerv"]]),
 focus=[[0,540,1010,1.1],[1.8,540,1010,1.13],[2.1,540,1000,1.06],[4,540,985,1.0]],say=[dict(t="Ooh! Modern art!",at=2.7,x=500,y=372,tail="l",fs=46)])
fa=round(T('h3')['t1']-st['h3']-1.35,2)
X(t0=st['h3'],kind="photopick",capY=1462,k="ORDER BY MIDNIGHT",time="Mon 14 Dec",cy=985,ang=[-5,1,5,0],days=[["Mon 14 Dec",0],["Wed 16 Dec",.95],["Fri 18 Dec",1.8],["00:00",fa]],spin0=1.8,sleepAt=2.15,fillAt=fa,
 lies=[["“tonight 👍”",.35,170,700],["“tonight 👍”",1.15,480,850],["“tonight 👍”",1.95,230,1000]],mood=dict(y=[[0,"sideL"],[1.2,"cheese"],[2.15,"dead"]]),btn=["Pick your photos","Filled it for you! ✨"],
 focus=[[0,540,985,1.0],[1.8,540,1000,1.04],[fa-.1,540,960,1.0],[fa+.7,540,1010,1.06]])
M="Tonight at 8, remind me: pick the photos for Gran’s calendar 📅";Rp="Got it! ✅<br>Today · 20:00<br>📅 Photos for Gran’s calendar"
c=st['s1']
X(t0=c,kind="chat",album=1,cap=0,leak=1,clock="12:00",day="TODAY",ang=[-18,10,-6,6],head=dict(k="TODAY · 17 DECEMBER",h="Text Memopai.",s="your reminder friend in WhatsApp",at=.15),
 msgs=[dict(me=1,text=M,at=.35,tm="12:00"),dict(me=0,text=Rp,at=99,tm="12:00")])
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update(t0=round(c+2.35,3),cut=0,ang=[-9,7,5,4],roll=[-3,1],zoom=[1.12,1.2],dx=-20,dy=60,z=0,head=dict(k="NO APP TO OPEN",h="Got it! ✅",s="plain words, like texting a friend",at=.1))
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
X(t0=st['s2'],kind="photopick",good=1,capY=1462,k="TODAY, 17 DEC",time="20:00",cy=985,ang=[4,1,-4,0],gap=.085,fillAt=1.75,mood=dict(y=[[0,"dead"],[.5,"wow"],[1.6,"sideL"],[2.8,"cheese"]]),btn=["Pick your photos","Ordered! ✓"],
 pings=[dict(time="20:00",t="📅 Photos for Gran’s calendar",at=.4,out=1.65,y=506)],focus=[[0,540,985,1.0],[.8,540,975,1.04],[1.9,540,950,1.0],[3.4,540,930,1.06]])
e3=T('s3')['t1']-st['s3']
X(t0=st['s3'],kind="grancal",leak=1,cry=1,capY=1462,k="CHRISTMAS DAY",time="25 Dec",cy=985,ang=[-4,1,4,0],pages=[[0,"fam",J]],thumbAt=round(e3+.12,2),mood=dict(g=[[0,"cheese"],[e3-1.9,"sideR"]],y=[[0,"cheese"],[e3-1.0,"wow"]]),
 say=[dict(t="Where’s the thumb?",at=round(e3-.9,2),out=round(e3+.2,2),x=490,y=372,tail="l",fs=46)],focus=[[0,540,1010,1.1],[1.6,540,985,1.0],[e3-1.6,540,985,1.02],[e3-.9,520,1000,1.07]])
X(t0=round(T('cta')['t0']-.3,3),kind="end",leak=1,ps="P.S. The thumb’s on her fridge. 💜",psAt=round(T('cta')['t1']-st['cta']-.9,2))
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
X(t0=2000,t1=2010,kind="grancal",k="",time="",cy=1130,ang=[0,0,0,0],pages=[[0,"thumb",J]],mood=dict(g=[[0,"cheese"]],y=[[0,"nerv"]]),focus=[[0,540,985,.97]])
json.dump(dict(theme="album",cover=dict(k="A PHOTO CALENDAR FOR GRAN",h="January:<br><em>your thumb.</em>",size=124,y=296,t=2000.9),
 caps=dict(h1="Gran’s photo calendar.\n*January… is your thumb.*",h2="February: where you parked.\n*March: the wifi password.*",h3="“I’ll pick them tonight.”\n*So it picked them for you.*",s2="8 o’clock. It pings.\n*You pick twelve good ones.*",s3="Gran’s crying. Happy crying.\n*But… where’s the thumb?*"),
 scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(x['kind'],x['t0'],x.get('t1')) for x in sc])
