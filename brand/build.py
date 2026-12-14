"""Ishq Ka Taweez: YouTube brand assets.
python3 build.py  -> src/*.html ; then  node render.js  -> *.png"""
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, "..", "characters"))
from make_characters import biwi, miya, bhoot, jadugar, W, H

FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com">'
         '<link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@900&family=Noto+Nastaliq+Urdu:wght@700'
         '&family=Poppins:wght@600;800&display=block" rel="stylesheet">')
RED, GOLD, IVORY = "#ff2e3f", "#d9a84e", "#f3e9dc"

DEFS = f'''<defs>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8" result="b"/>
 <feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="softglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<filter id="smoke" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<linearGradient id="leather" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a2226"/><stop offset="1" stop-color="#120a0c"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d58b"/><stop offset=".55" stop-color="{GOLD}"/><stop offset="1" stop-color="#8a5a1c"/></linearGradient>
<radialGradient id="bgr" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#4a0d18"/><stop offset=".55" stop-color="#1c060b"/><stop offset="1" stop-color="#070304"/></radialGradient>
</defs>'''

def taweez(x, y, s=1.0, rot=-6):
    """Amulet icon in a 400x400 box: red cord, black leather taweez, gold stitching, glowing cracked heart."""
    heart = "M0,44 C-76,0 -60,-60 0,-30 C60,-60 76,0 0,44Z"
    dots = "".join(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{RED}"/>' for cx, cy in ((0,-78),(0,82),(-82,4),(82,4)))
    return f'''<g transform="translate({x},{y}) scale({s})">
 <ellipse cx="200" cy="240" rx="150" ry="170" fill="{RED}" opacity=".35" filter="url(#softglow)"/>
 <path d="M120,0 Q150,90 200,118 M280,0 Q250,90 200,118" stroke="#1d0205" stroke-width="16" fill="none" stroke-linecap="round"/>
 <path d="M120,0 Q150,90 200,118 M280,0 Q250,90 200,118" stroke="#c4121f" stroke-width="10" fill="none" stroke-linecap="round"/>
 <path d="M120,0 Q150,90 200,118" stroke="#ff6b6b" stroke-width="2" stroke-dasharray="6 10" fill="none"/>
 <g transform="rotate({rot} 200 240)">
  <circle cx="200" cy="124" r="16" fill="#c4121f" stroke="#1d0205" stroke-width="4"/>
  <rect x="108" y="130" width="184" height="236" rx="28" fill="url(#leather)" stroke="#000" stroke-width="5"/>
  <rect x="124" y="146" width="152" height="204" rx="18" fill="none" stroke="url(#gold)" stroke-width="5" stroke-dasharray="12 8"/>
  <g transform="translate(200,250)">
   <circle r="66" fill="none" stroke="{RED}" stroke-width="3" opacity=".55"/>
   {dots}
   <path d="{heart}" fill="#5e0610" stroke="{RED}" stroke-width="7" filter="url(#glow)"/>
   <path d="M-4,-26 L8,-8 L-6,6 L6,22 L0,40" fill="none" stroke="#0b0304" stroke-width="7" stroke-linejoin="round"/>
   <path d="M-4,-26 L8,-8 L-6,6 L6,22 L0,40" fill="none" stroke="{RED}" stroke-width="2" stroke-linejoin="round"/>
  </g>
 </g>
</g>'''

def smoke(w, h, n=9, seed=3):
    import random; r = random.Random(seed); out = []
    for _ in range(n):
        out.append(f'<ellipse cx="{r.randint(0,w)}" cy="{r.randint(int(h*.4),h)}" rx="{r.randint(w//10,w//4)}" ry="{r.randint(h//14,h//6)}" '
                   f'fill="{r.choice(["#7a1426","#3d0a2e","#5a1020"])}" opacity="{r.uniform(.18,.35):.2f}" filter="url(#smoke)"/>')
    return "".join(out)

def place(inner, x, y, scale, extra=""):
    return f'<svg x="{x}" y="{y}" width="{W*scale}" height="{H*scale}" viewBox="0 0 {W} {H}" overflow="visible" {extra}>{inner}</svg>'

def page(name, w, h, body, transparent=False):
    bg = "transparent" if transparent else "#000"
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>html,body{{margin:0;background:{bg}}}</style></head>'
            f'<body><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg></body></html>')
    open(os.path.join(D, "src", f"{name}.html"), "w").write(html)

