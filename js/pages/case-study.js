/* case-study page behaviour. Shared behaviour lives in js/site.js. */
/* case study: on-this-page spy + cover drift */

(()=>{const L=[...document.querySelectorAll('#toc a')];if(!L.length)return;const S=L.map(a=>document.querySelector(a.getAttribute('href')));
const on=()=>{const y=innerHeight*.35;let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<y)k=i});L.forEach((a,i)=>{a.classList.toggle('is-active',i===k);i===k?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')})};
addEventListener('scroll',on,{passive:true});on();
const c=document.getElementById('covimg');if(c&&!matchMedia('(prefers-reduced-motion:reduce)').matches)addEventListener('scroll',()=>{const r=c.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;const p=(r.top+r.height/2-innerHeight/2)/innerHeight;c.style.transform=`translateY(${p*-4}%)`},{passive:true})})();
