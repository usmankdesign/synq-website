import { $, $$ } from './dom';
import { answer, visitorSteps, type Kind } from './test-math';

/** Keep the answer of a <TestCalculator> in step with its three sliders. */
export function testCalculator(form: HTMLFormElement): void {
  const verdicts = JSON.parse(form.dataset['verdicts'] ?? '{}') as Record<Kind, { name: string; text: string }>;
  const out = (name: string, text: string): void => { const e = $(`[data-out="${name}"]`, form); if (e && e.textContent !== text) e.textContent = text; };
  const value = (name: string): number => Number($<HTMLInputElement>(`[name="${name}"]`, form)?.value);
  const label = (name: string, text: string): void => { out(name, text); $(`[name="${name}"]`, form)?.setAttribute('aria-valuetext', text); };
  const show = (): void => {
    const v = visitorSteps[value('v')] ?? 10000, r = value('r'), l = value('l'), a = answer(v, r, l);
    label('v', v.toLocaleString('en-US')); label('r', `${r}%`); label('l', `+${l}%`);
    out('name', verdicts[a.kind].name); out('text', verdicts[a.kind].text); out('time', a.time); out('need', a.need); out('more', a.more);
    $('[data-kind]', form)?.setAttribute('data-kind', a.kind);
    $$<HTMLInputElement>('input', form).forEach(i => i.style.setProperty('--at', `${(Number(i.value) - Number(i.min)) / (Number(i.max) - Number(i.min)) * 100}%`));
  };
  form.addEventListener('input', show);
  form.addEventListener('submit', e => e.preventDefault());
  show();
}
