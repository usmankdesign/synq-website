"""Step 4: semantic + component token layer. Aliases resolve to the same primitives, so the
computed styles are unchanged; the CSS now names intent (section spacing, button height...)."""
import re,os,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
SEM_TYPE='''
  /* Typography roles */
  --text-display-size:var(--font-size-40-116);          /* home hero h1 */
  --text-heading-1-size:var(--font-size-42-76);         /* inner page h1 (intro) */
  --text-heading-1-wide-size:var(--font-size-42-80);    /* contact h1 */
  --text-heading-1-compact-size:var(--font-size-34-76); /* work h1; intro and contact h1 below 900px */
  --text-heading-2-size:var(--font-size-36-76);         /* .h2 section heading */
  --text-body-size:var(--font-size-17);
  --text-body-line-height:1.55;
  --text-body-letter-spacing:var(--letter-spacing-n0p012);
  --text-caption-size:var(--font-size-13-14);           /* .k captions, topbar */
  --text-label-size:var(--font-size-13-14p5);           /* eyebrow, nav */
  --text-button-size:var(--font-size-15p5);

  /* Layout rhythm */
  --space-section:var(--space-56-96);                   /* vertical padding of a section */
  --space-section-footer:var(--space-56-88);
  --space-grid-column-gap:var(--space-14-24);
  --space-eyebrow-gap:var(--space-13-18);               /* eyebrow to heading, locked site-wide */
'''
COMP='''
  /* ---------- 3. Component ---------- */
  /* Button */
  --button-height:var(--size-50);
  --button-height-compact:var(--size-42);               /* header CTA */
  --button-padding-x:var(--space-13-22);
  --button-radius:var(--radius-18);
  --button-radius-compact:var(--radius-16);
  --button-gap:var(--space-10);
  --button-dot-size:var(--size-8);
  /* Card */
  --card-radius:var(--radius-card);
  --card-surface:var(--color-surface-muted);
  /* Topbar */
  --topbar-height:var(--size-40);
  --topbar-bg:var(--color-surface-inverse);
  /* Header and nav */
  --header-height:var(--size-76);
  --header-height-scrolled:var(--size-64);
  --header-bg:var(--color-white-a780);
  --header-bg-scrolled:var(--color-white-a900);
  --header-blur:saturate(1.8) blur(18px);
  --nav-bg:var(--color-black-a045);
  --nav-radius:var(--radius-18);
  --nav-item-radius:var(--radius-13);
  /* Footer */
  --footer-bg:var(--color-surface-inverse);
  --footer-text:var(--color-text-inverse);
'''
t=open('css/tokens.css').read()
if '--text-display-size' not in t:
    t=t.replace('\n  --ink:var(--color-text-primary);',SEM_TYPE+COMP+'\n  --ink:var(--color-text-primary);',1)
    open('css/tokens.css','w').write(t)
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert a in s,(f,a);s=s.replace(a,b)
    open(f,'w').write(s)
# site-wide semantic spacing
for f in glob.glob('css/**/*.css',recursive=True):
    if f.endswith('tokens.css'): continue
    s=open(f).read();s=s.replace('var(--space-56-96)','var(--space-section)');open(f,'w').write(s)
