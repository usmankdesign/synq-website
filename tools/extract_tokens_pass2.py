"""Pass 2: tokenize border/outline widths, focus offsets and composite shadows left after pass 1."""
import re,glob,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
FILES=[f for f in glob.glob('css/**/*.css',recursive=True) if not f.endswith('tokens.css')]
DECL=re.compile(r'(?<=[{;])(\s*)([a-z-]+)(\s*:\s*)([^;{}]+)')
BW={'1px':'border-width-thin','1.5px':'border-width-medium','2px':'border-width-thick','3px':'border-width-heavy'}
new={}
def tok(n,v): new.setdefault(n,v);return f'var(--{n})'
shadows=collections.Counter()
for f in FILES:
    for m in DECL.finditer(open(f).read()):
        if m.group(2)=='box-shadow' and not m.group(4).strip().startswith('var(--shadow') and m.group(4).strip()!='none': shadows[m.group(4).replace('!important','').strip()]+=1
names={}
ring=0;el=0
for v,_ in shadows.most_common():
    if re.fullmatch(r'(inset )?0 0 0 [^ ]+ .*',v): ring+=1;names[v]=f'shadow-ring-{ring}'
    else: el+=1;names[v]=f'shadow-elevation-{el}'
def rw(p,v):
    imp='!important' if '!important' in v else '';core=v.replace('!important','').rstrip()
    if p=='box-shadow' and core in names: return tok(names[core],core)+imp
    if p.startswith(('border','outline')) and p not in('border-radius',) and not p.endswith('offset'):
        core=re.sub(r'(?<![\w.(-])(1px|1.5px|2px|3px)(?=\s|$)',lambda m:tok(BW[m.group(1)],m.group(1)),core)
    if p=='outline-offset':
        core=re.sub(r'^(-?\d+px)$',lambda m:tok('focus-ring-offset'+('-n' if m.group(1).startswith('-') else '-')+m.group(1).strip('-px'),m.group(1)),core)
    if p in('text-underline-offset',):
        core=re.sub(r'^(\d+px)$',lambda m:tok('underline-offset-'+m.group(1)[:-2],m.group(1)),core)
    if p in('background','background-size'):
        core=re.sub(r'(?<=/100% )1px|(?<=^0 )1px|(?<=^100% )1px',lambda m:tok('border-width-thin','1px'),core)
    return core+imp
for f in FILES:
    s=open(f).read();s=DECL.sub(lambda m:m.group(1)+m.group(2)+m.group(3)+rw(m.group(2),m.group(4)),s);open(f,'w').write(s)
t=open('css/tokens.css').read()
add='\n  /* Borders, focus and composite shadows (pass 2) */\n'+'\n'.join(f'  --{n}:{v};' for n,v in sorted(new.items()))+'\n'
t=t.replace('\n  /* ---------- 2. Semantic ---------- */',add+'\n  /* ---------- 2. Semantic ---------- */')
open('css/tokens.css','w').write(t);print(len(new),'tokens added')
