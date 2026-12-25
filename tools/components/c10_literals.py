"""3.1: tokenise the last literal values in css/: motion distances, glass blur,
optical offsets, headline inline media, comparison table columns.
Rotation angles stay literal: they are icon geometry (a plus turned into a close),
not values on a scale. See design-system/governance/exceptions.md."""
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../..')
sys.path.insert(0, 'tools')
from migrate import add_tokens

add_tokens('3.1 literals', {
    # motion: how far things travel
    '--motion-distance-nudge': '3px', '--motion-distance-sm': '10px', '--motion-distance-md': '14px', '--motion-distance-lg': '24px',
    '--effect-blur-glass': 'blur(10px)',
    '--offset-1': '1px',
    '--space-relative-sm': '.4em',
    '--size-128-170': 'clamp(128px,11vw,170px)',
    # inline media: small images set inside display text. -hero is the homepage headline, -statement the statement paragraph.
    '--inline-media-hero-width': '1.62em', '--inline-media-hero-width-compact': '1.35em', '--inline-media-hero-height': '.74em',
    '--inline-media-hero-gap': '.04em', '--inline-media-hero-offset': '-.04em',
    '--inline-media-statement-width': '1.9em', '--inline-media-statement-height': '.92em',
    '--inline-media-statement-gap': '.08em', '--inline-media-statement-offset': '-.06em',
    '--hero-title-descender': '.06em', '--hero-side-padding-bottom': '.6vw',
    '--quote-mark-height': '.42em',
    '--footer-legal-size': '.75em',
    '--comparison-columns': 'minmax(var(--size-200),1.25fr) repeat(4,minmax(150px,1fr))',
    '--comparison-columns-compact': 'minmax(var(--size-128),1.1fr) repeat(4,minmax(124px,1fr))',
    '--dots-columns': 'repeat(24,var(--size-6))', '--dots-columns-md': 'repeat(16,var(--size-6))', '--dots-columns-sm': 'repeat(10,5px)',
})

def sub(path, pairs):
    s = open(path).read()
    for old, new, n in pairs:
        c = s.count(old)
        if c == 0 and new in s: continue
        assert c == n, f'{path}: expected {n} of {old!r}, found {c}'
        s = s.replace(old, new)
    open(path, 'w').write(s)

N = 'var(--motion-distance-nudge)'
sub('css/components/header.css', [('translateY(14px)', 'translateY(var(--motion-distance-md))', 1)])
sub('css/components/project-card.css', [('translateY(8px)', 'translateY(var(--motion-distance-sm))', 1), ('translateX(2px)', f'translateX({N})', 1)])
sub('css/components/topbar.css', [('translateX(3px)', f'translateX({N})', 1)])
sub('css/motion.css', [('translateY(24px)', 'translateY(var(--motion-distance-lg))', 1)])
sub('css/components/footer.css', [('font-size:.75em', 'font-size:var(--footer-legal-size)', 1)])
sub('css/pages/case-study.css', [('padding-bottom:.4em', 'padding-bottom:var(--space-relative-sm)', 1), ('height:.42em', 'height:var(--quote-mark-height)', 1)])
sub('css/pages/contact.css', [('translateY(8px)', 'translateY(var(--motion-distance-sm))', 1), ('translateY(10px)', 'translateY(var(--motion-distance-sm))', 1)])
sub('css/pages/home.css', [
    ('padding-bottom:.06em', 'padding-bottom:var(--hero-title-descender)', 1),
    ('width:1.62em', 'width:var(--inline-media-hero-width)', 1), ('height:.74em', 'height:var(--inline-media-hero-height)', 1),
    ('margin:0 .04em', 'margin:0 var(--inline-media-hero-gap)', 1), ('vertical-align:-.04em', 'vertical-align:var(--inline-media-hero-offset)', 1),
    ('width:1.35em', 'width:var(--inline-media-hero-width-compact)', 1),
    ('padding-bottom:.6vw', 'padding-bottom:var(--hero-side-padding-bottom)', 1),
    ('blur(8px)', 'var(--effect-blur-glass)', 2), ('blur(10px)', 'var(--effect-blur-glass)', 2),
    ('translateY(3px)', f'translateY({N})', 1),
    ('translateY(-3px)', f'translateY(calc(-1 * {N}))', 1),
    ('translateX(-6px)', 'translateX(calc(-1 * var(--size-6)))', 1), ('translateX(6px)', 'translateX(var(--size-6))', 1),
    ('grid-template-columns:repeat(24,6px)', 'grid-template-columns:var(--dots-columns)', 1),
    ('grid-template-columns:repeat(16,6px)', 'grid-template-columns:var(--dots-columns-md)', 1),
    ('grid-template-columns:repeat(10,5px)', 'grid-template-columns:var(--dots-columns-sm)', 1),
    ('width:1.9em', 'width:var(--inline-media-statement-width)', 1), ('height:.92em', 'height:var(--inline-media-statement-height)', 1),
    ('margin:0 .08em', 'margin:0 var(--inline-media-statement-gap)', 1), ('translateY(-.06em)', 'translateY(var(--inline-media-statement-offset))', 1),
    ('translateY(10px)', 'translateY(var(--motion-distance-sm))', 2),
    ('vertical-align:1px', 'vertical-align:var(--offset-1)', 2),
    ('flex:0 0 clamp(128px,11vw,170px)', 'flex:0 0 var(--size-128-170)', 1),
    ('translateY(8px)', 'translateY(var(--motion-distance-sm))', 1),
    ('translateY(14px)', 'translateY(var(--motion-distance-md))', 1),
    ('translateX(-8px)', 'translateX(calc(-1 * var(--motion-distance-sm)))', 1),
    ('grid-template-columns:minmax(200px,1.25fr) repeat(4,minmax(150px,1fr))', 'grid-template-columns:var(--comparison-columns)', 1),
    ('grid-template-columns:minmax(128px,1.1fr) repeat(4,minmax(124px,1fr))', 'grid-template-columns:var(--comparison-columns-compact)', 1),
    ('width:min(300px,82vw)', 'width:min(var(--size-300),82vw)', 1),
])
print('literals tokenised')
