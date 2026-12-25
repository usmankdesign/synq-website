"""Compare two builds by the DOM the browser builds, not by source text: whitespace-only text,
comments and attribute order are ignored. usage: dom_compare.py <site_a> <site_b> [pages...]"""
import sys, os
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url
from playwright.sync_api import sync_playwright
a, b = sys.argv[1], sys.argv[2]
pages = sys.argv[3:] or ['index', 'work', 'intro', 'contact', 'case-compound']
JS = """()=>{const walk=n=>{if(n.nodeType===3){const t=n.textContent.replace(/\\s+/g,' ').trim();return t?JSON.stringify(t):null}
 if(n.nodeType!==1)return null;const at=[...n.attributes].map(x=>x.name+'='+x.value).sort().join(' ');
 const kids=[...(n.tagName==='TEMPLATE'?n.content.childNodes:n.childNodes)].map(walk).filter(Boolean);
 return '<'+n.tagName.toLowerCase()+(at?' '+at:'')+'>'+kids.join('')+'</>'};return walk(document.documentElement)}"""
bad = 0
with sync_playwright() as p:
    br = p.chromium.launch()
    def dom(site, page):
        ctx = br.new_context(java_script_enabled=False); pg = ctx.new_page()
        pg.goto(url(site, f'{page}.html')); d = pg.evaluate(JS); ctx.close(); return d
    for page in pages:
        x, y = dom(a, page), dom(b, page)
        if x == y: print('SAME', page)
        else:
            bad += 1; i = next(k for k in range(min(len(x), len(y))) if x[k] != y[k])
            print('DIFF', page, '\n  A', x[max(0, i - 120):i + 160], '\n  B', y[max(0, i - 120):i + 160])
    br.close()
sys.exit(1 if bad else 0)
