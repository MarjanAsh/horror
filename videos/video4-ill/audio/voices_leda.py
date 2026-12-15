"""Part 2: builds the voice lines from one Gemini "Leda" take (audio/voice_src, raw take in raw/).

Per line:
  1. pauses longer than MAXGAP inside the line are shortened to KEEPGAP, with crossfades
     (hard cuts were one source of clicks);
  2. one pitch correction where a take came out higher or lower than the rest (PITCH table:
     each line's median pitch is brought to TARGET Hz, formants kept so the voice stays the same);
  3. the same speed-up for every narrator line (TEMPO) with Rubber Band, high quality,
     instead of ffmpeg atempo;
  4. trim, 8 ms fades, one loudness (-19 LUFS; ghost -21 LUFS).
Then each processed line is transcribed with faster-whisper (word timestamps) and lined up with
the script words, giving words.json for the caption sync. Also writes timing.json.
Usage: python3 audio/voices_leda.py
"""
import json, os, re, subprocess, difflib
import numpy as np, parselmouth

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "voice_src")
GHOST = {17}   # the call on the phone: soft echo
NLINES = len(json.load(open(os.path.join(ROOT, "lines.json"))))
SR = 48000
TEMPO = 1.0
TARGET = 182.0
PITCH = {}   # measured median pitch (Hz) of any take that needs correcting (none in the whisper take)
SHORTEN = False   # the whisper take is already at a natural pace; keep its pauses
MAXGAP, KEEPGAP, XF = 0.36, 0.26, 0.02
LEAD, TAIL = 0.04, 0.12

def decode(path, sr=SR):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"])
    return np.frombuffer(raw, np.float32).copy()

def ff(x, af):
    p = "/tmp/_v_in.f32"; x.astype(np.float32).tofile(p)
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p,
                                   "-af", af, "-f", "f32le", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

def lufs(x):
    p = "/tmp/_v_l.f32"; x.astype(np.float32).tofile(p)
    e = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])

def envelope_db(x):
    w = int(.02 * SR)
    e = np.sqrt(np.convolve(x * x, np.ones(w) / w, mode="same") + 1e-12)
    return 20 * np.log10(e)

def shorten_pauses(x):
    db = envelope_db(x)
    quiet = db < max(-50.0, db.max() - 38.0)
    out, i, n = [], 0, len(x)
    runs, s = [], None
    for k in range(n):
        if quiet[k] and s is None: s = k
        if not quiet[k] and s is not None:
            if (k - s) / SR > MAXGAP and s > 0: runs.append((s, k))
            s = None
    xf = int(XF * SR)
    for s, e in runs:
        keep = int(KEEPGAP * SR)
        a = s + keep // 2; b = e - keep // 2           # drop the middle of the pause
        seg = x[i:a].copy()
        if out and len(seg) > xf:                      # crossfade into the previous piece
            prev = out[-1]
            fade = np.linspace(0, 1, xf)
            prev[-xf:] = prev[-xf:] * (1 - fade) + seg[:xf] * fade
            seg = seg[xf:]
        out.append(seg); i = b
    seg = x[i:].copy()
    if out and len(seg) > xf:
        fade = np.linspace(0, 1, xf); out[-1][-xf:] = out[-1][-xf:] * (1 - fade) + seg[:xf] * fade; seg = seg[xf:]
    out.append(seg)
    return np.concatenate(out)

def edges(x):
    db = envelope_db(x)
    idx = np.where(db > max(-50.0, db.max() - 38.0))[0]
    return idx[0] / SR, idx[-1] / SR

def median_f0(x):
    s = parselmouth.Sound(x.astype(np.float64), SR)
    f0 = s.to_pitch_ac(time_step=.01, pitch_floor=60, pitch_ceiling=500).selected_array["frequency"]
    v = f0[f0 > 0]
    return float(np.median(v)) if len(v) else 0.0, float((f0 > 0).mean())

