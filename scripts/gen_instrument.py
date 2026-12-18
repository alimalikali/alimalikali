#!/usr/bin/env python3
"""The Instrument: an astrolabe hero generated from real GitHub data.

Reads data/github.json, writes assets/instrument/hero.svg.
Palette: verdigris ink, brass, ivory, patina. Palette and geometry are
constants; data changes what is engraved on the plate.
"""
import json
import math
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "assets", "instrument")
os.makedirs(OUT, exist_ok=True)

BG = "#0d1b1e"
BRASS = "#c9a24b"
IVORY = "#f2ead6"
PATINA = "#3f6f5f"

SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"

data = json.load(open(os.path.join(ROOT, "data", "github.json")))
langs = data["languages"]
top4 = list(langs.items())[:4]
rest = sum(v for _, v in list(langs.items())[4:])
total = sum(langs.values())
petals = top4 + [("other", rest)]

W, H = 1200, 420
CX, CY, R = 880, 200, 140  # dial center

def polar(r, deg):
    a = math.radians(deg)
    return CX + r * math.cos(a), CY + r * math.sin(a)

def arc_path(r, a0, a1):
    x0, y0 = polar(r, a0)
    x1, y1 = polar(r, a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M {x0:.2f} {y0:.2f} A {r} {r} 0 {large} 1 {x1:.2f} {y1:.2f}"

def fmt(n):
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n/1_000:.0f}K"
    return str(n)

# ---- limb: double ring + 5-degree ticks ----
limb = [f'<circle cx="{CX}" cy="{CY}" r="{R+46}" fill="none" stroke="{BRASS}" stroke-width="1.6"/>',
        f'<circle cx="{CX}" cy="{CY}" r="{R+36}" fill="none" stroke="{BRASS}" stroke-width="0.8"/>']
for deg in range(0, 360, 5):
    major = deg % 30 == 0
    r0 = R + 26 if major else R + 31
    x0, y0 = polar(r0, deg)
    x1, y1 = polar(R + 35, deg)
    limb.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{BRASS}" stroke-width="{1.2 if major else 0.5}" opacity="{0.95 if major else 0.6}"/>')
    if major:
        tx, ty = polar(R + 55, deg)
        limb.append(f'<text x="{tx:.1f}" y="{ty+3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{BRASS}" opacity="0.75">{deg}</text>')

# ---- ornamental interlacing between the rings (rotated motifs) ----
lace = []
for i in range(36):
    deg = i * 10
    x, y = polar(R + 41, deg)
    rot = deg + (45 if i % 2 else 0)
    lace.append(f'<use href="#filigree" x="{x-8:.1f}" y="{y-8:.1f}" transform="rotate({rot} {x:.1f} {y:.1f})"/>')

