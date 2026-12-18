#!/usr/bin/env python3
"""Blueprint-edition assets: every README section as a drafting sheet.

Reads data/github.json, writes assets/blueprint/*.svg.
Palette and sheet furniture are constants; data changes the annotations.
"""
import json
import math
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "assets", "blueprint")
os.makedirs(OUT, exist_ok=True)

BG = "#0b2545"
LINE = "#dceaf5"
ANN = "#9fd2e8"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,monospace"
SERIF = "Georgia,'Times New Roman',serif"

data = json.load(open(os.path.join(ROOT, "data", "github.json")))

def w(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg)

def svg(name, inner, width, height, label):
    w(name, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
            f'width="{width}" height="{height}" role="img" aria-label="{label}">{inner}</svg>')

def sheet(inner, width, height, title="ALI MALIK", subtitle="FULLSTACK ENGINEER", dwg="AM-2026", sh="01"):
    """Standard frame + title block, same furniture as the hero."""
    return f'''
<rect width="{width}" height="{height}" fill="{BG}"/>
<defs>
  <pattern id="grid20" width="20" height="20" patternUnits="userSpaceOnUse">
    <path d="M20 0H0V20" fill="none" stroke="{LINE}" stroke-opacity="0.05" stroke-width="1"/>
  </pattern>
  <pattern id="grid100" width="100" height="100" patternUnits="userSpaceOnUse">
    <path d="M100 0H0V100" fill="none" stroke="{LINE}" stroke-opacity="0.1" stroke-width="1"/>
  </pattern>
  <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
    <path d="M0 0L10 5L0 10Z" fill="{LINE}"/>
  </marker>
</defs>
<rect width="{width}" height="{height}" fill="url(#grid20)"/>
<rect width="{width}" height="{height}" fill="url(#grid100)"/>
<g font-family="{MONO}" fill="{LINE}">
  <g fill="none" stroke="{LINE}">
    <rect x="14" y="14" width="{width-28}" height="{height-28}" stroke-width="1.4"/>
    <rect x="20" y="20" width="{width-40}" height="{height-40}" stroke-width="0.6" stroke-opacity="0.5"/>
  </g>
  {inner}
  <!-- title block -->
  <g>
    <rect x="{width-230}" y="{height-58}" width="210" height="38" fill="none" stroke="{LINE}" stroke-width="0.8"/>
    <line x1="{width-230}" y1="{height-44}" x2="{width-20}" y2="{height-44}" stroke="{LINE}" stroke-width="0.5" stroke-opacity="0.5"/>
    <line x1="{width-120}" y1="{height-44}" x2="{width-120}" y2="{height-20}" stroke="{LINE}" stroke-width="0.5" stroke-opacity="0.5"/>
    <text x="{width-224}" y="{height-48}" font-size="10" letter-spacing="3" font-family="{SERIF}">{title}</text>
    <text x="{width-224}" y="{height-26}" font-size="7" letter-spacing="1.5" fill="{ANN}">{subtitle}</text>
    <text x="{width-114}" y="{height-32}" font-size="7" letter-spacing="1">DWG {dwg}</text>
    <text x="{width-114}" y="{height-24}" font-size="7" letter-spacing="1">SHEET {sh}</text>
  </g>
</g>'''

def link_ann(x, y, url_text):
    return f'<text x="{x}" y="{y}" font-size="8" letter-spacing="1" fill="{ANN}">◇ {url_text}</text>'

def draw_line(x1, y1, x2, y2, dur="3s", repeat="1", color=ANN, sw=0.8, dash="4 3"):
    """A dashed leader line that draws itself once (or loops)."""
    length = math.hypot(x2 - x1, y2 - y1)
    anim = (f'<animate attributeName="stroke-dashoffset" from="{length:.0f}" to="0" '
            f'dur="{dur}" repeatCount="{"indefinite" if repeat == "loop" else "1"}" fill="freeze"/>')
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" '
            f'stroke-dasharray="{dash}" stroke-dashoffset="{length:.0f}">{anim}</line>')

