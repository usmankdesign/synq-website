"""Page weight and Core Web Vitals (lab), checked against tools/budget.json. LCP, CLS and TBT are medians of 3 runs.

For each page, on a phone (390px, 4x CPU slowdown) and a desktop (1440px): bytes transferred by type (html, css,
js, font, image), LCP and CLS from PerformanceObserver, and total blocking time from long tasks.
usage: python3 tools/perf.py [site_dir] [--compare other_site_dir] [--shard=1/3]    exit 1 when a budget is exceeded
Third-party requests (cal.com) are blocked, so numbers describe our own code."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
args = [a for a in sys.argv[1:] if not a.startswith('--')]
SITE = args[0] if args else os.path.join(ROOT, 'dist')
OTHER = sys.argv[sys.argv.index('--compare') + 1] if '--compare' in sys.argv else None
PAGES = ['index', 'projects', 'intro', 'contact', 'projects/compound', 'projects/workwize', 'projects/ai-penguin', 'projects/aliando', 'projects/nexigence', 'faq', 'services', 'migrations', 'migrations/webflow-to-astro', 'migrations/wordpress-to-webflow', 'migrations/wordpress-to-framer', 'migrations/wordpress-to-astro', 'migrations/wix-to-framer', 'tools/migration-planner', 'services/website-design', 'services/brand-identity', 'services/product-design', 'services/mobile-app-design', 'services/motion-design', 'services/pitch-deck-design', 'services/framer-development', 'services/webflow-development', 'services/astro-development', 'services/nextjs-development', 'services/ai-mvp-cleanup', 'services/conversion-optimization', 'services/seo-aeo', 'services/ux-audit', 'services/ai-workflows', 'reviews', 'pricing', 'process', 'about', 'team/usman-qureshi', 'glossary', 'insights', 'insights/migrate-website-with-claude-code', 'insights/best-web-design-agencies-for-startups-usa', 'glossary/astro', 'glossary/conversion-rate-optimization', 'privacy', 'terms']
# --shard=1/3: only every third page, starting with the first; the shards together are every page
_i, _n = map(int, next((a[8:] for a in sys.argv if a.startswith('--shard=')), '1/1').split('/'))
PAGES = PAGES[_i - 1::_n]
BUDGET = json.load(open(os.path.join(ROOT, 'tools/budget.json')))
OBSERVE = """() => { window.__v = { lcp: 0, cls: 0, tbt: 0 };
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__v.lcp = e.startTime; }).observe({ type: 'largest-contentful-paint', buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__v.cls += e.value; }).observe({ type: 'layout-shift', buffered: true });
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__v.tbt += Math.max(0, e.duration - 50); }).observe({ type: 'longtask', buffered: true }); }"""
KIND = lambda u, t: ('html' if t == 'document' else 'css' if t == 'stylesheet' else 'js' if t == 'script' else
                     'font' if t == 'font' else 'image' if t == 'image' else 'other')

def measure(site):
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for device, w, cpu in (('mobile', 390, 4), ('desktop', 1440, 1)):
            for page in PAGES:
                ctx = b.new_context(viewport={'width': w, 'height': 844 if w < 500 else 900}, device_scale_factor=3 if w < 500 else 1)
                ctx.route('**/*', local_only)
                pg = ctx.new_page()
                cdp = ctx.new_cdp_session(pg); cdp.send('Network.enable'); cdp.send('Emulation.setCPUThrottlingRate', {'rate': cpu})
                sizes, types = {}, {}
                cdp.on('Network.responseReceived', lambda e: types.__setitem__(e['requestId'], e['type'].lower()))
                cdp.on('Network.loadingFinished', lambda e: sizes.__setitem__(e['requestId'], e['encodedDataLength']))
                pg.add_init_script(f'({OBSERVE})()')
                pg.goto(url(site, f'{page}.html'), wait_until='load'); pg.wait_for_timeout(1500)
                v = pg.evaluate('window.__v')
                by = {}
                for rid, n in sizes.items(): k = KIND('', types.get(rid, '')); by[k] = by.get(k, 0) + n
                res[(device, page)] = {**{k: round(n / 1024, 1) for k, n in by.items()}, 'total': round(sum(by.values()) / 1024, 1),
                                       'lcp': round(v['lcp']), 'cls': round(v['cls'], 3), 'tbt': round(v['tbt'])}
                ctx.close()
        b.close()
    return res

RUNS = 3   # timing metrics are the median of three runs, as Lighthouse CI recommends; bytes do not vary
def median_of(site):
    runs = [measure(site) for _ in range(RUNS)]
    out = {}
    for key in runs[0]:
        m = dict(runs[0][key])
        for k in ('lcp', 'cls', 'tbt'): m[k] = sorted(r[key][k] for r in runs)[RUNS // 2]
        out[key] = m
    return out
now = median_of(SITE)
then = median_of(OTHER) if OTHER else {}
fails, warns = [], []
print(f"{'page':22}{'total KB':>10}{'img':>8}{'css':>7}{'js':>7}{'font':>7}{'LCP ms':>8}{'CLS':>7}{'TBT':>6}")
for (device, page), m in now.items():
    o = then.get((device, page))
    was = f"   (was {o['total']} KB, LCP {o['lcp']})" if o else ''
    print(f"{device[:1]} {page:20}{m['total']:>10}{m.get('image', 0):>8}{m.get('css', 0):>7}{m.get('js', 0):>7}{m.get('font', 0):>7}{m['lcp']:>8}{m['cls']:>7}{m['tbt']:>6}{was}")
    lim = BUDGET[device]
    for k in ('total', 'css', 'js', 'font', 'lcp', 'cls', 'tbt'):
        if k in lim and m.get(k, 0) > lim[k]:
            (warns if k in BUDGET.get('warn', []) else fails).append(f'{device} {page}: {k} {m.get(k)} over budget {lim[k]}')
for w in warns: print('WARN  ', w, '(timing, median of 3; not a failure)')
for f in fails: print('BUDGET', f)
print(f'{len(fails)} budget problems')
sys.exit(1 if fails else 0)
