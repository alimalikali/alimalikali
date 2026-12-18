#!/usr/bin/env python3
"""Generate the retro-print SVG assets for the profile README.

Palette and layout are constants below; edit the data, rerun, commit.
Output: assets/print/*.svg
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "print")
os.makedirs(OUT, exist_ok=True)

# --- palette (3 hues + neutrals) ---
CREAM = "#f4efe3"
INK = "#12141a"
ORANGE = "#f0501e"
BLUE = "#1b4fd8"
GOLD = "#f2c14e"
MUTED = "#6b6459"

MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
SERIF = "Georgia,'Times New Roman',serif"

def w(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)

def halftone(x, y, width, height, step=7, r=1.3):
    # one <pattern> instead of thousands of circles keeps SVGs small
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="url(#dots)" opacity="0.18"/>'
            f'<defs><pattern id="dots" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="{step/2}" cy="{step/2}" r="{r}" fill="{INK}"/></pattern></defs>')

def frame(inner, width=1200, height=240):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">
<rect width="{width}" height="{height}" fill="{CREAM}"/>
<rect x="10" y="10" width="{width-20}" height="{height-20}" fill="none" stroke="{INK}" stroke-width="3"/>
<rect x="20" y="20" width="{width-40}" height="{height-40}" fill="none" stroke="{INK}" stroke-width="1.5"/>
{halftone(20, 20, width-40, height-40)}
{inner}
</svg>'''

def tag(x, y, label, bg=CREAM, fg=INK, pad=10, h=30, size=15):
    tw = len(label) * size * 0.62 + pad * 2
    return (f'<g><rect x="{x}" y="{y}" width="{tw:.0f}" height="{h}" fill="{bg}" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x + tw/2:.0f}" y="{y + h/2 + size*0.35:.0f}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{fg}">{label}</text></g>'), tw

# --- hero ---
hero = f'''
<g transform="translate(70 70)">
  <text x="0" y="90" font-family="{MONO}" font-size="112" font-weight="800" letter-spacing="4" fill="{ORANGE}" stroke="{INK}" stroke-width="3" paint-order="stroke">ALI MALIK</text>
</g>
<circle cx="1060" cy="78" r="46" fill="{GOLD}"/>
<text font-family="{MONO}" font-size="13" fill="{INK}"><textPath href="#ring" startOffset="0">REACT · TYPESCRIPT · RUST · PYTHON · </textPath></text>
<defs><path id="ring" d="M 1060 78 m -30 0 a 30 30 0 1 1 60 0 a 30 30 0 1 1 -60 0"/></defs>
<rect x="70" y="150" width="330" height="42" fill="{INK}"/>
<text x="86" y="177" font-family="{MONO}" font-size="19" letter-spacing="3" fill="{CREAM}">FULL-STACK DEVELOPER</text>
<rect x="420" y="150" width="330" height="42" fill="none" stroke="{ORANGE}" stroke-width="3"/>
<text x="436" y="177" font-family="{MONO}" font-size="19" letter-spacing="3" fill="{ORANGE}">MERN + REACT NATIVE</text>
'''
w("hero.svg", frame(hero, height=240))

# --- years strip ---
years = f'''
<text x="70" y="140" font-family="{MONO}" font-size="104" font-weight="800" fill="{ORANGE}" stroke="{INK}" stroke-width="2" paint-order="stroke">10+</text>
<text x="78" y="176" font-family="{MONO}" font-size="16" letter-spacing="2" fill="{INK}">YEARS</text>
<line x1="230" y1="60" x2="230" y2="180" stroke="{INK}" stroke-width="2" stroke-dasharray="4 6"/>
<text x="270" y="112" font-family="{SERIF}" font-size="30" fill="{INK}">Fullstack engineer shipping production</text>
<text x="270" y="150" font-family="{SERIF}" font-size="30" fill="{INK}">web, mobile, desktop and AI systems.</text>
'''
x = 270 + 690
for label in ["TYPESCRIPT", "PYTHON", "RUST", "REACT", "NEXT.JS", "LLM AGENTS"]:
    g, tw = tag(x, 168, label, size=13, h=26, pad=8)
    years += g
    x += tw + 8
w("years.svg", frame(years, height=240))

# --- buttons ---
btns = f'''
<g font-family="{MONO}" font-size="20" font-weight="700" letter-spacing="2">
  <a href="https://alizulfiqarmalik.vercel.app/"><rect x="40" y="30" width="250" height="46" fill="{INK}"/><text x="165" y="60" text-anchor="middle" fill="{CREAM}">PORTFOLIO</text></a>
  <a href="mailto:ali.polymath.dev@gmail.com"><rect x="310" y="30" width="250" height="46" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/><text x="435" y="60" text-anchor="middle" fill="{CREAM}">EMAIL ME</text></a>
  <a href="https://www.linkedin.com/in/alizulfiqarmalik"><rect x="580" y="30" width="250" height="46" fill="{BLUE}"/><text x="705" y="60" text-anchor="middle" fill="{CREAM}">LINKEDIN</text></a>
  <a href="https://github.com/alimalikali?tab=repositories"><rect x="850" y="30" width="250" height="46" fill="{GOLD}" stroke="{INK}" stroke-width="2"/><text x="975" y="60" text-anchor="middle" fill="{INK}">ALL REPOS</text></a>
</g>
'''
w("buttons.svg", frame(btns, height=106))

# --- location ---
loc = f'''
<rect x="60" y="55" width="10" height="110" fill="{ORANGE}"/>
<circle cx="150" cy="110" r="34" fill="none" stroke="{BLUE}" stroke-width="6"/>
<circle cx="150" cy="102" r="11" fill="{ORANGE}"/>
<path d="M150 134 l0 22" stroke="{ORANGE}" stroke-width="7"/>
<text x="220" y="95" font-family="{MONO}" font-size="16" letter-spacing="4" fill="{BLUE}">BASED IN</text>
<text x="220" y="145" font-family="{MONO}" font-size="36" font-weight="700" fill="{INK}">PAKISTAN</text>
<rect x="900" y="82" width="250" height="56" fill="{INK}"/>
<text x="1025" y="106" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{GOLD}">PKT · UTC+5</text>
<text x="1025" y="126" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{CREAM}">OPEN TO REMOTE</text>
'''
w("location.svg", frame(loc, height=220))

# --- section header ---
def section(num, title):
    s = f'''
<circle cx="80" cy="50" r="30" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>
<text x="80" y="58" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="700" fill="{CREAM}">{num}</text>
<text x="135" y="64" font-family="{MONO}" font-size="42" font-weight="800" letter-spacing="6" fill="{INK}">{title}</text>
'''
    w(f"section-{num}.svg", frame(s, height=100))

section("01", "STACK")
section("02", "WORK")

# --- stack cards: (title, heading color, [items]) ---
def stack_card(name, title, color, items):
    rows, x, y = "", 20, 26
    for it in items:
        g, tw = tag(x, y, it, size=13, h=28, pad=8)
        rows += g
        x += tw + 8
        if x > 300:
            x, y = 20, y + 36
    s = f'''
<rect width="420" height="{y + 56}" fill="{CREAM}"/>
<rect x="6" y="6" width="408" height="{y + 44}" fill="none" stroke="{INK}" stroke-width="2"/>
<rect x="6" y="6" width="408" height="22" fill="{color}"/>
<text x="20" y="23" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{CREAM}">{title}</text>
{rows}
'''
    w(f"stack-{name}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{y + 56}" role="img" aria-label="{title}">{s}</svg>')

stack_card("frontend", "FRONTEND", ORANGE, ["React", "Next.js", "TypeScript", "Tailwind", "HTML/CSS"])
stack_card("backend", "BACKEND", BLUE, ["Node.js", "Python", "PostgreSQL", "Redis", "Rust"])
stack_card("mobile", "MOBILE", GOLD, ["React Native", "Expo", "Electron"])
stack_card("tooling", "TOOLING", INK, ["Git", "Docker", "Linux", "Claude Code"])

# --- project cards: (num, title, kind, status, desc, tags, color) ---
def project_card(num, title, kind, status, desc, tags, color):
    rows, x, y = "", 24, 150
    for it in tags:
        g, tw = tag(x, y, it, size=13, h=28, pad=8)
        rows += g
        x += tw + 8
    badge = f'<rect x="270" y="16" width="120" height="26" fill="{INK}"/><text x="330" y="34" text-anchor="middle" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{GOLD}">{status}</text>'
    s = f'''
<rect width="420" height="{y + 56}" fill="{CREAM}"/>
<rect x="6" y="6" width="408" height="{y + 44}" fill="none" stroke="{INK}" stroke-width="2"/>
<rect x="6" y="6" width="408" height="8" fill="{color}"/>
<text x="24" y="46" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{MUTED}">★ {num} · {kind}</text>
{badge}
<text x="24" y="86" font-family="{MONO}" font-size="30" font-weight="800" fill="{INK}">{title.upper()}</text>
<text x="24" y="120" font-family="{MONO}" font-size="15" fill="{MUTED}">{desc}</text>
{rows}
'''
    w(f"proj-{num}.svg", f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{y + 56}" role="img" aria-label="{title}: {desc}">{s}</svg>')

project_card("01", "MCPClinic", "AI · MCP", "REPO", "Testing and tooling for MCP servers.", ["TypeScript"], ORANGE)
project_card("02", "IntentLedger", "AI · DEV", "REPO", "Which decision applies to this change?", ["Python"], BLUE)
project_card("03", "pup-portman", "CLI", "LIVE", "Find and kill processes on any port.", ["JavaScript"], GOLD)
project_card("04", "Ledgerly", "DESKTOP", "REPO", "Expense tracker desktop app.", ["Electron", "TypeScript"], ORANGE)
project_card("05", "Viral-Shorts-AI", "AI · VIDEO", "LOCAL", "Long video in, captioned shorts out.", ["Python", "FFmpeg"], BLUE)
project_card("06", "debate-lab", "AI · WEB", "REPO", "Structured debates against AI providers.", ["TypeScript"], GOLD)

# --- ticker strip ---
def ticker(name, items, color):
    x, s = 30, ""
    for i, it in enumerate(items):
        s += f'<text x="{x}" y="40" font-family="{MONO}" font-size="17" font-weight="700" letter-spacing="2" fill="{INK}">{it}</text><rect x="{x + len(it)*13 + 14}" y="27" width="14" height="14" transform="rotate(45 {x + len(it)*13 + 21} 34)" fill="{color}"/>'
        x += len(it) * 13 + 46
    w(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="{x + 10}" height="70" role="img"><rect width="{x + 10}" height="70" fill="{CREAM}"/><rect x="4" y="4" width="{x + 2}" height="62" fill="none" stroke="{INK}" stroke-width="2"/>{s}</svg>')

ticker("ticker-top.svg", ["BUILDS IT", "SHIPS IT", "BREAKS IT", "FIXES IT", "REPEATS"], ORANGE)

print("written to", OUT)
