"""Behaviour checks: runs the same interaction script against two builds and compares results.
usage: python3 tools/functional.py <site_a> [site_b]"""
import sys,os,json
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
from serve import url, local_only
from playwright.sync_api import sync_playwright
def run(site):
    R={};errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch()
        def page(name,w=1440):
            c=b.new_context(viewport={'width':w,'height':900});c.route('**/*',local_only)
            pg=c.new_page();pg.on('pageerror',lambda e:errs.append(name+': '+str(e)));pg.goto(url(site, f'{name}.html'));pg.wait_for_timeout(500);return c,pg
        for name in ['index','intro','contact','work','case-compound']:
            c,pg=page(name)
            pg.mouse.wheel(0,1200);pg.wait_for_timeout(1200);pg.mouse.wheel(0,400);pg.wait_for_timeout(800)
            R[name+':header.sc']=pg.evaluate("document.getElementById('hdr').classList.contains('sc')||document.getElementById('hdr').classList.contains('is-scrolled')")
            R[name+':header.hide']=pg.evaluate("document.getElementById('hdr').classList.contains('hide')||document.getElementById('hdr').classList.contains('is-hidden')")
            R[name+':reveal.in']=pg.evaluate("document.querySelectorAll('.rv.in,.reveal.is-visible').length>0||document.querySelectorAll('.rv,.reveal').length==0")
            R[name+':clock']=pg.evaluate("[...document.querySelectorAll('.loc .tm,.location-card .location-card-time')].every(t=>/\\d:\\d\\d/.test(t.textContent))")
            pg.hover('#nav > li > a >> nth=1');pg.wait_for_timeout(50)  # a link of the navigation itself, not one in a menu; read before the header slides away from under the pointer (about 200ms)
            R[name+':nav.has']=pg.evaluate("document.getElementById('nav').classList.contains('has')||document.getElementById('nav').classList.contains('is-hovered')")
            c.close()
            c,pg=page(name,390);pg.click('.mb,.menu-button');pg.wait_for_timeout(200)
            R[name+':mnav.open']=pg.evaluate("!document.getElementById('mnav').hidden")
            pg.keyboard.press('Escape');R[name+':mnav.esc']=pg.evaluate("document.getElementById('mnav').hidden");c.close()
        c,pg=page('index')
        pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.getElementById('stories').scrollIntoView()");pg.wait_for_timeout(600)
        # the menu marks the section on screen exactly when it links to that section; an item that opens its own page stays unmarked (Testimonials since 9.50.1)
        R['index:spy']=pg.evaluate("(a=>[...document.querySelectorAll('#nav a.on,#nav a.is-active')].map(x=>x.dataset.s).join()===(a.getAttribute('href').startsWith('#')?'stories':''))(document.querySelector('#nav a[data-s=stories]'))")
        R['index:testimonials']=pg.evaluate("/^(#stories|(\\.?\\/)?reviews(\\.html)?)$/.test(document.querySelector('#nav a[data-s=stories]').getAttribute('href'))")
        pg.click(':is(.qa,.accordion)>button >> nth=0');R['index:faq.open']=pg.evaluate("(e=>e.classList.contains('open')||e.classList.contains('is-open'))(document.querySelector('.qa,.accordion'))")
        c.close()
        # a #svc-* deep link opens its service row (older builds also did this from footer links with data-svc)
        c=b.new_context(viewport={'width':1440,'height':900});c.route('**/*',local_only);pg=c.new_page()
        pg.on('pageerror',lambda e:errs.append('index#svc: '+str(e)));pg.goto(url(site,'index.html')+'#svc-product');pg.wait_for_timeout(1500)
        R['index:svc.open']=pg.evaluate("document.querySelectorAll('.si.open,.si.is-open,#services .service.is-open').length")
        c.close()
        c,pg=page('work');pg.click(':is(.flt,.filter) button[data-f="fintech"]');pg.wait_for_timeout(500)
        # the filter shows as many projects as its button counts, whatever the number is this release
        R['work:filter']=pg.evaluate("(n=>n>0&&n===+document.querySelector(':is(.flt,.filter) button[data-f=fintech] span').textContent)([...document.querySelectorAll('.wc,.project-card')].filter(c=>!c.hidden).length)");c.close()
        if os.path.exists(site+'/process.html'):
            c,pg=page('process');pg.wait_for_timeout(300)
