/* Contact page: rotating client quotes and the two-step project form. Shared behaviour lives in src/scripts/site.ts.
 * The form posts to /api/contact (functions/api/contact.ts). A finished form is one submission,
 * so one email. A visitor who completes step 1 and then stops is sent once as a partial lead: when they leave the
 * page, or after PARTIAL_AFTER. */
import { $, $$, byId, reducedMotion } from '../lib/dom';

const ENDPOINT = '/api/contact';
const PARTIAL_AFTER = 10 * 60 * 1000;   // an open but untouched step 2 counts as stopped

// quotes
{
  const view = byId('qv'), dots = byId('qd');
  if (view && dots) {
    const quotes = [...view.children] as HTMLElement[];
    let i = 0;
    let timer: ReturnType<typeof setInterval> | undefined;
    quotes.forEach((_, k) => {
      const b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', 'Show quote ' + (k + 1));
      b.addEventListener('click', () => go(k, true));
      dots.appendChild(b);
    });
    const buttons = [...dots.children];
    function go(k: number, user = false): void {
      i = (k + quotes.length) % quotes.length;
      quotes.forEach((q, j) => { q.classList.toggle('is-active', j === i); q.setAttribute('aria-hidden', String(j !== i)); });
      buttons.forEach((b, j) => b.classList.toggle('is-active', j === i));
      if (user) loop();
    }
    function loop(): void {
      clearInterval(timer);
      if (!reducedMotion()) timer = setInterval(() => go(i + 1), 7000);
    }
    byId('qp')?.addEventListener('click', () => go(i - 1, true));
    byId('qn')?.addEventListener('click', () => go(i + 1, true));
    go(0); loop();
  }
}

// two-step project form
{
  const form = byId<HTMLFormElement>('fm');
  if (form) {
    const el = <T extends HTMLElement = HTMLElement>(id: string) => byId<T>(id) as T;   // ids in contact.astro
    type Control = HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement;
    const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    const valid = (c: Control): boolean => {
      let ok = c.checkValidity() && (c.type !== 'email' || EMAIL.test(c.value.trim()));
      if (c.required && !c.value.trim()) ok = false;
      c.closest('.field')?.classList.toggle('is-invalid', !ok);
      c.setAttribute('aria-invalid', String(!ok));
      return ok;
    };
    $$<HTMLInputElement | HTMLSelectElement>('input[required],select[required]', form).forEach(c =>
      c.addEventListener('input', () => { if (c.closest('.field')?.classList.contains('is-invalid')) valid(c); }));

    const post = async (stage: 'details' | 'project'): Promise<boolean> => {
      const body = new FormData(form);
      body.append('stage', stage);
      // keepalive lets the partial lead finish sending while the page closes
      try { return (await fetch(ENDPOINT, { method: 'POST', body, headers: { Accept: 'application/json' }, keepalive: stage === 'details' })).ok; }
      catch { return false; }
    };

    // partial lead: waits after step 1, sent at most once, and never after the finished form
    let partial: 'none' | 'waiting' | 'paused' | 'sent' = 'none';
    const sendPartial = () => {
      if (partial !== 'waiting') return;
      partial = 'sent';
      void post('details');
    };
    addEventListener('pagehide', sendPartial);
    // phones can close a background page without telling it, so there leaving the page's view counts
    document.addEventListener('visibilitychange', () => {
      if (document.visibilityState === 'hidden' && matchMedia('(pointer: coarse)').matches) sendPartial();
    });

    const step = (n: number) => {
      form.dataset.step = String(n);
      const two = n >= 2;
      el('sp').classList.toggle('two', two);
      el('s1').classList.toggle('is-active', !two);
      el('s1').classList.toggle('done', two);
      el('s2').classList.toggle('is-active', two);
      if (two) { el('s1').removeAttribute('aria-current'); el('s2').setAttribute('aria-current', 'step'); }
      else { el('s2').removeAttribute('aria-current'); el('s1').setAttribute('aria-current', 'step'); }
      el('pgl').textContent = 'Step ' + Math.min(n, 2) + ' of 2';
      const panel = $(n === 1 ? '.st1' : '.st2', form);
      if (panel) { panel.style.animation = 'none'; void panel.offsetHeight; panel.style.animation = ''; }
      const top = form.getBoundingClientRect().top;
      if (top < 80) scrollTo({ top: scrollY + top - 100, behavior: 'smooth' });
    };

    const honeypot = el<HTMLInputElement>('f-fax');
    const firstChoice = () => $<HTMLInputElement>('.choice-group input', form);

    el('next').addEventListener('click', () => {
      const fields = [el<HTMLInputElement>('f-name'), el<HTMLInputElement>('f-email')];
      if (!fields.map(valid).every(Boolean)) { fields.find(f => f.getAttribute('aria-invalid') === 'true')?.focus(); return; }
      if (honeypot.value) return;
      if (partial === 'none') { window.gtag?.('event', 'start_inquiry'); partial = 'waiting'; setTimeout(sendPartial, PARTIAL_AFTER); }
      step(2);
      setTimeout(() => firstChoice()?.focus({ preventScroll: true }), 350);
    });
    el('back').addEventListener('click', () => { step(1); el('f-name').focus({ preventScroll: true }); });
    form.addEventListener('keydown', e => {
      if (e.key === 'Enter' && form.dataset.step === '1' && e.target instanceof HTMLInputElement) { e.preventDefault(); el('next').click(); }
    });
    form.addEventListener('change', e => {
      if (e.target instanceof HTMLInputElement && e.target.name === 'services') {
        const svc = el('svcf');
        svc.classList.toggle('is-invalid', !$('input[name=services]:checked', form) && svc.classList.contains('is-invalid'));
      }
    });
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (honeypot.value) return;
      const hasService = !!$('input[name=services]:checked', form);
      el('svcf').classList.toggle('is-invalid', !hasService);
      const budget = el<HTMLSelectElement>('f-budget');
      const budgetOk = valid(budget);
      if (!hasService) { firstChoice()?.focus(); return; }
      if (!budgetOk) { budget.focus(); return; }
      const send = el<HTMLButtonElement>('send');
      const label = send.firstChild;
      send.disabled = true;
      if (label) label.textContent = 'Sending';
      if (partial === 'waiting') partial = 'paused';
      const ok = await post('project');
      if (!ok) {
        if (partial === 'paused') partial = 'waiting';
        send.disabled = false;
        if (label) label.textContent = 'Send project details';
        const note = $('.st2 .nt', form);
        if (note) note.innerHTML = 'Something went wrong sending this. Email <a class="link" href="mailto:hello@synq.design">hello@synq.design</a> and we\'ll pick it up from there.';
        return;
      }
      window.gtag?.('event', 'generate_lead', { lead_source: 'project_form' });
      const first = el<HTMLInputElement>('f-name').value.trim().split(' ')[0];
      const heading = el('dnh');
      heading.textContent = 'Thanks' + (first ? ', ' + first : '') + '. We\'ve got it.';
      form.dataset.step = '3';
      el('done').hidden = false;
      heading.focus({ preventScroll: true });
    });
  }
}
