import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.3,'h3':.3,'s1':.3,'s2':.3,'s3':.3,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
CB=[["Thu","cabbage"],["Fri","cabbage"],["Sat","cabbage"],["Sun","we don't",1],["Mon","cabbage"],["Tue","cabbage"],["Wed","cabbage!",0,"#b8e052"]]
sc=[]
sc.append({"t0":0,"kind":"dinner","cut":0,"capY":1458,"k":"WED 16 DEC","time":"Night 7","cy":985,"by":592,"ang":[-5,2,4,0],"board":CB,
 "dishes":[[0,"dessert"]],"mood":{"d":[[0,"proud"]],"f":[[0,"horror"],[2.6,"sick"]],"m":[[0,"horror"]]},
 "focus":[[0,500,1000,1.18],[1.5,528,950,.98],[3.4,560,960,1.04]],
 "say":[{"t":"I can’t.","at":2.75,"x":470,"y":708,"tail":"r","fs":58}]})
a=st['h2'];le=L('h2');cr=round(le-.95,2)
sc.append({"t0":a,"kind":"vegpick","mode":"miss","capY":1458,"k":" ","time":" ","cy":965,"ang":[5,3,-4,1],"flipAt":round(cr-1.1,2),
 "days":[[0,"WED 9 DEC","23:58"],[round(cr-1.9,2),"WED 9 DEC","23:59"],[round(cr-1.2,2),"THU 10 DEC","00:00"]],"focus":[[0,540,900,1.1],[1.2,540,940,1.0],[cr,540,960,1.05]]})
sc.append({"t0":round(a+cr,3),"kind":"crate","capY":1458,"k":"THU 10 DEC","time":"08:00","cy":930,"ang":[-4,1,4,0],"dropAt":.0,"focus":[[0,540,930,1.0],[1.4,540,1010,1.08]]})
b=st['h3'];lh=L('h3')
import re
sc.append({"t0":b,"kind":"dinner","capY":1458,"k":"FRIDAY","time":"Sushi","cy":985,"ang":[4,1,-4,0],"board":[],"bx":3000,
 "dishes":[[0,"sushi","FRIDAY","Sushi"],[1.95,"pancake","SATURDAY","Pancakes"],[3.45,"dome","SUNDAY","???"]],"domeAt":4.15,
 "mood":{"d":[[0,"proud"],[4.25,"scream"]],"f":[[0,"sick"],[1.95,"horror"],[4.2,"scream"]],"m":[[0,"glad"],[.9,"horror"],[1.95,"sick"],[3.45,"horror"],[4.2,"scream"]]},
 "focus":[[0,500,1000,1.16],[1.8,520,960,1.04],[2.0,480,1010,1.2],[3.4,500,980,1.1],[4.1,430,1080,1.26],[4.45,530,930,1.02],[lh+.3,530,930,1.05]]})
c=st['s1']
M="Every Wednesday at 8 pm, remind me: pick the veg box 🥕";Rp="Got it! ✅<br>Every Wednesday · 20:00<br>First one: tonight 🥕"
sc.append({"t0":c,"kind":"chat","vegb":1,"cap":0,"leak":1,"clock":"18:52","day":"TODAY","ang":[18,10,6,6],"head":{"k":"TONIGHT, AFTER DINNER","h":"Text Memopai.","s":"your reminder friend in WhatsApp","at":.35},
 "msgs":[{"me":1,"text":M,"at":.6,"tm":"18:52"},{"me":0,"text":Rp,"at":99,"tm":"18:52"}]})
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update({"t0":round(c+2.3,3),"cut":0,"ang":[9,7,-5,4],"roll":[3,-1],"zoom":[1.16,1.26],"dx":-20,"dy":150,"z":0,"head":{"k":"ONE TEXT","h":"Got it! ✅","s":"it pings you every Wednesday","at":.1}})
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
p=st['s2']
sc.append({"t0":p,"kind":"vegpick","mode":"pick","capY":1458,"k":"WED 16 DEC","time":"20:00","cy":965,"ang":[-5,2,4,0],"tapAt":1.55,"gap":.2,"focus":[[0,540,900,1.02],[1.3,540,950,1.04],[3.0,560,1000,1.1]],
 "pings":[{"time":"20:00","t":"🥕 Pick the veg box","at":.3,"out":1.25,"y":560}]})
q=st['s3'];ls=T('s4')['t1']-q;hg=round(T('s3')['t1']-q-.1,2)
sc.append({"t0":q,"kind":"dinner","leak":1,"capY":1458,"k":"THU 17 DEC","time":"Tacos!","cy":985,"by":592,"stampOff":round(hg-.1,2),"ang":[4,1,-3,0],"board":[["Thu","TACOS!",0,"#ffd43b"],["Fri","pasta"],["Sat","pizza"],["Sun","soup"]],"confAt":.45,"hugAt":hg,
 "dishes":[[0,"tacos"]],"mood":{"d":[[0,"glad"]],"f":[[0,"glad"],[round(hg-.5,2),"sly"],[hg+.95,"love"]],"m":[[0,"glad"]]},
 "focus":[[0,500,950,1.0],[1.6,520,950,1.04],[round(hg-.5,2),560,960,1.08],[hg+.35,640,1010,1.42],[ls+.6,640,1010,1.48]],
 "say":[{"t":"Don’t tell them.","at":round(hg+.75,2),"x":215,"y":462,"tail":"r","fs":58}]})
sc.append({"t0":st['cta'],"kind":"end","leak":1,"ps":"P.S. Sunday never happened. 🥬","psAt":round(T('cta')['t1']-st['cta']-.5,2)})
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
sc.append({"t0":2000,"t1":2010,"kind":"dinner","k":"","time":"","cy":930,"ang":[0,0,0,0],"board":[],"bx":3000,"dishes":[[0,"dessert"]],"mood":{"f":[[0,"horror"]],"m":[[0,"horror"]]},"focus":[[0,520,900,1.0]]})
J={"theme":"slate","cover":{"k":"Menu, night 7","h":"It’s cabbage.<br><em>Again.</em>","size":104,"y":300,"t":2000.9},
"caps":{"h1":"Night 7 of cabbage.\n*Dessert? Also cabbage.*","h2":"You forgot to pick.\n*So they picked for you.*","h3":"Sushi. Pancakes.\n*We don’t talk about Sunday.*","s2":"Every Wednesday, it pings.\n*And you pick.*","s3":"Thursday… tacos!\n*Nobody misses cabbage.*","s4":"*Nobody.*"},"scenes":sc}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,le,lh,ls,hg,TL['total'])
