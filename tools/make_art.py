import base64
import math
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
W, H = 800, 1240
random.seed(1225)

font_b64 = base64.b64encode((ASSETS / "GreatVibes-Regular.ttf").read_bytes()).decode()
parts = []

def pstr(points):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in points)

def polar(cx, cy, r, ang):
    return (cx + r * math.cos(ang), cy + r * math.sin(ang))

def poly(points, fill, stroke="#040a24", sw=3, extra=""):
    return f'<polygon points="{pstr(points)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>'

parts.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<style>
@font-face {{ font-family: "GreatVibes"; src: url("data:font/ttf;base64,{font_b64}") format("truetype"); }}
.script {{ font-family: "GreatVibes", "Segoe Script", cursive; }}
</style>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#0a0a2a"/><stop offset=".45" stop-color="#141650"/><stop offset="1" stop-color="#070b26"/>
</linearGradient>
<radialGradient id="glow" cx=".5" cy=".5" r=".5">
  <stop offset="0" stop-color="#ffe9a6" stop-opacity=".82"/><stop offset=".45" stop-color="#f6c453" stop-opacity=".24"/><stop offset="1" stop-color="#f6c453" stop-opacity="0"/>
</radialGradient>
<radialGradient id="starCore" cx=".38" cy=".32" r=".8">
  <stop offset="0" stop-color="#fff7cc"/><stop offset=".42" stop-color="#f8cc5e"/><stop offset="1" stop-color="#c07c17"/>
</radialGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff4bd"/><stop offset=".48" stop-color="#f7c955"/><stop offset="1" stop-color="#d8931f"/>
</linearGradient>
<linearGradient id="ribbon" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#2b5ade"/><stop offset=".45" stop-color="#183896"/><stop offset="1" stop-color="#0c1f64"/>
</linearGradient>
<linearGradient id="ribbonDark" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#12286f"/><stop offset="1" stop-color="#071139"/>
</linearGradient>
<radialGradient id="redB" cx=".33" cy=".28" r=".82">
  <stop offset="0" stop-color="#ffb7a0"/><stop offset=".18" stop-color="#f0454a"/><stop offset=".55" stop-color="#c21422"/><stop offset="1" stop-color="#68060f"/>
</radialGradient>
<radialGradient id="goldB" cx=".33" cy=".28" r=".82">
  <stop offset="0" stop-color="#fffbd8"/><stop offset=".25" stop-color="#ffd45e"/><stop offset=".62" stop-color="#e59a24"/><stop offset="1" stop-color="#7e4a0b"/>
</radialGradient>
<linearGradient id="leaf" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#06503c"/><stop offset=".55" stop-color="#129667"/><stop offset="1" stop-color="#3ad18f"/>
</linearGradient>
<linearGradient id="tree" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="#34c98d"/><stop offset=".45" stop-color="#0d7c5c"/><stop offset="1" stop-color="#053a31"/>
</linearGradient>
<radialGradient id="vignette" cx=".5" cy=".4" r=".78">
  <stop offset=".52" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#01040f" stop-opacity=".66"/>
</radialGradient>
<linearGradient id="lowerShade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#060c2c" stop-opacity="0"/><stop offset="1" stop-color="#03071c" stop-opacity=".55"/>
</linearGradient>
<filter id="softGlow" x="-60%" y="-60%" width="220%" height="220%">
  <feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="textShadow" x="-10%" y="-20%" width="120%" height="150%">
  <feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#050d33" flood-opacity=".9"/>
