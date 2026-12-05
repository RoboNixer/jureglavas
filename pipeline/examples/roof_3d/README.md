# roof_3d: kit v23 (2026-12-05 20:00 IN THIS TOWN 2 #11, 'when you forget something, your ROOF lights up and tells the whole street')
Build: copy every *.js here + build3d.sh into the project (full 3D file set incl. snow3d.js + the new roof3d.js), plus three.min.js (`npm pack three@0.149.0`).

`roof3d.js`:
- `bulbSign(wp,text,{u,on,col,blink,ph,board,clamp,minY,maxH,maxW,t})`: marquee Christmas-bulb lettering anchored at a 3D world point, billboarded to the camera, drawn in 2D AFTER cam3(). Size follows camera distance (u = letter height in world units), capped by maxH px / maxW px; `clamp:1` keeps it inside the safe box (minY) even when the anchor leaves the frame (use for the hero sign); without clamp it hides when off-frame/top. `on` 0..1 fades it; `blink` = chasing bulbs. No emoji in bulb text (it samples the text's alpha).
- `roofTop(sd,z)` front slope of a street house roof (HOUSES from lean3d.js), `roofSign(sd,z,text,o)`, `flick(r,t0)` = electric flicker-off curve.
- `swimGear(c,{goggles,arm,ring})` goggles on the forehead, orange armbands, red/white swim ring.
- Cast `DAD11` (ginger hair + beard, navy jumper), `MUM11` (long chestnut hair, coral coat), `NINA` (kid, teal swimsuit), `KOS` (Mr Kos, white hair, glasses, red Christmas jumper).
Scenes: night `townLight(t,'night')` for the forgetting + callback, `'dusk'` for the Monday 16:30 ping (time cut). Sound: our own `clink()` bulb pings and `zap()` neon bzzt in cues.py.
Cover lesson: a cover title sits at y 440..800, so aim the cover camera so the hero sign lands at y ~800-900 and draw only the hero sign.