# ---------------- project sheets ----------------
PROJECTS = [
    ("proj-paraglide", "PARAGLIDE", "A screen agent for Linux (X11).", "Rust", "https://github.com/alimalikali/paraglide", "02"),
    ("proj-tasawwur", "TASAWWUR STUDIOS", "Local video pipeline: long video in, captioned shorts out.", "Python", "https://github.com/alimalikali/Viral-Shorts-AI", "03"),
    ("proj-create-claude-setup", "CREATE-CLAUDE-SETUP", "Scaffold a production-grade .claude/ into any repo.", "JavaScript", "https://github.com/alimalikali/create-claude-setup", "04"),
    ("proj-pup-prompt-toolkit", "PUP-PROMPT-ENGINEERING-TOOLKIT", "Structured prompts for every major model.", "TypeScript", "https://github.com/alimalikali/pup-prompt-engineering-toolkit", "05"),
]
# material spec per language, drafting-style
MATERIAL = {
    "Rust": "MAT. RUST · Ø-0 DEP. · FINISH: SHARP",
    "Python": "MAT. PYTHON · FINISH: FLUENT",
    "JavaScript": "MAT. JAVASCRIPT · FINISH: ZERO-DEP",
    "TypeScript": "MAT. TYPESCRIPT · FINISH: TYPED",
}

for name, title, desc, lang, url, sh in PROJECTS:
    W, H = 560, 300
    # long names wrap on a hyphen, long URLs truncate, so nothing leaves the sheet
    if len(title) > 22:
        cut = title.rfind("-", 0, 23)
        title_lines = (title[:cut + 1], title[cut + 1:])
    else:
        title_lines = (title,)
    short_url = url.replace("https://github.com/", "github.com/")
    if len(short_url) > 30:
        short_url = short_url[:29] + "…"
    title_svg = "".join(
        f'<text x="0" y="{i * 18}" font-family="{SERIF}" font-size="{15 if len(t) <= 18 else 12}" letter-spacing="1.5">{t}</text>'
        for i, t in enumerate(title_lines))
    block_y = 18 * len(title_lines)
    # front elevation: a small generic assembly line drawing (differing by seed)
    seed = sum(map(ord, title)) % 7
    cx, cy = 160, 120
    drawing = f'''
<g transform="translate({cx} {cy})" fill="none" stroke="{LINE}">
  <circle r="58" stroke-width="1.2"/>
  <circle r="48" stroke-width="0.8"/>
  <circle r="34" stroke="{ANN}" stroke-width="0.8" stroke-dasharray="2 5"/>
  <path d="M-70 0H70 M0 -70V70" stroke-width="0.5" stroke-dasharray="6 4" stroke-opacity="0.5"/>
  <rect x="-10" y="-10" width="20" height="20" stroke-width="0.8" transform="rotate({seed*8} )"/>
  <g>
    <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{40+seed*10}s" repeatCount="indefinite"/>
    <path d="M0 -44 L3 0 L-3 0Z" fill="{ANN}"/>
  </g>
</g>
<line x1="160" y1="196" x2="160" y2="226" stroke="{LINE}" stroke-width="0.6" marker-start="url(#ar)" marker-end="url(#ar)"/>
<text x="172" y="216" font-size="8" fill="{ANN}">Ø 116 · H 58</text>
'''
    inner = f'''
<text x="34" y="46" font-size="10" letter-spacing="2" fill="{ANN}">FIG. {sh} · FRONT ELEVATION</text>
<text x="34" y="60" font-size="6.5" letter-spacing="1.5" fill-opacity="0.7">EXPLODED ASSEMBLY · UNIT {sh} OF 04</text>
{drawing}
<g transform="translate(320 36)">
  {title_svg}
  <line x1="0" y1="{block_y}" x2="200" y2="{block_y}" stroke="{LINE}" stroke-width="0.7"/>
  <text x="0" y="{block_y + 20}" font-size="7.5" fill-opacity="0.85">{desc[:46]}</text>
  <text x="0" y="{block_y + 32}" font-size="7.5" fill-opacity="0.85">{desc[46:]}</text>
  <text x="0" y="{block_y + 52}" font-size="7" fill="{ANN}" letter-spacing="1">{MATERIAL.get(lang, "MAT. " + lang.upper())}</text>
  {link_ann(0, block_y + 68, short_url)}
</g>
{draw_line(300, 120, 226, 120, dur="2.5s", repeat="1")}
'''
    svg(f"{name}.svg", sheet(inner, W, H, dwg=f"AM-{sh}", sh=sh), W, H, f"{title}: {desc}")

