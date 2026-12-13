"""badgelib: helpers to build 1200x1200 SVG badges with real text-to-path.

Deps: pip install fonttools uharfbuzz shapely
Env:  BADGIFY_FONTS = folder with TTFs (see FONT_FILES), BADGIFY_RESVG = path to resvg binary
Use:  from badgelib import *   (see example_badge.py)
"""
import math, os, shutil, subprocess
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from shapely.geometry import Polygon, box

FONT_FILES = {  # key -> file in BADGIFY_FONTS (OFL fonts: Poppins, JetBrains Mono)
    'pxb': 'Poppins-ExtraBold.ttf', 'pb': 'Poppins-Bold.ttf', 'psb': 'Poppins-SemiBold.ttf',
    'mb': 'JetBrainsMono-Bold.ttf', 'mxb': 'JetBrainsMono-ExtraBold.ttf'}
STROKE, DETAIL = 24, 12  # the only two stroke widths allowed


def fmt(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def poly_d(pts):
    return 'M' + 'L'.join(f'{fmt(x)},{fmt(y)}' for x, y in pts) + 'Z'


class Font:
    def __init__(self, path):
        self.tt = TTFont(path)
        self.gs = self.tt.getGlyphSet()
        self.upem = self.tt['head'].unitsPerEm
        self.hbfont = hb.Font(hb.Face(hb.Blob.from_file_path(path)))

    def shape(self, s):
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hbfont, buf, {'kern': True})
        return [(self.tt.getGlyphName(i.codepoint), p.x_advance) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]

    def width(self, s, size, track=0.0):
        g = self.shape(s)
        return (sum(a for _, a in g) + track * self.upem * (len(g) - 1)) * size / self.upem

    def path(self, s, size, x, base, track=0.0):
        """Glyph outlines as SVG path data, left edge at x, baseline at base. Returns (d, bbox)."""
        sc, cur = size / self.upem, 0.0
        pen = SVGPathPen(self.gs, ntos=lambda v: f'{v:.1f}'.rstrip('0').rstrip('.'))
        bp = BoundsPen(self.gs)
        for name, adv in self.shape(s):
            tr = (sc, 0, 0, -sc, x + cur * sc, base)
            self.gs[name].draw(TransformPen(pen, tr))
            self.gs[name].draw(TransformPen(bp, tr))
            cur += adv + track * self.upem
        return pen.getCommands(), bp.bounds


_fonts = {}


def font(key):
    if key not in _fonts:
        d = os.environ.get('BADGIFY_FONTS', os.path.join(os.path.dirname(__file__), 'fonts'))
        _fonts[key] = Font(os.path.join(d, FONT_FILES[key]))
    return _fonts[key]


class Badge:
    """Collects parts, measures text boxes, reports distance to the outer edge."""

    def __init__(self, name, outer, defs=''):
        self.name, self.outer, self.defs = name, outer, defs
        self.parts, self.boxes, self.nshapes = [], [], 0

    def add(self, svg, count=True):
        self.parts.append(svg)
        self.nshapes += count

    def text(self, key, s, size, cx, base, fill, track=0.0, label=None):
        assert size >= 48, 'text below 48px is not allowed (illegible at 110px)'
        w = font(key).width(s, size, track)
        d, bb = font(key).path(s, size, cx - w / 2, base, track)
        self.add(f'<path d="{d}" fill="{fill}"/>')
        self.boxes.append((label or s, bb))
        return bb

    def box(self, label, bb):
        self.boxes.append((label, bb))

    def report(self, min_margin=60):
        """(label, distance to edge in px). -1 = sticks out. Flags anything < min_margin."""
        out = []
        for lab, (x0, y0, x1, y1) in self.boxes:
            p = box(x0, y0, x1, y1)
            d = round(self.outer.exterior.distance(p)) if self.outer.contains(p) else -1
            out.append((lab, d, 'OK' if d >= min_margin else 'TOO CLOSE'))
        return out

    def svg(self, title):
        return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1200" width="1200" height="1200" '
                f'stroke-linejoin="round" stroke-linecap="round">\n<title>{title}</title>\n{self.defs}'
                + '\n'.join(self.parts) + '\n</svg>\n')


