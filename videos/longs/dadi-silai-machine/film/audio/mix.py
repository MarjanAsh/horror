"""Long video #2 mix: voice lines + synthesized horror ambience/SFX into assets/audio/mix.wav, timed by
schedule.json (written by build.py). Voice lines live in audio/voice/lNN.wav (48 kHz mono)."""
import json, os, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
sch = json.load(open(os.path.join(ROOT, "schedule.json")))
start, END = sch["start"], sch["end"]
N = int(END * SR)
rng = np.random.default_rng(22)

def load(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

def add(buf, x, t, g=1.0):
    i = int(t * SR)
    if i < 0:
        x, i = x[-i:], 0
    if i >= len(buf):
        return
    x = x[: len(buf) - i]
    buf[i:i + len(x)] += g * x

def env(n, a=.01, r=.3):
    e = np.ones(n)
    na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e

def lowpass(x, k):
    """moving average (cumsum, so it stays fast on the 6-minute bed)"""
    c = np.cumsum(np.concatenate([np.zeros(k), x]))
    y = (c[k:] - c[:-k]) / k
    return np.roll(y, -(k // 2))

# --- voice -------------------------------------------------------------------
voice = np.zeros(N)
for i, t in enumerate(start):
    add(voice, load(os.path.join(HERE, "voice", f"l{i:02d}.wav")), t)

# --- ambience: low drone + dark noise bed, swelling slowly ------------------------
tt = np.arange(N) / SR
drone = (np.sin(2 * np.pi * 55 * tt) * .5 + np.sin(2 * np.pi * 82.4 * tt + 1) * .3 + np.sin(2 * np.pi * 110.6 * tt) * .15
         + np.sin(2 * np.pi * 58.3 * tt) * .2)
drone *= .55 + .45 * np.sin(2 * np.pi * .045 * tt)
bed = lowpass(rng.standard_normal(N), 180) * 3
amb = (drone * .045 + bed * .05) * np.minimum(1, tt / 3) * np.minimum(1, (END - tt) / 3)
# lift the bed through the taweez / confession act, soften it in the peaceful part after
l0, l1 = sch["lift"]; p0, p1 = sch["peace"]
lift = np.clip((tt - l0) / 4, 0, 1) * np.clip((l1 - tt) / 4, 0, 1)
peace = np.clip((tt - p0) / 4, 0, 1) * np.clip((p1 - tt) / 4, 0, 1)
amb *= (1 + .5 * lift) * (1 - .55 * peace)

# --- sfx -----------------------------------------------------------------------
sfx = np.zeros(N)

def thump(f0=52, d=.28):
    n = int(d * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * f0 * x * (1 - x)) * np.exp(-x * 14)

def heartbeat(t0, count, gap=.85, g=.9):
    for k in range(count):
        add(sfx, thump(), t0 + k * gap, g)
        add(sfx, thump(46), t0 + k * gap + .22, g * .7)

def sting(t0, g=.8, rise=1.2):
    n = int(rise * SR); x = np.arange(n) / SR
    noise = lowpass(rng.standard_normal(n), 6) * (x / rise) ** 3 * .35
    add(sfx, noise, t0 - rise, g)
    m = int(2.2 * SR); y = np.arange(m) / SR
    hit = (np.sin(2 * np.pi * 40 * y) + .6 * np.sin(2 * np.pi * 61 * y) + .3 * lowpass(rng.standard_normal(m), 3)) * np.exp(-y * 2.2)
    add(sfx, hit, t0, g)

def whoosh(t0, d=.5, g=.35):
    n = int(d * SR); x = np.arange(n) / SR
    w = lowpass(rng.standard_normal(n), 12) * np.sin(np.pi * x / d) ** 2
    add(sfx, w, t0 - d * .6, g)

def clack():
    """one stitch of an old hand-crank machine: a woody click plus a short metallic tick"""
    n = int(.07 * SR); x = np.arange(n) / SR
    click = lowpass(rng.standard_normal(n), 3) * np.exp(-x * 90)
    tick = np.sin(2 * np.pi * 2300 * x) * np.exp(-x * 160) * .35
    body = np.sin(2 * np.pi * 180 * x) * np.exp(-x * 60) * .5
    return click + tick + body

def machine(t0, d, g=.6):
    """khat... khat... khat: stitches at ~4.5/s with a soft wheel whirr under them"""
    k, t = 0, 0.0
    while t < d:
        add(sfx, clack() * (.75 + .25 * ((k * 7) % 3) / 2), t0 + t, g)
        t += .22 + .02 * ((k * 5) % 3); k += 1
    n = int(d * SR); x = np.arange(n) / SR
    whirr = lowpass(rng.standard_normal(n), 40) * (.6 + .4 * np.sin(2 * np.pi * 4.5 * x)) * env(n, .2, .3)
    add(sfx, whirr, t0, g * .5)

def crackle(t0, d, g=.5):
    """small fire: a warm hiss with random pops"""
    n = int(d * SR); x = np.arange(n) / SR
    hiss = lowpass(rng.standard_normal(n), 10) * .25 * env(n, .5, 1.0)
    add(sfx, hiss, t0, g)
    for p in rng.uniform(0, d, int(d * 9)):
        m = int(.012 * SR); y = np.arange(m) / SR
        add(sfx, rng.standard_normal(m) * np.exp(-y * 400) * rng.uniform(.3, 1), t0 + p, g * .8)

def buzz(t0, g=.35):
    """phone vibrating: two short bursts of a buzzy 150 Hz tone, twice"""
    for k in range(2):
        for b in range(2):
            d = .38; n = int(d * SR); x = np.arange(n) / SR
            tone = np.sign(np.sin(2 * np.pi * 150 * x)) * .5 + np.sin(2 * np.pi * 300 * x) * .3
            add(sfx, lowpass(tone, 8) * env(n, .02, .05), t0 + k * 1.3 + b * .5, g)

def ghost_swell(t0, g=.5):
    """reversed airy swell into a ghost line"""
    d = 1.4; n = int(d * SR); x = np.arange(n) / SR
    air = lowpass(rng.standard_normal(n), 30) * (x / d) ** 2.5
    tone = np.sin(2 * np.pi * (660 + 40 * np.sin(2 * np.pi * 3 * x)) * x) * .05 * (x / d) ** 3
    add(sfx, air + tone, t0 - d, g)

def wind(t0, d, g=.6):
    n = int(d * SR); x = np.arange(n) / SR
    w = lowpass(rng.standard_normal(n), 25) * (.6 + .4 * np.sin(2 * np.pi * .7 * x)) * np.sin(np.pi * x / d) ** 1.5
    add(sfx, w, t0, g)

for c in sch["cuts"][1:]:
    whoosh(c, .3, .1)
for t0 in sch["ghost"]:
    ghost_swell(t0, .55)
for t0, d, g in sch["machine"]:
    machine(t0, d, g)
for t0, g in sch["stings"]:
    sting(t0, g)
for t0, cnt, gap in sch["heart"]:
    heartbeat(t0, cnt, gap, .8)
for t0, d in sch["fire"]:
    crackle(t0, d, .6)

mix = voice * 1.0 + amb + sfx * .5
mix /= max(1e-6, np.abs(mix).max()) / .89
tmp = os.path.join(HERE, "mix_raw.f32")
open(tmp, "wb").write(mix.astype(np.float32).tobytes())
# measure, then one gain to -15 LUFS with a peak limiter
meas = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp, "-af", "pan=stereo|c0=c0|c1=c0,ebur128",
                       "-f", "null", "-"], capture_output=True, text=True).stderr
gain = -15.0 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1])
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp,
                "-af", f"pan=stereo|c0=c0|c1=c0,volume={gain:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=false", "-ar", str(SR),
                os.path.join(ROOT, "assets", "audio", "mix.wav")], check=True)
os.remove(tmp)
print("mix ok", END)
