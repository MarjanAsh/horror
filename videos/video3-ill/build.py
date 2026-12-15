"""Video #3, illustrated edit: "Usne Mohabbat Ka Taweez Karwaya... Part 3".

Full-frame flat-vector illustrations (assets/shots/*.png, 1024x1536), hard cuts every ~1.5-2.5 s
between wide shots and close-ups, a slow push inside every shot, flashes on the scares, big red pop
words, small time stamp top-left, small handle bottom-right, simple Poppins captions.

Reads timing.json (seconds per voice line), writes index.html, compositions/shots.html,
compositions/captions.html and schedule.json (for audio/mix.py).
Run: python3 build.py && python3 audio/mix.py && npx hyperframes render
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
RED, IVORY = "#ff2e3f", "#f4ead8"
LINES = json.load(open(os.path.join(HERE, "lines.json")))
DUR = json.load(open(os.path.join(HERE, "timing.json")))

# ---- line timing -------------------------------------------------------------
GAP = {1: .35, 5: .3, 6: .3, 7: .35, 9: .25, 10: .3, 11: .4, 13: .25, 15: .45, 16: .3, 17: .5, 18: .3, 19: .45}
start, t = [], 0.3
for i, d in enumerate(DUR):
    t += GAP.get(i, 0.18) if i else 0
    start.append(round(t, 3))
    t += d
END = round(t + 3.0, 2)

WORDS = json.load(open(os.path.join(HERE, "words.json"))) if os.path.exists(os.path.join(HERE, "words.json")) else None

def WT(i, k, frac=0.0):
    """absolute start time of the k-th spoken word of line i (falls back to a fraction of the line)"""
    if WORDS and k < len(WORDS[i]):
        return round(start[i] + WORDS[i][k][1], 3)
    return T(i, frac)

def T(i, frac=0.0, off=0.0):
    """absolute time at a fraction of voice line i"""
    return round(start[i] + frac * DUR[i] + off, 3)

FONTFACE = """
@font-face{font-family:'Poppins';font-weight:800;src:url('assets/fonts/poppins-800.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('assets/fonts/poppins-600.woff2') format('woff2')}
"""

# ---- shot list -----------------------------------------------------------------
# (time, image, scale, focus_x, focus_y) - focus in the image's own pixels (1024x1536).
# The focus point is framed at the centre-ish of the screen; scale 1 = whole picture.
SHOTS = [
    (0,               "p04_maulvi",       1.0,  512, 760),
    (WT(0, 4),        "p05_two_taweez",   1.8,  700, 768),
    (WT(0, 7),        "s01_sana_fear",    1.0,  512, 700),
    (WT(0, 13),       "s01_sana_fear",    1.8,  512, 640),
    (T(1, 0),         "q01_hideout",      1.25, 420, 900),
    (WT(1, 6),        "q01_hideout",      1.0,  512, 768),
    (T(2, 0),         "q01_hideout",      1.6,  700, 470),
    (WT(2, 4),        "q02_ashes_chappal", 1.0, 512, 768),
    (WT(2, 9),        "q02_ashes_chappal", 1.8, 680, 920),
    (T(3, 0),         "q03_photo_wall",   1.0,  512, 768),
    (WT(3, 3),        "q03_photo_wall",   1.5,  512, 700),
    (T(4, 0),         "q03_photo_wall",   2.2,  420, 600),
    (WT(4, 5),        "q03_photo_wall",   2.8,  600, 760),
    (T(5, 0),         "p09_sana_mouth",   1.0,  460, 700),
    (WT(5, 3),        "p09_sana_mouth",   1.4,  460, 640),
    (T(6, 0),         "q03_photo_wall",   3.0,  500, 390),
    (T(7, 0),         "q04_faraz_corner", 1.0,  512, 768),
    (WT(7, 7),        "q04_faraz_corner", 1.8,  444, 1080),
    (T(8, 0),         "q04_faraz_corner", 1.8,  380, 1000),
    (WT(8, 6),        "q04_faraz_corner", 2.0,  460, 620),
    (T(9, 0),         "q04_faraz_corner", 2.2,  444, 470),
    (WT(9, 4),        "q05_faraz_eyes",   1.0,  512, 700),
    (T(10, 0),        "q05_faraz_eyes",   1.5,  495, 600),
    (WT(10, 5),       "q05_faraz_eyes",   2.0,  495, 530),
    (T(11, 0),        "q06_maulvi_recite", 1.0, 512, 768),
    (WT(11, 8),       "q06_maulvi_recite", 1.6, 260, 450),
    (T(12, 0),        "q04_faraz_corner", 2.4,  444, 1090),
    (WT(12, 6),       "q06_maulvi_recite", 1.6, 630, 430),
    (T(13, 0),        "q07_river",        1.0,  512, 768),
    (WT(13, 4),       "q07_river",        1.6,  512, 820),
    (T(14, 0),        "q07_river",        2.0,  512, 1150),
    (WT(14, 8),       "q04_faraz_corner", 2.0,  444, 600),
    (T(15, 0),        "q08_faraz_sorry",  1.0,  512, 820),
    (WT(15, 6),       "q08_faraz_sorry",  1.7,  430, 650),
    (T(16, 0),        "q09_sana_sleep",   1.0,  512, 768),
    (WT(16, 7),       "q09_sana_sleep",   1.5,  400, 820),
    (T(17, 0),        "s04_ammi_face",    1.0,  512, 700),
    (WT(17, 4),       "q10_third_taweez", 1.0,  512, 768),
    (T(18, 0),        "q10_third_taweez", 2.0,  461, 1000),
    (T(19, 0),        "q10_third_taweez", 1.3,  480, 950),
]
ENDCARD = T(19, .6)            # dark end card with the question + Part 4

# (time, colour, peak) - quick light flashes on the scares (like lightning)
FLASHES = [(WT(0, 13), RED, .45), (WT(4, 5), "#fff", .5), (T(6, 0), "#fff", .7), (WT(8, 9), RED, .45),
           (WT(9, 4), "#fff", .65), (WT(10, 9), RED, .5), (WT(11, 9), "#fff", .5), (WT(17, 8), "#fff", .55),
           (WT(18, 5), RED, .6)]
# (time, word, size) - big red words that punch in over the picture
POPS = [(WT(0, 13), "JAAN", 200), (WT(4, 5), "AANKHEIN", 150), (T(6, .05), "SANAAA...", 130),
        (WT(9, 5), "SAFAID", 170), (WT(15, 9), "MAAFI", 180), (WT(17, 8), "TEESRA", 170), (WT(18, 5), "KAALA", 200)]
COUNT = []
# (time, text) - small time stamp, top-left
STAMPS = [(T(0, 0), "AGLE DIN"), (T(1, 0), "USI RAAT"), (T(15, 0), "AGLI SUBAH"), (T(17, 0), "SUBAH")]

def frame_xy(s, fx, fy):
    tx = min(0, max(W - W * s, W / 2 - fx * s))
    ty = min(0, max(H - H * s, H * .45 - fy * s))
    return round(tx, 1), round(ty, 1)

def shots_comp():
    body, js = "", ""
    shots = sorted(SHOTS) + [(ENDCARD, None, 1, 0, 0)]
    for k, (t0, img, sc, ix, iy) in enumerate(shots[:-1]):
        t1 = shots[k + 1][0]
        d = round(t1 - t0, 3)
        fx, fy = ix * 1.25 - 100, iy * 1.25          # image px -> frame px (cover, centred)
        x0, y0 = frame_xy(sc, fx, fy)
        s2 = round(sc * 1.07, 3)
        x1, y1 = frame_xy(s2, fx, fy)
        body += (f'<div id="sh{k}" class="clip" data-start="{t0}" data-duration="{d}" style="position:absolute;inset:0;overflow:hidden">'
                 f'<div id="sh{k}-cam" style="position:absolute;left:0;top:0;width:{W}px;height:{H}px">'
                 f'<img src="assets/shots/{img}.png" alt="" style="position:absolute;left:-100px;top:0;width:1280px;height:1920px"></div></div>\n')
        js += (f'tl.set("#sh{k}-cam",{{transformOrigin:"0 0",scale:{sc},x:{x0},y:{y0}}},{t0});\n'
               f'tl.to("#sh{k}-cam",{{scale:{s2},x:{x1},y:{y1},duration:{max(.1, d - .02):.3f},ease:"none"}},{t0});\n')
    # end card
    ed = round(END - ENDCARD, 3)
    body += (f'<div id="endcard" class="clip" data-start="{ENDCARD}" data-duration="{ed}" style="position:absolute;inset:0;'
             f'background:radial-gradient(ellipse at 50% 45%,#3a0d14 0%,#12060a 55%,#050304 100%)">'
             f'<div id="end-q" style="position:absolute;left:120px;right:120px;top:700px;text-align:center;font:800 92px/1.1 Poppins;color:#fff">'
             f'TEESRA TAWEEZ <span style="color:{RED}">KIS NE</span> RAKHA?</div>'
             f'<div id="end-btn" style="position:absolute;left:290px;width:500px;top:960px;height:96px;border-radius:14px;background:{RED};'
             f'text-align:center;font:800 44px/96px Poppins;color:#fff">COMMENT • PART 4</div>'
             f'<div id="end-h" style="position:absolute;left:0;right:0;top:1100px;text-align:center;font:600 38px Poppins;color:{IVORY};opacity:.8">@ishqkataweez</div>'
             f'</div>\n')
    js += (f'tl.fromTo("#end-q",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{ENDCARD + .1});\n'
           f'tl.fromTo("#end-btn",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{ENDCARD + .55});\n'
           f'tl.fromTo("#end-h",{{opacity:0}},{{opacity:.8,duration:.3}},{ENDCARD + .9});\n')
    over = ""
    # time stamps
    stamps = STAMPS + [(ENDCARD, None)]
    for k, (t0, txt) in enumerate(stamps[:-1]):
        t1 = stamps[k + 1][0]
        over += (f'<div id="st{k}" style="position:absolute;left:110px;top:300px;font:600 30px Poppins;letter-spacing:.06em;'
                 f'color:#fff;opacity:0;text-shadow:0 2px 8px rgba(0,0,0,.9)">{txt}</div>')
        js += f'tl.set("#st{k}",{{opacity:.9}},{t0});\ntl.set("#st{k}",{{opacity:0}},{t1});\n'
    # pop words + counter
    for k, (t0, word, size) in enumerate(POPS + [(a, b, 260) for a, b in COUNT]):
        over += (f'<div id="pop{k}" style="position:absolute;left:0;right:0;top:{560 if size < 200 else 420}px;text-align:center;'
                 f'font:800 {size}px/1 Poppins;color:{RED};-webkit-text-stroke:5px #1a0306;paint-order:stroke fill;'
                 f'text-shadow:0 8px 30px rgba(0,0,0,.7);opacity:0">{word}</div>')
        hold = .13 if size == 260 else .75
        js += (f'tl.fromTo("#pop{k}",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:.12,ease:"expo.out"}},{t0});\n'
               f'tl.to("#pop{k}",{{opacity:0,duration:.1}},{t0 + hold:.3f});\n')
    # flashes
    over += f'<div id="fx" style="position:absolute;inset:0;background:#fff;opacity:0"></div>'
    for t0, col, pk in FLASHES:
        js += (f'tl.set("#fx",{{background:"{col}",opacity:{pk}}},{t0});\n'
               f'tl.to("#fx",{{opacity:0,duration:.25,ease:"power2.out"}},{t0 + .07:.3f});\n')
    # handle, bottom-right, like a watermark
    over += (f'<div id="wm" style="position:absolute;right:140px;top:1600px;font:600 26px Poppins;color:#fff;opacity:.6;'
             f'text-shadow:0 2px 6px #000">@ishqkataweez</div>')
    js += f'tl.set("#wm",{{opacity:0}},{ENDCARD});\n'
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

# ---- captions: 2-3 words, white, red keyword ------------------------------------
def chunks(text):
    groups, cur = [], []
    for w in text.split():
        cur.append(w)
        if len(cur) >= 3 or re.search(r"(\.\.\.|[.?!,])$", w.replace("*", "")):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups

def weight(g):
    s = " ".join(g)
    return len(s) + 6 * s.count("...")

# Roman caption words that the Urdu voice says as more than one word
MULTI = {"maine": 2, "3:13": 5, "uski": 2, "unka": 2, "usne": 2, "tumne": 2, "behosh": 2, "legi": 2, "chhodungi": 2, "uske": 2}
def chunk_times(i, gs):
    """start time of each caption chunk of line i, from the voice's own word timings"""
    ws = WORDS[i] if WORDS else []
    counts = [[MULTI.get(re.sub(r"[^\w:]", "", w.replace("*", "")).lower(), 1) for w in g] for g in gs]
    if ws and sum(map(sum, counts)) == len(ws):
        out, k = [], 0
        for c in counts:
            out.append(start[i] + ws[k][1]); k += sum(c)
        return out
    if WORDS:
        print("caption fallback (word count mismatch) on line", i, sum(map(sum, counts)), len(ws))
    tot = sum(weight(g) for g in gs); out, t0 = [], start[i]
    for g in gs:
        out.append(t0); t0 += DUR[i] * weight(g) / tot
    return out

def caption_comp():
    items, js, k = [], "", 0
    for i, (_, roman) in enumerate(LINES):
        gs = chunks(roman)
        ts = chunk_times(i, gs) + [start[i] + DUR[i]]
        for n, g in enumerate(gs):
            html = re.sub(r"\*([^*]+)\*", lambda m: f'<span class="hl">{m.group(1)}</span>', " ".join(g)).replace("*", "")
            s = round(max(start[i], ts[n] - .04), 3)
            e = ts[n + 1] if n + 1 < len(gs) else (start[i + 1] - .02 if i + 1 < len(start) else ts[n + 1] + .3)
            e = round(min(e, ENDCARD), 3)
            if s >= ENDCARD:
                break
            items.append(f'<div id="cap{k}" class="cap" style="opacity:0">{html}</div>')
            js += (f'tl.fromTo("#cap{k}",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.08,ease:"power2.out"}},{s});\n'
                   f'tl.set("#cap{k}",{{opacity:0}},{max(s + .15, e - .05):.3f});\n')
            k += 1
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;pointer-events:none}}
.cap{{position:absolute;left:0;right:0;top:1160px;text-align:center;font:800 60px/1.15 Poppins;color:#fff;padding:0 140px;
 -webkit-text-stroke:2px #000;paint-order:stroke fill;text-shadow:0 3px 12px rgba(0,0,0,.95)}}
.cap .hl{{color:{RED};-webkit-text-stroke:7px #000;text-shadow:0 0 14px #000,0 3px 12px #000}}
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
json.dump({"start": start, "dur": DUR, "end": END, "cuts": cuts,
           "clock": [T(3, 0), DUR[3] + DUR[4]], "t313a": WT(4, 5), "tvoice": T(6, 0), "aag": None,
           "tcheekh": WT(11, 9), "andar": T(8, 0), "tandar": WT(9, 5), "tcta": ENDCARD,
           "stings": [[WT(0, 13), .6], [WT(17, 8), .8], [WT(18, 5), .9]]},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1)
