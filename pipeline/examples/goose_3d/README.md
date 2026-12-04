# goose_3d: kit v18 (2026-12-04 12:00 IN THIS TOWN #8, 'a goose follows you until you do it')
Build: copy `lib3d.js stage3d.js home3d.js police3d.js town3d.js cloud3d.js shrink3d.js stone3d.js float3d.js upside3d.js` from `../upside_3d/`, `townfx3d.js` from `../townfx_3d/`, this folder's `goose3d.js`, then `build3d.sh` (it concatenates `... townfx3d.js goose3d.js scenes3d.js`). three.min.js = `npm pack three@0.149.0`.

`goose3d.js`:
- `GEESE[0..15]` low-poly white geese (orange beak with a hinged jaw, waddling legs, folding wings, long neck), hidden by `begin3d()` like props.
- `goose(i,x,z,ry,t,{walk,honk,peck,fly,y,s,sit})`: walk = waddle clock (body rocks, legs step), honk 0..1 (neck forward, beak flaps), peck 0..1 (head to the ground), fly 0..1 (wings out + flapping, add y), sit = lying down.
- `gooseTrail(gi0,n,[x,z],dir,t,{gap,honk:0,still,s})`: n geese in a wobbly line behind a walker, honking in turn. From the top-down drone the lines read instantly.
- `flyGeese(gi0,n,[x,y,z],ry,t,{s})`: V formation with flapping wings.
- `snowGround(on)`: snow cover on the town lawns (roads and pavements stay clear). Pair with `townLife(t,{snow:1})` and `townLight(t,'morning')` = snowy pink morning.
- `NOTE3` / `note3(x,y,z,ry,vis)`: green banknote prop.
- cast `DAD6` (bald, grey beard, glasses, mustard jumper, blue scarf), `NIKA` (kid, pink hoodie, ponytail).
Sound: `honk()` in cues.py = our own nasal saw-wave goose honk; `flap()` wing flutter.
GOTCHA: a kid standing near the camera line blocks the walker's trail; keep her at the frame edge (PX+1.55, HZ+2.6 with the camera at PX+7, HZ+7.4).
