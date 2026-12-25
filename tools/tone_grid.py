"""7.0: put every neutral on the tone grid.

Tone is CIE L* (0 black, 100 white): the lightness Material's HCT uses, and the one contrast
follows. Neutral tones sit on a grid of 5, with half steps (2.5) above 90 and below 10, the way
spacing sits on 4px with 2px steps below 16. A tint is named by the tone it renders:
  ink-NNN    transparent black that renders tone NNN/10 on white  (ink-450 = tone 45)
  chalk-NNN  transparent white that renders tone NNN/10 on black  (chalk-550 = tone 55)
  gray-NNN   opaque grey at tone NNN/10                            (gray-925 = tone 92.5)
Contrast follows from tone distance: 55 or more passes WCAG AA for text (4.5:1), 40 or more
for large text and UI (3:1). Mist (#F4F4F4) is a brand colour and stays exact. Glass (the header)
and yellow tints are translucency, on a 10% opacity grid.
Run once; then prune_tokens.py, format_tokens.py, foundation_docs.py, token_reference.py."""
import re, glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')

def lin(c):
    c /= 255; return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def v_for_tone(t):
    y = ((t + 16) / 116) ** 3 if t > 8 else t / 903.3
    return 255 * (12.92 * y if y <= .0031308 else 1.055 * y ** (1 / 2.4) - .055)
def ink(t): return f'rgba(0,0,0,{1 - v_for_tone(t) / 255:.3f})'.replace('0.', '.', 1)
def chalk(t): return f'rgba(255,255,255,{v_for_tone(t) / 255:.3f})'.replace(',0.', ',.')
def gray(t): v = round(v_for_tone(t)); return '#%02x%02x%02x' % (v, v, v)

NEW = {  # new primitive -> value
    '--color-ink-975': ink(97.5), '--color-ink-950': ink(95), '--color-ink-900': ink(90), '--color-ink-800': ink(80),
    '--color-ink-750': ink(75), '--color-ink-450': ink(45), '--color-ink-350': ink(35), '--color-ink-100': ink(10),
    '--color-chalk-075': chalk(7.5), '--color-chalk-150': chalk(15), '--color-chalk-400': chalk(40),
    '--color-chalk-550': chalk(55), '--color-chalk-750': chalk(75),
    '--color-mist': '#F4F4F4', '--color-gray-925': gray(92.5), '--color-gray-050': gray(5),
    '--color-glass-80': 'rgba(255,255,255,.8)', '--color-glass-90': 'rgba(255,255,255,.9)',
    '--color-yellow-a20': 'rgba(255,235,105,.2)', '--color-yellow-a60': 'rgba(255,235,105,.6)', '--color-yellow-a70': 'rgba(255,235,105,.7)',
}
OLD = {  # old primitive -> new primitive
    'black-a030': 'ink-975', 'black-a060': 'ink-950', 'black-a120': 'ink-900', 'black-a200': 'ink-800', 'black-a300': 'ink-750',
    'black-a550': 'ink-450', 'black-a700': 'ink-350', 'black-a900': 'ink-100',
    'white-a080': 'chalk-075', 'white-a150': 'chalk-150', 'white-a350': 'chalk-400', 'white-a500': 'chalk-550', 'white-a700': 'chalk-750',
    'white-a800': 'glass-80', 'white-a900': 'glass-90',
    'gray-50': 'mist', 'gray-100': 'gray-925', 'gray-950': 'gray-050',
    'yellow-300-a200': 'yellow-a20', 'yellow-300-a550': 'yellow-a60', 'yellow-300-a700': 'yellow-a70',
}
def rewrite(s):
    for o, n in OLD.items():
        s = re.sub(r'--color-%s(?![\w-])' % re.escape(o), f'--color-{n}', s)
    return s

if __name__ == '__main__':
    t = open('css/tokens.css').read()
    for o in OLD:                                  # drop old definitions
        t = re.sub(r'\n\s*--color-%s:[^;]+;' % re.escape(o), '', t)
    t = rewrite(t)
    block = ''.join(f'\n  {k}:{v};' for k, v in NEW.items())
    t = re.sub(r'(\n\s*--color-black:[^;]+;)', lambda m: m.group(1) + block, t, count=1)
    open('css/tokens.css', 'w').write(t)
    for f in glob.glob('css/**/*.css', recursive=True) + glob.glob('templates/*') + glob.glob('src/**/*.astro', recursive=True):
        if f.endswith('tokens.css'): continue
        s = open(f).read(); r = rewrite(s)
        if r != s: open(f, 'w').write(r); print('renamed in', f)
    for k, v in NEW.items(): print(f'{k:22} {v}')
