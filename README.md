# badgify

A Claude Code skill that turns certificates into polished 1:1 clickable badges for a GitHub README: a featured row of four plus a "More certifications" dropdown.

<img src="assets/example-badge.png" alt="Example badge" width="300">

## What it does
- Inventories certificate proofs and records issuer, course, date and verify URL.
- Reuses official badges (cut to transparent, padded to 1200x1200) and draws consistent SVG badges for issuers without one.
- Enforces a small design system (fixed strokes, max 4 colors, safe area, text as paths) and checks legibility at 110px and 55px.
- Builds the README layout and previews it through GitHub's markdown renderer.
- Privacy rules: never publish proofs with IDs, other people's names or addresses.

## Install as a Claude Code skill
Copy this folder into your skills directory:

```
cp -r badgify ~/.claude/skills/badgify
```

Then ask Claude for "badgify" or "make certificate badges for my README".

## Requirements
- Python 3 with `fonttools`, `uharfbuzz`, `shapely`, `pillow`, `playwright`.
- [resvg](https://github.com/linebender/resvg) for SVG to PNG.
- Poppins and JetBrains Mono (OFL) fonts.

One-time setup installs all of it (it downloads files):

```
python scripts/setup.py <tools_dir>
export BADGIFY_FONTS=<tools_dir>/fonts
export BADGIFY_RESVG=<tools_dir>/resvg
```

## Example
```
python scripts/example_badge.py out
```
renders the template hexagon badge (SVG plus PNGs at 1200, 110 and 55 px) with the safe-area report. The pre-rendered SVG is in `assets/template-hexagon.svg` and the PNG in `assets/example-badge.png`.

## Layout
- `SKILL.md`: the workflow Claude follows.
- `scripts/`: `badgelib.py`, `example_badge.py`, `render.py`, `mockup.py`, `setup.py`.
- `references/`: design system and README layout rules.
- `assets/`: template badge.

## License
MIT
