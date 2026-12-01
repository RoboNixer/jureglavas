# voice5.py — Voice v5 (owner 2026-12-01: "better voice, more human, better pronunciation, not monotone")
# Used by vo_core.py (V5=1 by default; set V5=0 in script.py for the old v4 path).
#  1. say():      text normaliser so numbers/times are spoken like a person ("9:00" -> "nine o'clock", "21:30" -> "nine thirty p.m.",
#                 "5 Dec" -> "December fifth", "€12" -> "12 euros"). Scripts may now write digits; captions keep the digits.
#  2. PRON:       pronunciation dictionary applied at PHONEME level (Kokoro is_phonemes). "Memopai" is said MEH-mo-pie as ONE word,
#                 so scripts can write "Memopai" directly ("Memo Pie" still works). Add words per script with PRONX={'word':'ipa'}.
#  3. sentences:  each sentence is synthesised on its own (fresh intonation start), short punchy sentences a touch slower, long ones a
#                 touch quicker, and real breath pauses between them (… 0.34 s, ? 0.24 s, . / ! 0.2 s).
#  4. register:   the old narrator sat on ONE note for the whole video (line medians within 0.7 semitones = the "monotone" feeling).
#                 Each narrator line now gets its own register (hook up, question up, payoff down, CTA steady) and a slightly wider
#                 melody, done with Praat PSOLA (parselmouth), which keeps the voice's timbre (unlike the retired WORLD vocoder, which
#                 sounded buzzy). Override per line in script.py with REG={'tag':+1.5,...} (semitones); RANGE=1.0 turns the melody widening off.
import re, numpy as np

PRON = {
    'memopai': 'mˈɛmoʊpˌaɪ', 'memo pie': 'mˈɛmoʊpˌaɪ', "memopai's": 'mˈɛmoʊpˌaɪz',
    'whatsapp': 'wˈʌtsˌæp',
    'djed': 'dʒˈɛd', 'baka': 'bˈɑːkə', 'deda': 'dˈɛdə', 'nona': 'nˈoʊnə',
}
_N = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
_T = {2: 'twenty', 3: 'thirty', 4: 'forty', 5: 'fifty'}
_ORD = {1: 'first', 2: 'second', 3: 'third', 5: 'fifth', 8: 'eighth', 9: 'ninth', 12: 'twelfth', 20: 'twentieth', 30: 'thirtieth'}
_MON = dict(jan='January', feb='February', mar='March', apr='April', may='May', jun='June', jul='July', aug='August',
            sep='September', sept='September', oct='October', nov='November', dec='December')

def w(n):
    if n < 20: return _N[n]
    t, u = divmod(n, 10); return _T.get(t, str(n)) + ('-' + _N[u] if u else '')
def ordw(n):
    if n in _ORD: return _ORD[n]
    if n < 20: return w(n) + 'th'
    t, u = divmod(n, 10)
    return (_T[t] + '-' + ordw(u)) if u else _T[t][:-1] + 'ieth'

def say(s):
    def tm(m):
        h, mi = int(m.group(1)), int(m.group(2)); h12 = h % 12 or 12
        sfx = ' PM' if h >= 13 else ''
        if mi == 0: return f"{w(h12)} o'clock" if not sfx else f"{w(h12)}{sfx}"
        return f"{w(h12)} {('oh ' + w(mi)) if mi < 10 else w(mi)}{sfx}"
    s = re.sub(r'\b(\d{1,2}):(\d{2})\b', tm, s)
    s = re.sub(r'\b(\d{1,2})\.?\s(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sept?|Oct|Nov|Dec)[a-z]*\b',
               lambda m: f"{_MON[m.group(2).lower()]} {ordw(int(m.group(1)))}", s)
    s = re.sub(r'[€]\s?(\d+)', r'\1 euros', s); s = re.sub(r'[£]\s?(\d+)', r'\1 pounds', s); s = re.sub(r'\$\s?(\d+)', r'\1 dollars', s)
    s = s.replace('&', ' and ').replace('...', '…')
    s = re.sub(r'[\U0001F300-\U0001FAFF☀-➿️]', '', s)   # never read emoji
    return re.sub(r'\s+', ' ', s).strip()

def phonemes(K, text, lang, pron):
    keys = sorted(pron, key=len, reverse=True)
    if not keys: return K.tokenizer.phonemize(text, lang)
    rx = re.compile(r'\b(' + '|'.join(re.escape(k) for k in keys) + r')\b', re.I)
    out, i = [], 0
    for m in rx.finditer(text):
        if m.start() > i: out.append(K.tokenizer.phonemize(text[i:m.start()], lang))
        out.append(pron[m.group(1).lower()]); i = m.end()
    if i < len(text): out.append(K.tokenizer.phonemize(text[i:], lang))
    res = ''
    for p in (p.strip() for p in out):
        if not p: continue
        res += (p if (not res or p[0] in '.,!?;:…') else ' ' + p)
    return res

def sentences(s):
    return [p for p in re.split(r'(?<=[.!?…])\s+', s) if p.strip()]

def render(K, text, voice, speed, lang, pron, SR, trim):
    parts = []
    for p in sentences(say(text)):
        n = len(p.split()); f = 0.95 if n <= 3 else (1.0 if n <= 7 else 1.04)
        a, _ = K.create(phonemes(K, p, lang, pron), voice=voice, speed=min(speed * f, 1.2), lang=lang, is_phonemes=True)
        a = trim(a); parts.append(a)
        gap = 0.24 if p.endswith('…') else (0.18 if p.endswith('?') else 0.12)
        parts.append(np.zeros(int(gap * SR), dtype=a.dtype))
    return np.concatenate(parts[:-1]) if len(parts) > 1 else parts[0]

def psola(a, SR, st=0.0, k=1.0):
    """Shift a line's register by st semitones and widen its melody by k around its median, with Praat PSOLA (keeps timbre)."""
    if abs(st) < 0.05 and abs(k - 1) < 0.01: return a
    try:
        import parselmouth; from parselmouth.praat import call
    except Exception:
        print('parselmouth missing: pip install praat-parselmouth --break-system-packages'); return a
    snd = parselmouth.Sound(a.astype(np.float64), SR)
    man = call(snd, 'To Manipulation', 0.01, 75, 600); pt = call(man, 'Extract pitch tier')
    n = int(call(pt, 'Get number of points'))
    if n < 3: return a
    ts = [call(pt, 'Get time from index', i) for i in range(1, n + 1)]; fs = np.array([call(pt, 'Get value at index', i) for i in range(1, n + 1)])
    med = np.median(fs); nf = med * (fs / med) ** k * 2 ** (st / 12)
    pt2 = call('Create PitchTier', 'v5', snd.xmin, snd.xmax)
    for t_, f_ in zip(ts, np.clip(nf, 80, 520)): call(pt2, 'Add point', t_, float(f_))
    call([man, pt2], 'Replace pitch tier')
    y = call(man, 'Get resynthesis (overlap-add)').values[0]
    y = y[:len(a)] if len(y) >= len(a) else np.pad(y, (0, len(a) - len(y)))
    return y.astype(a.dtype)

def register(i, n, text, tag, mod, REG):
    """Default narrator register per line (semitones): a spoken arc instead of one note."""
    if tag in REG: return REG[tag]
    if mod == 's': return 2.4
    if mod == 'w': return -2.2
    if tag == 'cta': return 0.3
    if i == 0: return 1.8
    if text.rstrip().endswith('?') or '?' in text[:40]: return 1.5
    return [0.8, -1.2, 0.4, -0.8, 1.2, -1.4][i % 6]
