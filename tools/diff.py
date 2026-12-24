"""Compare two screenshot folders. usage: python3 tools/diff.py <a> <b> [out]"""
import sys,os,glob
from PIL import Image,ImageChops
a,b=sys.argv[1],sys.argv[2];out=sys.argv[3] if len(sys.argv)>3 else None
bad=0
for fa in sorted(glob.glob(a+'/*.png')):
    n=os.path.basename(fa);fb=os.path.join(b,n)
    if not os.path.exists(fb): print('MISSING',n);bad+=1;continue
    A=Image.open(fa).convert('RGB');B=Image.open(fb).convert('RGB')
    if A.size!=B.size: print(f'SIZE  {n} {A.size} -> {B.size}');bad+=1;continue
    d=ImageChops.difference(A,B);bb=d.getbbox()
    if bb:
        px=sum(1 for v in d.convert('L').getdata() if v>8)
        print(f'DIFF  {n} bbox={bb} px>{8}={px}');bad+=1
        if out: os.makedirs(out,exist_ok=True);d.point(lambda v:255 if v>8 else 0).save(f'{out}/{n}')
    else: print(f'SAME  {n}')
print('TOTAL differing:',bad)
