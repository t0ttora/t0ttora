#!/usr/bin/env python3
"""Draw the headline (as outlines, so no font is loaded) and the six moving stickers. Needs fonttools, brotli and pillow."""
import base64
import io
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
FONTS = [instantiateVariableFont(TTFont(ROOT / f"design/{name}.woff2"), {"wght": 500, "opsz": 32})
         for name in ("inter-latin", "inter-latin-ext")]
GREY = "#a3a3a3"
TRACKING = -0.035


def line(value, y, size, fill):
    x, parts = 0, []
    for char in value:
        font = next(f for f in FONTS if ord(char) in f.getBestCmap())
        name, scale = font.getBestCmap()[ord(char)], size / font["head"].unitsPerEm
        pen = SVGPathPen(font.getGlyphSet(), ntos=lambda v: f"{v:.0f}")
        font.getGlyphSet()[name].draw(pen)
        if pen.getCommands():
            parts.append(f'<path transform="translate({x:.2f} {y}) scale({scale:.5f} {-scale:.5f})" d="{pen.getCommands()}"/>')
        x += font["hmtx"][name][0] * scale + TRACKING * size
    return f'<g fill="{fill}">{"".join(parts)}</g>'


def headline(ink, phone):
    black, grey = ["I’m Oluş. I build products that move."], ["I work in hardware, software and AI."]
    width, size, step = 896, 38, 48
    if phone:
        black, width, size, step = ["I’m Oluş. I build", "products that move."], 358, 34, 41
        grey = ["I work in hardware,", "software and AI."]
    rows = [(t, ink) for t in black] + [(t, GREY) for t in grey]
    body = "".join(line(t, size + i * step, size, fill) for i, (t, fill) in enumerate(rows))
    height = size + (len(rows) - 1) * step + 14
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="-1 0 {width} {height}">'
            f'<title>{" ".join(black + grey)}</title>{body}</svg>')


# name: sticker, turning point, length of one round, movement
MOVES = {
    "moai": ("moai-side-eye", "50% 100%", 7, "0%,55%,100%{transform:none}62%,80%{transform:rotate(-7deg)}88%{transform:rotate(2deg)}"),
    "octa": ("pixel-radio", "50% 100%", 5, "0%,60%,84%,100%{transform:none}64%,76%{transform:scale(1.05,.93)}70%{transform:translateY(-5%) rotate(-3deg)}80%{transform:translateY(-3%) rotate(3deg)}"),
    "caster-twin": ("witness-mark", "50% 50%", 6, "0%,40%{transform:none}55%,85%{transform:rotate(120deg)}100%{transform:rotate(360deg)}"),
    "2yaka": ("simit-gull", "50% 100%", 8, "0%,64%,76%,100%{transform:none}69%{transform:rotate(-9deg)}82%{transform:rotate(-6deg)}"),
    "carbonring": ("hold-still", "50% 50%", 9, "0%,20%{transform:none}100%{transform:rotate(1080deg)}"),
    "bl01": ("nervous-ball", "50% 92%", 4, "0%,100%{transform:rotate(-5deg)}50%{transform:rotate(7deg)}"),
}


def sticker(name):
    source, origin, seconds, frames = MOVES[name]
    image = Image.open(ROOT / f"design/stickers/{source}.webp").convert("RGBA")
    image.thumbnail((168, 168), Image.LANCZOS)
    data = io.BytesIO()
    image.save(data, "WEBP", quality=90, method=6)
    w, h = image.width / 2, image.height / 2
    ease = "cubic-bezier(.6,0,.2,1)" if name == "carbonring" else "ease-in-out"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="104" height="104" viewBox="7 6 92 92"><style>'
            f'@keyframes m{{{frames}}}'
            f'image{{transform-box:fill-box;transform-origin:{origin};animation:m {seconds}s {ease} infinite}}'
            '@media(prefers-reduced-motion:reduce){image{animation:none}}</style>'
            f'<image x="{52 - w / 2}" y="{52 - h / 2}" width="{w}" height="{h}" '
            f'href="data:image/webp;base64,{base64.b64encode(data.getvalue()).decode()}"/></svg>')


for theme, ink in (("light", "#111111"), ("dark", "#f0f6fc")):
    (OUT / f"headline-{theme}.svg").write_text(headline(ink, False), encoding="utf-8")
    (OUT / f"headline-{theme}-phone.svg").write_text(headline(ink, True), encoding="utf-8")
for name in MOVES:
    (OUT / f"{name}.svg").write_text(sticker(name), encoding="utf-8")
