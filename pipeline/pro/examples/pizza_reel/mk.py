import json
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
TL=json.load(open('timeline.json'))
sc=[]
D={'h1':.2,'h2':.25,'h3':.25,'s1':.3,'s2':.3,'s3':.35,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}
st['h1']=0
hi=T('h3')['t1']-.62-st['h3']
sc.append({"t0":0,"kind":"wedsplit","cut":0,"capY":1458,"div0":930,"labAt":-1,
 "top":{"focus":[[0,560,840,.97],[1.6,540,850,.92],[2.3,540,850,.92],[3.7,570,850,.96]],"cy":590,"ang":[-5,1,4,0],"rdAt":2.2,"say":[{"t":"Dear Tom and…<br>Margherita?","at":.12,"x":520,"y":278,"tail":"l","fs":46}]},
 "bot":{"focus":[[0,540,880,.74],[3.8,560,880,.8]],"cy":1225,"ang":[5,1,-4,0]}})
sc.append({"t0":st['h2'],"kind":"wedding","capY":1458,"cy":900,"ang":[-6,1,6,0],"rdAt":.1,"glAt":1.9,
 "focus":[[0,330,800,1.2],[1.7,350,820,1.28],[2.3,760,860,1.3],[4.2,790,870,1.42]],
 "say":[{"t":"“Garlic bread.<br>2 for 1. Tuesdays.”","at":.5,"out":1.75,"x":470,"y":300,"tail":"l","fs":50},{"t":"Is that… <br>a menu?","at":2.35,"x":150,"y":330,"tail":"r","fs":58}]})
sc.append({"t0":st['h3'],"kind":"speechdesk","capY":1458,"hand":0,"cy":900,"ang":[-4,10,4,4],"k":"“TOMORROW 👍”","time":"3 OCT","mx":900,"my":1330,
 "leaves":[[0,"3 OCT"],[.5,"31 OCT"],[1.0,"21 NOV"],[1.5,"12 DEC"]],"boxes":[.12,.55,1.05,1.5],"slideAt":round(hi-.18,3),
 "lines":[["Hi.",-2,-1,90,260]],"focus":[[0,520,930,.98],[1.7,520,930,1.06],[hi,520,930,1.06],[hi+.5,480,900,1.2]]})
sc.append({"t0":st['s1'],"kind":"chat","wed":1,"cap":0,"leak":1,"clock":"13:00","day":"TODAY","ang":[-18,10,-6,6],
 "head":{"k":"TODAY · 16 DECEMBER","h":"Text Memopai.","s":"your reminder friend in WhatsApp","at":.15},
 "msgs":[{"me":1,"text":"Thursday at 7 pm, remind me: write Tom’s speech 🎤","at":.6,"tm":"13:00"},{"me":0,"text":"Got it! ✅<br>Thu 17 Dec · 19:00<br>🎤 Write Tom’s speech","at":2.7,"tm":"13:00"}]})
import copy
c=sc[-1]; c['msgs'][1]['at']=99
d=copy.deepcopy(c); d.pop('leak'); d.update({"t0":round(st['s1']+2.45,3),"cut":0,"ang":[-9,7,5,4],"roll":[-3,1],"zoom":[1.16,1.26],"dx":-20,"dy":150,"z":0,"head":{"k":"ONE TEXT","h":"Got it! ✅","s":"it will ping you on Thursday at 7 pm","at":.1}})
d['msgs'][0]['at']=-1; d['msgs'][1]['at']=.25; sc.append(d)
a=st['s2']
sc.append({"t0":a,"kind":"speechdesk","mode":"write","capY":1458,"cy":900,"ang":[5,8,-4,3],"k":"THURSDAY 17 DEC","time":"19:00","leaves":[[0,"19:00"],[2.2,"19:20"],[3.0,"19:40"]],"mx":840,"my":1180,"flickAt":1.15,
 "pings":[{"time":"19:00","t":"🎤 Write Tom’s speech","at":.25,"out":1.45,"y":560}],
 "lines":[["Hi. I’m Tom’s oldest friend.",1.45,1.95],["He once drove three hours",1.98,2.4],["to bring me soup.",2.43,2.75],["Ella, you got a good one. ♥",2.8,3.3]],
 "focus":[[0,520,900,.98],[1.4,520,900,1.0],[3.4,500,930,1.16]]})
b=st['s3']
sc.append({"t0":b,"kind":"wedsplit","capY":1458,"leak":1,"div0":930,"div1":0,"divAt":.3,"divDur":.75,
 "top":{"focus":[[0,540,850,.92],[1,540,850,.92]],"cy":590,"cy1":200,"ang":[3,0,0,0]},
 "bot":{"focus":[[0,540,880,.8],[1.05,540,900,1.0],[1.9,540,900,1.0],[2.9,740,900,1.2],[4.4,770,900,1.26]],"cy":1225,"cy1":930,"ang":[5,1,-5,0],"conf":.5,
  "say":[{"t":"That was beautiful 😭","at":1.35,"out":2.75,"x":330,"y":286,"tail":"r","fs":54},{"t":"…is there garlic bread?","at":2.95,"x":220,"y":286,"tail":"r","fs":58}]}})
sc.append({"t0":st['cta'],"kind":"end","leak":1,"ps":"Garlic bread not included. 🥖","psAt":round(T('cta')['t1']-1.75-st['cta'],2)})
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
sc.append({"t0":2000,"t1":2010,"kind":"wedding","rdAt":.2,"cy":1080,"ang":[0,0,0,0],"focus":[[0,540,900,1.0]]})
J={"theme":"menu","cover":{"k":"THE BEST MAN’S SPEECH","h":"You forgot it.<br><em>So… pizza menu.</em>","size":96,"y":275,"t":2000.8},
"caps":{"h1":"Your best friend’s wedding.\n*Your speech: pizza menu.*","h2":"“Marriage is like garlic bread.\n*Two for one on Tuesdays.”*","h3":"You had eleven weeks.\n*You wrote… “Hi.”*","s2":"Thursday, 7 pm. Ping.\n*You write the speech.*","s3":"Everybody’s crying.\n*The good kind.*"},"scenes":sc}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1)
print(st,hi)
