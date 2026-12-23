"""Long video #2: "Dadi Ki Silai Machine" (landscape 1920x1080, ~6 min).

Full-frame illustrations (assets/shots/*.png, 1536x1024), one or two shots per voice line, a slow push
inside every shot, a title card after the hook, small time
stamps top-left, flashes on the scares, Poppins captions at the bottom, subscribe end card.

Reads timing.json (seconds per voice line) and words.json (per-line word timings), writes index.html,
compositions/shots.html, compositions/captions.html and schedule.json (for audio/mix.py).
Run: python3 build.py && python3 audio/mix.py && npx hyperframes render
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1920, 1080
RED, IVORY, GHOST_C = "#ff2e3f", "#f4ead8", "#bfe3ff"
LINES = json.load(open(os.path.join(HERE, "lines.json")))
DUR = json.load(open(os.path.join(HERE, "timing.json")))
WORDS = json.load(open(os.path.join(HERE, "words.json")))
GHOST = {35, 65}

# ---- line timing -------------------------------------------------------------
SCENE = {5, 9, 13, 19, 21, 24, 26, 30, 32, 36, 39, 44, 48, 53, 58, 59, 62, 67, 68}
TITLE_GAP = 3.4
TITLE_AFTER = 4                     # the title card comes after line 4 ("Yeh kahani hai... Dadi ki silai machine ki")
start, t = [], 0.5
for i, d in enumerate(DUR):
    if i:
        g = .32
        if i in SCENE: g = .85
        if i in GHOST or i - 1 in GHOST: g = .7
        if i == TITLE_AFTER + 1: g = TITLE_GAP
        t += g
    start.append(round(t, 3))
    t += d
END = round(t + 4.5, 2)

def T(i, frac=0.0, off=0.0):
    return round(start[i] + frac * DUR[i] + off, 3)

def WT(i, k):
    return round(start[i] + WORDS[i][min(k, len(WORDS[i]) - 1)][1], 3)

TITLE = round(start[TITLE_AFTER] + DUR[TITLE_AFTER] + .35, 3)
TITLE_END = round(start[TITLE_AFTER + 1] - .25, 3)
ENDCARD = T(75, .42)

FONTFACE = """
@font-face{font-family:'Poppins';font-weight:800;src:url('assets/fonts/poppins-800.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('assets/fonts/poppins-600.woff2') format('woff2')}
"""

IMG = {k: v for k, v in (f[:-4].split("_", 1)[0:1] + [f[:-4]] for f in sorted(os.listdir(os.path.join(HERE, "assets", "shots"))))}
C = (768, 512)
# line -> list of (image, scale, focus_x, focus_y, frac); focus in the image's own pixels (1536x1024)
SPEC = {
    0: [("s01", 1.0, *C, 0), ("s01", 1.5, 928, 360, .5)],
    1: [("s06", 1.7, 330, 700, 0)],
    2: [("s02", 1.0, *C, 0), ("s02", 1.6, 1088, 560, .5)],
    3: [("s02", 1.6, 680, 260, 0)],
    4: [("s18", 1.0, *C, 0), ("s18", 1.5, 600, 420, .5)],
    5: [("s03", 1.0, *C, 0), ("s03", 1.6, 400, 300, .5)],
    6: [("s03", 1.6, 1300, 420, 0)],
    7: [("s04", 1.0, *C, 0), ("s04", 1.6, 1248, 360, .5)],
    8: [("s04", 1.6, 300, 360, 0)],
    9: [("s05", 1.0, *C, 0), ("s05", 1.6, 512, 280, .55)],
    10: [("s05", 1.7, 1216, 540, 0)],
    11: [("s01", 1.8, 420, 700, 0)],
    12: [("s06", 1.0, *C, 0), ("s06", 1.6, 1216, 460, .5)],
    13: [("s12", 1.0, *C, 0), ("s12", 1.6, 300, 580, .5)],
    14: [("s01", 1.0, *C, 0), ("s01", 1.6, 1152, 480, .5)],
    15: [("s07", 1.0, *C, 0)],
    16: [("s07", 1.6, 672, 300, 0), ("s07", 1.8, 1088, 400, .5)],
    17: [("s06", 1.5, 1216, 460, 0), ("s06", 1.8, 330, 720, .5)],
    18: [("s08", 1.0, *C, 0), ("s08", 1.6, 1120, 260, .4)],
    19: [("s09", 1.0, *C, 0), ("s09", 1.6, 1184, 600, .5)],
    20: [("s09", 2.0, 1184, 590, 0)],
    21: [("s10", 1.0, *C, 0), ("s10", 1.7, 860, 620, .55)],
    22: [("s10", 1.6, 1300, 300, 0)],
    23: [("s11", 1.0, *C, 0), ("s11", 1.6, 980, 700, .5)],
    24: [("s01", 1.3, 860, 460, 0)],
    25: [("s12", 1.0, *C, 0), ("s12", 1.6, 1120, 600, .5)],
    26: [("s13", 1.0, *C, 0), ("s13", 1.6, 784, 300, .5)],
    27: [("s13", 1.4, 560, 260, 0), ("s13", 1.7, 1340, 260, .5)],
    28: [("s13", 2.0, 1360, 240, 0)],
    29: [("s13", 1.7, 784, 290, 0)],
    30: [("s14", 1.0, *C, 0), ("s14", 1.5, 720, 760, .5)],
    31: [("s14", 1.6, 1240, 200, 0)],
    32: [("s15", 1.0, *C, 0), ("s15", 1.5, 560, 300, .5)],
    33: [("s15", 1.7, 400, 300, 0)],
    34: [("s16", 1.0, *C, 0), ("s16", 1.6, 800, 300, .5)],
    35: [("s16", 1.9, 760, 260, 0)],
    36: [("s17", 1.0, *C, 0), ("s17", 1.6, 1056, 240, .5)],
    37: [("s17", 1.6, 384, 300, 0)],
    38: [("s18", 1.0, *C, 0), ("s18", 1.7, 480, 300, .5)],
    39: [("s19", 1.0, *C, 0), ("s19", 1.6, 680, 460, .5)],
    40: [("s20", 1.0, *C, 0), ("s20", 1.6, 820, 700, .5)],
    41: [("s20", 1.6, 1088, 300, 0), ("s19", 1.7, 736, 600, .5)],
    42: [("s21", 1.0, *C, 0)],
    43: [("s21", 1.6, 600, 380, 0)],
    44: [("s22", 1.0, *C, 0)],
    45: [("s22", 1.7, 1120, 620, 0)],
    46: [("s22", 1.9, 640, 400, 0)],
    47: [("s22", 1.7, 420, 230, 0)],
    48: [("s23", 1.0, *C, 0), ("s23", 1.6, 400, 260, .5)],
    49: [("s24", 1.0, *C, 0), ("s24", 1.6, 1248, 340, .5)],
    50: [("s24", 1.6, 300, 560, 0), ("s25", 1.0, *C, .55)],
    51: [("s25", 1.5, 800, 440, 0), ("s25", 1.7, 1300, 340, .55)],
    52: [("s25", 1.9, 1312, 330, 0)],
    53: [("s26", 1.0, *C, 0), ("s26", 1.6, 768, 200, .5)],
    54: [("s26", 1.6, 300, 520, 0)],
    55: [("s26", 1.6, 1200, 220, 0)],
    56: [("s27", 1.0, *C, 0), ("s27", 1.6, 620, 760, .5)],
    57: [("s27", 1.5, 320, 400, 0), ("s27", 1.0, *C, .6)],
    58: [("s28", 1.0, *C, 0), ("s28", 1.4, 640, 480, .5)],
    59: [("s29", 1.0, *C, 0)],
    60: [("s29", 1.7, 768, 300, 0)],
    61: [("s29", 1.6, 832, 560, 0)],
    62: [("s30", 1.0, *C, 0), ("s30", 1.6, 420, 760, .5)],
    63: [("s30", 2.0, 380, 780, 0)],
    64: [("s30", 1.9, 560, 760, 0)],
    65: [("s30", 1.5, 960, 300, 0)],
    66: [("s31", 1.0, *C, 0), ("s31", 1.5, 300, 400, .5)],
    67: [("s32", 1.0, *C, 0), ("s32", 1.6, 300, 620, .5)],
    68: [("s32", 1.6, 600, 280, 0)],
    69: [("s33", 1.0, *C, 0)],
    70: [("s33", 1.5, 960, 420, 0)],
    71: [("s33", 1.9, 680, 560, 0)],
    72: [("s34", 1.0, *C, 0), ("s34", 1.8, 260, 560, .5)],
    73: [("s34", 1.6, 1280, 280, 0)],
    74: [("s34", 1.3, 560, 480, 0)],
    75: [("s34", 1.0, *C, 0)],
}
SHOTS = [(0, IMG["s01"], 1.0, *C)]
for i in range(len(LINES)):
    for k, (im, sc, fx, fy, fr) in enumerate(SPEC[i]):
        t0 = (start[i] - .12 if i else 0) if k == 0 else T(i, fr)
        if i == 0 and k == 0:
            continue
        SHOTS.append((round(t0, 3), IMG[im], sc, fx, fy))

FLASHES = [(T(i, 0, -.05), "#dbe8ff", .55) for i in sorted(GHOST)]
FLASHES += [(T(12, .6), "#fff", .35), (T(18, .3), "#fff", .45), (T(21, .55), "#fff", .4), (T(33, .6), "#dbe8ff", .5),
            (T(46, .4), "#fff", .5), (T(48, .5), "#fff", .6), (T(51, .5), "#fff", .7), (T(71, .4), "#dbe8ff", .5),
            (T(72, .6), "#fff", .55)]
STAMPS = [(T(0, .05), T(0, .95), "RAAT 3:03"), (T(13, .1), T(13, .95), "RAAT 3:03"), (T(19, .05), T(19, .95), "SUBAH"),
          (T(24, .05), T(24, .95), "AGLI RAAT · 3:03"), (T(33, .05), T(33, .95), "3:03"),
          (T(39, .05), T(39, .95), "TEES SAAL PEHLE"), (T(59, .05), T(59, .95), "KUCH MAHINE BAAD"),
          (T(67, .05), T(67, .95), "PAANCH SAAL BAAD"), (T(68, .1), T(68, .95), "KAL RAAT · 3:03")]
NOTES = []

def frame_xy(s, fx, fy):
    tx = min(0, max(W - W * s, W / 2 - fx * s))
    ty = min(0, max(H - H * s, H * .5 - fy * s))
    return round(tx, 1), round(ty, 1)

def shots_comp():
    body, js = "", ""
    shots = sorted(SHOTS) + [(ENDCARD, None, 1, 0, 0)]
    for k, (t0, img, sc, ix, iy) in enumerate(shots[:-1]):
        t1 = shots[k + 1][0]
        d = round(t1 - t0, 3)
        fx, fy = ix * 1.25, iy * 1.25 - 100          # image px -> frame px (cover, centred)
        x0, y0 = frame_xy(sc, fx, fy)
        s2 = round(sc * (1 + min(.08, .012 * d)), 3)
        x1, y1 = frame_xy(s2, fx, fy)
        body += (f'<div id="sh{k}" class="clip" data-start="{t0}" data-duration="{d}" style="position:absolute;inset:0;overflow:hidden">'
                 f'<div id="sh{k}-cam" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px">'
                 f'<img src="assets/shots/{img}.png" alt="" style="position:absolute;left:0;top:-100px;width:1920px;height:1280px"></div></div>\n')
        js += (f'tl.set("#sh{k}-cam",{{transformOrigin:"0 0",scale:{sc},x:{x0},y:{y0}}},{t0});\n'
               f'tl.to("#sh{k}-cam",{{scale:{s2},x:{x1},y:{y1},duration:{max(.1, d - .02):.3f},ease:"none"}},{t0});\n')
    # title card after the hook
    td = round(TITLE_END - TITLE, 3)
    body += (f'<div id="title" class="clip" data-start="{TITLE}" data-duration="{td}" style="position:absolute;inset:0;'
             f'background:radial-gradient(ellipse at 50% 50%,#2a0a10 0%,#0c0507 60%,#030203 100%)">'
             f'<div id="title-k" style="position:absolute;left:0;right:0;top:400px;text-align:center;font:600 34px Poppins;'
             f'letter-spacing:.5em;color:{IVORY};opacity:.75">ISHQ KA TAWEEZ PRESENTS</div>'
             f'<div id="title-t" style="position:absolute;left:0;right:0;top:470px;text-align:center;font:800 120px/1 Poppins;'
             f'color:#fff;text-shadow:0 0 40px rgba(255,46,63,.35)">DADI KI <span style="color:{RED}">SILAI MACHINE</span></div>'
             f'<div id="title-s" style="position:absolute;left:0;right:0;top:640px;text-align:center;font:600 38px Poppins;'
             f'letter-spacing:.3em;color:{IVORY};opacity:.7">RAAT 3:03</div></div>\n')
    js += (f'tl.fromTo("#title-k",{{opacity:0}},{{opacity:.75,duration:.5}},{TITLE + .1});\n'
           f'tl.fromTo("#title-t",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.7,ease:"power3.out"}},{TITLE + .2});\n'
           f'tl.fromTo("#title-s",{{opacity:0,y:20}},{{opacity:.7,y:0,duration:.5,ease:"power2.out"}},{TITLE + .8});\n'
           f'tl.to(["#title-k","#title-t","#title-s"],{{opacity:0,duration:.35}},{TITLE_END - .45:.3f});\n')
    # end card
    ed = round(END - ENDCARD, 3)
    body += (f'<div id="endcard" class="clip" data-start="{ENDCARD}" data-duration="{ed}" style="position:absolute;inset:0;'
             f'background:radial-gradient(ellipse at 50% 45%,#3a0d14 0%,#12060a 55%,#050304 100%)">'
             f'<div id="end-q" style="position:absolute;left:0;right:0;top:270px;text-align:center;font:800 92px/1.15 Poppins;color:#fff">'
             f'KAALA FROCK KIS KI<br><span style="color:{RED}">NISHANI</span> HAI?</div>'
             f'<div id="end-btn" style="position:absolute;left:690px;width:540px;top:590px;height:110px;border-radius:16px;background:{RED};'
             f'text-align:center;font:800 50px/110px Poppins;color:#fff">SUBSCRIBE</div>'
             f'<div id="end-h" style="position:absolute;left:0;right:0;top:750px;text-align:center;font:600 40px Poppins;color:{IVORY};opacity:.8">@ishqkataweez</div>'
             f'</div>\n')
    js += (f'tl.fromTo("#end-q",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4,ease:"power3.out"}},{ENDCARD + .1});\n'
           f'tl.fromTo("#end-btn",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{ENDCARD + .8});\n'
           f'tl.fromTo("#end-h",{{opacity:0}},{{opacity:.8,duration:.3}},{ENDCARD + 1.2});\n')
    over = ""
    for k, (t0, t1, txt) in enumerate(STAMPS):
        over += (f'<div id="st{k}" style="position:absolute;left:96px;top:70px;font:600 34px Poppins;letter-spacing:.12em;'
                 f'color:#fff;opacity:0;text-shadow:0 2px 10px rgba(0,0,0,.95)">{txt}</div>')
        js += (f'tl.fromTo("#st{k}",{{opacity:0}},{{opacity:.92,duration:.25}},{t0});\n'
               f'tl.to("#st{k}",{{opacity:0,duration:.25}},{t1 - .25:.3f});\n')
    # voice-note cards: play icon, label, waveform bars
    for k, (t0, t1, label, *pos) in enumerate(NOTES):
        nx = pos[0] if pos else 1290
        bars = "".join(f'<i id="nb{k}-{b}" style="display:block;width:7px;height:44px;border-radius:4px;background:{GHOST_C};'
                       f'transform-origin:50% 50%"></i>' for b in range(22))
        icon = "&#9654;" if "Voice" in label else "&#9742;"
        over += (f'<div id="nc{k}" style="position:absolute;left:{nx}px;top:60px;width:540px;height:150px;border-radius:22px;'
                 f'background:rgba(10,14,22,.82);border:2px solid rgba(191,227,255,.35);opacity:0">'
                 f'<div style="position:absolute;left:24px;top:38px;width:74px;height:74px;border-radius:50%;background:{RED};'
                 f'color:#fff;font:800 34px/74px Poppins;text-align:center">{icon}</div>'
                 f'<div style="position:absolute;left:118px;top:22px;font:600 26px Poppins;color:{IVORY}">{label}</div>'
                 f'<div style="position:absolute;left:118px;top:68px;display:flex;gap:11px;align-items:center;height:56px">{bars}</div></div>')
        js += (f'tl.fromTo("#nc{k}",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.3,ease:"power2.out"}},{t0});\n'
               f'tl.to("#nc{k}",{{opacity:0,duration:.3}},{t1 - .3:.3f});\n')
        for b in range(22):
            per = .17 + .04 * ((b * 7) % 5)
            rep = max(1, int((t1 - t0) / per) - 1)
            hi = .45 + .5 * abs(((b * 13) % 11) / 10 - .3)
            js += (f'tl.fromTo("#nb{k}-{b}",{{scaleY:.2}},{{scaleY:{hi:.2f},duration:{per:.2f},repeat:{rep},yoyo:true,ease:"sine.inOut"}},{t0 + .05 * (b % 4):.3f});\n')
    over += f'<div id="fx" style="position:absolute;inset:0;background:#fff;opacity:0"></div>'
    for t0, col, pk in FLASHES:
        js += (f'tl.set("#fx",{{background:"{col}",opacity:{pk}}},{t0});\n'
               f'tl.to("#fx",{{opacity:0,duration:.3,ease:"power2.out"}},{t0 + .07:.3f});\n')
    over += (f'<div id="wm" style="position:absolute;right:60px;top:1020px;font:600 24px Poppins;color:#fff;opacity:.55;'
             f'text-shadow:0 2px 6px #000">@ishqkataweez</div>')
    js += f'tl.set("#wm",{{opacity:0}},{TITLE});\ntl.set("#wm",{{opacity:.55}},{TITLE_END});\ntl.set("#wm",{{opacity:0}},{ENDCARD});\n'
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;overflow:hidden;background:#050304}}
</style>
<div id="root" data-composition-id="shots" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{body}<div id="over" class="clip" data-start="0" data-duration="{END}" data-layout-ignore style="position:absolute;inset:0;pointer-events:none">{over}</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["shots"] = tl;
</script>
</template>
"""
    open(os.path.join(HERE, "compositions", "shots.html"), "w").write(html)
    return [s[0] for s in shots]

# ---- captions: up to 4 words, white, red keyword, ghost lines pale blue italic ---------
def chunks(text):
    groups, cur = [], []
    for w in text.split():
        cur.append(w)
        if len(cur) >= 4 or re.search(r"(\.\.\.|[.?!,])\**$", w):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups

def weight(g):
    s = " ".join(g)
    return len(s) + 6 * s.count("...")

fallbacks = []
def chunk_times(i, gs):
    """caption chunk starts: map each chunk to the Urdu word timings by character share"""
    ws = WORDS[i]
    tot = sum(weight(g) for g in gs)
    out, acc = [], 0
    n = len(ws)
    for g in gs:
        k = min(n - 1, int(round(acc / tot * n)))
        out.append(start[i] + ws[k][1])
        acc += weight(g)
    return out

def caption_comp():
    items, js, k = [], "", 0
    for i, (_, roman) in enumerate(LINES):
        gs = chunks(roman)
        ts = chunk_times(i, gs) + [start[i] + DUR[i]]
        for n, g in enumerate(gs):
            html = re.sub(r"\*([^*]+)\*", lambda m: f'<span class="hl">{m.group(1)}</span>', " ".join(g)).replace("*", "")
            if i in GHOST:
                html = re.sub(r'<span class="hl">|</span>', "", html)
            s = round(max(start[i], ts[n] - .04), 3)
            e = ts[n + 1] if n + 1 < len(gs) else min(start[i] + DUR[i] + .35, start[i + 1] - .03 if i + 1 < len(start) else 1e9)
            e = round(min(e, ENDCARD), 3)
            if s >= ENDCARD:
                break
            cls = "cap ghost" if i in GHOST else "cap"
            items.append(f'<div id="cap{k}" class="{cls}" style="opacity:0">{html}</div>')
            js += (f'tl.fromTo("#cap{k}",{{opacity:0,y:8}},{{opacity:1,y:0,duration:.08,ease:"power2.out"}},{s});\n'
                   f'tl.set("#cap{k}",{{opacity:0}},{max(s + .15, e - .06):.3f});\n')
            k += 1
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;pointer-events:none}}
.cap{{position:absolute;left:0;right:0;top:900px;text-align:center;font:800 58px/1.15 Poppins;color:#fff;padding:0 260px;
 -webkit-text-stroke:2px #000;paint-order:stroke fill;text-shadow:0 3px 12px rgba(0,0,0,.95)}}
.cap .hl{{color:{RED};-webkit-text-stroke:6px #000;text-shadow:0 0 14px #000,0 3px 12px #000}}
.cap.ghost{{color:{GHOST_C};font-style:italic;font-weight:600;letter-spacing:.02em}}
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

index = f"""<!doctype html>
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
"""
open(os.path.join(HERE, "index.html"), "w").write(index)
json.dump({"start": start, "dur": DUR, "end": END, "cuts": cuts, "title": TITLE, "endcard": ENDCARD,
           "ghost": [T(i, 0) for i in sorted(GHOST)],
           # the sewing machine running: [start, duration, gain]
           "machine": [[T(0, .15), DUR[0] * .8, .5], [T(1, 0, -.1), DUR[1] + .4, .8], [T(12, .55), DUR[12] * .45 + .3, .5],
                       [T(14, 0), DUR[14], .6], [T(16, .5), T(18, .3) - T(16, .5), .55], [T(24, 0), DUR[24], .6],
                       [T(33, 0), DUR[33] * .7, .5], [T(48, 0), T(50, .15) - T(48, 0), 1.0], [T(69, 0, -.1), DUR[69] + .4, .8],
                       [T(70, .2), DUR[70] * .8, .6]],
           "stings": [[TITLE + .2, .9], [T(12, .6), .6], [T(18, .3), .7], [T(21, .55), .7], [T(33, .6), .8], [T(46, .4), .8],
                      [T(51, .5), .9], [T(53, .4), .7], [T(71, .4), .8], [T(72, .6), .9], [ENDCARD + .1, .7]],
           "heart": [[T(15, 0), 4, .85], [T(32, 0), 5, .8], [T(45, 0), 5, .75], [T(70, 0), 5, .85]],
           "fire": [[T(23, .45), 4.0], [T(56, .45), 5.0]],
           "lift": [start[44], start[58]], "peace": [start[58], start[67]]},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1, "title", TITLE, TITLE_END, "endcard", ENDCARD)
