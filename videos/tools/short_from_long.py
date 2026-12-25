"""Build a vertical YouTube Short (1080x1920) from lines of a finished long video.

The long film's processed voice lines, word timings and landscape images (1536x1024) are reused, so
no new TTS is needed. Retention features: a big hook title in the first seconds, fast cuts with
punch-ins, a shake on the scares, flashes, a thin red progress bar on top, large captions with a red
keyword, and an end card that sends viewers to the full story.

Usage (from the short's project folder): python3 ../tools/short_from_long.py short.json
short.json: {
  "src": "../longs/<story>/film",            # long film folder (audio/voice, words.json, lines.json, assets/shots)
  "lines": [0, 1, 2, ...],                   # source line numbers, in the order spoken
  "ghost": [35],                             # source lines spoken by the ghost (pale-blue italic captions)
  "gap": 0.28,                               # pause between lines (seconds)
  "shots": {"<k>": [[img, scale, fx, fy, frac], ...]},   # k = position in "lines"; focus in image px
  "first": [img, scale, fx, fy, until_k, until_frac],    # optional cold-open shot from t=0
  "hook": ["LINE 1", "LINE 2 <red>"], "hook_end": [k, frac],
  "endcard": ["TOP", "RED"], "endsub": "Poori kahani channel par", "tail": 3.2,
  "flashes": [[k, frac, colour, peak]], "shakes": [[k, frac]],
  "pops": [[k, frac, "WORD"]],
  "sfx": {"machine": [[k, f0, k2, f1, gain]], "stings": [[k, frac, gain]], "heart": [[k, frac, count, gap]],
          "fire": [[k, frac, dur]]}
}
Writes index.html, compositions/*.html, timing.json, schedule.json and assets/audio/mix.wav.
"""
import json, os, re, subprocess, sys
import numpy as np

CFG = json.load(open(sys.argv[1]))
HERE = os.getcwd()
SRC = os.path.normpath(os.path.join(HERE, CFG["src"]))
W, H = 1080, 1920
IW, IH = 2880, 1920                       # landscape image scaled to the frame height
K = IH / 1024
RED, IVORY, GHOST_C = "#ff2e3f", "#f4ead8", "#bfe3ff"
SR = 48000

SRC_LINES = json.load(open(os.path.join(SRC, "lines.json")))
SRC_WORDS = json.load(open(os.path.join(SRC, "words.json")))
SRC_DUR = json.load(open(os.path.join(SRC, "timing.json")))
LINES = [SRC_LINES[i] for i in CFG["lines"]]
WORDS = [SRC_WORDS[i] for i in CFG["lines"]]
DUR = [SRC_DUR[i] for i in CFG["lines"]]
GHOST = {k for k, i in enumerate(CFG["lines"]) if i in set(CFG.get("ghost", []))}

start, t = [], .35
for k, d in enumerate(DUR):
    if k:
        t += CFG.get("gap", .28) + (.25 if (k in GHOST or k - 1 in GHOST) else 0)
    start.append(round(t, 3))
    t += d
ENDCARD = round(t + .35, 3)
END = round(ENDCARD + CFG.get("tail", 3.2), 2)

def T(k, frac=0.0, off=0.0):
    return round(start[k] + frac * DUR[k] + off, 3)

FONTFACE = """
@font-face{font-family:'Poppins';font-weight:800;src:url('assets/fonts/poppins-800.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('assets/fonts/poppins-600.woff2') format('woff2')}
"""

# ---- shots ---------------------------------------------------------------------
os.makedirs(os.path.join(HERE, "assets", "shots"), exist_ok=True)
SHOTS = []
if CFG.get("first"):
    im, sc, fx, fy, uk, uf = CFG["first"]
    SHOTS.append((0.0, im, sc, fx, fy))
for k in range(len(LINES)):
    for n, (im, sc, fx, fy, fr) in enumerate(CFG["shots"][str(k)]):
        t0 = (start[k] - .1 if k else 0.0) if n == 0 else T(k, fr)
        if CFG.get("first") and t0 < T(CFG["first"][4], CFG["first"][5]):
            if n == 0:
                t0 = T(CFG["first"][4], CFG["first"][5])
            else:
                continue
        SHOTS.append((round(max(0.0, t0), 3), im, sc, fx, fy))
