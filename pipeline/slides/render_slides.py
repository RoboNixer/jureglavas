#!/usr/bin/env python3
"""Render Memopai carousel / photo-mode / story slides to PNG.

usage: python3 render_slides.py deck.json OUTDIR [--size feed|tall|both]
  feed = 1080x1350 (Instagram + Facebook carousel, 4:5)
  tall = 1080x1920 (TikTok photo mode, Instagram/Facebook Stories)
deck.json = {"slides":[{...}, ...]}  slide types:
  cover : kicker, title (use *word* for the yellow highlight), sub, [mascot:true], [bg: purple|cream|green], [foot:true]
          (grid posts: covers rotate bg purple → cream → green so the profile grid reads as one brand system)
  tip   : n, title, me (your WhatsApp message), reply (Memopai's reply), [note]
  text  : title, body (list of lines), [mascot]
  cta   : title, lines (list), button (default "memopai.com")
  story : title, sub, [kicker], [button]  (tall only, for Stories / link sticker)
  vs    : title, without (list of lines), with (list of lines), [lw/rw custom headers]   -> life WITHOUT vs WITH Memopai
  fact  : big (e.g. "50 weeks"), title, sub, [src]                                          -> fun-fact stat card
  quote : quote, sub, [who]                                                                 -> bold relatable quote / meme card
  thisorthat : title, a, b, [kicker], [sub], [button]                                     -> Story 'which one are you?' (b = the Memopai way)
  steps : title, steps (list of lines), [kicker]                                            -> "What is Memopai" 1-2-3
THEMES (deck "theme" or slide "theme"; owner 2026-11-26: "change the designs so the posts don't look the same"):
  classic (purple + cream, the original), night (navy + neon green), sunset (orange/pink + peach), paper (lined notebook),
  poster (yellow, black type, thick frames), mint (green + light mint), chat (WhatsApp wallpaper), frost (icy blue + snowflakes / light ice, 2026-11-28). Never reuse the theme
  of the previous grid post or the previous Story set; rotate through all of them. A slide "bg" still overrides.
Every slide gets the page dots + memopai.com footer (except story/cover).
Design rules: text inside x 90..990 on feed; on tall, content sits in y 260..1500 and x 80..900
(TikTok UI on the right and bottom). One idea per slide, max ~22 words.
"""
import json, sys, base64, html, re, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
MASCOT = base64.b64encode((HERE.parent / 'assets' / 'mascot.png').read_bytes()).decode()

