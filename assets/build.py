"""Draws the profile artwork. Run: pip install fonttools && python3 assets/build.py

Text is converted to outlines, so it looks the same on every device.
Needs the JetBrains Mono .ttf files (set FONT_DIR if they live elsewhere).
"""
import os
import random
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).parent
FONT_DIR = Path(os.environ.get("FONT_DIR", "/usr/share/fonts/truetype/jetbrains-mono"))
FONTS = {w: TTFont(FONT_DIR / f"JetBrainsMono-{w}.ttf") for w in ("Regular", "Bold")}

THEMES = {
    "dark": dict(cell="#161b22", faint=["#33200f", "#4a2a10"], ramp=["#ffc46b", "#ff9d42", "#ff7433", "#f2542d"],
                 ink="#f0f6fc", muted="#9198a1", line="#30363d", panel="#0d1117", accent="#ff9d42"),
    "light": dict(cell="#eff1f4", faint=["#ffe9d1", "#ffdcb8"], ramp=["#f59a23", "#ee7a1b", "#e25c1c", "#c9401c"],
                  ink="#1f2328", muted="#59636e", line="#d1d9e0", panel="#ffffff", accent="#c2500f"),
}

GLYPHS = {
    "A": "01110 10001 10001 11111 10001 10001 10001",
    "B": "11110 10001 10001 11110 10001 10001 11110",
    "E": "11111 10000 10000 11110 10000 10000 11111",
    "F": "11111 10000 10000 11110 10000 10000 10000",
    "H": "10001 10001 10001 11111 10001 10001 10001",
    "I": "111 010 010 010 010 010 111",
    "K": "10001 10010 10100 11000 10100 10010 10001",
    "M": "10001 11011 10101 10101 10001 10001 10001",
    "S": "01111 10000 10000 01110 00001 00001 11110",
}

WAVE = """<style>
.w{animation:w 5s ease-in-out infinite}
@keyframes w{0%,60%,100%{opacity:1}30%{opacity:.45}}
@media (prefers-reduced-motion:reduce){.w{animation:none}}
</style>"""


def text(s, x, y, size, fill, weight="Regular"):
    font = FONTS[weight]
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    k = size / font["head"].unitsPerEm
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for ch in s:
        g = glyphs[cmap[ord(ch)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def width(s, size):
    return len(s) * size * 0.6  # JetBrains Mono advance


def lit_cells(word):
    cells, col = set(), 0
    for ch in word:
        rows = GLYPHS[ch].split()
        cells |= {(col + c, r) for r, row in enumerate(rows) for c, v in enumerate(row) if v == "1"}
        col += len(rows[0]) + 1
    return cells, col - 1


def grid(word, cols, rows, pitch, t, ox=0, oy=0, noise=0.14, seed=7):
    """The word written in contribution-graph squares, with a slow diagonal wave."""
    rng = random.Random(seed)
    lit, w = lit_cells(word)
    dx, dy = (cols - w) // 2, (rows - 7) // 2
    size = pitch - 3
    base, waves = [], {}
    for c in range(cols):
        for r in range(rows):
            at = f'x="{ox + c * pitch + 1.5:g}" y="{oy + r * pitch + 1.5:g}"'
            if (c - dx, r - dy) in lit:
                fill = t["ramp"][min(3, (r - dy) * 4 // 7)]
                waves.setdefault(c + r, []).append(f'<use href="#c" {at} fill="{fill}"/>')
            else:
                near = -1 <= c - dx <= w and -1 <= r - dy <= 7  # keep the letters crisp
                fill = rng.choice(t["faint"]) if rng.random() < noise and not near else t["cell"]
                base.append(f'<use href="#c" {at} fill="{fill}"/>')
    out = f'<defs><rect id="c" width="{size}" height="{size}" rx="{size * .22:.1f}"/></defs>' + "".join(base)
    for d, cells in sorted(waves.items()):
        out += f'<g class="w" style="animation-delay:{d * .06 - 5:.2f}s">{"".join(cells)}</g>'
    return out


def svg(name, w, h, title, body):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
        f"<title>{title}</title>{body}</svg>\n")


def hero(mode, t):
    line = "I build Android apps and a game called Fallen Bell."
    body = WAVE + grid("ABHISHEK", 56, 13, 15, t)
    body += text(line, (840 - width(line, 26)) / 2, 243, 26, t["ink"], "Bold")
    svg(f"hero-{mode}.svg", 840, 262, "Abhishek. " + line, body)


def project(mode, t, name, note, seed):
    body = WAVE + f'<rect x="1" y="1" width="408" height="198" rx="12" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
    body += grid(name[0], 9, 11, 14, t, ox=22, oy=23, seed=seed)
    body += text(name, 172, 74, 34, t["ink"], "Bold")
    for i, part in enumerate(note):
        body += text(part, 172, 106 + i * 24, 17, t["muted"])
    body += text("Get the APK →", 172, 170, 18, t["accent"], "Bold")
    svg(f"{name.lower()}-{mode}.svg", 410, 200, f"{name}: {' '.join(note)}", body)


def game(mode, t):
    body = WAVE + f'<rect x="1" y="1" width="838" height="198" rx="12" fill="{t["panel"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
    body += grid("FB", 19, 11, 14, t, ox=22, oy=23, seed=5)
    body += text("Fallen Bell", 326, 90, 46, t["ink"], "Bold")
    body += text("A game I'm creating", 326, 126, 21, t["muted"])
    body += text("Still in development", 326, 160, 21, t["accent"], "Bold")
    svg(f"fallen-bell-{mode}.svg", 840, 200, "Fallen Bell: a game I'm creating, still in development", body)


def stack(mode, t):
    rows = [("Languages", ["C++", "C", "Python", "JavaScript", "HTML", "CSS"]),
            ("Tools", ["Git", "GitHub", "VS Code", "Linux"])]
    body, y = "", 2
    for label, items in rows:
        body += text(label, 0, y + 29, 19, t["muted"])
        x = 140
        for i, item in enumerate(items):
            first = label == "Languages" and i == 0
            w = width(item, 19) + 32
            body += (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="44" rx="8" fill="{t["accent"] if first else t["cell"]}"/>'
                     + text(item, x + 16, y + 29, 19, t["panel"] if first else t["ink"], "Bold"))
            x += w + 10
        y += 58
    svg(f"stack-{mode}.svg", 840, 106, "Languages and tools", body)


for mode, theme in THEMES.items():
    hero(mode, theme)
    project(mode, theme, "Sakuhin", ["Discover anime and", "track your watchlist"], 3)
    project(mode, theme, "Marquee", ["Find movies and shows", "and where to watch"], 11)
    game(mode, theme)
    stack(mode, theme)
