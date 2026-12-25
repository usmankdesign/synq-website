import sys,os,re;sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from migrate import *
import cssmodel
C='css/pages/contact.css'
REN=[('fieldset.fd','fieldset.field'),('.fd.bad','.field.is-invalid'),('.fd .er','.field .field-error'),('.fd .op','.field .field-optional'),('.fd','.field'),('.chips','.choice-group')]
def ren(sel):
    for a,b in REN: sel=re.sub(re.escape(a)+r'(?![\w-])',b,sel)
    return sel
items=cssmodel.parse(open(C).read()); moved=[]
def take(items,mq=''):
    keep=[]
    for it in items:
        if it[0]=='at':
            if it[1].startswith('@keyframes'): keep.append(it); continue
            sub=take(it[2],it[1])
            if sub: keep.append(('at',it[1],sub))
        elif re.search(r'\.fd\b|\.chips\b',it[1]): moved.append((mq,ren(it[1]),it[2]))
        else: keep.append(it)
    return keep
keep=take(items); open(C,'w').write(cssmodel.text(keep))
field=[x for x in moved if 'choice' not in x[1]]; choice=[x for x in moved if 'choice' in x[1]]
def dump(rules):
    out=[]
    for mq,sel,body in rules: out.append(f'{mq}{{{sel}{{{body}}}}}' if mq else f'{sel}{{{body}}}')
    return '\n'.join(out)+'\n'
open('css/components/field.css','w').write('/* Field: label, control and error message for forms. Markup: <div class="field"><label for=id>Label <span class="field-optional">(optional)</span></label>\n   <input id=id> <span class="field-error">Message</span></div>. Add .is-invalid to the field to show the error.\n   Group related options in <fieldset class="field"> with a <legend>. Controls: input, select, textarea. */\n'+dump(field))
open('css/components/choice.css','w').write('/* Choice group: selectable chips for multi-choice questions. Markup: <div class="choice-group"><label>\n   <input type="checkbox" name=n value=v><span>Label</span></label>...</div>. Checked: black chip with a yellow dot. */\n'+dump(choice))
F=['contact.html']
html_sub('class="fd"','class="field"',F,expect=8)
html_sub('<span class="er"','<span class="field-error"',F,expect=6)
html_sub('<span class="op"','<span class="field-optional"',F,expect=2)
html_sub('<div class="chips"','<div class="choice-group"',F,expect=1)
j='js/pages/contact.js';s=open(j).read()
s=s.replace("'.fd'","'.field'").replace("'bad'","'is-invalid'").replace("'.chips input'","'.choice-group input'")
open(j,'w').write(s)
t='tools/functional.py';s=open(t).read()
s=s.replace("document.querySelectorAll('.fd.bad').length","document.querySelectorAll('.fd.bad,.field.is-invalid').length").replace(".chips label,",".chips label,.choice-group label,")
open(t,'w').write(s)
t='tools/states.py';s=open(t).read().replace(".chips label,",".chips label,.choice-group label,"); open(t,'w').write(s)
for c in ['field','choice']: add_link(c,PAGES)
print('field done',len(field),len(choice))
