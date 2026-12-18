#!/usr/bin/env python3
"""Generate the Islamic-geometry edition SVG assets for the profile README.

Warm ivory / terracotta / ink editorial palette. Motifs are built from
8-fold girih primitives (rotated squares, star rosettes, pointed arches).
Rerun after editing the data at the bottom. Output: assets/geo/*.svg
"""
import math
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "geo")
os.makedirs(OUT, exist_ok=True)

# --- palette: ivory paper, ink, terracotta, gold, deep teal ---
IVORY = "#f6efe0"
INK = "#211d16"
TERRA = "#c2502a"
GOLD = "#c9a24b"
TEAL = "#1f4f4a"
MUTED = "#7a7264"

SERIF = "Georgia,'Times New Roman',serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
ARABIC = "'Noto Naskh Arabic','Amiri','Scheherazade New',serif"

def w(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)

def svg(name, inner, width, height, label=""):
    w(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{label}">{inner}</svg>')

# --- girih primitives ---

def square(cx, cy, r, angle=0):
    pts = []
    for k in range(4):
        a = math.radians(angle + 90 * k)
        pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
    return " ".join(pts)

def star8(cx, cy, r, color, stroke=None, sw=1):
    """8-point star = two rotated squares."""
    fill = f'fill="{color}"' if color else 'fill="none"'
    st = f'stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    pts = []
    for k in range(8):
        a = math.radians(45 * k)
        rr = r if k % 2 == 0 else r * 0.55
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" {fill} {st}/>'

def rosette(cx, cy, r, color=TERRA, accent=GOLD):
    out = [f'<circle cx="{cx}" cy="{cy}" r="{r*1.12:.1f}" fill="none" stroke="{INK}" stroke-width="1"/>']
    out.append(star8(cx, cy, r, color))
    out.append(f'<polygon points="{square(cx, cy, r*0.62, 45)}" fill="none" stroke="{IVORY}" stroke-width="1"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*0.22:.1f}" fill="{accent}" stroke="{INK}" stroke-width="0.8"/>')
    for k in range(8):
        a = math.radians(45 * k)
        out.append(f'<circle cx="{cx + r*0.78*math.cos(a):.1f}" cy="{cy + r*0.78*math.sin(a):.1f}" r="{r*0.07:.1f}" fill="{accent}"/>')
    return "".join(out)

def arch(x, y, w, h, fill="none", stroke=INK, sw=2):
    """Pointed mihrab arch: two arcs meeting at apex, straight sides."""
    apex = (x + w / 2, y)
    spring = y + h * 0.42           # where the arch curve starts
    cx_l, cx_r = x + w * 0.18, x + w * 0.82
    rr = w * 0.64
    return (f'<path d="M {x} {y+h} L {x} {spring:.1f} '
            f'A {rr:.1f} {rr:.1f} 0 0 1 {apex[0]:.1f} {apex[1]:.1f} '
            f'A {rr:.1f} {rr:.1f} 0 0 1 {x+w} {spring:.1f} '
            f'L {x+w} {y+h} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def band(width, height, color=INK, step=40):
    """Girih band: hexagons bound by interlocking triangles."""
    out = []
    y = height / 2
    for i in range(0, width + step, step):
        out.append(f'<polygon points="{i},{y-height*0.42:.0f} {i+step*0.5:.0f},{y:.0f} {i},{y+height*0.42:.0f} {i-step*0.5:.0f},{y:.0f}" '
                   f'fill="none" stroke="{color}" stroke-width="1.1"/>')
        out.append(f'<line x1="{i}" y1="{y-height*0.42:.0f}" x2="{i}" y2="{y+height*0.42:.0f}" stroke="{color}" stroke-width="0.7" opacity="0.5"/>')
    return "".join(out)

def corner_orn(cx, cy, size, color=TERRA, flip_x=1, flip_y=1):
    """L-shaped calligraphic corner flourish."""
    return (f'<g transform="translate({cx} {cy}) scale({flip_x} {flip_y})">'
            f'<path d="M0 {size} L0 0 L{size} 0" fill="none" stroke="{color}" stroke-width="3"/>'
            f'<path d="M0 {size*0.55} Q 0 {size*0.22} {size*0.22} {size*0.22} Q {size*0.55} {size*0.22} {size*0.55} 0" fill="none" stroke="{color}" stroke-width="1.6"/>'
            f'<circle cx="{size*0.22}" cy="{size*0.22}" r="3" fill="{color}"/>'
            f'</g>')

def frame(inner, width, height, m=14):
    return (f'<rect width="{width}" height="{height}" fill="{IVORY}"/>'
            f'<rect x="{m}" y="{m}" width="{width-2*m}" height="{height-2*m}" fill="none" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{m+6}" y="{m+6}" width="{width-2*m-12}" height="{height-2*m-12}" fill="none" stroke="{INK}" stroke-width="0.7" opacity="0.55"/>'
            f'{corner_orn(m+6, m+6, 26)}{corner_orn(width-m-6, m+6, 26, flip_x=-1)}'
            f'{corner_orn(m+6, height-m-6, 26, flip_y=-1)}{corner_orn(width-m-6, height-m-6, 26, flip_x=-1, flip_y=-1)}'
            + inner)

def tag(x, y, label, size=13, h=26, pad=8, bg=IVORY, fg=INK):
    tw = len(label) * size * 0.62 + pad * 2
    g = (f'<g><rect x="{x:.0f}" y="{y}" width="{tw:.0f}" height="{h}" fill="{bg}" stroke="{INK}" stroke-width="1.2"/>'
         f'<text x="{x + tw/2:.0f}" y="{y + h/2 + size*0.35:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{fg}">{label}</text></g>')
    return g, tw

# ================= assets =================

# --- hero ---
hero = f'''
{arch(392, 30, 416, 196, fill="none", stroke=TERRA, sw=2.5)}
{arch(404, 42, 392, 180, fill="none", stroke=INK, sw=1)}
{star8(600, 74, 14, GOLD, INK, 1)}
<text x="600" y="140" text-anchor="middle" font-family="{SERIF}" font-size="62" font-weight="600" letter-spacing="5" fill="{INK}">ALI MALIK</text>
<text x="600" y="178" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="19" fill="{MUTED}">fullstack engineer · builds it, ships it, then tries to break it</text>
<text x="600" y="208" text-anchor="middle" font-family="{ARABIC}" font-size="20" fill="{TERRA}">علي مالك</text>
{rosette(180, 128, 34)}
{rosette(1020, 128, 34)}
{band(1200, 22, INK).replace('y-height*0.42','') if False else ""}
'''
hero += f'<g transform="translate(0 226)">{band(1200, 18, INK, step=36)}</g>'
svg("hero.svg", f'<rect width="1200" height="240" fill="{IVORY}"/>{hero}', 1200, 240, "Ali Malik, fullstack engineer")

# --- divider ---
div = f'<rect width="1200" height="54" fill="{IVORY}"/>'
div += band(1200, 18, INK, step=34).join(["<g transform='translate(0 18)'>", "</g>"])
div += rosette(600, 27, 15)
svg("divider.svg", div, 1200, 54, "geometric divider")

# --- years strip ---
yrs = f'''
<text x="70" y="138" font-family="{MONO}" font-size="96" font-weight="800" fill="{TERRA}" stroke="{INK}" stroke-width="1.5" paint-order="stroke">10+</text>
<text x="76" y="170" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{INK}">YEARS</text>
{arch(240, 40, 150, 160, fill="none", stroke=INK, sw=1.2)}
{star8(315, 90, 22, TERRA, INK, 1)}
<text x="440" y="105" font-family="{SERIF}" font-size="28" fill="{INK}">Fullstack engineer shipping production</text>
<text x="440" y="143" font-family="{SERIF}" font-size="28" fill="{INK}">web, mobile, desktop and AI systems.</text>
<text x="440" y="186" font-family="{ARABIC}" font-size="20" fill="{TERRA}">بسم العلم</text>
'''
x = 700
for label in ["TYPESCRIPT", "PYTHON", "RUST", "REACT", "LLM AGENTS"]:
    g, tw = tag(x, 160, label, size=13, h=26, pad=8)
    yrs += g
    x += tw + 8
svg("years.svg", frame(yrs, 1200, 230), 1200, 230, "10+ years, fullstack engineer")

# --- buttons ---
btns = f'''
<g font-family="{MONO}" font-size="18" font-weight="700" letter-spacing="2">
  <a href="https://alizulfiqarmalik.vercel.app/"><rect x="40" y="30" width="250" height="46" fill="{INK}"/><text x="165" y="59" text-anchor="middle" fill="{IVORY}">PORTFOLIO</text></a>
  <a href="mailto:ali.polymath.dev@gmail.com"><rect x="310" y="30" width="250" height="46" fill="{TERRA}" stroke="{INK}" stroke-width="2"/><text x="435" y="59" text-anchor="middle" fill="{IVORY}">EMAIL ME</text></a>
  <a href="https://www.linkedin.com/in/alizulfiqarmalik"><rect x="580" y="30" width="250" height="46" fill="{TEAL}"/><text x="705" y="59" text-anchor="middle" fill="{IVORY}">LINKEDIN</text></a>
  <a href="https://github.com/alimalikali?tab=repositories"><rect x="850" y="30" width="250" height="46" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><text x="975" y="59" text-anchor="middle" fill="{INK}">ALL REPOS</text></a>
</g>
'''
svg("buttons.svg", f'<rect width="1200" height="106" fill="{IVORY}"/>{btns}', 1200, 106, "Portfolio, email, LinkedIn, all repos")

# --- location ---
loc = f'''
{arch(60, 40, 110, 130, fill="none", stroke=TERRA, sw=2)}
{star8(115, 90, 18, TEAL, INK, 1)}
<text x="210" y="95" font-family="{MONO}" font-size="15" letter-spacing="4" fill="{TEAL}">BASED IN</text>
<text x="210" y="145" font-family="{SERIF}" font-size="40" font-weight="600" fill="{INK}">Pakistan</text>
<rect x="900" y="72" width="250" height="56" fill="{INK}"/>
<text x="1025" y="96" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{GOLD}">PKT · UTC+5</text>
<text x="1025" y="116" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{IVORY}">OPEN TO REMOTE</text>
{rosette(820, 100, 16)}
'''
svg("location.svg", frame(loc, 1200, 200), 1200, 200, "Based in Pakistan, UTC+5, open to remote")

# --- section header ---
def section(num, title):
    s = f'''
{rosette(70, 50, 28, TERRA)}
<text x="70" y="57" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="700" fill="{IVORY}">{num}</text>
<text x="130" y="64" font-family="{SERIF}" font-size="42" font-weight="600" letter-spacing="3" fill="{INK}">{title}</text>
{band(420, 16, INK, step=28).join(["<g transform='translate(130 78)'>", "</g>"])}
'''
    svg(f"section-{num}.svg", f'<rect width="1200" height="100" fill="{IVORY}"/>{s}', 1200, 100, f"{num} {title}")

section("01", "STACK")
section("02", "SHOWCASE")

# --- stack strip (single framed band instead of copied plates) ---
def stack_row(y, title, items, color):
    rows = ""
    x = 210
    for it in items:
        g, tw = tag(x, y + 6, it, size=13, h=28, pad=8)
        rows += g
        x += tw + 8
    return (f'<text x="40" y="{y+27}" font-family="{MONO}" font-size="14" letter-spacing="3" font-weight="700" fill="{color}">{title}</text>'
            + rows)

stack = ""
for i, (title, items, color) in enumerate([
    ("FRONTEND", ["React", "Next.js", "TypeScript", "Tailwind"], TERRA),
    ("BACKEND", ["Node.js", "Python", "PostgreSQL", "Redis", "Rust"], TEAL),
    ("MOBILE", ["React Native", "Expo", "Electron"], GOLD),
    ("TOOLING", ["Git", "Docker", "Linux", "Claude Code"], INK),
]):
    stack += stack_row(26 + i * 46, title, items, color)
    if i < 3:
        stack += f'<line x1="30" y1="{26 + i * 46 + 42}" x2="{1120}" y2="{26 + i * 46 + 42}" stroke="{INK}" stroke-width="0.6" opacity="0.35"/>'
svg("stack.svg", frame(stack, 1150, 230), 1150, 230, "Stack: frontend, backend, mobile, tooling")

# --- showcase cards: arched window with rosette crest ---
def show(num, name, kind, status, desc, tags, color):
    rows, x, y = "", 30, 220
    for it in tags:
        g, tw = tag(x, y, it, size=12, h=24, pad=7)
        rows += g
        x += tw + 8
    h = y + 60
    s = f'''
<rect width="420" height="{h}" fill="{IVORY}"/>
<rect x="6" y="6" width="408" height="{h-12}" fill="none" stroke="{INK}" stroke-width="2"/>
<rect x="12" y="12" width="396" height="{h-24}" fill="none" stroke="{INK}" stroke-width="0.6" opacity="0.5"/>
<text x="30" y="44" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">NO. {num} · {kind}</text>
<rect x="300" y="24" width="90" height="24" fill="{INK}"/>
<text x="345" y="41" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{GOLD}">{status}</text>
{arch(150, 60, 120, 86, fill="none", stroke=color, sw=1.6)}
{rosette(210, 104, 16, color)}
<text x="30" y="146" font-family="{SERIF}" font-size="28" font-weight="600" fill="{INK}">{name}</text>
<text x="30" y="178" font-family="{MONO}" font-size="13" fill="{MUTED}">{desc}</text>
{rows}
'''
    svg(f"show-{num}.svg", s, 420, h, f"{name}: {desc}")

show("01", "pup-portman", "CLI", "LIVE", "Find and kill processes on any port.", ["JavaScript", "MIT"], TERRA)
show("02", "create-claude-setup", "SCAFFOLD", "REPO", "Production-grade .claude/ into any repo.", ["JavaScript", "MIT"], TEAL)
show("03", "pup-prompt-engineering-toolkit", "AI · PROMPTS", "REPO", "Structured prompts for every major model.", ["TypeScript", "MIT"], GOLD)
show("04", "paraglide", "AGENT", "PRIVATE", "Screen agent for Linux (X11).", ["Rust"], TERRA)

# --- calligraphic seal ---
seal = f'''
<circle cx="100" cy="100" r="78" fill="none" stroke="{TERRA}" stroke-width="2"/>
<circle cx="100" cy="100" r="70" fill="none" stroke="{INK}" stroke-width="0.8"/>
{star8(100, 100, 58, "none", TERRA, 1.2)}
{star8(100, 100, 46, "none", INK, 0.8)}
<text x="100" y="96" text-anchor="middle" font-family="{ARABIC}" font-size="30" fill="{INK}">علي</text>
<text x="100" y="130" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{TERRA}">MALIK</text>
'''
svg("seal.svg", f'<rect width="200" height="200" fill="{IVORY}"/>{seal}', 200, 200, "Calligraphic seal")

print("written to", OUT)
