---
name: memopai-hooks
description: "Hook scanner and rewriter for Memopai reels, posts and Stories. Use it every time a Memopai video hook, first voice line, cover text, label or caption opener is written: it checks the hook against the hooks that actually got the most views on @memopai Instagram, flags generic or weak hooks (✗ / ⚠ / ✓), and hands back 3 rewrites plus the winner."
---

# memopai-hooks: catch weak hooks before they kill the reel

You get a topic or a draft hook. You give back a scan and a better hook. The hook = the first voice line (0.0-1.5 s) + the first-frame picture + the top label + the cover text. All four must say the same thing.

## 1. The proof: our own hooks, ranked by real Instagram views (Buffer, Nov 28-30 2026)
These are the account's "hooks that booked the most calls". Copy the PATTERN, never the exact words (they're used).

| Views | Avg watch | Hook (first line) | Why it worked |
|---|---|---|---|
| 1,576 | 11.8 s | "Mum... where is everybody?" (12 plates, one guest: the dog) | kid's line + a picture that is a joke in 0.5 s |
| 1,484 | 18.0 s | 14 years of forgotten anniversaries. He came home with flowers... his wife called the police. | absurd-authority claim, deadpan, twist in the first sentence |
| 1,436 | 16.4 s | "Mum! Lily's here for the sleepover!" (mum in a face mask + cucumber) | kid's line + the PARENT is the sight gag |
| 1,335 | 12.4 s | Christmas Eve. Grandpa on video call: "So... did the parcel get lost?" | date + loved one's line + stake everyone feels |
| 1,305 | 18.7 s | He forgot his court date. Seven times. So the court came to his living room. | literal-logic escalation, one clause per beat |
| 1,273 + 1,249 | 15.1 s | "Dad! The Wi-Fi's dead... did you forget to pay it?" | kid's line + an everyday disaster with a cause |
| 1,272 | 10.5 s | "Dad... the neighbour wants her ladder back. Since August!" | kid's line + the time stamp is the joke |
| 1,218 | 11.8 s | "Mum! My headphones are half price... but only today!" | kid's line + a real deadline today |
| 1,213 | 13.5 s | "Mum! I'm the only one not in a Christmas jumper!" | kid's line + school + a picture of the consequence |
| 1,197 | 10.7 s | "Mum... why is the cat covered in sticky notes?" | kid's question + an absurd picture of a full head |

**Losers (same period, settled):** "Mate... that's your third dead plant this year." 188 / 5.1 s (adult flatmate line) · "Wait... it's Sara's birthday TODAY?" 205 / 6.0 s (adult, office, no picture gag) · "Dad... that's six Saturdays. You owe me twelve euros." 134 (an invoice the viewer must decode) · "Dad... why is your arm a to-do list?" 296 (opens on a LIST) · "Love... which floor did we park on?" 547 (older couple, adult line) · "Mum... why are the birds staring at us?" 320 (cute, no stake). Same-day reels under ~300 may still climb for 24 h: re-check before calling them losers.

## 2. The rules the numbers gave us
1. **A kid's quoted line to a parent at 0.05 s** ("Mum! ..." / "Dad! ...") beats every other opener: 900-1,600 views vs 130-550 for adult lines (partner "Babe...", flatmate "Mate...", couple "Love...").
2. **The first frame is a joke with the sound off** in 0.5 s: the consequence in a picture (12 empty plates, belly out of a tiny coat, mum in a face mask at the door, a red EXPIRED reader).
3. **Present tense, one thing.** No flash-forward the viewer has to decode (Advent "Dec 20" 136 at first), no list (arm list 296), no invoice maths.
4. **A stake with a clock:** "only today", "since August", "an HOUR", "at four", "tomorrow 07:40". Exact times and numbers make it real.
5. **The forgotten thing is everyday and universal** (school letter, bill, appointment, a promise to a kid), never niche.
6. **IN THIS TOWN exception (owner, 2026-12-03 22:30):** the narrator's "In this town, when you forget something, <rule>." comes FIRST, over a top-down drone shot of the town where the rule happens below; the kid line comes second. Scan it as ✓ speaker.
7. **POLICEMAN exception:** a deadpan absurd claim in the third person ("He forgot X. So Y came to him.") works as well as the kid line.
8. **Claim, not question to the viewer.** "Your bus pass ran out" > "Do you forget things?" A kid's question inside the story is fine.
9. **Max ~12 words spoken, max ~6 words on the cover**, one emoji on the label.

## 3. The scan (run it, print it like this)
```
$ hooks scan "<draft hook>"
Analyzing the hook...
✓/✗ Speaker      kid -> parent? (adult line = ✗, narrator claim = ⚠ unless POLICEMAN)
✓/✗ Picture      can a muted viewer get the joke from frame 1 in 0.5 s? name the picture
✓/✗ Tension      a stake + a clock in the first 3 s?
✓/✗ One thing    exactly one forgotten thing, present tense, no decoding?
✓/✗ That's me    would most parents/adults say "that happened to me this month"?
✓/✗ Memopai fit  is the problem forgetting/reminding, so Memopai can fix it by s 6-8?
✓/✗ Fresh        premise, object and punchline not in daily/topics_log.md?
✓/✗ Match        voice line = cover = label = first picture?
-> N weak spots. rewriting...
```
Then write **3 rewrites** (each: spoken line, first-frame picture in one line, label, 2-line cover ALL CAPS) and pick the winner with one sentence why. Score each 1-10; publish only a hook that scores 8+ on the scan (no ✗).

## 4. Hook patterns that fit Memopai (fill with a fresh situation)
- "Mum! <the consequence happening right now>... <the time stamp that makes it worse>!"
- "Dad... <absurd thing in the picture>. Since <long time ago>!"
- "<Name> is here for <the thing you said yes to>!" + YOU looks absurd (parent as the gag)
- "He forgot <X>. <N> times. So <X> came to him." (POLICEMAN)
- "<Date>. <loved one>: '<the question that reveals you forgot>'" (date-aware reminder slots)
- Remind-someone-else: "Mum! Grandad's at the station... nobody picked him up!" -> fix = Memopai reminds HIM/THEM, they tap Accept once.

## 5. Never
Generic openers ("Hey guys", "Today I'm sharing", "Here are 5 tips", "Do you ever forget things?"), "free", clickbait the video doesn't pay off, jokes about race, religion, nationality, gender or disability, real people's names or likenesses.
