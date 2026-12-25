"""Generate design-system/foundations/token-reference.md: every token in css/tokens.css by layer and group."""
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
out=['# Token reference','','Generated from `css/tokens.css` by `tools/token_reference.py`. Do not edit by hand.','']
for line in open('css/tokens.css'):
    m=re.match(r'\s*/\* ======== (.*) ======== \*/',line)
    if m: out+=['',f'## {m.group(1).title()}',''];continue
    m=re.match(r'\s*/\* (.*) \*/',line)
    if m and not line.strip().startswith('/* ====='): out+=['',f'### {m.group(1)}','','| Token | Value |','|---|---|'];continue
    m=re.match(r'\s*(--[a-z0-9-]+):(.*);\s*$',line)
    if m: out.append(f'| `{m.group(1)}` | `{m.group(2).replace("|","\\|")}` |')
open('design-system/foundations/token-reference.md','w').write('\n'.join(out)+'\n')
print(len(out))
