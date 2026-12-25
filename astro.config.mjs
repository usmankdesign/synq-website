// synq.design: static Astro build. Pages are flat files (work.html) so links and the Claude artifact work unchanged.
// css/, js/, img/ and llms.txt stay at the repo root (the design system lives in css/) and are copied into dist/.
import { defineConfig } from 'astro/config';
import { cpSync } from 'node:fs';

const assets = () => ({
  name: 'synq-assets',
  hooks: {
    'astro:build:done': ({ dir }) => {
      for (const p of ['css', 'js', 'img', 'llms.txt']) cpSync(new URL(`./${p}`, import.meta.url), new URL(p, dir), { recursive: true });
    },
  },
});

export default defineConfig({
  output: 'static',
  site: 'https://synq.design',
  compressHTML: false,
  build: { format: 'file' },
  devToolbar: { enabled: false },
  integrations: [assets()],
  vite: { server: { fs: { allow: ['.'] } } },
});