# every drawing with a button plays, and one press stops them all, however many there are this release
            clocked="(on=>(a=>a.length>0&&a.every(e=>e.classList.contains('is-playing')===on))([...document.querySelectorAll('.art')].filter(e=>e.querySelector('.art-button'))))"
            R['process:playing']=pg.evaluate(clocked+'(true)');pg.click('.art-button >> nth=0');R['process:paused']=pg.evaluate(clocked+'(false)')
            # a drawing without a button follows the scroll: further down is further along, and scrolling back returns it
            R['process:scroll']=pg.evaluate("""async()=>{const a=document.querySelectorAll('.art--scroll')[1];if(!a)return true;
              const y=a.closest('.process-step').querySelector('.process-step-text').getBoundingClientRect().top+scrollY-innerHeight/2,at=async d=>{scrollTo({top:y+d,behavior:'instant'});await new Promise(r=>setTimeout(r,600));return +getComputedStyle(a).getPropertyValue('--art-t')};
              const before=await at(-100),early=await at(100),late=await at(300),back=await at(100);return before===0&&early>0&&late>early&&Math.abs(back-early)<.01}""");c.close()
        # the 80/20 strip fills when it comes into view, and the figures end on their real values
        c,pg=page('index');pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.querySelector('.split').scrollIntoView({block:'center'})");pg.wait_for_timeout(3600)
        R['index:strip']=pg.evaluate("(s=>!s.classList.contains('is-waiting')&&[...s.querySelectorAll('.pc2')].map(e=>e.textContent).join()==='80%,20%')(document.querySelector('.split'))");c.close()
        if os.path.exists(site+'/glossary.html'):
            c,pg=page('glossary');shown="document.querySelectorAll('.term-group-list>li:not([hidden])').length"
            pg.fill('#term-search','aeo');R['glossary:search']=pg.evaluate(shown+">0&&"+shown+"<10&&location.search==='?q=aeo'")
            pg.fill('#term-search','zzzz');R['glossary:empty']=pg.evaluate(shown+"===0&&!document.getElementById('term-empty').hidden");pg.click('#term-reset')
            pg.click('.filter button[data-f="ai"]');R['glossary:filter']=pg.evaluate(shown+"===+document.querySelector('.filter button[data-f=ai] span').textContent");c.close()
            c,pg=page('glossary/astro');pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.querySelectorAll('.article-body h2')[2].scrollIntoView()");pg.wait_for_timeout(400)
            R['glossary:contents']=pg.evaluate("(a=>a.length===1&&a[0].hash==='#'+document.querySelectorAll('.article-body h2')[2].id)(document.querySelectorAll('#contents a[aria-current]'))");c.close()
        if os.path.exists(site+'/tools/migration-planner.html'):
            # the plan is closed until the example is asked for; another platform redraws it; a scan and a pasted list replace it
            c,pg=page('tools/migration-planner');num="[...document.querySelectorAll('#plan .planner-show strong')].map(e=>+e.textContent)";sums="(a=>a[0]>0&&a[0]===a[1]+a[2]+a[3])("+num+")"
            R['planner:closed']=not pg.is_visible('#planner');pg.click('#planner-example');pg.wait_for_selector('#planner:visible');R['planner:opened']=pg.evaluate("document.activeElement.id")
            R['planner:example']=pg.evaluate(sums);before=pg.evaluate(num);pg.click('#tab-plan-rows');pg.click('#plan [data-to=astro]');pg.wait_for_timeout(600);R['planner:platform']=pg.evaluate(sums) and pg.evaluate(num)!=before
            pg.click('#planner-form [type=submit]');pg.wait_for_selector('#planner-site[aria-invalid=true]');R['planner:empty']=True
            # "Fix these first" opens the card of that issue, also from another tab; a check leads to its fix; the redirect plan has every card with its content
            pg.click('.planner-first button >> nth=1');R['planner:first']=pg.evaluate("!document.querySelector('#plan-fixes').hidden&&document.activeElement.textContent.includes(document.querySelectorAll('.planner-first button strong')[1].textContent)");pg.click('[data-try]');R['planner:try']=pg.evaluate("document.activeElement.id");pg.click('[data-part=checks] [data-fix] >> nth=0');R['planner:finding']=pg.evaluate("document.activeElement.textContent.includes('AI assistants')")
            R['planner:fixes']=pg.evaluate("(a=>a.length>0&&a.every(d=>!d.open&&d.textContent.length>30))([...document.querySelectorAll('.planner-issues details')])");pg.click('#tab-plan-fixes');pg.click('.planner-issues summary >> nth=0');R['planner:how']=pg.is_visible('.planner-issues details[open] p');R['planner:tabs']=pg.evaluate("['.planner-issues>li','.planner-keys>li','.planner-tools>li'].map(s=>document.querySelectorAll(s).length).join()+'|'+[...document.querySelectorAll('.planner-tabs span')].map(e=>e.textContent).join()")
            pg.click('#tab-plan-rows');R['planner:match']=pg.evaluate("[...document.querySelectorAll('[data-part=decide] tbody tr')].some(r=>r.cells[0].textContent==='/old-pricing'&&r.cells[2].textContent==='/pricing')");R['planner:types']=pg.evaluate("[...document.querySelectorAll('[data-part=types] tbody tr')].reduce((n,r)=>n+ +r.cells[1].textContent,0)===+document.querySelector('[data-show=all] strong').textContent")
            pg.click('[data-show=redirect]');pg.wait_for_timeout(200);R['planner:number']=pg.evaluate("document.querySelectorAll('[data-part=rows] tbody tr').length===+document.querySelector('[data-show=redirect] strong').textContent");pg.click('[data-show=all]');pg.fill('#planner-find','/2024/');pg.wait_for_timeout(300);R['planner:filter']=pg.evaluate("(r=>r.length>0&&r.every(x=>x.textContent.includes('/2024/')))([...document.querySelectorAll('[data-part=rows] tbody tr')])")
            pg.click('#plan [data-to=webflow]');pg.wait_for_selector("#plan [data-to=webflow][aria-pressed=true]");R['planner:switch']=pg.evaluate("document.querySelector('[name=to]:checked').value");pg.click('#plan [data-to=astro]')
            # the plan leads to a call and has no task to tick off; a file with URLs goes into the field
            R['planner:call']=pg.evaluate("document.querySelectorAll('#planner a[href*=intro]').length+'|'+document.querySelectorAll('#planner [type=checkbox]').length")
            pg.click('.planner-links summary');pg.set_input_files('#planner-file',{'name':'Pages.csv','mimeType':'text/csv','buffer':b'Top pages,Clicks\nhttps://scanned.test/a,3\nhttps://scanned.test/b,1\n'});next((1 for _ in range(100) if '/b' in pg.input_value('#planner-list') or pg.wait_for_timeout(50)),0);R['planner:file']=pg.input_value('#planner-list');pg.fill('#planner-list','');pg.click('.planner-links summary')
            pg.fill('#planner-site','scanned.test');pg.click('#planner-form [type=submit]');pg.wait_for_selector("#planner-tag:text-is('Your result')");R['planner:scan']=pg.evaluate("document.querySelector('.planner-route strong').textContent+location.search")
            if pg.locator('.planner-mail').count():      # the approved version may not have the form yet
                R['planner:stages']=pg.locator('.planner-stages>li').count();pg.wait_for_selector('.planner-mail:visible');pg.fill('#planner-email','you');pg.click('.planner-mail button');R['planner:mail-wrong']=pg.get_attribute('#planner-email','aria-invalid')
                with pg.expect_request('**/api/report') as sent: pg.fill('#planner-email','you@company.com');pg.click('.planner-mail button')
                pg.wait_for_selector(".planner-mail [role=status]:has-text('Sent')");R['planner:mail']=(lambda d:f"{d['site']}|{d['to']}|{d['score']>0}|{d['counts'][0]==sum(d['counts'][1:])}|{d['fax']}")(sent.value.post_data_json)
            R['planner:words']=pg.evaluate("document.querySelector('#plan [data-tag]').textContent+document.querySelector('[data-try]').hidden")
            pg.click('.planner-links summary');pg.fill('#planner-list','https://a.test/\nhttps://a.test/2024/05/x\n/<img src=x onerror=alert(1)>');pg.click('#planner-form [type=submit]');pg.wait_for_selector("#planner-tag:text-is('Your result')");pg.wait_for_selector("[data-part=how]:has-text('from your list')",state='attached',timeout=8000);R['planner:both']=pg.evaluate("document.querySelector('.planner-route strong').textContent+document.querySelector('[data-part=how]').textContent.includes('from your list')");pg.fill('#planner-site','');pg.focus('[name=to][value=webflow]');pg.keyboard.press('Space');pg.click('#planner-form [type=submit]');pg.wait_for_selector(".planner-route strong:text-is('a.test')")
            R['planner:list']=pg.evaluate("!document.querySelector('#planner img')&&"+sums);c.close()
        if os.path.exists(site+'/services/seo-aeo.html'):
            # the calculator answers as the sliders move; a place on the board shows only its own questions; a job shows its own steps
            c,pg=page('services/conversion-optimization');V="document.querySelector('.test-calc-pill').dataset.kind+'|'+document.querySelector('[data-out=time]').textContent"
            R['growth:calc']=pg.evaluate(V);pg.focus('#calc-v');pg.wait_for_timeout(400);pg.keyboard.press('End');R['growth:calc-many']=pg.evaluate(V);pg.keyboard.press('Home');R['growth:calc-few']=pg.evaluate(V+"+'|'+document.querySelector('#calc-v').getAttribute('aria-valuetext')");c.close()
            c,pg=page('services/seo-aeo');pg.click('.audit-layers label >> nth=2');R['growth:board']=pg.evaluate("[...document.querySelectorAll('.audit-card')].filter(e=>e.offsetParent).map(e=>e.querySelector('.audit-meta span').textContent).join()+'|'+[...document.querySelectorAll('.audit-detail')].filter(e=>e.offsetParent).length");c.close()
            c,pg=page('services/ai-workflows');pg.click('.workflow-job >> nth=3');R['growth:job']=pg.evaluate("[...document.querySelectorAll('.workflow-flow')].findIndex(e=>e.offsetParent)+'|'+[...document.querySelectorAll('.workflow-flow')].filter(e=>e.offsetParent).length");c.close()
        if os.path.exists(site+'/insights'):
            # every copy button takes exactly the text of its own block
            c,pg=page('insights/migrate-website-with-claude-code');pg.evaluate("navigator.clipboard.writeText=async t=>{window.taken=t}")
            R['insights:copy']=pg.evaluate("async()=>{for(const b of document.querySelectorAll('.figure-copy')){if(b.hidden)return false;b.click();await new Promise(r=>setTimeout(r));if(taken!==b.parentElement.querySelector('pre').textContent||b.textContent!=='Copied')return false}document.getElementById('copy-link').click();await new Promise(r=>setTimeout(r));return taken===document.querySelector('link[rel=canonical]').href}");c.close()
            c,pg=page('insights')
            # a topic shows as many cards as its button counts, and "Oldest" turns the order round; a build without the filters passes
            R['insights:filter']=pg.evaluate("""()=>{const t=document.querySelectorAll('.insight-topics button')[1];if(!t)return true;
              const shown=()=>[...document.querySelectorAll('.insight-grid>li:not([hidden]) h2')].map(h=>h.textContent),first=shown();
              t.click();const one=shown().length===+t.querySelector('span').textContent;document.querySelector('.insight-topics button').click();
              document.querySelectorAll('.insight-order button')[1].click();return one&&shown().join()===first.reverse().join()}""");c.close()
        c,pg=page('contact');pg.click('#next');R['contact:validate']=pg.evaluate("document.querySelectorAll('.fd.bad,.field.is-invalid').length")
        pg.fill('#f-name','A B');pg.fill('#f-email','a@b.co');pg.click('#next');pg.wait_for_timeout(300)
        R['contact:step2']=pg.evaluate("document.getElementById('fm').dataset.step")
        pg.click('#qn');R['contact:quote']=pg.evaluate("[...document.querySelectorAll('#qv figure')].findIndex(f=>f.classList.contains('on')||f.classList.contains('is-active'))");c.close()
        c,pg=page('case-compound');pg.evaluate("document.documentElement.style.scrollBehavior='auto';document.getElementById('built').scrollIntoView()");pg.wait_for_timeout(400)
        R['case:toc']=pg.evaluate("document.querySelector('#toc a.on,#toc a.is-active')&&document.querySelector('#toc a.on,#toc a.is-active').getAttribute('href')");c.close()
        b.close()
    R['errors']=errs;return R
from concurrent.futures import ProcessPoolExecutor
sites=[os.path.abspath(x) for x in sys.argv[1:3]]
with ProcessPoolExecutor(2) as pool: results=list(pool.map(run,sites))   # both sites at the same time
A=results[0]
if len(sites)>1:
    B=results[1]
    bad=[k for k in A if A[k]!=B.get(k)]
    for k in A: print(('OK  ' if A[k]==B.get(k) else 'DIFF'),k,A[k],B.get(k))
    print('mismatches:',len(bad))
else: print(json.dumps(A,indent=1))
