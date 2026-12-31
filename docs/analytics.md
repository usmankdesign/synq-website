# Analytics

Google Analytics 4: account "SYNQ LLC", property "Synq website", web stream "synq.design", measurement ID `G-7DV51H9LHD` (public by nature). Signed in with the studio's admin Google account.

## When a visit is counted
`src/scripts/site.ts` starts `src/scripts/lib/analytics.ts` after the page, only when the host is `synq.design`. Previews, the Claude artifact, local builds and tests are never counted.

1. The visitor's own choice wins. It is kept in `localStorage` (`synq-analytics`) for a year.
2. Without one, Global Privacy Control means no.
3. Without either, the country decides (`/cdn-cgi/trace`, answered by Cloudflare). In the countries of `OPT_IN` the consent card asks, and nothing from Google loads until a yes. An unknown country is asked too. Elsewhere it starts by itself.

Anyone can change it under "Cookies and your choice" on `/privacy`. Turning it off deletes the `_ga` cookies. Google signals and ad personalisation are off, and every advertising consent is `denied`.

## Events
| Event | When | Key event |
|---|---|---|
| `generate_lead` | the project form was finished and accepted | yes |
| `book_call` | Cal.com confirms a booking on `/intro` | yes |
| `start_inquiry` | step 1 of the form is done | no |
| `email_click` | a click on an email link | no |

Google adds page views, scrolls and outbound clicks. Never send a name, an email address or typed text: `window.gtag?.('event', 'name')` does nothing when the visitor is not counted.

## If something changes
- A new Google feature may need new addresses in `public/_headers` (Google's CSP guide for Tag Platform).
- Advertising features, session recording or another tracker need the privacy page and the consent card changed first.
