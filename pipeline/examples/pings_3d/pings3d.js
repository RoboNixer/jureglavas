// ===== 3D kit v13 (2026-12-03 'mystery pings' reel): cast MAYA (mum, dark curls, coral jumper) + chatPanel2 tall WhatsApp panel + mascotPop reveal =====
const MAYA=mkChar({shirt:0xff7a59,pants:0x2c3e50,skin:0x6e4630,shoes:0xf4f4f4});addCurly(MAYA,0x161010);addScarf(MAYA,0xf6d365);
// tall WhatsApp panel (screen space) for 3-5 bubbles: y0..y0+h
function chatPanel2(a,y0=470,h=780){if(a<=0)return;X.setTransform(1,0,0,1,0,0);X.save();X.globalAlpha=a;X.fillStyle='rgba(8,12,30,.5)';X.fillRect(0,0,1080,1920);X.shadowColor='rgba(0,0,0,.4)';X.shadowBlur=30;rr(160,y0,760,h,50,'#ece5dd',0);X.shadowColor='transparent';
 rr(160,y0,760,120,50,'#128c7e',0);X.fillStyle='#128c7e';X.fillRect(160,y0+70,760,50);avatar(240,y0+60,40,4);txt('Memopai',302,y0+46,40,'#ffffff',0,'900 ','left');txt('online',302,y0+88,26,'#d0f0e8',0,'600 ','left');
 rr(420,y0+138,240,44,22,'#d8eef7',0);txt('SUNDAY',540,y0+168,24,'#4a6a7a',0,'800 ');X.restore()}
// big mascot reveal: avatar pops with a radar ring + MEMOPAI word
function mascotPop(p,y=760){if(p<=0)return;X.setTransform(1,0,0,1,0,0);X.save();const k=spring(C(p*1.4));X.globalAlpha=C(p*3);
 for(let i=0;i<3;i++){const q=(p*1.2+i/3)%1;X.strokeStyle='rgba(37,211,102,'+(1-q)*.7+')';X.lineWidth=10;X.beginPath();X.arc(540,y,130+q*220,0,7);X.stroke()}
 X.translate(540,y);X.scale(k,k);avatar(0,0,130,4);X.restore();X.save();X.globalAlpha=C((p-.25)*3);txt('MEMOPAI',540,y+230,96,'#ffffff',14,'900 ');X.restore()}
