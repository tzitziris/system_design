import { chromium } from 'playwright-core';
const [,, file, outdir, ...ids] = process.argv;
const b = await chromium.launch({ channel: 'chrome', headless: true });
const p = await b.newPage({ viewport: { width: 680, height: 900 }, deviceScaleFactor: 1.5 });
await p.goto('file://' + file); await p.waitForTimeout(500);
for (const id of ids) { await p.locator('#' + id).screenshot({ path: `${outdir}/${id}.png` }); }
await b.close();
