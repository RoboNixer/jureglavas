import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.2);c=D('h3',.25);d=D('s1',.3);f=D('s2',.25);g=D('s3',.3);o=D('s4',.45);e=D('cta',.3)
cat=round(L['h2']['t1']-b+.15,2)
X(t0=0,cut=0,kind="cafe",yr=2072,bot=1,capY=1462,cy=960,k="WITHOUT MEMOPAI",time="A Tuesday in 2072",
 say=[dict(t="So... what's new? 🙂",at=.5,x=378,y=478,tail="r",fs=54)],mood=dict(y=[[0,"nerv"]],j=[[0,"cheese"]]),
 ang=[-6,3,5,0],focus=[[0,560,930,1.32],[1.6,540,960,1.12],[b,540,970,1.0]])
X(t0=b,kind="cafe",yr=2072,bot=1,capY=1462,cy=960,mood=dict(y=[[0,"sideL"],[1.5,"sideR"],[cat,"dead"]],j=[[0,"cheese"],[cat+.6,"wow"]]),
 say=[dict(t="I had a cat.",at=cat,x=170,y=440,tail="l",fs=66)],
 ang=[5,1,-4,0],focus=[[0,540,960,1.1],[cat-.1,470,950,1.18],[cat+.05,360,930,1.42],[c-b,350,930,1.48]])
X(t0=c,kind="cafe",who=0,yrs=[2027,2072,.35,2.7],cY=300,capY=1462,cy=960,
 say=[dict(t="Coffee soon? 😍",at=.3,out=1.35,x=170,y=560,tail="l",fs=52),dict(t="YES!! Soon! 💛",at=1.3,out=2.3,x=470,y=680,tail="r",fs=52),dict(t="Soooon 😂",at=2.25,x=200,y=560,tail="l",fs=52)],
 ang=[-7,2,6,0],focus=[[0,540,1080,1.3],[1.6,540,1040,1.12],[d-c,540,1010,1.0]])
X(t0=d,kind="chat",cap=0,marble=1,clock="20:12",day="TODAY",ang=[-15,8,5,4],z=60,
 head=dict(k="⏪ REWIND · TONIGHT",h="Text it <em>once.</em>",s="Memopai: reminders in your WhatsApp",at=.1),
 msgs=[dict(me=1,text="Every 1st of the month at 10, remind me and Jess: pick a coffee day ☕",at=.6,tm="20:12"),dict(me=0,text="Got it! ✅ Every 1st · 10:00<br>I'll ask Jess to accept.",at=2.4,tm="20:12")])
X(t0=f,kind="lock",date="Friday, 1 January",time="10:00",gap=1.35,capY=1462,items=[["☕","#25d366","WhatsApp · Memopai","Pick a coffee day ☕","now"],["💛","#ffb020","Jess","Got it too! Thursday?","now"]],tag="YOU PICK THE DAY ✓",tagAt=2.5,tagCol="#f2492f",tagY=330,tagX=200)
X(t0=g,kind="cafe",photos=1,arms="laugh",joy=1,yrs=[2027,2072,.5,round(o-g-.75,2)],cY=290,capY=1462,cy=960,ang=[6,2,-5,0],focus=[[0,540,980,1.2],[.9,540,950,1.0],[o-g,540,945,.95]])
X(t0=o,kind="cafe",yr=2072,photos=1,bot=1,happy=1,arms="laugh",joy=1,capY=1462,cy=960,k="WITH MEMOPAI",time="Still 2072 ☕",
 say=[dict(t="So THEN the cat... 😂",at=.75,x=380,y=478,tail="r",fs=54)],ang=[-5,2,4,0],focus=[[0,540,960,.96],[1.2,540,950,1.06],[e-o,540,950,1.12]])
X(t0=e,kind="end",leak=1,ps="P.S. The cat was called Kevin. 🐈",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
still=lambda src,t0,**k:X(**dict(sc[src],t0=t0,t1=t0+10,say=[],k=None,time=None,ang=[0,0,0,0],**k))
still(0,2000,focus=[[0,540,800,1.02]])
for t0,src,k in [(3000,0,{}),(4000,6,{})]: still(src,t0,focus=[[0,540,960,1.0]],**k)
json.dump(dict(theme="loyalty",cover=dict(k="COFFEE SOON! · YEAR 45",h="You finally had it.<br><em>At eighty.</em>",size=88,y=290,t=2001.6),
 caps=dict(h1="“Coffee soon!”\nYou had it... *at eighty.*",h2="45 years. *0 coffees.*\nWhere do you start?",h3="You both meant it.\nYou *never picked a day.*",s2="Jess taps *Accept.*\nYou both get the ping.",s3="You pick a day.\nThen *another.*",s4="At eighty?\n*Can't get a word in.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
