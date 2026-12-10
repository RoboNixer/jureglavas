# fishstop_3d: WHAT IS MEMOPAI #14 (2026-12-10 13:00): 'Mum! Dad forgot the neighbours' fish again... it's begging at the glass!' (How do I stop a reminder? Just tell it.)
FIRST low-poly 3D WHAT IS. Kit v37. Build like salt_3d (copy every *.js from pipeline/examples/snow_3d + this scenes3d.js + build3d.sh, plus three.min.js from `npm pack three@0.149.0`).
scenes3d.js = the salt3d snowy house-front kit (houseSnow, chip, stepStrip3, sitePhone3, popTxt...) + NEW fish3d kit:
- `FISHB` goldfish bowl on the left window sill (consts FBX/FBY/FBZ; do not name them BX/BY/BZ: they clash with an older kit) + `fishSet(t,{beg,eat,x,y,z,s})`: beg = fish pressed to the glass, mouth gaping, fins flapping; default = swims circles; s defaults 1.35.
- `FOODTUB` 'FISH FOOD' tub (`tubAt(c,side,tilt)`) + `flakes(t,on)` falling food flakes; `SUIT3[0..1]` suitcases (`suitAt(i,c,side)`).
- 2D `chatCard3(a,msgs,h)` big WhatsApp card (48 px bubbles, Memopai avatar), `dayFlip3(r,days)` MON..SAT tick strip, `dim(a)`.
- `chip()` now auto-shrinks long text to fit (the 'Memopai = your reminder in WhatsApp 💬' chip was clipped at 44 px).
- cast DAD37 (green dressing gown, glasses, black beard), KID37 (purple beanie), NEIM (bald, grey beard, red coat), NEIW (yellow coat, bun).
- sofa payoff = `begin3d('home');homeMood('gold',t)` + `sitPose()` at x 497.6 z -2.55 (HOME sofa).
Framing: full bodies need the camera 6-9 units away from the porch (first try at 3-5 units cut every face). Night shots: grade('night',.22) (dusk grade on red brick = all red).
