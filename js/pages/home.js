/* Homepage behaviour (index.html). Shared behaviour lives in js/site.js.
 *   reel     hero slideshow with progress bars, captions and play/pause (#reel)
 *   cursor   custom cursor over case-study media (#cur)
 *   faq      .qa accordion
 *   code     staggered line timing in the design-to-code panel (.code .ln)
 *   dots, swap, acc (testimonials), cst3 (count-up stats), sl (services rows + footer data-svc deep links), hcs (hero proof cards)
 */
(()=>{
  const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine=matchMedia('(hover:hover) and (pointer:fine)').matches;
  document.querySelectorAll('.code .ln').forEach((l,i)=>l.style.transitionDelay=(i*70)+'ms');

  // hero reel
  const reel=document.getElementById('reel'),figs=[...reel.querySelectorAll('figure')],bars=document.getElementById('rbars'),cap=document.getElementById('rcap'),pp=document.getElementById('rpp');
  const CAP=[['Art direction','Leadership portrait'],['Product launch','Consumer tech'],['Product UI','Consumer app'],['Website','Startup team'],['Campaign','Outdoor brand']];
  figs.forEach((f,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('aria-label','Show visual '+(i+1));b.innerHTML='<i></i>';b.addEventListener('click',()=>go(i,true));bars.appendChild(b)});
  const bs=[...bars.children];let cur=0,t0=performance.now(),el=0,paused=RM,DUR=5200;
  function go(i,user){figs[cur].classList.remove('on');bs[cur].style.removeProperty('--p');bs[cur].querySelector('i').style.removeProperty('--p');cur=(i+figs.length)%figs.length;figs[cur].classList.add('on');cap.innerHTML='<b>'+CAP[cur][0]+'</b>'+CAP[cur][1];el=0;bs.forEach((b,k)=>b.querySelector('i').style.setProperty('--p',k<cur?'100%':'0%'))}
  function tick(now){const dt=now-t0;t0=now;if(!paused&&!document.hidden){el+=dt;if(el>=DUR)go(cur+1)}bs[cur].querySelector('i').style.setProperty('--p',Math.min(el/DUR*100,100)+'%');requestAnimationFrame(tick)}
  const setP=p=>{paused=p;pp.setAttribute('aria-label',p?'Play slideshow':'Pause slideshow');pp.innerHTML=p?'<svg viewBox="0 0 12 12"><path d="M3 2l7 4-7 4z" fill="currentColor"/></svg>':'<svg viewBox="0 0 12 12"><path d="M3 2h2v8H3zM7 2h2v8H7z" fill="currentColor"/></svg>'};
  pp.addEventListener('click',()=>setP(!paused));setP(paused);go(0);requestAnimationFrame(tick);

  // custom cursor on case cards
  const cur2=document.getElementById('cur');
  if(fine&&!RM){let x=0,y=0,cx=0,cy=0;addEventListener('pointermove',e=>{x=e.clientX;y=e.clientY},{passive:true});
    (function loop(){cx+=(x-cx)*.18;cy+=(y-cy)*.18;cur2.style.transform=`translate(${cx}px,${cy}px) scale(${cur2.classList.contains('on')?1:0})`;requestAnimationFrame(loop)})();
    document.querySelectorAll('.case .media').forEach(c=>{c.addEventListener('pointerenter',()=>cur2.classList.add('on'));c.addEventListener('pointerleave',()=>cur2.classList.remove('on'))})}
  else document.querySelectorAll('.case .media').forEach(c=>c.style.cursor='pointer');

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
