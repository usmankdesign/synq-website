# Deployment

**Pipeline:** local development → GitHub (`usmankdesign/synq-website`) → Cloudflare Pages build → synq.design.

## Cloudflare Pages project

Project `synq-website` (account usmankdesign@gmail.com), live preview at https://synq-website-ppk.pages.dev, connected to GitHub through the Cloudflare Workers and Pages app (repository access: synq-website, outcraft-website).

| Setting | Value |
|---|---|
| Framework preset | None (build command set directly) |
| Build command | `npm run build` |
| Output directory | `dist` |
| Root directory | `/` |
| Node version | 22 (`NODE_VERSION=22`, set in the project) |
| Production branch | `main` |
| Preview deployments | every other branch and pull request |
| Functions | `functions/`: `/api/contact` (the form) and `/api/plan` (the scan of the migration planner: reads public pages only, stores nothing, 6 scans a minute for each visitor; one scan is about ten short calls, see the head of `functions/api/plan.ts`) and `/api/report` (the plan by email, 3 in ten minutes for each visitor) |

## Environment variables (Pages > Settings > Variables and Secrets)

Set as **secrets** in Production (and Preview if previews should deliver too). Never commit them.

| Name | For |
|---|---|
| `FONTS_TOKEN` | **required for production.** A GitHub fine-grained token that can only read `usmankdesign/synq-fonts` (Contents: read). The build uses it to load Messina Sans; see below |
| `CONTACT_MAIL` | **in use.** A service binding (Settings > Bindings), not a secret: hands each enquiry to the `contact-mail` Worker, which emails the studio inbox. See below |
| `RESEND_API_KEY`, `CONTACT_TO`, `CONTACT_FROM` | email delivery of form leads through Resend (`CONTACT_TO` takes a comma-separated list) |
| `RESEND_API_KEY` | also switches on "Get this plan by email" on the migration planner (`/api/report`), which writes to visitors. Without it the form stays hidden. The contact form keeps using `CONTACT_MAIL` |
| `CF_EMAIL_TOKEN`, `CF_ACCOUNT_ID`, `CONTACT_TO` | email delivery through Cloudflare Email Service instead of Resend. The token needs only "Email Sending: Edit"; the address in `CONTACT_TO` must be verified in Email Routing; synq.design must be onboarded to Email Sending |
| `HUBSPOT_PORTAL_ID`, `HUBSPOT_FORM_ID` | a HubSpot form submission per lead |
| `TURNSTILE_SECRET` | optional bot check with Cloudflare Turnstile |

With none set, `/api/contact` answers 503 and the page shows the email fallback, so no lead is silently lost.

## Fonts

Messina Sans is licensed (Luzi Type web licence) and may not sit in a public repository. The three files live in the private repository `usmankdesign/synq-fonts`, under their original names: `MessinaSans-Light.woff2`, `MessinaSans-Regular.woff2`, `MessinaSans-SemiBold.woff2`. `tools/fonts.mjs` downloads them at the start of each build and checks their hashes.

- If the token is missing or expired, the production build fails and the live site keeps its last version. Make a new token and replace the secret.
- Previews without the token, CI and other clones use Geist instead.
- For local work, put the three files in `src/assets/fonts/licensed/` (ignored by git).

## Contact form email

`/contact` → `functions/api/contact.ts` (Pages) → service binding `CONTACT_MAIL` → Worker `contact-mail` (`workers/contact-mail/`) → Cloudflare Email Sending → the studio inbox. No key or token is stored.

- Pages Functions can't use an email binding, which is why a Worker sends the message. It has no public address.
- The Worker's settings are in `workers/contact-mail/wrangler.jsonc`. The recipient, `CONTACT_TO`, is set only in Cloudflare and must be a verified destination address in Email Routing (sending to those is free).
- Email is sent from `enquiries@forms.synq.design`. The `forms` subdomain has its own SPF, DKIM and DMARC records, so mail for `synq.design` itself is unaffected. Replies go to the person who filled in the form.
- A finished form sends one email ("Your project inquiry to Synq: name"). "Getting started with Synq: name" means the visitor completed step 1 and then left, or stayed idle for 10 minutes. Clients see the subject and the rows when they get a reply, so both are worded for them. The name keeps Gmail from grouping different clients together.
- Replies from the studio inbox go out as `hello@synq.design`, Gmail's default sender. A Gmail tab opened before that setting changed may use the old address until it is reloaded.
- The Worker isn't deployed by the Pages build. After changing it, deploy it separately.

## Domain

1. Add `synq.design` to Cloudflare (Free plan); Cloudflare lists the DNS records it found and gives two nameservers.
2. At Spaceship, turn off DNSSEC, then replace Spaceship's nameservers with Cloudflare's. Once Cloudflare shows the zone as active, turn DNSSEC on in Cloudflare and add its DS record at Spaceship.
3. In the Pages project, add the custom domains `synq.design` and `www.synq.design`; Cloudflare creates the records and certificates.
4. Redirect `www` to the apex with a Redirect Rule (or a `_redirects` entry), and set SSL/TLS to Full (strict) with Always Use HTTPS.

**Current state (26 Dec 2026):** done. Zone active on nameservers `algin.ns.cloudflare.com` and `wren.ns.cloudflare.com`; DNSSEC on (DS key tag 2371, algorithm 13, digest type 2, added at Spaceship; resolvers return validated answers); Pages custom domains `synq.design` and `www.synq.design`; Redirect Rule "www to synq.design" (301, keeps path and query); Always Use HTTPS on; SSL/TLS mode Full (automatic). Email Routing on since 27 Dec 2026: `hello@synq.design` forwards to the studio inbox. Search Console verified by a TXT record; keep it.

## Artifact build

The same source also builds the Claude artifact copy: `SITE_TARGET=artifact npm run build` keeps `.html` links and relative asset paths.

## Rollback

Every deployment stays in Pages > Deployments; "Rollback to this deployment" restores any earlier build instantly.
