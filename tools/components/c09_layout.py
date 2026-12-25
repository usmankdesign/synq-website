"""3.1: layout system. Text measures, containers and grid templates as tokens; the
inner-page header becomes one component (page-header) used by Work, Intro, Contact
and the case study."""
import re, os, sys, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')
sys.path.insert(0, 'tools')
from migrate import css_strip, html_sub, add_link, add_tokens

# 1. Tokens ----------------------------------------------------------------
add_tokens('layout', {
    # text measures (line length). Titles: 11-22ch. Body: 30-62ch.
    '--measure-title-xs': '11ch', '--measure-title-sm': '15ch', '--measure-title-md': '18ch', '--measure-title-lg': '22ch',
    '--measure-xs': '30ch', '--measure-sm': '36ch', '--measure-md': '40ch', '--measure-lg': '46ch',
    '--measure-xl': '52ch', '--measure-2xl': '62ch',
    # containers: narrow content blocks inside .wrap
    '--container-sm': 'var(--size-520)', '--container-md': 'var(--size-820)', '--container-lg': 'var(--size-880)',
    # grid templates. cols-N: equal columns. split-A-B: a two-part split on the 12-column grid.
    '--grid-columns': '12',
    '--grid-cols-2': 'repeat(2,minmax(0,1fr))', '--grid-cols-3': 'repeat(3,minmax(0,1fr))', '--grid-cols-4': 'repeat(4,minmax(0,1fr))',
    '--grid-split-7-4': 'minmax(0,7fr) minmax(0,4fr)', '--grid-split-4-7': 'minmax(0,4fr) minmax(0,7fr)',
    '--grid-split-3-8': 'minmax(0,3fr) minmax(0,8fr)', '--grid-split-5-6': 'minmax(0,5fr) minmax(0,6fr)',
    '--grid-split-6-5-1': 'minmax(0,6fr) minmax(0,5fr) minmax(0,1fr)', '--grid-split-2-1': 'minmax(0,2fr) minmax(0,1fr)',
    # page header component
    '--page-header-padding-top': 'var(--space-40-64)', '--page-header-padding-bottom': 'var(--space-28-44)',
    '--page-header-title-weight': 'var(--font-weight-regular)', '--page-header-title-line-height': 'var(--line-height-1)',
    '--page-header-title-letter-spacing': 'var(--letter-spacing-n0p06)',
    '--page-header-lede-gap': 'var(--space-14-20)', '--page-header-lede-width': 'var(--measure-sm)',
    '--page-header-lede-size': 'var(--font-size-6)', '--page-header-lede-line-height': 'var(--line-height-1p45)',
    '--page-header-lede-color': 'var(--color-text-secondary)',
    '--footer-location-columns': 'minmax(0,1fr) minmax(0,1fr) minmax(0,1.25fr)',
})

# 2. Measures, containers, grids in every stylesheet -------------------------
TITLE = {11: 'xs', 15: 'sm', 16: 'sm', 18: 'md', 22: 'lg'}
BODY = {28: 'xs', 30: 'xs', 34: 'sm', 36: 'sm', 40: 'md', 44: 'lg', 46: 'lg', 48: 'lg', 52: 'xl', 60: '2xl', 62: '2xl'}
def measure(m):
    n = int(m.group(1))
    if n in TITLE: return f'max-width:var(--measure-title-{TITLE[n]})'
    return f'max-width:var(--measure-{BODY[n]})'
