// The share picture of an insight article (1200 x 630): its title beside its cover, as the page draws them.
// Build the site and serve dist, then: NODE_PATH=$(npm root -g) node tools/share_picture.cjs <address of the site> <slug>
const { chromium } = require('playwright');
const [site, slug] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 } });
  await page.goto(`${site}/insights.html`);
  await page.evaluate(name => {
    const card = [...document.querySelectorAll('.insight-card')].find(c => c.querySelector('h2 a').getAttribute('href').includes(name));
    const cover = card.querySelector('.visual,.cover'), title = document.createElement('div');
    title.innerHTML = '<img src="img/synq-black.svg" alt="" style="width:132px;height:auto"><p style="margin:0;font-size:56px;line-height:1.08;letter-spacing:-.03em"></p>';
    title.querySelector('p').textContent = card.querySelector('h2').textContent;
    title.style.cssText = 'display:flex;flex-direction:column;justify-content:space-between;padding:56px 40px 56px 56px;box-sizing:border-box';
    cover.style.setProperty('--visual-stage', getComputedStyle(card).getPropertyValue('--visual-stage'));
    cover.style.cssText += ';height:100%;border-radius:0;padding:32px';
    cover.querySelector('.tag')?.remove();
    document.body.replaceChildren(title, cover);
    document.body.style.cssText = 'display:grid;grid-template-columns:540px 660px;width:1200px;height:630px;margin:0;background:#fff;overflow:hidden';
  }, slug);
  await page.waitForTimeout(500);
  await page.screenshot({ path: `public/og/${slug}.png` });
  await browser.close();
})();
