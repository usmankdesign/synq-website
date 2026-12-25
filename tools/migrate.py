"""Helpers for moving page markup and CSS onto shared components."""
import re, os, sys, glob
sys.path.insert(0, os.path.dirname(__file__)); import cssmodel
ROOT = os.path.dirname(os.path.abspath(__file__)) + '/..'
os.chdir(ROOT)
PAGES = ['index.html', 'intro.html', 'contact.html', 'work.html', 'case-compound.html']

def _walk(items, fn, mq=''):
    out = []
    for it in items:
        if it[0] == 'at':
            if it[1].startswith('@keyframes'): out.append(it); continue
            sub = _walk(it[2], fn, it[1])
            if sub: out.append(('at', it[1], sub))
        else:
            r = fn(mq, it[1], it[2])
            if r is None: continue
            out.append(('rule', r[0], r[1]))
    return out

def css_drop(f, *selectors, mq=None):
    """Remove rules whose selector is exactly one of selectors (optionally only inside media mq)."""
    n = [0]
    def fn(m, sel, body):
        if sel in selectors and (mq is None or m == mq): n[0] += 1; return None
        return (sel, body)
    src = open(f).read(); out = cssmodel.text(_walk(cssmodel.parse(src), fn)); open(f, 'w').write(out)
    return n[0]

def css_strip(f, selector, *props):
    """Remove the named declarations from every rule with this exact selector; drop the rule if empty."""
    n = [0]
    def fn(m, sel, body):
        if sel != selector: return (sel, body)
        decls = [d for d in re.split(r';(?![^()]*\))', body) if d.strip()]
        keep = [d for d in decls if d.split(':', 1)[0].strip() not in props]
        n[0] += len(decls) - len(keep)
        return (sel, ';'.join(keep)) if keep else None
    src = open(f).read(); out = cssmodel.text(_walk(cssmodel.parse(src), fn)); open(f, 'w').write(out)
    return n[0]

def css_rename(f, old, new):
    """Rename a selector (exact match) in place."""
    n = [0]
    def fn(m, sel, body):
        if sel == old: n[0] += 1; return (new, body)
        return (sel, body)
    src = open(f).read(); out = cssmodel.text(_walk(cssmodel.parse(src), fn)); open(f, 'w').write(out)
    return n[0]

def html_sub(pattern, repl, files=PAGES, regex=False, expect=None):
    total = 0
    for f in files:
        s = open(f).read()
        if regex: s2, k = re.subn(pattern, repl, s)
        else: k = s.count(pattern); s2 = s.replace(pattern, repl)
        if k: open(f, 'w').write(s2); total += k
    if expect is not None and total != expect: raise SystemExit(f'html_sub {pattern!r}: expected {expect}, replaced {total}')
    return total

def add_link(component, pages, before='css/pages/'):
    """Insert <link> for css/components/<component>.css on the given pages, before the page stylesheet."""
    tag = f'<link rel="stylesheet" href="css/components/{component}.css">'
    for p in pages:
        s = open(p).read()
        if tag in s: continue
        i = s.index(f'<link rel="stylesheet" href="{before}')
        s = s[:i] + tag + '\n' + s[i:]
        open(p, 'w').write(s)

def add_tokens(block_title, tokens):
    t = open('css/tokens.css').read()
    defined = set(re.findall(r'(--[a-z0-9-]+):', t))
    add = ''.join(f'\n  {k}:{v};' for k, v in tokens.items() if k not in defined)
    t = t.replace('  color-scheme:light;', '  color-scheme:light;' + add, 1)
    open('css/tokens.css', 'w').write(t)