</filter>
<path id="leafShape" d="M0 0 C 35 -20 95 -22 150 0 C 95 22 35 20 0 0 Z"/>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
''')

# ---------- 彩繪玻璃背景 ----------
cols, rows = 8, 12
cw, ch = W / cols, H / rows
grid = []
for j in range(rows + 1):
    row = []
    for i in range(cols + 1):
        jx = random.uniform(-22, 22) if 0 < i < cols else 0
        jy = random.uniform(-20, 20) if 0 < j < rows else 0
        row.append((i * cw + jx, j * ch + jy))
    grid.append(row)

upper = ["#16338f", "#1d43ad", "#26208a", "#3d1f95", "#53239b", "#0e4a8f", "#0f5e8a", "#2b1d7a", "#1240a0", "#472a94", "#1a5fa0", "#0d6f8a"]
lower = ["#0b1a55", "#0e246b", "#0a1646", "#122a74", "#0d1d5a", "#101b4e", "#0c2160"]

parts.append('<g id="mosaic">')
for j in range(rows):
    for i in range(cols):
        p00, p10 = grid[j][i], grid[j][i + 1]
        p01, p11 = grid[j + 1][i], grid[j + 1][i + 1]
        for tri in [(p00, p10, p11), (p00, p11, p01)]:
            cy_t = sum(p[1] for p in tri) / 3
            pal = upper if cy_t < 600 else lower
            fill = random.choice(pal)
            op = random.uniform(.62, 1.0) if cy_t > 560 else random.uniform(.82, 1.0)
            parts.append(poly(tri, fill, "#040a24", 3, f'opacity="{op:.2f}"'))
parts.append('</g>')

# ---------- 星芒光暈 ----------
cx, cy = 400, 190
parts.append(f'<circle cx="{cx}" cy="{cy}" r="255" fill="url(#glow)" opacity=".85"/>')

def ring(r_out, r_in, n, palette, sw=3, phase=-math.pi / 2):
    out = []
    for k in range(n):
        a0 = phase + 2 * math.pi * k / n
        a1 = phase + 2 * math.pi * (k + 1) / n
        quad = [polar(cx, cy, r_out, a0), polar(cx, cy, r_out, a1), polar(cx, cy, r_in, a1), polar(cx, cy, r_in, a0)]
        out.append(poly(quad, palette[k % len(palette)], "#040a24", sw))
    return "".join(out)

parts.append('<g id="halo">')
parts.append(ring(170, 146, 32, ["#0e2a78", "#123a8e", "#0c2365", "#1a2f88", "#0c2a70"], 2.2))
parts.append(ring(146, 114, 24, ["#1f7fa8", "#145a9e", "#2c9cb8", "#123d86", "#1b6aa0", "#0f4b7c"]))
parts.append(ring(114, 76, 16, ["#5cc5d0", "#2a82b4", "#8ee0d8", "#2560a8", "#43aabf", "#1a4f96"]))
parts.append(f'<circle cx="{cx}" cy="{cy}" r="76" fill="url(#starCore)" stroke="#f5d27c" stroke-width="3"/>')
for k in range(20):
    a = 2 * math.pi * k / 20
    x1, y1 = polar(cx, cy, 20, a)
    x2, y2 = polar(cx, cy, 73, a)
    parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#cc8d1e" stroke-width="1.8" opacity=".45"/>')
parts.append(f'<ellipse cx="{cx}" cy="{cy+8}" rx="338" ry="128" fill="none" stroke="#f2d792" stroke-width="2" opacity=".32" transform="rotate(9 {cx} {cy+8})"/>')
parts.append(f'<ellipse cx="{cx}" cy="{cy+8}" rx="360" ry="168" fill="none" stroke="#f2d792" stroke-width="1.6" opacity=".2" transform="rotate(-13 {cx} {cy+8})"/>')
parts.append('</g>')

# ---------- 伯利恆之星 ----------
star_pts = []
for k in range(16):
    ang = -math.pi / 2 + k * math.pi / 8
    if k % 4 == 0:
        r = 155
    elif k % 4 == 2:
        r = 104
    else:
        r = 25
    star_pts.append(polar(cx, cy, r, ang))
parts.append('<g id="star">')
parts.append(f'<g filter="url(#softGlow)"><polygon points="{pstr(star_pts)}" fill="url(#gold)" stroke="#8c5512" stroke-width="3" stroke-linejoin="round"/></g>')
for k in range(16):
    x, y = star_pts[k]
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#a86a16" stroke-width="1.4" opacity=".55"/>')
for k in range(0, 16, 2):
    p1, p2 = star_pts[k], star_pts[(k + 1) % 16]
    parts.append(f'<polygon points="{cx},{cy} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="#fff3bd" opacity=".24"/>')
parts.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="#fff6cf" stroke="#c4841c" stroke-width="2"/>')
parts.append('</g>')

# ---------- 松枝 ----------
parts.append('<g id="foliage-left">')
parts.append('<path d="M -20 26 Q 70 34 190 62" fill="none" stroke="#042a22" stroke-width="7" stroke-linecap="round"/>')
parts.append('<path d="M -14 96 Q 50 110 140 160" fill="none" stroke="#042a22" stroke-width="6" stroke-linecap="round"/>')
parts.append('<path d="M 0 160 Q 40 176 96 218" fill="none" stroke="#042a22" stroke-width="5" stroke-linecap="round"/>')
leaves = [
    (-26, 30, 18, 1.05), (0, 88, 42, .95), (8, 146, 62, .82),
    (18, 4, -8, 1.0), (56, 24, 14, .95), (96, 12, 2, .9),
    (46, 78, 34, .85), (86, 110, 52, .72), (132, 10, 8, .8),
    (148, 52, 26, .72), (178, 20, 34, .65), (118, 100, 46, .62),
    (150, 130, 60, .58), (64, 150, 24, .7), (24, 60, -10, .8),
]
for (lx, ly, ang, sc) in leaves:
    parts.append(f'<g transform="translate({lx} {ly}) rotate({ang}) scale({sc})"><use href="#leafShape" fill="url(#leaf)" stroke="#04261f" stroke-width="2.4"/><line x1="6" y1="0" x2="146" y2="0" stroke="#05372b" stroke-width="1.8" opacity=".7"/></g>')
parts.append('</g>')
parts.append('<use href="#foliage-left" transform="translate(800 0) scale(-1 1)"/>')

# ---------- 裝飾球 ----------
def bauble(x, y, r, kind):
    grad = "redB" if kind == "red" else "goldB"
    return f'''<g>
