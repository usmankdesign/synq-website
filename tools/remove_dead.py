"""Remove CSS rules reported unused by css_usage.py --json (exact rule match)."""
import sys,os,json;sys.path.insert(0,os.path.dirname(__file__));import cssmodel
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
D=json.load(open(sys.argv[1]));n=0
def prune(items,mq,dead):
    global n;out=[]
    for it in items:
        if it[0]=='at':
            if it[1].startswith('@keyframes'): out.append(it);continue
            sub=prune(it[2],it[1],dead)
            if sub: out.append(('at',it[1],sub))
        elif [mq,it[1],it[2]] in dead: n+=1
        else: out.append(it)
    return out
for f,dead in D.items():
    if f.endswith('tokens.css') or not dead: continue
    src=open(f).read(); out=cssmodel.text(prune(cssmodel.parse(src),'',dead)); open(f,'w').write(out)
print('removed',n)
