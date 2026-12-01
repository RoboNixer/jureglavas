---
name: memopai-script
description: "Structure auditor for Memopai reel scripts (script.py S lists, voice lines + shot plan). Use it on every Memopai script before building: it checks the five parts HOOK -> PROBLEM -> MEMOPAI (the 3 steps) -> PROOF/RESULT -> CTA, the length and word budget per series, honesty about features, the 5-year-old test, and prints an audit with fixes so the reel stops rambling and gets sent, commented and tried."
---

# memopai-script: audit the reel's structure

Input: the script (voice lines with tags, speakers, pauses) + the shot plan (one line per shot: picture, camera move, text element). Output: the audit below, then the fixed script. Fix everything marked ✗ or ⚠ before building.

## 1. The five parts (every series; POLICEMAN and FUN FACT wrap them in their own format)
| Part | Time | Job | Must contain |
|---|---|---|---|
| **HOOK** | 0-1.5 s | stop the scroll | passes `memopai-hooks` (kid's line or deadpan claim + a picture that's a joke muted) |
| **PROBLEM** | 1.5-7 s | make it hurt, make it "me" | the stake + the clock, ONE moment, the feeling (guilt, panic, her face), the lie we tell ourselves ("I'll remember") said word for word; a pattern-interrupt at ~3 s (stamp, whip pan, sound gag) |
| **MEMOPAI** | by 6-8 s, 6+ s on screen | the way out, explained to a 5-year-old | first mention says what it is in 4-6 words ("Memopai, a reminder friend in your WhatsApp"); the 3 steps on screen with `steps3()`: (1) the EXACT message, ≤12 words, readable 2.5 s, (2) the reminder ARRIVES at the right moment (mascot avatar, "Memopai"), (3) the person does the thing |
| **PROOF / RESULT** | last ~5 s | the fixed life | the payoff reverses frame 1 (same framing, now sorted = seamless loop); one stand-alone joke line; for recurring reminders show "next month/week, again" |
| **CTA** | final ~3 s | ask for the action | last voice line tagged `cta`, narrator, echoes the story ("New month tomorrow? Just text Memo Pie on WhatsApp."), `endcard()`, `chime()` |

## 2. Budgets
- Words: story 45-60 (REMINDER slots 30-45), max 8 voice lines, max 2 speakers (narrator `N` woman + one: `K` kid / `M` man / `B` older man). Write "Memopai" and digit times ("9:00") directly: Voice v5 (voice5.py) pronounces them from its dictionary/normaliser; captions show the text as written. Voice v5 adds ~0.12-0.24 s breath between sentences, so budget about 8% more time per line than before.
- Length: STORY/HALF/LIFE 20-26 s + end card; REMINDER OF THE DAY / TOMORROW 10-20 s + end card; POLICEMAN 30-35 s; FUN FACT 22-28 s. `vo_core.py` prints TOTAL: cut lines, never speed her up.
- Shots: ≤8, each ≥2.5 s, each with a real camera move and a moving character; one text element at a time besides captions (label OR notif OR kinWord OR steps3).
- Cause and effect: every beat starts with "so" or "but" in spirit, never "and then".

## 3. Honesty checks (any ✗ = rewrite)
- Only real features: WhatsApp contact, text or voice note in plain words, one-off or recurring (daily / weekly / weekdays / monthly) reminders, snooze (back in 10 min), reminding other people (they tap Accept once, up to 10), 24/7 even with the phone off, EN/HR/BS/SR.
- Memopai reminds; the PERSON does the task (it never pays, books, buys or tops up anything; show the person switching to the other app).
- Paid product: never "free". No invented testimonials, stats or guarantees. Facts verified on 2+ sources.
- Fit test: take Memopai out and the story must fall apart.

## 4. The audit (print it like this)
```
// script-audit · <slug>/script.py
// 5 parts · 1 auditor
✓/⚠/✗ HOOK      <passes memopai-hooks? quote line 1>
✓/⚠/✗ PROBLEM   <stake + clock + the lie quoted? pattern-interrupt at ~3 s?>
✓/⚠/✗ MEMOPAI   <on screen by Xs? what-it-is line? exact message ≤12 words? 3 steps shown?>
✓/⚠/✗ PROOF     <reverses frame 1? joke line? recurring shown?>
✓/⚠/✗ CTA       <last line tagged cta, echoes story, end card?>
✓/⚠/✗ BUDGET    <words N / lines N / TOTAL s / shots N>
✓/⚠/✗ HONEST    <features real, person does the task, no "free">
✓/⚠/✗ 5-YO TEST "Explain Memopai to a 5-year-old using only what you saw": <answer>
-> <N> fixes applied. ready to record.
```
Then the fixed `S=[...]` list. After the audit, still run the fresh-subagent gate (RUNBOOK 0e/0h.5) with the script only: the audit is my check, the gate is a stranger's.

## 5. Common failures we've shipped before (don't repeat)
- A problem with no answer on the same frame/slide ("Still in your cart?" alone).
- The viewer has to decode the setup (flash-forward dates, invoices, insider objects).
- A list of chores read aloud instead of one moment.
- Memopai only at second 12+, or shown without the exact message.
- The end is a joke about someone else instead of the viewer's life sorted.
