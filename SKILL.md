---
name: badgify
description: Turn certificates into polished 1:1 clickable badges for a GitHub README. Use when the user says "badgify", "make certificate badges", "badges for my certificates", "badges for my README", or wants certificate proofs (PDF/PNG) shown as consistent badge images with a featured row plus a dropdown.
---

Workflow that produced the profile-README badges. Details live in `references/`, tools in `scripts/`.

Setup once: `python scripts/setup.py <tools_dir>` (pip deps, OFL fonts Poppins and JetBrains Mono, resvg; it downloads files, so ask first). Then set `BADGIFY_FONTS=<tools_dir>/fonts` and `BADGIFY_RESVG=<resvg binary>`. Run everything hidden/headless.

## 1. Inventory
- List the proofs (PDF/PNG) in the user's certificate folder by file name. Do not open PDFs that may hold IDs or other people's names; render page 1 only when needed to read course and date.
- Make a table: issuer, course, date, proof file, public verify URL, privacy flag. Keep it as an INDEX.md next to the proofs.
- Official badge exists (Coursera/Google, Databricks, Credly, Claude Academy)? Use it: cut the background to transparent, trim, pad to a 1200x1200 square, keep 1:1. Never redraw an official badge.

## 2. Own badges for issuers without one
- Research each brand's visual language first (colors, shape, type). Official logo is allowed: vector preferred; if only raster, trace with potrace; never embed a raster in the SVG; never crop a bigger logo with viewBox.
- One distinct shape per brand (hexagon, shield, octagram, circle; see `badgelib.py`). Sibling courses share grid, fonts and sizes; only icon and text change.
- One meaningful motif per course, simple and drawn from geometry, not by eye: CEFR level bar, rock-paper-scissors glyphs, grid + ship, eye + check, stars for level, braces for APIs, cylinder for SQL.
- Serious brands (AWS and similar) stay sober: logo, 2 title lines, 1 label, nothing else.
- Start from `scripts/example_badge.py` or `assets/template-hexagon.svg`.

## 3. Design system (rules in `references/design-system.md`; read it before drawing)
- Fonts: Poppins and JetBrains Mono (OFL), converted to paths (fonttools + harfbuzz). Render with resvg. No `textLength`, no raster, no filter, no `<text>`.
- Strokes 24 and 12 only. At most 4 colors (plus brand logo colors), at most 1 gradient (border only). At most 12 shapes.
- Safe area 160 on 1200. At most 2 title lines + 1 label, all text >= 48px. Logo >= 200px wide.
- Acceptance: render at 110px and 55px; title or icon must still read. `scripts/render.py` runs the static checks and makes the sizes; `Badge.report()` flags text closer than 60px to the edge.

## 4. Critic pass
Spawn a fresh subagent (no author context). Give it the badge PNGs plus the official ones (Google, Databricks, Claude Academy) and the design rules. Ask: which look heavier, less precise or inconsistent than the official ones, with measured evidence. Fix the findings, then re-run step 3 checks. One round, two at most.

## 5. README layout (`references/readme-layout.md`)
- 4 featured badges from 4 different issuers in a table, each with a one-line description.
- Everything else inside `<details><summary>More certifications (N)</summary>`, grouped by issuer, `img width="110"`, each badge linked to its verify URL or a safe proof image.
- No `<sub>` inside table cells (GitHub renders it too small). Alt text and title on every image.
- Verify: `python scripts/mockup.py <repo> <owner/repo> out.png --open` (GitHub markdown API render + headless screenshot), plus a dark-theme run with `--dark`. Look at the screenshot before saying done.

## 6. Privacy (hard rules)
- Never publish PDFs with classmates' names, CPF, IDs, signatures or addresses (group-project certificates, internship and volunteering papers).
- Link to the official verify URL, or to a proof image that shows only name, course and date. Group-project badges without a verify page stay unlinked.
- Keep a copy of every badge (SVG + PNG) in the user's certificates/badges folder. Never delete originals or old badges; move them into an `old/` folder if replaced.
- Don't put personal paths, emails or IDs in the SVG `<title>`, alt text or commit messages.

## 7. Git
Atomic commits: badges, then README layout, then proof images, each building on its own. No AI attribution. Scan the diff for secrets and personal data first. Do not push without asking, unless a standing push permission for that repo covers it.

## Files
- `scripts/badgelib.py`: fonts to paths, shapes, Badge class with margin report, resvg render.
- `scripts/example_badge.py`: template badge. `scripts/render.py`: SVG to PNG at 1200/110/55 + checks + contact sheet.
- `scripts/mockup.py`: README to GitHub-rendered HTML to screenshot. `scripts/setup.py`: one-time install.
- `references/design-system.md`: critique of the first hand-made set and the full rules. `references/readme-layout.md`: README block and verification.
- `assets/template-hexagon.svg`: rendered example of the template.
