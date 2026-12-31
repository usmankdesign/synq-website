/* Privacy page: says whether Analytics is on in this browser and opens the consent card to change it. */
import { allowed, ask } from '../lib/analytics';
import { $, byId } from '../lib/dom';

const change = byId('consent-change'), button = change && $('button', change), status = byId('consent-status');
if (change && button && status) {
  const say = async () => {
    status.textContent = await allowed() ? 'Google Analytics is on in this browser.' : 'Google Analytics is off in this browser.';
  };
  change.hidden = status.hidden = false;
  button.addEventListener('click', () => ask(button));
  // runs after the card's own buttons have saved the answer
  byId('consent')?.addEventListener('click', () => void say());
  void say();
}
