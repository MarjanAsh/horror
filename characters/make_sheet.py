"""Builds character_sheet.html (all characters x expressions) next to this file."""
import os
D = os.path.dirname(os.path.abspath(__file__))
names = {"biwi": "LADKI (heroine)", "miya": "LADKA (hero)", "jadugar": "JADUGAR BABA (kala jadu)", "bhoot": "SAAYA (rooh / chudail)", "saas": "AMMI / SAAS"}
exprs = {"normal": "Normal", "darr": "Darr", "hasna": "Hasna", "gussa": "Gussa", "shaitani": "Shaitani"}
rows = []
for n, label in names.items():
    cells = "".join(
        f'<div class="cell">{open(os.path.join(D, "svg", f"{n}_{e}.svg")).read()}<span>{el}</span></div>'
        if os.path.exists(os.path.join(D, "svg", f"{n}_{e}.svg")) else '<div></div>'
        for e, el in exprs.items())
    rows.append(f'<div class="row"><h2>{label}</h2><div class="cells">{cells}</div></div>')
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Ishq Ka Taweez — Characters</title>
<style>
body{{margin:0;background:radial-gradient(circle at 50% 0,#22304a,#0d1220 70%);font-family:Poppins,Arial,sans-serif;color:#fff;padding:40px}}
h1{{text-align:center;font-size:54px;margin:0 0 6px;letter-spacing:1px}} h1 b{{color:#F2C14E}} h1 i{{color:#e03131;font-style:normal}}
p.sub{{text-align:center;opacity:.7;margin:0 0 30px;font-size:20px}}
.row{{margin-bottom:26px}} h2{{margin:0 0 10px 10px;font-size:26px;color:#F2C14E}}
.cells{{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}}
.cell{{background:rgba(255,255,255,.06);border-radius:20px;padding:14px 0 10px;text-align:center}}
.cell svg{{width:190px;height:auto}} .cell span{{display:block;font-weight:700;font-size:20px;margin-top:4px}}
</style></head><body><h1><b>ISHQ KA</b> <i>TAWEEZ</i></h1><p class="sub">Characters &amp; expressions</p>{''.join(rows)}</body></html>"""
open(os.path.join(D, "character_sheet.html"), "w").write(html)
