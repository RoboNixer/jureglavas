# callback_3d: LOW-POLY 3D POLICEMAN satire #3 (2026-12-01 16:00) 'He called his mum back. She called the police.'
Kit v5 on top of `anniversary_3d` (build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js callback3d.js scenes3d.js`; copy three.min.js from npm three@0.149.0).
Feature shown: RECURRING weekly reminder ('Remind me every Sunday at 6pm: call Mum ❤️' -> '✅ Every Sunday · 18:00 🔁'), he does the calling himself.
- NEW `callback3d.js`: `addBob(c,col)` grey bob haircut, `addPearls(c)` necklace, cast `MUM` (glasses, lilac cardigan) + `SON` (curly hair, mustard hoodie, stubble);
  `interLamp(on,t)` swinging interrogation lamp (cone shade, bulb, light beam, SpotLight) over the HOME dining table (hides HOMELAMP); `DOG3` small dog `dog3(x,z,ry,t)` (wagging tail);
  2D `ringWaves(x,y,t,a)` ringing-phone arcs (use with `scr3(handPos(c,'R'))`).
- scenes3d.js: `outBubble(name,text,p,y)` green OUTGOING WhatsApp bubble with a sender line ('Chief → Memopai'); dusk palette (houseNight dusk + background 0x4a3466) for the house set = a different light from the night anniversary reel.
- Shots: sunny kitchen push-in on a ringing phone -> orbit while she dials 911 -> drone descent on his house at dusk -> interrogation under the lamp (pills 'HOUR 6' -> 'Mum's birthday? ✓' -> 'The dog's name? ✓') -> rookie with the phone -> chat -> Sunday 18:00 pavement tracking shot with notif -> 'Arrest the phone!' (EPH cuff on) -> twist: the chief texts Memopai for HIS mum.
42 s rendered in ~6 min on 2 cores (two background processes).
