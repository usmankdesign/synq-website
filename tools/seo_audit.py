"""Search audit of the built site: metadata, canonicals, headings, structured data, links, sitemap, topics, placeholders.

  FAIL  breaks search or misleads crawlers; check.py and CI stop on it
  WARN  weakens a page, or a placeholder is still visible; reported, never blocking

usage: python3 tools/seo_audit.py [site_dir]   (default: dist, the production build)
Standards behind each rule: docs/search-and-content.md
"""
import html, json, os, re, sys
from html.parser import HTMLParser

SITE = 'https://synq.design'
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
PLACEHOLDERS = [                     # copy that must never reach a visitor or an AI answer
    (r'\b[A-Z][a-z]+ Doe\b', 'placeholder person'), (r'Street address', 'placeholder address'),
    (r'\bSeries X\b', 'placeholder stage'), (r'\b00 to 00\b', 'placeholder size'), (r"Add the client's quote", 'placeholder quote'),
    (r'Add a one or two sentence quote', 'placeholder quote'), (r'\bClient name\b', 'placeholder client'),
    (r'\bTeam member\b', 'placeholder team member'), (r'Previously at (Studio|Company|Agency) name', 'placeholder background')]


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.canonical, self.h1, self.ids = '', {}, None, 0, set()
        self.twice = set()
        self.links, self.assets, self.ld, self.text, self._stack, self._ld = [], [], [], [], [], None
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID: self._stack.append(tag)
        if a.get('id'):
            if a['id'] in self.ids: self.twice.add(a['id'])
            self.ids.add(a['id'])
        if tag == 'meta' and (a.get('name') or a.get('property')): self.meta[a.get('name') or a['property']] = a.get('content') or ''
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = a.get('href')
        if tag == 'h1': self.h1 += 1
        if tag == 'a' and a.get('href'): self.links.append(a['href'])
        if tag in ('img', 'script') and a.get('src'): self.assets.append(a['src'])
        if tag == 'script' and a.get('type') == 'application/ld+json': self._ld = ''

    def handle_endtag(self, tag):
        if tag == 'script' and self._ld is not None: self.ld.append(self._ld); self._ld = None
        if tag in self._stack:
            while self._stack.pop() != tag: pass

    def handle_data(self, data):
        if self._ld is not None: self._ld += data
        elif 'title' in self._stack and 'svg' not in self._stack: self.title += data
        elif not {'script', 'style'} & set(self._stack): self.text.append(data)


def walk(node):
    if isinstance(node, dict):
        yield node
        for v in node.values(): yield from walk(v)
    elif isinstance(node, list):
        for v in node: yield from walk(v)


def redirects(root):
    path = os.path.join(root, '_redirects')
    rows = [l.split() for l in open(path) if l.strip() and not l.startswith('#')] if os.path.exists(path) else []
    return {r[0]: r[1] for r in rows if len(r) > 1}


