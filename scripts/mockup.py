"""README -> HTML rendered by the GitHub markdown API -> headless screenshot.
   python mockup.py <repo_dir> <owner/repo> <out.png> [--open] [--dark] [--width 900]
Needs: gh (authenticated), playwright (pip install playwright; playwright install chromium).
--open expands every <details>. Images resolve against the local repo folder via <base>.
Run it hidden/headless (it is): no window is shown."""
import argparse, json, os, subprocess, sys, tempfile
from pathlib import Path

CSS = """body{margin:0;background:%(bg)s}.markdown-body{box-sizing:border-box;width:%(w)spx;margin:0 auto;padding:32px 45px;
border:1px solid %(bd)s;border-radius:6px;font-family:-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;font-size:16px;line-height:1.5;color:%(fg)s}
.markdown-body a{color:#4493f8;text-decoration:none}.markdown-body p{margin:0 0 16px}.markdown-body img{max-width:100%%;vertical-align:middle}
.markdown-body table{border-collapse:collapse}.markdown-body td,.markdown-body th{padding:6px 13px;border:1px solid %(bd)s}
.markdown-body code{padding:.2em .4em;background:rgba(110,118,129,.4);border-radius:6px;font-size:85%%}
.markdown-body h1,.markdown-body h2,.markdown-body h3{border-bottom:1px solid %(bd)s;padding-bottom:.3em}
details summary{cursor:pointer;font-weight:600;margin-bottom:16px}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo'); ap.add_argument('slug'); ap.add_argument('out')
    ap.add_argument('--open', action='store_true'); ap.add_argument('--dark', action='store_true')
    ap.add_argument('--width', type=int, default=900)
    a = ap.parse_args()
    md = Path(a.repo, 'README.md')
    r = subprocess.run(['gh', 'api', '-X', 'POST', 'markdown', '-F', f'text=@{md}', '-f', 'mode=gfm', '-f', f'context={a.slug}'],
                       capture_output=True, text=True, encoding='utf-8')
    if r.returncode: sys.exit(r.stderr)
    html = r.stdout
    if a.open: html = html.replace('<details>', '<details open>')
    th = dict(bg='#0d1117', fg='#e6edf3', bd='#30363d') if a.dark else dict(bg='#fff', fg='#1f2328', bd='#d0d7de')
    page = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><base href="{Path(a.repo).resolve().as_uri()}/">'
            f'<style>{CSS % dict(th, w=a.width)}</style></head><body><article class="markdown-body">{html}</article></body></html>')
    tmp = Path(tempfile.gettempdir(), 'badgify-mockup.html')
    tmp.write_text(page, encoding='utf-8')
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch()  # headless
        pg = br.new_page(viewport={'width': a.width + 100, 'height': 900})
        pg.goto(tmp.as_uri())
        pg.wait_for_load_state('networkidle')
        pg.screenshot(path=a.out, full_page=True)
        br.close()
    print('wrote', a.out)


if __name__ == '__main__':
    main()
