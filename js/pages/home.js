/* home page behaviour. Shared behaviour lives in js/site.js. */
(()=>{
  const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
  // design -> code stage
  const dc=document.getElementById('dc');
  if(dc){const inp=dc.querySelector('.dc-in');const set=v=>{dc.style.setProperty('--x',v+'%');inp.value=v};
    inp.addEventListener('input',()=>{dc.classList.remove('intro');set(+inp.value)});
    inp.addEventListener('pointerdown',()=>dc.classList.add('drag'));addEventListener('pointerup',()=>dc.classList.remove('drag'));
    if(RM)set(58);else{set(100);const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){io.disconnect();dc.classList.add('intro');requestAnimationFrame(()=>requestAnimationFrame(()=>set(58)));setTimeout(()=>dc.classList.remove('intro'),1800)}},{threshold:.35});io.observe(dc)}}
  // work list hover preview
  const pv=document.getElementById('wpv');
  if(pv&&fine&&!RM){const im=pv.querySelector('img');let x=0,y=0,cx=0,cy=0,on=false;
    addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY},{passive:true});
    (function loop(){cx+=(x-cx)*.16;cy+=(y-cy)*.16;pv.style.transform=`translate(${cx}px,${cy}px) translate(-50%,-50%) rotate(${Math.max(-6,Math.min(6,(x-cx)*.04))}deg)`;requestAnimationFrame(loop)})();
    document.querySelectorAll('.wr').forEach(r=>{r.addEventListener('pointerenter',()=>{im.src=r.dataset.img;pv.classList.add('on')});r.addEventListener('pointerleave',()=>pv.classList.remove('on'))})}
  // FAQ
  document.querySelectorAll('.qa').forEach(q=>{const b=q.querySelector('button');b.addEventListener('click',()=>{const o=q.classList.toggle('open');b.setAttribute('aria-expanded',String(o))})});
})();

(()=>{const d=document.getElementById('dots');if(!d)return;const io=new IntersectionObserver(e=>{if(e[0].isIntersecting){d.classList.add('go');io.disconnect()}},{threshold:.6});io.observe(d)})();

(()=>{if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;document.querySelectorAll('.swap').forEach((w,k)=>{const im=[...w.children];let i=0;setTimeout(()=>setInterval(()=>{im[i].removeAttribute('data-on');i=(i+1)%im.length;im[i].setAttribute('data-on','')},2000),k*1000)})})();

(()=>{const a=document.getElementById('acc');if(!a)return;const it=[...a.querySelectorAll('.sty')];const fit=()=>{const o=a.querySelector('.sty.on');if(!o)return;const n=it.length,g=parseFloat(getComputedStyle(a).columnGap)||12,c=it.find(x=>x!==o),cw=c?c.getBoundingClientRect().width:0;const W=a.clientWidth-(n-1)*(cw+g);a.style.setProperty('--pw',Math.max(320,W-(W*.40+10))+'px')};addEventListener('resize',fit);requestAnimationFrame(fit);const set=t=>{it.forEach(x=>{const o=x===t;x.classList.toggle('on',o);x.querySelector('.tap').setAttribute('aria-expanded',o)})};it.forEach(x=>{x.querySelector('.tap').addEventListener('click',()=>set(x));if(matchMedia('(hover:hover)').matches)x.addEventListener('mouseenter',()=>{clearTimeout(a._t);a._t=setTimeout(()=>set(x),140)})})})();

(()=>{const w=document.getElementById('cst3');if(!w||matchMedia('(prefers-reduced-motion:reduce)').matches)return;const ns=[...w.querySelectorAll('.n3')];const io=new IntersectionObserver(e=>{if(!e[0].isIntersecting)return;io.disconnect();ns.forEach(n=>{const to=+n.dataset.to,pre=n.dataset.pre||'',suf=n.dataset.suf||'',t0=performance.now(),d=1600;const f=t=>{const k=Math.min(1,(t-t0)/d),v=Math.round(to*(1-Math.pow(1-k,4)));n.textContent=pre+v+suf;if(k<1)requestAnimationFrame(f)};requestAnimationFrame(f)})},{threshold:.5});io.observe(w)})();

(()=>{const L=document.getElementById('sl');if(!L)return;const it=[...L.querySelectorAll('.si')];const set=x=>it.forEach(i=>{const o=i===x;i.classList.toggle('open',o);i.setAttribute('aria-expanded',o)});
it.forEach(i=>{i.addEventListener('click',e=>{if(e.target.closest('a'))return;set(i.classList.contains('open')?null:i)});i.addEventListener('keydown',e=>{if(e.target!==i)return;if(e.key==='Enter'||e.key===' '){e.preventDefault();set(i.classList.contains('open')?null:i)}})});
const go=id=>{const r=document.getElementById(id);if(!r)return;set(r);requestAnimationFrame(()=>{const y=r.getBoundingClientRect().top+scrollY-90;scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})});history.replaceState(null,'','#'+id)};
document.querySelectorAll('a[data-svc]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();go(a.dataset.svc)}));
if(/^#svc-/.test(location.hash))setTimeout(()=>go(location.hash.slice(1)),300)})();

(()=>{const w=document.getElementById('hcs');if(!w)return;const C=[...w.querySelectorAll('.hc')];let t;
const fit=()=>{const W=w.clientWidth,g=12;w.style.setProperty('--pw',Math.max(300,(W-2*g)*2.3/4.3)+'px')};fit();addEventListener('resize',fit);
const set=x=>C.forEach(c=>c.classList.toggle('on',c===x));
const hov=matchMedia('(hover:hover) and (pointer:fine)').matches;
C.forEach(c=>{if(hov)c.addEventListener('mouseenter',()=>{clearTimeout(t);t=setTimeout(()=>set(c),90)});c.addEventListener('click',()=>set(c));c.addEventListener('focus',()=>set(c))});
if(hov)w.addEventListener('mouseleave',()=>{clearTimeout(t);t=setTimeout(()=>set(null),160)})})();
