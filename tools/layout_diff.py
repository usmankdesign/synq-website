"""Name the elements whose size changed between two builds of the site.
Pairs elements by document order (the markup must have the same structure), and lists
the ones whose height or width moved by more than a threshold, deepest first, so a
re-wrapped paragraph shows up as itself rather than as every parent above it.
usage: python3 tools/layout_diff.py <before_site> <after_site> <page> <width> [min_px=4]"""
import sys, os
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright

a, b, page, width = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
tol = float(sys.argv[5]) if len(sys.argv) > 5 else 4
JS = """()=>[...document.body.querySelectorAll('*')].map(e=>{const r=e.getBoundingClientRect();
  let p=e.tagName.toLowerCase()+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/)[0]:'');
  let d=0,x=e;while(x.parentElement){d++;x=x.parentElement}
  return [p,Math.round(r.width),Math.round(r.height),d,(e.textContent||'').trim().slice(0,50)]})"""

def grab(site):
    with sync_playwright() as p:
        br = p.chromium.launch(); ctx = br.new_context(viewport={'width': width, 'height': 900})
        ctx.route('**/*', local_only)
        pg = ctx.new_page(); pg.goto(url(site, f'{page}.html')); pg.wait_for_timeout(300)
        pg.add_style_tag(content='*{transition:none!important;animation:none!important}')
        out = pg.evaluate(JS); br.close(); return out

A, B = grab(a), grab(b)
if len(A) != len(B):
    print(f'structure differs: {len(A)} vs {len(B)} elements'); sys.exit(1)
rows = [(x, y) for x, y in zip(A, B) if abs(x[2] - y[2]) > tol or abs(x[1] - y[1]) > tol]
# keep only the deepest changed element in each chain: drop an element if its next changed row is a child
keep = [r for i, r in enumerate(rows) if not (i + 1 < len(rows) and rows[i + 1][0][3] > r[0][3])]
for x, y in keep[:40]:
    print(f'{x[0][:40]:40} w {x[1]:>5}->{y[1]:<5} h {x[2]:>5}->{y[2]:<5} "{x[4]}"')
print(f'{len(keep)} changed elements')
