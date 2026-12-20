"""Long video #1: "Uska Aakhri Voice Note" (landscape 1920x1080, ~5.8 min).

Full-frame illustrations (assets/shots/*.png, 1536x1024), one or two shots per voice line, a slow push
inside every shot, a title card after the hook, voice-note cards on the ghost messages, small time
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
GHOST = {10, 15, 42, 52, 74}

# ---- line timing -------------------------------------------------------------
SCENE = {7, 13, 17, 20, 24, 31, 35, 39, 43, 50, 53, 57, 64, 66, 69, 72, 75}
TITLE_GAP = 3.4
start, t = [], 0.5
for i, d in enumerate(DUR):
    if i:
        g = .32
        if i in SCENE: g = .85
        if i in GHOST or i - 1 in GHOST: g = .7
        if i == 2: g = TITLE_GAP
        t += g
    start.append(round(t, 3))
    t += d
END = round(t + 4.5, 2)

def T(i, frac=0.0, off=0.0):
    return round(start[i] + frac * DUR[i] + off, 3)

def WT(i, k):
    return round(start[i] + WORDS[i][min(k, len(WORDS[i]) - 1)][1], 3)

TITLE = round(start[1] + DUR[1] + .35, 3)
TITLE_END = round(start[2] - .25, 3)
ENDCARD = T(75, .42)

FONTFACE = """
@font-face{font-family:'Poppins';font-weight:800;src:url('assets/fonts/poppins-800.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('assets/fonts/poppins-600.woff2') format('woff2')}
"""

IMG = {k: v for k, v in (f[:-4].split("_", 1)[0:1] + [f[:-4]] for f in sorted(os.listdir(os.path.join(HERE, "assets", "shots"))))}
C = (768, 512)
# line -> list of (image, scale, focus_x, focus_y, frac): the first shot starts with the line, later
# ones at that fraction of the line. Focus in the image's own pixels (1536x1024).
SPEC = {
    0: [("h01", 1.0, *C, 0), ("h01", 1.6, 450, 330, .45)],
    1: [("h01", 1.8, 750, 540, 0)],
    2: [("h02", 1.0, *C, 0), ("h02", 1.45, 414, 470, .5)],
    3: [("h02", 1.5, 864, 450, 0)],
    4: [("h02", 1.15, 820, 420, 0), ("h02", 1.6, 1224, 220, .6)],
    5: [("h03", 1.0, *C, 0), ("h03", 1.6, 768, 300, .5)],
    6: [("h05", 1.0, *C, 0), ("h05", 1.7, 426, 760, .45)],
    7: [("h01", 1.0, *C, 0), ("h01", 1.5, 700, 500, .6)],
    8: [("h01", 1.8, 750, 540, 0)],
    9: [("h01", 2.2, 750, 540, 0)],
    10: [("h01", 1.6, 450, 330, 0)],
    11: [("h01", 1.25, 560, 420, 0)],
    12: [("h01", 1.9, 750, 540, 0)],
    13: [("h01", 1.2, 480, 380, 0)],
    14: [("h01", 1.0, *C, 0), ("h01", 1.7, 750, 540, .55)],
    15: [("h01", 1.9, 450, 330, 0)],
    16: [("h03", 1.5, 768, 300, 0)],
    17: [("h04", 1.0, *C, 0), ("h04", 1.6, 912, 330, .5)],
    18: [("h04", 1.7, 942, 600, 0)],
    19: [("h04", 1.5, 912, 330, 0)],
    20: [("h01", 1.0, *C, 0), ("h01", 1.7, 750, 540, .55)],
    21: [("h05", 1.0, *C, 0)],
    22: [("h05", 1.3, 700, 520, 0), ("h05", 1.9, 426, 780, .7)],
    23: [("h05", 1.2, 768, 450, 0)],
    24: [("h06", 1.0, *C, 0), ("h06", 1.35, 400, 380, .55)],
    25: [("h06", 1.55, 960, 300, 0)],
    26: [("h07", 1.0, *C, 0)],
    27: [("h07", 1.5, 1179, 480, 0)],
    28: [("h07", 1.7, 849, 200, 0)],
    29: [("h08", 1.0, *C, 0), ("h08", 1.6, 798, 600, .55)],
    30: [("h08", 1.5, 1128, 330, 0)],
    31: [("h09", 1.0, *C, 0)],
    32: [("h09", 1.5, 540, 327, 0)],
    33: [("h10", 1.0, *C, 0), ("h10", 1.55, 459, 342, .55)],
    34: [("h10", 1.6, 1314, 200, 0)],
    35: [("h11", 1.0, *C, 0), ("h11", 1.3, 708, 417, .5)],
    36: [("h11", 1.9, 1098, 327, 0)],
    37: [("h12", 1.0, *C, 0)],
    38: [("h12", 1.9, 990, 860, 0)],
    39: [("h13", 1.0, *C, 0), ("h13", 1.7, 580, 700, .6)],
    40: [("h13", 1.5, 564, 230, 0)],
    41: [("h13", 1.7, 580, 700, 0)],
    42: [("h13", 1.9, 564, 230, 0)],
    43: [("h13", 1.3, 954, 480, 0)],
    44: [("h14", 1.0, *C, 0)],
    45: [("h14", 1.6, 723, 375, 0), ("h14", 1.6, 753, 620, .55)],
    46: [("h14", 1.9, 723, 375, 0)],
    47: [("h15", 1.0, *C, 0)],
    48: [("h15", 1.5, 312, 520, 0)],
    49: [("h15", 1.5, 1032, 420, 0), ("h15", 1.15, *C, .6)],
    50: [("h16", 1.0, *C, 0), ("h16", 1.35, 810, 387, .6)],
    51: [("h16", 1.6, 810, 387, 0)],
    52: [("h16", 2.0, 810, 387, 0)],
    53: [("h17", 1.0, *C, 0), ("h17", 1.4, 744, 327, .55)],
    54: [("h17", 1.4, 744, 327, 0), ("h17", 1.6, 1254, 640, .5)],
    55: [("h18", 1.0, *C, 0), ("h18", 1.5, 918, 640, .55)],
    56: [("h18", 1.7, 918, 640, 0)],
    57: [("h19", 1.0, *C, 0)],
    58: [("h19", 1.5, 450, 360, 0)],
    59: [("h19", 1.6, 1050, 520, 0)],
    60: [("h21", 1.0, *C, 0), ("h21", 1.5, 528, 510, .5)],
    61: [("h21", 1.5, 1158, 390, 0)],
    62: [("h22", 1.0, *C, 0), ("h22", 1.5, 642, 540, .5)],
    63: [("h20", 1.0, *C, 0), ("h20", 1.5, 669, 420, .45)],
    64: [("h23", 1.0, *C, 0), ("h23", 1.6, 900, 760, .55)],
    65: [("h24", 1.0, *C, 0), ("h24", 1.4, 534, 537, .5)],
    66: [("h01", 1.0, *C, 0)],
    67: [("h02", 1.4, 414, 470, 0)],
    68: [("h02", 1.0, *C, 0), ("h02", 1.4, 864, 450, .55)],
    69: [("h25", 1.0, *C, 0)],
    70: [("h25", 1.7, 723, 850, 0)],
    71: [("h01", 1.6, 750, 540, 0)],
    72: [("h26", 1.0, *C, 0), ("h26", 1.5, 882, 507, .55)],
    73: [("h26", 1.6, 552, 297, 0)],
    74: [("h26", 1.8, 1287, 237, 0)],
    75: [("h26", 1.0, *C, 0)],
}
SHOTS = [(0, IMG["h01"], 1.0, *C)]
for i in range(len(LINES)):
    for k, (im, sc, fx, fy, fr) in enumerate(SPEC[i]):
        t0 = (start[i] - .12 if i else 0) if k == 0 else T(i, fr)
        if i == 0 and k == 0:
            continue
        SHOTS.append((round(t0, 3), IMG[im], sc, fx, fy))

# (time, colour, peak) - quick flashes: ghost lines and the big scares
FLASHES = [(T(i, 0, -.05), "#dbe8ff", .55) for i in sorted(GHOST)]
FLASHES += [(T(1, .55), "#fff", .35), (T(16, .65), "#fff", .4), (T(36, .3), "#fff", .3), (T(44, .55), "#fff", .5),
            (T(53, .5), "#fff", .7), (T(62, .55), "#fff", .45), (T(72, .5), "#dbe8ff", .5)]
# (start, end, text) - small time stamp, top-left
STAMPS = [(T(2, .05), T(2, .95), "SHAADI SE 7 DIN PEHLE"), (T(7, .3), T(8, .9), "RAAT 2:22"),
          (T(14, .2), T(15, .9), "AGLI RAAT · 2:22"), (T(20, .1), T(21, .9), "TEESRI RAAT · 2:22"),
          (T(31, .05), T(31, .95), "MEHNDI KA DIN"), (T(39, .55), T(40, .9), "2:22"),
          (T(69, .05), T(69, .95), "EK MAHINE BAAD"), (T(72, .1), T(72, 1, .3), "KAL RAAT · 2:22")]
# (start, end, label) - voice-note card, top-right
NOTES = [(T(8, .3), T(10, 1, .3), "Voice note · 2:22 AM"), (T(14, .65), T(15, 1, .3), "Voice note · 2:22 AM"),
         (T(20, .6), T(21, 1), "Voice note · 2:22 AM"), (T(40, .1), T(42, 1, .3), "Incoming call · 2:22 AM"),
         (T(73, .2), T(74, 1, .3), "Voice note · 2:22 AM", 90)]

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
             f'color:#fff;text-shadow:0 0 40px rgba(255,46,63,.35)">USKA AAKHRI <span style="color:{RED}">VOICE NOTE</span></div>'
             f'<div id="title-s" style="position:absolute;left:0;right:0;top:640px;text-align:center;font:600 38px Poppins;'
             f'letter-spacing:.3em;color:{IVORY};opacity:.7">RAAT 2:22</div></div>\n')
    js += (f'tl.fromTo("#title-k",{{opacity:0}},{{opacity:.75,duration:.5}},{TITLE + .1});\n'
           f'tl.fromTo("#title-t",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.7,ease:"power3.out"}},{TITLE + .2});\n'
           f'tl.fromTo("#title-s",{{opacity:0,y:20}},{{opacity:.7,y:0,duration:.5,ease:"power2.out"}},{TITLE + .8});\n'
           f'tl.to(["#title-k","#title-t","#title-s"],{{opacity:0,duration:.35}},{TITLE_END - .45:.3f});\n')
    # end card
    ed = round(END - ENDCARD, 3)
    body += (f'<div id="endcard" class="clip" data-start="{ENDCARD}" data-duration="{ed}" style="position:absolute;inset:0;'
             f'background:radial-gradient(ellipse at 50% 45%,#3a0d14 0%,#12060a 55%,#050304 100%)">'
             f'<div id="end-q" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:800 96px/1.1 Poppins;color:#fff">'
             f'KYA HIRA DOBARA <span style="color:{RED}">JAYEGI</span>?</div>'
             f'<div id="end-btn" style="position:absolute;left:690px;width:540px;top:560px;height:110px;border-radius:16px;background:{RED};'
             f'text-align:center;font:800 50px/110px Poppins;color:#fff">SUBSCRIBE</div>'
             f'<div id="end-h" style="position:absolute;left:0;right:0;top:720px;text-align:center;font:600 40px Poppins;color:{IVORY};opacity:.8">@ishqkataweez</div>'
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
           "rings": [T(7, .55), T(14, .45), T(39, .55), T(72, .45)],
           "stings": [[T(1, .55), .6], [TITLE + .2, .9], [T(16, .65), .7], [T(30, .75), .7], [T(36, .3), .6],
                      [T(44, .55), .9], [T(53, .5), 1.0], [T(62, .55), .8], [T(72, .5), .8], [ENDCARD + .1, .7]],
           "heart": [[T(35, 0), 4, .85], [T(47, 0), 6, .75], [T(57, 0), 4, .9]],
           "wind": [T(50, .45), 3.5]},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1, "title", TITLE, TITLE_END, "endcard", ENDCARD)
