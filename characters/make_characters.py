"""Flat 2D character generator for the channel (SVG).
Run: python3 make_characters.py  -> writes <name>_<expression>.svg files in this folder.
Characters share one face rig so expressions stay consistent across videos."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
INK = "#1d1d1d"
W, H = 300, 560

def face_parts(expr, cx=150, cy=150, eye_dx=30, pupil="#1d1d1d", extra=""):
    lx, rx = cx - eye_dx, cx + eye_dx
    s = []
    # eyes
    if expr == "shaitani":
        for x in (lx, rx):
            s.append(f'<path d="M{x-17},{cy-2} Q{x},{cy-12} {x+17},{cy-2} Q{x},{cy+12} {x-17},{cy-2}Z" fill="#fff" stroke="{INK}" stroke-width="3"/>')
            s.append(f'<circle cx="{x}" cy="{cy-1}" r="6" fill="{pupil}"/>')
            s.append(f'<path d="M{x-19},{cy-6} Q{x},{cy-14} {x+19},{cy-6}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    elif expr == "hasna":
        for x in (lx, rx):
            s.append(f'<path d="M{x-15},{cy+4} Q{x},{cy-16} {x+15},{cy+4}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    else:
        erx, ery, pr = (17, 20, 8)
        if expr == "darr":
            erx, ery, pr = (21, 25, 4.5)
        for x in (lx, rx):
            s.append(f'<ellipse cx="{x}" cy="{cy}" rx="{erx}" ry="{ery}" fill="#fff" stroke="{INK}" stroke-width="3"/>')
            px = x + (2 if x == rx else -2) if expr != "gussa" else x
            s.append(f'<circle cx="{px}" cy="{cy+2}" r="{pr}" fill="{pupil}"/>')
            s.append(f'<circle cx="{px+2.5}" cy="{cy-1}" r="{max(1.5,pr/3)}" fill="#fff"/>')
    # brows
    if expr in ("gussa", "shaitani"):
        s.append(f'<path d="M{lx-18},{cy-30} L{lx+14},{cy-20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
        s.append(f'<path d="M{rx+18},{cy-30} L{rx-14},{cy-20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    elif expr == "darr":
        s.append(f'<path d="M{lx-16},{cy-30} Q{lx},{cy-42} {lx+14},{cy-36}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M{rx+16},{cy-30} Q{rx},{cy-42} {rx-14},{cy-36}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    else:
        lift = 6 if expr == "hasna" else 0
        s.append(f'<path d="M{lx-15},{cy-30-lift} Q{lx},{cy-37-lift} {lx+14},{cy-31-lift}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        s.append(f'<path d="M{rx+15},{cy-30-lift} Q{rx},{cy-37-lift} {rx-14},{cy-31-lift}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    # nose
    s.append(f'<path d="M{cx-2},{cy+18} Q{cx+8},{cy+30} {cx-4},{cy+33}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".7"/>')
    # blush
    s.append(f'<ellipse cx="{lx-8}" cy="{cy+30}" rx="13" ry="7" fill="#ff7a8a" opacity=".45"/>')
    s.append(f'<ellipse cx="{rx+8}" cy="{cy+30}" rx="13" ry="7" fill="#ff7a8a" opacity=".45"/>')
    # mouth
    my = cy + 50
    if expr == "normal":
        s.append(f'<path d="M{cx-16},{my} Q{cx},{my+12} {cx+16},{my}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    elif expr == "hasna":
        s.append(f'<path d="M{cx-24},{my-4} Q{cx},{my-2} {cx+24},{my-4} Q{cx+20},{my+26} {cx},{my+26} Q{cx-20},{my+26} {cx-24},{my-4}Z" fill="#7a1f2b" stroke="{INK}" stroke-width="3"/>')
        s.append(f'<path d="M{cx-20},{my-2} L{cx+20},{my-2} L{cx+17},{my+6} L{cx-17},{my+6}Z" fill="#fff"/>')
        s.append(f'<ellipse cx="{cx}" cy="{my+19}" rx="9" ry="5" fill="#e8636f"/>')
    elif expr == "darr":
        s.append(f'<ellipse cx="{cx}" cy="{my+6}" rx="10" ry="14" fill="#7a1f2b" stroke="{INK}" stroke-width="3"/>')
    elif expr == "shaitani":
        s.append(f'<path d="M{cx-32},{my-8} Q{cx},{my+30} {cx+32},{my-8} Q{cx},{my+8} {cx-32},{my-8}Z" fill="#fff" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        s.append("".join(f'<path d="M{cx+d},{my+2} L{cx+d},{my+12}" stroke="{INK}" stroke-width="2"/>' for d in (-16,-6,4,14)))
    elif expr == "gussa":
        s.append(f'<path d="M{cx-18},{my+8} Q{cx},{my-4} {cx+18},{my+8}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    return "".join(s) + extra

def fx(expr, cx=150, cy=150):
    """Small comic symbols around the head."""
    if expr == "darr":
        return (f'<path d="M{cx+78},{cy-50} q8,14 0,20 q-8,-6 0,-20Z" fill="#7cc8ff" stroke="{INK}" stroke-width="2"/>'
                f'<path d="M{cx-82},{cy-30} q7,12 0,17 q-7,-5 0,-17Z" fill="#7cc8ff" stroke="{INK}" stroke-width="2"/>')
    if expr == "gussa":
        x, y = cx + 72, cy - 62
        return (f'<g stroke="#e03131" stroke-width="5" stroke-linecap="round" fill="none">'
                f'<path d="M{x-12},{y-4} q6,6 0,12"/><path d="M{x+12},{y-4} q-6,6 0,12"/>'
                f'<path d="M{x-4},{y-12} q6,6 12,0"/><path d="M{x-4},{y+12} q6,-6 12,0"/></g>')
    if expr == "hasna":
        return (f'<path d="M{cx-64},{cy+8} q-6,12 -2,18" stroke="#7cc8ff" stroke-width="4" fill="none" stroke-linecap="round"/>'
                f'<path d="M{cx+64},{cy+8} q6,12 2,18" stroke="#7cc8ff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    return ""

def head_base(skin, cx=150, cy=150):
    return (f'<circle cx="{cx-70}" cy="{cy+8}" r="14" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
            f'<circle cx="{cx+70}" cy="{cy+8}" r="14" fill="{skin}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="70" ry="80" fill="{skin}" stroke="{INK}" stroke-width="3"/>')

def body(skin, top, bottom, accent=None, sleeve=None):
    sleeve = sleeve or top
    s = [f'<rect x="135" y="222" width="30" height="24" fill="{skin}" stroke="{INK}" stroke-width="3"/>']
    # shalwar / legs
    s.append(f'<path d="M108,440 L104,525 L142,525 L148,450 L152,450 L158,525 L196,525 L192,440Z" fill="{bottom}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    s.append(f'<ellipse cx="120" cy="530" rx="24" ry="10" fill="{INK}"/><ellipse cx="180" cy="530" rx="24" ry="10" fill="{INK}"/>')
    # arms
    s.append(f'<rect x="62" y="250" width="34" height="150" rx="17" fill="{sleeve}" stroke="{INK}" stroke-width="3" transform="rotate(8 79 250)"/>')
    s.append(f'<rect x="204" y="250" width="34" height="150" rx="17" fill="{sleeve}" stroke="{INK}" stroke-width="3" transform="rotate(-8 221 250)"/>')
    s.append(f'<circle cx="64" cy="402" r="16" fill="{skin}" stroke="{INK}" stroke-width="3"/><circle cx="236" cy="402" r="16" fill="{skin}" stroke="{INK}" stroke-width="3"/>')
    # kameez / kurta
    s.append(f'<path d="M100,240 Q150,226 200,240 L214,462 Q150,474 86,462Z" fill="{top}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    s.append(f'<path d="M136,242 L150,272 L164,242" fill="none" stroke="{INK}" stroke-width="3"/>')
    if accent:
        s.append(f'<path d="M100,440 Q150,452 200,440" fill="none" stroke="{accent}" stroke-width="8"/>')
    return "".join(s)

# ---------- characters ----------
def biwi(expr):
    skin = "#E3A47C"
    back = (f'<path d="M72,150 Q70,60 150,58 Q230,60 228,150 L232,250 Q150,262 68,250Z" fill="#141414"/>')
    braid = "".join(f'<ellipse cx="{214+i*2}" cy="{250+i*26}" rx="15" ry="16" fill="#141414" stroke="#000" stroke-width="2"/>' for i in range(6))
    braid += '<circle cx="226" cy="412" r="8" fill="#F2C14E" stroke="#1d1d1d" stroke-width="2"/>'
    front = ('<path d="M80,146 Q78,66 150,64 Q222,66 220,146 Q208,98 152,92 Q148,104 150,92 Q96,98 80,146Z" fill="#141414"/>')
    stud = '<circle cx="138" cy="176" r="3" fill="#F2C14E" stroke="#1d1d1d" stroke-width="1"/>'
    dupatta = ('<path d="M96,246 Q150,300 206,244 L214,272 Q150,330 92,274Z" fill="#F2C14E" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>'
               '<path d="M92,262 L70,420 L96,424 L108,286Z" fill="#F2C14E" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>')
    return back + body(skin, "#D94E7A", "#EFE7DA", accent="#F2C14E") + dupatta + braid + head_base(skin) + front + face_parts(expr) + stud + fx(expr)

def miya(expr):
    skin = "#C68959"
    hair = ('<path d="M78,140 Q70,52 152,50 Q236,54 222,140 Q214,100 188,92 Q170,76 140,90 Q100,96 78,140Z" fill="#1a1a1a"/>'
            '<path d="M120,60 Q150,30 190,54 Q160,50 140,72Z" fill="#1a1a1a"/>')
    stubble = '<path d="M84,172 Q92,236 150,234 Q208,236 216,172 Q196,214 150,214 Q104,214 84,172Z" fill="#000" opacity=".16"/>'
    mush = '<path d="M130,187 Q150,178 170,187 Q150,191 130,187Z" fill="#1a1a1a"/>'
    glasses = ('<g fill="none" stroke="#1d1d1d" stroke-width="4"><circle cx="120" cy="150" r="26"/><circle cx="180" cy="150" r="26"/>'
               '<path d="M146,148 Q150,142 154,148"/><path d="M94,146 L80,140"/><path d="M206,146 L220,140"/></g>')
    buttons = '<circle cx="150" cy="292" r="4" fill="#fff" stroke="#1d1d1d" stroke-width="1.5"/><circle cx="150" cy="312" r="4" fill="#fff" stroke="#1d1d1d" stroke-width="1.5"/>'
    return body(skin, "#3F86C6", "#E9E4DA") + buttons + head_base(skin) + hair + stubble + face_parts(expr) + mush + glasses + fx(expr)

def bhoot(expr):
    skin = "#CFE4E9"
    back_hair = '<path d="M60,160 Q56,50 150,46 Q244,50 240,160 L250,420 L228,400 L214,430 L196,404 L176,432 L160,406 L140,432 L124,404 L104,430 L88,400 L64,424Z" fill="#101418"/>'
    gown = ('<path d="M92,236 Q150,222 208,236 L240,500 L218,486 L200,508 L180,486 L160,508 L140,486 L120,508 L100,486 L82,506 L60,500Z" fill="#F4F6F7" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M96,262 L52,372 L78,384 L110,300Z" fill="#F4F6F7" stroke="#1d1d1d" stroke-width="3"/>'
            '<path d="M204,262 L248,372 L222,384 L190,300Z" fill="#F4F6F7" stroke="#1d1d1d" stroke-width="3"/>'
            f'<circle cx="64" cy="384" r="14" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/><circle cx="236" cy="384" r="14" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/>')
    # ulte pair (backward feet): heels in front, toes pointing back
    feet = (f'<ellipse cx="128" cy="520" rx="22" ry="9" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/>'
            f'<ellipse cx="172" cy="520" rx="22" ry="9" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/>'
            + "".join(f'<circle cx="{x}" cy="512" r="4" fill="{skin}" stroke="#1d1d1d" stroke-width="2"/>' for x in (112,120,128,156,164,172)))
    neck = f'<rect x="135" y="222" width="30" height="22" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/>'
    fringe = '<path d="M78,150 Q74,58 150,56 Q226,58 222,150 L208,112 L196,136 L182,100 L166,124 L150,96 L134,124 L118,100 L104,136 L92,112Z" fill="#101418"/>'
    under = '<path d="M108,176 Q120,186 134,178" stroke="#7d8fa0" stroke-width="3" fill="none"/><path d="M166,178 Q180,186 192,176" stroke="#7d8fa0" stroke-width="3" fill="none"/>'
    float_shadow = '<ellipse cx="150" cy="548" rx="70" ry="8" fill="#000" opacity=".25"/>'
    return float_shadow + back_hair + feet + gown + neck + head_base(skin) + fringe + face_parts(expr, pupil="#d62839") + under + fx(expr)

def saas(expr):
    skin = "#D29B70"
    hair = ('<circle cx="150" cy="62" r="30" fill="#9b9b9b" stroke="#1d1d1d" stroke-width="3"/>'
            '<path d="M80,146 Q80,70 150,68 Q220,70 220,146 Q200,100 150,98 Q100,100 80,146Z" fill="#a8a8a8"/>')
    dupatta = ('<path d="M66,180 Q60,40 150,38 Q240,40 234,180 L246,300 L210,250 Q150,232 90,250 L54,300Z" fill="#8B2E3C" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>')
    glasses = ('<g fill="none" stroke="#6b4b2a" stroke-width="3.5"><rect x="96" y="130" width="48" height="38" rx="10"/><rect x="156" y="130" width="48" height="38" rx="10"/>'
               '<path d="M144,146 L156,146"/></g><path d="M96,160 Q90,230 120,250" fill="none" stroke="#c9a227" stroke-width="2" stroke-dasharray="3 3"/>')
    wrinkles = '<path d="M92,182 q6,6 4,12" stroke="#8a5a3a" stroke-width="2" fill="none"/><path d="M208,182 q-6,6 -4,12" stroke="#8a5a3a" stroke-width="2" fill="none"/>'
    return dupatta + body(skin, "#5E7D4A", "#E3D9C6", accent="#8B2E3C") + head_base(skin) + hair + face_parts(expr) + wrinkles + glasses + fx(expr)


def jadugar(expr):
    """Kala jadu wala baba: hooded robe, kohl eyes, red pupils, putla (voodoo doll) in hand."""
    skin = "#B07A52"
    hood_back = '<path d="M52,215 Q40,36 150,28 Q260,36 248,215 L258,270 Q150,248 42,270Z" fill="#1a1216" stroke="#1d1d1d" stroke-width="3"/>'
    cloak = ('<path d="M92,236 Q150,220 208,236 L252,540 Q150,558 48,540Z" fill="#22161c" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>'
             '<path d="M138,240 L130,548 L170,548 L162,240Z" fill="#5b0f1a"/>'
             '<path d="M96,250 L40,400 L84,414 L118,300Z" fill="#22161c" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>'
             '<path d="M204,250 L260,400 L216,414 L182,300Z" fill="#22161c" stroke="#1d1d1d" stroke-width="3" stroke-linejoin="round"/>'
             f'<circle cx="62" cy="410" r="16" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/><circle cx="238" cy="410" r="16" fill="{skin}" stroke="#1d1d1d" stroke-width="3"/>'
             '<circle cx="56" cy="404" r="5" fill="#d4a24c" stroke="#1d1d1d" stroke-width="1.5"/><circle cx="56" cy="404" r="2.4" fill="#d62839"/>')
    doll = ('<g transform="translate(238,372)"><circle cx="0" cy="-14" r="14" fill="#b08a5a" stroke="#1d1d1d" stroke-width="2.5"/>'
            '<path d="M-6,-18 l5,5 m0,-5 l-5,5 M2,-18 l5,5 m0,-5 l-5,5" stroke="#1d1d1d" stroke-width="2"/>'
            '<path d="M-22,4 L22,4 L22,14 L8,14 L8,40 L-8,40 L-8,14 L-22,14Z" fill="#b08a5a" stroke="#1d1d1d" stroke-width="2.5" stroke-linejoin="round"/>'
            '<path d="M-14,-40 L-4,-16 M12,-6 L2,10 M-18,22 L-2,22" stroke="#9aa3ad" stroke-width="2.5"/>'
            '<circle cx="-14" cy="-40" r="4" fill="#d62839"/><circle cx="12" cy="-6" r="4" fill="#d62839"/><circle cx="-18" cy="22" r="4" fill="#d62839"/></g>')
    beard = ('<path d="M82,168 Q86,296 150,306 Q214,296 218,168 Q204,214 150,214 Q96,214 82,168Z" fill="#cfcfcf" stroke="#1d1d1d" stroke-width="3"/>'
             '<path d="M124,190 Q150,176 176,190 Q150,198 124,190Z" fill="#bdbdbd" stroke="#1d1d1d" stroke-width="2"/>')
    kohl = '<path d="M104,170 Q120,178 136,170" stroke="#000" stroke-width="5" fill="none"/><path d="M164,170 Q180,178 196,170" stroke="#000" stroke-width="5" fill="none"/>'
    hood_front = ('<path d="M72,176 Q66,58 150,54 Q234,58 228,176" fill="none" stroke="#2c1f26" stroke-width="22" stroke-linecap="round"/>'
                  '<ellipse cx="150" cy="96" rx="68" ry="26" fill="#000" opacity=".35"/>')
    return hood_back + cloak + head_base(skin) + beard + face_parts(expr, pupil="#d62839") + kohl + hood_front + doll + fx(expr)

CHARS = {"biwi": biwi, "miya": miya, "bhoot": bhoot, "saas": saas, "jadugar": jadugar}
EXPRS = ["normal", "darr", "hasna", "gussa"]
EXTRA = {"jadugar": ["shaitani"], "bhoot": ["shaitani"]}

def svg(inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{inner}</svg>'

if __name__ == "__main__":
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    for name, fn in CHARS.items():
        for e in EXPRS + EXTRA.get(name, []):
            with open(os.path.join(OUT, "svg", f"{name}_{e}.svg"), "w") as f:
                f.write(svg(fn(e)))
    print("written svgs")