sub('css/layout.css',[('column-gap:var(--space-14-24)','column-gap:var(--space-grid-column-gap)')])
sub('css/components/footer.css',[('padding:var(--space-56-88) 0','padding:var(--space-section-footer) 0'),('footer{background:var(--color-surface-inverse);color:var(--color-text-inverse)','footer{background:var(--footer-bg);color:var(--footer-text)')])
sub('css/components/eyebrow.css',[('.eb{margin-bottom:var(--space-13-18)!important}','.eb{margin-bottom:var(--space-eyebrow-gap)!important}'),('font-size:var(--font-size-13-14p5)','font-size:var(--text-label-size)')])
sub('css/components/typography.css',[('font-size:var(--font-size-13-14)','font-size:var(--text-caption-size)'),('font-size:var(--font-size-36-76)','font-size:var(--text-heading-2-size)')])
sub('css/base.css',[('font:var(--font-weight-regular) var(--font-size-17)/1.55 var(--font-family-sans);letter-spacing:var(--letter-spacing-n0p012)','font:var(--font-weight-regular) var(--text-body-size)/var(--text-body-line-height) var(--font-family-sans);letter-spacing:var(--text-body-letter-spacing)')])
b=open('css/components/button.css').read()
b=b.replace('.btn{display:inline-flex;align-items:center;gap:var(--space-10);height:var(--size-50);padding:0 var(--space-13-22);border-radius:var(--radius-18);','.btn{display:inline-flex;align-items:center;gap:var(--button-gap);height:var(--button-height);padding:0 var(--button-padding-x);border-radius:var(--button-radius);')
b=b.replace('var(--font-size-15p5)/1','var(--text-button-size)/1')
b=re.sub(r'\.btn \.dot\{width:var\(--size-8\);height:var\(--size-8\)','.btn .dot{width:var(--button-dot-size);height:var(--button-dot-size)',b)
open('css/components/button.css','w').write(b)
sub('css/components/topbar.css',[('height:var(--size-40);padding:0 var(--layout-gutter);background:var(--color-surface-inverse)','height:var(--topbar-height);padding:0 var(--layout-gutter);background:var(--topbar-bg)'),('font-size:var(--font-size-13-14);letter-spacing','font-size:var(--text-caption-size);letter-spacing')])
h=open('css/components/header.css').read()
for a,c in [('background:var(--color-white-a780);-webkit-backdrop-filter:saturate(1.8) blur(18px);backdrop-filter:saturate(1.8) blur(18px)','background:var(--header-bg);-webkit-backdrop-filter:var(--header-blur);backdrop-filter:var(--header-blur)'),
('.hdr.sc{background:var(--color-white-a900)','.hdr.sc{background:var(--header-bg-scrolled)'),('height:var(--size-76);transition:height','height:var(--header-height);transition:height'),('.hdr.sc .wrap{height:var(--size-64)}','.hdr.sc .wrap{height:var(--header-height-scrolled)}'),
('border-radius:var(--radius-18);background:var(--color-black-a045);font-size:var(--font-size-13-14p5)','border-radius:var(--nav-radius);background:var(--nav-bg);font-size:var(--text-label-size)'),('white-space:nowrap;border-radius:var(--radius-13)','white-space:nowrap;border-radius:var(--nav-item-radius)')]:
    assert a in h,a;h=h.replace(a,c)
h=h.replace('.btn{height:var(--size-42);padding:0 var(--space-13-18);border-radius:var(--radius-16)}','.btn{height:var(--button-height-compact);padding:0 var(--space-13-18);border-radius:var(--button-radius-compact)}')
open('css/components/header.css','w').write(h)
for f,a,tok in [('css/pages/home.css','.hero h1{grid-column:1/span 9;margin:0;font-size:var(--font-size-40-116)','display'),
 ('css/pages/intro.css','.ih h1{margin:0 auto;max-width:16ch;font-weight:var(--font-weight-regular);font-size:var(--font-size-42-76)','heading-1'),
 ('css/pages/contact.css','.ct h1{margin:0;font-weight:var(--font-weight-regular);font-size:var(--font-size-42-80)','heading-1-wide'),
 ('css/pages/work.css','.wkh h1{margin:0 auto;max-width:18ch;font-weight:var(--font-weight-regular);font-size:var(--font-size-34-76)','heading-1-compact'),
 ('css/pages/intro.css','.ih h1{font-size:var(--font-size-34-76)}','heading-1-compact'),
 ('css/pages/contact.css','.ct h1{font-size:var(--font-size-34-80)}',None)]:
    s=open(f).read();assert a in s,(f,a)
    if tok: s=s.replace(a,re.sub(r'var\(--font-size-[0-9-]+\)(?!.*var\(--font-size)',f'var(--text-{tok}-size)',a),1)
    open(f,'w').write(s)
# card radius alias on card-like surfaces
for f in glob.glob('css/**/*.css',recursive=True):
    if f.endswith('tokens.css'): continue
    s=open(f).read();s=s.replace('border-radius:var(--radius-card)','border-radius:var(--card-radius)');open(f,'w').write(s)
print('curated')
