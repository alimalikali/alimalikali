#!/usr/bin/env python3
"""Generate the garden-edition SVG assets for the profile README.

Everything is hand-drawn SVG built from simple primitives (rose = layered
ellipses, leaf = two quadratics, rings = wobbly circle). Edit the data below,
rerun, commit. Output: assets/garden/*.svg
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "garden")
os.makedirs(OUT, exist_ok=True)

# --- palette: parchment + botanical green + rose crimson + gold (3 hues) ---
PAPER = "#f6f1e4"
INK = "#243528"
GREEN = "#3f7d4e"
CRIMSON = "#b23a4d"
GOLD = "#c9a24b"
MUTED = "#7a7364"

MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
SERIF = "Georgia,'Times New Roman',serif"

def w(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)

def svg(name, inner, width, height, label=""):
    w(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{label}">{inner}</svg>')

# --- primitives ---

def leaf(x, y, length, angle, color=GREEN, fill=True):
    """A leaf as two mirrored quadratics, rotated around its base point."""
    l = length
    paint = f'fill="{color}" stroke="{INK}" stroke-width="1"' if fill else f'fill="none" stroke="{color}" stroke-width="1.5"'
    return (f'<path transform="translate({x} {y}) rotate({angle})" '
            f'd="M0 0 Q {l*0.5:.1f} {-l*0.32:.1f} {l:.1f} 0 Q {l*0.5:.1f} {l*0.32:.1f} 0 0 Z" {paint}/>')

def vine(x1, y1, x2, y2, n=7, color=GREEN, amp=8, leaf_len=14):
    """Bezier stem with alternating leaves along it."""
    dx, dy = x2 - x1, y2 - y1
    cx1 = x1 + dx / 3
    cy1 = y1 + dy / 3 - amp
    cx2 = x1 + 2 * dx / 3
    cy2 = y1 + 2 * dy / 3 + amp
    out = [f'<path d="M{x1} {y1} C {cx1:.0f} {cy1:.0f} {cx2:.0f} {cy2:.0f} {x2} {y2}" fill="none" stroke="{color}" stroke-width="2"/>']
    for i in range(1, n + 1):
        t = i / (n + 1)
        # point on cubic bezier
        px = (1-t)**3*x1 + 3*(1-t)**2*t*cx1 + 3*(1-t)*t*t*cx2 + t**3*x2
        py = (1-t)**3*y1 + 3*(1-t)**2*t*cy1 + 3*(1-t)*t*t*cy2 + t**3*y2
        ang = -30 if i % 2 else 150
        out.append(leaf(px, py, leaf_len, ang))
    return "".join(out)

def rose(cx, cy, r, petal=CRIMSON, heart=GOLD):
    """Stylized rose: two rings of rotated ellipses + a gold heart."""
    out = []
    for i in range(8):
        a = i * 45
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.55:.1f}" ry="{r*0.30:.1f}" '
                   f'transform="rotate({a} {cx} {cy}) translate({r*0.45:.1f} 0)" fill="{petal}" stroke="{INK}" stroke-width="1"/>')
    for i in range(6):
        a = i * 60 + 25
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.38:.1f}" ry="{r*0.20:.1f}" '
                   f'transform="rotate({a} {cx} {cy}) translate({r*0.24:.1f} 0)" fill="{petal}" stroke="{INK}" stroke-width="1"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.16:.1f}" fill="{heart}" stroke="{INK}" stroke-width="1"/>')
    return "".join(out)

def rings(cx, cy, n=7, step=9, color=INK):
    """Tree rings: wobbly concentric circles (growth over years)."""
    out = []
    for i in range(1, n + 1):
        r = i * step
        pts = []
        for k in range(48):
            a = 2 * math.pi * k / 48
            wob = 1 + 0.06 * math.sin(3 * a + i) + 0.03 * math.cos(5 * a + i * 2)
            pts.append(f'{cx + r*wob*math.cos(a):.1f},{cy + r*wob*math.sin(a):.1f}')
        out.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{2.2 if i == n else 1}" opacity="{0.35 + 0.09*i}"/>')
    return "".join(out)

def fern(cx, cy, length, angle=90, leaves=6, color=GREEN):
    """Frond: central stem with paired leaflets shrinking toward the tip."""
    out = [f'<g transform="translate({cx} {cy}) rotate({angle - 90})">']
    out.append(f'<path d="M0 0 Q {length*0.15} {-length*0.5} 0 {-length}" fill="none" stroke="{color}" stroke-width="2"/>')
    for i in range(1, leaves + 1):
        t = i / (leaves + 1)
        y = -length * t
        ll = length * 0.32 * (1 - t * 0.7)
        out.append(leaf(0, y, ll, -25 + 10 * t, color))
        out.append(leaf(0, y, ll, 205 - 10 * t, color))
    out.append("</g>")
    return "".join(out)

def frame(inner, width, height, m=16):
    return (f'<rect width="{width}" height="{height}" fill="{PAPER}"/>'
            f'<rect x="{m}" y="{m}" width="{width-2*m}" height="{height-2*m}" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{m+6}" y="{m+6}" width="{width-2*m-12}" height="{height-2*m-12}" fill="none" stroke="{INK}" stroke-width="0.8" opacity="0.5"/>'
            + inner)

def tag(x, y, label, size=13, h=26, pad=8, bg=PAPER, fg=INK):
    tw = len(label) * size * 0.62 + pad * 2
    g = (f'<g><rect x="{x:.0f}" y="{y}" width="{tw:.0f}" height="{h}" rx="{h/2}" fill="{bg}" stroke="{INK}" stroke-width="1.3"/>'
         f'<text x="{x + tw/2:.0f}" y="{y + h/2 + size*0.35:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{fg}">{label}</text></g>')
    return g, tw

# ================= assets =================

# --- hero ---
hero = f'''
<g transform="translate(60 120)">
  <text x="0" y="30" font-family="{SERIF}" font-size="96" font-weight="600" letter-spacing="6" fill="{INK}">Ali Malik</text>
</g>
<text x="66" y="176" font-family="{SERIF}" font-style="italic" font-size="22" fill="{MUTED}">fullstack engineer · tends systems like a garden</text>
{rose(1050, 70, 30)}
{rose(1105, 130, 22)}
{rose(980, 130, 16)}
{leaf(1010, 100, 22, -140)}
{leaf(1080, 105, 22, -40)}
{leaf(1030, 160, 18, 120)}
{leaf(1110, 90, 18, -70)}
{vine(60, 210, 1140, 210, n=16, amp=6, leaf_len=16)}
'''
svg("hero.svg", frame(hero, 1200, 240), 1200, 240, "Ali Malik, fullstack engineer")

# --- vine divider ---
divider = vine(30, 30, 1170, 30, n=20, amp=7, leaf_len=13) + rose(600, 30, 14) + rose(300, 30, 10) + rose(900, 30, 10)
svg("divider.svg", f'<rect width="1200" height="60" fill="{PAPER}"/>{divider}', 1200, 60, "vine divider")

# --- tree rings: years ---
rings_svg = rings(120, 130, n=7, step=11)
rings_svg += f'<text x="270" y="120" font-family="{MONO}" font-size="76" font-weight="800" fill="{CRIMSON}" stroke="{INK}" stroke-width="1.5" paint-order="stroke">10+</text>'
rings_svg += f'<text x="272" y="152" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{INK}">YEARS OF GROWTH</text>'
rings_svg += f'<text x="270" y="186" font-family="{SERIF}" font-style="italic" font-size="24" fill="{MUTED}">one ring per year, no shortcuts</text>'
x = 700
for label in ["TYPESCRIPT", "PYTHON", "RUST", "REACT", "LLM AGENTS"]:
    g, tw = tag(x, 118, label)
    rings_svg += g
    x += tw + 8
    if x > 1050:
        x = 700
svg("rings.svg", frame(rings_svg, 1200, 240), 1200, 240, "10+ years of growth, one ring per year")

# --- buttons ---
btns = f'''
<g font-family="{MONO}" font-size="18" font-weight="700" letter-spacing="2">
  <a href="https://alizulfiqarmalik.vercel.app/"><rect x="40" y="30" width="250" height="46" rx="23" fill="{INK}"/><text x="165" y="59" text-anchor="middle" fill="{PAPER}">PORTFOLIO</text></a>
  <a href="mailto:ali.polymath.dev@gmail.com"><rect x="310" y="30" width="250" height="46" rx="23" fill="{CRIMSON}" stroke="{INK}" stroke-width="2"/><text x="435" y="59" text-anchor="middle" fill="{PAPER}">EMAIL ME</text></a>
  <a href="https://www.linkedin.com/in/alizulfiqarmalik"><rect x="580" y="30" width="250" height="46" rx="23" fill="{GREEN}"/><text x="705" y="59" text-anchor="middle" fill="{PAPER}">LINKEDIN</text></a>
  <a href="https://github.com/alimalikali?tab=repositories"><rect x="850" y="30" width="250" height="46" rx="23" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><text x="975" y="59" text-anchor="middle" fill="{INK}">ALL REPOS</text></a>
</g>
'''
svg("buttons.svg", frame(btns, 1200, 106), 1200, 106, "Portfolio, email, LinkedIn, all repos")

# --- location ---
loc = f'''
<g transform="translate(60 110)">
  <circle cx="30" cy="0" r="26" fill="none" stroke="{GREEN}" stroke-width="5"/>
  <circle cx="30" cy="-6" r="9" fill="{CRIMSON}"/>
  <path d="M30 24 l0 18" stroke="{CRIMSON}" stroke-width="6"/>
</g>
<text x="150" y="92" font-family="{MONO}" font-size="15" letter-spacing="4" fill="{GREEN}">ROOTED IN</text>
<text x="150" y="140" font-family="{SERIF}" font-size="40" font-weight="600" fill="{INK}">Pakistan</text>
<g transform="translate(920 60)">
  <rect x="0" y="20" width="220" height="52" rx="8" fill="{INK}"/>
  <text x="110" y="43" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{GOLD}">PKT · UTC+5</text>
  <text x="110" y="62" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{PAPER}">OPEN TO REMOTE</text>
</g>
{leaf(880, 120, 20, -120)}
{leaf(1160, 110, 20, -60)}
'''
svg("location.svg", frame(loc, 1200, 200), 1200, 200, "Rooted in Pakistan, UTC+5, open to remote")

# --- section header ---
def section(num, title):
    s = f'''
<circle cx="80" cy="50" r="30" fill="{CRIMSON}" stroke="{INK}" stroke-width="2"/>
<text x="80" y="58" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="700" fill="{PAPER}">{num}</text>
<text x="130" y="64" font-family="{SERIF}" font-size="44" font-weight="600" letter-spacing="2" fill="{INK}">{title}</text>
{leaf(360 if len(title) < 6 else 430, 50, 18, -20)}
{leaf(380 if len(title) < 6 else 450, 50, 18, 160)}
'''
    svg(f"section-{num}.svg", f'<rect width="1200" height="100" fill="{PAPER}"/>{s}', 1200, 100, f"{num} {title}")

section("01", "Stack")
section("02", "Work")

# --- botanical plates ---
def plate(name, title, flower, species, color):
    """flower: svg snippet; species: [(common, latin)]"""
    rows = ""
    y = 150
    for common, latin in species:
        rows += (f'<text x="40" y="{y}" font-family="{MONO}" font-size="15" font-weight="700" fill="{INK}">{common}</text>'
                 f'<text x="40" y="{y+18}" font-family="{SERIF}" font-style="italic" font-size="14" fill="{MUTED}">{latin}</text>')
        y += 46
    h = max(320, y + 10)
    s = f'''
<rect width="560" height="{h}" fill="{PAPER}"/>
<rect x="8" y="8" width="544" height="{h-16}" fill="none" stroke="{INK}" stroke-width="2"/>
<text x="40" y="52" font-family="{MONO}" font-size="19" letter-spacing="4" font-weight="700" fill="{color}">{title}</text>
<line x1="40" y1="64" x2="520" y2="64" stroke="{INK}" stroke-width="1"/>
<g transform="translate(430 96)">{flower}</g>
{rows}
'''
    svg(name, s, 560, h, f"{title} botanical plate")

plate("plate-frontend.svg", "FRONTEND", rose(0, 0, 26) + leaf(0, 20, 26, 140) + leaf(0, 22, 22, 40),
      [("React", "Rosa reactiva"), ("Next.js", "Hedera nexa"), ("TypeScript", "Rosa scripta"),
       ("Tailwind", "Arundo ventosa"), ("HTML / CSS", "Herba structura")], CRIMSON)

plate("plate-backend.svg", "BACKEND", fern(0, 30, 70) + rose(20, 10, 12),
      [("Node.js", "Acer nodum"), ("Python", "Pteris pythonica"), ("PostgreSQL", "Quercus data"),
       ("Redis", "Cactacea celer"), ("Rust", "Carduus ferrugineus")], GREEN)

plate("plate-mobile.svg", "MOBILE", rose(0, 0, 22, heart=GREEN) + leaf(0, 16, 22, 135),
      [("React Native", "Lathyrus mobilis"), ("Expo", "Lathyrus expedita"), ("Electron", "Papilio electronica")], GOLD)

plate("plate-tooling.svg", "TOOLING", fern(0, 30, 60, color=GOLD) + leaf(10, 20, 18, -30, color=GREEN),
      [("Git", "Vitis versionum"), ("Docker", "Nymphaea dockeri"), ("Linux", "Tilia pingua"),
       ("Claude Code", "Sagitta animata")], INK)

# --- project specimens: potted plants ---
def spec(name, title, kind, status, desc, tags, color, plant):
    rows, x, y = "", 30, 232
    for it in tags:
        g, tw = tag(x, y, it, size=12, h=24, pad=7)
        rows += g
        x += tw + 8
    h = y + 64
    s = f'''
<rect width="420" height="{h}" fill="{PAPER}"/>
<rect x="6" y="6" width="408" height="{h-12}" fill="none" stroke="{INK}" stroke-width="2"/>
<rect x="6" y="6" width="408" height="7" fill="{color}"/>
<text x="30" y="48" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">SPECIMEN {name.split('-')[1]} · {kind}</text>
<rect x="290" y="26" width="100" height="24" fill="{INK}"/>
<text x="340" y="43" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GOLD}">{status}</text>
<g transform="translate(210 150)">{plant}</g>
<text x="30" y="150" font-family="{SERIF}" font-size="30" font-weight="600" fill="{INK}">{title}</text>
<text x="30" y="180" font-family="{MONO}" font-size="13" fill="{MUTED}">{desc}</text>
{rows}
'''
    svg(f"{name}.svg", s, 420, h, f"{title}: {desc}")

spec("spec-01", "MCPClinic", "AI · MCP", "REPO", "Testing and tooling for MCP servers.", ["TypeScript"], CRIMSON,
      rose(0, -20, 18) + leaf(0, 0, 20, 140) + leaf(0, 0, 20, 40))
spec("spec-02", "IntentLedger", "AI · DEV", "REPO", "Which decision applies to this change?", ["Python"], GREEN,
      fern(0, 30, 55))
spec("spec-03", "pup-portman", "CLI", "LIVE", "Find and kill processes on any port.", ["JavaScript"], GOLD,
      rose(0, -14, 13, heart=GREEN) + leaf(0, 2, 16, -120))
spec("spec-04", "Ledgerly", "DESKTOP", "REPO", "Expense tracker desktop app.", ["Electron", "TypeScript"], CRIMSON,
      fern(0, 30, 50, color=GOLD))
spec("spec-05", "Viral-Shorts-AI", "AI · VIDEO", "LOCAL", "Long video in, captioned shorts out.", ["Python", "FFmpeg"], GREEN,
      rose(0, -18, 16) + leaf(0, 0, 18, 140) + leaf(0, 0, 18, 40) + leaf(0, 10, 18, -90))
spec("spec-06", "debate-lab", "AI · WEB", "REPO", "Structured debates against AI providers.", ["TypeScript"], GOLD,
      fern(0, 28, 48, color=CRIMSON))

print("written to", OUT)