GRID = {
    'repeat(2,minmax(0,1fr))': 'var(--grid-cols-2)', 'repeat(3,minmax(0,1fr))': 'var(--grid-cols-3)',
    'repeat(4,minmax(0,1fr))': 'var(--grid-cols-4)',
    'minmax(0,7fr) minmax(0,4fr)': 'var(--grid-split-7-4)', 'minmax(0,4fr) minmax(0,7fr)': 'var(--grid-split-4-7)',
    'minmax(0,3fr) minmax(0,8fr)': 'var(--grid-split-3-8)', 'minmax(0,5fr) minmax(0,6fr)': 'var(--grid-split-5-6)',
    'minmax(0,6fr) minmax(0,5fr) minmax(0,1fr)': 'var(--grid-split-6-5-1)', 'minmax(0,2fr) minmax(0,1fr)': 'var(--grid-split-2-1)',
    'minmax(0,2.1fr) minmax(0,1fr)': 'var(--grid-split-2-1)',
    'minmax(0,1fr) minmax(0,1fr) minmax(0,1.25fr)': 'var(--footer-location-columns)',
}
CONT = {'max-width:var(--size-500)': 'max-width:var(--container-sm)', 'max-width:var(--size-520)': 'max-width:var(--container-sm)',
        'max-width:var(--size-820)': 'max-width:var(--container-md)', 'max-width:var(--size-880)': 'max-width:var(--container-lg)'}
for f in glob.glob('css/**/*.css', recursive=True):
    if f.endswith('tokens.css'): continue
    s = open(f).read(); t = re.sub(r'max-width:(\d+)ch', measure, s)
    for a, b in GRID.items(): t = t.replace('grid-template-columns:' + a, 'grid-template-columns:' + b)
    for a, b in CONT.items(): t = t.replace(a, b)
    if t != s: open(f, 'w').write(t); print('layout tokens:', f)

# 3. Page header component ----------------------------------------------------
add_link('page-header', ['work.html', 'intro.html', 'contact.html', 'case-compound.html'])
html_sub('<section class="csh" aria', '<section class="csh page-header" aria', ['case-compound.html'], expect=1)
html_sub('<h1 id="cs-h">', '<h1 class="page-header-title" id="cs-h">', ['case-compound.html'], expect=1)
html_sub('<section class="ct" aria', '<section class="ct page-header page-header--tall" aria', ['contact.html'], expect=1)
html_sub('<h1 id="ct-h">Tell us about', '<h1 class="page-header-title" id="ct-h">Tell us about', ['contact.html'], expect=1)
html_sub('<p class="sub">We\'ll help', '<p class="sub page-header-lede">We\'ll help', ['contact.html', 'intro.html'], expect=2)
html_sub('<section class="ih" aria', '<section class="ih page-header page-header--center" aria', ['intro.html'], expect=1)
html_sub('<h1 id="ih-h">', '<h1 class="page-header-title" id="ih-h">', ['intro.html'], expect=1)
html_sub('<section class="wkh" aria', '<section class="wkh page-header page-header--center" aria', ['work.html'], expect=1)
html_sub('<h1 id="wh-h">', '<h1 class="page-header-title" id="wh-h">', ['work.html'], expect=1)
html_sub('<p class="sub">Brand, product', '<p class="sub page-header-lede">Brand, product', ['work.html'], expect=1)

T = ('margin', 'font-weight', 'line-height', 'letter-spacing')
L = ('margin', 'font-size', 'line-height', 'color')
css_strip('css/pages/case-study.css', '.csh', 'padding')
css_strip('css/pages/case-study.css', '.csh h1', *T)
css_strip('css/pages/contact.css', '.ct', 'padding')
css_strip('css/pages/contact.css', '.ct h1', *T)
css_strip('css/pages/contact.css', '.ct .sub', *L, 'max-width')
css_strip('css/pages/intro.css', '.ih', 'padding', 'text-align')
css_strip('css/pages/intro.css', '.ih .eb', 'justify-content')
css_strip('css/pages/intro.css', '.ih h1', *T)
css_strip('css/pages/intro.css', '.ih .sub', *L, 'max-width')
css_strip('css/pages/work.css', '.wkh', 'padding', 'text-align')
css_strip('css/pages/work.css', '.wkh .eb', 'justify-content')
css_strip('css/pages/work.css', '.wkh h1', *T)
css_strip('css/pages/work.css', '.wkh .sub', *L)
print('page header applied')
