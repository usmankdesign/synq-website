"""Run the whole design-system check suite against a baseline build.

  1. lint_tokens.py      system rules (no literals, roles not palette, tiers, layers)
  2. snap.py + diff.py   screenshots of every page at 5 widths, compared to the baseline
  3. functional.py       44 behaviour checks
  4. states.py           589 hover and focus states

usage: python3 tools/check.py [baseline_ref]   (default: the latest approved-* tag)
The baseline is checked out to /tmp/basesite and captured to /tmp/base once per ref.
Exit code 0 only when lint passes and functional has 0 mismatches; screenshot and
state differences are reported for review, because an approved change will have some.
"""
import subprocess, sys, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
def run(*a, **k): return subprocess.run(a, text=True, capture_output=True, **k)

ref = sys.argv[1] if len(sys.argv) > 1 else sorted(run('git', 'tag', '-l', 'approved-*').stdout.split(), key=lambda t: [int(x) for x in re.findall(r'\d+', t)])[-1]
print(f'baseline: {ref}')
stamp = '/tmp/basesite/.ref'
if not (os.path.exists(stamp) and open(stamp).read() == ref):
    run('git', 'worktree', 'remove', '--force', '/tmp/basesite')
    r = run('git', 'worktree', 'add', '-f', '/tmp/basesite', ref)
    if r.returncode: sys.exit(r.stderr)
    subprocess.run([sys.executable, 'tools/snap.py', '/tmp/basesite', '/tmp/base'], check=True)
    open(stamp, 'w').write(ref)

ok = True
lint = run(sys.executable, 'tools/lint_tokens.py'); print('lint:', lint.stdout.strip().splitlines()[-1]); ok &= lint.returncode == 0
if lint.returncode: print(lint.stdout)
subprocess.run([sys.executable, 'tools/snap.py', '.', '/tmp/after'], check=True, capture_output=True)
d = run(sys.executable, 'tools/diff.py', '/tmp/base', '/tmp/after'); print('screenshots:', d.stdout.strip().splitlines()[-1])
f = run(sys.executable, 'tools/functional.py', '/tmp/basesite', '.'); fl = f.stdout.strip().splitlines()[-1]; print('functional:', fl); ok &= fl.endswith(' 0')
s = run(sys.executable, 'tools/states.py', '/tmp/basesite', '.'); print('states:', [l for l in s.stdout.splitlines() if l.startswith('checked')][-1])
print('PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
