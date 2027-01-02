const{chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:720,height:1540}});const L=fs.readFileSync('keys.py','utf8').match(/'(\w+)'/g).map(q=>q.slice(1,-1));
for(const s of L){await p.goto('file://'+process.cwd()+'/ui.html?s='+s);await p.waitForTimeout(150);await p.screenshot({path:s+'_.png'})}
await p.setViewportSize({width:1600,height:300});const B={b1:[1,'SAM! DINNER!'],b2:[0,'in a minute'],b3:[1,"IT'S GOING COLD!"],b4:[0,'i like it cold'],b5:[0,'saved you a seat'],b6:[1,'THE DRUMMER IS<br>MY SON!!!'],b7:[0,'mum. stop.'],b8:[0,'thanks for coming'],b9:[0,'gig on friday. coming?']};
for(const k in B){await p.goto('file://'+process.cwd()+'/bub.html?m='+B[k][0]+'&t='+encodeURIComponent(B[k][1]));await p.waitForTimeout(150);await (await p.$('#b')).screenshot({path:k+'.png',omitBackground:true})}
await b.close()})()
