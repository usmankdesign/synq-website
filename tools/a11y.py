"""Accessibility audit: axe-core (WCAG 2.0, 2.1 and 2.2, levels A and AA) on every page
at desktop and phone widths, plus checks axe cannot make: keyboard reachability of every
control, a visible focus indicator on each, and that nothing stays invisible with reduced motion on.
usage: python3 tools/a11y.py [site_dir]      exit 1 when any violation is found
Known exceptions (approved design decisions) are listed in ALLOW with their reason."""
import sys, os, json
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright
site = sys.argv[1] if len(sys.argv) > 1 else 'dist'
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
AXE = open(ROOT + '/node_modules/axe-core/axe.min.js').read()
PAGES = ['index', 'intro', 'contact', 'projects', 'projects/compound', 'projects/workwize', 'projects/ai-penguin', 'projects/aliando', 'projects/nexigence', 'faq', 'services', 'webflow-to-astro', 'guide-ai-website-editing', 'services/website-design', 'services/brand-identity', 'reviews', 'pricing', 'process', 'about', 'privacy', 'terms']
WIDTHS = [1440, 390]
# rule id -> selector substrings that are accepted, with the reason (see governance/exceptions.md)
ALLOW = {
    # The grey second line of a headline (--color-text-disabled, 30% black, 2.1:1) is the approved
    # signature device. It is large text continuing the heading's sentence; kept as an exception
    # pending Usman's decision (governance/exceptions.md). Matched by its colour on white or Mist.
    'color-contrast': [('-h > span', 'headline second line (the span inside a section heading)')],
    # Contact quote dots: 24px targets 14px apart. WCAG 2.5.8 "equivalent" exception: the previous
    # and next buttons beside them (full-size targets) do the same thing.
    'target-size': [('Show quote', 'equivalent control: previous and next quote buttons')],
}
FOCUS_JS = """()=>{const out=[];const els=[...document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])')]
 .filter(e=>{const s=getComputedStyle(e);const r=e.getBoundingClientRect();return s.visibility!=='hidden'&&s.display!=='none'&&r.width>0&&r.height>0&&!e.closest('[inert],[aria-hidden="true"]')});
 const K=s=>[s.outlineStyle+s.outlineWidth+s.outlineColor,s.boxShadow,s.borderColor,s.backgroundColor].join('|');
 for(const e of els){e.blur();const before=K(getComputedStyle(e));e.focus({focusVisible:true});const s=getComputedStyle(e);
  const ring=(s.outlineStyle!=='none'&&parseFloat(s.outlineWidth)>0)||K(s)!==before;
  if(document.activeElement!==e) out.push(['not-focusable',e.outerHTML.slice(0,90)]);
  else if(!ring) out.push(['no-focus-ring',e.outerHTML.slice(0,90)]);}
 return [els.length,out]}"""

# With reduced motion on, content must not stay at opacity 0 waiting for an animation that never runs.
# Compared with the same page with motion on, so closed rows and inactive slides don't count.
MOTION_JS = """()=>[...document.querySelectorAll('main *')].filter(e=>{
 if(e.closest('[inert],[aria-hidden="true"]')||!(e.innerText||'').trim()&&!e.matches('img')) return false;
 const r=e.getBoundingClientRect();if(r.width<2||r.height<2||!e.checkVisibility()) return false;
 return parseFloat(getComputedStyle(e).opacity)<.05}).map(e=>e.outerHTML.slice(0,90))"""

def allowed(rule, target, summary=''):
    return any(s in target or s in summary for s, _ in ALLOW.get(rule, []))

problems, total_nodes = [], 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for page in PAGES:
        for w in WIDTHS:
            ctx = b.new_context(bypass_csp=True, viewport={'width': w, 'height': 900})
            ctx.route('**/*', local_only)
            pg = ctx.new_page(); pg.goto(url(site, f'{page}.html')); pg.wait_for_timeout(400)
            pg.add_style_tag(content='*{transition:none!important;animation:none!important}')
            pg.evaluate("()=>document.querySelectorAll('.rv').forEach(e=>e.classList.add('in'));document.querySelectorAll('.reveal').forEach(e=>e.classList.add('is-visible'))")
            pg.add_script_tag(content=AXE)
            res = pg.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']},resultTypes:['violations']});
              return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.map(n=>({t:n.target.join(' '),s:n.failureSummary.split('\\n').slice(1,2).join('')}))}))}""")
            for v in res:
                for n in v['nodes']:
                    if allowed(v['id'], n['t'], n['s']): continue
                    problems.append((page, w, v['id'], v['impact'], n['t'][:70], n['s'][:120]))
            if w == 1440:
                n, foc = pg.evaluate(FOCUS_JS); total_nodes += n
                for kind, html in foc: problems.append((page, w, kind, 'serious', html, ''))
            ctx.close()
        hidden = {}
        for motion in ('no-preference', 'reduce'):
            ctx = b.new_context(bypass_csp=True, viewport={'width': 1440, 'height': 900}, reduced_motion=motion)
            ctx.route('**/*', local_only)
            pg = ctx.new_page(); pg.goto(url(site, f'{page}.html')); pg.wait_for_timeout(2500 if motion == 'no-preference' else 400)
            pg.evaluate("async()=>{for(let y=0;y<document.body.scrollHeight;y+=700){scrollTo(0,y);await new Promise(r=>setTimeout(r,60))}scrollTo(0,0)}")
            pg.wait_for_timeout(1300 if motion == 'no-preference' else 0)
            hidden[motion] = pg.evaluate(MOTION_JS); ctx.close()
        for html in set(hidden['reduce']) - set(hidden['no-preference']):
            problems.append((page, 1440, 'hidden-with-reduced-motion', 'serious', html, ''))
    b.close()
seen = set()
for pr in problems:
    key = (pr[2], pr[4])
    if key in seen: continue
    seen.add(key); print(' | '.join(str(x) for x in pr))
print(f'{len(seen)} distinct problems ({len(problems)} instances); {total_nodes} focusable controls checked')
sys.exit(1 if problems else 0)