# ---- regular shapes (outer polygon includes half the 24px stroke) ----
def hexagon(r_outer=520):  # pointy-top
    ap = r_outer * math.sqrt(3) / 2
    r = (ap - DETAIL) / (math.sqrt(3) / 2)
    pts = [(600 + r * math.cos(math.radians(-90 + 60 * k)), 600 + r * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
    return poly_d(pts), Polygon(pts).buffer(DETAIL)


def _bez(p0, p1, p2, p3, n=60):
    f = lambda t, i: (1-t)**3*p0[i] + 3*(1-t)**2*t*p1[i] + 3*(1-t)*t*t*p2[i] + t**3*p3[i]
    return [(f(i/n, 0), f(i/n, 1)) for i in range(n + 1)]


def shield():
    d = 'M162,92H1038V600C1038,870 830,1020 600,1108C370,1020 162,870 162,600Z'
    pts = [(162, 92), (1038, 92), (1038, 600)] + _bez((1038, 600), (1038, 870), (830, 1020), (600, 1108)) \
        + _bez((600, 1108), (370, 1020), (162, 870), (162, 600))
    return d, Polygon(pts).buffer(DETAIL)


def octagram(r=508):  # two squares, 45 degrees apart
    sq = lambda a0: Polygon([(600 + r*math.cos(math.radians(a0 + 90*k)), 600 + r*math.sin(math.radians(a0 + 90*k))) for k in range(4)])
    u = sq(45).union(sq(0))
    return poly_d(list(u.exterior.coords)[:-1]), u.buffer(DETAIL)


def circle(r=520):
    return f'M{600-r+DETAIL},600a{r-DETAIL},{r-DETAIL} 0 1 0 {2*(r-DETAIL)},0a{r-DETAIL},{r-DETAIL} 0 1 0 {-2*(r-DETAIL)},0Z', \
        Polygon([(600 + r*math.cos(math.radians(a)), 600 + r*math.sin(math.radians(a))) for a in range(360)])


def star5(cx, cy, ro, fill):
    pts = [(cx + (ro if k % 2 == 0 else ro*0.42) * math.cos(math.radians(-90 + 36*k)),
            cy + (ro if k % 2 == 0 else ro*0.42) * math.sin(math.radians(-90 + 36*k))) for k in range(10)]
    return f'<path d="{poly_d(pts)}" fill="{fill}" stroke="{fill}" stroke-width="{DETAIL}"/>'


def logo(b, path_d, src_w, src_h, cx, top, w, fill, label='logo'):
    """Place a vector logo (single path d, source size src_w x src_h) centered at cx, width w (>=200)."""
    assert w >= 200, 'logo must be >= 200px wide'
    k, x = w / src_w, cx - w / 2
    b.add(f'<g transform="translate({fmt(x)} {fmt(top)}) scale({k:.4f})"><path d="{path_d}" fill="{fill}" fill-rule="evenodd"/></g>')
    b.box(label, (x, top, x + w, top + src_h * k))


def find_resvg():
    return os.environ.get('BADGIFY_RESVG') or shutil.which('resvg') or shutil.which('resvg.exe')


def write_and_render(b, title, outdir, size=1200):
    os.makedirs(outdir, exist_ok=True)
    svg_p, png_p = os.path.join(outdir, b.name + '.svg'), os.path.join(outdir, b.name + '.png')
    open(svg_p, 'w', encoding='utf-8').write(b.svg(title))
    subprocess.run([find_resvg(), '--skip-system-fonts', '-w', str(size), '-h', str(size), svg_p, png_p], check=True)
    return svg_p, png_p