<path d="M {x} 0 Q {x-8} {(y-r)/2:.0f} {x} {y-r-6}" fill="none" stroke="#e7c477" stroke-width="2.2" opacity=".55"/>
<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{grad})" stroke="#3a1708" stroke-width="2.5"/>
<rect x="{x-7}" y="{y-r-10}" width="14" height="12" rx="3" fill="url(#gold)" stroke="#8a5514" stroke-width="1.5"/>
<ellipse cx="{x-r*0.34:.1f}" cy="{y-r*0.38:.1f}" rx="{r*0.24:.1f}" ry="{r*0.14:.1f}" fill="#fff" opacity=".55" transform="rotate(-28 {x-r*0.34:.1f} {y-r*0.38:.1f})"/>
<path d="M {x-r*0.55:.1f} {y+r*0.25:.1f} Q {x-r*0.4:.1f} {y+r*0.62:.1f} {x-r*0.05:.1f} {y+r*0.72:.1f}" fill="none" stroke="#fff" stroke-width="{max(2, r*0.07):.1f}" opacity=".22" stroke-linecap="round"/>
</g>'''

parts.append(bauble(105, 205, 35, "red"))
parts.append(bauble(64, 338, 27, "gold"))
parts.append(bauble(695, 205, 35, "gold"))
parts.append(bauble(736, 338, 27, "red"))

# ---------- 緞帶與 Merry Christmas ----------
parts.append('<g id="ribbon">')
parts.append('<path d="M 122 468 L 46 486 Q 34 512 58 532 L 40 578 L 148 540 Z" fill="url(#ribbonDark)" stroke="#d9a94e" stroke-width="3.5" stroke-linejoin="round"/>')
parts.append('<path d="M 678 468 L 754 486 Q 766 512 742 532 L 760 578 L 652 540 Z" fill="url(#ribbonDark)" stroke="#d9a94e" stroke-width="3.5" stroke-linejoin="round"/>')
parts.append('<path d="M 114 470 L 152 480 L 140 520 Z" fill="#071139" opacity=".6"/>')
parts.append('<path d="M 686 470 L 648 480 L 660 520 Z" fill="#071139" opacity=".6"/>')
banner = "M 104 356 Q 250 326 400 316 Q 550 326 696 356 L 706 500 Q 676 534 612 522 Q 506 552 400 532 Q 294 552 188 522 Q 124 534 94 500 Z"
parts.append(f'<path d="{banner}" fill="url(#ribbon)" stroke="#e6c47a" stroke-width="5" stroke-linejoin="round"/>')
parts.append(f'<path d="{banner}" fill="none" stroke="#f4dca0" stroke-width="1.8" opacity=".7" transform="translate(400 430) scale(.955) translate(-400 -430)"/>')
parts.append('<path d="M 128 366 Q 260 336 400 326" fill="none" stroke="#9dbcff" stroke-width="5" opacity=".22" stroke-linecap="round"/>')
parts.append('<path d="M 672 366 Q 540 336 400 326" fill="none" stroke="#9dbcff" stroke-width="5" opacity=".14" stroke-linecap="round"/>')
parts.append('<g filter="url(#textShadow)">')
parts.append('<text x="400" y="444" text-anchor="middle" class="script" font-size="166" fill="url(#gold)" stroke="#8a5514" stroke-width="2.6" paint-order="stroke">Merry</text>')
parts.append('<text x="400" y="542" text-anchor="middle" class="script" font-size="154" fill="url(#gold)" stroke="#8a5514" stroke-width="2.6" paint-order="stroke">Christmas</text>')
parts.append('</g></g>')

# ---------- 兩側彩繪玻璃聖誕樹 ----------
parts.append('<g id="trees-left">')
tiers = [(38, 600, 66, 742), (38, 664, 82, 846), (38, 762, 98, 962), (38, 880, 110, 1102), (38, 1004, 130, 1244)]
for (tx, top, hw, bottom) in tiers:
    pts = [(tx, top), (tx - hw, bottom), (tx, bottom - 22), (tx + hw, bottom)]
    parts.append(f'<polygon points="{pstr(pts)}" fill="url(#tree)" stroke="#032b24" stroke-width="4" stroke-linejoin="round"/>')
    parts.append(f'<polygon points="{tx},{top+8} {tx-hw*0.86:.0f},{bottom-16} {tx-4},{bottom-26}" fill="#5ee0ae" opacity=".22"/>')
    parts.append(f'<polygon points="{tx-3},{top+18} {tx-14},{bottom-24} {tx+2},{bottom-24}" fill="#a7f5d6" opacity=".16"/>')
    parts.append(f'<polygon points="{tx+4},{top+8} {tx+hw*0.88:.0f},{bottom-16} {tx+8},{bottom-26}" fill="#032a23" opacity=".4"/>')
    parts.append(f'<line x1="{tx-hw*0.55:.0f}" y1="{bottom-34}" x2="{tx+hw*0.55:.0f}" y2="{bottom-34}" stroke="#e8c47a" stroke-width="3" opacity=".35"/>')
parts.append('</g>')
parts.append('<use href="#trees-left" transform="translate(800 0) scale(-1 1)"/>')

# ---------- 底部彩繪玻璃 ----------
parts.append('<g id="gems-bottom">')
gcolors = ["#0d5f7a", "#178a8f", "#1f4fae", "#3a2b8f", "#0f7a63", "#123a86"]
gx = -10
for k in range(12):
    w = 70 + random.uniform(-8, 14)
    h = 55 + random.uniform(0, 22)
    a, b, c = (gx, 1240), (gx + w, 1240), (gx + w * .5, 1240 - h)
    parts.append(poly([a, b, c], gcolors[k % len(gcolors)], "#040a24", 3, 'opacity=".9"'))
    parts.append(poly([(gx + w * .5, 1240 - h), b, (gx + w * .82, 1240 - h * .35)], gcolors[(k + 2) % len(gcolors)], "#040a24", 2, 'opacity=".75"'))
    gx += w * .82
parts.append('</g>')

parts.append('<rect width="800" height="1240" fill="url(#vignette)"/>')
parts.append('<rect y="560" width="800" height="680" fill="url(#lowerShade)"/>')

# ---------- 星點與雪花 ----------
parts.append('<g id="sparkles">')
for _ in range(64):
    x = random.uniform(14, 786)
    y = random.uniform(14, 760)
    if (x - cx) ** 2 + (y - cy) ** 2 < 165 ** 2:
        continue
    r = random.uniform(.9, 2.6)
    op = random.uniform(.18, .65)
    parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#e9f0ff" opacity="{op:.2f}"/>')
for (sx, sy, ss) in [(60, 560, 8), (735, 600, 9), (120, 610, 5), (690, 545, 5), (35, 470, 6), (770, 450, 7), (400, 585, 5)]:
    parts.append(f'<path d="M {sx} {sy-ss} Q {sx} {sy} {sx+ss} {sy} Q {sx} {sy} {sx} {sy+ss} Q {sx} {sy} {sx-ss} {sy} Q {sx} {sy} {sx} {sy-ss} Z" fill="#f4e2b0" opacity=".5"/>')
parts.append('</g>')
parts.append('</svg>')

svg = "\n".join(parts)
(ASSETS / "card-art.svg").write_text(svg, encoding="utf-8")
print("wrote", ASSETS / "card-art.svg", len(svg), "chars")
