"""3.1: route every raw palette colour in pages and components through a named role.
Adds colour roles (icon, placeholder, media, code, glass, ornament, indicator) and
effect tokens (edge-fade masks, image scrims, hatch, CTA mask and scrim)."""
import re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')

SEMANTIC = """
  /* Colour: icons, placeholders, media */
  --color-icon-primary:var(--color-black);
  --color-surface-placeholder:var(--color-gray-200);
  --color-surface-media:var(--color-gray-950);
  --color-surface-code:var(--color-gray-975);
  --color-surface-glass:var(--color-white-a150);
  --color-surface-glass-strong:var(--color-white-a200);
  --color-surface-hover-subtle:var(--color-black-a025);
  --color-surface-translucent-hover:var(--color-white-a600);
  --color-text-code-string:var(--color-yellow-300-a700);
  --color-border-inverse-strong:var(--color-white-a400);

  /* Colour: ornaments and indicators (dots, separators, rules, hatching) */
  --color-ornament-subtle:var(--color-black-a100);
  --color-ornament:var(--color-black-a150);
  --color-ornament-strong:var(--color-black-a200);
  --color-ornament-separator:var(--color-black-a300);
  --color-ornament-inverse:var(--color-white-a350);

  /* Effects: masks, scrims, textures */
  --color-mask-opaque:var(--color-black);
  --effect-mask-edge-fade:linear-gradient(90deg,transparent,var(--color-mask-opaque) 8%,var(--color-mask-opaque) 92%,transparent);
  --effect-mask-edge-fade-sm:linear-gradient(90deg,transparent,var(--color-mask-opaque) 4%,var(--color-mask-opaque) 96%,transparent);
  --effect-scrim-bottom-sm:linear-gradient(180deg,var(--color-black-a000) 55%,var(--color-black-a450));
  --effect-scrim-bottom:linear-gradient(180deg,transparent 50%,var(--color-black-a550));
  --effect-scrim-bottom-lg:linear-gradient(180deg,transparent 45%,var(--color-black-a700));
  --effect-hatch:repeating-linear-gradient(-45deg,var(--color-ornament) 0 var(--size-2),transparent var(--size-2) 7px);
"""
COMPONENT = """
  --cta-image-mask:linear-gradient(180deg,var(--color-black) 0%,var(--color-black) 48%,var(--color-black-a550) 72%,var(--color-black-a150) 88%,transparent 100%);
  --cta-scrim:linear-gradient(180deg,var(--color-black-a250) 0%,var(--color-black-a300) 30%,var(--color-black-a500) 52%,var(--color-black-a700) 68%,var(--color-black-a900) 82%,var(--color-black) 96%);
"""

def sub(path, pairs):
    s = open(path).read()
    for old, new, n in pairs:
        c = s.count(old)
        if c == 0 and new in s: continue  # already applied
        assert c == n, f'{path}: expected {n} of {old!r}, found {c}'
        s = s.replace(old, new)
    open(path, 'w').write(s)

t = open('css/tokens.css').read()
if '--color-icon-primary' not in t:
    t = t.replace('  /* Colour: accent and focus */', SEMANTIC.lstrip('\n') + '\n  /* Colour: accent and focus */', 1)
    t = t.replace('  --footer-bg:', COMPONENT.strip('\n') + '\n  --footer-bg:', 1)
    open('css/tokens.css', 'w').write(t)

B = 'var(--color-black)'
sub('css/components/trust.css', [
    (f'linear-gradient(90deg,transparent,{B} 8%,{B} 92%,transparent)', 'var(--effect-mask-edge-fade)', 2)])
sub('css/pages/home.css', [
    (f'linear-gradient(90deg,transparent,{B} 4%,{B} 96%,transparent)', 'var(--effect-mask-edge-fade-sm)', 2),
    ('linear-gradient(180deg,var(--color-black-a000) 55%,var(--color-black-a450))', 'var(--effect-scrim-bottom-sm)', 1),
    ('linear-gradient(180deg,transparent 50%,var(--color-black-a550))', 'var(--effect-scrim-bottom)', 1),
    ('linear-gradient(180deg,transparent 45%,var(--color-black-a700))', 'var(--effect-scrim-bottom-lg)', 1),
    ('repeating-linear-gradient(-45deg,var(--color-black-a150) 0 2px,transparent 2px 7px)', 'var(--effect-hatch)', 1),
    ('background:var(--color-white-a150);-webkit-backdrop', 'background:var(--color-surface-glass);-webkit-backdrop', 1),
    ('background:var(--color-white-a200);-webkit-backdrop', 'background:var(--color-surface-glass-strong);-webkit-backdrop', 1),
    ('background:var(--color-white-a350)', 'background:var(--color-ornament-inverse)', 1),
    ('background:var(--color-black-a100)', 'background:var(--color-ornament-subtle)', 1),
    ('stroke:var(--color-black)', 'stroke:var(--color-icon-primary)', 1),
    ('background:var(--color-gray-950)', 'background:var(--color-surface-media)', 4),
    ('background:var(--color-gray-300)', 'background:var(--color-surface-placeholder)', 1),
    ('background:var(--color-gray-975)', 'background:var(--color-surface-code)', 1),
    ('color:var(--color-yellow-300-a700)', 'color:var(--color-text-code-string)', 1),
    ('background:var(--color-black-a025)', 'background:var(--color-surface-hover-subtle)', 1),
])
sub('css/components/cta.css', [
    ('linear-gradient(180deg,var(--color-black) 0%,var(--color-black) 48%,var(--color-black-a550) 72%,var(--color-black-a150) 88%,transparent 100%)', 'var(--cta-image-mask)', 2),
    ('linear-gradient(180deg,var(--color-black-a250) 0%,var(--color-black-a300) 30%,var(--color-black-a500) 52%,var(--color-black-a700) 68%,var(--color-black-a900) 82%,var(--color-black) 96%)', 'var(--cta-scrim)', 1),
    ('border-color:var(--color-white-a400)', 'border-color:var(--color-border-inverse-strong)', 1),
])
sub('css/components/choice.css', [
    ('background:var(--color-black-a200)', 'background:var(--color-ornament-strong)', 1),
    ('background:var(--color-white-a600)', 'background:var(--color-surface-translucent-hover)', 1)])
sub('css/components/footer.css', [('background:var(--color-white-a350)', 'background:var(--color-ornament-inverse)', 1)])
sub('css/components/project-card.css', [('background:var(--color-gray-250)', 'background:var(--color-surface-placeholder)', 1)])
sub('css/pages/contact.css', [
    ('background:var(--color-black-a200)', 'background:var(--color-ornament-strong)', 1),
    ('fill:var(--color-black)', 'fill:var(--color-icon-primary)', 1)])
sub('css/pages/case-study.css', [
    ('color:var(--color-black-a250)', 'color:var(--color-ornament-separator)', 1),
    ('background:var(--color-black-a300)', 'background:var(--color-ornament-separator)', 1),
    ('background:var(--color-black-a150)', 'background:var(--color-ornament)', 1),
    ('background:var(--color-gray-200)', 'background:var(--color-surface-placeholder)', 3)])
print('colour roles applied')