SHOTS = sorted({s[0]: s for s in SHOTS}.values())
for s in SHOTS:
    src = os.path.join(SRC, "assets", "shots", s[1] + ".png")
    dst = os.path.join(HERE, "assets", "shots", s[1] + ".png")
    if not os.path.exists(dst):
        subprocess.run(["cp", src, dst], check=True)

def frame_xy(s, fx, fy):
    tx = min(0, max(W - IW * s, W / 2 - fx * s))
    ty = min(0, max(H - IH * s, H * .40 - fy * s))
    return round(tx, 1), round(ty, 1)

def shots_comp():
    body, js = "", ""
    shots = SHOTS + [(ENDCARD, None, 1, 0, 0)]
    for k, (t0, img, sc, ix, iy) in enumerate(shots[:-1]):
        t1 = shots[k + 1][0]
        d = round(t1 - t0, 3)
        fx, fy = ix * K, iy * K
        x0, y0 = frame_xy(sc, fx, fy)
        s2 = round(sc * (1 + min(.09, .03 * d)), 3)
        x1, y1 = frame_xy(s2, fx, fy)
        body += (f'<div id="sh{k}" class="clip" data-start="{t0}" data-duration="{d}" style="position:absolute;inset:0;overflow:hidden">'
                 f'<div id="sh{k}-cam" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px">'
                 f'<img src="assets/shots/{img}.png" alt="" style="position:absolute;left:0;top:0;width:{IW}px;height:{IH}px"></div></div>\n')
        js += (f'tl.set("#sh{k}-cam",{{transformOrigin:"0 0",scale:{sc},x:{x0},y:{y0}}},{t0});\n'
               f'tl.to("#sh{k}-cam",{{scale:{s2},x:{x1},y:{y1},duration:{max(.1, d - .02):.3f},ease:"none"}},{t0});\n')
    ed = round(END - ENDCARD, 3)
    top, red = CFG["endcard"]
    body += (f'<div id="endcard" class="clip" data-start="{ENDCARD}" data-duration="{ed}" style="position:absolute;inset:0;'
             f'background:radial-gradient(ellipse at 50% 45%,#3a0d14 0%,#12060a 55%,#050304 100%)">'
             f'<div id="end-q" style="position:absolute;left:70px;right:70px;top:560px;text-align:center;font:800 86px/1.12 Poppins;color:#fff">'
             f'{top}<br><span style="color:{RED}">{red}</span></div>'
             f'<div id="end-btn" style="position:absolute;left:190px;width:700px;top:1000px;height:110px;border-radius:16px;background:{RED};'
             f'text-align:center;font:800 46px/110px Poppins;color:#fff">{CFG.get("endsub", "POORI KAHANI CHANNEL PAR")}</div>'
             f'<div id="end-h" style="position:absolute;left:0;right:0;top:1160px;text-align:center;font:600 40px Poppins;color:{IVORY};opacity:.85">@ishqkataweez</div>'
             f'</div>\n')
    js += (f'tl.fromTo("#end-q",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{ENDCARD + .05});\n'
           f'tl.fromTo("#end-btn",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{ENDCARD + .6});\n'
           f'tl.fromTo("#end-h",{{opacity:0}},{{opacity:.85,duration:.3}},{ENDCARD + 1.0});\n')
    over = ""
    # hook title (first seconds)
    hk, hf = CFG.get("hook_end", [1, 0])
    h1 = T(hk, hf)
    hook = "".join(f'<div id="hk{n}" style="opacity:0">{re.sub(r"<red>(.*?)</red>", lambda m: f"<span style=color:{RED}>{m.group(1)}</span>", ln)}</div>'
                   for n, ln in enumerate(CFG["hook"]))
    over += (f'<div id="hook" style="position:absolute;left:50px;right:50px;top:170px;text-align:center;font:800 92px/1.08 Poppins;color:#fff;'
             f'-webkit-text-stroke:4px #000;paint-order:stroke fill;text-shadow:0 6px 26px #000,0 0 40px rgba(0,0,0,.8)">{hook}</div>')
    for n in range(len(CFG["hook"])):
        js += f'tl.fromTo("#hk{n}",{{opacity:0,scale:1.35}},{{opacity:1,scale:1,duration:.22,ease:"back.out(2)"}},{.05 + .28 * n:.2f});\n'
    js += f'tl.to("#hook",{{opacity:0,y:-30,duration:.25}},{h1 - .25:.3f});\n'
    # red pop words
    for n, (k, fr, word) in enumerate(CFG.get("pops", [])):
        t0 = T(k, fr)
        over += (f'<div id="pop{n}" style="position:absolute;left:0;right:0;top:300px;text-align:center;font:800 170px/1 Poppins;color:{RED};'
                 f'-webkit-text-stroke:6px #000;paint-order:stroke fill;text-shadow:0 8px 30px #000;opacity:0">{word}</div>')
        js += (f'tl.fromTo("#pop{n}",{{opacity:0,scale:1.8,rotation:-6}},{{opacity:1,scale:1,rotation:-3,duration:.18,ease:"back.out(2.5)"}},{t0});\n'
               f'tl.to("#pop{n}",{{opacity:0,duration:.2}},{t0 + .95:.3f});\n')
    # progress bar
    over += f'<div id="prog" style="position:absolute;left:0;top:0;width:{W}px;height:12px;background:{RED};transform-origin:0 50%;box-shadow:0 0 12px {RED}"></div>'
    js += f'tl.fromTo("#prog",{{scaleX:0}},{{scaleX:1,duration:{ENDCARD:.3f},ease:"none"}},0);\ntl.set("#prog",{{opacity:0}},{ENDCARD});\n'
    # flashes
    over += f'<div id="fx" style="position:absolute;inset:0;background:#fff;opacity:0"></div>'
    for k, fr, col, pk in CFG.get("flashes", []):
        t0 = T(k, fr)
        js += (f'tl.set("#fx",{{background:"{col}",opacity:{pk}}},{t0});\n'
               f'tl.to("#fx",{{opacity:0,duration:.3,ease:"power2.out"}},{t0 + .07:.3f});\n')
    over += (f'<div id="wm" style="position:absolute;right:50px;top:1840px;font:600 30px Poppins;color:#fff;opacity:.6;'
             f'text-shadow:0 2px 6px #000">@ishqkataweez</div>')
    js += f'tl.set("#wm",{{opacity:0}},{ENDCARD});\n'
    # shakes: jolt the whole picture layer
    for k, fr in CFG.get("shakes", []):
        t0 = T(k, fr)
        js += (f'tl.to("#pics",{{x:-22,y:10,duration:.04}},{t0});\ntl.to("#pics",{{x:18,y:-12,duration:.05}},{t0 + .04:.3f});\n'
               f'tl.to("#pics",{{x:-10,y:6,duration:.05}},{t0 + .09:.3f});\ntl.to("#pics",{{x:0,y:0,duration:.08}},{t0 + .14:.3f});\n')
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;overflow:hidden;background:#050304}}
</style>
<div id="root" data-composition-id="shots" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
<div id="pics" style="position:absolute;inset:0">
{body}</div><div id="over" class="clip" data-start="0" data-duration="{END}" data-layout-ignore style="position:absolute;inset:0;pointer-events:none">{over}</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["shots"] = tl;
</script>
</template>
"""
    os.makedirs(os.path.join(HERE, "compositions"), exist_ok=True)
    open(os.path.join(HERE, "compositions", "shots.html"), "w").write(html)
    return [s[0] for s in shots]

# ---- captions: up to 3 words, big, red keyword, ghost lines pale blue italic ------
def chunks(text):
    groups, cur = [], []
    for w in text.split():
        cur.append(w)
        if len(cur) >= 3 or re.search(r"(\.\.\.|[.?!,])\**$", w):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups

def weight(g):
    s = " ".join(g)
    return len(s) + 6 * s.count("...")

def caption_comp():
    items, js, n = [], "", 0
    for k, (_, roman) in enumerate(LINES):
        gs = chunks(roman)
        ws = WORDS[k]; tot = sum(weight(g) for g in gs); acc = 0; ts = []
        for g in gs:
            j = min(len(ws) - 1, int(round(acc / tot * len(ws))))
            ts.append(start[k] + ws[j][1]); acc += weight(g)
        ts.append(start[k] + DUR[k])
        for m, g in enumerate(gs):
            html = re.sub(r"\*([^*]+)\*", lambda mm: f'<span class="hl">{mm.group(1)}</span>', " ".join(g)).replace("*", "")
            if k in GHOST:
                html = re.sub(r'<span class="hl">|</span>', "", html)
            s = round(max(start[k], ts[m] - .04), 3)
            e = ts[m + 1] if m + 1 < len(gs) else min(start[k] + DUR[k] + .3, start[k + 1] - .03 if k + 1 < len(start) else 1e9)
            e = round(min(e, ENDCARD), 3)
            cls = "cap ghost" if k in GHOST else "cap"
            items.append(f'<div id="cap{n}" class="{cls}" style="opacity:0">{html}</div>')
            js += (f'tl.fromTo("#cap{n}",{{opacity:0,scale:.82}},{{opacity:1,scale:1,duration:.1,ease:"back.out(2)"}},{s});\n'
                   f'tl.set("#cap{n}",{{opacity:0}},{max(s + .15, e - .05):.3f});\n')
            n += 1
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;pointer-events:none}}
.cap{{position:absolute;left:0;right:0;top:1230px;text-align:center;font:800 78px/1.12 Poppins;color:#fff;padding:0 90px;
 -webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 4px 14px rgba(0,0,0,.95)}}
.cap .hl{{color:{RED};-webkit-text-stroke:8px #000;text-shadow:0 0 16px #000,0 4px 14px #000}}
.cap.ghost{{color:{GHOST_C};font-style:italic;font-weight:600}}
</style>
<div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
<div id="caps" class="clip" data-start="0" data-duration="{END}" style="position:absolute;inset:0">
{''.join(items)}
</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["captions"] = tl;
</script>
</template>
"""
    open(os.path.join(HERE, "compositions", "captions.html"), "w").write(html)

