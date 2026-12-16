// Memopai PRO reel renderer. usage:
//   node render_reel.js <projdir> preview 0.5 2 4 ...   -> <projdir>/prev_<t>.jpg + sheet.jpg
//   node render_reel.js <projdir> render                -> <projdir>/final.mp4 (cover frame + frames + mix.wav)
// <projdir> holds timeline.json (vo_core.py), scenes.json ({scenes:[...], cover:{k,h,size}, caps:{tag:'text with *highlight*'}}) and mix.wav.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),{spawn,execSync}=require('child_process');
const P=path.resolve(process.argv[2]),mode=process.argv[3];const TL=JSON.parse(fs.readFileSync(P+'/timeline.json'));const SC=JSON.parse(fs.readFileSync(P+'/scenes.json'));
SC.scenes.forEach(s=>{if(s.src&&s.kind=='film')s.src='file://'+path.resolve(P,s.src);if(s.frames)s.frames.dir='file://'+path.resolve(P,s.frames.dir)});
const lines=TL.lines.map(l=>Object.assign({},l,{cap:(SC.caps||{})[l.tag]}));const REEL={dur:SC.dur||TL.total,lines,scenes:SC.scenes,cover:SC.cover,theme:SC.theme};
(async()=>{const b=await chromium.launch({args:['--run-all-compositor-stages-before-draw','--disable-checker-imaging','--disable-partial-raster','--disable-new-content-rendering-timeout','--disable-threaded-animation','--disable-threaded-scrolling']});const pg=await b.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.error('PAGEERR',e.message,(e.stack||'').slice(0,300)));
 await pg.addInitScript('window.REEL='+JSON.stringify(REEL));await pg.goto('file://'+path.join(__dirname,'reel.html'));await pg.waitForFunction('window.READY===1');await pg.waitForTimeout(300);
 if(mode=='preview'){const ts=process.argv.slice(4).map(Number);for(const t of ts){if(t<0){await pg.evaluate(async()=>{await render(REEL.cover&&REEL.cover.t||0.7);showCover(1)})}else await pg.evaluate(async t=>{showCover(0);await render(t)},t);await pg.screenshot({path:`${P}/prev_${t}.jpg`,type:'jpeg',quality:+process.env.Q||85})}
  await b.close();const list=ts.map(t=>`${P}/prev_${t}.jpg`).join(' ');execSync(`python3 -c "
import sys;from PIL import Image,ImageDraw
fs=sys.argv[1:];ims=[Image.open(f).resize((270,480)) for f in fs];c=min(8,len(ims));r=(len(ims)+c-1)//c;S=Image.new('RGB',(c*270,r*480))
for i,im in enumerate(ims):
  d=ImageDraw.Draw(im,'RGBA')
  for bx in [(0,0,270,67),(0,410,270,480),(0,67,25,410),(245,67,270,410),(225,237,245,410)]:d.rectangle(bx,fill=(255,40,40,70))
  S.paste(im,((i%c)*270,(i//c)*480))
S.save('${P}/sheet.jpg')" ${list}`);return}
 if(mode=='seq'){const a=+process.argv[4],z=+process.argv[5];fs.mkdirSync(P+'/seq',{recursive:true});await pg.evaluate(()=>showCover(0));let n=0;for(let t=a;t<z;t+=1/30){await pg.evaluate(t=>render(t),t);await pg.screenshot({path:`${P}/seq/${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:80})}await b.close();return}
 const fps=30,N=Math.ceil(REEL.dur*fps);const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-i',P+'/mix.wav','-filter_complex','[1:a]adelay=100|100[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',P+'/final.mp4']);
 const put=buf=>new Promise(r=>ff.stdin.write(buf)?r():ff.stdin.once('drain',r));
 await pg.evaluate(async()=>{await render(REEL.cover&&REEL.cover.t||0.7);showCover(1)});const cv=await pg.screenshot({type:'jpeg',quality:92});fs.writeFileSync(P+'/cover.jpg',cv);for(let k=0;k<3;k++)await put(cv);
 await pg.evaluate(()=>showCover(0));
 for(let i=0;i<N;i++){await pg.evaluate(t=>render(t),i/fps);await put(await pg.screenshot({type:'jpeg',quality:92}));if(i%150==0)console.log('frame',i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',P+'/final.mp4')})();
