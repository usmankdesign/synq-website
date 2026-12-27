"""Run the whole design-system check suite against a baseline build.

  1. lint_tokens.py      system rules (no literals, roles not palette, tiers, layers)
  2. astro build         the site from src/ into dist/
  3. snap.py + diff.py   screenshots of every page at 5 widths, compared with the baseline
  4. dom_compare.py      the DOM the browser builds, compared with the baseline
  5. functional.py       44 behaviour checks
  6. states.py           589 hover and focus states
  7. a11y.py             axe (WCAG 2.2 AA) and focus checks
  8. rhythm.py           the rendered gap between every eyebrow and its heading, and the eyebrow's size
  9. consistency.py      siblings, text columns, pictures in cards, section heads, gaps and edges match on every page
 10. seo_audit.py        metadata, structured data, links, sitemap and topics (warnings never block)

usage: python3 tools/check.py [baseline_ref]   (default: the latest approved-* tag)
The baseline is checked out to /tmp/basesite (built too when it is an Astro project) and
captured to /tmp/base once per ref. Exit 0 only when lint and accessibility pass and
behaviour is unchanged; screenshot, DOM and state differences are reported for review,
because an approved change will have some.
"""
import subprocess, sys, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
def run(*a, **k): return subprocess.run(a, text=True, capture_output=True, **k)
def build(root):
    if os.path.exists(f'{root}/astro.config.mjs'):
        if not os.path.exists(f'{root}/node_modules'): os.symlink(os.path.abspath('node_modules'), f'{root}/node_modules')
        r = run('npx', 'astro', 'build', cwd=root)
        if r.returncode: sys.exit(r.stdout + r.stderr)
        return f'{root}/dist'
    return root

tags = sorted(run('git', 'tag', '-l', 'approved-*').stdout.split(), key=lambda t: [int(x) for x in re.findall(r'\d+', t)])
ref = sys.argv[1] if len(sys.argv) > 1 else (tags[-1] if tags else None)
if ref is None and os.path.exists('design-system/governance/approved-baseline'):
    # tags are not always available (CI clones, pushes that drop tags): the approved commit is recorded in the repo
    rows = [l.split() for l in open('design-system/governance/approved-baseline') if l.strip() and not l.startswith('#')]
    if rows: ref = rows[-1][1]
if ref is None:
    # no approved baseline in this clone (tags not pushed): run the checks that need none
    print('baseline: none (no approved-* tag); comparison skipped')
    l = run(sys.executable, 'tools/lint_tokens.py'); print('lint:', l.stdout.strip().splitlines()[-1])
    site = build('.'); print('build: dist/')
    a = run(sys.executable, 'tools/a11y.py', site); print('accessibility:', a.stdout.strip().splitlines()[-1])
    cs = run(sys.executable, 'tools/consistency.py', site); print('consistency:', cs.stdout.strip().splitlines()[-1])
    y = run(sys.executable, 'tools/rhythm.py', site); print('rhythm:', y.stdout.strip().splitlines()[-1])
    q = run(sys.executable, 'tools/seo_audit.py', site); print('search:', q.stdout.strip().splitlines()[-1])
    ok = l.returncode == 0 and cs.returncode == 0 and y.returncode == 0 and a.returncode == 0 and q.returncode == 0
    print('PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
print(f'baseline: {ref}')
stamp = '/tmp/basesite/.ref'
if not (os.path.exists(stamp) and open(stamp).read() == ref):
    run('git', 'worktree', 'remove', '--force', '/tmp/basesite')
    r = run('git', 'worktree', 'add', '-f', '/tmp/basesite', ref)
    if r.returncode: sys.exit(r.stderr)
    base = build('/tmp/basesite')
    subprocess.run([sys.executable, 'tools/snap.py', base, '/tmp/base'], check=True, capture_output=True)
    open(stamp, 'w').write(ref); open('/tmp/basesite/.site', 'w').write(base)
base = open('/tmp/basesite/.site').read()

ok = True
lint = run(sys.executable, 'tools/lint_tokens.py'); print('lint:', lint.stdout.strip().splitlines()[-1]); ok &= lint.returncode == 0
if lint.returncode: print(lint.stdout)
site = build('.'); print('build: dist/')
subprocess.run([sys.executable, 'tools/snap.py', site, '/tmp/after'], check=True, capture_output=True)
d = run(sys.executable, 'tools/diff.py', '/tmp/base', '/tmp/after'); print('screenshots:', d.stdout.strip().splitlines()[-1])
dc = run(sys.executable, 'tools/dom_compare.py', base, site); print('dom:', ' '.join(l.split()[0] + ':' + l.split()[1] for l in dc.stdout.splitlines() if l[:4] in ('SAME', 'DIFF')))
f = run(sys.executable, 'tools/functional.py', base, site); fl = f.stdout.strip().splitlines()[-1]; print('functional:', fl); ok &= fl.endswith(' 0')
s = run(sys.executable, 'tools/states.py', base, site); print('states:', [l for l in s.stdout.splitlines() if l.startswith('checked')][-1])
a = run(sys.executable, 'tools/a11y.py', site); print('accessibility:', a.stdout.strip().splitlines()[-1]); ok &= a.returncode == 0
if a.returncode: print(a.stdout)
t = run('npx', 'tsc', '--noEmit', '-p', 'tsconfig.json'); print('types:', 'clean' if t.returncode == 0 else 'errors'); ok &= t.returncode == 0
if t.returncode: print(t.stdout[-3000:])
cs = run(sys.executable, 'tools/consistency.py', site); print('consistency:', cs.stdout.strip().splitlines()[-1]); ok &= cs.returncode == 0
if cs.returncode: print(cs.stdout[-4000:])
y = run(sys.executable, 'tools/rhythm.py', site); print('rhythm:', y.stdout.strip().splitlines()[-1]); ok &= y.returncode == 0
if y.returncode: print(y.stdout[-3000:])
sw = run(sys.executable, 'tools/sweep.py', site, '20'); print('responsive:', sw.stdout.strip().splitlines()[-1]); ok &= sw.returncode == 0
if sw.returncode: print(sw.stdout[-3000:])
pf = run(sys.executable, 'tools/perf.py', site); print('performance:', pf.stdout.strip().splitlines()[-1]); ok &= pf.returncode == 0
if pf.returncode: print(pf.stdout[-3000:])
q = run(sys.executable, 'tools/seo_audit.py', site); print('search:', q.stdout.strip().splitlines()[-1]); ok &= q.returncode == 0
if q.returncode: print(q.stdout[-3000:])
print('PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
