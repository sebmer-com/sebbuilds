"""Reconstruct the author photo as a static, fragmented pixel SVG.
Requires Pillow. No embedded raster image, animation, or runtime dependencies.
"""
from pathlib import Path
import random
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / 'public/images/sebastian-mertens.png'
out = ROOT / 'public/images/sebastian-scan.svg'
image = Image.open(source).convert('L').crop((80, 15, 565, 605))
image = image.filter(ImageFilter.GaussianBlur(1.2)).resize((64, 78), Image.Resampling.BOX)
rng = random.Random(17)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="42 0 478 500" fill="none">',
'<title>Sebastian Mertens — digital fragment</title>',
'<desc>A fine pixel reconstruction of the author, dissolving into scattered geometric fragments.</desc>']
for row in range(78):
    for col in range(64):
        v = max(0, (image.getpixel((col, row)) / 255 - .11) / .89)
        if v < .06:
            continue
        fade = min(1, max(0, (77-row)/17))
        dissolve = max(0, (col-36)/28)
        if rng.random() < .015 + dissolve*.30 + (1-fade)*.65:
            continue
        opacity = round(min(.88, v**.85 * fade) * 5) / 5
        if opacity <= 0:
            continue
        x, y = col*6, 18+row*6
        size = 4.7 if v > .35 else 3.1
        if dissolve > .25 and rng.random() < dissolve*.25:
            x += rng.choice([8, 16, 24, 40])
            y += rng.choice([-8, 0, 8])
        if rng.random() < .10:
            parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" stroke="#fff" stroke-width=".65" opacity="{opacity:.1f}"/>')
        else:
            parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#fff" opacity="{opacity:.1f}"/>')
# Sparse detached blocks suggest reconstruction, not a framed headshot.
for _ in range(34):
    x = rng.randrange(46, 66)*6
    y = rng.randrange(8, 72)*6
    size = rng.choice([2, 3, 5])
    parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#fff" opacity=".14"/>')
parts.append('</svg>')
out.write_text('\n'.join(parts))
print(f'Generated {out} ({out.stat().st_size} bytes)')
