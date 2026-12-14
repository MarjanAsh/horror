"""Sample 1080x1920 frame for script M1 ('Raat 3:12 Ka Bhoot') -> scene_m1.svg"""
import os
from make_characters import miya, bhoot, W, H
D = os.path.dirname(os.path.abspath(__file__))

def place(inner, x, y, scale):
    return f'<svg x="{x}" y="{y}" width="{W*scale}" height="{H*scale}" viewBox="0 0 {W} {H}" overflow="visible">{inner}</svg>'

cake = ('<g><path d="M222,372 L262,392 L222,412Z" fill="#F6E1C3" stroke="#1d1d1d" stroke-width="3"/>'
        '<path d="M222,372 L262,392 L262,400 L222,380Z" fill="#E86A92" stroke="#1d1d1d" stroke-width="2"/>'
        '<circle cx="232" cy="374" r="5" fill="#d62839" stroke="#1d1d1d" stroke-width="1.5"/></g>'
        '<path d="M136,206 q6,-4 10,2" stroke="#F6E1C3" stroke-width="5" stroke-linecap="round" fill="none"/>')

scene = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1920" width="1080" height="1920">
<defs>
 <radialGradient id="glow" cx="0.5" cy="0.4" r="0.6"><stop offset="0" stop-color="#fff6c8" stop-opacity=".9"/><stop offset="1" stop-color="#fff6c8" stop-opacity="0"/></radialGradient>
 <linearGradient id="cone" x1="0" y1="0" x2="-1" y2="0"><stop offset="0" stop-color="#fff3b0" stop-opacity=".55"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></linearGradient>
 <radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient>
</defs>
<rect width="1080" height="1920" fill="#18203a"/>
<rect y="1380" width="1080" height="540" fill="#0f1424"/>
<g stroke="#232c4a" stroke-width="4">{''.join(f'<line x1="0" y1="{1380+i*90}" x2="1080" y2="{1380+i*90}"/>' for i in range(1,6))}</g>
<rect x="60" y="300" width="360" height="200" rx="10" fill="#1f2846" stroke="#2c3760" stroke-width="6"/>
<!-- bhoot peeking from behind the counter -->
{place(bhoot("hasna"), 20, 430, 1.05)}
<path d="M60,700 L560,700 L560,1380 L60,1380Z" fill="#1c2440" stroke="#2a3458" stroke-width="5"/>
<path d="M60,700 L560,700" stroke="#2f3a63" stroke-width="18"/>
<!-- fridge body -->
<rect x="640" y="480" width="320" height="900" rx="18" fill="#cfd8e6" stroke="#1d1d1d" stroke-width="6"/>
<rect x="660" y="500" width="280" height="860" rx="10" fill="url(#glow)"/>
<g stroke="#9fb0c8" stroke-width="6">{''.join(f'<line x1="665" y1="{620+i*170}" x2="935" y2="{620+i*170}"/>' for i in range(4))}</g>
<path d="M640,1380 L120,1900 L1080,1900 L960,1380Z" fill="url(#cone)" opacity=".5"/>
<!-- open fridge door -->
<path d="M960,480 L1060,430 L1060,1420 L960,1380Z" fill="#aab6c8" stroke="#1d1d1d" stroke-width="6"/>
<rect x="985" y="800" width="12" height="160" rx="6" fill="#1d1d1d"/>
<!-- miya caught with cake -->
{place(miya("darr") + cake, 300, 500, 1.75)}
<rect width="1080" height="1920" fill="url(#vig)"/>
<!-- UI -->
<text x="54" y="96" font-family="Arial, sans-serif" font-weight="700" font-size="34" fill="#fff" opacity=".85">RAAT 3:12 AM</text>
<g font-family="Poppins, Arial, sans-serif" font-weight="800" font-size="78" text-anchor="middle" paint-order="stroke" stroke="#000" stroke-width="14" stroke-linejoin="round">
 <text x="540" y="1640" fill="#fff">Ye... ye <tspan fill="#e03131">bhoot</tspan></text>
 <text x="540" y="1740" fill="#fff">ne khaya hai.</text>
</g>
<text x="1030" y="1880" text-anchor="end" font-family="Arial, sans-serif" font-size="28" fill="#fff" opacity=".6">@miyabiwiaurbhoot</text>
</svg>'''
open(os.path.join(D, "scene_m1.svg"), "w").write(scene)

# Channel avatar (round profile picture)
from make_characters import biwi
avatar = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">
<defs><radialGradient id="bg" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#2c3d66"/><stop offset="1" stop-color="#0d1220"/></radialGradient>
<clipPath id="c"><circle cx="400" cy="400" r="400"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="800" height="800" fill="url(#bg)"/>
<circle cx="400" cy="250" r="120" fill="#f4eccb" opacity=".9"/>
{place(bhoot("hasna"), 250, 40, 1.0)}
{place(miya("darr"), 60, 250, 1.15)}
{place(biwi("darr"), 395, 250, 1.15)}
</g></svg>'''
open(os.path.join(D, "avatar.svg"), "w").write(avatar)
