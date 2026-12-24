"""Tiny CSS model: parse into rules/at-blocks and serialise back (no semantic changes)."""
import re
def parse(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S)
    items=[];i=0;n=len(css)
    def block(i):
        out=[]
        while i<n:
            while i<n and css[i] in ' \n\t\r': i+=1
            if i>=n: break
            if css[i]=='}': return out,i+1
            j=css.index('{',i);pre=css[i:j].strip()
            if pre.startswith('@media') or pre.startswith('@supports') or pre.startswith('@keyframes'):
                sub,i=block(j+1);out.append(('at',pre,sub))
            else:
                k=css.index('}',j);out.append(('rule',pre,css[j+1:k].strip()));i=k+1
        return out,i
    items,_=block(0);return items
def dump(items,ind=''):
    out=[]
    for it in items:
        if it[0]=='rule': out.append(f'{it[1]}{{{it[2]}}}')
        else: out.append(f'{it[1]}{{'+''.join(dump(it[2]) if it[1].startswith('@keyframes') else [x for x in dump(it[2])])+'}')
    return out
def text(items,sep='\n'): return sep.join(dump(items))+'\n'
def flat(items,ctx=''):
    for it in items:
        if it[0]=='rule': yield ctx,it[1],it[2]
        elif not it[1].startswith('@keyframes'): yield from flat(it[2],it[1])
