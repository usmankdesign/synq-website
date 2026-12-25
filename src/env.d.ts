/// <reference types="astro/client" />
/** The cal.com embed API that src/scripts/vendor/cal-loader.js puts on window. */
type CalCall = (action: string, ...args: unknown[]) => void;
interface Window { Cal?: CalCall & { ns: Record<string, CalCall> } }
