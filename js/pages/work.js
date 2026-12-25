/* work page behaviour. Shared behaviour lives in js/site.js. */
/* project filter */

(()=>{const B=[...document.querySelectorAll('.flt button')],C=[...document.querySelectorAll('.project-card')],wn=document.getElementById('wn');
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
function apply(f,push){B.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.f===f)));
  let n=0;C.forEach(c=>{const on=f==='all'||c.dataset.c.split(' ').includes(f);if(on)n++;
    if(on&&c.hidden){c.hidden=false;c.classList.add('is-filtered-out');requestAnimationFrame(()=>requestAnimationFrame(()=>c.classList.remove('is-filtered-out')))}
    else if(!on&&!c.hidden){if(RM){c.hidden=true}else{c.classList.add('is-filtered-out');setTimeout(()=>{if(c.classList.contains('is-filtered-out'))c.hidden=true},300)}}});
  const lab=B.find(b=>b.dataset.f===f).firstChild.textContent;
  wn.textContent=f==='all'?'Full case studies are shared on request.':n+' '+(n===1?'project':'projects')+' in '+lab+'. Full case studies are shared on request.';
  if(push){const u=new URL(location.href);f==='all'?u.searchParams.delete('f'):u.searchParams.set('f',f);history.replaceState(null,'',u)}}
B.forEach(b=>b.addEventListener('click',()=>apply(b.dataset.f,1)));
const q=new URLSearchParams(location.search).get('f');if(q&&B.some(b=>b.dataset.f===q))apply(q)})();