def esc(s): return html.escape(s or '')
def hl(s):  # *word* -> highlight
    return re.sub(r'\*(.+?)\*', r'<span class="hl">\1</span>', esc(s))

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}
body{width:%(W)dpx;height:%(H)dpx;overflow:hidden;font-family:'Inter Display',Inter,'Noto Color Emoji',sans-serif;}
.s{position:relative;width:%(W)dpx;height:%(H)dpx;overflow:hidden;display:flex;flex-direction:column;}
.purple{background:radial-gradient(circle at 30%% 20%%,#5b3fc4 0,#2b1e74 55%%,#1a1150 100%%);color:#fff}
.cream{background:#f3ece1;color:#1b1b1f}
.green{background:radial-gradient(circle at 30%% 20%%,#2fe07a 0,#16a352 60%%,#0d7a3c 100%%);color:#fff}
.green .kicker{background:#fff;color:#0d7a3c}
.cream .kicker{background:#2b1e74;color:#fff}
.cover .foot{opacity:.9}
.cream:before{content:'';position:absolute;inset:0;background-image:radial-gradient(#e2d6c4 3px,transparent 3px);background-size:46px 46px;opacity:.55}
.pad{position:relative;padding:%(PT)dpx %(PX)dpx %(PB)dpx %(PX)dpx;flex:1;display:flex;flex-direction:column}
.kicker{display:inline-block;align-self:flex-start;background:#25d366;color:#0b3d1f;font-weight:800;font-size:30px;letter-spacing:.06em;padding:12px 24px;border-radius:40px}
.title{font-weight:900;line-height:1.04;letter-spacing:-.02em}
.cover .title{font-size:%(CT)dpx;margin-top:44px}
.hl{background:#ffd23f;color:#1b1b1f;padding:0 14px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.sub{font-size:54px;font-weight:600;line-height:1.25;margin-top:36px;opacity:.92}
.mascot{position:absolute;filter:drop-shadow(0 18px 30px rgba(0,0,0,.35))}
.num{display:inline-flex;align-items:center;justify-content:center;width:110px;height:110px;border-radius:50%%;background:#2b1e74;color:#fff;font-weight:900;font-size:52px}
.tip .title{font-size:84px;margin-top:34px}
.chat{margin-top:64px;display:flex;flex-direction:column;gap:26px}
.b{white-space:pre-line;max-width:88%%;font-size:50px;line-height:1.28;padding:26px 32px 22px;border-radius:30px;box-shadow:0 4px 0 rgba(0,0,0,.08);font-weight:600}
.me{align-self:flex-end;background:#d9fdd3;border-top-right-radius:8px}
.bot{align-self:flex-start;background:#fff;border-top-left-radius:8px}
.who{display:flex;align-items:center;gap:14px;font-size:32px;font-weight:800;color:#128c7e;margin-bottom:10px}
.who img{width:54px;height:54px}
.t{display:block;text-align:right;font-size:24px;color:#8a8f98;font-weight:600;margin-top:8px}
.note{margin-top:auto;font-size:44px;line-height:1.3;font-weight:600;color:#4a4f5a;border-left:10px solid #ffd23f;padding:6px 0 6px 28px}
.foot{position:absolute;left:%(PX)dpx;right:%(PX)dpx;bottom:%(FB)dpx;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:800}
.dots{display:flex;gap:12px}.dots i{width:16px;height:16px;border-radius:50%%;background:currentColor;opacity:.25}.dots i.on{opacity:1}
.cta .title{font-size:84px;text-align:center;margin-top:%(CTAM)dpx}
.lines{margin-top:40px;display:flex;flex-direction:column;gap:22px;align-items:center}
.lines div{font-size:52px;font-weight:600;text-align:center;line-height:1.25}
.btn{align-self:center;margin-top:48px;background:#25d366;color:#0b3d1f;font-weight:900;font-size:56px;padding:26px 64px;border-radius:80px;box-shadow:0 10px 0 #179b4a}
.text .pad{justify-content:center;padding-bottom:220px}
.text .title{font-size:88px}
/* ---- THEMES v2 (2026-11-26) ---- */
.night{background:radial-gradient(circle at 70%% 10%%,#1f3a7a 0,#0d1633 60%%,#070b1c 100%%);color:#fff}
.night .kicker{background:#39ff88;color:#062b15}.night .hl{background:#39ff88;color:#062b15}.night .note{color:#cfe0ff;border-color:#39ff88}
.night .b{color:#111}.night .num{background:#39ff88;color:#062b15}
.sunset{background:linear-gradient(160deg,#ff9a3c 0,#ff5e7e 55%%,#a83ecf 100%%);color:#fff}.sunset .kicker{background:#fff;color:#c2185b}
.peach{background:#ffe9dc;color:#2a1a1a}.peach .num{background:#ff5e7e}.peach .kicker{background:#ff5e7e;color:#fff}.peach .hl{background:#ffb199}
.paper{background:#fffdf5;color:#1d2a44;background-image:repeating-linear-gradient(#fffdf5 0 58px,#b9d3f0 58px 61px);}
.paper:after{content:'';position:absolute;top:0;bottom:0;left:64px;width:4px;background:#f08a8a}
.paper .kicker{background:#1d2a44;color:#fff}.paper .hl{background:#fff27a}.paper .num{background:#f08a8a}
.poster{background:#ffd23f;color:#111}.poster .s,.poster{box-shadow:inset 0 0 0 26px #111}.poster .kicker{background:#111;color:#ffd23f}
.quiz .title{font-size:80px;line-height:1.06;margin:34px 0 16px}
.qo{display:flex;align-items:center;gap:28px;margin-top:26px;background:rgba(255,255,255,.14);border:4px solid rgba(255,255,255,.35);border-radius:34px;padding:26px 34px;font-size:52px;font-weight:800}.qo b{width:76px;height:76px;border-radius:50%%;background:rgba(255,255,255,.25);display:flex;align-items:center;justify-content:center;flex:none}.qo span{flex:1}.qo.ok{background:#25d366;border-color:#25d366;color:#0b3d1f;transform:scale(1.04)}.qo.ok b{background:#0b3d1f;color:#25d366}.qo i{font-style:normal;font-size:60px;font-weight:900}
.poster .hl{background:#111;color:#ffd23f}.poster .num{background:#111;color:#ffd23f}.poster .btn{background:#111;color:#ffd23f;box-shadow:0 10px 0 #444}
.mint{background:#e4fbee;color:#0b3d1f}.mint .num{background:#16a352}.mint .kicker{background:#16a352;color:#fff}
.chatbg{background:#efe7dc;color:#1b1b1f;background-image:radial-gradient(#d8cdbd 2px,transparent 2px),radial-gradient(#e2d8ca 6px,transparent 6px);background-size:38px 38px,110px 110px;background-position:0 0,20px 30px}
.chatbg .kicker{background:#128c7e;color:#fff}.chatbg .num{background:#128c7e}
.vs .title{font-size:76px;text-align:center}
.cols{margin-top:44px;display:flex;gap:26px;flex:1}
.col{flex:1;border-radius:34px;padding:34px 30px;display:flex;flex-direction:column;gap:22px}
.col h3{font-size:44px;font-weight:900}.col div{font-size:40px;line-height:1.25;font-weight:600}
.col.no{background:#ffe1e1;color:#7a1515}.col.yes{background:#dcf8e6;color:#0b5a2a}
.cd .digs{display:flex;gap:18px;justify-content:center;margin-top:70px}.cd .dg{display:flex;flex-direction:column;align-items:center}
.cd .dg b{display:block;background:#151515;color:#ffd23f;font-size:150px;font-weight:900;border-radius:28px;padding:18px 26px;min-width:190px;text-align:center;box-shadow:0 14px 0 rgba(0,0,0,.25);font-variant-numeric:tabular-nums}
.cd .dg i{font-style:normal;font-size:30px;font-weight:800;letter-spacing:.12em;margin-top:16px;opacity:.75}.cd .colon{font-size:130px;font-weight:900;align-self:flex-start;margin-top:30px}
.cd .title{font-size:78px;margin-top:70px;text-align:center}.cd .me{margin-top:50px;background:#d9fdd3;color:#111;border-radius:30px 30px 6px 30px;padding:26px 34px;font-size:44px;font-weight:700;align-self:flex-end;max-width:86%%;box-shadow:0 8px 0 rgba(0,0,0,.15)}
.fact .big{font-size:230px;font-weight:900;letter-spacing:-.04em;line-height:.95;margin-top:60px}
.fact .title{font-size:76px;margin-top:30px}.src{margin-top:auto;font-size:30px;opacity:.7;font-weight:600}
.quote .q{font-size:104px;font-weight:900;line-height:1.05;letter-spacing:-.02em;margin-top:40px}
.quote .q:before{content:'“';display:block;font-size:220px;line-height:.6;opacity:.35}
.steps .title{font-size:84px}.stp{display:flex;gap:30px;align-items:center;margin-top:40px}.stp b{flex:none;display:flex;align-items:center;justify-content:center;width:100px;height:100px;border-radius:50%%;background:#25d366;color:#0b3d1f;font-size:50px}.stp span{font-size:52px;font-weight:700;line-height:1.2}
.body{margin-top:48px;display:flex;flex-direction:column;gap:30px}.body div{font-size:54px;line-height:1.3;font-weight:600}
/* ---- 2026-11-28: theme frost (icy blue, snowflakes) + type thisorthat ---- */
.frost{background:linear-gradient(170deg,#0e3a66 0,#2f7fc1 55%%,#bfe3ff 100%%);color:#fff}
.frost:before{content:'❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆ ❄ ❅ ❆';position:absolute;inset:0;font-size:64px;line-height:180px;letter-spacing:90px;color:rgba(255,255,255,.12);word-break:break-all;overflow:hidden}
.frost .kicker{background:#fff;color:#0e3a66}.frost .hl{background:#fff;color:#0e3a66}.frost .num{background:#fff;color:#0e3a66}
.ice{background:#eaf6ff;color:#0e2a44}.ice .kicker{background:#2f7fc1;color:#fff}.ice .num{background:#2f7fc1}.ice .hl{background:#bfe3ff}
.tot .title{font-size:84px;text-align:center;margin-top:30px}
.opt{position:relative;margin-top:44px;border-radius:40px;padding:40px 44px 40px 150px;font-size:54px;font-weight:800;line-height:1.2;background:rgba(255,255,255,.95);color:#0e2a44;box-shadow:0 14px 0 rgba(0,0,0,.18)}
.opt b{position:absolute;left:34px;top:50%%;transform:translateY(-50%%);width:90px;height:90px;border-radius:50%%;display:flex;align-items:center;justify-content:center;font-size:52px;color:#fff;background:#ef5350}
.opt.y b{background:#16a352}.opt.y{outline:8px solid #39ff88}
.orx{text-align:center;font-size:60px;font-weight:900;margin-top:34px;opacity:.9}
/* ---- 2026-11-28 19:00: theme ledger (kid's lined notebook, red margin) + type timeline (a week on repeat) ---- */
.ledger{background:#fffdf3 repeating-linear-gradient(180deg,transparent 0,transparent 62px,#cfe0f3 62px,#cfe0f3 65px);color:#1d3c7a}
.ledger:after{content:'';position:absolute;top:0;bottom:0;left:64px;width:4px;background:#f19a9a}
.ledger .kicker{background:#c0392b;color:#fff}.ledger .hl{background:#ffe066;color:#1d3c7a}.ledger .num{background:#c0392b}
.ledger .title{color:#c0392b}
.tl .row{display:flex;align-items:center;gap:26px;margin-top:26px;background:#fff;border:4px solid #1d3c7a;border-radius:30px;padding:20px 28px;box-shadow:8px 8px 0 #1d3c7a;font-size:44px;font-weight:800;line-height:1.15}
.tl .row b{flex:0 0 auto;background:#1d3c7a;color:#fff;border-radius:18px;padding:10px 16px;font-size:36px;min-width:150px;text-align:center}
.tl .row i{flex:0 0 auto;margin-left:auto;font-style:normal;font-size:40px}
.tl .row.hot{background:#fff4c2;border-color:#c0392b;box-shadow:8px 8px 0 #c0392b}.tl .row.hot b{background:#c0392b}
.tl .title{font-size:80px}

/* ===== v5 VISUAL posts (owner 2026-11-30: "more creative and professional, add photos and visuals, less text, instantly clear") ===== */
.v5{background:#0e0b1e;color:#fff}
.v5 .ph{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.v5 .scrimT{position:absolute;left:0;right:0;top:0;height:58%%;background:linear-gradient(rgba(14,10,40,.78),rgba(14,10,40,.35) 55%%,rgba(14,10,40,0))}
.v5 .scrimB{position:absolute;left:0;right:0;bottom:0;height:40%%;background:linear-gradient(rgba(14,10,40,0),rgba(14,10,40,.82))}
.v5 .vh{position:absolute;left:%(PX)dpx;right:%(PX)dpx;top:%(VT)dpx}
.v5 .vh .title{font-size:%(VS)dpx;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.45)}
.v5 .vh.bot{top:auto;bottom:%(VB)dpx}
.v5 .chip{display:inline-block;background:#25d366;color:#0b3d1f;font-weight:800;font-size:30px;letter-spacing:.06em;padding:12px 24px;border-radius:40px;margin-bottom:26px;text-transform:uppercase}
.v5 .bar{position:absolute;left:%(PX)dpx;right:%(PX)dpx;bottom:%(BB)dpx;display:flex;align-items:center;justify-content:space-between;font-weight:800;font-size:34px}
.v5 .bar .brand{display:flex;align-items:center;gap:16px;background:rgba(255,255,255,.95);color:#2b1e74;padding:10px 26px 10px 10px;border-radius:50px;box-shadow:0 10px 30px rgba(0,0,0,.25)}
.v5 .bar .brand img{width:58px;height:58px;border-radius:50%%;background:#efeaff;object-fit:contain}
.v5 .bar .dots i{display:inline-block;width:14px;height:14px;border-radius:50%%;background:rgba(255,255,255,.45);margin-left:10px}.v5 .bar .dots i.on{background:#fff;width:40px;border-radius:8px}
.v5 .stk{position:absolute;background:#fff;color:#1b1b1f;font-weight:900;font-size:44px;padding:18px 30px;border-radius:26px;box-shadow:0 18px 40px rgba(0,0,0,.35);transform:rotate(-5deg);white-space:nowrap}
.v5 .stk.y{background:#ffd23f}.v5 .stk.g{background:#25d366;color:#fff}
.v5 .ph.blur{filter:blur(16px) brightness(.62) saturate(1.2);transform:scale(1.12)}
.v5 .card{position:absolute;left:50%%;top:%(CC)dpx;transform:translate(-50%%,0);width:860px;background:#efe7dd;border-radius:44px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.5)}
.v5 .card .hd{background:#075e54;color:#fff;display:flex;align-items:center;gap:20px;padding:24px 30px;font-size:40px;font-weight:800}
.v5 .card .hd img{width:70px;height:70px;border-radius:50%%;background:#fff}
.v5 .card .hd small{display:block;font-size:26px;font-weight:600;opacity:.8}
.v5 .card .bd{padding:40px 34px 46px;display:flex;flex-direction:column;gap:28px}
.v5 .card .b{font-size:50px;max-width:92%%;color:#111}
.v5 .half{position:absolute;left:0;right:0;height:50%%;overflow:hidden}
.v5 .half.ha{top:0}.v5 .half.hb{bottom:0}
.v5 .half .ph{filter:none}.v5 .half.ha .ph{filter:grayscale(.85) brightness(.8) contrast(1.05)}
.v5 .lab{position:absolute;left:%(PX)dpx;font-weight:900;font-size:52px;padding:14px 32px;border-radius:40px;box-shadow:0 12px 30px rgba(0,0,0,.3)}
.v5 .half.ha .lab{top:%(LT)dpx;background:#3a3f4b;color:#fff}.v5 .half.hb .lab{bottom:%(LB)dpx;background:#25d366;color:#fff}
.v5 .vs{position:absolute;left:50%%;top:50%%;width:150px;height:150px;margin:-75px 0 0 -75px;border-radius:50%%;background:#ffd23f;color:#1b1b1f;font-weight:900;font-size:56px;display:flex;align-items:center;justify-content:center;border:10px solid #fff;box-shadow:0 14px 40px rgba(0,0,0,.4);z-index:3}
.v5 .divl{position:absolute;left:0;right:0;top:50%%;height:10px;margin-top:-5px;background:#fff;z-index:2}
.v5.end{background:radial-gradient(circle at 30%% 20%%,#5b3fc4 0,#2b1e74 55%%,#1a1150 100%%)}
.v5.end .ph{opacity:.28;filter:blur(2px)}
.v5 .endc{position:absolute;left:%(PX)dpx;right:%(PX)dpx;top:%(ET)dpx;display:flex;flex-direction:column;align-items:center;text-align:center}
.v5 .endc img{width:%(EM)dpx;filter:drop-shadow(0 24px 40px rgba(0,0,0,.45))}
.v5 .endc .title{font-size:%(VS)dpx;margin-top:30px}
.v5 .endc .btn{margin-top:46px}

.v5 .card .ping{align-self:flex-start;background:#fff;border-left:10px solid #25d366;font-size:48px;font-weight:700;color:#111;padding:22px 30px;border-radius:24px;max-width:92%%;box-shadow:0 4px 0 rgba(0,0,0,.08)}
.v5 .card .ping small{display:block;font-size:28px;color:#128c7e;font-weight:800;margin-bottom:6px}
.v5 .card .when{align-self:center;background:#d5e9f5;color:#3a4a5a;font-size:28px;font-weight:800;padding:8px 22px;border-radius:14px}
.v5.c3{background:#f3ece1;color:#1b1b1f}
.v5 .c3t{position:absolute;left:%(PX)dpx;right:%(PX)dpx;top:%(C3T)dpx;text-align:center}
.v5 .c3t .title{font-size:%(C3S)dpx}
.v5 .c3t .sub{font-size:40px;margin-top:14px;font-weight:700;opacity:.75}
.v5 .pans{position:absolute;left:%(PX)dpx;right:%(PX)dpx;top:%(C3P)dpx;bottom:%(C3B)dpx;display:flex;flex-direction:row;gap:22px}
.v5 .pan{flex:1;display:flex;flex-direction:column;gap:20px;min-width:0}
.v5 .pimg{position:relative;flex:1;border-radius:30px;overflow:hidden;border:6px solid #1b1b1f;box-shadow:8px 8px 0 #1b1b1f;background:#e8dfd2}
.v5 .pan .cap{display:flex;flex-direction:column;align-items:center;gap:12px;font-weight:900;font-size:40px;line-height:1.08;color:#1b1b1f;text-align:center;min-height:%(C3C)dpx}
.v5 .pan .cap b{width:66px;height:66px;border-radius:50%%;background:#ffd23f;border:5px solid #1b1b1f;display:flex;align-items:center;justify-content:center;font-size:36px}
.v5 .pan .cbub{position:absolute;left:14px;right:14px;top:30px;display:flex;flex-direction:column;gap:12px}
.v5 .pan .cbub .b{font-size:32px;padding:16px 18px;color:#111;max-width:100%%;border-radius:22px}
.v5 .pan .cbub .who{font-size:24px}
"""

THEMES = {'classic': ('purple', 'cream'), 'night': ('night', 'night'), 'sunset': ('sunset', 'peach'), 'paper': ('paper', 'paper'),
          'poster': ('poster', 'poster'), 'mint': ('green', 'mint'), 'chat': ('chatbg', 'chatbg'), 'frost': ('frost', 'ice'), 'ledger': ('ledger', 'ledger')}


# ---------- v5 VISUAL slide types (2026-11-30) ----------
# Every v5 slide is a big PICTURE first and at most ~6 words of text. Images: 'img' = path relative to the deck file
# (label-free reel stills from pipeline/slides/stills.js, or a generated photo). 'pos' = CSS background-position ('50% 30%').
#   hero    : img, title, [chip], [pos], [at:'top'|'bottom'], [stickers:[[text,x%,y%,'y'|'g'|''],...]]   -> picture + headline
#   chatcard: img (blurred backdrop), title, me, reply, [chip]                                      -> the exact WhatsApp message, big
#   duo     : img_a, img_b, [pos_a], [pos_b], [la], [lb]                                              -> without (top, grey) vs with (bottom)
#   comic3  : title, [sub], panels:[{img,pos,cap} | {me, [reply], mascot:true, cap}] x3      -> 1-2-3 'explain like I'm 5' (problem -> message -> result)
#   chatcard extra: [when] + [ping] = the reminder arriving later (closes the story)
#   endv    : title, [img], [button]                                                                 -> brand end card
DECKDIR = pathlib.Path('.')
_IMC = {}
def _img(path):
    if path not in _IMC:
        f = (DECKDIR / path); ext = f.suffix.lower().lstrip('.') or 'png'
        _IMC[path] = f'data:image/{"jpeg" if ext in ("jpg","jpeg") else ext};base64,' + base64.b64encode(f.read_bytes()).decode()
    return _IMC[path]
def _ph(path, pos='50% 50%', cls='', blur=None):
    st = f';filter:blur({blur}px) brightness(.7) saturate(1.2)' if blur is not None else ''
    return f'<div class="ph {cls}" style="background-image:url({_img(path)});background-position:{pos}{st}"></div>'
def _bar(i, n, brand=True):
    dots = ''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n)) if n > 1 else ''
    b = f'<div class="brand"><img src="data:image/png;base64,{MASCOT}">memopai.com</div>' if brand else '<span></span>'
    return f'<div class="bar">{b}<div class="dots">{dots}</div></div>'
def _stk(sl):
    return ''.join(f'<div class="stk {c[3] if len(c)>3 else ""}" style="left:{c[1]}%;top:{c[2]}%">{hl(c[0])}</div>' for c in sl.get('stickers', []))
def page_v5(sl, i, n, tall):
    t = sl['type']
    chip = f'<span class="chip">{esc(sl["chip"])}</span><br>' if sl.get('chip') else ''
    if t == 'hero':
        at = sl.get('at', 'top')
        scr = '<div class="scrimT"></div>' if at == 'top' else '<div class="scrimB" style="height:62%"></div>'
        return (f'<div class="s v5">{_ph(sl["img"], sl.get("pos","50% 50%"))}{scr}<div class="scrimB" style="height:22%"></div>'
                f'<div class="vh {"bot" if at=="bottom" else ""}">{chip}<div class="title">{hl(sl["title"])}</div></div>{_stk(sl)}{_bar(i,n)}</div>')
    if t == 'chatcard':
        return (f'<div class="s v5">{_ph(sl["img"], sl.get("pos","50% 50%"), "blur", sl.get("blur"))}<div class="vh">{chip}<div class="title">{hl(sl["title"])}</div></div>'
                f'<div class="card"><div class="hd"><img src="data:image/png;base64,{MASCOT}"><div>Memopai<small>online</small></div></div>'
                f'<div class="bd"><div class="b me">{esc(sl["me"])}<span class="t">✓✓</span></div><div class="b bot">{esc(sl["reply"])}</div>{(f'<div class="when">{esc(sl.get("when","Later"))}</div><div class="ping"><small>⏰ Memopai</small>{esc(sl["ping"])}</div>') if sl.get("ping") else ""}</div></div>{_stk(sl)}{_bar(i,n)}</div>')
    if t == 'duo':
        return (f'<div class="s v5"><div class="half ha">{_ph(sl["img_a"], sl.get("pos_a","50% 50%"))}<div class="lab">{esc(sl.get("la","Without Memopai 😩"))}</div></div>'
                f'<div class="half hb">{_ph(sl["img_b"], sl.get("pos_b","50% 50%"))}<div class="lab">{esc(sl.get("lb","With Memopai 😌"))}</div></div>'
                f'<div class="divl"></div><div class="vs">VS</div>{_stk(sl)}</div>')
    if t == 'comic3':  # 2026-11-30 'explain it like I'm 5': 3 numbered panels = problem -> tell Memopai -> result
        ps = ''
        for k, pn in enumerate(sl['panels']):
            inner = _ph(pn['img'], pn.get('pos', '50% 50%')) if pn.get('img') else ''
            if pn.get('mascot'):
                inner += f'<img src="data:image/png;base64,{MASCOT}" style="position:absolute;left:50%;bottom:24px;width:70%;transform:translateX(-50%);filter:drop-shadow(0 12px 20px rgba(0,0,0,.3))">'
            if pn.get('me'):
                inner += f'<div class="cbub"><div class="b me">{esc(pn["me"])}<span class="t">✓✓</span></div>' + (f'<div class="b bot">{esc(pn["reply"])}</div>' if pn.get('reply') else '') + '</div>'
            ps += f'<div class="pan"><div class="pimg">{inner}</div><div class="cap"><b>{k+1}</b><span>{hl(pn["cap"])}</span></div></div>'
        sub = f'<div class="sub">{hl(sl["sub"])}</div>' if sl.get('sub') else ''
        return f'<div class="s v5 c3"><div class="c3t"><div class="title">{hl(sl["title"])}</div>{sub}</div><div class="pans">{ps}</div>{_bar(i,n)}</div>'
    if t == 'endv':
        ph = _ph(sl['img'], sl.get('pos','50% 50%')) if sl.get('img') else ''
        return (f'<div class="s v5 end">{ph}<div class="endc"><img src="data:image/png;base64,{MASCOT}"><div class="title">{hl(sl["title"])}</div>'
                f'<div class="btn">{esc(sl.get("button","memopai.com"))}</div></div>{_bar(i,n,brand=False)}</div>')
    return None

def page(sl, i, n, tall, theme='classic'):
    v = page_v5(sl, i, n, tall)
    if v is not None: return v
    th = THEMES.get(sl.get('theme', theme), THEMES['classic']); D, L = th
    return _page(sl, i, n, tall, D, L)

def _page(sl, i, n, tall, D, L):
    t = sl['type']; dots = ''.join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(n))
    foot = f'<div class="foot"><span>memopai.com</span><div class="dots">{dots}</div></div>'
    if t == 'cover':
        m = f'<img class="mascot" src="data:image/png;base64,{MASCOT}" style="width:{460 if tall else 440}px;right:{80 if tall else 70}px;bottom:{440 if tall else 60}px;transform:rotate(8deg)">' if sl.get('mascot', True) else ''
        bg = sl.get('bg', D)
        cf = '<div class="foot"><span>memopai.com</span><span></span></div>' if sl.get('foot') else ''
        return f'<div class="s {bg} cover"><div class="pad"><span class="kicker">{esc(sl.get("kicker"))}</span><div class="title">{hl(sl["title"])}</div><div class="sub">{hl(sl.get("sub",""))}</div></div>{m}{cf}</div>'
    if t == 'tip':
        note = f'<div class="note">{hl(sl["note"])}</div>' if sl.get('note') else ''
        return (f'<div class="s {L} tip"><div class="pad"><span class="num">{esc(str(sl["n"]))}</span><div class="title">{hl(sl["title"])}</div>'
                f'<div class="chat"><div class="b me">{esc(sl["me"])}<span class="t">✓✓</span></div>'
                f'<div class="b bot"><div class="who"><img src="data:image/png;base64,{MASCOT}">Memopai</div>{esc(sl["reply"])}</div></div>{note}{_btn(sl)}</div>{foot}</div>')
    if t == 'text':
        body = ''.join(f'<div>{hl(x)}</div>' for x in sl.get('body', []))
        return f'<div class="s {L} text"><div class="pad"><div class="title">{hl(sl["title"])}</div><div class="body">{body}</div></div>{foot}</div>'
    if t == 'cta':
        lines = ''.join(f'<div>{hl(x)}</div>' for x in sl.get('lines', []))
        return (f'<div class="s {D} cta"><div class="pad"><img src="data:image/png;base64,{MASCOT}" style="width:{360 if tall else 300}px;align-self:center;filter:drop-shadow(0 18px 30px rgba(0,0,0,.35))">'
                f'<div class="title">{hl(sl["title"])}</div><div class="lines">{lines}</div><div class="btn">{esc(sl.get("button","memopai.com"))}</div></div>{foot}</div>')
    if t == 'story':
        return (f'<div class="s {D} cta"><div class="pad"><span class="kicker" style="align-self:center">{esc(sl.get("kicker",""))}</span>'
                f'<img src="data:image/png;base64,{MASCOT}" style="width:440px;align-self:center;margin-top:40px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.35))">'
                f'<div class="title" style="font-size:96px;text-align:center;margin-top:40px">{hl(sl["title"])}</div><div class="sub" style="text-align:center">{hl(sl.get("sub",""))}</div>'
                + (f'<div class="btn">{esc(sl["button"])}</div>' if sl.get('button') else '') + '</div></div>')
    if t == 'vs':
        no = ''.join(f'<div>❌ {hl(x)}</div>' for x in sl.get('without', [])); ys = ''.join(f'<div>✅ {hl(x)}</div>' for x in sl.get('with', []))
        return (f'<div class="s {L} vs"><div class="pad"><div class="title">{hl(sl["title"])}</div><div class="cols">'
                f'<div class="col no"><h3>{esc(sl.get("lw","Without Memopai 😩"))}</h3>{no}</div><div class="col yes"><h3>{esc(sl.get("rw","With Memopai 😌"))}</h3>{ys}</div></div>{_btn(sl)}</div>{foot}</div>')  # 2026-11-29: vs takes a button too
    if t == 'countdown':  # 2026-11-30: Story countdown to a real deadline (sl['digits'] = [['13','HRS'],['29','MIN'],...]) + the exact WhatsApp message to send
        dg = '<span class="colon">:</span>'.join(f'<div class="dg"><b>{esc(d)}</b><i>{esc(u)}</i></div>' for d, u in sl.get('digits', []))
        me = f'<div class="me">{esc(sl["me"])}</div>' if sl.get('me') else ''
        return (f'<div class="s {D} cd"><div class="pad"><span class="kicker" style="align-self:center">{esc(sl.get("kicker","Countdown"))}</span><div class="digs">{dg}</div>'
                f'<div class="title">{hl(sl["title"])}</div>{me}<div class="sub" style="text-align:center">{hl(sl.get("sub",""))}</div>{_btn(sl)}</div>{foot}</div>')
    if t == 'fact':
        src = f'<div class="src">Source: {esc(sl["src"])}</div>' if sl.get('src') else ''
        return (f'<div class="s {D} fact"><div class="pad"><span class="kicker">{esc(sl.get("kicker","Fun fact"))}</span><div class="big">{hl(sl["big"])}</div>'
                f'<div class="title">{hl(sl["title"])}</div><div class="sub">{hl(sl.get("sub",""))}</div>{src}{_btn(sl)}</div>{foot}</div>')
    if t == 'quote':
        who = f'<div class="sub">— {esc(sl["who"])}</div>' if sl.get('who') else ''
        return f'<div class="s {D} quote"><div class="pad"><div class="q">{hl(sl["quote"])}</div>{who}<div class="sub">{hl(sl.get("sub",""))}</div>{_btn(sl)}</div>{foot}</div>'
    if t == 'steps':
        st = ''.join(f'<div class="stp"><b>{k+1}</b><span>{hl(x)}</span></div>' for k, x in enumerate(sl.get('steps', [])))
        return f'<div class="s {L} steps"><div class="pad"><span class="kicker">{esc(sl.get("kicker","How it works"))}</span><div class="title" style="margin-top:30px">{hl(sl["title"])}</div>{st}{_btn(sl)}</div>{foot}</div>'
    if t == 'quiz':  # 2026-11-27: Story quiz with the answer revealed (options A/B/C, sl["answer"] = index of the right one)
        op = ''.join(f'<div class="qo{" ok" if k==sl.get("answer") else ""}"><b>{"ABCD"[k]}</b><span>{hl(x)}</span>{"<i>✓</i>" if k==sl.get("answer") else ""}</div>' for k, x in enumerate(sl.get('options', [])))
        return (f'<div class="s {D} quiz"><div class="pad"><span class="kicker">{esc(sl.get("kicker","Quick quiz"))}</span><div class="title">{hl(sl["title"])}</div>{op}'
                f'<div class="sub">{hl(sl.get("sub",""))}</div>{_btn(sl)}</div>{foot}</div>')
    if t == 'thisorthat':  # 2026-11-28: Story 'which one are you?' two option cards, option b = the Memopai way
        return (f'<div class="s {D} tot"><div class="pad"><span class="kicker" style="align-self:center">{esc(sl.get("kicker","This or that?"))}</span><div class="title">{hl(sl["title"])}</div>'
                f'<div class="opt"><b>A</b>{hl(sl["a"])}</div><div class="orx">or</div><div class="opt y"><b>B</b>{hl(sl["b"])}</div>'
                f'<div class="sub" style="text-align:center">{hl(sl.get("sub",""))}</div>{_btn(sl)}</div>{foot}</div>')
    if t == 'timeline':  # 2026-11-28: a week of recurring reminders, rows = [day, text, hot?]
        rows = ''.join(f'<div class="row{" hot" if len(r)>2 and r[2] else ""}"><b>{esc(r[0])}</b><span>{hl(r[1])}</span><i>🔁</i></div>' for r in sl.get('rows', []))
        return (f'<div class="s {L} tl"><div class="pad"><span class="kicker">{esc(sl.get("kicker","On repeat"))}</span><div class="title" style="margin-top:24px">{hl(sl["title"])}</div>{rows}'
                f'<div class="sub">{hl(sl.get("sub",""))}</div>{_btn(sl)}</div>{foot}</div>')
    raise ValueError(t)

def _btn(sl): return f'<div class="btn">{esc(sl["button"])}</div>' if sl.get('button') else ''

def render(deck, out, size):
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    sizes = {'feed': (1080, 1350), 'tall': (1080, 1920)}
    todo = ['feed', 'tall'] if size == 'both' else [size]
    files = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for sz in todo:
            W, H = sizes[sz]; tall = sz == 'tall'
            css = CSS % dict(W=W, H=H, PX=90 if not tall else 96, PT=110 if not tall else 300, PB=150 if not tall else 470,
                             FB=60 if not tall else 330, CT=132 if not tall else 128, CTAM=30 if not tall else 50,
                             VT=80 if not tall else 290, VS=104 if not tall else 112, VB=150 if not tall else 470, BB=50 if not tall else 300,
                             CC=300 if not tall else 640, LT=50 if not tall else 290, LB=50 if not tall else 330, ET=170 if not tall else 420, EM=380 if not tall else 460,
                             C3T=60 if not tall else 270, C3S=76 if not tall else 84, C3P=250 if not tall else 520, C3B=130 if not tall else 440, C3C=150 if not tall else 160)
            pg = b.new_page(viewport={'width': W, 'height': H})
            slides = [s for s in deck['slides'] if (s['type'] != 'story' or tall)]
            for i, sl in enumerate(slides):
                pg.set_content(f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>{page(sl, i, len(slides), tall, deck.get('theme','classic'))}</body></html>')
                pg.wait_for_timeout(150)
                f = out / f'{sz}_{i+1:02d}.png'; pg.screenshot(path=str(f)); files.append(str(f))
        b.close()
    print('\n'.join(files))

if __name__ == '__main__':
    size = 'both'
    if '--size' in sys.argv: size = sys.argv[sys.argv.index('--size') + 1]
    DECKDIR = pathlib.Path(sys.argv[1]).resolve().parent
    render(json.load(open(sys.argv[1])), sys.argv[2], size)