# ---------- audio ----------
timing = []
os.makedirs(os.path.join(HERE, "voice"), exist_ok=True)
for i in range(NLINES):
    x = decode(os.path.join(SRC, f"l{i:02d}.wav"))
    if i in GHOST:                               # the call: a soft echo, nothing else
        # the "bhaari awaaz" on the phone: about 4 semitones down with deeper formants, then a soft echo
        y = ff(x, "rubberband=pitch=0.78:formant=shifted:pitchq=quality,apad=pad_dur=0.5,aecho=0.8:0.6:90|180:0.25|0.12")
    else:
        y = shorten_pauses(x) if SHORTEN else x
        r = TARGET / PITCH[i] if i in PITCH else 1.0
        if TEMPO != 1.0 or r != 1.0:
            y = ff(y, f"rubberband=tempo={TEMPO}:pitch={r:.4f}:formant=preserved:pitchq=quality:transients=smooth:detector=soft")
    a, b = edges(y)
    a = max(0, a - LEAD); b = min(len(y) / SR, b + TAIL)
    y = y[int(a * SR):int(b * SR)]
    n = int(.008 * SR); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    y *= 10 ** (((-21.0 if i in GHOST else -19.0) - lufs(y)) / 20)
    pk = np.abs(y).max()
    if pk > 0.89: y *= 0.89 / pk
    out = os.path.join(HERE, "voice", f"l{i:02d}.wav")
    p = "/tmp/_v_o.f32"; y.astype(np.float32).tofile(p)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p, "-c:a", "pcm_s16le", out], check=True)
    timing.append(round(len(y) / SR, 3))
    f0, vf = median_f0(y)
    print(f"l{i:02d} {timing[-1]:6.2f}s  pitch {f0:5.0f} Hz  voiced {vf:4.0%}")
json.dump(timing, open(os.path.join(ROOT, "timing.json"), "w"))
print("total", round(sum(timing), 2))

# ---------- word timings ----------
from faster_whisper import WhisperModel
PUNCT = r"[\.\u06D4\u060C\u061F\?!,…\"'“”]"
lines = json.load(open(os.path.join(ROOT, "lines.json")))
model = WhisperModel("small", device="cpu", compute_type="int8")
NORM = str.maketrans({"ي": "ی", "ك": "ک", "ه": "ہ", "ۃ": "ہ", "أ": "ا", "إ": "ا", "آ": "ا", "ئ": "ی", "ے": "ی", "ھ": "ہ"})
def norm(t):
    t = re.sub(r"[\u064B-\u065F\u0670]", "", t)           # drop diacritics
    return re.sub(r"[^\w]", "", t.translate(NORM))
words = []
for i, (ur, _) in enumerate(lines):
    ref = [w for w in (re.sub(PUNCT, " ", ur)).split() if norm(w)]
    wav = os.path.join(HERE, "voice", f"l{i:02d}.wav")
    rs, rpos = "", []
    for w in ref: rpos.append(len(rs)); rs += norm(w)
    def align(hyp):
        # character-level alignment of script words to recognised words
        hs, htime = "", []
        for w, s, e in hyp:
            t = norm(w)
            for k in range(len(t)): htime.append(s + (e - s) * k / max(1, len(t)))
            hs += t
        cm = {}
        for a, b, size in difflib.SequenceMatcher(None, rs, hs, autojunk=False).get_matching_blocks():
            for k in range(size): cm[a + k] = htime[b + k]
        return cm
    audio16 = decode(wav, 16000)
    best = None
    for kw in ({"initial_prompt": ur}, {}):           # with and without the script as a hint; keep the better match
        segs, _ = model.transcribe(audio16, language="ur", word_timestamps=True, beam_size=5, **kw)
        cm = align([(w.word.strip(), w.start, w.end) for s in segs for w in s.words if norm(w.word)])
        if best is None or len(cm) > len(best): best = cm
    cmap = best
    starts = []
    for wi, p in enumerate(rpos):
        end = rpos[wi + 1] if wi + 1 < len(rpos) else len(rs)
        hit = [cmap[c] for c in range(p, end) if c in cmap]
        starts.append(hit[0] if hit else None)
    # fill words whisper missed by interpolating between neighbours
    known = [k for k, s in enumerate(starts) if s is not None]
    dur = timing[i]
    for k in range(len(starts)):
        if starts[k] is None:
            lo = max([j for j in known if j < k], default=None); hi = min([j for j in known if j > k], default=None)
            t0 = starts[lo] if lo is not None else LEAD; t1 = starts[hi] if hi is not None else dur - TAIL
            k0 = lo if lo is not None else -1; k1 = hi if hi is not None else len(starts)
            starts[k] = t0 + (t1 - t0) * (k - k0) / (k1 - k0)
    for k in range(1, len(starts)):                      # keep order
        starts[k] = max(starts[k], starts[k - 1] + .05)
    row = [[w, round(s, 3), round((starts[k + 1] if k + 1 < len(starts) else dur - TAIL), 3)] for k, (w, s) in enumerate(zip(ref, starts))]
    words.append(row)
    miss = sum(1 for k in range(len(ref)) if not any(c in cmap for c in range(rpos[k], rpos[k + 1] if k + 1 < len(rpos) else len(rs))))
    print(f"l{i:02d} words {len(ref)}  matched {len(ref) - miss}")
json.dump(words, open(os.path.join(ROOT, "words.json"), "w"), ensure_ascii=False, indent=0)
