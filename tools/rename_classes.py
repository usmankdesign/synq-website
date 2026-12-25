# HISTORICAL: ran once during the 5.0 migration, against the static pages that src/ replaced.
"""5.0: rename the legacy shorthand classes to one convention (block, block-element,
block--modifier, is-state) across HTML, CSS, JS and templates.

A rename is global (the class means one thing everywhere) or scoped: it applies only on
an element that has, or sits inside an element that has, one of the scope classes (or
the scope tag). In CSS a scoped rename applies when a scope class appears earlier in the
same selector or in the same compound, or anywhere in the component's own stylesheet.
usage: python3 tools/rename_classes.py [--dry]"""
import re, glob, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

GLOBAL = {
    'wrap': 'container', 'skip': 'skip-link', 'sr': 'sr-only', 'rv': 'reveal', 'cv': 'reveal-clip',
    'btn': 'button', 'dot': 'status-dot', 'eb': 'eyebrow', 'h2': 'section-title', 'k': 'card--highlight',
    'tb': 'topbar', 'hdr': 'site-header', 'nav': 'site-nav', 'ind': 'site-nav-indicator', 'mb': 'menu-button',
    'mnav': 'mobile-nav', 'av2': 'availability',
    'wl': 'project-list', 'wc': 'project-card',
    'mq': 'trust-marquee',
    'floc': 'footer-locations', 'loc': 'location-card', 'fbig': 'footer-statement', 'fai': 'footer-ask-ai',
    'fsr': 'footer-nav-services', 'fln': 'footer-nav-links', 'flogo': 'footer-logo', 'ftop': 'footer-top',
    'fbr': 'footer-bottom-end', 'fso': 'footer-social', 'clp': 'footer-rating', 'crow': 'footer-rating-row',
    'cl1': 'footer-rating-logo', 'cst': 'footer-rating-stars', 'cl2': 'footer-rating-score', 'cl3': 'footer-rating-link',
    # states
    'on': 'is-active', 'open': 'is-open', 'sc': 'is-scrolled', 'hide': 'is-hidden', 'has': 'is-hovered',
}
# (scope classes or tags, old, new, owning stylesheet)
SCOPED = [
    ({'btn'}, 'ink', 'button--primary', 'button'), ({'btn'}, 'wh', 'button--inverse', 'button'), ({'btn'}, 'sm', 'button--sm', 'button'),
    ({'eb'}, 'dk', 'eyebrow--inverse', 'eyebrow'), ({'eb'}, 'full', 'eyebrow--full', 'eyebrow'),
    ({'tb'}, 'tt', 'topbar-text', 'topbar'), ({'tb'}, 'tl', 'topbar-label', 'topbar'), ({'tb'}, 'ts', 'topbar-label-short', 'topbar'),
    ({'hdr'}, 'logo', 'site-header-logo', 'header'), ({'hdr'}, 'r', 'site-header-actions', 'header'),
    ({'mnav'}, 'ml', 'mobile-nav-links', 'header'), ({'mnav'}, 'l', 'mobile-nav-link', 'header'),
    ({'mnav'}, 'mf', 'mobile-nav-footer', 'header'), ({'mnav'}, 'me', 'mobile-nav-email', 'header'),
    ({'wc'}, 'stretch', 'project-card-link', 'project-card'), ({'wc'}, 'im', 'project-card-media', 'project-card'),
    ({'wc'}, 'ph', 'project-card-image', 'project-card'), ({'wc'}, 'lg', 'project-card-logo', 'project-card'),
    ({'wc'}, 'bd', 'project-card-body', 'project-card'), ({'wc'}, 'mt', 'project-card-meta', 'project-card'),
    ({'wc'}, 'tt', 'project-card-title', 'project-card'), ({'wc'}, 'go', 'project-card-action', 'project-card'),
    ({'wc'}, 'rs', 'project-card-result', 'project-card'), ({'wc'}, 'wt2', 'project-card-wordmark', 'project-card'),
    ({'wc'}, 'out', 'is-filtered-out', 'project-card'),
    ({'trust', 'mq'}, 't', 'trust-label', 'trust'), ({'trust', 'mq'}, 'lg', 'trust-logo', 'trust'), ({'trust', 'mq'}, 'wt', 'trust-wordmark', 'trust'),
    ({'cta'}, 'row', 'cta-row', 'cta'), ({'cta'}, 'btns', 'cta-actions', 'cta'),
    ({'footer'}, 'fg', 'footer-grid', 'footer'), ({'footer'}, 'fl', 'footer-brand', 'footer'), ({'footer'}, 'fr', 'footer-nav', 'footer'),
    ({'footer'}, 'fb', 'footer-bottom', 'footer'), ({'footer'}, 'fl2', 'location-card-flag', 'footer'),
    ({'footer'}, 'lh', 'location-card-head', 'footer'), ({'footer'}, 'lc', 'location-card-city', 'footer'),
    ({'footer'}, 'tm', 'location-card-time', 'footer'), ({'footer'}, 'lf', 'location-card-foot', 'footer'),
    ({'footer'}, 'ls', 'location-card-status', 'footer'), ({'footer'}, 'nm', 'location-card-name', 'footer'),
    ({'rv', 'cv'}, 'in', 'is-visible', 'motion'),
]
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

