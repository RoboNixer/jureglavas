# anniversary_3d: LOW-POLY 3D POLICEMAN satire, first NIGHT EXTERIOR set (2026-11-29 16:00)
Kit v4 on top of `pocket_3d` (copy lib3d.js + stage3d.js + home3d.js + NEW `police3d.js`; build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js scenes3d.js`).
- set `house` (x=600): night suburb family house front (brick, gable roof, chimney, swinging front door `HSDOOR`, porch + porch PointLight, 5 warm windows, flower boxes, hedges, picket fence with a path gap, garden path, lawn, sidewalk + kerb, road with dashes, 2 neighbour houses, trees, 2 street lamps with light, mailbox, star sky with moon + skyline).
- `houseNight(t,{door:0..1, cops, tape, dusk})` = one call per shot (lighting, window flicker, door swing, police cars + tape on/off). `placeCops([x,z,ry],[x,z,ry],OX)` positions the 2 POLICE cars (flashing red/blue light bars + coloured PointLights that wash the house via `copLights(t)`).
- props: `TAPE` (POLICE LINE · DO NOT CROSS + posts), `FLOWERS` bouquet, `MEGA` megaphone, `EVBAG` evidence bag (CASE #14 · FLOWERS), `TORCH` light cone; HOME set gets a hinged fridge door + lit interior: `fridge(0..1)`.
- cast: `HUSB` (navy blazer, red tie, greying side hair, stubble), `WIFE` (new `addLong(c,col)` long hair, green cardigan, brown skin); reuses CHIEF/ROOK/COP2.
- scenes: side-tracking walk up the path → door opens; over-shoulder 911 call; DRONE descent while cars slide in; fridge search; rookie phone two-shot; chat; dusk walk with notif; SEIZED evidence; twist close-up with a 2D `waBubble()` WhatsApp message; consequence-first cover `sh(1000)`.
- `pill2()` now auto-shrinks its font to fit 620 px (long pills overflowed the safe box).
42 s rendered in ~8 min on 2 cores (two background processes).
