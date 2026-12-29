"""Run the whole design-system check suite against a baseline build.

  1. lint_tokens.py      system rules (no literals, roles not palette, tiers, layers)
  2. astro build         the site from src/ into dist/
  3. snap.py + diff.py   screenshots of every page at 5 widths, compared with the baseline
  4. dom_compare.py      the DOM the browser builds, compared with the baseline
  5. functional.py       45 behaviour checks
  6. states.py           589 hover and focus states
  7. a11y.py             axe (WCAG 2.2 AA) and focus checks
  8. rhythm.py           the rendered gap between every eyebrow and its heading, and the eyebrow's size
  9. consistency.py      siblings, text columns, pictures in cards, section heads, gaps and edges match on every page
 10. seo_audit.py        metadata, structured data, links, sitemap and topics (warnings never block)

usage: python3 tools/check.py [baseline_ref] [--part=NAME]   (default: the latest approved-* tag, every part)
  parts: static (lint, types, search) · layout (accessibility, consistency, rhythm) · responsive ·
         visual (screenshots, DOM) · behaviour (functional) · states · speed (performance)
  responsive and speed can be split by page: --part=speed --shard=1/3
  Together the parts are the whole suite; CI runs each on its own machine at the same time.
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
args = [a for a in sys.argv[1:] if not a.startswith('--')]
PARTS = ['static', 'layout', 'responsive', 'visual', 'behaviour', 'states', 'speed']
shard = [a for a in sys.argv[1:] if a.startswith('--shard=')]
part = next((a.split('=', 1)[1] for a in sys.argv[1:] if a.startswith('--part=')), None)
if part and part not in PARTS: sys.exit(f'unknown part: {part} (one of {", ".join(PARTS)})')
on = lambda name: part in (None, name)
ref = args[0] if args else (tags[-1] if tags else None)
if ref is None and os.path.exists('design-system/governance/approved-baseline'):
    # tags are not always available (CI clones, pushes that drop tags): the approved commit is recorded in the repo
    rows = [l.split() for l in open('design-system/governance/approved-baseline') if l.strip() and not l.startswith('#')]
    if rows: ref = rows[-1][1]
needs_base = on('visual') or on('behaviour') or on('states')
snap = lambda src, out: subprocess.Popen([sys.executable, 'tools/snap.py', src, out], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
base_shots = None
base = None
if needs_base and ref is None:
    print('baseline: none (no approved-* tag and no approved-baseline row); comparison skipped')
elif needs_base:
    print(f'baseline: {ref}')
    built, shots = '/tmp/basesite/.ref', '/tmp/base/.ref'
    if not (os.path.exists(built) and open(built).read() == ref):
        run('git', 'worktree', 'remove', '--force', '/tmp/basesite')
        r = run('git', 'worktree', 'add', '-f', '/tmp/basesite', ref)
        if r.returncode: sys.exit(r.stderr)
        open('/tmp/basesite/.site', 'w').write(build('/tmp/basesite'))
        open(built, 'w').write(ref)
    base = open('/tmp/basesite/.site').read()
    if on('visual') and not (os.path.exists(shots) and open(shots).read() == ref):
        base_shots = snap(base, '/tmp/base')     # runs while the site builds and its own pictures are taken

ok = True
def gate(name, *cmd, tail=3000):
    """Run a check that must pass; print its last line, and its output when it fails."""
    global ok
    r = run(*cmd); out = (r.stdout.strip() or r.stderr.strip()).splitlines()
    print(f'{name}:', out[-1] if out else 'clean' if r.returncode == 0 else 'failed', flush=True)
    if r.returncode: ok = False; print((r.stdout + r.stderr)[-tail:], flush=True)
tool = lambda name, *a: (sys.executable, f'tools/{name}.py', *a)

if on('static'):
    gate('lint', *tool('lint_tokens'))
    gate('types', 'npx', 'tsc', '--noEmit', '-p', 'tsconfig.json')
site = build('.'); print('build: dist/', flush=True)
if on('static'):
    gate('search', *tool('seo_audit', site))
if on('visual') and base:
    for p in (snap(site, '/tmp/after'), base_shots):
        if p and (err := p.communicate()[1]) and p.returncode: sys.exit(err)
    if base_shots: open(shots, 'w').write(ref)
    d = run(*tool('diff', '/tmp/base', '/tmp/after')); print('screenshots:', d.stdout.strip().splitlines()[-1], flush=True)
    dc = run(*tool('dom_compare', base, site)); print('dom:', ' '.join(l.split()[0] + ':' + l.split()[1] for l in dc.stdout.splitlines() if l[:4] in ('SAME', 'DIFF')), flush=True)
if on('behaviour') and base:
    f = run(*tool('functional', base, site)); fl = (f.stdout.strip().splitlines() or ['no result'])[-1]; print('functional:', fl, flush=True)
    if not fl.endswith(' 0'): ok = False; print((f.stdout + f.stderr)[-3000:])
if on('states') and base:
    s = run(*tool('states', base, site)); print('states:', ([l for l in s.stdout.splitlines() if l.startswith('checked')] or ['no result'])[-1], flush=True)
if on('layout'):
    gate('accessibility', *tool('a11y', site))
    gate('consistency', *tool('consistency', site), tail=4000)
    gate('rhythm', *tool('rhythm', site))
if on('responsive'):
    gate('responsive', *tool('sweep', site, '20', *shard))
if on('speed'):
    gate('performance', *tool('perf', site, *shard))
print('PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
