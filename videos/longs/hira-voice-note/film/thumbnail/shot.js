const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
for (const n of ['a','b']) { await p.goto('file://' + process.argv[2] + '/' + n + '.html'); await p.waitForTimeout(800); await p.screenshot({ path: process.argv[2] + '/thumb_' + n + '.png' }); }
await b.close(); })();
