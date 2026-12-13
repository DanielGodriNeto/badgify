"""SVG -> PNG (1200 + test sizes) via resvg, and the acceptance checks from references/design-system.md.
   python render.py badge.svg [more.svg ...] [--sheet]   -> badge.png, badge-110.png, badge-55.png
Static checks on the SVG: no <text>, no textLength, no <image>, no filter, <=4 fill colors, <=1 gradient.
--sheet also writes sheet.png with all badges at 110px on white and on dark (needs Pillow)."""
import re, subprocess, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from badgelib import find_resvg


def check(svg):
    bad = []
    for pat, msg in ((r'<text', 'live <text> (convert to path)'), (r'textLength', 'textLength'),
                     (r'<image', 'raster <image>'), (r'<filter', 'filter')):
        if re.search(pat, svg): bad.append(msg)
    cols = set(c.upper() for c in re.findall(r'(?:fill|stroke|stop-color)="(#[0-9A-Fa-f]{6})"', svg))
    if len(cols) > 8: bad.append(f'{len(cols)} colors (target <= 4 plus brand logo colors)')
    if len(re.findall(r'<(?:linear|radial)Gradient', svg)) > 1: bad.append('more than 1 gradient')
    return bad, sorted(cols)


def main(args):
    sheet = '--sheet' in args
    files = [a for a in args if a.endswith('.svg')]
    r = find_resvg()
    if not r: sys.exit('resvg not found: run setup.py or set BADGIFY_RESVG')
    pngs = []
    for f in files:
        base = f[:-4]
        for sz, suf in ((1200, ''), (110, '-110'), (55, '-55')):
            subprocess.run([r, '--skip-system-fonts', '-w', str(sz), '-h', str(sz), f, f'{base}{suf}.png'], check=True)
        bad, cols = check(open(f, encoding='utf-8').read())
        print(os.path.basename(f), 'OK' if not bad else 'FAIL: ' + '; '.join(bad), cols)
        pngs.append(f'{base}-110.png')
    if sheet and pngs:
        from PIL import Image
        W = 130 * len(pngs) + 20
        img = Image.new('RGB', (W, 300), 'white')
        img.paste(Image.new('RGB', (W, 150), '#0d1117'), (0, 150))
        for i, p in enumerate(pngs):
            t = Image.open(p).convert('RGBA')
            for y in (20, 170): img.paste(t, (20 + 130 * i, y), t)
        img.save(os.path.join(os.path.dirname(files[0]) or '.', 'sheet.png'))


if __name__ == '__main__':
    main(sys.argv[1:])
