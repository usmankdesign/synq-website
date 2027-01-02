/** The sums behind <TestCalculator>: how many visitors a fair A/B test needs. Used by the page at build time and by its script. */
export const visitorSteps = [500, 1000, 2000, 3000, 5000, 7500, 10000, 15000, 20000, 30000, 50000, 75000, 100000, 150000, 250000, 500000] as const;
export type Kind = 'test' | 'big' | 'fix';
export interface Answer { kind: Kind; time: string; need: string; more: string }

/** visitors a month, sign-ups in percent, the relative improvement in percent. Two versions, 95% confidence, 80% power. */
export function answer(visitors: number, rate: number, lift: number): Answer {
  const p = rate / 100, q = p * (1 + lift / 100);
  const each = (1.96 + .84) ** 2 * (p * (1 - p) + q * (1 - q)) / (q - p) ** 2;
  // never shorter than two full weeks: people behave differently from Monday to Sunday
  const weeks = Math.max(2, Math.ceil(2 * each / (visitors / (52 / 12))));
  const need = Math.ceil(2 * each / 100) * 100;
  return {
    kind: weeks <= 4 ? 'test' : weeks <= 10 ? 'big' : 'fix',
    time: weeks <= 16 ? `${weeks} weeks` : weeks <= 104 ? `${Math.round(weeks * 12 / 52)} months` : 'Over 2 years',
    need: need.toLocaleString('en-US'),
    more: `+${Math.round(visitors * (q - p)).toLocaleString('en-US')}`,
  };
}
