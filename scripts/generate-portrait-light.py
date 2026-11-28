"""Generate a positive-tone pixel portrait for a white background."""
from pathlib import Path
import random
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
source = Image.open(ROOT / 'public/images/sebastian-mertens.png').convert('L')
mask = Image.new('L', source.size)
ImageDraw.Draw(mask).polygon([(124, 318), (121, 240), (146, 140), (207, 65),
    (307, 35), (422, 43), (479, 91), (501, 178), (501, 311),
    (491, 407), (466, 490), (539, 539), (565, 605), (117, 605),
    (205, 527), (212, 487), (162, 434), (131, 371)], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(7)).crop((80, 15, 565, 605)).resize((64, 78), Image.Resampling.BOX)
image = source.filter(ImageFilter.GaussianBlur(1.2)).crop((80, 15, 565, 605)).resize((64, 78), Image.Resampling.BOX)
rng = random.Random(17)
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="42 0 478 500" fill="none">',
    '<title>Sebastian Mertens — digital fragment</title>']
for row in range(78):
    for col in range(64):
        coverage = mask.getpixel((col, row)) / 255
        if coverage < .15:
            continue
        light = image.getpixel((col, row)) / 255
        fade = min(1, max(0, (77-row)/17))
        dissolve = max(0, (col-36)/28)
        if rng.random() < .015 + dissolve*.30 + (1-fade)*.65:
            continue
        opacity = min(.98, (1-light)**.65 * 1.65) * fade * coverage
        if opacity < .025:
            continue
        x, y = col*6, 18+row*6
        size = 4.7
        if dissolve > .25 and rng.random() < dissolve*.25:
            x += rng.choice([8, 16, 24, 40])
            y += rng.choice([-8, 0, 8])
        parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#171717" opacity="{opacity:.3f}"/>')
for _ in range(24):
    x, y = rng.randrange(46, 66)*6, rng.randrange(8, 72)*6
    size = rng.choice([2, 3, 5])
    parts.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="#171717" opacity=".12"/>')
parts.append('</svg>')
output = ROOT / 'public/images/sebastian-scan-light.svg'
output.write_text('\n'.join(parts))
print(output)
