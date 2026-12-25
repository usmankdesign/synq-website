"""Step 1 of migration: move inline <style> blocks into shared + page stylesheets (pure move)."""
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
P={'index':'home','intro':'intro','contact':'contact','work':'work','case-compound':'case-study'}
B={p:re.findall(r'<style>(.*?)</style>',open(p+'.html').read(),re.S) for p in P}
FOOT_CORE=B['contact'][4][:6635]; FOOT_CORE=FOOT_CORE[:FOOT_CORE.rindex(chr(10))+1]
FI=len(B['index'])-1
assert B['index'][FI].startswith(FOOT_CORE) and B['intro'][4].startswith(FOOT_CORE)
base=B['intro'][0]; assert B['index'][0].replace('--ov:clamp(64px,8.9vw,128px);','',1)==base
w={}
w['css/base.css']=base
w['css/components/header.css']=B['index'][1]
w['css/components/trust.css']=B['contact'][1]
w['css/components/cta.css']=B['index'][11]
w['css/components/footer.css']=FOOT_CORE
order={}
# index
home=':root{--ov:clamp(64px,8.9vw,128px)}\n'+'\n'.join(B['index'][i] for i in range(2,11))+'\n'+''.join(B['index'][12:FI])+'\n/* late overrides (were after footer) */\n'+B['index'][FI][len(FOOT_CORE):]
w['css/pages/home.css']=home
order['index']=['base','components/header','pages/home','components/cta','components/footer']
for p in ['intro','contact']:
    w[f'css/pages/{P[p]}.css']=B[p][3]+'\n/* late overrides */\n'+B[p][4][len(FOOT_CORE):]
    order[p]=['base','components/trust','components/header',f'pages/{P[p]}','components/footer']
for p in ['work','case-compound']:
    extra=B[p][4][len(B['index'][11]):]
    w[f'css/pages/{P[p]}.css']=B[p][3]+'\n/* late overrides */\n'+B[p][5][len(FOOT_CORE):]+'\n/* cta extras */\n'+extra
    order[p]=['base','components/trust','components/header',f'pages/{P[p]}','components/cta','components/footer']
for f,c in w.items(): open(f,'w').write(c.strip()+'\n')
for p in P:
    s=open(p+'.html').read()
    first=s.index('<style>')
    links='\n'.join(f'<link rel="stylesheet" href="css/{x}.css">' for x in order[p])
    s=s[:first]+'<!--CSSLINKS-->'+s[first:]
    s=re.sub(r'<style>.*?</style>\n?','',s,flags=re.S)
    s=s.replace('<!--CSSLINKS-->',links+'\n')
    open(p+'.html','w').write(s)
print({k:len(v) for k,v in w.items()})