cuts = shots_comp()
caption_comp()
open(os.path.join(HERE, "index.html"), "w").write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#050304; }}
#root {{ position:relative; width:100%; height:100%; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}">
<div id="shots" data-composition-id="shots" data-composition-src="compositions/shots.html" data-start="0" data-duration="{END}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:1"></div>
<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:50"></div>
<audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{END}" data-track-index="3" data-volume="1"></audio>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
window.__timelines["main"] = tl;
</script>
</body>
</html>
""")
json.dump(DUR, open(os.path.join(HERE, "timing.json"), "w"))
json.dump([[w for w in row] for row in WORDS], open(os.path.join(HERE, "words.json"), "w"), ensure_ascii=False)

# ---- audio mix -------------------------------------------------------------------
N = int(END * SR)
rng = np.random.default_rng(7)

def load(path):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, np.float32).copy()

def add(buf, x, t0, g=1.0):
    i = int(t0 * SR)
    if i < 0: x, i = x[-i:], 0
    if i >= len(buf): return
    x = x[: len(buf) - i]; buf[i:i + len(x)] += g * x

def env(n, a=.01, r=.3):
    e = np.ones(n); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e

def lowpass(x, k):
    c = np.cumsum(np.concatenate([np.zeros(k), x])); y = (c[k:] - c[:-k]) / k
    return np.roll(y, -(k // 2))

voice = np.zeros(N)
for k, i in enumerate(CFG["lines"]):
    add(voice, load(os.path.join(SRC, "audio", "voice", f"l{i:02d}.wav")), start[k])
tt = np.arange(N) / SR
drone = (np.sin(2 * np.pi * 55 * tt) * .5 + np.sin(2 * np.pi * 82.4 * tt + 1) * .3 + np.sin(2 * np.pi * 58.3 * tt) * .2)
drone *= .6 + .4 * np.sin(2 * np.pi * .09 * tt)
amb = (drone * .05 + lowpass(rng.standard_normal(N), 180) * 3 * .055) * np.minimum(1, tt / .8) * np.minimum(1, (END - tt) / 1.5)
sfx = np.zeros(N)

def thump(f0=52, d=.28):
    n = int(d * SR); x = np.arange(n) / SR
    return np.sin(2 * np.pi * f0 * x * (1 - x)) * np.exp(-x * 14)

def sting(t0, g=.8, rise=.9):
    n = int(rise * SR); x = np.arange(n) / SR
    add(sfx, lowpass(rng.standard_normal(n), 6) * (x / rise) ** 3 * .35, t0 - rise, g)
    m = int(2.0 * SR); y = np.arange(m) / SR
    add(sfx, (np.sin(2 * np.pi * 40 * y) + .6 * np.sin(2 * np.pi * 61 * y) + .3 * lowpass(rng.standard_normal(m), 3)) * np.exp(-y * 2.4), t0, g)

def whoosh(t0, d=.4, g=.3):
    n = int(d * SR); x = np.arange(n) / SR
    add(sfx, lowpass(rng.standard_normal(n), 12) * np.sin(np.pi * x / d) ** 2, t0 - d * .6, g)

def clack():
    n = int(.07 * SR); x = np.arange(n) / SR
    return lowpass(rng.standard_normal(n), 3) * np.exp(-x * 90) + np.sin(2 * np.pi * 2300 * x) * np.exp(-x * 160) * .35 + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 60) * .5

def machine(t0, d, g=.6):
    j, q = 0, 0.0
    while q < d:
        add(sfx, clack() * (.75 + .25 * ((j * 7) % 3) / 2), t0 + q, g); q += .22 + .02 * ((j * 5) % 3); j += 1
    n = int(d * SR); x = np.arange(n) / SR
    add(sfx, lowpass(rng.standard_normal(n), 40) * (.6 + .4 * np.sin(2 * np.pi * 4.5 * x)) * env(n, .2, .3), t0, g * .5)

def ghost_swell(t0, g=.5):
    d = 1.2; n = int(d * SR); x = np.arange(n) / SR
    add(sfx, lowpass(rng.standard_normal(n), 30) * (x / d) ** 2.5 + np.sin(2 * np.pi * (660 + 40 * np.sin(2 * np.pi * 3 * x)) * x) * .05 * (x / d) ** 3, t0 - d, g)

S = CFG.get("sfx", {})
sting(.05, .55, .05)                                     # hit under the hook title
for c in cuts[1:]: whoosh(c, .3, .12)
for k in sorted(GHOST): ghost_swell(T(k, 0), .55)
for k, f0, k2, f1, g in S.get("machine", []): machine(T(k, f0), T(k2, f1) - T(k, f0), g)
for k, fr, g in S.get("stings", []): sting(T(k, fr), g)
for k, fr, cnt, gap in S.get("heart", []):
    for j in range(cnt):
        add(sfx, thump(), T(k, fr) + j * gap, .8); add(sfx, thump(46), T(k, fr) + j * gap + .22, .56)
for k, fr, *_ in CFG.get("shakes", []): add(sfx, thump(40, .4), T(k, fr), .9)
sting(ENDCARD + .05, .6)
mix = voice + amb + sfx * .5
mix /= max(1e-6, np.abs(mix).max()) / .89
tmp = os.path.join(HERE, "mix_raw.f32"); open(tmp, "wb").write(mix.astype(np.float32).tobytes())
meas = subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp, "-af", "pan=stereo|c0=c0|c1=c0,ebur128", "-f", "null", "-"],
                      capture_output=True, text=True).stderr
gain = -14.5 - float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1])
os.makedirs(os.path.join(HERE, "assets", "audio"), exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", tmp, "-af",
                f"pan=stereo|c0=c0|c1=c0,volume={gain:.2f}dB,alimiter=limit=0.70:attack=1:release=50:level=false", "-ar", str(SR),
                os.path.join(HERE, "assets", "audio", "mix.wav")], check=True)
os.remove(tmp)
json.dump({"start": start, "dur": DUR, "end": END, "endcard": ENDCARD, "cuts": cuts}, open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1, "endcard", ENDCARD)
