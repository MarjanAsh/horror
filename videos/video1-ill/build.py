"""Video #1, illustrated edit: "Usne Mohabbat Ka Taweez Karwaya... Part 1".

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
GAP = {7: 0.3, 8: 0.2, 10: 0.35, 11: 0.3, 14: 0.6, 15: 0.45}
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
    (0,               "s05_taweez",       1.15, 512, 760),
    (T(0, .40),       "s01_sana_fear",    1.0,  512, 700),
    (T(0, .78),       "s20_figure",       1.0,  512, 700),
    (T(1, 0),         "s02_faraz_face",   1.0,  512, 700),
    (T(1, .42),       "s06_gali_night",   1.0,  512, 900),
    (T(1, .75),       "s06_gali_night",   1.9,  420, 860),
    (T(2, 0),         "s07_sana_no",      1.0,  512, 700),
    (T(2, .55),       "s07_sana_no",      1.8,  690, 860),
    (T(3, 0),         "s02_faraz_face",   1.5,  512, 730),
    (T(3, .5),        "s08_faraz_away",   1.0,  512, 768),
    (T(4, 0),         "s09_baba_room",    1.15, 512, 990),
    (T(4, .55),       "s03_baba_face",    1.0,  512, 700),
    (T(5, 0),         "s03_baba_face",    1.6,  512, 500),
    (WT(5, 6, .45),   "s10_hair",         1.0,  512, 768),
    (WT(5, 9, .78),   "s11_photo",        1.0,  512, 733),
    (T(6, 0),         "s12_bedroom_night", 1.0, 512, 900),
    (WT(6, 6, .42) - .1, "s13_clock",        1.0,  512, 733),
    (T(6, .75),       "s13_clock",        1.6,  512, 733),
    (T(7, 0),         "s14_window",       1.0,  546, 700),
    (T(8, 0),         "s01_sana_fear",    1.5,  512, 665),
    (T(8, .5),        "s14_window",       1.7,  546, 614),
    (T(9, 0),         "s15_pillow",       1.0,  512, 800),
    (T(9, .33),       "s04_ammi_face",    1.0,  512, 700),
    (WT(9, 7, .55),   "s15_pillow",       1.8,  563, 1313),
    (T(10, 0),        "s16_fire",         1.0,  512, 768),
    (T(10, .55),      "s16_fire",         1.6,  512, 785),
    (T(11, 0),        "s17_faraz_house",  1.0,  512, 768),
    (WT(11, 6, .68),  "s17_faraz_house",  1.8,  409, 512),
    (T(12, 0),        "s18_faraz_floor",  1.0,  512, 700),
    (T(12, .35),      "s18_faraz_floor",  1.8,  477, 341),
    (T(12, .7),       "s19_wrist",        1.0,  512, 700),
    (T(13, 0),        "s19_wrist",        1.7,  443, 597),
    (T(13, .5),       "s05_taweez",       1.6,  512, 768),
    (T(14, 0),        "s13_clock",        1.25, 512, 733),
    (T(14, .3),       "s12_bedroom_night", 1.6, 324, 818),
    (T(14, .55),      "s01_sana_fear",    1.0,  512, 700),
    (WT(14, 14, .78), "s20_figure",       1.0,  512, 768),
    (T(15, 0),        "s20_figure",       2.0,  256, 222),
    (T(15, .42),      "s05_taweez",       1.3,  512, 768),
]
ENDCARD = T(15, .62)           # dark end card with the question + Part 2

# (time, colour, peak) - quick light flashes on the scares (like lightning)
FLASHES = [(T(0, .78), "#fff", .6), (T(4, .55), "#ff6a1a", .35), (T(7, 0), "#fff", .7), (T(8, .5), "#fff", .45),
           (WT(11, 6, .68), RED, .6), (T(12, .7), "#fff", .4), (WT(14, 14, .78), "#fff", .7), (T(15, 0), RED, .5)]
# (time, word, size) - big red words that punch in over the picture
POPS = [(WT(0, 11, .86), "JAAN", 170), (WT(2, 3, .22), "MANA", 170), (WT(5, 7, .5), "BAAL", 170), (WT(5, 10, .82), "TASVEER", 150),
        (T(7, .05), "SANAAA...", 130), (WT(9, 9, .6), "KAALA TAWEEZ", 104), (WT(10, 3, .5), "AAG", 190),
        (WT(11, 6, .72), "CHEEKH!", 160), (WT(14, 17, .9), "ANDAR", 170)]
COUNT = [(WT(6, 3, .5), "1"), (WT(6, 4, .6), "2"), (WT(6, 6, .7), "3")]
# (time, text) - small time stamp, top-left
STAMPS = [(T(1, 0), "RAAT 10:40 PM"), (T(2, 0), "AGLE DIN"), (T(4, 0), "SHEHAR SE BAHAR"), (T(6, 0), "TEEN DIN BAAD"), (T(7, 0), "RAAT 3:13 AM"),
          (T(9, 0), "SUBAH 7:05 AM"), (T(11, 0), "USI WAQT"), (T(14, 0), "RAAT 3:13 AM")]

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
             f'AWAAZ <span style="color:{RED}">KIS KI</span> THI?</div>'
             f'<div id="end-btn" style="position:absolute;left:290px;width:500px;top:960px;height:96px;border-radius:14px;background:{RED};'
             f'text-align:center;font:800 44px/96px Poppins;color:#fff">COMMENT • PART 2</div>'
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
MULTI = {"maine": 2, "3:13": 5, "uski": 2}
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
.cap .hl{{color:{RED}}}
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
           "clock": [T(6, 0), DUR[6]], "t313a": T(6, .5), "tvoice": T(7, 0), "aag": [T(10, 0), DUR[10]],
           "tcheekh": T(11, .68), "andar": T(14, 0), "tandar": T(14, .78), "tcta": ENDCARD},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1)
