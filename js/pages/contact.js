/* contact page behaviour. Shared behaviour lives in js/site.js. */
/* quotes */

(()=>{const v=document.getElementById('qv');if(!v)return;const F=[...v.children],d=document.getElementById('qd');let i=0,t;
F.forEach((_,k)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show quote '+(k+1));b.addEventListener('click',()=>go(k,1));d.appendChild(b)});
const B=[...d.children];
function go(k,u){i=(k+F.length)%F.length;F.forEach((f,j)=>{f.classList.toggle('is-active',j===i);f.setAttribute('aria-hidden',String(j!==i))});B.forEach((b,j)=>b.classList.toggle('is-active',j===i));if(u)loop()}
function loop(){clearInterval(t);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)t=setInterval(()=>go(i+1),7000)}
document.getElementById('qp').addEventListener('click',()=>go(i-1,1));document.getElementById('qn').addEventListener('click',()=>go(i+1,1));go(0);loop()})();

/* two-step project form
   ENDPOINT: set to your Cloudflare Worker / Astro API route. Step 1 is sent as a partial lead so details are kept even if the visitor stops. */

(()=>{const f=document.getElementById('fm');if(!f)return;const ENDPOINT='';
const $=id=>document.getElementById(id);
const valid=el=>{const fd=el.closest('.field');let ok=el.checkValidity()&&(el.type!=='email'||/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(el.value.trim()));if(el.required&&!el.value.trim())ok=false;fd.classList.toggle('is-invalid',!ok);el.setAttribute('aria-invalid',String(!ok));return ok};
f.querySelectorAll('input[required],select[required]').forEach(el=>el.addEventListener('input',()=>{if(el.closest('.field').classList.contains('is-invalid'))valid(el)}));
const post=async(stage)=>{if(!ENDPOINT)return true;const body=new FormData(f);body.append('stage',stage);try{const r=await fetch(ENDPOINT,{method:'POST',body});return r.ok}catch(e){return false}};
const step=n=>{f.dataset.step=n;const two=n>=2;$('sp').classList.toggle('two',two);$('s1').classList.toggle('is-active',!two);$('s1').classList.toggle('done',two);$('s2').classList.toggle('is-active',two);two?($('s1').removeAttribute('aria-current'),$('s2').setAttribute('aria-current','step')):($('s2').removeAttribute('aria-current'),$('s1').setAttribute('aria-current','step'));$('pgl').textContent='Step '+Math.min(n,2)+' of 2';
  const t=f.querySelector(n===1?'.st1':'.st2');if(t){t.style.animation='none';t.offsetHeight;t.style.animation=''}
  const top=f.getBoundingClientRect().top;if(top<80)scrollTo({top:scrollY+top-100,behavior:'smooth'})};
$('next').addEventListener('click',()=>{const els=[$('f-name'),$('f-email')];const ok=els.map(valid).every(Boolean);if(!ok){els.find(e=>e.getAttribute('aria-invalid')==='true').focus();return}
  if($('f-fax').value)return;post('details');step(2);setTimeout(()=>f.querySelector('.choice-group input').focus({preventScroll:true}),350)});
$('back').addEventListener('click',()=>{step(1);$('f-name').focus({preventScroll:true})});
f.addEventListener('keydown',e=>{if(e.key==='Enter'&&f.dataset.step==='1'&&e.target.tagName==='INPUT'){e.preventDefault();$('next').click()}});
f.addEventListener('change',e=>{if(e.target.name==='services')$('svcf').classList.toggle('is-invalid',!f.querySelector('input[name=services]:checked')&&$('svcf').classList.contains('is-invalid'))});
f.addEventListener('submit',async e=>{e.preventDefault();if($('f-fax').value)return;
  const hasSvc=!!f.querySelector('input[name=services]:checked');$('svcf').classList.toggle('is-invalid',!hasSvc);const bOk=valid($('f-budget'));
  if(!hasSvc){f.querySelector('.choice-group input').focus();return}if(!bOk){$('f-budget').focus();return}
  const s=$('send');s.disabled=true;s.firstChild.textContent='Sending';
  const ok=await post('project');
  if(!ok){s.disabled=false;s.firstChild.textContent='Send project details';const p=f.querySelector('.st2 .nt');p.innerHTML='Something went wrong sending this. Email <a href="mailto:hello@synq.design">hello@synq.design</a> and we\'ll pick it up from there.';return}
  const n=$('f-name').value.trim().split(' ')[0];$('dnh').textContent='Thanks'+(n?', '+n:'')+'. We\'ve got it.';
  f.dataset.step=3;$('done').hidden=false;$('dnh').focus({preventScroll:true})});
})();
