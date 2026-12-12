# Memopai PRO system (owner 2026-12-12 23:40: "professional, ultra creative", English only, no cartoons)

## Reels: premium motion design (`reels/`)
`reel.html` = DOM/CSS motion-design engine, rendered frame by frame by `render_reel.js` (Playwright -> ffmpeg, ~80 s for 17 s).
Project folder (e.g. `~/vid/<slug>`): `script.py` (narrator lines, as before) -> `python3 ../common/vo_core.py` -> `timeline.json`;
`cues.py` (`beat(...)`, `buzz/chime/whoosh`) -> `python3 ../common/score_core.py` -> `mix.wav`; `scenes.json`:
```json
{"cover":{"k":"SUNDAY · 23:47","h":"You’ll remember it <em>tomorrow.</em><br>Sure.","size":120},
 "caps":{"h1":"Be honest. You think you’ll remember it *tomorrow.*"},      // on-screen typewriter text per line, *word* = yellow
 "scenes":[{"at":"h1","dt":-0.35,"kind":"stamp", ...}, ...]}             // each scene starts at a voice line (at + dt) and lasts until the next
```
Preview: `node render_reel.js <proj> preview -1 1.5 4 ...` (-1 = cover) -> `sheet.jpg` (red = unsafe zones). Final: `node render_reel.js <proj> render` -> `final.mp4` (cover = first 0.1 s) + `cover.jpg`.

Scene kinds (grow this list every run):
- `stamp` cinematic atmosphere + timestamp chip: `atm` night|street|dawn|office|violet|dark, `obj` bedside (dark bedroom, phone glowing on the duvet, `time`, `note`)|calendar (`dayname`,`daynum`,`month`), `k` ('SUNDAY · NIGHT'), `time` ('23:47'), `tag` (red stamp e.g. 'CLOSED', `tagAt`), `capY`.
- `lock` 3D-tilted phone lock screen, notifications drop in one by one with a buzz-shake: `date`, `time`, `items` [[emoji, colour, title, text, time]], `gap`.
- `chat` dark 3D WhatsApp phone that slowly turns to camera: `msgs` [{me, text|vn, at, tm}] (Memopai 'typing…' before its replies), `head` {k, h, s, iri, at} big kinetic headline (auto-fit), `notif` [time, text] + `notifAt` (Memopai notification slides in), `ang` [rotY0, rotX0, rotY1, rotX1] (chain angles across consecutive chat scenes + `cut:0` = one continuous phone).
- `stat` huge Anton number + sub line (fun facts): `big`, `sub`, `atm`.
- `end` brand end card: glossy floating mascot, Memopai wordmark, memopai.com pill, '€3.99 a month · no app to download'.
Per scene: `cap:0` hides the typewriter caption, `capY`, `leak:1` light leak, `cut:0` no zoom-blur cut.
Demo: `examples/demo_reel/` ('You’ll remember it tomorrow. Sure.').

## Posts + Stories (`posts/`)
`python3 posts/render_pro.py deck.json outdir --sheet`; deck = {"slides":[{"type":..., "size":"tall"|"feed", fields...}]}.
Templates (English versions of the owner's 10 reference designs + new ones): search, warn, review, day, cmp, chat, note, peaks, brand, venn, lock.
Library sheets: `examples/library/sheet_tall.jpg`, `sheet_feed.jpg`. Add a NEW template to posts.html every run that makes posts/Stories.
Shared tokens in `brand.css` (ink #13222b, violet #5b3df5, deep purple, WhatsApp green, CTA green #0f3b32, cream, yellow #ffd43b; Inter Display 800 at -0.045em, Anton, Playfair italic, Caveat, JetBrains Mono).
