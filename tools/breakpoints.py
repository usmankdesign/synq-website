"""Fold every media query onto the eight breakpoint tiers of the design system.
max-width tiers: 1360 1200 1080 1000 900 760 620 480 360 (px), each query moved to the nearest tier. min-width queries move to tier+1."""
import re,glob,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
TIERS=[1360,1200,1080,1000,900,760,620,480,360]
def tier(x): return min(TIERS,key=lambda t:(abs(t-x),-t))
n=0
for f in glob.glob('css/**/*.css',recursive=True):
    s=open(f).read();o=s
    s=re.sub(r'max-width:\s*(\d+)px\)',lambda m:f'max-width:{tier(int(m.group(1)))}px)',s)
    s=re.sub(r'min-width:\s*(\d+)px\)',lambda m:f'min-width:{tier(int(m.group(1))-1)+1}px)',s)
    if s!=o: open(f,'w').write(s);n+=1
print('files',n)
