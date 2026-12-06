import base64, io, json, re
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / 'build'
PAGES = BUILD / 'pages'
ASSETS = ROOT / 'assets'
FONTS = ASSETS / 'fonts'

def img64(path, maxw=180, fmt='PNG'):
    im = Image.open(path).convert('RGB')
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, fmt, quality=88) if fmt == 'JPEG' else im.save(b, fmt, optimize=True)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(b.getvalue()).decode()

def font64(p):
    return base64.b64encode(open(p, 'rb').read()).decode()

def ic(name, h=38):
    return f'<img class="ic" style="height:{h}px" src="{img64(ASSETS / "icons" / f"{name}.png", 340)}">'

def tile(name, w=320):
    return img64(ASSETS / 'tiles' / f'{name}.png', w, 'JPEG')

fonts = f"""
@font-face{{font-family:Rye;src:url(data:font/woff2;base64,{font64(FONTS / 'rye-latin-400-normal.woff2')}) format('woff2')}}
@font-face{{font-family:RC;font-weight:400;src:url(data:font/woff2;base64,{font64(FONTS / 'roboto-condensed-latin-400-normal.woff2')}) format('woff2')}}
@font-face{{font-family:RC;font-weight:700;src:url(data:font/woff2;base64,{font64(FONTS / 'roboto-condensed-latin-700-normal.woff2')}) format('woff2')}}
@font-face{{font-family:RC;font-style:italic;src:url(data:font/woff2;base64,{font64(FONTS / 'roboto-condensed-latin-400-italic.woff2')}) format('woff2')}}
"""

css = """
@page{size:Letter;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:RC,sans-serif;color:#2b1d14;font-size:9.4pt;line-height:1.26}
.page{width:8.5in;height:11in;padding:.36in .4in .32in;background:#fbf4e4;overflow:hidden;position:relative;page-break-after:always}
.tag{position:absolute;top:.2in;right:.4in;font-size:7.5pt;letter-spacing:.6px;text-transform:uppercase;color:#a07c5c}
h1{font-family:Rye,serif;font-weight:400;font-size:23pt;margin:0;color:#6b2d1a;letter-spacing:.3px}
.sub{font-size:9.4pt;color:#6b4b35;margin:1px 0 8px}
.bar{font-family:Rye,serif;font-weight:400;background:#6b2d1a;color:#fbf4e4;font-size:11.5pt;padding:2px 8px 1px;margin:10px 0 6px;border-radius:3px}
.cols{display:grid;gap:12px}
.box{background:#fffaf0;border:1px solid #c9ad84;border-radius:5px;padding:6px 9px}
.ic{vertical-align:middle;border-radius:3px;background:#efe1c4}
.gl{display:grid;grid-template-columns:auto 1fr;gap:5px 9px;align-items:center}
.gl .i{text-align:center;min-width:50px}
.icons{font-size:11pt;line-height:1.3}.icons .gl{gap:10px 14px}.icons .gl .i{min-width:90px}.icons .note{font-size:9.8pt}.icons .bar{font-size:13pt;margin:14px 0 8px}
.gl .t b{color:#6b2d1a}
.rules p{margin:0 0 4px}
.note{font-size:8.6pt;color:#5a3f2c;margin-top:3px}
.foot{position:absolute;bottom:.14in;left:.4in;right:.4in;font-size:7pt;color:#8a6d55;text-align:center}
.step{display:grid;grid-template-columns:30px 1fr;gap:8px;align-items:start;margin-bottom:6px}
.step .n{font-family:Rye,serif;background:#6b2d1a;color:#fbf4e4;border-radius:50%;width:28px;height:28px;text-align:center;line-height:29px;font-size:13pt}
table{border-collapse:collapse;width:100%}
td,th{padding:3px 5px;vertical-align:middle}
th{font-size:8.8pt;text-align:left;color:#6b2d1a;border-bottom:1px solid #c9ad84}
tr+tr td{border-top:1px solid #eadcc2}
.anat{position:relative}
.anat img{border-radius:7px;display:block}
.lbl{position:absolute;font-size:8.4pt;font-weight:700;color:#fff;background:#6b2d1a;padding:0 4px;border-radius:2px;white-space:nowrap}
/* page 3 tiles */
.tile{display:grid;grid-template-columns:81px 1fr;gap:8px;align-items:start;padding:4px 0;font-size:9.2pt;line-height:1.22}
.ng .tile{grid-template-columns:69px 1fr;gap:6px}.ng .tile img{width:69px}
.tile img{width:81px;border-radius:5px}
.tile .h{font-weight:700;color:#6b2d1a}
.tile .h span{font-weight:400;color:#6b4b35}
.tile ol{margin:0;padding-left:14px} .tile li{margin:0}
.ng{display:grid;grid-template-columns:repeat(4,1fr);gap:4px 10px}
.pg{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
.pg .tile{border-top:1px solid #eadcc2}
.colh{font-family:Rye,serif;color:#6b2d1a;font-size:11pt;text-align:center;margin-bottom:1px}
/* page 4 */
.p3i{vertical-align:middle;border-radius:2px;margin-right:2px}
.smrow{display:flex;gap:3px;margin:4px 0 2px}
.tasks{display:grid;grid-template-columns:1fr 1fr;gap:3px 10px}
.tasks div{display:flex;align-items:center;gap:6px}
.cattle td{padding:1px 4px}
.p3 .small{font-size:8.6pt;line-height:1.24}
.p3 .note{font-size:8.2pt}
.p3 .bar{margin:8px 0 4px}
"""