def audit(root, topics):
    fails, warns = [], []
    files = sorted(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/') for d, _, fs in os.walk(root) for f in fs if f.endswith('.html'))
    pages = {f[:-5]: Page(open(os.path.join(root, f), encoding='utf-8').read()) for f in files}
    if not pages: return ['site: no pages found in ' + root], []
    moved = redirects(root)
    url = lambda n: SITE + ('/' if n == 'index' else '/' + n)
    indexable = [n for n, p in pages.items() if 'noindex' not in p.meta.get('robots', '')]

    def resolves(path, page):
        """None when an internal link works, else what is wrong with it."""
        path, _, anchor = path.partition('#')
        path = path.split('?')[0]
        if path in moved: path, _, anchor = moved[path].partition('#')
        name = page if path == '' else ('index' if path == '/' else path.strip('/'))
        if name in pages: return None if not anchor or anchor in pages[name].ids else f'no #{anchor} on /{name}'
        return None if os.path.exists(os.path.join(root, name)) or name.startswith('api/') else 'nothing there'

    seen, titles, descriptions = {}, {}, {}
    defined, used = set(), {}
    for n, p in pages.items():
        for block in p.ld:
            try: data = json.loads(block)
            except ValueError as e: fails.append(f'{n}: invalid JSON-LD ({e})'); continue
            for node in walk(data):
                if '@id' in node and len(node) > 1: defined.add(node['@id'])
                elif '@id' in node: used.setdefault(node['@id'], n)
                for v in node.values():
                    for u in ([v] if isinstance(v, str) else []):
                        if u.startswith(SITE + '/') and not re.search(r'\s', u) and '@id' in node and u == node['@id']: continue
                        if u.startswith(SITE + '/') and not re.search(r'\s', u):
                            bad = resolves(u[len(SITE):], n)
                            if bad: fails.append(f'{n}: JSON-LD points to {u} ({bad})')
        for href in dict.fromkeys(p.links):
            if re.match(r'(https?:|mailto:|tel:)', href): continue
            bad = resolves(href, n)
            if bad: fails.append(f'{n}: broken link {href} ({bad})')
        for src in dict.fromkeys(p.assets):
            if not re.match(r'(https?:|data:)', src) and not os.path.exists(os.path.join(root, src.split('?')[0].lstrip('/'))): fails.append(f'{n}: missing file {src}')
        text = html.unescape(' '.join(p.text))
        for pattern, label in PLACEHOLDERS:
            hits = sorted(set(m.group(0) for m in re.finditer(pattern, text)))
            if hits: warns.append(f'{n}: {label}: {", ".join(hits)}')

    if '404' in pages:                   # it answers at any address, so a relative path would miss
        for src in pages['404'].assets:
            if not re.match(r'(https?:|data:|/)', src): fails.append(f'404: relative path {src}'); break

    for n in indexable:
        p, t, d = pages[n], pages[n].title.strip(), pages[n].meta.get('description', '').strip()
        if not t: fails.append(f'{n}: no title')
        if not d: fails.append(f'{n}: no meta description')
        if p.canonical != url(n): fails.append(f'{n}: canonical is {p.canonical}, expected {url(n)}')
        for i in sorted(p.twice): fails.append(f'{n}: id "{i}" is used more than once')
        if p.h1 != 1: fails.append(f'{n}: {p.h1} h1 elements, expected 1')
        if t in titles: fails.append(f'{n}: same title as {titles[t]}')
        if d and d in descriptions: fails.append(f'{n}: same meta description as {descriptions[d]}')
        titles[t], descriptions[d] = n, n
        if len(t) > 65: warns.append(f'{n}: title is {len(t)} characters (over 65 gets cut)')
        if d and not 70 <= len(d) <= 160: warns.append(f'{n}: meta description is {len(d)} characters (aim for 70 to 160)')
        for k in ('og:title', 'og:description', 'og:image', 'og:url'):
            if not p.meta.get(k): warns.append(f'{n}: no {k}')
        share = p.meta.get('og:image', '')
        if share.startswith(SITE) and not os.path.exists(os.path.join(root, share[len(SITE) + 1:])): fails.append(f'{n}: share picture {share} is missing')
        og = p.meta.get('og:description', '')
        if og and og in seen: warns.append(f'{n}: same og:description as {seen[og]}')
        seen[og] = n
        if not p.ld: warns.append(f'{n}: no structured data')
        if n not in topics and not n.startswith('projects/'): fails.append(f'{n}: not in src/data/search-map.json (give it one primary topic)')
        if n not in ('index', 'privacy', 'terms') and not any(q != n and any(l.split('#')[0].strip('/') == n for l in pages[q].links) for q in indexable):
            warns.append(f'{n}: no other page links to it')

    by_topic = {}
    for n, row in topics.items():
        if n not in pages: fails.append(f'search map: {n} is not a built page')
        key = row['topic'].strip().lower()
        if key in by_topic: fails.append(f'search map: {n} and {by_topic[key]} share the topic "{key}"')
        by_topic[key] = n
    for ref, n in used.items():
        if ref not in defined: fails.append(f'{n}: JSON-LD refers to {ref}, which no page defines')

    sitemap = os.path.join(root, 'sitemap.xml')
    listed = set(re.findall(r'<loc>(.*?)</loc>', open(sitemap).read())) if os.path.exists(sitemap) else set()
    for u in sorted({url(n) for n in indexable} ^ listed): fails.append(f'sitemap: {"lists a page that is not indexable" if u in listed else "is missing"} {u}')
    robots = os.path.join(root, 'robots.txt')
    rules = open(robots).read() if os.path.exists(robots) else ''
    if f'Sitemap: {SITE}/sitemap.xml' not in rules: fails.append('robots.txt: does not name the sitemap')
    if re.search(r'^Disallow:\s*/\s*$', rules, re.M): fails.append('robots.txt: blocks the whole site')
    for u in re.findall(r'\((https://synq\.design[^)]*)\)', open(os.path.join(root, 'llms.txt')).read()) if os.path.exists(os.path.join(root, 'llms.txt')) else []:
        bad = resolves(u[len(SITE):] or '/', 'index')
        if bad: fails.append(f'llms.txt: broken link {u} ({bad})')
    return fails, warns


if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, '../dist')
    topics = json.load(open(os.path.join(here, '../src/data/search-map.json')))['pages']
    fails, warns = audit(root, topics)
    for x in fails: print('FAIL', x)
    for x in warns: print('WARN', x)
    print(f'{len(fails)} problems, {len(warns)} warnings')
    sys.exit(1 if fails else 0)
