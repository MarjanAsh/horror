"""Builds the HyperFrames project for video #1: "Usne Mohabbat Ka Taweez Karwaya... Part 1".

Reads timing.json (per-line voice durations), writes index.html + compositions/*.html.
Run: python3 build.py
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "brand")); sys.path.insert(0, os.path.join(HERE, "..", "..", "characters"))
# pull the taweez icon + its SVG defs from the brand builder (first part of the file only)
src = open(os.path.join(HERE, "..", "..", "brand", "build.py")).read()
exec(src[: src.index("def place")], globals())  # defines RED, GOLD, IVORY, DEFS, taweez

W, H = 1080, 1920
LINES = json.load(open(os.path.join(HERE, "lines.json")))
DUR = json.load(open(os.path.join(HERE, "timing.json")))  # seconds per line wav

# ---- line timing -----------------------------------------------------------
GAP = {7: 0.3, 8: 0.2, 10: 0.35, 11: 0.3, 14: 0.6, 15: 0.45}
start, t = [], 0.3
for i, d in enumerate(DUR):
    t += GAP.get(i, 0.18) if i else 0
    start.append(round(t, 3))
    t += d
END = round(t + 2.6, 2)

# scene -> first line index
SCENES = [("hook", 0), ("gali", 1), ("baba", 4), ("clock", 6), ("voice", 7), ("takiya", 9),
          ("aag", 10), ("cheekh", 11), ("andar", 14), ("cta", 15)]
bounds = []
for k, (sid, li) in enumerate(SCENES):
    s = 0 if k == 0 else round(start[li] - 0.3, 3)
    bounds.append([sid, s])
for k in range(len(bounds)):
    e = END if k == len(bounds) - 1 else bounds[k + 1][1]
    bounds[k].append(round(e - bounds[k][1], 3))
B = {sid: (s, d) for sid, s, d in bounds}

def LF(i, sid, frac):
    """time at a fraction of line i, local to scene sid"""
    return round(start[i] + frac * DUR[i] - B[sid][0], 3)

def L(i, sid, off=0.0):
    """time of line i, local to scene sid"""
    return round(start[i] - B[sid][0] + off, 3)

FONTFACE = """
@font-face{font-family:'Cinzel Decorative';font-weight:900;src:url('assets/fonts/cinzel-900.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:800;src:url('assets/fonts/poppins-800.woff2') format('woff2')}
@font-face{font-family:'Poppins';font-weight:600;src:url('assets/fonts/poppins-600.woff2') format('woff2')}
"""

def char(id_, name, x, y, w, extra_style=""):
    h = round(w * 1120 / 600)
    return (f'<img id="{id_}" src="assets/chars/{name}.png" alt="" '
            f'style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra_style}">')

def svgbg(id_, body, extra=""):
    return (f'<svg id="{id_}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'style="position:absolute;left:0;top:0;{extra}">{DEFS}{body}</svg>')

def taweez_svg(id_, x, y, size, rot=-6, extra=""):
    return (f'<svg id="{id_}" viewBox="0 0 400 420" width="{size}" height="{round(size*1.05)}" overflow="visible" '
            f'style="position:absolute;left:{x}px;top:{y}px;overflow:visible;{extra}">{DEFS}{taweez(0,0,1,rot)}</svg>')

def vignette(id_):
    return (f'<div id="{id_}" data-layout-ignore style="position:absolute;inset:0;pointer-events:none;'
            f'background:radial-gradient(ellipse 75% 60% at 50% 45%,rgba(0,0,0,0) 45%,rgba(0,0,0,.85) 100%)"></div>')

def stars(seed, n=40, ymax=700):
    import random
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,ymax)}" r="{r.uniform(1,2.6):.1f}" fill="#f3e9dc" opacity="{r.uniform(.25,.8):.2f}"/>' for _ in range(n))

def flicker(sel, t0, dur, lo=.55, hi=1, period=.18):
    n = max(1, int(dur / period) - 1)
    return f'tl.fromTo("{sel}",{{opacity:{hi}}},{{opacity:{lo},duration:{period},ease:"sine.inOut",yoyo:true,repeat:{n}}},{t0});\n'

def shake(sel, t0, n=8, amp=14, step=.04):
    js = ""
    for k in range(n):
        dx = amp * (1 if k % 2 == 0 else -1) * (1 - k / n)
        js += f'tl.to("{sel}",{{x:{dx:.1f},y:{-dx/2:.1f},duration:{step},ease:"none"}},{t0 + k*step:.3f});\n'
    js += f'tl.to("{sel}",{{x:0,y:0,duration:{step},ease:"none"}},{t0 + n*step:.3f});\n'
    return js

# ---- scenes ----------------------------------------------------------------
def scene_hook(sid):
    d = B[sid][1]
    body = svgbg(f"{sid}-bg", f'<rect width="{W}" height="{H}" fill="#0b0306"/>'
                 f'<ellipse cx="540" cy="860" rx="520" ry="620" fill="#4a0712" opacity=".55" filter="url(#softglow)"/>')
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += taweez_svg(f"{sid}-tz", 190, 470, 700, rot=-6)
    body += char(f"{sid}-ladki", "biwi_darr", 40, 1020, 420, "opacity:.0")
    body += '</div>'
    body += (f'<div id="{sid}-kicker" style="position:absolute;left:0;right:0;top:360px;text-align:center;'
             f'font:800 46px Poppins;letter-spacing:.16em;color:{GOLD}">RAAT 3:13 KA SACH</div>')
    body += vignette(f"{sid}-vig")
    js = (f'tl.fromTo("#{sid}-cam",{{scale:1.0}},{{scale:1.12,duration:{d:.2f},ease:"power1.inOut",transformOrigin:"50% 40%"}},0);\n'
          f'tl.fromTo("#{sid}-tz",{{rotation:-4}},{{rotation:4,duration:1.6,ease:"sine.inOut",yoyo:true,repeat:{max(0,int(d/1.6)-1)},transformOrigin:"50% 0%"}},0);\n'
          f'tl.fromTo("#{sid}-ladki",{{opacity:0,x:-60}},{{opacity:.9,x:0,duration:1.2,ease:"power3.out"}},{L(0,sid,1.8)});\n'
          f'tl.fromTo("#{sid}-kicker",{{opacity:1}},{{opacity:0,duration:.4,ease:"power2.in"}},{max(.5,d-0.6):.2f});\n')
    return body, js

def houses():
    g = '<rect width="1080" height="1920" fill="url(#skyN)"/>'
    g += stars(7) + '<circle cx="820" cy="300" r="90" fill="#f3e9dc" opacity=".9" filter="url(#glow)"/><circle cx="790" cy="285" r="88" fill="#1a1530"/>'
    g += ('<path d="M0,820 L0,560 L160,560 L160,500 L300,500 L300,620 L420,620 L420,540 L560,540 L560,700 L680,700 L680,520 L860,520 L860,640 L1080,640 L1080,820Z" fill="#0d0a18"/>'
          '<rect x="0" y="820" width="1080" height="1100" fill="#110d1c"/><rect x="0" y="1560" width="1080" height="360" fill="#191324"/>'
          '<rect x="200" y="580" width="40" height="50" fill="#e8b04a" opacity=".55"/><rect x="740" y="580" width="40" height="50" fill="#e8b04a" opacity=".35"/>'
          '<rect x="930" y="430" width="14" height="1140" fill="#2a2236"/><path d="M944,440 q60,0 70,40" stroke="#2a2236" stroke-width="12" fill="none"/>')
    return g

SKY = ('<defs><linearGradient id="skyN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c26"/><stop offset="1" stop-color="#2a1030"/></linearGradient>'
       '<radialGradient id="lampG"><stop offset="0" stop-color="#ffd27a" stop-opacity=".7"/><stop offset="1" stop-color="#ffd27a" stop-opacity="0"/></radialGradient></defs>')

def scene_gali(sid):
    d = B[sid][1]
    body = svgbg(f"{sid}-bg", SKY + houses() + '<ellipse id="gali-lamp" cx="1010" cy="500" rx="300" ry="420" fill="url(#lampG)"/>')
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += char(f"{sid}-faraz", "miya_normal", 30, 640, 520)
    body += char(f"{sid}-faraz2", "miya_hasna", 30, 640, 520, "opacity:0")
    body += char(f"{sid}-sana", "biwi_normal", 560, 660, 500)
    body += char(f"{sid}-sana2", "biwi_gussa", 560, 660, 500, "opacity:0")
    body += '</div>' + vignette(f"{sid}-vig")
    js = (f'tl.fromTo("#{sid}-cam",{{scale:1.08,x:-40}},{{scale:1.0,x:0,duration:{d:.2f},ease:"power1.inOut"}},0);\n'
          f'tl.fromTo("#{sid}-sana,#{sid}-sana2",{{x:180}},{{x:0,duration:1.4,ease:"expo.out"}},0.1);\n'
          + flicker("#gali-lamp", 0, d, .35, .9, .22) +
          f'tl.fromTo("#{sid}-sana2",{{opacity:0}},{{opacity:1,duration:.15}},{L(2,sid,.2)});\n'
          f'tl.fromTo("#{sid}-faraz",{{opacity:1}},{{opacity:0,duration:.15}},{L(3,sid)});\n'
          f'tl.set("#{sid}-faraz2",{{opacity:0,x:0}},0);\n'
          f'tl.to("#{sid}-faraz2",{{opacity:1,duration:.15}},{L(3,sid)});\n'
          f'tl.to("#{sid}-faraz2",{{x:-420,opacity:0,duration:.9,ease:"power3.in"}},{LF(3,sid,.75)});\n')
    return body, js

def candle(x, y, s, k):
    return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-18" y="0" width="36" height="110" rx="6" fill="#e9dcc0"/>'
            f'<ellipse class="flame{k}" cx="0" cy="-22" rx="14" ry="30" fill="#ffb347" filter="url(#glow)"/>'
            f'<ellipse cx="0" cy="-16" rx="6" ry="14" fill="#fff4c8"/></g>')

def scene_baba(sid):
    d = B[sid][1]
    g = '<rect width="1080" height="1920" fill="#120806"/>'
    g += '<ellipse cx="540" cy="1100" rx="600" ry="700" fill="#5a1a0a" opacity=".45" filter="url(#softglow)"/>'
    g += '<rect x="0" y="1500" width="1080" height="420" fill="#1c0d08"/>'
    g += ''.join(candle(x, y, s, k % 3) for k, (x, y, s) in enumerate([(130, 1420, 1.2), (250, 1470, .9), (860, 1430, 1.1), (960, 1480, .8), (540, 1560, .7)]))
    body = svgbg(f"{sid}-bg", g + smoke(W, H, 8, 11))
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += char(f"{sid}-baba", "jadugar_shaitani", 190, 420, 700)
    # the two things he asks for
    body += (f'<div id="{sid}-hair" style="position:absolute;left:90px;top:1330px;width:340px;height:200px">'
             f'<svg viewBox="0 0 340 200" width="340" height="200"><path d="M10,170 C80,10 140,190 200,60 S300,20 330,120" stroke="#1a1010" stroke-width="7" fill="none"/>'
             f'<path d="M20,180 C90,30 150,200 210,80 S310,40 330,150" stroke="#2b1a14" stroke-width="5" fill="none"/>'
             f'<path d="M5,150 C60,40 160,170 220,40" stroke="#120a08" stroke-width="5" fill="none"/></svg></div>')
    body += (f'<div id="{sid}-photo" style="position:absolute;left:640px;top:1250px;width:330px;height:390px;background:#f3e9dc;'
             f'padding:18px 18px 70px;box-shadow:0 20px 40px rgba(0,0,0,.6)"><div style="width:100%;height:100%;overflow:hidden;background:#d9c7a6">'
             f'<img src="assets/chars/biwi_normal.png" alt="" style="width:300px;margin:-10px 0 0 -3px"></div></div>')
    body += '</div>' + vignette(f"{sid}-vig")
    js = (f'tl.fromTo("#{sid}-cam",{{scale:1.0}},{{scale:1.1,duration:{d:.2f},ease:"power1.inOut",transformOrigin:"50% 35%"}},0);\n'
          f'tl.fromTo("#{sid}-baba",{{opacity:0,y:40}},{{opacity:1,y:0,duration:1.4,ease:"expo.out"}},0.2);\n'
          + "".join(flicker(f"#{sid}-bg .flame{k}", 0, d, .5, 1, .13 + k * .04) for k in range(3)) +
          f'tl.fromTo("#{sid}-hair",{{opacity:0,y:40,rotation:-8}},{{opacity:1,y:0,rotation:0,duration:.6,ease:"expo.out"}},{LF(5,sid,.55)});\n'
          f'tl.fromTo("#{sid}-photo",{{opacity:0,y:60,rotation:12}},{{opacity:1,y:0,rotation:5,duration:.6,ease:"expo.out"}},{LF(5,sid,.86)});\n')
    return body, js

def bedroom(clock=True):
    g = '<rect width="1080" height="1920" fill="#0c0a16"/>'
    g += ('<rect x="560" y="330" width="380" height="520" fill="#1d2a4a"/><rect x="560" y="330" width="380" height="520" fill="none" stroke="#2a2036" stroke-width="22"/>'
          '<line x1="750" y1="330" x2="750" y2="850" stroke="#2a2036" stroke-width="14"/><line x1="560" y1="590" x2="940" y2="590" stroke="#2a2036" stroke-width="14"/>'
          '<circle cx="840" cy="440" r="56" fill="#f3e9dc" opacity=".85" filter="url(#glow)"/>'
          '<rect x="0" y="1380" width="1080" height="540" fill="#140f1e"/>'
          '<rect x="60" y="1240" width="620" height="260" rx="20" fill="#3a2a40"/><rect x="80" y="1200" width="200" height="90" rx="40" fill="#e9e0d4"/>')
    return g

def scene_clock(sid):
    d = B[sid][1]
    body = svgbg(f"{sid}-bg", bedroom())
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += char(f"{sid}-sana", "biwi_darr", 80, 900, 470)
    body += (f'<div id="{sid}-clock" style="position:absolute;left:400px;top:960px;width:520px;height:250px;background:#0a0608;border:8px solid #2b1f26;'
             f'border-radius:26px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 80px rgba(255,46,63,.35)">'
             f'<span id="{sid}-digits" style="font:800 160px Poppins;color:{RED};letter-spacing:.02em;text-shadow:0 0 30px {RED}">3:12</span></div>')
    body += (f'<div id="{sid}-digits2" style="position:absolute;left:400px;top:960px;width:520px;height:250px;display:flex;align-items:center;justify-content:center;'
             f'font:800 160px Poppins;color:{RED};text-shadow:0 0 40px {RED};opacity:0;border:8px solid transparent">3:13</div>')
    body += '</div>' + vignette(f"{sid}-vig")
    t13 = LF(6, sid, .6)
    js = (f'tl.fromTo("#{sid}-cam",{{scale:1.0}},{{scale:1.18,duration:{d:.2f},ease:"power2.inOut",transformOrigin:"68% 56%"}},0);\n'
          f'tl.fromTo("#{sid}-digits",{{opacity:1}},{{opacity:0,duration:.05}},{t13});\n'
          f'tl.fromTo("#{sid}-digits2",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.25,ease:"expo.out"}},{t13});\n'
          + shake(f"#{sid}-cam", t13, 6, 10))
    return body, js

def scene_voice(sid):
    d = B[sid][1]
    body = svgbg(f"{sid}-bg", bedroom())
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += char(f"{sid}-shadow", "miya_normal", 600, 380, 300, "filter:brightness(0);opacity:0")
    body += (f'<div id="{sid}-eyes" style="position:absolute;left:0;top:0;opacity:0">'
             f'<div style="position:absolute;left:{600+300*120/300-6}px;top:{380+300*150/600*1.0}px"></div></div>')
    body += char(f"{sid}-sana", "biwi_darr", 90, 960, 560)
    body += '</div>'
    body += (f'<div id="{sid}-name" style="position:absolute;left:0;right:0;top:300px;text-align:center;font:900 150px \'Cinzel Decorative\';'
             f'color:{RED};text-shadow:0 0 40px {RED};opacity:0">SANAAA…</div>')
    body += vignette(f"{sid}-vig")
    js = (f'tl.fromTo("#{sid}-cam",{{scale:1.12}},{{scale:1.0,duration:1.2,ease:"expo.out"}},0);\n'
          f'tl.fromTo("#{sid}-shadow",{{opacity:0,x:80}},{{opacity:.95,x:0,duration:1.4,ease:"power2.out"}},{L(7,sid,0)});\n'
          f'tl.fromTo("#{sid}-name",{{opacity:0,scale:.85,filter:"blur(10px)"}},{{opacity:1,scale:1,filter:"blur(0px)",duration:.5,ease:"expo.out"}},{L(7,sid,0)});\n'
          f'tl.to("#{sid}-name",{{opacity:0,filter:"blur(12px)",duration:.4,ease:"power2.in"}},{L(8,sid,-0.2)});\n'
          f'tl.fromTo("#{sid}-sana",{{scale:1}},{{scale:1.25,duration:{max(1,d-L(8,sid)):.2f},ease:"power2.inOut",transformOrigin:"50% 20%"}},{L(8,sid)});\n'
          + shake(f"#{sid}-cam", L(7, sid, 0.1), 8, 12))
    return body, js

def scene_takiya(sid):
    d = B[sid][1]
    g = ('<rect width="1080" height="1920" fill="#2a2430"/><rect x="0" y="0" width="1080" height="900" fill="#3b3346"/>'
         '<rect x="560" y="200" width="380" height="460" fill="#9fb6c9" opacity=".55"/>'
         '<rect x="40" y="1180" width="1000" height="480" rx="30" fill="#5b3a4e"/><rect x="40" y="1180" width="1000" height="120" rx="30" fill="#e9e0d4"/>')
    body = svgbg(f"{sid}-bg", g)
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += taweez_svg(f"{sid}-tz", 330, 1020, 420, rot=8, extra="opacity:0")
    body += (f'<div id="{sid}-pillow" style="position:absolute;left:250px;top:1090px;width:580px;height:250px;background:#f4ede2;border-radius:90px;'
             f'box-shadow:inset 0 -30px 40px rgba(0,0,0,.12),0 20px 40px rgba(0,0,0,.4)"></div>')
    body += char(f"{sid}-ammi", "saas_darr", 520, 300, 520)
    body += '</div>' + vignette(f"{sid}-vig")
    t = LF(9, sid, .33)
    js = (f'tl.fromTo("#{sid}-ammi",{{opacity:0,x:120}},{{opacity:1,x:0,duration:1.0,ease:"expo.out"}},0.1);\n'
          f'tl.fromTo("#{sid}-pillow",{{y:0,rotation:0}},{{y:-520,x:260,rotation:24,duration:.7,ease:"power3.inOut"}},{t});\n'
          f'tl.fromTo("#{sid}-tz",{{opacity:0}},{{opacity:1,duration:.3}},{t+0.2:.2f});\n'
          f'tl.fromTo("#{sid}-cam",{{scale:1}},{{scale:1.35,duration:1.4,ease:"power2.inOut",transformOrigin:"50% 62%"}},{t+0.3:.2f});\n')
    return body, js

def flames(sid, n=9):
    import random
    r = random.Random(5)
    out = ""
    for k in range(n):
        x = 280 + k * 65 + r.randint(-20, 20)
        h = r.randint(260, 460)
        col = r.choice(["#ff6a1a", "#ff9a2e", "#ffcc4d", "#ff3d1f"])
        out += (f'<div class="{sid}-fl" style="position:absolute;left:{x}px;top:{1500-h}px;width:120px;height:{h}px;'
                f'background:radial-gradient(ellipse 50% 60% at 50% 70%,{col},rgba(255,80,20,0) 70%);'
                f'border-radius:50% 50% 40% 40%;transform-origin:50% 100%"></div>')
    return out

def scene_aag(sid):
    d = B[sid][1]
    g = ('<rect width="1080" height="1920" fill="#0a0503"/><ellipse cx="540" cy="1320" rx="560" ry="520" fill="#7a2408" opacity=".6" filter="url(#softglow)"/>'
         '<rect x="200" y="1480" width="680" height="90" rx="20" fill="#2a1a12"/>')
    body = svgbg(f"{sid}-bg", g)
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += taweez_svg(f"{sid}-tz", 360, 500, 360, rot=-10)
    body += flames(sid)
    body += '</div>' + vignette(f"{sid}-vig")
    js = (f'tl.fromTo("#{sid}-tz",{{y:-200,rotation:-20}},{{y:640,rotation:30,duration:1.1,ease:"power2.in"}},{L(10,sid,0.4)});\n'
          f'tl.fromTo("#{sid}-tz",{{filter:"brightness(1)"}},{{filter:"brightness(0.15)",duration:1.0}},{L(10,sid,1.3)});\n'
          f'tl.fromTo("#{sid}-cam",{{scale:1.05}},{{scale:1.15,duration:{d:.2f},ease:"power1.inOut",transformOrigin:"50% 70%"}},0);\n')
    n = max(1, int(d / .16) - 1)
    js += f'tl.fromTo(".{sid}-fl",{{scaleY:.85,scaleX:1}},{{scaleY:1.12,scaleX:.9,duration:.16,ease:"sine.inOut",yoyo:true,repeat:{n},stagger:{{each:.05}}}},0);\n'
    return body, js

def scene_cheekh(sid):
    d = B[sid][1]
    g = SKY + houses()
    body = svgbg(f"{sid}-bg", g)
    body += f'<div id="{sid}-ext" style="position:absolute;inset:0"></div>'
    body += f'<div id="{sid}-flash" style="position:absolute;inset:0;background:{RED};opacity:0;mix-blend-mode:screen"></div>'
    body += (f'<div id="{sid}-in" style="position:absolute;inset:0;background:#1a0d12;opacity:0">'
             f'<div style="position:absolute;left:0;right:0;top:1380px;height:540px;background:#24141a"></div>'
             f'<div id="{sid}-fwrap" style="position:absolute;left:260px;top:930px;width:560px;height:1045px">'
             + char(f"{sid}-faraz", "miya_darr", 0, 0, 560, "transform:rotate(-80deg)") + '</div>' +
             f'<div id="{sid}-wrist" style="position:absolute;left:240px;top:250px;width:600px;height:600px;border-radius:50%;overflow:hidden;'
             f'background:#2a1a20;border:10px solid {RED};box-shadow:0 0 60px rgba(255,46,63,.6);opacity:0">'
             f'<div style="position:absolute;left:-40px;top:200px;width:700px;height:210px;border-radius:100px;background:linear-gradient(#e8c3a0,#c99a78);transform:rotate(-12deg)">'
             f'<div style="position:absolute;left:330px;top:-10px;width:34px;height:230px;background:{RED};border-radius:10px;box-shadow:0 0 24px {RED}"></div>'
             f'<div style="position:absolute;left:390px;top:-10px;width:20px;height:230px;background:#a50f1c;border-radius:8px"></div>'
             f'<div style="position:absolute;left:356px;top:200px;width:16px;height:90px;background:{RED};transform:rotate(18deg)"></div></div></div></div>')
    body += vignette(f"{sid}-vig")
    tc = LF(11, sid, .72)
    tw = LF(12, sid, .78)
    js = (f'tl.fromTo("#{sid}-flash",{{opacity:0}},{{opacity:.75,duration:.06}},{tc});\n'
          f'tl.to("#{sid}-flash",{{opacity:0,duration:.5,ease:"power2.out"}},{tc+0.06:.2f});\n'
          + shake(f"#{sid}-bg", tc, 10, 18) +
          f'tl.fromTo("#{sid}-in",{{opacity:0}},{{opacity:1,duration:.3}},{L(12,sid,-0.2)});\n'
          + shake(f"#{sid}-fwrap", L(12, sid, 0.2), 30, 8, .05) +
          f'tl.set("#{sid}-wrist",{{opacity:0,scale:.6}},0);\n'
          f'tl.to("#{sid}-wrist",{{opacity:1,scale:1,duration:.5,ease:"expo.out"}},{tw});\n'
          f'tl.to("#{sid}-wrist",{{scale:1.08,duration:{max(1,d-tw-0.5):.2f},ease:"power1.inOut"}},{tw+0.55:.2f});\n')
    return body, js

def scene_andar(sid):
    d = B[sid][1]
    body = svgbg(f"{sid}-bg", bedroom())
    body += f'<div id="{sid}-cam" style="position:absolute;inset:0">'
    body += char(f"{sid}-saaya", "bhoot_shaitani", 420, 300, 640, "opacity:0")
    body += char(f"{sid}-sana", "biwi_darr", 60, 1100, 520)
    body += (f'<div id="{sid}-clock" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:800 120px Poppins;color:{RED};'
             f'text-shadow:0 0 30px {RED}">3:13</div>')
    body += '</div>' + vignette(f"{sid}-vig")
    ta = LF(14, sid, .62)  # "lekin is baar..."
    js = (f'tl.fromTo("#{sid}-clock",{{opacity:0}},{{opacity:1,duration:.2}},0.1);\n'
          f'tl.to("#{sid}-clock",{{opacity:0,duration:.3}},{ta-0.4:.2f});\n'
          f'tl.fromTo("#{sid}-saaya",{{opacity:0,y:40}},{{opacity:.92,y:0,duration:1.6,ease:"power2.inOut"}},{ta:.2f});\n'
          f'tl.fromTo("#{sid}-cam",{{scale:1}},{{scale:1.2,duration:{d:.2f},ease:"power1.in",transformOrigin:"55% 40%"}},0);\n'
          + shake(f"#{sid}-cam", ta + 1.6, 8, 10))
    return body, js

def scene_cta(sid):
    d = B[sid][1]
    g = (f'<rect width="1080" height="1920" fill="#0b0306"/><ellipse cx="540" cy="900" rx="560" ry="700" fill="#4a0712" opacity=".55" filter="url(#softglow)"/>'
         + smoke(W, H, 9, 4))
    body = svgbg(f"{sid}-bg", g)
    body += char(f"{sid}-saaya", "bhoot_shaitani", 140, 260, 800, "opacity:.9")
    body += f'<div id="{sid}-card" style="position:absolute;inset:0">'
    body += taweez_svg(f"{sid}-tz", 400, 330, 280, rot=-6)
    body += (f'<div id="{sid}-q" style="position:absolute;left:170px;right:170px;top:640px;text-align:center;font:900 76px/1.15 \'Cinzel Decorative\';color:{IVORY}">'
             f'AWAAZ <span style="color:{RED};text-shadow:0 0 30px {RED}">KIS KI</span> THI?</div>')
    body += (f'<div id="{sid}-btn" style="position:absolute;left:230px;width:620px;top:960px;padding:24px 0;text-align:center;background:{RED};'
             f'border-radius:16px;font:800 46px Poppins;color:#fff;letter-spacing:.04em">COMMENT • PART 2</div>')
    body += (f'<div id="{sid}-handle" style="position:absolute;left:0;right:0;top:1090px;text-align:center;font:800 44px Poppins;color:{GOLD};letter-spacing:.06em">@ishqkataweez</div>')
    body += '</div>' + vignette(f"{sid}-vig")
    t2 = LF(15, sid, .62)
    js = (f'tl.fromTo("#{sid}-saaya",{{scale:1}},{{scale:1.25,duration:{t2:.2f},ease:"power1.in",transformOrigin:"50% 30%"}},0);\n'
          f'tl.to("#{sid}-saaya",{{opacity:0,duration:.5,ease:"power2.in"}},{t2-0.3:.2f});\n'
          f'tl.fromTo("#{sid}-tz",{{opacity:0,scale:.3}},{{opacity:1,scale:1,duration:.6,ease:"expo.out"}},{t2:.2f});\n'
          f'tl.fromTo("#{sid}-q",{{opacity:0,filter:"blur(8px)"}},{{opacity:1,filter:"blur(0px)",duration:.3}},{t2+0.3:.2f});\n'
          f'tl.fromTo("#{sid}-btn",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.35,ease:"expo.out"}},{t2+0.8:.2f});\n'
          f'tl.fromTo("#{sid}-handle",{{opacity:0}},{{opacity:1,duration:.3}},{t2+1.1:.2f});\n')
    return body, js


# ---- per-scene cut lists, pop words, flashes, time stamps ----
def face(x, y, w):
    return (x + w * .5, y + w * 1120 / 600 * .268)

_l = lambda x, y, w: face(x, y, w)
EXTRA = {
 "hook": {"stamp": "RAAT 3:13 AM", "shots": [(0, 1.0, 540, 900), (LF(0, "hook", .42), 1.9, 540, 960), (LF(0, "hook", .72), 2.0, *_l(40, 1020, 420))],
          "pops": [(LF(0, "hook", .86), "JAAN")]},
 "gali": {"stamp": "RAAT 10:40 PM", "shots": [(0, 1.0, 540, 1000), (LF(1, "gali", .12), 2.0, *_l(30, 640, 520)), (LF(1, "gali", .62), 1.15, 540, 1050),
          (L(2, "gali"), 2.0, *_l(560, 660, 500)), (LF(2, "gali", .6), 1.0, 540, 1000), (L(3, "gali"), 2.2, *_l(30, 640, 520)), (LF(3, "gali", .7), 1.0, 540, 1000)],
          "pops": [(LF(2, "gali", .25), "MANA")]},
 "baba": {"stamp": "SHEHAR SE BAHAR", "shots": [(0, 1.0, 540, 1000), (LF(4, "baba", .5), 2.0, *_l(190, 420, 700)), (L(5, "baba"), 2.3, 190, 1450),
          (LF(5, "baba", .56), 1.7, 260, 1430), (LF(5, "baba", .87), 1.7, 805, 1445)],
          "pops": [(LF(5, "baba", .6), "BAAL"), (LF(5, "baba", .9), "TASVEER")], "flashes": [(0, "#ff6a1a", .35)]},
 "clock": {"stamp": "TEEN DIN BAAD", "shots": [(0, 1.35, 540, 1300), (LF(6, "clock", .3), 2.2, *_l(80, 900, 470)), (LF(6, "clock", .55), 1.9, 660, 1085), (LF(6, "clock", .85), 1.35, 540, 1300)],
          "pops": [(LF(6, "clock", .02), "1"), (LF(6, "clock", .1), "2"), (LF(6, "clock", .18), "3")], "pop_size": 240, "pop_y": 390, "pop_font": "800 {sz}px/1 Poppins"},
 "voice": {"stamp": "RAAT 3:13 AM", "shots": [(0, 1.9, 750, 600), (L(8, "voice"), 2.4, *_l(90, 960, 560))], "flashes": [0.0, L(8, "voice")]},
 "takiya": {"stamp": "SUBAH 7:05 AM", "shots": [(0, 2.0, *_l(520, 300, 520)), (LF(9, "takiya", .3), 1.0, 540, 1000), (LF(9, "takiya", .5), 2.0, 540, 1240)],
           "pops": [(LF(9, "takiya", .55), "KAALA TAWEEZ")], "pop_size": 96, "pop_y": 560},
 "aag": {"shots": [(0, 1.0, 540, 1000), (LF(10, "aag", .5), 1.25, 540, 1600)], "pops": [(LF(10, "aag", .45), "AAG")], "flashes": [(0, "#ff6a1a", .45)]},
 "cheekh": {"stamp": "USI WAQT", "pops": [(LF(11, "cheekh", .72), "CHEEKH!")], "flashes": [(LF(11, "cheekh", .72), "#ff2e3f", .7), L(12, "cheekh"), L(13, "cheekh")]},
 "andar": {"stamp": "RAAT 3:13 AM", "shots": [(0, 1.0, 540, 1000), (LF(14, "andar", .3), 2.2, *_l(60, 1100, 520)), (LF(14, "andar", .62), 1.0, 540, 1000),
           (LF(14, "andar", .62) + 1.4, 2.0, *_l(420, 300, 640))], "pops": [(LF(14, "andar", .9), "ANDAR")],
           "flashes": [LF(14, "andar", .62), LF(14, "andar", .62) + 1.4]},
 "cta": {"flashes": [LF(15, "cta", .62)]},
}

BUILDERS = {"hook": scene_hook, "gali": scene_gali, "baba": scene_baba, "clock": scene_clock, "voice": scene_voice,
            "takiya": scene_takiya, "aag": scene_aag, "cheekh": scene_cheekh, "andar": scene_andar, "cta": scene_cta}

# ---- reel-style cutting: hard cuts between framings, slow drift inside each shot ----
def frame_xy(s, fx, fy):
    tx = min(0, max(W - W * s, W / 2 - fx * s))
    ty = min(0, max(H - H * s, H * .42 - fy * s))
    return round(tx, 1), round(ty, 1)

def cuts_js(sid, shots):
    """shots: [(t, scale, focus_x, focus_y)] -> hard cut to each framing, then a slow 5% push"""
    js = f'tl.set("#{sid}-cam",{{transformOrigin:"0 0"}},0);\n'
    d = B[sid][1]
    shots = sorted(shots)
    for k, (t, sc, fx, fy) in enumerate(shots):
        t = max(0, t)
        nxt = shots[k + 1][0] if k + 1 < len(shots) else d
        tx, ty = frame_xy(sc, fx, fy)
        sc2 = sc * 1.05
        tx2, ty2 = frame_xy(sc2, fx, fy)
        js += f'tl.set("#{sid}-cam",{{scale:{sc},x:{tx},y:{ty}}},{t:.3f});\n'
        js += f'tl.to("#{sid}-cam",{{scale:{sc2:.3f},x:{tx2},y:{ty2},duration:{max(.1, nxt - t - .02):.3f},ease:"none"}},{t:.3f});\n'
    return js

def flash_js(sid, t, color="#fff", peak=.55):
    return (f'tl.set("#{sid}-fx",{{background:"{color}",opacity:{peak}}},{t:.3f});\n'
            f'tl.to("#{sid}-fx",{{opacity:0,duration:.22,ease:"power2.out"}},{t + .066:.3f});\n')

def pop_js(sid, k, t, hold=.7):
    return (f'tl.fromTo("#{sid}-pop{k}",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.14,ease:"expo.out"}},{t:.3f});\n'
            f'tl.to("#{sid}-pop{k}",{{opacity:0,scale:.9,duration:.12,ease:"power2.in"}},{t + hold:.3f});\n')

def write_scene(sid, body, js):
    s, d = B[sid]
    keep = []
    for line in js.splitlines():
        if re.match(r'tl\.fromTo\("#\w+-cam",\{scale', line):
            continue  # old slow camera move -> replaced by cuts
        if re.match(r'tl\.to\("#\w+-cam",\{x:', line):
            line = line.replace(f'"#{sid}-cam"', f'"#{sid}-shk"')  # shakes move the outer wrapper
        keep.append(line)
    js = "\n".join(keep) + "\n"
    ex = EXTRA.get(sid, {})
    over = ""
    if ex.get("shots") and f'id="{sid}-cam"' in body:
        js += cuts_js(sid, ex["shots"])
    for k, (t, word) in enumerate(ex.get("pops", [])):
        over += (f'<div id="{sid}-pop{k}" style="position:absolute;left:0;right:0;top:{ex.get("pop_y", 640)}px;text-align:center;'
                 f'font:{ex.get("pop_font", "900 {sz}px/1 \'Cinzel Decorative\'").format(sz=ex.get("pop_size", 150))};color:{RED};-webkit-text-stroke:4px #000;paint-order:stroke fill;'
                 f'text-shadow:0 0 40px rgba(255,46,63,.8);opacity:0">{word}</div>')
        js += pop_js(sid, k, t)
    for t in ex.get("flashes", []):
        js += flash_js(sid, t[0], *t[1:]) if isinstance(t, tuple) else flash_js(sid, t)
    if ex.get("stamp"):
        over += (f'<div id="{sid}-stamp" style="position:absolute;left:70px;top:210px;font:600 34px Poppins;letter-spacing:.08em;'
                 f'color:{IVORY};opacity:.85;text-shadow:0 2px 8px #000">{ex["stamp"]}</div>')
    over += f'<div id="{sid}-fx" data-layout-ignore style="position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none"></div>'
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;overflow:hidden;background:#07040a}}
</style>
<div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
<div id="{sid}-stage" class="clip" data-start="0" data-duration="{d}" style="position:absolute;inset:0">
<div id="{sid}-shk" style="position:absolute;inset:0">
{body}
</div>
{over}
</div>
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{js}
window.__timelines["{sid}"] = tl;
</script>
</template>
"""
    open(os.path.join(HERE, "compositions", f"{sid}.html"), "w").write(html)

# ---- captions ---------------------------------------------------------------
def chunks(text):
    words = text.split()
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= 3 or re.search(r"(\.\.\.|[.?!,])$", w.replace("*", "")):
            groups.append(cur); cur = []
    if cur:
        groups.append(cur)
    return groups

def weight(g):
    s = " ".join(g)
    return len(s) + 6 * s.count("...")

def caption_comp():
    items, js = [], ""
    k = 0
    for i, (_, roman) in enumerate(LINES):
        gs = chunks(roman)
        tot = sum(weight(g) for g in gs)
        t0, d = start[i], DUR[i]
        for g in gs:
            gd = d * weight(g) / tot
            txt = " ".join(g)
            html = re.sub(r"\*([^*]+)\*", lambda m: f'<span class="hl">{m.group(1)}</span>', txt)
            # a highlight spanning two words "*kaala taweez*" is split by words -> rejoin
            html = html.replace("*", "")
            gid = f"cap{k}"
            s, e = round(t0, 3), round(t0 + gd, 3)
            items.append(f'<div id="{gid}" class="cap" style="opacity:0">{html}</div>')
            js += (f'tl.fromTo("#{gid}",{{opacity:0,scale:.92}},{{opacity:1,scale:1,duration:.12,ease:"power3.out"}},{s});\n'
                   f'tl.to("#{gid}",{{opacity:0,duration:.1,ease:"power2.in"}},{max(s+0.15, e-0.1):.3f});\n'
                   f'tl.set("#{gid}",{{opacity:0,visibility:"hidden"}},{e:.3f});\n')
            t0 += gd
            k += 1
    html = f"""<template>
<style>{FONTFACE}
#root{{position:absolute;inset:0;pointer-events:none}}
.cap{{position:absolute;left:0;right:0;top:1120px;text-align:center;font:800 70px/1.1 Poppins;color:#fff;padding:0 130px;
 -webkit-text-stroke:3px #000;paint-order:stroke fill;text-shadow:0 6px 18px rgba(0,0,0,.9)}}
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

for sid, _, _ in bounds:
    write_scene(sid, *BUILDERS[sid](sid))
caption_comp()

hosts = ""
for z, (sid, s, d) in enumerate(bounds):
    hosts += (f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{s}" '
              f'data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{z+1}"></div>\n')
index = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#07040a; }}
#root {{ position:relative; width:100%; height:100%; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}">
{hosts}<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{END}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:50"></div>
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
ab = lambda i, f: round(start[i] + f * DUR[i], 3)
json.dump({"start": start, "dur": DUR, "end": END,
           "scenes": [{"id": a, "start": b, "dur": c} for a, b, c in bounds],
           "t313a": ab(6, .6), "tcheekh": ab(11, .72), "tandar": ab(14, .62) + 1.6, "tcta": ab(15, .62)},
          open(os.path.join(HERE, "schedule.json"), "w"), indent=1)
print("END", END, "scenes", bounds)
