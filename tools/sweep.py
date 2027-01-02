"""Responsive sweep: every page at every width from 280 to 1920px (step 10px, plus the QA widths), checking
that nothing makes the page scroll sideways and that no visible element pokes out of the viewport.
usage: python3 tools/sweep.py [site_dir] [step] [--shard=1/2]     exit 1 on any problem"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SITE = args[0] if args else os.path.join(ROOT, 'dist')
STEP = int(args[1]) if len(args) > 1 else 10
PAGES = ['index', 'projects', 'intro', 'contact', 'projects/compound', 'projects/workwize', 'projects/ai-penguin', 'projects/aliando', 'projects/nexigence', '404', 'faq', 'services', 'migrations', 'migrations/webflow-to-astro', 'migrations/wordpress-to-webflow', 'migrations/wordpress-to-framer', 'migrations/wordpress-to-astro', 'migrations/wix-to-framer', 'tools/migration-planner', 'services/website-design', 'services/brand-identity', 'services/product-design', 'services/mobile-app-design', 'services/motion-design', 'services/pitch-deck-design', 'services/framer-development', 'services/webflow-development', 'services/astro-development', 'services/nextjs-development', 'services/ai-mvp-cleanup', 'services/conversion-optimization', 'services/seo-aeo', 'services/ux-audit', 'services/ai-workflows', 'reviews', 'pricing', 'process', 'about', 'team/usman-qureshi', 'glossary', 'insights', 'insights/migrate-website-with-claude-code', 'insights/best-web-design-agencies-for-startups-usa', 'glossary/astro', 'glossary/conversion-rate-optimization', 'privacy', 'terms']
# --shard=1/3: only every third page, starting with the first; the shards together are every page
_i, _n = map(int, next((a[8:] for a in sys.argv if a.startswith('--shard=')), '1/1').split('/'))
PAGES = PAGES[_i - 1::_n]
QA = [1920, 1440, 1280, 1024, 768, 430, 390, 375, 320, 280]
WIDTHS = sorted(set(list(range(280, 1921, STEP)) + QA), reverse=True)
CHECK = """() => {
  const W = document.documentElement.clientWidth, out = [];
  const clipped = el => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
    const s = getComputedStyle(p); if (/(hidden|clip|auto|scroll)/.test(s.overflowX + s.overflow)) return true; } return false; };
  for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) continue;
    const s = getComputedStyle(el); if (s.visibility === 'hidden' || s.position === 'fixed' || r.right < 0 && r.left < -1000 || el.closest('.sr-only,.skip-link')) continue;   // off-screen by design
    if ((r.right > W + 1 || r.left < -1) && !clipped(el)) out.push(el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).join('.') : '') + ` ${Math.round(r.left)}..${Math.round(r.right)}`);
  }
  return { scroll: document.documentElement.scrollWidth - W, out: out.slice(0, 5) };
}"""
problems = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for page in PAGES:
        ctx = b.new_context(viewport={'width': 1920, 'height': 900}); ctx.route('**/*', local_only)
        pg = ctx.new_page(); pg.goto(url(SITE, f'{page}.html')); pg.wait_for_timeout(500)
        pg.evaluate("document.querySelector('#plan[hidden]')?.removeAttribute('hidden')")      # the migration plan is closed until a scan: look at it open
        pg.evaluate("document.querySelectorAll('.reveal,.reveal-clip').forEach(e=>e.classList.add('is-visible'))")
        bad = 0
        for w in WIDTHS:
            pg.set_viewport_size({'width': w, 'height': 900}); pg.wait_for_timeout(30)
            r = pg.evaluate(CHECK)
            if r['scroll'] > 0 or r['out']:
                bad += 1; problems.append(f'{page} @{w}px: scrolls {r["scroll"]}px sideways; ' + '; '.join(r['out']))
        print(f'{page:14} {len(WIDTHS)} widths, {bad} with problems')
        ctx.close()
    b.close()
import re, collections
groups = collections.OrderedDict()
for x in problems:
    page, w, rest = re.match(r'(\S+) @(\d+)px: (.*)', x).groups()
    key = (page, re.sub(r' -?\d+\.\.-?\d+', '', rest)); groups.setdefault(key, []).append(int(w))
for (page, what), ws in groups.items(): print(f'   {page} {min(ws)}-{max(ws)}px ({len(ws)} widths): {what[:220]}')
print(f'{len(problems)} problems')
sys.exit(1 if problems else 0)
