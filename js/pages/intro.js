/* intro page behaviour. Shared behaviour lives in js/site.js. */
/* cal.com inline embed */

(function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if (typeof namespace === "string") { cal.ns[namespace] = cal.ns[namespace] || api; p(cal.ns[namespace], ar); p(cal, ["initNamespace", namespace]); } else p(cal, ar); return; } p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");

(()=>{const bk=document.getElementById('book');const CAL_LINK='usmanqureshi/30min';
Cal("init","intro",{origin:"https://cal.com"});
Cal.ns.intro("inline",{elementOrSelector:"#cal-embed",calLink:CAL_LINK,config:{layout:"month_view",useSlotsViewOnSmallScreen:"true",theme:"light"}});
Cal.ns.intro("ui",{theme:"light",hideEventTypeDetails:true,layout:"month_view",cssVarsPerTheme:{light:{"cal-brand":"#000000","cal-brand-emphasis":"#000000","cal-brand-text":"#FFEB69"}}});
let ok=false;Cal.ns.intro("on",{action:"linkReady",callback:()=>{ok=true;bk.classList.add('ready')}});
Cal.ns.intro("on",{action:"linkFailed",callback:()=>{ok=true;bk.classList.add('fail')}});
setTimeout(()=>{if(!ok)bk.classList.add('fail')},12000)})();
