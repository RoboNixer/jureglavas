# hop_3d: kit v28 (2026-12-08 12:00 IN THIS TOWN #16, 'when you forget something, you can't stop HOPPING until you do the thing you forgot')
Build: copy every *.js here + build3d.sh into the project, plus three.min.js (`npm pack three@0.149.0`). build3d.sh concatenates hop3d.js after hair3d.js, before scenes3d.js.

`hop3d.js` (new):
- `hopY(t,f,h,ph)` bounce height; `hopP(c,o)` = P() + a hop (`o.hop3={f,h,ph,k}`; k 0..1 fades the hop out = the feet land), squash on each landing, arms flail up, knees tuck in the air.
- `land3(c,p)` one-off THUD landing squash.
- `CAKEBOX` bakery cake box (ribbon, bow, window with a pink cake); `cakeBox(c,{dy,dz})` carries it in front of a character. Hidden by begin3d (PHONES).
- Cast MUM16 (ginger long hair, green coat), DAD16 (side hair + beard), kid ROKO (orange hoodie), GRAN16 (grey bun, glasses, lilac), BAKR16 (white + chef hat; the name BAKER is taken), COACH (red tracksuit, white stripes, headband, whistle).
Scene file: `waVoice(edge,y,w,p,play,t)` = WhatsApp voice-note bubble (play button, waveform fills with `play`, 0:04, mic), `walkers(t,land)` hopping townsfolk who land one by one, `mumHop()`. Re-hides the two town props at local (5.2,5)/(2.2,2) (big red blocks in front of the drone end position).
GOTCHAS: the corner shop (SHOP3) at town z=-20 is behind a lamppost when seen from the road side: shoot it from high (y≈3.5) and front-right. The town already has a BAKERY sign further down the street.
