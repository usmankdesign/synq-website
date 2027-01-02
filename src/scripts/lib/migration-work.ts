/* Migration work: the smaller jobs around the plan, loaded when they are needed: a file with old URLs goes into the field, and a new tab opens at its beginning. */
import { $ } from './dom';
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
};
