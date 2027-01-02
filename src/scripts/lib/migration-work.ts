/* Migration work: the smaller jobs around the plan, loaded when they are needed: a file with old URLs goes into the field, a new tab opens at its beginning, and the plan goes out by email. */
import { $, $$ } from './dom';
import { fromList } from './migration-plan';

/** Puts the URLs of a file into the field for old URLs. An export from Search Console, a sitemap or any list will do; the file stays in the browser. */
export const takeFile = async (input: HTMLInputElement, list: HTMLTextAreaElement): Promise<void> => {
  const file = input.files?.[0], found = file && fromList(await file.text());
  input.setAttribute('aria-invalid', String(!!file && !found));
  if (found) list.value = found.pages.map(([p]) => (found.site.includes('.') ? `https://${found.site}` : '') + p).join('\n');
};

/** With the tabs stuck to the top, another tab opens at its beginning; the tabs themselves stay where they are. */
export const startTabs = (board: HTMLElement): void => {
  const nav = $('.planner-tabs', board)!;
  nav.addEventListener('click', () => { const over = $('.planner-panel:not([hidden])', board)!.getBoundingClientRect().top - nav.getBoundingClientRect().bottom; if (over < 0) scrollBy({ top: over, behavior: 'instant' }); });
  void startMail(board);
};

/** The plan by email (functions/api/report.ts). The form shows when the site can send email; the styles hide it beside the example and a pasted list. */
const startMail = async (board: HTMLElement): Promise<void> => {
  const form = $<HTMLFormElement>('.planner-mail', board)!, field = $<HTMLInputElement>('input[type="email"]', form)!, trap = $<HTMLInputElement>('[name="fax"]', form)!, note = $('.field-error', form)!, said = $('[role="status"]', form)!, send = $('button', form)!;
  const ready = await fetch('/api/report').then(async r => r.ok && (await r.json() as { ready?: boolean }).ready, () => false);
  if (!ready) return;
  form.hidden = false;
  const wrong = (text: string) => { note.textContent = text; field.setAttribute('aria-invalid', String(!!text)); field.closest('.field')!.classList.toggle('is-invalid', !!text); };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    said.textContent = '';
    if (!field.value.trim() || !field.checkValidity()) { wrong('Enter your email, like you@company.com.'); field.focus(); return; }
    if (send.ariaDisabled === 'true') return;
    wrong(''); send.ariaDisabled = 'true';
    const at = new URLSearchParams(location.search), number = (e?: Element | null) => Number(e?.textContent?.replace(/\D/g, ''));
    const [status, byHand] = await fetch('/api/report', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email: field.value, site: at.get('site'), to: at.get('to'), score: number($('.planner-sum .planner-ring strong', board)), counts: $$('[data-show] strong', board).map(number), fax: trap.value }) }).then(async r => [r.status, r.ok && (await r.json() as { byHand?: boolean }).byHand] as const, () => [0, false] as const);
    send.ariaDisabled = 'false';
    if (status === 200) { said.textContent = byHand ? 'Thank you. We’ll look at your plan and send it to you ourselves.' : 'Sent. Look in your inbox.'; field.value = ''; } else wrong(status === 422 ? 'Check your email address.' : status === 429 ? 'That was a lot of emails. Try again in ten minutes.' : 'The email didn’t go out. Save the plan as a PDF instead.');
  });
};