# ---------------- languages sheet ----------------
W, H = 1100, 320
langs = list(data["languages"].items())[:8]
total = sum(data["languages"].values())
rows = ""
maxb = langs[0][1]
y0 = 84
for i, (lang, n) in enumerate(langs):
    y = y0 + i * 26
    pct = 100 * n / total
    bar = 380 * n / maxb
    rows += f'''
<text x="34" y="{y}" font-size="9" letter-spacing="1">{i+1:02d} · {lang.upper()}</text>
<line x1="200" y1="{y-3}" x2="200" y2="{y+3}" stroke="{LINE}" stroke-width="0.6"/>
<line x1="200" y1="{y}" x2="{200+bar:.0f}" y2="{y}" stroke="{ANN}" stroke-width="3" opacity="0.85"/>
<line x1="200" y1="{y}" x2="580" y2="{y}" stroke="{LINE}" stroke-width="0.4" stroke-dasharray="2 2" opacity="0.5"/>
<line x1="580" y1="{y-4}" x2="580" y2="{y+4}" stroke="{LINE}" stroke-width="0.6"/>
<text x="596" y="{y+3}" font-size="8" fill="{ANN}">{n:,} B · {pct:.2f}%</text>
'''
inner = f'''
<text x="34" y="46" font-size="10" letter-spacing="2" fill="{ANN}">BILL OF MATERIALS · SOURCE BYTES PER LANGUAGE</text>
<text x="34" y="60" font-size="6.5" letter-spacing="1.5" fill-opacity="0.7">MEASURED VIA GITHUB API · {total:,} BYTES TOTAL · TOL ±0.5%</text>
{rows}
{draw_line(200, y0 + 8*26 - 8, 580, y0 + 8*26 - 8, dur="3s")}
<text x="34" y="{y0 + 8*26 + 12}" font-size="7" fill-opacity="0.7">NOTES: ALL DIMENSIONS IN BYTES · DO NOT SCALE DRAWING · REV A</text>
'''
svg("sec-langs.svg", sheet(inner, W, H, sh="06", dwg="AM-BOM"), W, H, "Language bill of materials")

# ---------------- numbers sheet ----------------
W, H = 1100, 220
years = 2026 - int(data["created"][:4])
stats = [("PUBLIC REPOS", data["repos"], "R"), ("YEARS ACTIVE", years, "Y"), ("FOLLOWERS", data["followers"], "F"), ("LANGUAGES", len(data["languages"]), "L")]
cells = ""
for i, (label, val, tag) in enumerate(stats):
    x = 40 + i * 200
    cells += f'''
<g transform="translate({x} 60)">
  <rect x="0" y="0" width="170" height="90" fill="none" stroke="{LINE}" stroke-width="0.8"/>
  <text x="10" y="22" font-size="7.5" letter-spacing="2" fill="{ANN}">{tag} · {label}</text>
  <text x="10" y="72" font-family="{SERIF}" font-size="44">{val}</text>
  <line x1="0" y1="100" x2="170" y2="100" stroke="{LINE}" stroke-width="0.5" marker-start="url(#ar)" marker-end="url(#ar)"/>
  <text x="85" y="112" text-anchor="middle" font-size="7" fill="{ANN}">MEASURED · MMXXVI</text>
  <g>
    <animate attributeName="stroke-opacity" values="0.4;1;0.4" dur="{4+i}s" repeatCount="indefinite"/>
  </g>
</g>'''
inner = f'''
<text x="34" y="40" font-size="10" letter-spacing="2" fill="{ANN}">TOLERANCES · KEY DIMENSIONS</text>
{cells}
'''
svg("sec-numbers.svg", sheet(inner, W, H, sh="07", dwg="AM-DIM"), W, H, "Key dimensions: repos, years, followers, languages")