# ---- inner plate with hatching ----
plate = [f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{BG}" stroke="{BRASS}" stroke-width="1"/>']
hatch = []
for k in range(-R, R, 14):
    dx = math.sqrt(max(R * R - k * k, 0))
    hatch.append(f'<line x1="{CX-dx:.0f}" y1="{CY+k}" x2="{CX+dx:.0f}" y2="{CY+k}" stroke="{BRASS}" stroke-width="0.3" opacity="0.22"/>')
plate.append("".join(hatch))
plate.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{BRASS}" stroke-width="1"/>')

# ---- language petals: annular sectors, full 360 circle, proportional ----
petal_colors = [BRASS, IVORY, PATINA, "#8a6f2e", "#5d4a1f"]
petals_svg = []
angle = -90.0
for (name, n), color in zip(petals, petal_colors):
    sweep = 360.0 * n / total
    if sweep < 0.5:
        angle += sweep
        continue
    r_out, r_in = R - 22, R - 92
    a0, a1 = angle, angle + sweep
    x0, y0 = polar(r_out, a0)
    x1, y1 = polar(r_out, a1)
    x2, y2 = polar(r_in, a1)
    x3, y3 = polar(r_in, a0)
    large = 1 if sweep > 180 else 0
    petals_svg.append(
        f'<path d="M {x0:.2f} {y0:.2f} A {r_out} {r_out} 0 {large} 1 {x1:.2f} {y1:.2f} '
        f'L {x2:.2f} {y2:.2f} A {r_in} {r_in} 0 {large} 0 {x3:.2f} {y3:.2f} Z" '
        f'fill="{color}" opacity="0.85" stroke="{BG}" stroke-width="1.5"/>')
    if sweep > 8:
        lx, ly = polar((r_out + r_in) / 2, a0 + sweep / 2)
        pct = 100 * n / total
        petals_svg.append(f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{BG}">{pct:.0f}%</text>')
    angle += sweep

# ---- rete: rotating star pointer ----
rete = ['<g id="rete">',
        '<animateTransform attributeName="transform" type="rotate" from="0 880 210" to="360 880 210" dur="180s" repeatCount="indefinite"/>',
        f'<circle cx="{CX}" cy="{CY}" r="{R-100}" fill="none" stroke="{IVORY}" stroke-width="0.8" opacity="0.9"/>']
for deg, r in [(20, R - 104), (75, R - 120), (130, R - 108), (190, R - 118), (250, R - 106), (310, R - 114)]:
    x, y = polar(r, deg)
    rete.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{IVORY}"/>')
    tx, ty = polar(r - 16, deg)
    rete.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="1.1" fill="{IVORY}" opacity="0.7"/>')
x, y = polar(R - 120, 20)
x0, y0 = polar(R - 96, 20)
rete.append(f'<line x1="{CX}" y1="{CY}" x2="{x0:.1f}" y2="{y0:.1f}" stroke="{IVORY}" stroke-width="1.2" opacity="0.85"/>')
rete.append(f'<circle cx="{CX}" cy="{CY}" r="4" fill="{BRASS}" stroke="{IVORY}" stroke-width="0.8"/>')
rete.append('</g>')

# ---- typography column ----
years = 2026 - int(data["created"][:4])
type_col = f'''
<text x="60" y="96" font-family="{MONO}" font-size="12" letter-spacing="5" fill="{PATINA}">GITHUB / {data["login"].upper()}</text>
<text x="56" y="196" font-family="{SERIF}" font-size="86" letter-spacing="3" fill="{IVORY}">ALI</text>
<text x="56" y="272" font-family="{SERIF}" font-size="86" letter-spacing="3" fill="{IVORY}">MALIK</text>
<line x1="60" y1="292" x2="330" y2="292" stroke="{BRASS}" stroke-width="1"/>
<text x="60" y="318" font-family="{SERIF}" font-style="italic" font-size="17" fill="{BRASS}">fullstack engineer · instrument at rest, mind in motion</text>
<text x="60" y="352" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{PATINA}">{data["repos"]} REPOS · {years} YEARS · {len(data["languages"])} LANGUAGES · {fmt(total)} LINES</text>
'''

# ---- cartouche in the left column, under the data line ----
cart = f'''
<rect x="60" y="368" width="300" height="30" fill="none" stroke="{BRASS}" stroke-width="0.8"/>
<text x="72" y="388" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{BRASS}">MMXXII · INSCRIBED MMXXVI</text>
'''

inner = f'''
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect x="10" y="10" width="{W-20}" height="{H-20}" fill="none" stroke="{BRASS}" stroke-width="0.8" opacity="0.5"/>
<defs>
  <g id="filigree">
    <path d="M8 0 Q 12 6 8 12 Q 4 6 8 0 Z" fill="none" stroke="{BRASS}" stroke-width="0.7"/>
    <circle cx="8" cy="6" r="1" fill="{PATINA}"/>
  </g>
</defs>
{type_col}
{"".join(limb)}
{"".join(lace)}
{"".join(plate)}
{"".join(petals_svg)}
{"".join(rete)}
{cart}
'''

svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Astrolabe instrument engraved with the GitHub data of Ali Malik">{inner}</svg>'
open(os.path.join(OUT, "hero.svg"), "w").write(svg)
print("wrote", os.path.join(OUT, "hero.svg"), len(svg), "bytes")
