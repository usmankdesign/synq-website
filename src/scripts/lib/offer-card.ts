import { $, $$, byId } from './dom';
/** "What's in it" opens the offer's dialog. Escape, the close button and a press outside close it; the browser returns focus to the button. */
export const offerDialogs = (): void => {
  $$<HTMLButtonElement>('[data-offer]').forEach(b => {
    const dialog = byId<HTMLDialogElement>(`${b.dataset.offer}-more`);
    if (!dialog) return;
    b.addEventListener('click', () => dialog.showModal());
    $('.offer-dialog-close', dialog)?.addEventListener('click', () => dialog.close());
    dialog.addEventListener('click', e => { if (e.target === dialog) dialog.close(); });
  });
};
