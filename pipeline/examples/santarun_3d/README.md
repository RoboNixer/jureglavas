# santarun_3d: kit v41 (2026-12-10 22:00 REMINDER FOR TOMORROW, first 3D reel in the 22:00 slot: 'Dad! Everyone's dressed as Santa... and you're running in your dressing gown?!')
Build: copy every *.js from `pipeline/examples/hop_3d/` + `grey_3d/grey3d.js` + `tall_3d/tall3d.js` + `back_3d/back3d.js` + `tree_3d/tree3d.js` + `santarun3d.js` + `scenes3d.js` + build3d.sh here, plus three.min.js (`npm pack three@0.149.0`) and `pipeline/assets/*.png`. Render `node render.js a b` + `node render.js c d` in parallel (nohup), ~6 min for 36 s.

`santarun3d.js` (new):
- `SANTAS` 22 jogging Santa runners (red suit, belt, white trim, beard, Santa hat; mixed skin tones, some with bellies) + `santaRun(t,{z0,spd,hide:i=>bool})` runs the looping pack down the TOWN road toward +z (x OX±2.3, rows 1.35 apart; `PK41` holds each runner's offsets, so you can hide the ones in front of a hero).
- `santaSuit(c)` turns any mkChar into a Santa; `santaHat(c,on)`; `gown(c,col)` fluffy dressing gown (skirt, white collar + sash, slippers) = the 'wrong outfit in the crowd' sight gag.
- `ARCH41` inflatable start arch 'SANTA RUN' with bunting (TOWN z=-8); `TENT41` red-roof gazebo 'SUIT PICK-UP · FRIDAY 14:00-19:00' with stacked race packs (world x OX-4.6, z 2.6, faces +x); `PACK41` + `packAt(c,on)` a red race pack in the right hand; `RGOWN` pink dressing gown on the dog REX (snow3d).
- Cast: DADN (navy hoodie parka, slick dark hair, brown skin), DADG (same Dad in the pink gown), DADS (same Dad as Santa), MUM41 (teal coat, black bun), KID41 (yellow coat, ginger spikes, freckles; use s:.72).
Framing: front-of-pack tracking shot = cam 6-7 units ahead of the hero at y 1.5-1.7, fov 54; orbit at 5.8 units, y 2.9 so the hero shows above the crowd.
Sound gag: `bells()` own-synth jingle-bell shake every 0.42 s while the pack runs (loud at 0.1 s, quiet under speech).
