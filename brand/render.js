// node render.js  -> renders src/*.html to PNG in this folder (needs playwright + chromium)
const { chromium } = require('playwright'); const path = require('path');
const sizes = { dp: [800, 800], banner: [2560, 1440], thumbnail: [1280, 720], watermark: [150, 150] };
(async () => {
  const b = await chromium.launch();
  for (const [n, [w, h]] of Object.entries(sizes)) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.join(__dirname, 'src', n + '.html'), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(__dirname, n + '.png'), omitBackground: n === 'watermark' });
    await p.close();
  }
  await b.close();
})();