N = json.load(open(BUILD / 'content.json'))

def tile_html(t):
    acts = t['acts']
    body = ('<ol>' + ''.join(f'<li>{a}</li>' for a in acts) + '</ol>') if len(acts) > 1 else f'<div>{acts[0]}</div>'
    return f'<div class="tile"><img src="{tile(t["img"])}"><div><div class="h">{t["id"]} <span>{t.get("meta","")}</span></div>{body}</div></div>'

def icons(s):
    s = re.sub(r'\{\{ic:([a-z0-9_]+)(?::(\d+))?\}\}', lambda m: ic(m.group(1), int(m.group(2) or 38)), s)
    s = re.sub(r'\{\{p3:([a-z0-9_]+):(\d+)\}\}', lambda m: f'<img class="p3i" style="height:{m.group(2)}px" src="{img64(ASSETS / "reference-images" / f"{m.group(1)}.png", 260, "JPEG")}">', s)
    return s.replace('{{anat}}', tile('p2_03', 420))

p1 = icons(open(PAGES / 'page1.html').read())
p2 = icons(open(PAGES / 'page2a.html').read())
p2b = icons(open(PAGES / 'page2b.html').read())
neutral = ''.join(tile_html(t) for t in N['neutral'])
priv = ''.join(tile_html(a) + tile_html(b) for a, b in zip(N['a'], N['b']))
half_a = ''.join(tile_html(a) + tile_html(b) for a, b in zip(N['a'][:5], N['b'][:5]))
half_b = ''.join(tile_html(a) + tile_html(b) for a, b in zip(N['a'][5:], N['b'][5:]))
p3 = f"""
<div class="page bld">
<div class="tag">Sheet 3 · front</div>
<h1>Every building</h1>
<div class="sub">The numbers are each tile's local actions, done in any order; "or" means pick one. Builders and points are on each tile's top corners.</div>
<div class="bar" style="margin-top:4px">Neutral buildings (anyone may use)</div>
<div class="ng">{neutral}<div class="note" style="padding-top:6px"><b>B</b> is the only neutral building that places your own buildings (builder-row bonuses on your board also do, at $1 per builder).</div></div>
<div class="bar">Private buildings 1–5 (everyone has the same set)</div>
<div class="pg"><div class="colh">Side a</div><div class="colh">Side b</div>{half_a}</div>
<div class="foot">Building text and art from the official Second Edition Appendix (eggertspiele / Plan B Games)</div>
</div>
<div class="page bld">
<div class="tag">Sheet 3 · back</div>
<h1>Every building, continued</h1>
<div class="sub">Private buildings 6–12, and the rules for placing buildings.</div>
<div class="bar" style="margin-top:4px">Private buildings 6–12</div>
<div class="pg"><div class="colh">Side a</div><div class="colh">Side b</div>{half_b}</div>
<div class="bar">Building rules at a glance</div>
<div class="cols" style="grid-template-columns:1fr 1fr;gap:16px"><div class="rules">
<p><b>Placing:</b> use neutral building B ($2 per builder the tile needs) or a builder-row bonus on your board ($1 per builder). You must have at least that many builders. Put it on any empty building space.</p>
<p><b>Replacing:</b> swap one of your buildings for a higher-valued one; you need, and pay for, only the difference in builders. It's the only way to place tiles needing more than 6 builders.</p>
<p><b>Woods:</b> building spaces with a tree icon. Risk-action spaces give your building an extra action.</p>
</div><div class="rules">
<p><b>Fees:</b> other players pay you for each hand on your building when they stop on it or walk past: green $2, black $1. You never pay at your own buildings.</p>
<p><b>Once per turn:</b> you can't use the local actions of the same building (same number and letter) twice in one turn, including by copying with 6b. If you replace the building your herder is on, you can't use the new one that turn.</p>
<p><b>Scoring:</b> each building you have on the board scores its printed points.</p>
</div></div>
<div class="foot">Building text and art from the official Second Edition Appendix (eggertspiele / Plan B Games)</div>
</div>"""
p4 = icons(open(PAGES / 'page4.html').read())

html = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{fonts}{css}</style></head><body>{p1}{p2}{p2b}{p4}{p3}</body></html>"
open(BUILD / 'aid.html', 'w').write(html)
print('html bytes', len(html))
