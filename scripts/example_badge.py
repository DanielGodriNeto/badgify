"""Template: one hexagon badge (title 2 lines + label + brand mark). Copy, edit, run:
   python example_badge.py <outdir>
Needs BADGIFY_FONTS and resvg (run setup.py once)."""
import sys
from badgelib import *

d, outer = hexagon()
b = Badge('example-course', outer)
b.add(f'<path d="{d}" fill="#FFFFFF" stroke="#FF9900" stroke-width="{STROKE}"/>')   # shape: 1 color border
# logo: replace with the issuer's vector path (potrace if raster only), >= 200px wide
b.add('<rect x="460" y="352" width="280" height="140" rx="24" fill="#232F3E"/>')
b.box('logo-placeholder', (460, 352, 740, 492))
b.text('pb', 'Course', 84, 600, 640, '#232F3E')                  # title line 1 (>= 48px, <= 2 lines)
b.text('pb', 'Title', 84, 600, 730, '#232F3E')                   # title line 2
b.add('<path d="M540,772H660" stroke="#FF9900" stroke-width="12" fill="none"/>')
b.text('psb', 'LEVEL', 52, 600, 838, '#232F3E', track=0.06)      # label, caps + tracking
for lab, dist, flag in b.report():                                # safe-area check (>= 60px from edge)
    print(f'{lab:20} {dist:4} {flag}')
print('shapes', b.nshapes, '(max 12)')
write_and_render(b, 'Example course', sys.argv[1] if len(sys.argv) > 1 else 'out')
