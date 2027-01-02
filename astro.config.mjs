// synq.design: static Astro build (TypeScript scripts and CSS bundled by Vite, one file per page in dist/).
// After the build, the synq integration:
//   1. copies img/ and llms.txt, and writes resized photos with srcset, sizes, lazy loading and fetch priority
//      from src/data/image-plan.json (measured by tools/image_plan.py);
//   2. writes sitemap.xml from the built pages;
//   3. production (default): rewrites internal links to clean URLs (/projects, /#faq), as Cloudflare serves them;
//      SITE_TARGET=artifact: keeps projects.html links and makes asset paths relative, for the Claude artifact.
import { defineConfig } from 'astro/config';
import { cpSync, existsSync, mkdirSync, readFileSync, readdirSync, renameSync, rmSync, writeFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { basename, dirname, join } from 'node:path';
import sharp from 'sharp';
import { loadFonts } from './tools/fonts.mjs';

const SITE = 'https://synq.design';
const ARTIFACT = process.env.SITE_TARGET === 'artifact';
const STEPS = [160, 320, 480, 640, 800, 1024, 1280, 1600, 2048];      // srcset candidates below each photo's own width
const TIERS = [[390, 390], [768, 768], [1024, 1024], [1440, 1440]];

const synq = () => ({
  name: 'synq',
  hooks: {
    'astro:config:setup': ({ logger }) => loadFonts(new URL('.', import.meta.url).pathname, logger),   // before Vite resolves css/fonts.css
    'astro:build:done': async ({ dir, logger }) => {
      const out = dir.pathname;
      const root = new URL('.', import.meta.url).pathname;
      for (const p of ['img', 'llms.txt']) cpSync(join(root, p), join(out, p), { recursive: true });
      const pages = readdirSync(out, { recursive: true }).map(f => f.replaceAll('\\', '/')).filter(f => f.endsWith('.html')).sort();   // includes projects/*.html

      // 1. responsive photos
      const plan = JSON.parse(readFileSync(join(root, 'src/data/image-plan.json'), 'utf8'));
      const cache = join(root, 'node_modules/.astro/photos');     // resized photos are kept between builds
      mkdirSync(cache, { recursive: true });
      const variants = new Map();     // src -> { w, h, srcset }
      const variantsFor = async src => {
        if (variants.has(src)) return variants.get(src);
        const file = join(out, src);
        const { width: w, height: h } = await sharp(file).metadata();
        // the content hash is in the name: img/w is cached for a year, so a changed photo needs a new address
        const name = src.replace(/^img\//, '').replace(/\.webp$/, '') + '-' + createHash('sha1').update(readFileSync(file)).update('q88').digest('hex').slice(0, 8);
        mkdirSync(join(out, 'img/w'), { recursive: true });
        const set = [];
        const steps = STEPS.filter(s => s < w * .9);
        await Promise.all(steps.map(async s => {
          const v = `img/w/${name}-${s}.webp`;
          const kept = join(cache, basename(v));     // the name holds the photo's hash, so a kept copy is never out of date
          if (!existsSync(kept)) {
            const fresh = `${kept}.${process.pid}`;    // written beside it, then renamed: a stopped build leaves no half photo
            await sharp(file).resize({ width: s }).webp({ quality: 88, smartSubsample: true }).toFile(fresh);
            renameSync(fresh, kept);
          }
          cpSync(kept, join(out, v));
        }));
        for (const s of steps) set.push(`img/w/${name}-${s}.webp ${s}w`);
        const full = `img/w/${name}-${w}.webp`;
        cpSync(file, join(out, full));
        set.push(`${full} ${w}w`);
        const r = { w, h, srcset: set.join(', ') };
        variants.set(src, r);
        return r;
      };
      const sizesFor = width => {
        const parts = TIERS.map(([bp, vw]) => `(max-width: ${bp}px) ${Math.max(1, Math.round((width[vw] || 0) / vw * 100))}vw`);
        return [...parts, `${width[1920] || width[1440] || 100}px`].join(', ');
      };
      let enriched = 0;
      for (const f of pages) {
        // every glossary term has the same photos in the same places, so one measured term serves them all; so do the insight articles
        const rows = plan[f.replace(/\.html$/, '')] ?? (f.startsWith('glossary/') ? plan['glossary/astro'] : undefined) ?? (f.startsWith('insights/') ? plan['insights/migrate-website-with-claude-code'] : undefined) ?? [];
        let html = readFileSync(join(out, f), 'utf8'), k = 0;
        const tags = [...html.matchAll(/<img\b[^>]*\bsrc="(img\/[^"]+\.webp)"[^>]*>/g)];
        let result = '', last = 0;
        for (const m of tags) {
          let tag = m[0];
          // a photo that starts hidden (the work menu) says its own width and has no row in the plan
          const own = tag.match(/ data-width="(\d+)"/);
          if (own) {
            const v = await variantsFor(m[1]);
            tag = tag.replace(own[0], ` srcset="${v.srcset}" sizes="${own[1]}px" width="${v.w}" height="${v.h}" decoding="async"`);
          }
          const row = own ? undefined : rows[k++];
          if (row && row.src === m[1] && !/\ssrcset=/.test(tag)) {
            const v = await variantsFor(m[1]);
            const add = [`srcset="${v.srcset}"`, `sizes="${sizesFor(row.width)}"`];
            if (!/\swidth=/.test(tag)) add.push(`width="${v.w}" height="${v.h}"`);
            if (row.priority) add.push('fetchpriority="high"');
            else if (!row.fold && !/\sloading=/.test(tag)) add.push('loading="lazy" decoding="async"');
            tag = tag.replace(/<img\b/, `<img ${add.join(' ')}`);
            enriched++;
          }
          result += html.slice(last, m.index) + tag; last = m.index + m[0].length;
        }
        let page = result + html.slice(last);
        // a preloaded photo must name the same candidates as its <img>, or the browser downloads it twice
        for (const m of page.matchAll(/<link rel="preload" as="image" href="(img\/[^"]+\.webp)"/g)) {
          const row = rows.find(r => r.src === m[1]);
          if (row) page = page.replace(m[0], `${m[0]} imagesrcset="${(await variantsFor(m[1])).srcset}" imagesizes="${sizesFor(row.width)}"`);
        }
        writeFileSync(join(out, f), page);
      }

      // share pictures of the case studies: the cover, cut to 1200 x 630
      const studies = JSON.parse(readFileSync(join(root, 'src/data/case-studies.json'), 'utf8'));
      mkdirSync(join(out, 'img/share'), { recursive: true });
      await Promise.all((Array.isArray(studies) ? studies : studies.studies ?? Object.values(studies)).filter(s => s.cover).map(s =>
        sharp(join(root, s.cover.src)).resize(1200, 630, { fit: 'cover' }).jpeg({ quality: 86, mozjpeg: true }).toFile(join(out, `img/share/${s.slug.split('/').pop()}.jpg`))));

      // 2. sitemap
      // lastmod is the page's own dateModified (JSON-LD), so it only changes when the content does; pages without one leave it out.
      const modified = f => (readFileSync(join(out, f), 'utf8').match(/"dateModified":\s*"(\d{4}-\d{2}-\d{2})/) || [])[1];
      const urls = pages.filter(f => f !== '404.html').map(f => [f === 'index.html' ? '/' : '/' + f.replace(/\.html$/, ''), modified(f)]);
      writeFileSync(join(out, 'sitemap.xml'), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + urls.map(([u, d]) => `<url><loc>${SITE}${u}</loc>${d ? `<lastmod>${d}</lastmod>` : ''}</url>`).join('\n') + '\n</urlset>\n');

      // 3. links and asset paths
      const names = pages.map(f => f.replace(/\.html$/, ''));
      const hashOf = p => createHash('sha1').update(readFileSync(join(out, p))).digest('hex').slice(0, 8);
      for (const f of pages) {
        let html = readFileSync(join(out, f), 'utf8');
        if (ARTIFACT) html = html.replace(/(["(])\/assets\//g, '$1assets/')
          .replace(/href="\/([a-z0-9/-]*)(#[^"]*)?"/g, (all, n, hash = '') => (n === '' || names.includes(n)) ? `href="${n || 'index'}.html${hash}"` : all);
        else html = html.replace(/href="([a-z0-9/-]+)\.html(#[^"]*)?"/g, (all, n, hash = '') =>
          names.includes(n) ? `href="${n === 'index' ? '/' : '/' + n}${hash}"` : all)
          // logos and drawings keep their file names, so the address carries the content's hash: a browser never shows an old one with new CSS
          .replace(/\bsrc="(img\/[^"?]+\.svg)"/g, (all, p) => `src="${p}?v=${hashOf(p)}"`);
        if (!ARTIFACT) html = html.replace(/<meta name="claude:search"[^>]*>\n?/g, '');   // only the Claude copy uses it
        // a page in a folder (projects/*) needs its paths from the site root, or ../ in the artifact. The 404 page answers at any depth.
        const depth = f.split('/').length - 1 || (f === '404.html' && !ARTIFACT ? 1 : 0);
        if (depth) {
          const base = ARTIFACT ? '../'.repeat(depth) : '/';
          html = html.replace(/\b(src|href)="(?![a-z]+:|[#/]|\.\.\/)([^"]+)"/g, (all, a, p) => `${a}="${base}${p}"`)
            .replace(/\bsrcset="([^"]+)"/g, (all, set) => `srcset="${set.replace(/(^|,\s*)img\//g, `$1${base}img/`)}"`);
        }
        writeFileSync(join(out, f), html);
      }
      if (ARTIFACT) for (const c of readdirSync(join(out, 'assets')).filter(f => f.endsWith('.css'))) {
        const p = join(out, 'assets', c);
        writeFileSync(p, readFileSync(p, 'utf8').replace(/\/assets\//g, ''));
      }
      // 4. tokens nothing on the built site uses (the design system keeps complete scales; visitors only download what a rule reads)
      const files = readdirSync(out, { recursive: true }).map(f => join(out, f)).filter(f => /\.(css|js|html)$/.test(f));
      const text = new Map(files.map(f => [f, readFileSync(f, 'utf8')]));
      let sheets = files.filter(f => f.endsWith('.css'));
      let dropped = 0;
      for (let again = true; again;) {                 // a dropped token may have been the only user of another
        again = false;
        // a name counts as used wherever it stands without a colon after it: var(--x), setProperty('--x'), a transition or an animation
        const used = new Set([...text.values()].flatMap(t => [...t.matchAll(/--[\w-]+(?![\w-]|\s*:)/g)].map(m => m[0])));
        for (const f of sheets) {
          const t = text.get(f).replace(/:root\{([^{}]*)\}/g, (all, body) => `:root{${body.split(';').filter(d => {
            const name = d.match(/^\s*(--[\w-]+)\s*:/)?.[1];
            if (!name || used.has(name)) return true;
            dropped++; again = true; return false;
          }).join(';')}}`);
          text.set(f, t);
        }
      }
      // 4b. the sheets of a page's own parts become one file per page, in the same order: fewer requests, and shared words are packed once.
      //     The sheet every page shares stays apart, so it is downloaded once for the whole site.
      const joined = new Map();     // the sheets a page links -> their joined file
      for (const [f, t] of [...text]) {
        if (!f.endsWith('.html')) continue;
        const links = [...t.matchAll(/<link\b[^>]*\bhref="[^"]*?assets\/([^"\/]+\.css)"[^>]*>/g)];
        const site = links.find(m => m[1].startsWith('Page.'));      // the bundler may put the sheet of a part that several pages use before it
        if (links.length < 3 || !site) continue;
        const parts = links.filter(m => m !== site), key = parts.map(m => m[1]).join();
        if (!joined.has(key)) {
          const file = join(out, 'assets', `${basename(f, '.html')}-parts.${joined.size}.css`);
          writeFileSync(file, '');
          text.set(file, parts.map(m => text.get(join(out, 'assets', m[1]))).join('\n'));
          joined.set(key, file);
        }
        let page = t;
        for (const m of links.slice(1)) page = page.replace(m[0], '');
        page = page.replace(links[0][0], site[0] + parts[0][0].replace(parts[0][1], basename(joined.get(key))));
        text.set(f, page);
      }
      const linked = [...text].filter(([f]) => f.endsWith('.html')).map(([, t]) => t).join();
      for (const f of sheets) if (!linked.includes(basename(f))) { rmSync(f); text.delete(f); }
      sheets = [...text.keys()].filter(f => f.endsWith('.css'));
      // 5. a token that only one part's own sheet reads moves from the shared sheet into that sheet, so the other pages don't download it.
      //    Tokens declared twice (they change with the screen) and tokens the shared sheet, a page or a script reads stay where they are.
      const shared = sheets.find(f => basename(f).startsWith('Page.'));
      let moved = 0;
      if (shared) {
        const sheet = text.get(shared), start = sheet.indexOf(':root{') + 6, end = sheet.indexOf('}', start);
        const own = new Map(sheet.slice(start, end).split(';').filter(d => d.startsWith('--')).map(d => [d.slice(0, d.indexOf(':')), d]));
        const names = t => [...t.matchAll(/--[\w-]+(?![\w-]|\s*:)/g)].map(m => m[0]).filter(n => own.has(n));
        const reach = from => { const all = new Set(from); for (const n of all) for (const m of names(own.get(n))) all.add(m); return all; };
        const elsewhere = sheet.slice(0, start) + sheet.slice(end);
        const stay = reach([...names(elsewhere), ...[...text].filter(([f]) => !f.endsWith('.css')).flatMap(([, t]) => names(t)),
          ...[...own.keys()].filter(n => [elsewhere, ...sheets.filter(f => f !== shared).map(f => text.get(f))].some(t => t.includes(`${n}:`)))]);
        for (const f of sheets) {
          if (f === shared) continue;
          const extra = [...reach(names(text.get(f)))].filter(n => !stay.has(n));
          if (extra.length) text.set(f, `${text.get(f)}:root{${extra.map(n => own.get(n)).join(';')}}`);
        }
        text.set(shared, sheet.slice(0, start) + sheet.slice(start, end).split(';').filter(d => !d.startsWith('--') || stay.has(d.slice(0, d.indexOf(':'))) || !++moved).join(';') + sheet.slice(end));
      }
      // browsers keep /assets for a year, so a sheet is named by what is left in it
      for (const f of sheets) {
        const old = basename(f), name = old.replace(/\.[\w-]+\.css$/, `.${createHash('sha1').update(text.get(f)).digest('hex').slice(0, 8)}.css`);
        rmSync(f); writeFileSync(join(dirname(f), name), text.get(f));
        for (const [p, t] of text) if (p !== f && t.includes(old)) { text.set(p, t.replaceAll(old, name)); if (!p.endsWith('.css')) writeFileSync(p, text.get(p)); }
      }
      logger.info(`tokens: ${dropped} unused ones left out of the built CSS, ${moved} moved to the only parts that read them`);
      logger.info(`photos: ${enriched} tags, ${variants.size} sources; sitemap: ${urls.length} URLs; target: ${ARTIFACT ? 'artifact' : 'production'}`);
    },
  },
});

/* Vite wraps every import() in a 1 KB helper that loads the styles and preloads of the late module first. Ours have neither, so the helper is one line.
 * The build stops if a late module ever brings its own styles: import them from the page or the component instead. */
const lightImport = () => ({
  name: 'light-import', enforce: 'pre', apply: 'build',
  load(id) { if (id === '\0vite/preload-helper.js') return 'export const __vitePreload = load => load();'; },
  writeBundle(_, bundle) { for (const f of Object.values(bundle)) if (f.type === 'chunk' && /__vite__mapDeps[^;]*\.css/.test(f.code)) this.error(`${f.fileName}: a module loaded with import() brings its own styles`); },
});

export default defineConfig({
  markdown: { syntaxHighlight: false },      // fenced blocks are figures and files (src/data/figures.ts), in our own style
  output: 'static',
  site: SITE,
  compressHTML: false,          // whitespace between inline elements is part of the approved layout
  build: { format: 'file', inlineStylesheets: 'never', assets: 'assets' },   // bundled files in /assets (the artifact host reserves _ names)
  devToolbar: { enabled: false },
  integrations: [synq()],
  vite: { plugins: [lightImport()], server: { fs: { allow: ['.'] } }, build: { modulePreload: false } },
});
