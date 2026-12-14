"""Turns the edge-tts output (lNN.mp3 + lNN.json word timings) into the project's voice lines.

Every narrator line gets the same treatment and nothing that changes pitch or speed:
cut the silence before the first word / after the last word, convert to 48 kHz mono and set
one fixed loudness. The ghost line (l07) gets a soft echo.

Writes audio/voice/lNN.wav, timing.json (seconds per line) and words.json
(per line: [[word, start, end], ...] in seconds, measured from the start of the trimmed wav).
Usage: python3 audio/voices.py <folder with lNN.mp3 and lNN.json>
"""
import json, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = sys.argv[1]
SR = 48000
LEAD, TAIL = 0.04, 0.12      # silence kept before the first word and after the last

def decode(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

def lufs(x):
    p = "/tmp/_l.f32"
    x.astype(np.float32).tofile(p)
    e = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])

def edges(x, thr=0.012):
    a = np.abs(x)
    win = int(.01 * SR)
    env = np.convolve(a, np.ones(win) / win, mode="same")
    idx = np.where(env > thr)[0]
    return idx[0] / SR, idx[-1] / SR

def load_words(path):
    """edge-tts WordBoundary events -> [[text, start, end]] in seconds"""
    d = json.load(open(path))
    if isinstance(d, dict):
        d = d.get("words") or d.get("boundaries") or d.get("events") or list(d.values())[0]
    out = []
    for w in d:
        if w.get("type", "WordBoundary") != "WordBoundary":
            continue
        off, dur = float(w["offset"]), float(w["duration"])
        if off > 1000:                     # 100-ns ticks -> seconds
            off, dur = off / 1e7, dur / 1e7
        out.append([w["text"], off, off + dur])
    return out

timing, words = [], []
os.makedirs(os.path.join(HERE, "voice"), exist_ok=True)
for i in range(16):
    x = decode(os.path.join(SRC, f"l{i:02d}.mp3"))
    ws = load_words(os.path.join(SRC, f"l{i:02d}.json"))
    a, b = edges(x)
    if ws:
        a = min(a, ws[0][1]); b = max(b, ws[-1][2])
    a = max(0, a - LEAD); b = min(len(x) / SR, b + TAIL)
    y = x[int(a * SR):int(b * SR)]
    if i == 7:   # ghost: soft echo, a little darker
        p = "/tmp/_g.f32"; y.astype(np.float32).tofile(p)
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p, "-af",
                                       "apad=pad_dur=0.6,aecho=0.8:0.6:90|180:0.25|0.12,lowpass=f=3800",
                                       "-f", "f32le", "-"])
        y = np.frombuffer(raw, np.float32).copy()
    n = int(.008 * SR)                        # 8 ms fades so the cut points never click
    y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n)
    target = -21.0 if i == 7 else -19.0
    y *= 10 ** ((target - lufs(y)) / 20)
    out = os.path.join(HERE, "voice", f"l{i:02d}.wav")
    p = "/tmp/_o.f32"; y.astype(np.float32).tofile(p)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", p, "-c:a", "pcm_s16le", out], check=True)
    timing.append(round(len(y) / SR, 3))
    words.append([[t, round(s - a, 3), round(e - a, 3)] for t, s, e in ws])
    print(i, timing[-1], len(ws), "words")
json.dump(timing, open(os.path.join(ROOT, "timing.json"), "w"))
json.dump(words, open(os.path.join(ROOT, "words.json"), "w"), ensure_ascii=False, indent=0)
print("total", round(sum(timing), 2))
