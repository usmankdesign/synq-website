"""Check the rhythm the browser really renders: every eyebrow's size, and the space between it and the heading or text under it.

tokens.css can be right while a page rule overrides it, and the lint cannot see that. This opens every page at five
widths and measures each .eyebrow. The gap must be --space-eyebrow-gap and the size --text-caption-size, everywhere, with no exceptions.
usage: python3 tools/rhythm.py [site_dir]        (default: dist)"""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import local_only, serve

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist')
WIDTHS = [1440, 1024, 768, 390, 320]
JS = """() => {
  const probe = document.createElement('div'); probe.style.cssText = 'position:absolute;height:var(--space-eyebrow-gap)'; document.body.append(probe);
  const want = probe.getBoundingClientRect().height;
  probe.style.height = 'var(--text-caption-size)'; const size = probe.getBoundingClientRect().height; probe.remove();
  const next = e => { let n = e; while (n && !n.nextElementSibling) { n = n.parentElement; if (!n || n.matches('section, article, main')) return null; } return n && n.nextElementSibling; };
  // the first box with text in it: wrappers such as .section-head may add space of their own
  const first = n => { while (n && !n.matches('h1, h2, h3, p') && n.firstElementChild) n = n.firstElementChild; return n; };
  return [...document.querySelectorAll('.eyebrow')].filter(e => e.offsetParent).map(e => {
    const t = first(next(e)); if (!t) return null;
    const a = e.getBoundingClientRect(), b = t.getBoundingClientRect();
    if (b.top < a.bottom - 40 || Math.abs(b.left + b.width / 2 - a.left - a.width / 2) > 700 || b.left > a.right) return null;   // beside it, not under it
    return { eyebrow: e.textContent.trim(), under: t.textContent.trim().slice(0, 40), gap: Math.round((b.top - a.bottom) * 10) / 10, want, size: parseFloat(getComputedStyle(e).fontSize), wantSize: size };
  }).filter(Boolean);
}"""

def pages(site):
    for d, _, fs in os.walk(site):
        for f in sorted(fs):
            if f.endswith('.html'): yield os.path.relpath(os.path.join(d, f), site)

def measure(job):
    base, w, names = job; rows = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_context(viewport={'width': w, 'height': 900}, reduced_motion='reduce').new_page()
        pg.route('**/*', local_only)
        for name in names:
            pg.goto(f'{base}/{name}', wait_until='load')
            pg.evaluate("document.querySelector('#plan[hidden]')?.removeAttribute('hidden')")      # the migration plan is closed until a scan: look at it open
            pg.add_style_tag(content='.reveal{transform:none!important}')
            rows += [(name, w, r) for r in pg.evaluate(JS)]
        b.close()
    return rows

if __name__ == '__main__':
    bad, seen = {}, 0
    with serve(SITE) as base, ProcessPoolExecutor(3) as pool:
        names = sorted(pages(SITE))
        for rows in pool.map(measure, [(base, w, names) for w in WIDTHS]):
            for name, w, r in rows:
                seen += 1
                if abs(r['gap'] - r['want']) > 1: bad.setdefault((name, r['eyebrow']), []).append(f"{w}px: gap {r['gap']} (want {r['want']:g})")
                if abs(r['size'] - r['wantSize']) > .1: bad.setdefault((name, r['eyebrow']), []).append(f"{w}px: size {r['size']} (want {r['wantSize']:g})")
    for (name, e), rows in sorted(bad.items()): print(f'{name:28} "{e}"  ' + ', '.join(rows))
    print(f'eyebrows: {seen} measured, {len(bad)} problems')
    sys.exit(1 if bad else 0)
