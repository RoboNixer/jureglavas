import json,copy
TL=json.load(open('timeline.json'))
def T(t): return [l for l in TL['lines'] if l['tag']==t][0]
D={'h1':.2,'h2':.25,'h3':.25,'s1':.3,'s2':.3,'s3':.25,'cta':.3}
st={k:round(T(k)['t0']-v,3) for k,v in D.items()}; st['h1']=0
L=lambda k:T(k)['t1']-st[k]
sc=[]
sc.append({"t0":0,"kind":"reception","cut":0,"rob":1,"capY":1458,"k":"IF YOU FORGET","time":"27 Dec","cy":985,"ang":[-5,2,4,0],"slip":2.0,
 "mood":{"c":[[0,"susp"]],"y":[[0,"nerv"]]},
 "focus":[[0,530,900,1.1],[1.5,540,960,.99],[3.0,470,900,1.06],[4.4,450,890,1.1]],
 "say":[{"t":"Nice… moustache.","at":3.05,"x":150,"y":508,"tail":"l","fs":56}]})
a=st['h2'];dk=round(L('h2')-1.05,2)
sc.append({"t0":a,"kind":"buffet","capY":1458,"k":"MON 28 DEC","time":"Breakfast","cy":985,"ang":[5,2,-4,0],"dkAt":dk,"upAt":round(dk+.85,2),
 "mood":{"k":[[0,"calm"],[dk+.15,"shock"]],"g":[[0,"calm"],[dk+.15,"shock"],[dk+1.3,"susp"]]},
 "focus":[[0,540,930,1.0],[dk-.2,540,930,1.12],[dk+.2,540,960,1.2],[dk+.8,540,930,1.04],[4.5,510,920,1.08]],
 "say":[{"t":"Mum… that’s a dog.","at":round(dk+.95,2),"x":150,"y":560,"tail":"l","fs":56}]})
b=st['h3'];l3=L('h3')
sc.append({"t0":b,"kind":"dogsofa","capY":1458,"k":" ","time":" ","cy":985,"ang":[-4,1,5,0],
 "days":[[0,"YOU, ON","Wed 16 Dec"],[1.0,"YOU, ON","Sat 19 Dec"],[1.75,"YOU, ON","Mon 21 Dec"],[2.45,"YOU, ON","Tue 22 Dec"]],
 "dogs":[[-1,"pug",222],[.3,"dal",368],[1.05,"pood",514],[1.8,"grey",660],[2.5,"dach",806]],
 "mood":{"m":[[0,"calm"],[2.65,"nerv"]],"y":[[0,"calm"],[2.75,"shock"]]},
 "say":[{"t":"tomorrow 👍","at":.3,"out":.9,"x":470,"y":452,"tail":"r","fs":54},{"t":"tomorrow 👍","at":1.05,"out":1.65,"x":470,"y":452,"tail":"r","fs":54},{"t":"tomorrow 👍","at":1.8,"out":2.35,"x":470,"y":452,"tail":"r","fs":54}],
 "tag":"<span style='font-size:76px'>FULL</span>","tagAt":2.9,"tagY":1262,"tagX":420,
 "focus":[[0,600,880,1.06],[1.1,540,960,.98],[2.5,540,980,1.0],[3.0,550,960,1.05]]})
c=st['s1']
M="Tomorrow at 6 pm, remind me: book the dog sitter 🐶";Rp="Got it! ✅<br>Tomorrow · 18:00<br>Book the dog sitter 🐶"
sc.append({"t0":c,"kind":"chat","lobby":1,"cap":0,"leak":1,"clock":"20:04","day":"TODAY","ang":[18,10,6,6],"head":{"k":"TONIGHT, WED 16 DEC","h":"Text Memopai.","s":"your reminder friend in WhatsApp","at":.2},
 "msgs":[{"me":1,"text":M,"at":.4,"tm":"20:04"},{"me":0,"text":Rp,"at":99,"tm":"20:04"}]})
d=copy.deepcopy(sc[-1]);d.pop('leak');d.update({"t0":round(c+2.45,3),"cut":0,"ang":[9,7,-5,4],"roll":[3,-1],"zoom":[1.16,1.26],"dx":-20,"dy":150,"z":0,"head":{"k":"ONE TEXT","h":"Got it! ✅","s":"and it means it","at":.1}})
d['msgs'][0]['at']=-1;d['msgs'][1]['at']=.2;sc.append(d)
p=st['s2'];l5=L('s2')
sc.append({"t0":p,"kind":"dogsofa","capY":1458,"k":"THU 17 DEC","time":"18:00","cy":985,"ang":[5,2,-4,0],"robAt":round(l5-.7,2),"robX":655,"mx":470,
 "dogs":[[-1,"pug",222],[-1,"dal",368]],"mood":{"m":[[0,"calm"]],"y":[[0,"nerv"],[.5,"calm"]]},
 "pings":[{"time":"18:00","t":"🐶 Book the dog sitter","at":.35,"out":1.5,"y":520}],
 "say":[{"t":"Booked! ✅","at":1.75,"x":170,"y":470,"tail":"r","fs":60}],
 "focus":[[0,580,880,1.05],[1.4,560,920,1.0],[2.0,545,960,.98],[3.4,570,980,1.06]]})
q=st['s3'];ls=L('s3')
sc.append({"t0":q,"kind":"reception","rob":0,"leak":1,"capY":1458,"k":"SAME HOTEL","time":"27 Dec","cy":985,"ang":[4,1,-4,0],"phAt":round(ls-.55,2),"lean":round(ls-.1,2),
 "mood":{"c":[[0,"calm"],[ls+.15,"fond"]],"y":[[0,"calm"]]},
 "focus":[[0,540,950,1.0],[ls-.5,520,950,1.03],[ls+.4,505,960,1.1],[ls+2.2,500,960,1.16]],
 "say":[{"t":"Nice moustache!","at":round(ls+.35,2),"x":150,"y":492,"tail":"l","fs":56}]})
sc.append({"t0":st['cta'],"kind":"end","leak":1,"ps":"P.S. It’s a stick-on. 🥸","psAt":round(T('cta')['t1']-st['cta']-.5,2)})
for i in range(len(sc)-1): sc[i]['t1']=sc[i+1]['t0']
sc[-1]['t1']=TL['total']+1
sc.append({"t0":2000,"t1":2010,"kind":"reception","rob":1,"k":"","time":"","cy":1010,"ang":[0,0,0,0],"sx":3000,"mood":{"c":[[0,"susp"]],"y":[[0,"nerv"]]},"focus":[[0,530,900,1.06]]})
J={"theme":"hotel","cover":{"k":"HOTEL RULE: NO DOGS","h":"He’s not a dog.<br><em>He’s my uncle.</em>","size":92,"y":290,"t":2000.9},
"caps":{"h1":"Your hotel doesn’t take dogs.\n*So… meet Uncle Rob.*","h2":"He was doing so well.\n*Then he met the sausages.*","h3":"You said “tomorrow.”\n*Until she was full.*","s2":"Tomorrow at six, it pings.\n*And you book her.*","s3":"Same hotel.\n*No uncle.*"},"scenes":sc}
json.dump(J,open('scenes.json','w'),ensure_ascii=False,indent=1);print(st,dk,l3,ls,l5,TL['total'])
