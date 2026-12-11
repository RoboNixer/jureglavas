# market_3d: LOW-POLY 3D POLICEMAN (2026-12-11 16:00) 'He bought everything on the shopping list. So the supermarket called the police.'
Kit v42 on top of `dentist_3d` (build3d.sh concatenates `lib3d.js stage3d.js home3d.js police3d.js callback3d.js library3d.js jungle3d.js airport3d.js dental3d.js market3d.js scenes3d.js`; three.min.js from `npm pack three@0.149.0`).
Feature shown: REMIND SOMEONE ELSE, WEEKLY (wife -> husband 'every Friday at 5 PM: the shopping', he taps Accept once) + callback (the chief's wife uses it too).
- NEW `market3d.js`: SUPERMARKET 'FRESH MART' at x=1600 (`begin3d('mkt')` via scene helper `mkt(t,o)` -> `marketMood(t,{cops,red,door,freeze,ft,belt})`):
  - glowing MILK & EGGS fridge row on the back wall (z -6.4), 4 two-sided shelf units (`SHELFX`) with ~580 instanced products, end-cap promos (-20% / 2 FOR 1 / NEW! / XMAS), hanging aisle signs (BREAD / MILK & EGGS / BATTERIES), Christmas garland with blinking bulbs + tree by the doors, ceiling light panels.
  - TILL 4 at local x 0 (counter along z, centre z 2.2) and TILL 3 at x -4.6: moving conveyor belt, red scanner glass, register (behind the cashier), card reader, gooseneck PA mic, till-number pole + beacon (`red:1` flashes it + a red point light).
  - right wall x=8 = glass shopfront onto a dusk car park (cars, lamps, police car with light bar when `cops`), SLIDING DOORS at z 1.5 (`door` 0..1); red/blue washes indoors.
  - 3 wandering shoppers `MSH` (`freeze:1, ft:<time>` = everyone stops and stares at till 4), CASH3 at till 3.
  - props: `TROLLEY` + `trolleyAt(x,z,ry,{full})` (wire trolley, `mkTrolleyMesh(par)` for stacks), `BITEMS` milk/eggs/bread/batteries + `beltItems(k)` (k 0..1 slides them over the scanner to bagging), `RECEIPT` (4 ticks, FORGOT: 0), `MILKC` milk carton for any hand (pinTo).
  - Cast: DINO (rust jumper, grey hair + beard, glasses, brown skin), CASH (red uniform, yellow apron, black ponytail).
- Framing: characters face the camera better with ry ≈ .35-.7 (camera in front, +z). Keep the camera 5.5-8.5 units from the till and below y 4.5 (ceiling at y 5 renders white). Hero at till 4 = (MX-.95, 1.9), cashier = (MX+.85, 2.65).
- Sound gag (cues.py): `beep()` scanner beeps from 0.12 s, `dingdong()` own two-tone PA chime before the loudspeaker line, final beep on the chief's milk.
