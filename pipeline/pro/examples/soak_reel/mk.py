import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k)
D=lambda t,d:L[t]['t0']-d
b=D('h2',.2)
X(t0=0,kind="soak",mode="pond",cut=0,capY=1462,cy=960,k="IF YOU LEAVE IT · NEW YEAR'S EVE",time="23:50",stampOut=2.8,hop=[2.9],
 say=[dict(t="Happy New Year! 🐸",at=0.05,out=b-.12,x=520,y=760,tail="l",fs=44)],
 ang=[-4,2,3,0],focus=[[0,630,990,1.62],[1.6,560,960,1.32],[3.0,540,950,1.2],[b,540,960,1.22]])
c=D('h3',.25)
X(t0=b,kind="soak",mode="pond",capY=1462,cy=880,hop=[2.2],ang=[4,1,-3,0],
 focus=[[0,520,1010,1.95],[1.6,640,980,1.85],[3.0,330,880,1.6],[c-b,560,960,1.5]])
d=D('s1',.3)
X(t0=c,kind="lock",date="Thursday, 31 December",time="23:51",gap=.5,capY=1462,
 items=[["🦃","#e8a23a","Mum","Can I have my roasting tin back? 🙂","29 Dec"],["📝","#8a8a8a","Notes","wash Mum's tin!!","26 Dec"]],
 tag="A NOTE DOESN'T PING.",tagAt=1.7,tagCol="#e8245e",tagY=330,tagX=200)
e=D('s2',.3)
X(t0=d,kind="chat",cap=0,clock="21:58",day="TONIGHT",ang=[14,8,4,4],
 head=dict(k="⏪ BACK TO TONIGHT · FRI 25 DEC",h="<em>Tomorrow: Sat 26 Dec.</em>",s="Memopai = your reminder chat in WhatsApp",at=.1),
 msgs=[dict(me=1,text="Tomorrow at 10, remind me: scrub Mum's roasting tin 🦃",at=.5,tm="21:58"),dict(me=0,text="Got it! ✅<br>Sat 26 Dec · 10:00 🦃",at=3.4,tm="21:58")])
g=D('s3',.3)
X(t0=e,kind="thread",cap=0,dk=1,atm="dawn",group=dict(name="Memopai",sub="reminder friend",av="🔔"),k="SATURDAY · 10:00",time="Ping. <em>Scrub.</em>",
 ang=[7,6,-2,2],roll=[1.5,0],msgs=[dict(date="Today",at=-1),
  dict(text="🦃 Scrub Mum's roasting tin",at=.2,tm="10:00",typ=0),
  dict(me=1,text="done ✨ shiny",at=1.6,tm="10:12")],
 tag="10:12 · TIN CLEAN ✓",tagAt=2.3,tagCol="#1f8f5b",tagY=1240,tagX=170)
hh=D('cta',.35)
X(t0=g,kind="soak",mode="clean",capY=1462,cy=960,k="SATURDAY · 10:15",time="CLEAN ✓",stampOut=2.4,
 say=[dict(t="Nice view. 🐸",at=2.4,out=hh-g-.1,x=520,y=640,tail="l",fs=44)],
 ang=[5,1,-4,0],focus=[[0,470,820,1.9],[1.8,420,960,1.4],[3.0,540,950,1.2],[hh-g,540,960,1.22]])
X(t0=hh,kind="end",leak=1,ps="P.S. The duck stayed. 🦆",psAt=1.5)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=round(sc[i+1]['t0'],3) if i+1<len(sc) else TL['total']
X(t0=2000,t1=2010,kind="soak",mode="pond",cy=1000,ang=[0,0,0,0],focus=[[0,560,990,1.3]])
json.dump(dict(theme="lilypad",cover=dict(k="LEFT IT TO SOAK? · NYE 23:50",h="Mum's roasting tin.<br><em>Now it's a pond.</em>",size=84,y=330,t=2000.6),
 caps=dict(h1="Leave it to *soak* tonight...\nNew Year's Eve: a *pond.*",h2="Every morning:\n“It's *still soaking.*”",h3="Mum wants it back.\nThe frog *does not.*",s3="Same sink.\n*Shiny tin.*"),scenes=sc),open("scenes.json","w"),indent=1,ensure_ascii=False)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
