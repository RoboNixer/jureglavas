# Croatian Memopai reels = FILM STYLE (owner, 2026-12-29: "all videos should be in this profesional style", then asked for the Croatian schedule too)
Look, build steps, render budget and story rules: `pipeline/film/README.md` (read it first; model film `pipeline/film/cake/mums_birthday_cake.mp4`). This file holds what is different in Croatian. Low-poly 3D, box-head characters and cartoons are retired here too. Never published by a run: Jure posts by hand.

## Setup and voice
`bash pipeline/hr/setup.sh` (must end with HR_SETUP_OK). Narration = `pipeline/film/narr.py` with `LANG='hr'; VOICE=None` in script.py (read NARRATION in the film README: a lively talk, connected sentences, almost no gaps). `python3 pipeline/hr/vo_hr.py <projdir>` runs the same thing. Example of the tone: "Znaš što je moja mama napravila prošle godine? Sama si je ispekla rođendansku tortu! Sama sebi!"
- Narrator = the YOUNGER man, speaker 5, on every reel (owner's choice 2026-12-29 03:45; replaces speaker 6, also where a task prompt still says 6). Other men 9 (calm, deep), 6 (low); kid 0; woman 2.
- vo_hr.py makes up to 9 takes per line and keeps the one the checker hears best. A line with wer above 0.2 that is not just the brand name gets REWORDED and recorded again (very short lines and long compound words fail most). 'Memopaj' and 'Votsapu' heard slightly differently is fine.
- Language must be set with the whole dict `g.extra={'lang':'hr'}` (the script does and asserts it); otherwise Croatian comes out with an American r, which the owner rejected.
- Speed and melody come from the mood of each part (hook, tell, low, up). No whisper, no pitch shifting, no reverb on the narration.

## Language
- Standard Croatian, "ti", warm, short sentences a person would say. Understandable in Bosnia and Serbia: numeric dates and weekdays ("u petak, 18. 12."), never Croatian month names; no prices; prefer "telefon", "poruka", "podsjeti me"; avoid "tjedan". At most one of the day's five reels may depend on a Croatia-only date; mark it HR in the log.
- Always written "Memopai", never declined ("pronašli su Memopai"). Never "besplatno". Memopai only reminds; the person does the task. Real features only: text or voice note in WhatsApp, recurring reminders, snooze, reminding other people who tap "Prihvati" once, 24/7, HR/BS/SR/EN.
- Brand lines: "Memopai. Tvoj podsjetnik u WhatsAppu." / "Zapisano! ✅ Danas u 20:00" / "Pitat ću Ivana i Lanu da prihvate." / "U 20:00 stigne poruka." CTA: "Samo pošalji poruku. Memopai, na WhatsAppu."
- EVERY word on screen is Croatian: captions, chips (PROŠLE GODINE / OVE GODINE), signs, name cards, chat, notifications (`ui.html`), textures (`tex2.py`), end card. Check č ć š ž đ in the stills.

## The five reels as films
1 PODSJETNIK DANA (~07:30) 15-20 s, one dated reminder shown with one object. 2 U OVOM GRADU (~12:00) 30-40 s: a realistic MINIATURE TOWN at dusk; when someone forgets, something absurd happens to their house or thing (never to a doll-like person); two neighbours, one authority as running gag, Memopai, the owner's "Hus! Hus! Hus!" chant beat twice, all back to normal except the authority. 3 ROTATING (~16:00): Mon/Thu POLICAJAC (deadpan evidence-room comedy told with objects), Tue/Fri POLA-POLA (same place BEZ and S Memopai), Wed ŠTO JE MEMOPAI, Sat/Sun ZANIMLJIVOST (verified on 2+ sources). 4 PRIČA (~18:00) an emotional or funny family story. 5 ZA SUTRA (~20:00) what to set tonight.
A Croatian version of one of our English films is allowed once per film (re-render the shots with text, new names, new voice); never more than one of the five on a day. First candidate: `pipeline/film/cake` = "Mama je sama ispekla svoju rođendansku tortu."
