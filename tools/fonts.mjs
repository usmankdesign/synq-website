// Messina Sans is licensed and this repository is public, so its files live in a private repository and the build
// downloads them into src/assets/fonts/licensed/ (ignored by git). Each file is checked against its known hash.
//   FONTS_TOKEN set      download the files (a token that can only read the private repository)
//   files already there  use them (local work)
//   neither              Cloudflare's production build stops, so the live site keeps its last good version;
//                        any other build (CI, a clone) sets the pages in Geist, which is open source
import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const REPO = process.env.FONTS_REPO || 'usmankdesign/synq-fonts';
const FILES = {
  'MessinaSans-Light.woff2': '38b93d442c4ac6ade8fef34be61f34cd72b2d449fca59989d65b5bfa2f1b31f3',
  'MessinaSans-Regular.woff2': 'd6f0f627a3bc7eea7c1fbd599f30670238dd529519928f007520d47498004791',
  'MessinaSans-SemiBold.woff2': '444c562e35e3b7775ca84a18aae820facb7d9b8dbe6d191290d0c59c0ddab723',
};
const matches = (data, hash) => createHash('sha256').update(data).digest('hex') === hash;

async function download(name, token) {
  const r = await fetch(`https://api.github.com/repos/${REPO}/contents/${name}`, {
    headers: { Authorization: `Bearer ${token}`, Accept: 'application/vnd.github.raw+json', 'User-Agent': 'synq-build' },
  });
  if (!r.ok) throw new Error(`fonts: ${name} could not be downloaded from ${REPO} (HTTP ${r.status}). Check that FONTS_TOKEN is valid and can read that repository.`);
  return Buffer.from(await r.arrayBuffer());
}

export async function loadFonts(root, logger) {
  const fonts = join(root, 'src/assets/fonts'), dir = join(fonts, 'licensed');
  mkdirSync(dir, { recursive: true });
  const missing = Object.entries(FILES).filter(([n, h]) => !(existsSync(join(dir, n)) && matches(readFileSync(join(dir, n)), h)));
  if (!missing.length) return logger.info('fonts: Messina Sans');
  const token = process.env.FONTS_TOKEN?.trim();
  if (token) {
    await Promise.all(missing.map(async ([name, hash]) => {
      const data = await download(name, token);
      if (!matches(data, hash)) throw new Error(`fonts: ${name} in ${REPO} is not the expected file.`);
      writeFileSync(join(dir, name), data);
    }));
    return logger.info(`fonts: Messina Sans, ${missing.length} files downloaded`);
  }
  if (process.env.CF_PAGES_BRANCH === 'main') throw new Error('fonts: FONTS_TOKEN is not set, so Messina Sans cannot be loaded.');
  for (const [name] of missing) copyFileSync(join(fonts, 'geist-latin-wght-normal.woff2'), join(dir, name));
  logger.warn('fonts: FONTS_TOKEN is not set; this build uses Geist in place of Messina Sans');
}
