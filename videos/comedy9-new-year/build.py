"""Comedy short #9: "Naya saal" (New Year's Eve build-up, the ghost is scared of the fireworks).

Same builder as comedy #4-#7: full-frame illustrations (assets/shots/*.png, 1024x1536), hard cuts with a
slow push, flashes, red pop words, time stamp, Poppins captions. Writes index.html, compositions/*.html and
schedule.json (for audio/mix.py). Run: python3 build.py && python3 audio/mix.py && npx hyperframes render
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
RED, IVORY = "#ff2e3f", "#f4ead8"
LINES = json.load(open(os.path.join(HERE, "lines.json")))
DUR = json.load(open(os.path.join(HERE, "timing.json")))

# ---- line timing -------------------------------------------------------------
GAP = {4: .35, 5: .45, 6: .55, 7: .3}
start, t = [], 0.3
for i, d in enumerate(DUR):
    t += GAP.get(i, 0.18) if i else 0
    start.append(round(t, 3))
    t += d
END = round(t + .5 + 2.4, 2)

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
    (0,               "n01_new_year_night",   1.0,  512, 768),
    (WT(0, 4),        "n01_new_year_night",   1.4,  450, 650),
    (T(1, 0),         "n02_taiyari",          1.0,  512, 768),
    (WT(2, 3),        "n02_taiyari",          1.4,  470, 700),
    (T(3, 0),         "n03_thand",            1.0,  512, 768),
    (WT(3, 6),        "n03_thand",            1.35, 420, 600),
    (T(4, 0),         "n04_countdown",        1.0,  512, 850),
    (WT(4, 2),        "n04_countdown",        1.4,  512, 330),
    (WT(5, 4),        "n05_dhamaaka",         1.0,  512, 768),
    (T(6, 0),         "n06_kambal",           1.0,  512, 768),
    (WT(6, 6),        "n06_kambal",           1.4,  560, 860),
    (T(7, 0),         "n07_naya_saal",        1.0,  512, 768),
    (WT(7, 6),        "n07_naya_saal",        1.3,  600, 800),
]
ENDCARD = T(7, 1.0, .5)        # end card: happy new year

BOOM = WT(5, 4)
# (time, colour, peak) - quick light flashes (firework colours on the boom)
FLASHES = [(BOOM, "#ffd23f", .75), (round(BOOM + .4, 3), "#ff3d8b", .5), (round(BOOM + .8, 3), "#3dffa0", .4)]
# (time, word, size) - big red words that punch in over the picture
POPS = [(BOOM, "DHAMAAKA!", 135), (WT(7, 8), "NAYA SAAL!", 140)]
COUNT = [(WT(4, 0), "3"), (WT(4, 1), "2"), (WT(4, 2), "1")]
# (time, text) - small time stamp, top-left
STAMPS = [(0.25, "31 DEC · 11:45 PM"), (T(3, 0), "11:59 PM"), (BOOM, "12:00 AM")]
SHAKE = BOOM                     # the firework boom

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
             f'<div id="end-q" style="position:absolute;left:80px;right:80px;top:560px;text-align:center;font:800 84px/1.12 Poppins;color:#fff">'
             f'NAYA SAAL<br><span style="color:{RED}">MUBARAK</span><br>HO!</div>'
             f'<div id="end-btn" style="position:absolute;left:290px;width:500px;top:1000px;height:96px;border-radius:14px;background:{RED};'
             f'text-align:center;font:800 44px/96px Poppins;color:#fff">COMMENT KARO</div>'
             f'<div id="end-h" style="position:absolute;left:0;right:0;top:1140px;text-align:center;font:600 38px Poppins;color:{IVORY};opacity:.8">@ishqkataweez</div>'
             f'</div>\n')
    js += (f'tl.fromTo("#end-q",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35,ease:"power3.out"}},{ENDCARD + .1});\n'
           f'tl.fromTo("#end-btn",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2)"}},{ENDCARD + .55});\n'
           f'tl.fromTo("#end-h",{{opacity:0}},{{opacity:.8,duration:.3}},{ENDCARD + .9});\n')
    js += "".join(f'tl.to("#shots-wrap",{{x:{dx},y:{dy},duration:.04,ease:"none"}},{SHAKE + k * .04:.3f});\n'
                  for k, (dx, dy) in enumerate([(-26, 14), (22, -18), (-16, 10), (12, -8), (-6, 4), (0, 0)]))
    body = f'<div id="shots-wrap" style="position:absolute;inset:0">{body}</div>'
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
MULTI = {"ups": 3, "padega": 2, "uska": 2, "maine": 2, "3:13": 5, "uski": 2, "unka": 2, "usne": 2, "tumne": 2, "behosh": 2, "legi": 2, "chhodungi": 2, "uske": 2, "jayegi": 2, "lega": 2}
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
           "reveal": None, "thunder": None, "rumble": None, "creak": None,
           "powerdown": None, "boing": None, "ding": None, "sting": round(T(3, 0, .3), 3), "buzz": None, "fireworks": [BOOM, ENDCARD],
           "throw": None, "smack": None, "flee": round(WT(6, 6) - .3, 3), "trombone": None,
           "ticks": [round(T(3, 0) + k * .6, 2) for k in range(int((T(4, 0) - T(3, 0)) / .6))] + [WT(4, k) for k in range(3)],
           "click": None, "tboing": round(ENDCARD + .2, 3)},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "shots", len(cuts) - 1)
