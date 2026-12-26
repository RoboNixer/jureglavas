import json
TL=json.load(open('timeline.json'));L={l['tag']:l for l in TL['lines']}
sc=[];X=lambda **k:sc.append(k);D=lambda t,d:round(L[t]['t0']-d,3)
b=D('h2',.3)
X(t0=0,cut=0,kind="hottub",mode="ice",capY=1462,cy=960,cd=dict(**{'from':7},at=0,y=330),fwAt=99,
 say=[dict(t="Is it meant to<br>crunch? 🙂",at=1.6,out=b-.05,x=170,y=560,tail="l",fs=48)],
 mood=dict(p=[[0,'dead']],m=[[0,'nerv']],j=[[0,'nerv']]),
 ang=[-4,3,3,0],focus=[[0,330,900,1.6],[1.4,360,920,1.45],[b,540,1000,1.02]])
c=D('h3',.3)
X(t0=b,kind="hottub",mode="ice",capY=1462,cy=960,cd=dict(**{'from':7-b},at=0,y=330),fwAt=round(7-b,2),
 say=[dict(t="Happy New Year... 🥶",at=round(7-b+.05,2),out=c-b-.05,x=420,y=560,tail="r",fs=46)],
 mood=dict(p=[[0,'nerv']],m=[[0,'nerv'],[1.9,'dead']],j=[[0,'wow']]),
 ang=[5,-2,-3,1],focus=[[0,640,1080,1.6],[1.2,520,1120,1.6],[c-b,540,1000,1.05]])
d=D('m1',.3)
X(t0=c,kind="lock",capY=1462,date="Wednesday, 30 December",time="22:10",gap=.6,
 items=[["🩳","#2f7ae0","Marco","Bringing my swim shorts 🎉","22:10"],["📝","#f2a81d","Notes","switch hot tub on!! (needs ~24h)","Mon"]],
 tag="A NOTE DOESN'T PING",tagAt=round(L['h3']['t1']-c-1.6,2),tagCol="#e8243c",tagY=380,tagX=220)
e=D('m2',.3)
MSG="Wednesday at 10, remind me: switch the hot tub on ♨️";REP="Got it! ✅ Wed 30 Dec · 10:00"
X(t0=d,kind="chat",cap=0,nye=1,clock="11:58",day="TODAY · SAT 26 DEC",ang=[-18,10,-6,6],head=dict(k="⏪ BACK TO TODAY · SAT 26 DEC",h="Say it once.",s="Memopai = your reminder in WhatsApp",at=.1),
 msgs=[dict(me=1,vn=1,text=MSG,at=.4,tm="11:58"),dict(me=0,text=REP,at=2.4,tm="11:58")])
f=D('r1',.3)
X(t0=e,kind="hottub",mode="cold",day=1,capY=1462,cy=960,k="WEDNESDAY",time="10:00",stampOut=1.7,
 pings=[dict(time="10:00",t="Switch the hot tub on ♨️",at=.2,y=430,out=1.6)],pressAt=1.6,heat=[2,38,2.0,f-e-2.2],tc=dict(at=1.9,y=440),
 tag="10:01 · HEATING ✓",tagAt=2.3,tagCol="#12894a",tagY=640,tagX=290,
 ang=[-4,2,4,0],focus=[[0,640,1200,1.35],[f-e,540,1080,1.05]])
g=D('cta',.3)
X(t0=f,kind="hottub",mode="warm",skates=1,capY=1462,cy=960,cd=dict(**{'from':2},at=0,y=330),fwAt=2,cheersAt=2,
 say=[dict(t="Now THIS is<br>a party! 🎆",at=2.2,out=g-f-.05,x=520,y=560,tail="r",fs=46)],
 mood=dict(p=[[0,'cheese']],m=[[0,'cheese']],j=[[0,'wow'],[2,'cheese']]),
 ang=[4,1,-4,0],focus=[[0,540,1020,1.08],[g-f,540,1060,1.18]])
X(t0=g,kind="end",leak=1,ps="P.S. Marco still brought his ice skates. ⛸️",psAt=1.2)
for s in sc: s['t0']=round(max(0,s['t0']),3)
for i,s in enumerate(sc): s['t1']=sc[i+1]['t0'] if i+1<len(sc) else TL['total']
cv=dict(sc[0]);cv.update(t0=2000,t1=2010,cd=None,say=[],mood=dict(p=[[0,'dead']],m=[[0,'nerv']],j=[[0,'nerv']]),focus=[[0,540,1060,1.0]],ang=[0,0,0,0]);del cv['cd'];X(**cv)
json.dump(dict(theme="led",cover=dict(k="NEW YEAR'S EVE · 23:59",h="You forgot the hot tub. <em>Your friends are sitting on ice.</em>",size=84,y=292,t=2000.9,board=1),
 caps=dict(h1="Your friends are sitting\n*ON your hot tub.*",h2="Champagne: *chipped out.*\nThe duck: *frozen solid.*",h3="It needs *a day* to heat up.\nYou: *'tomorrow.'* All week.",m2="*Ping.* You press\nthe button.",r1="Midnight: *steam.*\nThe duck *floats.*",cta="Party at yours?\n*Text Memopai on WhatsApp.*"),scenes=sc),open('scenes.json','w'),ensure_ascii=False,indent=1)
print([(s['kind'],s['t0'],round(s['t1']-s['t0'],2)) for s in sc])
