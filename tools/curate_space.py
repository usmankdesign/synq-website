"""5.0: fold near-duplicate fluid space pairs into the nearest well-used pair.
Each merge moves one end by at most 4px. Run prune_tokens.py and format_tokens.py after."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
MERGE = {'6-8': '4-8', '8-10': '8-12', '10-12': '10-14', '12-14': '12-16', '12-20': '14-20', '14-16': '12-16',
         '16-20': '14-20', '16-28': '18-28', '16-36': '20-36', '20-44': '24-44', '36-48': '32-48', '36-56': '40-56',
         '44-72': '48-72', '44-80': '48-80'}
for f in glob.glob('css/**/*.css', recursive=True) + glob.glob('templates/*.css'):
    # project-card.css keeps its own gaps: merging them re-wraps card titles at 768px
    if f.endswith(('tokens.css', 'project-card.css')): continue
    s = open(f).read(); t = s
    for a, b in MERGE.items(): t = re.sub(r'--space-%s(?![\w-])' % a, f'--space-{b}', t)
    if t != s: open(f, 'w').write(t); print('merged in', f)
t = open('css/tokens.css').read()   # semantic and component tokens that point at a merged pair
for a, b in MERGE.items(): t = re.sub(r'var\(--space-%s\)' % a, f'var(--space-{b})', t)
open('css/tokens.css', 'w').write(t)
