"""Measure how every photo actually renders, so the build can give it the right srcset, sizes and loading.

For each page and each <img src="img/*.webp"> (in document order) it records the rendered CSS width at
320, 390, 768, 1024, 1440 and 1920px, whether it is in the first screen at 1440 and 390px, and which
image is the largest in the first screen (the likely LCP element). Output: src/data/image-plan.json
(for the homepage's cropped images (case cards, stories, services, How it works) it records the width before the crop, so they stay sharp),
read by the build (astro.config.mjs). Re-run after a layout change:  npm run build && python3 tools/image_plan.py
"""
from concurrent.futures import ProcessPoolExecutor
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'dist')
PAGES = ['index', 'projects', 'intro', 'contact', 'projects/compound', 'projects/workwize', 'projects/ai-penguin', 'projects/aliando', 'projects/nexigence', 'faq', 'services', 'migrations', 'migrations/webflow-to-astro', 'migrations/wordpress-to-webflow', 'migrations/wordpress-to-framer', 'migrations/wordpress-to-astro', 'migrations/wix-to-framer', 'tools/migration-planner', 'services/website-design', 'services/brand-identity', 'services/product-design', 'services/mobile-app-design', 'services/motion-design', 'services/pitch-deck-design', 'services/framer-development', 'services/webflow-development', 'services/astro-development', 'services/nextjs-development', 'services/ai-mvp-cleanup', 'services/conversion-optimization', 'services/seo-aeo', 'services/ux-audit', 'services/ai-workflows', 'reviews', 'pricing', 'process', 'about', 'team/usman-qureshi', 'glossary', 'insights', 'insights/migrate-website-with-claude-code', 'insights/best-web-design-agencies-for-startups-usa', 'glossary/astro', 'glossary/conversion-rate-optimization', 'privacy', 'terms']
WIDTHS = [320, 390, 768, 1024, 1440, 1920]
JS = """() => (document.querySelectorAll('.reel figure[hidden], .collage img[hidden], .location-shots[hidden]').forEach(f => { f.hidden = false; }), [...document.querySelectorAll('img:not(.nav-menu img)')].filter(i => /(^|\\/)img\\/[^"]+\\.webp$/.test(i.getAttribute('src') || ''))
  .map(i => { const r = i.getBoundingClientRect(); return { src: i.getAttribute('src').replace(/^[/]/, ''), small: Boolean(i.closest('[data-count], .collage-tile') && r.width < innerWidth * .6), w: Math.round(getComputedStyle(i).objectFit === 'cover' && i.closest('.visual, .case .media, .hcm, .sty .md, .col, .collage, .location-photo') ? Math.max(r.width, r.height * (+i.getAttribute('width') || 0) / (+i.getAttribute('height') || 1)) : r.width), top: Math.round(r.top + scrollY), area: i.closest('.reel figure:not(.is-active)') ? 0 : r.width * r.height }; }))"""

plan = {}
def measure(page):
    with sync_playwright() as p:
        b = p.chromium.launch()
        rows = None
        for w in WIDTHS:
            ctx = b.new_context(viewport={'width': w, 'height': 900}); ctx.route('**/*', local_only)
            pg = ctx.new_page(); pg.goto(url(SITE, f'{page}.html')); pg.wait_for_timeout(400)
            found = pg.evaluate(JS); ctx.close()
            if rows is None: rows = [{'src': f['src'], 'width': {}, 'fold': False, 'area': 0} for f in found]
            for row, f in zip(rows, found):
                # the collage's small tiles change every 2.4 seconds: on a phone 2.5 pixels per CSS pixel is sharp enough
                row['width'][w] = round(f['w'] * .83) if f['small'] and w < 760 else f['w']
                if w in (390, 1440) and f['top'] < 900 and f['w'] > 0:
                    row['fold'] = True
                    if w == 1440: row['area'] = f['area']
        lcp = max(range(len(rows)), key=lambda k: rows[k]['area'], default=None)
        for k, row in enumerate(rows):
            row['priority'] = k == lcp and row['area'] > 0
            del row['area']
        b.close()
    return page, rows


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool:  # one browser per page, four at a time
        plan = dict(pool.map(measure, PAGES))
    out = os.path.join(ROOT, 'src/data/image-plan.json')
    json.dump(plan, open(out, 'w'), indent=1)
    print(f'{out}: ' + ', '.join(f'{k} {len(v)}' for k, v in plan.items()))
