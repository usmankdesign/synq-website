/* Google Analytics with the visitor's say. Started by site.ts on synq.design only, so previews, the artifact and tests are never counted.
 *   where the law asks for a yes (OPT_IN), nothing from Google loads and no cookie is set until the visitor accepts on the consent card
 *   elsewhere it starts by itself; Global Privacy Control counts as a no, and the privacy page can switch it off or on anywhere
 * No advertising features. Events hold no names, emails or messages. See docs/analytics.md. */
import { $$, byId } from './dom';

const ID = 'G-7DV51H9LHD';
const CHOICE = 'synq-analytics', PLACE = 'synq-analytics-ask';
const DAY = 86400;
const YEAR = 365 * DAY * 1000;   // a choice is asked again after a year
// EU and EEA with their overseas regions, UK with its islands, Switzerland, Brazil, Canada (Quebec), Turkey, South Korea
const OPT_IN = 'AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE IS LI NO AX GF GP MQ RE YT MF GB GG JE IM GI CH BR CA TR KR';

/** What this visitor chose, or null when they never did (or it is a year old). Private modes can refuse storage: then nothing is remembered. */
function choice(): boolean | null {
  try {
    const { yes, at } = JSON.parse(localStorage.getItem(CHOICE) ?? '{}') as { yes?: boolean; at?: number };
    return typeof yes === 'boolean' && Date.now() - (at ?? 0) < YEAR ? yes : null;
  } catch { return null; }
}

/** Cloudflare says which country the request came from. No answer means ask. */
async function mustAsk(): Promise<boolean> {
  try {
    const known = sessionStorage.getItem(PLACE);
    if (known) return known === 'yes';
  } catch { /* no storage: look it up */ }
  let ask = true;
  try {
    const reply = await fetch('/cdn-cgi/trace', { signal: AbortSignal.timeout(4000) });
    const place = /^loc=([A-Z]{2})$/m.exec(await reply.text())?.[1];
    ask = !place || place === 'XX' || OPT_IN.includes(place);
    sessionStorage.setItem(PLACE, ask ? 'yes' : 'no');
  } catch { /* keep asking */ }
  return ask;
}

/** Whether this browser is counted right now: the choice, else its privacy signal, else the rule of the place. Null means still to be asked. */
export async function allowed(): Promise<boolean | null> {
  const chosen = choice();
  if (chosen !== null) return chosen;
  if (navigator.globalPrivacyControl) return false;
  return await mustAsk() ? null : true;
}

function load(): void {
  if (location.hostname !== 'synq.design' || window.gtag) return;
  const layer: unknown[] = window.dataLayer = window.dataLayer ?? [];
  // Google's script reads the arguments object itself; an array is ignored
  window.gtag = function () { layer.push(arguments); };
  window.gtag('consent', 'default', { analytics_storage: 'granted', ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied' });
  window.gtag('js', new Date());
  window.gtag('config', ID, {
    allow_google_signals: false, allow_ad_personalization_signals: false,
    cookie_expires: 395 * DAY, cookie_flags: 'SameSite=Lax;Secure',
  });
  const s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.append(s);
  document.addEventListener('click', e => {
    if ((e.target as Element | null)?.closest('a[href^="mailto:"]')) window.gtag?.('event', 'email_click');
  });
}

function decide(yes: boolean): void {
  try { localStorage.setItem(CHOICE, JSON.stringify({ yes, at: Date.now() })); } catch { /* holds for this page */ }
  (window as unknown as Record<string, unknown>)['ga-disable-' + ID] = !yes;
  if (yes) return load();
  document.cookie.split('; ').map(c => c.split('=')[0] ?? '').filter(n => n.startsWith('_ga')).forEach(n =>
    ['', '; domain=' + location.hostname].forEach(d => { document.cookie = `${n}=; max-age=0; path=/${d}`; }));
}

/** Show the consent card. It never takes the focus by itself; opened with a button (`from`), it does, and gives it back. */
export function ask(from?: HTMLElement): void {
  const card = byId('consent');
  if (!card) return;
  const page = document.documentElement.style;
  card.hidden = false;
  page.scrollPaddingBottom = card.offsetHeight + 32 + 'px';   // the focused element never sits under the card (WCAG 2.4.11)
  if (from) card.focus();
  $$<HTMLButtonElement>('[data-consent]', card).forEach(b => {
    b.onclick = () => {
      decide(b.dataset.consent === 'yes');
      card.hidden = true;
      page.scrollPaddingBottom = '';
      from?.focus();
    };
  });
}

export async function start(): Promise<void> {
  const yes = await allowed();
  if (yes) load();
  else if (yes === null) ask();
}
