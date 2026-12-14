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

# --- ambience: low drone + dark noise bed -------------------------------------
tt = np.arange(N) / SR
drone = (np.sin(2 * np.pi * 55 * tt) * .5 + np.sin(2 * np.pi * 82.4 * tt + 1) * .3 + np.sin(2 * np.pi * 110.6 * tt) * .15)
drone *= .6 + .4 * np.sin(2 * np.pi * .07 * tt)
bed = lowpass(rng.standard_normal(N), 180) * 3
amb = (drone * .05 + bed * .05) * np.minimum(1, tt / 2.5) * np.minimum(1, (END - tt) / 2.0)

# --- sfx -----------------------------------------------------------------------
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

def crackle(t0, d, g=.5):
    n = int(d * SR)
    x = lowpass(rng.standard_normal(n), 40) * .25
    pops = (rng.random(n) > .9993) * rng.standard_normal(n) * 1.5
    x += lowpass(pops, 3)
    add(sfx, x * env(n, .4, .6), t0, g)

sfx = np.zeros(N)
scn = {s["id"]: s for s in sch["scenes"]}
for s in sch["scenes"][1:]:
    whoosh(s["start"])
c = scn["clock"]; heartbeat(c["start"] + .3, int(c["dur"] / .85) - 1)
sting(sch["t313a"], .6)
sting(scn["voice"]["start"] + .35, .9)
a = scn["aag"]; crackle(a["start"], a["dur"] + .8, .6)
sting(sch["tcheekh"], .9)
heartbeat(scn["andar"]["start"] + .2, 4, .7, .8)
sting(sch["tandar"], 1.0, 1.6)
sting(sch["tcta"], .7)

mix = voice * 1.0 + amb + sfx * .55
mix /= max(1e-6, np.abs(mix).max()) / .89
tmp = os.path.join(HERE, "mix_raw.wav")
open(tmp + ".f32", "wb").write(mix.astype(np.float32).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp + ".f32",
                "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2",
                os.path.join(ROOT, "assets", "audio", "mix.wav")], check=True)
os.remove(tmp + ".f32")
print("mix ok", END)
