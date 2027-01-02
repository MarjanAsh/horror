"""Mixes voice lines + synthesized ambience/SFX into assets/audio/mix.wav, timed by schedule.json.
Voice lines (trimmed) live in audio/voice/lNN.wav (48 kHz mono)."""
import json, os, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
sch = json.load(open(os.path.join(ROOT, "schedule.json")))
start, END = sch["start"], sch["end"]
N = int(END * SR)
rng = np.random.default_rng(13)

def load(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

def add(buf, x, t, g=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += g * x

def env(n, a=.01, r=.3):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e

def lowpass(x, k):
    return np.convolve(x, np.ones(k) / k, mode="same")

# --- voice -------------------------------------------------------------------
voice = np.zeros(N)
for i, t in enumerate(start):
    add(voice, load(os.path.join(HERE, "voice", f"l{i:02d}.wav")), t)

# --- light room tone (comedy: no drones) -----------------------------------------
tt = np.arange(N) / SR
amb = lowpass(rng.standard_normal(N), 60) * .02 * np.minimum(1, tt / 1.0) * np.minimum(1, (END - tt) / 1.0)

def whoosh(t0, d=.4, g=.3):
    n = int(d * SR); x = np.arange(n) / SR
    w = lowpass(rng.standard_normal(n), 12) * np.sin(np.pi * x / d) ** 2
    add(sfx, w, t0 - d * .6, g)

def ding(t0, g=.5):
    n = int(1.4 * SR); x = np.arange(n) / SR
    y = (np.sin(2 * np.pi * 1318 * x) + .5 * np.sin(2 * np.pi * 1976 * x) + .25 * np.sin(2 * np.pi * 2637 * x)) * np.exp(-x * 3.5)
    add(sfx, y * env(n, .003, .3), t0, g)

def boing(t0, g=.5):
    n = int(.55 * SR); x = np.arange(n) / SR
    f = 180 + 260 * np.exp(-x * 6) * (1 + .3 * np.sin(2 * np.pi * 14 * x))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 4)
    add(sfx, y * env(n, .005, .15), t0, g)

def tick(t0, g=.35):
    n = int(.05 * SR); x = np.arange(n) / SR
    add(sfx, np.sin(2 * np.pi * 2200 * x) * np.exp(-x * 120), t0, g)


def thunder(t0, g=.7):
    n = int(3.2 * SR); x = np.arange(n) / SR
    crack = rng.standard_normal(n) * np.exp(-x * 9)
    roll = lowpass(rng.standard_normal(n), 220) * 6 * np.exp(-x * 1.1) * (1 + .5 * np.sin(2 * np.pi * 1.7 * x))
    add(sfx, (lowpass(crack, 4) * .6 + roll) * env(n, .004, .8), t0, g)

def rumble(t0, d=3.2, g=.8):
    n = int(d * SR); x = np.arange(n) / SR
    y = lowpass(rng.standard_normal(n), 400) * 9 * (1 + .6 * np.sin(2 * np.pi * 7 * x)) * np.sin(np.pi * x / d) ** .5
    add(sfx, y * env(n, .2, .6), t0, g)

def trombone(t0, g=.45):
    t = t0
    for f, d in [(294, .32), (277, .32), (262, .32), (247, 1.0)]:
        n = int(d * SR); x = np.arange(n) / SR
        vib = 1 + (.03 * np.sin(2 * np.pi * 6 * x) if d > .5 else 0 * x)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR
        y = sum(np.sin(k * ph) / k for k in range(1, 7))
        add(sfx, lowpass(y, 6) * env(n, .03, .12 if d < .5 else .4), t, g)
        t += d + .04

sfx = np.zeros(N)
for c in sch["cuts"][1:]:
    whoosh(c, .3, .14)
for t0 in sch.get("ticks", []):
    tick(t0)
if sch.get("reveal") is not None: ding(sch["reveal"], .55)
if sch.get("click") is not None: tick(sch["click"], .6)
def creak(t0, g=.3):
    """door creak: a slow, scratchy glide"""
    n = int(1.1 * SR); x = np.arange(n) / SR
    f = 320 + 140 * np.sin(2 * np.pi * .6 * x)
    y = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (rng.random(n) > .55)
    add(sfx, lowpass(y, 10) * env(n, .1, .35), t0, g)

def smack(t0, g=.6):
    """chappal hit: sharp slap + low thump"""
    n = int(.35 * SR); x = np.arange(n) / SR
    slap = lowpass(rng.standard_normal(n), 2) * np.exp(-x * 45)
    thmp = np.sin(2 * np.pi * 90 * x) * np.exp(-x * 18) * .7
    add(sfx, slap + thmp, t0, g)

if sch.get("thunder") is not None: thunder(sch["thunder"], .35)
if sch.get("rumble") is not None: rumble(sch["rumble"], g=.28)
if sch.get("creak") is not None: creak(sch["creak"] - .2, .25)
if sch.get("throw") is not None: whoosh(sch["throw"] + .25, .45, .45)
if sch.get("smack") is not None: smack(sch["smack"] - .03, .7)
if sch.get("flee") is not None: whoosh(sch["flee"] + .3, .6, .35); boing(sch["flee"] + .35, .35)
if sch.get("trombone") is not None: trombone(sch["trombone"], .3)
def powerdown(t0, g=.5):
    """power cut: a click, then the fridge/fan hum winding down"""
    n = int(1.6 * SR); x = np.arange(n) / SR
    f = 110 * np.exp(-x * 1.4)
    y = (np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.exp(-x * 1.8)
    add(sfx, y * env(n, .01, .4), t0, g)
    tick(t0 - .02, .7)

def sting(t0, g=.6):
    """horror stab: a dissonant cluster with a hit, then a fast decay"""
    n = int(1.8 * SR); x = np.arange(n) / SR
    y = sum(np.sin(2 * np.pi * f * x + 3 * np.sin(2 * np.pi * 5 * x)) for f in (233, 247, 349, 466, 494)) / 4
    hit = lowpass(rng.standard_normal(n), 3) * np.exp(-x * 30) * 1.5 + np.sin(2 * np.pi * 55 * x) * np.exp(-x * 6)
    add(sfx, (y * np.exp(-x * 2.2) + hit) * env(n, .003, .5), t0, g)

def buzz(t0, d, g=.25):
    """mosquito whine near the ear: a thin buzz that swells and pans in loudness"""
    n = int(d * SR); x = np.arange(n) / SR
    f = 620 + 40 * np.sin(2 * np.pi * 3.3 * x) + 15 * np.sin(2 * np.pi * 11 * x)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * (.6 + .4 * np.sin(2 * np.pi * .9 * x) ** 2)
    add(sfx, y * env(n, .3, .4), t0, g)

def firework(t0, g=.5, rng=None):
    """one firework: a low thump, then a shower of decaying crackles"""
    n = int(1.6 * SR); x = np.arange(n) / SR
    th = np.sin(2 * np.pi * np.cumsum(90 * np.exp(-x * 6) + 35) / SR) * np.exp(-x * 9)
    cr = np.zeros(n); k0 = int(.12 * SR)
    for _ in range(140):
        i = k0 + int(rng.exponential(.35) * SR)
        if i < n - 200: cr[i:i + 200] += rng.uniform(-1, 1, 200) * np.exp(-np.arange(200) / 30) * rng.uniform(.3, 1)
    cr *= np.exp(-x * 1.8)
    add(sfx, th * 1.2 + cr * .6, t0, g)

if sch.get("fireworks") is not None:
    rng = np.random.default_rng(31)
    b0, b1 = sch["fireworks"]
    firework(b0 - .02, .9, rng)
    t = b0 + .45
    while t < b1 + 1.5:
        firework(t, rng.uniform(.18, .35), rng); t += rng.uniform(.6, 1.1)
if sch.get("buzz") is not None: buzz(*sch["buzz"], g=.12)
if sch.get("sting") is not None: sting(sch["sting"], .55)
if sch.get("powerdown") is not None: powerdown(sch["powerdown"], .45)
if sch.get("boing") is not None: boing(sch["boing"], .4)
if sch.get("ding") is not None: ding(sch["ding"], .3)
if sch.get("tboing") is not None: boing(sch["tboing"], .5)

mix = voice * 1.0 + amb + sfx * .6
mix /= max(1e-6, np.abs(mix).max()) / .89
tmp = os.path.join(HERE, "mix_raw.wav")
open(tmp + ".f32", "wb").write(mix.astype(np.float32).tobytes())
# two steps: measure, then one gain to -15 LUFS with a peak limiter (single-pass loudnorm fell short
# on the whisper voice, whose peaks sit far above its average level)
import re
meas = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp + ".f32", "-af", "pan=stereo|c0=c0|c1=c0,ebur128",
                       "-f", "null", "-"], capture_output=True, text=True).stderr
gain = -15.0 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp + ".f32",
                "-af", f"pan=stereo|c0=c0|c1=c0,volume={gain:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=false", "-ar", str(SR),
                os.path.join(ROOT, "assets", "audio", "mix.wav")], check=True)
os.remove(tmp + ".f32")
print("mix ok", END)