# ---------------- bio sheet ----------------
W, H = 1100, 240
inner = f'''
<text x="34" y="44" font-size="10" letter-spacing="2" fill="{ANN}">GENERAL NOTES</text>
<text x="34" y="76" font-size="8">1. FULLSTACK ENGINEER. TEN YEARS. DATABASE SCHEMA TO THE PIXEL A USER CLICKS.</text>
<text x="34" y="94" font-size="8">2. SHIPS WEB, MOBILE, DESKTOP AND AI SYSTEMS. PREFERS THE OFFLINE, SELF-HOSTED ROUTE.</text>
<text x="34" y="112" font-size="8">3. IF A SYSTEM CANNOT FAIL CLOSED, IT IS NOT FINISHED.</text>
<text x="34" y="150" font-family="{SERIF}" font-style="italic" font-size="16" fill="{ANN}">I keep the instruments true:</text>
<text x="34" y="172" font-family="{SERIF}" font-style="italic" font-size="16" fill="{ANN}">the dial remembers what the hand forgets,</text>
<text x="34" y="194" font-family="{SERIF}" font-style="italic" font-size="16" fill="{ANN}">and every gear I ship still turns at dawn.</text>
<text x="420" y="150" font-size="8" fill-opacity="0.8">4. PAKISTAN · UTC+5:30. WORKS REMOTE.</text>
<text x="420" y="168" font-size="8" fill-opacity="0.8">5. PREFERS SHORT DIFFS. WILL REFACTOR YOUR 800-LINE COMPONENT ON REQUEST.</text>
<text x="420" y="186" font-size="8" fill-opacity="0.8">6. REACH: ALI.POLYMATH.DEV@GMAIL.COM ◇ LINKEDIN ◇ ALIZULFIQARMALIK.VERCEL.APP</text>
<text x="420" y="204" font-size="8" fill-opacity="0.8">7. THIS SHEET SUPERSEDES ALL PREVIOUS REVISIONS.<tspan>
  <animate attributeName="fill-opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/>
</tspan>▍</text>
{draw_line(34, 118, 300, 118, dur="2s")}
'''
svg("sec-bio.svg", sheet(inner, W, H, sh="08", dwg="AM-NTS"), W, H, "General notes and poetic bio")

# ---------------- divider ----------------
W, H = 1100, 40
inner = f'''
<line x1="20" y1="20" x2="{W-20}" y2="20" stroke="{ANN}" stroke-width="0.8" stroke-dasharray="8 5"/>
<circle cx="40" cy="20" r="6" fill="{BG}" stroke="{ANN}" stroke-width="0.8"/>
<text x="40" y="23" text-anchor="middle" font-size="7" fill="{ANN}">A</text>
<circle cx="{W-40}" cy="20" r="6" fill="{BG}" stroke="{ANN}" stroke-width="0.8"/>
<text x="{W-40}" y="23" text-anchor="middle" font-size="7" fill="{ANN}">A</text>
'''
svg("divider.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="section divider"><rect width="{W}" height="{H}" fill="{BG}"/>{inner}</svg>', W, H, "Section divider")

print("written to", OUT)