T = 'font-family="Cinzel Decorative, serif" font-weight="900"'
P = 'font-family="Poppins, sans-serif"'
U = 'font-family="Noto Nastaliq Urdu, serif" font-weight="700"'

# 1) DP / profile picture 800x800 (YouTube shows it as a circle)
page("dp", 800, 800, f'''<rect width="800" height="800" fill="url(#bgr)"/>{smoke(800, 800, 7)}
<circle cx="400" cy="400" r="330" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".35"/>
{taweez(160, 120, 1.2)}''')

# 2) Banner / cover 2560x1440 (safe area for all devices: centre 1546x423)
page("banner", 2560, 1440, f'''<rect width="2560" height="1440" fill="url(#bgr)"/>{smoke(2560, 1440, 14)}
<circle cx="1280" cy="700" r="420" fill="#5a0c18" opacity=".35" filter="url(#softglow)"/>
{place(biwi("darr"), 60, 470, 1.45)}{place(miya("darr"), 300, 520, 1.35)}
{place(bhoot("shaitani"), 2230, 380, 1.25, 'opacity=".55"')}{place(jadugar("shaitani"), 2020, 450, 1.55)}
{taweez(530, 540, .9)}
<g text-anchor="middle">
 <text x="1480" y="730" {T} font-size="100" fill="{IVORY}" letter-spacing="6">ISHQ KA <tspan fill="{RED}" filter="url(#glow)">TAWEEZ</tspan></text>
 <text x="1480" y="845" {U} font-size="62" fill="url(#gold)" direction="rtl">عشق کا تعویذ</text>
 <text x="1480" y="915" {P} font-weight="800" font-size="40" fill="{IVORY}" letter-spacing="10">MOHABBAT • KALA JADU • DARR</text>
</g>''')

# 3) Thumbnail template 1280x720 (long videos / compilations)
page("thumbnail", 1280, 720, f'''<rect width="1280" height="720" fill="url(#bgr)"/>{smoke(1280, 720, 8, 7)}
<ellipse cx="1000" cy="330" rx="330" ry="300" fill="{RED}" opacity=".35" filter="url(#softglow)"/>
{place(jadugar("shaitani"), 900, -30, 1.45, 'opacity=".9"')}
{place(biwi("darr"), 640, 70, 2.05)}
{taweez(470, 470, .5, 12)}
<g {P} font-weight="800" paint-order="stroke" stroke="#000" stroke-width="12" stroke-linejoin="round">
 <text x="50" y="150" font-size="74" fill="{IVORY}">USNE</text>
 <text x="50" y="250" font-size="86" fill="{IVORY}">MOHABBAT KA</text>
 <text x="44" y="400" font-size="150" fill="{RED}">TAWEEZ</text>
 <text x="50" y="500" font-size="80" fill="#ffd23f">KARWAYA…</text>
</g>
<rect x="50" y="560" width="300" height="64" rx="12" fill="{RED}"/>
<text x="200" y="604" text-anchor="middle" {P} font-weight="800" font-size="34" fill="#fff">PART 1</text>''')

# 4) Video watermark 150x150 (YouTube "branding" watermark)
page("watermark", 150, 150, f'''<circle cx="75" cy="75" r="72" fill="#0b0507" opacity=".9" stroke="{RED}" stroke-width="4"/>
{taweez(5, 12, .35)}''', transparent=True)
print("ok")
