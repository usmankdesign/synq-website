/* Intro page: the cal.com month view, with a fallback after 12s. Shared behaviour lives in src/scripts/site.ts. */
import '../vendor/cal-loader.js';
import { byId } from '../lib/dom';

const CAL_LINK = 'usmanqureshi/30min';
const book = byId('book');
const Cal = window.Cal;
if (book && Cal) {
  Cal('init', 'intro', { origin: 'https://cal.com' });
  const intro = Cal.ns.intro;
  intro('inline', { elementOrSelector: '#cal-embed', calLink: CAL_LINK, config: { layout: 'month_view', useSlotsViewOnSmallScreen: 'true', theme: 'light' } });
  intro('ui', { theme: 'light', hideEventTypeDetails: true, layout: 'month_view', cssVarsPerTheme: { light: { 'cal-brand': '#000000', 'cal-brand-emphasis': '#000000', 'cal-brand-text': '#FFEB69' } } });
  let ready = false;
  intro('on', { action: 'linkReady', callback: () => { ready = true; book.classList.add('is-ready'); } });
  intro('on', { action: 'linkFailed', callback: () => { ready = true; book.classList.add('is-failed'); } });
  intro('on', { action: 'bookingSuccessfulV2', callback: () => window.gtag?.('event', 'book_call') });
  setTimeout(() => { if (!ready) book.classList.add('is-failed'); }, 12000);
}