def rename_class(c, context, own_file=None):
    """context: set of classes/tags on the element and its ancestors (original names)."""
    for scope, old, new, owner in SCOPED:
        if c == old and (scope & context or own_file == owner):
            return new
    return GLOBAL.get(c, c)

# ---------------------------------------------------------------- HTML
TAG = re.compile(r'<!--.*?-->|<(script|style)\b[^>]*>.*?</\1>|<(/?)([a-zA-Z][\w-]*)([^>]*?)(/?)>', re.S)
def html(text):
    out, pos, stack = [], 0, []
    for m in TAG.finditer(text):
        out.append(text[pos:m.start()]); pos = m.end(); s = m.group(0)
        if m.group(3) is None:                      # comment, script, style
            out.append(s); continue
        closing, tag, attrs, selfclose = m.group(2), m.group(3).lower(), m.group(4), m.group(5)
        if closing:
            while stack and stack[-1][0] != tag: stack.pop()
            if stack: stack.pop()
            out.append(s); continue
        cm = re.search(r'\bclass="([^"]*)"', attrs)
        own = set(cm.group(1).split()) if cm else set()
        ctx = set().union(*[x[1] for x in stack]) | own | {tag}
        if cm:
            new = ' '.join(rename_class(c, ctx) for c in cm.group(1).split())
            s = s[:m.start(4) - m.start()] + attrs[:cm.start(1)] + new + attrs[cm.end(1):] + s[m.end(4) - m.start():]
        out.append(s)
        if tag not in VOID and not selfclose:
            stack.append((tag, own | {tag}))
    out.append(text[pos:])
    return ''.join(out)

# ---------------------------------------------------------------- CSS selectors
def selector(sel, own_file=None):
    parts = re.split(r'(\s*[>+~]\s*|\s+|,)', sel)   # keep combinators and commas
    ctx, out = set(), []
    for p in parts:
        if p == ',':
            ctx = set(); out.append(p); continue
        if re.fullmatch(r'\s*[>+~]?\s*', p or ''):
            out.append(p); continue
        compound = set(re.findall(r'\.([\w-]+)', p)) | set(re.findall(r'^([a-z][\w-]*)', p))
        here = ctx | compound
        out.append(re.sub(r'\.([\w-]+)', lambda m: '.' + rename_class(m.group(1), here, own_file), p))
        ctx |= compound
    return ''.join(out)

def css(text, own_file=None):
    def fix(m):
        sel = m.group(1)
        if sel.strip().startswith('@') or not '.' in sel: return m.group(0)
        return selector(sel, own_file) + '{'
    # selectors are the text before { that is not inside a declaration block
    return re.sub(r'((?:^|(?<=[{};]))[^{};@]+)\{', fix, text)

# ---------------------------------------------------------------- JS
def js(text):
    text = re.sub(r"(classList\.(?:add|remove|toggle|contains)\(\s*)(['\"])([\w-]+)\2",
                  lambda m: m.group(1) + m.group(2) + {'in': 'is-visible', 'out': 'is-filtered-out'}.get(m.group(3), GLOBAL.get(m.group(3), m.group(3))) + m.group(2), text)
    text = re.sub(r"((?:querySelector(?:All)?|closest|matches)\(\s*)(['\"`])(.*?)\2",
                  lambda m: m.group(1) + m.group(2) + selector(m.group(3)) + m.group(2), text)
    return text

if __name__ == '__main__':
    dry = '--dry' in sys.argv
    files = glob.glob('*.html') + glob.glob('templates/*.html')
    for f in files:
        s = open(f).read(); t = html(s)
        if t != s and not dry: open(f, 'w').write(t)
        print('html', f, sum(a != b for a, b in zip(s.split('class="'), t.split('class="'))))
    for f in glob.glob('css/**/*.css', recursive=True) + glob.glob('templates/*.css'):
        if f.endswith('tokens.css'): continue
        own = os.path.basename(f)[:-4]
        s = open(f).read(); t = css(s, own)
        if t != s and not dry: open(f, 'w').write(t)
        print('css ', f, 'changed' if t != s else '-')
    for f in glob.glob('js/**/*.js', recursive=True):
        s = open(f).read(); t = js(s)
        if t != s and not dry: open(f, 'w').write(t)
        print('js  ', f, 'changed' if t != s else '-')
