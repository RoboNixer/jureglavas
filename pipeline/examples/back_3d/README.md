# back_3d: kit v36 (2026-12-10 12:00 IN THIS TOWN #20, 'when you forget something, you walk BACKWARDS. Beeping. Until you do it')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back3d.js` + `scenes3d.js` + build3d.sh here (build3d.sh concatenates back3d.js after tall3d.js), plus three.min.js (`npm pack three@0.149.0`). Full 39 s render = `node render.js a b` + `node render.js c d` in parallel (nohup), ~6 min.

`back3d.js` (new):
- `beacon(c,on,t)` amber rotating beacon + glow halo on top of any character's head (built lazily per character); `on=0` hides it. Readable from a top-down drone shot.
- `backP(c,o)` P() for a reverse-walker: faces `o.ry`, legs cycle reversed, leans back, arms forward for balance, beacon on (`beacon:0` to hide). Move the character yourself in the opposite direction of its facing.
- `beepTxt([x,y,z],t,phase)` screen-space 'BEEP' word popping over a world point every 0.7 s (pairs with the reversing-beeper sfx `rbeep()` in cues.py).
- `POSTBOX` red pillar post box with slot, 'POST' plate and snow cap (TOWN x=-3.6, z=4.2, left pavement), `postAt(x,z)`.
- `CARDS` fan of red/green/white Christmas-card envelopes with gold seals; `cardsIn(c,{s})` held at the chest, `cardsTo(p,from,to)` flies them into a slot.
- `DANCESIGN` 'DANCE SCHOOL' gradient facade sign over the left shops (TOWN x=-6.84, z=-3) + an A-board 'MOONWALK CLASS TODAY!'.
- Cast DAD36 (navy coat, ginger side hair, stubble), GRAN36 (red coat, white bun, glasses), MUM36 (teal coat, long dark hair), ELLA (kid, yellow coat, pony + red tie), TEACH36 (dance teacher, purple top, slick hair, belt).
- scenes3d.js: `acceptCard(a,tap,who)` with a yellow 'who' chip ('👨 Dad' then '👵 Gran') = one message reminding TWO people, each taps Accept.
Framing: normal-size characters read best with the camera 6-7 units away and the look target at y≈1.4; put popTxt at y 1180 (chest) so it never covers faces.
