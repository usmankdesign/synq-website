/// <reference types="astro/client" />
/** The cal.com embed API that src/scripts/vendor/cal-loader.js puts on window. */
type CalCall = (action: string, ...args: unknown[]) => void;
interface Window {
  Cal?: CalCall & { ns: Record<string, CalCall> };
  /** Google Analytics, there only once a visitor may be counted (src/scripts/lib/analytics.ts). */
  gtag?: (...args: unknown[]) => void;
  dataLayer?: unknown[];
}
/** Global Privacy Control: the browser says no to tracking. */
interface Navigator { globalPrivacyControl?: boolean }
